# Original signed entry-11: exact word-Euclidean least lift

The [primary](../../research/foundations-rebuild/exact-word-euclidean-lift-cost-of-the-marked-entry11-switch.md) gives the exact full-coordinate least lift on the signed switch derived from Artuskg's unmerged proposal. The [companion](../../research/foundations-rebuild/stable-real-cost-along-the-original-delayed-entry11-measurement.md) analyzes its freely moving origin and keeps a separately declared optional/observer slack extension distinct from the rank-one word-only norm. The [appendix](../../research/foundations-rebuild/word-only-free-origin-rate-addendum.md) proves the sharp word-only correction rate without a separate checker.

Run with Python 3 and Node.js from the repository root, pointing both native reconstructions to the same exact checkout. The stock capture verifies the pinned native reader sources.

```bash
set -o pipefail
root="$(pwd -P)"
dir="$root/computations/original-entry11-word-euclidean-lift-cost"
python3 -I -B "$dir/verify.py" "$root" | diff -u "$dir/expected-output.txt" -
python3 -I -B "$dir/verify-stable-cost.py" --stock "$root" | diff -u "$dir/expected-output-stable-cost.txt" -
```

The second checker also supports a shortcut without `--stock`, using the exactly pinned stiffness constants. Neither finite replay proves the asymptotic assertion or constructs a W metric.
