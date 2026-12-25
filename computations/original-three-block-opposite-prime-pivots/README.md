# Opposite-prime pivots and the original six-exchange census

This directory accompanies the [all-allocation result](../../research/foundations-rebuild/opposite-prime-pivots-exclude-every-original-clipped-reallocation.md) and the [independent supporting six-exchange census](../../research/foundations-rebuild/six-exchange-census-and-joint-uncut-seats.md). Both replays read the immutable original stock from the supplied Git checkout; neither changes the checkout.

Use a local checkout containing commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e` of the original project. The primary replay uses Python 3 and SymPy (verified with 1.14.0). The companion uses Python's standard library. Run from this directory, substituting the original stock checkout path:

```sh
STOCK_CHECKOUT=/path/to/original/checkout
python3 -I verify.py "$STOCK_CHECKOUT" six-exchange-witness-census.json
python3 -I verify-six-exchange-census.py "$STOCK_CHECKOUT"
```

Compare stdout byte-for-byte with `expected-output.txt` and `expected-output-six-exchange-census.txt`, respectively; both runs should exit successfully with empty stderr. The exact JSON input includes its final newline. The primary verifies this census as input; the companion independently recomputes the supporting census and checks its exact seat-certificate digest. The larger no-go is a pivot argument, not an extrapolation from that census.
