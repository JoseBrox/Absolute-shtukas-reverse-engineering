# CP-029 — Outer divided residues and updated parallel Kummer work

**Track:** F0.5c. **Status:** outer obstruction on a substantial new range of stencil orders; dense-mixing work preserved with its normalization correction; GP open.

[Chapter 45](../manuscript/45-outer-mirror-divided-residues.md) divides the outer mirror stencil operator by $p^{\lfloor r/p\rfloor}$. Its reduced shift operator is $D+\sum_{j=1}^{p-1}E^j/j$. The Hasse-root character at the argument $h_1=s$ differs from all other residue arguments, and its highest surviving derivative has nonzero fractional order at a Hasse root for $1\le r\le p^2-p$. Thus the outer boundary cannot be crossed in that range, including the first characteristic-divisible orders. Combined with Chapter 42 the exact maximal capacity remains $p^{k/3}$ at $p\ge5$ dividing $c$. The script executed 8,970 divided-shift checks. Orders above the range remain open; the method is a negative test, not a net capacity gain.

The parallel [A6 checkpoint](F0-5c-A6-dense-mixing.md) has been integrated as a research record. It contains actual dense character-block constructions, an exact rank-dependent optimization budget up to fixed-field constants, and a high-rank obstruction. Its actual-base-radical correction has been imported into A4, retaining TN2 as the canonical duplicated proof, and A5's notation has been aligned. Its reported computations have not been independently rerun. No PR approval is implied.

Next: investigate genuinely different correlations or higher divided shifts, and independent geometric comparison operations rather than reoptimizing the same linear maps. Neither arithmetic cornerstone has been proved.
