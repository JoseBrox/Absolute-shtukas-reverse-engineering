#!/bin/bash
# Runs the guard (T = 12) and its three mutants (T = 6, K = 150).
# Set PY to the path of a Python 3 executable with python-flint 0.9.0.
set -u
cd "$(dirname -- "$0")" || exit 2
mkdir -p out || exit 2
PY=${PY:-python3}
rc=0
run_case() {
  local name=$1 stem=$2 status
  shift 2
  if "$PY" -I s3_23_guard.py "$@" > "out/$stem.txt" 2> "out/$stem.err"; then
    status=0
  else
    status=$?
    rc=1
  fi
  printf '%s rc=%s\n' "$name" "$status" >> out/run_guard_rc.txt || exit 2
}
: > out/run_guard_rc.txt || exit 2
run_case main guard_T12 12
for m in wrong_sign_C1 skip_top drop_a2; do
  run_case "mutant $m" "mutant_$m" 6 1/16 "$m" 150
done
printf 'overall rc=%s\n' "$rc" >> out/run_guard_rc.txt || exit 2
exit "$rc"
