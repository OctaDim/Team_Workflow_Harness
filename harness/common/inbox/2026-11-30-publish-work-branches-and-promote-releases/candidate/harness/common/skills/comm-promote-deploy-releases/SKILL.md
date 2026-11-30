---
name: comm-promote-deploy-releases
description: Use when publishing a work branch, promoting changes through deploy to main, or syncing a merged PR in a project that explicitly adopts this GitHub branch route.
---

# Publish and promote changes

Confirm the project's explicit opt-in, repository, remote, branches, mandatory checks and runner contract. Branch names alone do not establish opt-in. For each feature use its own temporary or permanent work branch.

Before a same-name push, run the required local harness checks on the exact outgoing SHA. Report SHA, commands and results, including reasons for failed, skipped or unverified checks. On complete success, inspect outgoing material using `comm-check-publication-data`, then push the checked SHA to the same remote branch without force. Otherwise stop without offering a push. Push with incomplete results only on explicit user instruction. PR gates still apply.

The user opens each PR or explicitly asks the agent to open it. Before preparing or merging either route PR, read [promotion.md](references/promotion.md). Before configuring or verifying GitHub rules or automatic merging, read [github.md](references/github.md). Before updating a local target after confirmed merge, read [sync.md](references/sync.md).

Report the checked head, CI and merge results, and actual local sync outcome. Keep existing publication-data and production rollout permissions.
