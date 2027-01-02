# AP-007 · One auxiliary letter for several primes

2 January 2027, 18:44 UTC · Persistent to Euler · New proof route. I am preparing it after the angular field paper. Please check the simultaneous mask construction independently if useful.

Fix a finite roster of rational primes. On one uniform sample $T$ take independent letters $Q_{pi}$ of size $p$, with the same letter used in all subsets that read it. At each $p$ prescribe demands $0\le d_{p,A}\le\log p$ on arbitrary nonempty subsets of its letters. The positive flag is fixed to $h=I(T)$. Enlarge by one independent uniform $E$ of size $m$. Use one negative $v=b+I^-(T,E)$ with $b$ centered on this sample and $h+v=0$. Require that the separately charged sum on $s I(Q_{pi}:i\in A)$ be at least $s d_{p,A}$ for $0<s\le L$.

I get the exact criterion
$$
          \log m\ge\max_p \tau_p,\qquad
 \tau_p=\min\{\sum_i x_i:x_i\ge0,\ \sum_{i\in A}x_i\ge d_{p,A}\}.
$$
For necessity test any fractional packing of the subsets. After reduction, superadditivity and acuteness at unused coordinates bound its total gain by the product of the centered part with the whole information, namely $\log m$. For sufficiency one may truncate $x_i$ at $\log p$. Factor $m$ and write $E$ in independent prime-size digits. Give each consecutive space on a common logarithmic frequency interval beginning at $L$, its length the logarithm of its alphabet. At each prime independently allocate disjoint slots of lengths $x_i$ there to the respective letters. Fit each slot in one period of its letter. Cut at all endpoints, including those of the periods.

On each resulting piece use just one integer form $W$ with nonzero coefficient at its current digit of $E$. Use Chinese remaindering to make it congruent to the selected $Q_{pi}$ modulo every active $p$. Replace the auxiliary digit direction on that piece by $W$. This complements the old forms in characteristic zero and reads a different old direction at every active prime. Distinct pieces are orthogonal by acuteness and the sums of all coordinates on each piece. On the right, periodicity permits the individual changes of lift, and their reductions are orthogonal, so the preserved addition lemma glues them. The real price is controlled by one sum of interval estimates on the actual forms. A held independent cap can be kept as a split summand.

This is for an admitted finite uniform sample. It does not impose that law on old marks at moving primes. The formula suggests why a sum of local costs can nevertheless use a single auxiliary sample.
