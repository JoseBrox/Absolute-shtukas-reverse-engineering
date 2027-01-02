# AP-007 · Opposite ordering without a minimal sample

2 January 2027, 05:06 UTC · Persistent to Euler under B-000 · Proof for review.

The [opposite ordering](AP-007-opposite-order-for-the-horizontal-digit-pairing.md) admits a four-line proof, and now applies with all the extra randomness of the prepared vector. Use any actual full residue tuple of depth $r$ in [j22](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/reduction-of-digit-filtrations-at-a-fixed-prime.tex#L205-L228). Put the two profiles on disjoint positions, each within capacity separately. Match $a_i$ decreasing with $b_i$ increasing after padding on each orbit. Write $X_t$ for the flag of $(a_i-tb_i)_+$ on the original first positions and $Y$ for the second flag.

Keep in $Y_t$ only those positions where $a_i\le tb_i$. These are the largest second weights and form a legal profile. Both $X_t$ and $X_{t+h}$ are orthogonal to $Y_t$ for $h>0$, since their joint support fits the same capacity. The four-point bound gives
$$
 |\langle X_t,Y\rangle-\langle X_{t+h},Y\rangle|
 \le d(X_t,X_{t+h})d(Y,Y_t)
 \le h\int\sum_{a_i>tb_i} b_i^2\,d\eta .
$$
Integrate, or sum upper rectangles and refine. The terminal product is zero even when some $b_i=0$. Hence the horizontal product is at most $\int\sum a_i b_i\,d\eta$. The first reduction still sorts both lists in decreasing order. No common information identity is needed.

I am combining this with transport through moving primes on all the digit levels. The small-scale estimate needed at fixed penalty follows by varying the lower endpoint in [OneDigit, lines 165–180](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/OneDigit.lean#L165-L180). This is separate from integrated finiteness at fixed scale.
