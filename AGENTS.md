# Working in this repository

Guidance for coding agents (Codex, Claude Code) and human contributors. Read it before changing anything.

## What this repository is

A compliance case-management prototype for AI-generated actors and digital humans: consent and scope records, evidence review, 13 rules with PRC legal bases, approvals, and audit history. A FastAPI backend and a static browser demo share one rulebook. All data is synthetic. The legal mapping is the author's research interpretation, not legal advice.

This engine may later be used as a dependency by other projects. Keep its input model (`CaseIntake`) and output (decision, triggered rules, missing information) stable, and note any breaking change in the PR description.

## Rules that must hold

- `rules/rules.json` is the single source of rule metadata. Conditions live in `backend/app/rules.py` and `web/rules-engine.js`; keep both in step.
- Two kinds of tests are required, and neither replaces the other:
  - Parity tests check that the Python and JavaScript engines agree.
  - Expected-outcome tests check that a decision matches the intended business rule.

  In December 2026 both engines agreed on three wrong approvals (a verified agreement that excluded advertising, an expired motion-capture permission, and an unknown performance scope). The parity test passed; only expected-outcome tests caught them. Any rule change needs an expected-outcome case.
- Verification states are not interchangeable. An uploaded or extracted document is `submitted`, not `verified`. Only a completed check or a human confirmation may set `verified`. Never infer verification from the presence of a file.
- Permissions are per medium. A verified likeness or performance permission does not cover voice or motion capture, and an active agreement does not authorize every use.
- A hard-stop rule blocks a request regardless of score. Do not let a low score approve a request that a hard stop rejects.
- An `approve` from the engine means no rule objected. It is not consent from the person and not permission to publish.

## Checks to run before opening a PR

```bash
pip install -r requirements.txt pytest
python -m pytest -q tests scripts
python scripts/build_web_rules.py && git diff --exit-code web/rules-data.js
python -m scripts.scope_matrix   # regenerate the eight-case permission matrix if rules changed
```

CI runs the same checks. Do not merge with failing CI.

## Data

No real personal data, contracts, or company material in this repository. It is public.
