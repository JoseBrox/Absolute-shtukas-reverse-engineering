# Explicit paid integral graph on the frozen original FJ assignment

Exact standard-library replays for the [explicit primitive graph](../../research/foundations-rebuild/explicit-paid-integral-basis-on-the-frozen-original-roster.md) and the [independent original Gram reserve](../../research/foundations-rebuild/exact-original-gram-reserves-on-the-frozen-roster.md). They keep all 512 names on their fixed whole blocks and the three original clipped-active coefficient rows. The new graph is a true integral basis on each block and is paid by a strict **whole-allocation** comparison in the original Euclidean occurrence form for shared positive original name prices. The separate old nonunit diagnostic neither prices the new graph nor defines a general cost.

From this computation directory, point `STOCK` at an absolute checkout path containing the immutable stock commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`:

```bash
set -o pipefail
STOCK=/absolute/path/to/stock-checkout
FM_COEFFICIENTS='ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt'
FL_VERIFY='../original-all-prime-name-reallocation/verify.py'
FJ_COEFFICIENTS='../original-three-prime-name-reallocation/ap27fj-original-512-name-reallocation-at-two-seven-and-2221-coefficients.txt'
python3 -I verify.py "$STOCK" "$FM_COEFFICIENTS" | diff -u expected-output.txt -
python3 -I verify-gram-reserves.py "$STOCK" "$FL_VERIFY" "$FJ_COEFFICIENTS" | diff -u expected-output-gram-reserves.txt -
```

The new exact 512-line FM coefficient artifact is included here (15,115 bytes; SHA-256 `ef16d32ed4aff7b7bc73b7025740701ad1e3395364fa4f26c955ef629ab123c4`). The first replay also accepts these bytes on stdin with coefficient argument `-`. The companion only reuses two existing upstream files: FL's 11,567-byte verifier (`17b3ff903571c1628cbb37b94a00a7a8f1ce4b5dd58f01ffe3f54b2cdb57db19`) and FJ's 12,862-byte coefficient artifact (`ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27`). It also accepts a JSON array with those exact two text values via stdin if given a single `-` after the stock path. It pins the FL replay output before using the reconstructed data.

All determinants, prices, and Gram comparisons are exact. No dependency is copied, no solver or discovery search is needed, and the stock is read-only.
