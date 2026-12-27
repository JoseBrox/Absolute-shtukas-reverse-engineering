# The marked modulo-four branch in the published frame

This is a consequence of **@artuskg**'s [cut-descent contribution (#72)](cut-descent-on-the-signed-word-quotients.md), §4 (SD4), equations (6)–(8). The published CHAIN45 completion has \(\epsilon=0\). Its single-stopping-count central limit for the universal cut-compatible quotient is therefore \(373/1876\), rather than \(341/1876\); it still falls short of the original \(1/4\). When the number of required stopping counts tends to infinity, the limit remains \(341/1876\).

## Exact calculation

Use the [CHAIN45 checker at 540c04cd](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/540c04cd93488258cf1023d8cbe32976c2393401/research/foundations-rebuild/check-or3-source-column-chain45.js) and its ROBUST42 and routing41 predecessors from the same directory and commit. Supply the intrinsic-comparison stock from [c0f393b9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison), whose individual Git blob pins are checked by routing41. The SHA-256 values for the three source files in that order are:

    16e98a7fb71fc767f8671518f37f790e3073266e1f40648d1fc12a4526b8f9dc
    7151c72dc69bcd5285f93a6a778127ef4875258d59717cb2e3b4292d1a33e0a0
    ab86b02bf63e59b6a7cb62325d9c9a31393d2c680ece90869d16759de0a1fa1d

In a temporary copy of CHAIN45, insert the following lines before the unique certificate return beginning ' return {rows:n,rawRank:48'. Add 'epsilon303,' as its first returned property. Run that copy with the original three arguments in the existing order.

    const rows303 = deq.filter(([p, y, A]) => p === 7n && A[303] === 7n);
    if (rows303.length !== 1) throw Error("not the unique marked axis");
    const eta303 = rows303[0][1];
    const epsilon303 = eta303.slice(277, 309).map(v => Number((v % 4n + 4n) % 4n));
    if (epsilon303.length !== 32 || epsilon303.some(v => v !== 0))
        throw Error("published frame bit is not zero");

The existing signed-axis test verifies over the integers that the evaluation on scaled columns is exactly \(7e_{303}\). Those columns are \(d_i f_i\) with all \(d_i\ne0\) and \(d_{303}=7\). Dividing the evaluations gives \(\delta_{i,303}\) on the primitive frame; its unimodularity identifies the witness with the dual vector \(\eta_{303}\). The extracted 32 entries, indexed 277 through 308 in the physical stock, all reduce to zero modulo four. This is a fixed-frame computation, not a proof of independence from the choice of completion. The full original replay retained 786,264 route checks, 70 named tests and 140 strict tests.
