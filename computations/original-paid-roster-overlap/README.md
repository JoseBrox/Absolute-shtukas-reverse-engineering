# Marked old-block support on the new paid roster

This directory accompanies the [native support lower bound](../../research/foundations-rebuild/the-marked-old-support-rank-debit-on-the-new-paid-roster.md) and [ordinary overlap upper certificate](../../research/foundations-rebuild/ordinary-overlap-certificate-on-the-two-paid-rosters.md). It uses the two **unchanged** upstream assets from their original FL and FM computation directories. No duplicate checker or coefficient file is needed here.

Use a local Git checkout containing immutable original commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`. Run from this directory using Python 3 (standard library only), with that checkout substituted for `STOCK_CHECKOUT`:

```sh
STOCK_CHECKOUT=/path/to/original/checkout
FL=../original-all-prime-name-reallocation/verify.py
FM=../original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt
python3 -I verify.py "$STOCK_CHECKOUT" "$FL" "$FM"
python3 -I verify-ordinary-overlap.py "$STOCK_CHECKOUT" "$FM"
```

Compare stdout byte-for-byte with `expected-output.txt` and `expected-output-ordinary-overlap.txt`, respectively; both runs should exit successfully with empty stderr. Keep the final newlines in the exact upstream inputs. The primary checks the actual named support lower and counts the paid FM graph. The companion verifies exact determinant content for the smaller permitted ordinary support. It does not print that support's resulting integer graph or certify its real price. Neither replay changes the checkout or invokes a manuscript build.
