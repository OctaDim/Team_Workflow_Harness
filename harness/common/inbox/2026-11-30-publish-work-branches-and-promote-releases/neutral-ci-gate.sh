#!/usr/bin/env bash
set -euo pipefail

if [[ "$#" -lt 3 ]]; then
    printf '%s\n' 'Expected the target SHA, evidence SHA and mandatory outcomes.' >&2
    exit 2
fi

expected_sha=$1
evidence_sha=$2
shift 2
if [[ ! "$expected_sha" =~ ^[0-9a-f]{40}$ || "$evidence_sha" != "$expected_sha" ]]; then
    printf 'Expected SHA %s but evidence belongs to %s.\n' "$expected_sha" "$evidence_sha" >&2
    exit 1
fi

failed=0
for outcome in "$@"; do
    printf 'Mandatory outcome: %s\n' "${outcome:-missing}"
    if [[ "$outcome" != success ]]; then
        failed=1
    fi
done
exit "$failed"
