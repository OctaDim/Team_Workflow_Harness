# Verify GitHub enforcement

For both PR transitions, run the project's mandatory checks on the current head and checked integration result. Record the project-defined checks and the tested head/base. Invalidate stale results when either checked revision changes.

Require a trusted aggregate job with `always()` and literal `success` from every mandatory dependency. Missing, skipped, cancelled, neutral and stale results block. Tie the release-local evidence and verified commit list to the current deploy SHA.

Use branch-specific merge methods. The user's decision to open an eligible route PR authorizes arming native GitHub auto-merge for that PR under the adopted route. Verify mandatory conditions and the confirmed result. Preserve work refs and enforce same-repository `deploy` → `main` via PR only.

Test allowed direct `deploy` updates and rejection of unchecked PRs. If the same role can bypass mandatory PR checks, report the role, rule and effect. Keep that exception disabled pending a separate user decision.
