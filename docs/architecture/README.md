# Architecture

| View | Question |
|---|---|
| [Workflow](#workflow) | What happens between a command and a report? |
| [Validation gates](#validation-gates) | When may the next phase start? |

Purple outline: instructions given to the model. Blue: checks and report. Green: data. Orange: your decision. Dashed: external and untrusted.

## Workflow

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="workflow-dark.svg">
  <img src="workflow-light.svg" alt="You run an explicit command. SKILL.md sets the scope and reads only the topic guides it needs. Evidence from the site and files is checked, then written in a report that follows a template.">
</picture>

## Validation gates

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="validation-gates-dark.svg">
  <img src="validation-gates-light.svg" alt="In roadmap mode, each phase is checked against its criterion. GO proposes the next phase and stops, NO-GO names the check to resume, NON VÉRIFIÉ reports missing evidence. The next phase starts only after your approval.">
</picture>

The criteria of the nine phases are in [seo-roadmap.md](../../skills/seo-expert/references/seo-roadmap.md).

## Editing a diagram

The sources are the `.d2` files. After a change, run `./render.sh` ([D2](https://d2lang.com) 0.7). Icons: [Lucide](https://lucide.dev) (ISC) and [Simple Icons](https://simpleicons.org) (CC0).
