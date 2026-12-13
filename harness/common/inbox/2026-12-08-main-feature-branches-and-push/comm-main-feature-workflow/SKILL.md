---
name: comm-main-feature-workflow
description: Use when starting a new short-lived or long-lived feature branch from main, comparing full-suite failures, or pushing a checked feature branch.
---

# Work from clean main

Перед созданием ветки прочитай файл `harness/common/skills/comm-commit-task-stages/references/work-safety.md` и файл `harness/common/skills/comm-create-git-branch/references/naming.md`.

For each new feature, verify the intended remote, fresh `main` SHA and clean base checkout. Create a separate branch with the harness prefix. Stop at a dirty `main` checkout and preserve local work.

Develop on the feature branch. Use the project's required intermediate checks and full suite. Bind the full-suite result to the outgoing SHA.

On failure, rerun the full suite first on clean `main` at the verified base SHA, then on the feature revision. Use comparable commands and environments. Report both SHAs, commands, outcomes, test IDs, failure details and differences for an issue.

Push a fully green revision to its same-name remote branch. When only identical baseline failures remain, obtain explicit approval for that SHA and destination first. New or worsened feature failures forbid pushing and offering a push. Inconclusive comparisons leave the push blocked.

Перед пушем прочитай файл `harness/common/skills/comm-check-publication-data/SKILL.md`. Verify the remote branch SHA after pushing.
