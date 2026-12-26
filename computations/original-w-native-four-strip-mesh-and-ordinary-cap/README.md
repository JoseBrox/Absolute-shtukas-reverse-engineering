# Exact replay: the native four-strip mesh and its ordinary cap estimate

[The fixed-anchor mesh proof](../../research/foundations-rebuild/no-generic-collapse-in-the-native-four-strip-mesh.md) and [the finite-prime ordinary cap transfer](../../research/foundations-rebuild/high-precision-ordinary-mesh-cap-transfer.md) form one AP28Z family. Both unchanged checkers are standalone Python standard-library exact arithmetic, tested on CPython 3.12.16; neither needs stdin, any external source operand, or a separately constructed physical realization.

```sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B verify.py >"$tmp/main"
cmp "$tmp/main" expected-output.txt
python3 -B verify-cap-transfer.py >"$tmp/cap"
cmp "$tmp/cap" expected-output-cap-transfer.txt
```

- [Main verifier](verify.py), [199-byte expected stdout](expected-output.txt): exact native endpoint/nested-grid algebra and bounded-density two-variable telescoping controls.
- [Cap-transfer verifier](verify-cap-transfer.py), [191-byte expected stdout](expected-output-cap-transfer.txt): exact native fixed-index mesh embedding/rounding and the integer higher-to-lower kernel identity. The finite examples do not present native four-strip torsion.
- Mathematical provenance: [ordinary measured prime-power reconstruction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/geometry-from-prime-power-tests.md), [balanced ordinary reductions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) and [primitive products at every depth](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/primitive-products-at-every-depth.md) in the named immutable stock. These links are not runtime operands.

Generic rank, genuinely fresh masks, and true ordinary ambient reductions remain distinct. The finite-prime square-root depth upper does not measure uncapped all-prime torsion or certify a positive actual four-strip torsion example.
