# Contributing

Skill content is Markdown, written in French, except `references/seo-roadmap.md`, which is in English. Repository documentation is in English, except the release audit (`docs/audit.md`), which is in French. Keep explicit invocation and read-only defaults.

For SEO guidance: write in your own words, link the primary source, state what the evidence can establish and give an observable acceptance test. Check Google's [documentation updates](https://developers.google.com/search/updates) for time-sensitive features. Use synthetic sites and data. State the origin and licence of any third-party material.

For behaviour changes: add or update a case under `evals/` and report what you actually ran. Anything not run is reported as unverified.

## Local checks

```sh
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r tests/requirements.txt
python3 -m unittest discover -s tests -v
claude plugin validate .claude-plugin/plugin.json --strict   # needs Claude Code
claude plugin validate . --strict                            # marketplace manifest
python3 tests/discover_claude.py                              # needs Claude Code, no model call
```

Model evaluations cost money and are run by hand: see the [evaluation guide](docs/evaluation.md). Review [SECURITY](SECURITY.md) before attaching evidence.
