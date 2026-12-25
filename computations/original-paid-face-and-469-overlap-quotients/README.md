# Exact replay: the original paid face and 469-row overlap

This same-landing bundle accompanies **Overlapping quotients on an original paid marker face** and **Graph and bridge quotients on one original 469-row grade**. Use Bash, Python 3 (standard library only), and Node.js. The second replay is substantially slower.

Give Node a read-only project checkout whose listed original checker files match tree `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e` and whose Git object store can read stock commit `c0f393b98f966e9a48aa042d21852684ad008264`. The current checkout need not be switched or modified: it is the stock paths and the exact original bytes that matter.

```bash
set -o pipefail
python3 verify.py | diff -u output.txt -
node verify-469-overlap.js "$PINNED_PROJECT_CHECKOUT" | diff -u output-469-overlap.txt -
```

The companion reads these unchanged files under `research/foundations-rebuild/`:

- `check-or3-nonconstant-source-cut46.js` (Git blob `31c58488d74c56b5d96fe96aceccf2cdf3877757`; its SHA-256 is checked by the verifier).
- `check-or3-source-column-chain45.js` (Git blob `79fe6dd44bd95446fdd2ab689bd83a3f70f4c369`).
- `rebuild-or3-repair-robustness42.js` (Git blob `0dd8ba279b30ea019bf526e14f6d821315482851`).
- `rebuild-or3-routing41.js` (Git blob `4005dc3175af88dd566d20477c1164f832d1f42c`).

Its redirected native reads come from `research/intrinsic-comparison/` at the pinned stock commit, through read-only `git show`. Preserve these six stock filenames there:

- `sixteen-letter-adjoint-compatible-incoming-and-outgoing.js`
- `sixteen-letter-adjoint-compatible-W-incoming-extension.js`
- `sixteen-letter-primitive-outgoing-on-the-blind-lattice.js`
- `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js`
- `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js`
- `sixteen-letter-eight-donor-complementary-transpose.json`

The original blind chain does not read the optional routing-control JSON. Do not substitute regenerated checker files or checkout-dependent stock. Both expected stdout files are byte-identical to the accepted transcripts. The finite controls check the literal matrices and raw identities, not the native W score laws or a common W realization.
