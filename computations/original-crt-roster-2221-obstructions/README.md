# Exact original-roster obstruction at 2221

These Python standard-library replays use a read-only stock checkout containing commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`. Run from the repository root, with `STOCK_CHECKOUT` set to that checkout. No extra solver or determinant factorization is required.

```sh
python3 -I computations/original-crt-roster-2221-obstructions/verify.py "$STOCK_CHECKOUT"
python3 -I computations/original-crt-roster-2221-obstructions/verify-even-depth.py "$STOCK_CHECKOUT" \
  computations/original-clipped-sheet-pair-classification/verify-graph-rosters.py
```

The expected transcripts are `expected-output.txt` (1,519 bytes) and `expected-output-even-depth.txt` (548 bytes). The second replay parses the accepted, unchanged FH roster checker as input data only; it does not execute it. That prerequisite is the FH file `computations/original-clipped-sheet-pair-classification/verify-graph-rosters.py` (9,778 bytes, SHA-256 `a399561f4cf00ad62f21b5220ac24661d52c98c09b8ef228be5f6332e0bac381`). The first replay contains its own exact byte-valued copy of the four FH role strings and independently constructs every relevant raw target.

The [sharp first-digit rank and triple-content proof](../../research/foundations-rebuild/sharp-2221-ranks-and-one-content-one-original-triple.md) verifies both frozen allocations on the actual uncut blocks. The [even observed block's exact all-depth result](../../research/foundations-rebuild/exact-all-depth-even-crt-loss-on-the-original-word-cylinder.md) is on the **unchanged** even FH graph only. The odd triple's all-prime completion is local to that triple. Neither complete allocation is all-prime uncut exact, and no real-price comparison is stated.
