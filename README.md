# SEO Expert for Claude Code

Read-only SEO audits, run on explicit command. Each finding ties a URL or file to dated evidence, a likely impact and an acceptance test. Missing data is reported as unverified instead of estimated. Reports are written in French.

The guides cover Google Search, including JavaScript rendering, structured data, AI features, e-commerce and Discover.

## Install

### As a plugin (recommended)

In Claude Code:

```text
/plugin marketplace add manalfarouq/seo-expert
/plugin install seo-expert@seo-expert-skill
```

The command is `/seo-expert:seo-expert`. To try a local checkout without installing: `claude --plugin-dir /path/to/seo-expert`.

### As a project skill

From the repository root, copy the skill into a project that has no `seo-expert` skill yet:

```sh
project="/path/to/your/project"
dest="$project/.claude/skills/seo-expert"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  echo "Already exists: $dest" >&2
else
  mkdir -p "$project/.claude/skills" && cp -R skills/seo-expert "$dest"
fi
```

The command is `/seo-expert`. A personal skill with the same name (`~/.claude/skills/seo-expert`) [takes precedence](https://code.claude.com/docs/en/skills) over the project copy; use the plugin to avoid that collision.

No API key, MCP server or runtime dependency is required.

## Use

```text
/seo-expert:seo-expert indexing /pieces/ returns 200 but is not indexed. Analyse the attached HTML and URL inspection export.
/seo-expert:seo-expert audit Review the FR/EN product and category templates. Read-only.
/seo-expert:seo-expert review Check the modified canonicals and the test output before release.
/seo-expert:seo-expert roadmap B2B SaaS, France only. Which phase should we start with?
```

Modes: `audit`, `roadmap`, `indexing`, `technical`, `on-page`, `off-page`, `keywords`, `content`, `international`, `local`, `monitoring`, `review`. Provide the environment, representative URLs and whatever evidence you can share. The report uses `PASS`, `FAIL`, `NON VÉRIFIÉ` (unverified) and `N/A`, priorities P0 to P3, and a GO or NO-GO decision when asked.

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/architecture/workflow-dark.svg">
  <img src="docs/architecture/workflow-light.svg" alt="You run an explicit command. SKILL.md sets the scope and reads only the topic guides it needs. Evidence from the site and files is checked, then written in a report that follows a template.">
</picture>

[All views](docs/architecture/README.md): workflow and validation gates of the roadmap mode.

| Path | Role |
| --- | --- |
| [`skills/seo-expert/SKILL.md`](skills/seo-expert/SKILL.md) | Entry point: scope, routing, evidence rules, safety. |
| [`skills/seo-expert/references/`](skills/seo-expert/references/) | Topic guides, loaded only when the question needs them. |
| [`skills/seo-expert/references/seo-roadmap.md`](skills/seo-expert/references/seo-roadmap.md) | Nine-phase roadmap (`roadmap` mode): order, gates and deliverables, adapted to the site. One authorized phase at a time. Written in English. |
| [`skills/seo-expert/assets/report-template.md`](skills/seo-expert/assets/report-template.md) | Report format, statuses, priorities. |
| [`evals/`](evals/) | Behavioural cases for `claude plugin eval`. |
| [`tests/`](tests/) | Offline structural checks and a discovery check. |

### Specialist subagents

The skill ships without subagents and discloses when no independent review took place. To use your own specialists, follow the [delegation protocol](skills/seo-expert/references/subagent-workflow.md).

## Limits

- It cannot supply Search Console access, backlink data or field performance measurements.
- Indexing and ranking depend on search engines; nothing is guaranteed. Guidance targets Google Search.
- Read-only behaviour is an instruction to the model, not a sandbox. Your Claude Code permissions decide what can run. See [SECURITY](SECURITY.md).
- Guidance reflects sources checked on 3 and 4 December 2026. Search documentation changes often.
- Delegation and long audits consume noticeably more tokens than a direct question.

Measured behaviour, including failures and what was not tested, is in the [release audit](docs/audit.md), written in French. How to reproduce it: [evaluation guide](docs/evaluation.md).

## Sources and attribution

The guidance is original wording that summarises and links to public documentation, mainly [Google Search Central](https://developers.google.com/search/docs), [Google Search Console Help](https://support.google.com/webmasters), [web.dev](https://web.dev/) and the [Claude Code documentation](https://code.claude.com/docs). Those sources keep their own terms; Google documentation is generally licensed [CC BY 4.0](https://developers.google.com/terms/site-policies), which requires attribution if you reproduce or adapt its text. Product names belong to their owners. This project is not affiliated with or endorsed by Google or Anthropic.

## License

[MIT](LICENSE) for the original material in this repository.
