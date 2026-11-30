# Verify GitHub enforcement

On both PR transitions run fresh Actions for the current head and checked integration result. Run frontend build, Python tests, stand setup and startup, database, service and link checks, and a real browser on the expected page on port 3000.

Require a trusted aggregate job using `always()` and explicit `success` for every mandatory dependency. Missing, cancelled, skipped and neutral results block. Require fresh release-local evidence and a verified commit list for the current deploy SHA. Verify protections against stale head/base and check substitution.

Use branch-specific merge methods, preserve work refs and enforce same-repository `deploy` → `main` via PR only. Automate merge only for the allowed pair after the user's PR decision. Verify required checks, other conditions, method and confirmed result. A new head needs fresh verification.

Test both permitted direct updates to `deploy` and rejection of PRs with incomplete checks. If the same role can bypass PR checks, report the rule, actor and impact. Keep the exception disabled pending a separate user decision.
