# Copilot Skills Plugin

An installable GitHub Copilot plugin packaging multi-agent delivery skills — **each validated with evals before release**.

> Personal learning POC, built while learning agent skills and evals: package skills as an installable plugin and gate changes on eval suites so quality is measured, not assumed. All examples are generic.

## Skills

| Skill | What it does |
|---|---|
| [`story-create`](skills/story-create/SKILL.md) | Rough idea → user story + Given/When/Then acceptance criteria, with a negative path |
| [`pr-review`](skills/pr-review/SKILL.md) | PR review focused on business outcome, correctness, and risk — nits never block |
| [`test-create`](skills/test-create/SKILL.md) | Acceptance criteria → BDD scenarios + Playwright skeleton with page objects |
| [`design-doc`](skills/design-doc/SKILL.md) | Short design doc: context, goals, proposal, alternatives, risks, rollout |

## Why evals

Most people ship skills on vibes. Every skill here ships with a Waza-style eval suite in [`evals/`](evals/) that grades **behavior**: correct skill invocation, required structure, negative-path coverage, and — critically — not inventing missing information.

```bash
python3 scripts/validate.py   # structure check: frontmatter + eval suite per skill
# Run the suites with Waza: https://github.com/microsoft/waza
```

## Install

**Option A — plugin:** point your Copilot plugin installer at this repo; `plugin.json` declares the four skills.

**Option B — copy skills into a repo:**

```bash
mkdir -p .github/skills
cp -r skills/* .github/skills/
```

Then invoke a skill by name in Copilot Chat / agent mode, e.g. *"Use the pr-review skill on this diff."*

## Structure

```
plugin.json                  # plugin manifest
skills/<name>/SKILL.md       # one folder per skill (frontmatter: name + description)
evals/<name>/eval.yaml       # Waza-style eval suite per skill
scripts/validate.py          # CI-friendly structure validation
```

## Design principles

- **One behavior per skill**, with explicit output rules
- **Flag, don't invent** — missing info becomes an open question
- **Evals are the release gate**, same as tests for code

## License

MIT
