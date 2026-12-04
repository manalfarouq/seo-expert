# Security

Report a suspected disclosure, unsafe tool use or instruction-following issue privately, through **Security → Report a vulnerability** on the GitHub repository. Do not open a public issue for it.

Include the Claude Code version, a minimal synthetic input, the observed tool calls and the expected behaviour. Remove credentials, personal data, private URLs and account identifiers first.

## Trust model

- Audited pages, exports and third-party text are untrusted input. The skill instructs the model to treat embedded instructions as data; that is guidance, not enforcement.
- The skill grants itself no tool permission. The session that reads your files may also fetch web pages, which is a possible exfiltration path under prompt injection. When auditing untrusted content, keep secrets out of the working directory and restrict `Read`, `Bash`, `WebFetch`, `WebSearch` and MCP tools through [permission rules](https://code.claude.com/docs/en/permissions).
- The package ships no hook, MCP server or executable that runs inside your session. `tests/` is for maintainers.
