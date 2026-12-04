# Evaluation guide

Cases live in `evals/<case>/`: a `prompt.md` holding the request and its synthetic evidence, and graders. They use [`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals), which runs each case in an isolated configuration, once with the plugin and once without.

Run from a clean clone or an export of the tracked files: a working copy with private `agents/` would load them and no longer measure the published package.

```sh
claude plugin eval . --trust-plugin --no-publish --runs 1 -j 3 --keep-temp \
  --model <model-id> --max-cost-usd 20 --json /tmp/seo-eval.json
```

Without `--no-publish`, the HTML report may be published to your claude.ai account. Results under `evals/results/` are ignored by git.

## Reading results

- Both arms receive the same prompt, including the `/seo-expert:seo-expert` text, which means nothing to the control arm. Report this bias.
- Graders marked `arm: with-only` check the skill's own conventions and are not part of the comparison.
- LLM graders are judgments by a small model. Read the answer behind every failure, and a sample of passes.
- Report passes, failures, cost and duration per arm. Report token counts only when a trace provides them; otherwise write N/D.
- `implicit` only checks that the manual skill stays inactive; exclude it from skill comparisons.
- One run per case is indicative. Claim a gain only when repeated runs support it.
- List unexecuted cases separately.

## Delegation

The published package has no subagents, so delegation cannot be observed on it. To test your own specialists, copy the repository to a temporary directory, add them under `agents/`, run the `full-audit` and `failed-review` cases with `--keep-temp`, and check in the trace which agents were called and whether the reviewer ran after the others returned.
