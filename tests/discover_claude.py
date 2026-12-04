"""Check project skill and agent discovery using a local Claude Code CLI."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
PRIVATE_AGENTS = {path.stem for path in (ROOT / "agents").glob("*.md")}
# name -> (install mode, expected SEO commands, expected SEO agents)
CONFIGURATIONS = {
    "control": (None, set(), set()),
    "project-copy": ("copy", {"seo-expert"}, set()),
    "plugin": ("plugin", {"seo-expert:seo-expert"}, {f"seo-expert:{name}" for name in PRIVATE_AGENTS}),
}


def check_discovery(executable, name, mode, commands, agents):
    with tempfile.TemporaryDirectory(prefix="seo discovery ") as temporary:
        base = Path(temporary)
        project = base / "sample project"
        project.mkdir()
        if mode == "copy":
            shutil.copytree(ROOT / "skills/seo-expert", project / ".claude/skills/seo-expert")
        extra = ["--plugin-dir", str(ROOT)] if mode == "plugin" else []

        # Only request the client inventory. Never send a user or model prompt.
        request = {"type": "control_request", "request_id": "inventory",
                   "request": {"subtype": "initialize"}}
        runtime_env = {key: os.environ[key] for key in ("PATH", "HOME", "SystemRoot", "LANG")
                       if key in os.environ}
        process = subprocess.run(
            [executable, "-p", "--setting-sources", "project", "--strict-mcp-config",
             "--no-session-persistence", "--input-format", "stream-json",
             "--output-format", "stream-json", "--verbose", *extra],
            cwd=project,
            env=dict(runtime_env, CLAUDE_CONFIG_DIR=str(base / "empty config"),
                     CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1", DISABLE_AUTOUPDATER="1"),
            input=json.dumps(request) + "\n", text=True, capture_output=True, timeout=30,
            check=True,
        )
        for line in process.stdout.splitlines():
            event = json.loads(line)
            response = event.get("response", {})
            if event.get("type") != "control_response" or response.get("request_id") != "inventory":
                continue
            if response.get("subtype") != "success":
                raise ValueError("Claude Code could not initialize the project inventory")
            inventory = response["response"]
            for field, expected in (("commands", commands), ("agents", agents)):
                found = {item["name"] for item in inventory[field] if item["name"].startswith("seo-")}
                if found != expected:
                    raise ValueError(f"{name}: {field} {sorted(found)} != {sorted(expected)}")
            print(f"PASS {name} ({len(commands)} SEO commands, {len(agents)} SEO agents; "
                  f"Claude Code {inventory['claude_code_version']})")
            return
        raise ValueError("Claude Code returned no inventory response")


def main():
    executable = shutil.which("claude")
    if not executable:
        sys.exit("Claude Code CLI is required for this optional discovery check")
    for name, expectation in CONFIGURATIONS.items():
        try:
            check_discovery(executable, name, *expectation)
        except (subprocess.SubprocessError, OSError, ValueError, KeyError) as error:
            sys.exit(f"FAIL {name} ({type(error).__name__}): {error}")


if __name__ == "__main__":
    main()
