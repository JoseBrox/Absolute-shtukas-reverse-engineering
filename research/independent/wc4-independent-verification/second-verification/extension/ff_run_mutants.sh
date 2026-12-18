#!/bin/bash
# First-filter verifier: compile each mutant separately, one at a time. Usage: ff_run_mutants.sh <first> <last>
set -u
LOCK=/mnt/data/xdev-cache/leech-olean/lean.lock
LC=$HOME/SocrateAI-Scientific-FrustratedOptimality/lean/lc_leech.sh
SCRATCH=/mnt/data/xdev-cache/chi4/review2/scratch
cd $HOME/SocrateAI-Scientific-FrustratedOptimality
for i in $(seq -w $1 $2); do
  for f in $SCRATCH/M${i}_*.lean; do
    echo "============================================================"
    echo "MUTANT: $(basename "$f")"
    flock "$LOCK" taskset -c 2,3 nice -n 19 timeout 900 "$LC" "$f" 2>&1
    echo "MUTANT_EXIT_CODE=$?"
  done
done
