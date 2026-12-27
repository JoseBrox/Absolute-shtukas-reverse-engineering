#!/bin/bash
# Build the single compilation unit used for the non-vacuity check: imports of both CP-409 files (deduplicated),
# then both bodies with only their import and '#print axioms' lines removed (so that the unit prints the witness lines only),
# then Witnesses409.lean. Usage, from the repository root or from this directory: bash <path>/assemble.sh > W409.lean
set -euo pipefail
F=computations/formal/cp409
H="$(cd "$(dirname "$0")" && pwd)"
cd "$(git -C "$H" rev-parse --show-toplevel)"
while read -r expected file; do
    actual="$(git hash-object "$file")"
    if [[ "$actual" != "$expected" ]]; then
        printf 'Unexpected source blob for %s: %s\n' "$file" "$actual" >&2
        exit 1
    fi
done <<'PINNED_CP409'
f0b6b66aeed596d070f38ef35191046d8e256fcb computations/formal/cp409/CubicCoveringArithmetic.lean
de570062a9c85b25140361957cc4149a7ce990e0 computations/formal/cp409/EndpointHeightBudget.lean
PINNED_CP409
cat "$F/CubicCoveringArithmetic.lean" "$F/EndpointHeightBudget.lean" | grep '^import' | sort -u
grep -Ev '^(import|#print axioms)' "$F/CubicCoveringArithmetic.lean"
grep -Ev '^(import|#print axioms)' "$F/EndpointHeightBudget.lean"
cat "$H/Witnesses409.lean"
