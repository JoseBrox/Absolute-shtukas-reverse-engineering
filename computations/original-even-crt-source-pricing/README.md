# Pricing the original even clipped CRT block

This directory accompanies the [fixed-role exact minimum](../../research/foundations-rebuild/exact-fixed-role-price-and-native-mixed-lower.md) and [cycle pricing and the cheaper all-depth witness](../../research/foundations-rebuild/unrestricted-native-cycle-pricing-and-a-cheaper-twenty-digit-graph.md). It uses the two **unchanged** upstream FI and FH checker files in their own computation directories, not rewritten local copies. Neither replay changes the working tree or invokes a manuscript build.

Use a local Git checkout containing immutable original commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`. Run from this directory using Python 3 (standard library only), with that checkout substituted for `STOCK_CHECKOUT`:

```sh
STOCK_CHECKOUT=/path/to/original/checkout
FH=../original-clipped-sheet-pair-classification/verify-graph-rosters.py
FI=../original-crt-roster-2221-obstructions/verify-even-depth.py
python3 -I verify.py "$STOCK_CHECKOUT" "$FH"
python3 -I verify-cycle-pricing.py "$STOCK_CHECKOUT" "$FI" "$FH"
```

Compare stdout byte-for-byte with `expected-output.txt` and `expected-output-cycle-pricing.txt` respectively. Both runs must exit zero with no stderr. The exact upstream assets must include their original final newlines. The first replay checks the fixed-role minimum, its all-depth profile and an analytic necessary mixed-line lower. The second checks the exact two-prime minimum, the mixed-count relaxation and one literal lower-volume graph retaining the twenty-digit loss. Neither replay certifies an unrestricted joint optimum.
