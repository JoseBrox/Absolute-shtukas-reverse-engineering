#!/bin/bash
set -u
LOCK=/mnt/data/xdev-cache/leech-olean/lean.lock
LC=$HOME/SocrateAI-Scientific-FrustratedOptimality/lean/lc_leech.sh
SCRATCH=/mnt/data/xdev-cache/chi4/agy/scratch

for f in \
  "$SCRATCH/mutant_A_tight_mass_569_500.lean" \
  "$SCRATCH/mutant_B_support_edge_22_5.lean" \
  "$SCRATCH/mutant_C_digamma_6terms.lean" \
  "$SCRATCH/mutant_D_empty_riemann_sum.lean"
do
  echo "============================================================"
  echo "MUTANT: $(basename "$f")"
  flock "$LOCK" taskset -c 2,3 nice -n 19 timeout 900 "$LC" "$f" 2>&1
  echo "MUTANT_EXIT_CODE=$?"
done
