# Exact replay: the original 469-row single-identity scan

This optional AP27DF supplement checks 256 literal identities in the four disjoint original receiver groups. The group receipts classify each named coefficient and spectator order. The proof, not sampling finite depths, gives the all-depth output criterion. No combinations are checked.

Use Bash, Git and Node.js. The replay can take several minutes. Supply a **read-only project checkout** whose four files below have their exact bytes at [public stock revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e) and whose Git object store can read the [native stock revision](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c0f393b98f966e9a48aa042d21852684ad008264). Do not switch or modify the checkout. The script's one argument is the root of that checkout, not the computation directory.

```bash
set -o pipefail
PINNED_PROJECT_CHECKOUT=/path/to/read-only/project-checkout
node verify.js "$PINNED_PROJECT_CHECKOUT" | diff -u expected-output.txt -
```

Files read from `research/foundations-rebuild/` in that checkout:

| Original file | Git blob |
| --- | --- |
| `check-or3-nonconstant-source-cut46.js` | `31c58488d74c56b5d96fe96aceccf2cdf3877757` |
| `check-or3-source-column-chain45.js` | `79fe6dd44bd95446fdd2ab689bd83a3f70f4c369` |
| `rebuild-or3-repair-robustness42.js` | `0dd8ba279b30ea019bf526e14f6d821315482851` |
| `rebuild-or3-routing41.js` | `4005dc3175af88dd566d20477c1164f832d1f42c` |

These unchanged native inputs come from `research/intrinsic-comparison/` via read-only `git show` at the native stock revision:

- `sixteen-letter-adjoint-compatible-incoming-and-outgoing.js`
- `sixteen-letter-adjoint-compatible-W-incoming-extension.js`
- `sixteen-letter-primitive-outgoing-on-the-blind-lattice.js`
- `sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js`
- `sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js`
- `sixteen-letter-eight-donor-complementary-transpose.json`

Do not substitute regenerated or checkout-dependent native data. The expected stdout is the accepted exact transcript. See the [optional appendix](../../research/foundations-rebuild/single-identity-independent-receiver-exhaustion.md) for the unchanged quotient, the single-name criteria and their limited scope.
