# Choose the transition

Use `comm-process-pull-request` for PR identity, publication checks and proof of result. Reuse prior complete reads.

- Work → `deploy`. Use the remote work branch as head. List all commit SHAs and subjects in the verified PR range. Use **Create a merge commit** or, for authorized local integration, `git merge --no-ff` into `deploy`. Preserve the source ref and all original commit objects. Only the user, or the agent on explicit instruction, can push directly to `deploy`. Check the resulting graph and remote SHA.
- `deploy` → `main`. Use remote `deploy` as head. Direct `main` push is forbidden. Run and report required local harness checks on the exact proposed `deploy` SHA before opening or updating the release PR. On every head change, invalidate obsolete local evidence and recheck before merge. Use **Squash and merge**, one new `main` commit. Keep the `deploy` and work refs.

Record the accepted deploy SHA and resulting main SHA in verifiable release evidence tied to the merged PR. An approved first-release baseline must identify the last already released source SHA, or the initial shared boundary for a new release history. For later releases take the previous confirmed deploy SHA. Verify it is an ancestor of the current head. List full SHA and subject from `git log --reverse --topo-order --format='%H %s' <previous-deploy>..<head> --not <current-main>` with resolved immutable refs. Stop if the release boundary is missing or ambiguous. Verify the final list and bind it to the checked head.
