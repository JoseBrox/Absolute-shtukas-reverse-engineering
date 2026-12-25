# Exact replay: a third receiver on the original 469-row grade

These two checkers accompany both AP27DF articles. Use Bash, Git and Node.js. The replays can take several minutes. Supply a **read-only project checkout** whose four files below have their exact bytes at [public stock revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e) and whose Git object store can read the [native stock revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c0f393b98f966e9a48aa042d21852684ad008264). The checkout does not need to be switched to either revision. The argument to each script is the root of that checkout, not the computation directory.

```bash
set -o pipefail
PINNED_PROJECT_CHECKOUT=/path/to/read-only/project-checkout
node verify.js "$PINNED_PROJECT_CHECKOUT" | diff -u expected-output.txt -
node verify-e127-alias.js "$PINNED_PROJECT_CHECKOUT" | diff -u expected-output-e127-alias.txt -
```

Files read from `research/foundations-rebuild/` in that checkout:

| Original file | Git blob |
| --- | --- |
| `check-or3-nonconstant-source-cut46.js` | `31c58488d74c56b5d96fe96aceccf2cdf3877757` |
| `check-or3-source-column-chain45.js` | `79fe6dd44bd95446fdd2ab689bd83a3f70f4c369` |
| `rebuild-or3-repair-robustness42.js` | `0dd8ba279b30ea019bf526e14f6d821315482851` |
| `rebuild-or3-routing41.js` | `4005dc3175af88dd566d20477c1164f832d1f42c` |

Both scripts obtain the following unchanged `research/intrinsic-comparison/` inputs by read-only `git show` at the native stock revision:

- `sixteen-letter-adjoint-compatible-incoming-and-outgoing.js`
- `sixteen-letter-adjoint-compatible-W-incoming-extension.js`
- `sixteen-letter-primitive-outgoing-on-the-blind-lattice.js`
- `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js`
- `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js`
- `sixteen-letter-eight-donor-complementary-transpose.json`

Do not substitute regenerated checker files or checkout-dependent native data. The accepted transcripts are literal. The controls verify the original physical dual evaluations, named row supports, and finite arithmetic and scoring checks, not a realization of W or an arbitrary-cut theorem.

- [A third physical receiver on the unchanged counted 469-row grade](../../research/foundations-rebuild/independent-third-receiver-on-the-unchanged-469-grade.md)
- [The original e127 overlap is a third lift, not a third independent reading](../../research/foundations-rebuild/the-actual-e127-third-lift-and-bridge-obstruction.md)
