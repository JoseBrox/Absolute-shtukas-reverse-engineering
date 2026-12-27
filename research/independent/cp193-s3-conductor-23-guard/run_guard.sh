#!/bin/bash
# Runs the guard (T = 12) and its three mutants (T = 6, K = 150). PY = a Python 3 with python-flint 0.9.0.
cd "$(dirname "$(readlink -f "$0")")" || exit 2
PY=${PY:-python3}; rc=0
$PY -I s3_23_guard.py 12 > out/guard_T12.txt 2> out/guard_T12.err; echo "main rc=$?" > out/run_guard_rc.txt
for m in wrong_sign_C1 skip_top drop_a2; do
  $PY -I s3_23_guard.py 6 1/16 $m 150 > out/mutant_$m.txt 2> out/mutant_$m.err; echo "mutant $m rc=$?" >> out/run_guard_rc.txt
done
echo done >> out/run_guard_rc.txt
