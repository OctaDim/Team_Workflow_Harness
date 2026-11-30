---
name: comm-process-pull-request
description: Use when creating or completing a PR, selecting squash-merge or remote deletion, or enforcing local-branch read-only limits during PR operations.
---

# Process a PR

Confirm repository, head/base and authorized scope. For an opted-in deploy/main route use `comm-promote-deploy-releases` before PR work. For other PRs show these choices and await an explicit selection for this PR.

1. Обычный PR (pull request)
2. PR (pull request) + squash-merge
3. PR (pull request) + squash-merge + удаление remote ветки

Reuse the selection. General task approval or green checks alone grants no PR or merge.

Keep local branches read-only during all PR operations. Obtain separate authorization for local preparation. Never use `gh pr merge --delete-branch` or delete a local branch for the user. Manual user deletion remains allowed.

Before creating, editing or merging use `comm-check-publication-data` and read `harness/common/skills/comm-commit-task-stages/references/message-transfer.md`. Before creating or editing the PR description read [preparation.md](references/preparation.md). Before merging on the deploy/main route or options 2 and 3 read [merge.md](references/merge.md). Before option 3 deletion read [remote-deletion.md](references/remote-deletion.md).

Report the PR URL, actual results, SHAs and gaps. Protected-harness and production permissions remain separate.
