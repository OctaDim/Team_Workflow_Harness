---
name: comm-agree-github-actions-workflow
description: Use when assessing, proposing, or changing a project's GitHub Actions CI, including during Common Harness onboarding.
---

# Agree on project CI

Inspect current workflow files, required checks, branch rules, build/test commands, ordinary startup and service dependencies. Establish what CI is needed. Reuse suitable workflows and describe confirmed gaps only. If CI is unnecessary, record that decision. Continue authorized Common Harness onboarding independently of CI.

When proposing or verifying a workflow, read [proposal.md](references/proposal.md). Present the proposed changes, runner comparison and smallest representative pilot. Agree on workflow and environment with the user before changes. Reuse authorization for agreed events and operations. Check separate scope for job launches, repository creation, branch settings and test releases.

For an authorized run, record the exact SHA, runner, required-step outcomes, omissions and run URL. Verify actual merge blocking where required. Projects with an accepted release route use its existing procedure for merge and release actions.

Done: project decision and scope recorded, and any pilot result or outstanding condition tied to the checked revision and environment.
