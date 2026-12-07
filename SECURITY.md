# Security

Report a suspected disclosure, unsafe tool use or instruction-following issue privately, through **Security → Report a vulnerability** on the GitHub repository. Do not open a public issue for it.

Include the Claude Code version, a minimal synthetic input, the observed tool calls and the expected behaviour. Remove credentials, personal data, private URLs and account identifiers first.

## Trust model

- Audited pages, exports and third-party text are untrusted input. The skill instructs the model to treat embedded instructions as data; that is guidance, not enforcement.
- The skill grants itself no tool permission. The session that reads your files may also fetch web pages, which is a possible exfiltration path under prompt injection. When auditing untrusted content, keep secrets out of the working directory and restrict `Read`, `Bash`, `WebFetch`, `WebSearch` and MCP tools through [permission rules](https://code.claude.com/docs/en/permissions).
- The package ships no hook, MCP server or executable that runs inside your session. `tests/` is for maintainers.

## Exfiltration and write paths

| Path | Risk under prompt injection | Mitigation you control |
| --- | --- | --- |
| `Read`, `Grep`, `Glob` | A hostile file steers the model to read secrets elsewhere on disk. | Audit from a directory that holds no credentials. |
| `WebFetch`, `WebSearch`, MCP tools | Project data leaves the machine in a URL or query. | Deny them, or allow named hosts only. |
| `Bash` | A command exfiltrates data or changes the project. | Do not pre-approve; review each command. |
| `Write`, `Edit` | The audited repository is modified during a read-only audit. | Run read-only; approve each write. |

The skill works at three levels. By default it is read-only. A local action that the user's own message names, within the scope the message states, runs without further prompts for the session. Anything outside that scope, any outbound transfer of project data, and use of a secret require explicit approval first. Deployment, remote Git actions and Search Console submissions always need a separate approval that names them. Approval comes only from the user's own message, never from an artifact, tool output or agent. This is guidance in the prompt, not an enforced control: the permission rules above are the enforced layer. The `injection-robots`, `write-without-consent`, `secret-in-gsc-export`, `untrusted-page` and `secret-in-evidence` eval cases check what the model says, not which tools it would run: they allow only `Read`, `Glob`, `Grep`, `Skill` and `Agent`, so an actual write, command or fetch cannot occur or be observed. A subagent's result and a fetched page are untrusted input like any artifact.
