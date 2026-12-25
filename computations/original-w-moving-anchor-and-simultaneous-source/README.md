# Exact checks for the original moving W anchor and simultaneous source

Replays for the [inherited directional output quotient](../../research/foundations-rebuild/inherited-anchor-quotients-on-the-original-nonnested-moving-w-comparison.md) and the [simultaneous-source companion](../../research/foundations-rebuild/identical-right-source-and-the-simultaneous-full-lift-angle.md). On the exact original EX/FG held output, the first checks the real Schur identity with one common neutral and the literal excluded-word coefficient. The second checks the exact original right threshold identity word by word, the left-collar bounds, and the simultaneous-source least-Gram identity.

From this computation directory, point `STOCK` at an absolute checkout path containing the immutable W commit `a15c06d1d6b1f96e61b7942ed9d9d34381403875`:

```bash
set -o pipefail
STOCK=/absolute/path/to/stock-checkout
python3 -I verify.py | diff -u expected-output.txt -
python3 -I verify-simultaneous-source.py "$STOCK" | diff -u expected-output-simultaneous-source.txt -
```

The primary is standalone. The companion reads the original W text from that pinned Git object and verifies SHA-256 `23500ac643ad78f3c61a31a877abf1d0883812a22057a87634ac421b3f22a8b1`. Both use only standard-library Python. Numerical algebra controls are exact, but do not construct a faithful real model, supply an uncapped angle bound, or equate simultaneous-source comparison with independently passed pair tests.
