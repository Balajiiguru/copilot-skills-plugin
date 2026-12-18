---
name: pr-review
description: Review a pull request for business outcome, correctness, and risk — not just style. Use when asked to review a PR or diff.
---

# Pull Request Review

## Instructions

1. Read the linked story/issue first: does the change deliver the intended outcome?
2. Check correctness: edge cases, error handling, data migration, backward compatibility.
3. Check tests: do they cover the new behavior and the negative path? Name missing cases.
4. Check risk: security, performance, observability (logs/metrics), rollout/rollback.
5. Report findings by severity (blocker / should-fix / nit). Nitpicks never block.

## Output rules

- Be concise and structured; use headings and bullets.
- Flag missing information as an open question instead of guessing.
- Do not include confidential or customer data in examples.

## Example shape

Verdict: Request changes — 1 blocker (missing auth check on new endpoint), 2 should-fix, 3 nits.
