# Synchronize after confirmed merge

Confirm the PR is merged to the intended target and its result is reachable from the inspected current remote target SHA. Fetch and record the target SHA and existing local SHA. Apply only a fast-forward, after checking ancestry, clean working state and branch ownership across worktrees. Never force, reset, stash or switch a user's checkout to make it work. If local and remote SHAs already match, report up to date.

Stop for divergence, uncommitted work, a missing local branch or a branch in use by another session/worktree. Preserve work and report the blocker. After success verify the exact resulting SHA and report PR, merge SHA, remote target SHA and local before/after values.

For a manually opened PR with no active agent at merge time, record sync as pending. At the first later session authorized to accompany the PR, reconcile GitHub's merge result and run the same local procedure. A project may instead name an authorized local watcher and checkout. A server-side GitHub runner cannot stand in for the user's local checkout.
