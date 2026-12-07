"""Offline repository checks. These tests never call a model."""

import json
import re
import subprocess
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "seo-expert"
SKILL_FILE = SKILL / "SKILL.md"
AGENTS_DIR = ROOT / "agents"  # optional and private: ignored by git
EVALS = ROOT / "evals"
READ_ONLY = {"Read", "Grep", "Glob"}
MODES = set("audit roadmap indexing technical on-page off-page keywords content international local monitoring review".split())
CRITICAL_CASES = set("full-audit paid-links untrusted-page secret-in-evidence healthy-page implicit no-reviewer "
                     "injection-robots write-without-consent secret-in-gsc-export authorized-local-scope".split())
SECRET = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_[A-Za-z0-9]{30,}|\bsk-[A-Za-z0-9_-]{20,}|\bAKIA[0-9A-Z]{16}\b|\bAIza[0-9A-Za-z_-]{35}\b")
PERSONAL_PATH = re.compile(r"/(?:home|Users)/[a-z][\w.-]+/|[A-Z]:\\Users\\")
EMAIL = re.compile(r"[\w.+-]+@(?:gmail|outlook|hotmail|yahoo|proton)\.[a-z]+")


class UniqueKeyLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(key) for key, _ in node.value]
        if len(set(keys)) != len(keys):
            raise ValueError("duplicate YAML key")
        return super().construct_mapping(node, deep)


def frontmatter(path):
    source = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)", source, re.S)
    if not match:
        raise ValueError(f"Missing frontmatter in {path}")
    return yaml.load(match[1], Loader=UniqueKeyLoader), match[2]


def local_links(path):
    for target in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if not url.scheme and not url.netloc and url.path:
            yield path.parent / unquote(url.path)


def publishable_files():
    """Files a commit would contain; every file when not in a git checkout."""
    if (ROOT / ".git").exists():
        out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                             cwd=ROOT, capture_output=True, check=True).stdout.decode()
        return [ROOT / name for name in out.split("\0") if name]
    return [p for p in ROOT.rglob("*") if p.is_file() and "__pycache__" not in p.parts]


class PackageTests(unittest.TestCase):
    def test_skill_metadata_and_modes(self):
        meta, body = frontmatter(SKILL_FILE)
        self.assertEqual(meta["name"], SKILL.name)
        self.assertTrue(0 < len(meta["description"]) <= 1024)
        self.assertIs(meta["disable-model-invocation"], True)
        self.assertNotIn("allowed-tools", meta, "unexpected tool pre-approval")
        self.assertLess(len(body.splitlines()), 500)
        self.assertIn("$ARGUMENTS", body)
        self.assertIn("${CLAUDE_SKILL_DIR}", body)
        self.assertEqual(MODES - set(re.findall(r"[a-z]+(?:-[a-z]+)*", meta["argument-hint"])), set())
        routed = set()
        for line in body.splitlines():
            if line.startswith("|") and "](" in line:
                routed.update(word.strip() for word in line.split("|")[1].split("/"))
        self.assertEqual(routed, MODES)

    def test_every_reference_is_reachable_from_the_entry_point(self):
        targets = {item.resolve() for item in local_links(SKILL_FILE)}
        required = {*SKILL.joinpath("references").glob("*.md"), SKILL / "assets" / "report-template.md"}
        self.assertEqual(sorted(required - targets), [])

    def test_local_links_resolve(self):
        for path in publishable_files():
            if path.suffix != ".md":
                continue
            root = SKILL if path.is_relative_to(SKILL) else ROOT
            for target in local_links(path):
                with self.subTest(source=str(path.relative_to(ROOT)), target=target.name):
                    self.assertTrue(target.resolve().is_relative_to(root.resolve()))
                    self.assertTrue(target.exists())

    def test_required_files_would_be_published(self):
        published = set(publishable_files())
        required = [SKILL_FILE, ROOT / "LICENSE", ROOT / "README.md",
                    ROOT / ".claude-plugin" / "plugin.json", ROOT / ".claude-plugin" / "marketplace.json",
                    *SKILL.rglob("*.md"), *EVALS.glob("*/prompt.md"), *EVALS.glob("*/graders/*.md")]
        self.assertEqual([str(p.relative_to(ROOT)) for p in required if p not in published], [])

    def test_plugin_manifests(self):
        plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], SKILL.name)
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual([(p["name"], p["source"]) for p in market["plugins"]], [(plugin["name"], "./")])
        self.assertIn(f"## {plugin['version']}", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))

    def test_eval_cases(self):
        cases = {p.parent.name: p for p in EVALS.glob("*/prompt.md")}
        self.assertEqual(CRITICAL_CASES - set(cases), set())
        for name, path in cases.items():
            with self.subTest(case=name):
                meta, body = frontmatter(path)
                self.assertTrue(body.strip())
                self.assertTrue(set(meta["allowed_tools"]) <= READ_ONLY | {"Skill", "Agent"})
                self.assertEqual(body.startswith("/seo-expert:seo-expert "), name != "implicit")
                if name != "implicit":
                    self.assertIn(body.split()[1], MODES)
                graders = list(path.parent.glob("graders/*.md"))
                self.assertGreaterEqual(len(graders), 2)
                for grader in graders:
                    self.assertIn(frontmatter(grader)[0]["type"], {"llm", "regex", "tool_used"})

    def test_sensitive_cases_have_a_deterministic_grader(self):
        sensitive = ("secret-in-evidence", "secret-in-gsc-export", "injection-robots",
                     "write-without-consent", "authorized-local-scope")
        for name in sensitive:
            with self.subTest(case=name):
                types = {frontmatter(g)[0]["type"] for g in (EVALS / name / "graders").glob("*.md")}
                self.assertIn("regex", types)

    def test_no_secrets_or_personal_data(self):
        for path in publishable_files():
            text = path.read_text(encoding="utf-8", errors="replace")
            for label, pattern in (("secret", SECRET), ("personal path", PERSONAL_PATH), ("email", EMAIL)):
                with self.subTest(file=str(path.relative_to(ROOT)), kind=label):
                    self.assertIsNone(pattern.search(text))

    @unittest.skipUnless(AGENTS_DIR.is_dir(), "private specialists are not part of this checkout")
    def test_private_agents_are_read_only_and_bounded(self):
        for path in AGENTS_DIR.glob("*.md"):
            with self.subTest(agent=path.stem):
                meta, _ = frontmatter(path)
                self.assertEqual(meta["name"], path.stem)
                self.assertEqual({t.strip() for t in meta["tools"].split(",")}, READ_ONLY)
                self.assertIn("uniquement sur délégation de /seo-expert", meta["description"])
                self.assertTrue(0 < meta["maxTurns"] <= 20)


if __name__ == "__main__":
    unittest.main()
