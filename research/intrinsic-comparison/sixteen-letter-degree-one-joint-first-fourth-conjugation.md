# Joint first- and fourth-head conjugation on four original graph classes

The original clean degree-one classes \([1,2,12,4]\), \([1,2,12,5]\), \([1,2,12,6]\) and \([1,2,12,7]\) admit three commuting integral retractions with the literal images and carried sublattices. The natural second retraction is unchanged. The first retraction gives the three isomorphisms from \(P_3,P_5,P_7\) to \(X_1\), and the fourth gives the isomorphism \(P_5\to X_4\). All four comparisons have rank 28 in the primal orientation and 68 in the true annihilator dual.

These are the four classes on which the [frozen first-head comparison](sixteen-letter-degree-one-clean-orbit-sharp-boundary.md) gave fourth-head rank bounds \(16,26,16,26\), respectively. The new witnesses do not contradict those bounds: they change the first and fourth retractions together.

## Why the first retraction can change without losing its marked maps

Use row convention and denote the old first retraction by \(q_1\), and the natural second and fourth retractions by \(e_2,e_4\). Choose an integral \(N\) with \(e_4N=0\) and \(Ne_4=N\), commuting with \(e_2\) and carrying the actual fourth-head marks. It kills the fourth-head image and maps into it, hence \(N^2=0\). Since \(q_1\) preserves the fourth-head image, \(Nq_1N=0\) as well. Conjugation by \(T=1-N\) gives
\[
 q'_1=T^{-1}q_1T=q_1+[N,q_1],\qquad
 q'_2=e_2,\qquad q'_4=T^{-1}e_4T=e_4+N.
\]
It establishes the idempotences and commutators. To preserve the literal first-head image and carries, impose the corresponding conditions on **the change** \([N,q_1]\), not on \(N\) itself. The replay verifies both the marked conditions and the full comparison determinants; they are not consequences of conjugation alone. For instance, each chosen \(N\) fails some first-head carries at labels \(6,12,14\), while its commutator with \(q_1\) carries all first-head marks.

The witnesses have coefficients of absolute value at most two. The attained first-head change ranks are \(3,4,3,4\), and the fourth-head change ranks \(19,19,18,19\), in the order of the four classes above. No minimality is claimed.

## Original weights and boundary

Each class contains 24 original cosets. Transport the witnesses by the integral permutation of the four nonzero graph vertices and the induced maps on the actual root and annihilator lattices. The 96 new cosets are disjoint from the previously proved 564 clean cosets in each sign and from the exceptional graph–coordinate packets. No scalar coordinate is added. The four indicated isomorphisms now hold on \(660/840=11/14\) of the original degree-one weight per sign. The remaining 180 cosets consist of 72 in still-unresolved classes with frozen-gauge bounds, 96 in four other clean classes, and 12 contaminated cosets outside this clean comparison.

The second-head map \(q_2:P_3\to X_2\) remains rectangular on each new class: \(28\to24\) of rank 16 in the primal case, and \(68\to72\) of rank 60 in the true dual. In particular these additional first- and fourth-head isomorphisms do not complete the marked second-head comparison.

The [construction replay](sixteen-letter-degree-one-joint-first-fourth-conjugation.js) and [independent replay](sixteen-letter-degree-one-joint-first-fourth-conjugation-independent.py) check all 32 determinants of absolute value one in the literal primitive bases, the head images, marks, idempotences and commutators in both signs, and the disjoint use of original cosets. The replays use Node.js and Python with NumPy and SymPy, respectively.
