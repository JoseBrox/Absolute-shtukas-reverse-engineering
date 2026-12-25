# Exact all-prime content on the frozen original FJ reallocation

Replays for the [primary article](../../research/foundations-rebuild/one-integral-basis-on-the-frozen-original-reallocation.md) and its [independent companion](../../research/foundations-rebuild/three-primitive-relative-tensors-with-fj-clip-fixed.md). On the exact FJ assignment, five signed integral determinant coefficients certify content one on each true raw target, with the three full clipped-active integer rows unchanged. The primary calculates signed coefficients; the companion also gives an independent observed-block selector set and reconstructs the raw bases by a maximal-minor gcd. Neither replay materializes the full finite tensor or the final Smith-contracted graph.

From this computation directory, point `STOCK` at the absolute path of a checkout containing the immutable stock commit `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e`:

```bash
set -o pipefail
STOCK=/absolute/path/to/stock-checkout
FJ_COEFFICIENTS='../original-three-prime-name-reallocation/ap27fj-original-512-name-reallocation-at-two-seven-and-2221-coefficients.txt'
python3 verify.py "$STOCK" | diff -u expected-output.txt -
python3 verify-primitive-relative-tensors.py "$STOCK" "$FJ_COEFFICIENTS" | diff -u expected-output-primitive-relative-tensors.txt -
```

The companion accepts the identical FJ bytes on stdin if its coefficient-file argument is `-`. The file is the existing FJ release asset, not a second copy: it contains 512 original lines and 12,862 bytes, with SHA-256 `ce8ed15a8c57fc73c51d67399c4f5d02d8f1f291ac40d08a01e54f1c4f17db27`. The primary independently reconstructs those same bytes. Both checks use only the Python standard library and read the pinned stock without changing it.

The conclusion is existence of one simultaneous integral basis with the original clipped image unchanged. It does not assert that FJ's previous small graph works at all primes, report new small coefficients, or supply a real price.
