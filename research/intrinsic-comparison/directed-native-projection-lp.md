# The actual directed balanced projector array: full LP and a surviving prime escape

The \(L=2\) adjacent-interaction test of the cyclotomic balanced bit atlas names increasing-endpoint parity projections. On the true split-word rank-sixteen ambient, take their six directed versions, all pairwise commutators, and the six-edge constraint. This note solves the simultaneous affine refinement constraint for those actual projections, computes the native Smith factors of the entire commutator array, and gives a genuine inherited countermodel even if every nonzero commutator factor is required to remain a unit. The restriction to the given directed projections is essential; reverse complements and the full two-sided block-projection gate are not included.

## 1. Exact native matrix support and a simultaneous LP

At each prime use an actual no-carry split native word ambient, with affine word residue \(R(b)=a+\sum_i t_i b_i\), and fixed invariant word coordinates. Use the same ordered sites \(1<2<3<4\) at all places. The actual increasing-endpoint projection \(P_{ij}\) for \(i<j\) is the identity on the fiber with both endpoints positive, zero with both negative, and in a zero-center fiber:
\[
  b_S\longmapsto b_S+b_{S-i+j}\quad (i\in S,\ j\notin S),\qquad
  b_{S-i+j}\longmapsto0 .
\]
This is exactly projection onto the high parity line along the higher second-bit coordinate in that fiber. Its sole off-diagonal homogeneous coefficient is \(z^{t_j-t_i}\), independent of the spectator word. Thus all six are actual native graded idempotents precisely when \(t_1\le t_2\le t_3\le t_4\); their images and kernels then split, with unit Smith in every grade. The direction is part of the actual chosen complement.

Under exact affine refinement, write the normalized offset slopes as \(u=(t'-mt)/(m-1)\). Then \(\|u\|_1\le1\) and on each contiguous block of equal old slopes \(u_i\le u_j\) for \(i<j\). There are no additional constraints for strict old inequalities: the total change in a slope difference is at most \(m-1\), less than its first positive scaled unit. In pure-bit word tensors these conditions are also sufficient, by realizing each sign of \(u_i\) on the appropriate named bit residual after choosing \(m-1\) to clear denominators.

For a proposed shrink in direction \(d=c-b\) the exact LP maximum of \(d\cdot u\) is
\[
  \max\left(0,\ \max_{J\ {\rm suffix\ of\ a\ tied\ block}}
             \frac{\sum_{i\in J}d_i}{|J|},\
               \max_{J\ {\rm prefix\ of\ a\ tied\ block}}
             \frac{-\sum_{i\in J}d_i}{|J|}\right).                     \tag{1}
\]
Indeed the positive part of a monotone block decomposes as nonnegative suffix indicators, and its negative part as nonpositive prefix indicators. This is an additive \(\ell^1\) decomposition. Each normalized prefix/suffix itself satisfies the monotone inequalities and global budget, proving the upper bound and equality. This completely solves the directed projection LP at each prime, with a **simultaneous finite denominator**: all vertices needed for (1) have denominators dividing \(12\), so any sufficiently large \(m\equiv1\bmod12\) serves simultaneously for every finite set of activated primes and local maximizers. If the local multipliers are flexible powers of \(p>3\), an even power is \(1\bmod12\). No individual arithmetic labels are changed. This solves the geometric refinement of the actual directed operation supports; an additional genuine array can shrink the feasible cone.

## 2. Native commutator Smith array

Fix a triple \(i<j<k\); the fourth site is a spectator. A common-sink commutator \([P_{ik},P_{jk}]\) vanishes. The chain commutator \(P_{jk}P_{ij}-P_{ij}P_{jk}\) and the common-source commutator \(P_{ij}P_{ik}-P_{ik}P_{ij}\) vanish at local occupancies zero and three. At occupancy one they take the source \(b_i\) to \(b_j+b_k\) and \(b_j-b_k\), respectively, with other inputs zero. At occupancy two, in the notation \(b_{ij},b_{ik},b_{jk}\), both send
\[
                   b_{ij}\mapsto-b_{jk},\qquad
                   b_{ik}\mapsto b_{jk},\qquad b_{jk}\mapsto0 .
\]
These identities follow by applying the displayed physical projections, before any reduction. In each nonzero sector the rank is one. Its exact root Smith exponent in either case is \(t_j-t_i\): at occupancy one the two coefficients have exponents \(t_j-t_i,t_k-t_i\); at occupancy two those two exponents occur in the reverse order. Thus on rank sixteen each of those two commutators has four equal finite Smith exponents \(t_j-t_i\) (two spectator states). Disjoint edge projections commute.

It follows that requiring **all** the unit commutator comparisons in this directed family (an enlargement of the single adjacent calculation in the atlas) is exactly the added condition \(t_1=t_2=t_3\le t_4\). It does not identify the last slope. The LP on this unit-commutator chamber just adds \(u_1=u_2=u_3\); if the last slope is tied use also \(u_3\le u_4\). In (1) replace the first three sites by a three-site block variable with weight three and direction the sum of their directions. In particular with last slope distinct, concentrating the whole budget on the fourth site is feasible. A mixed *different* probe, such as the fourth-coordinate block projection of \(P_{i4}\) restricted to the \(i\) line, would instead force that last gap to vanish if required to remain unit-native. It is not a commutator and is not included in this restricted test.

## 3. The actual six-edge primitive image can still escape

Give only the last site moving grades; start at a fresh \(p\ge5\) with its zero/one residuals \((0,1)\), the other sites ordinary. At \(N\to mN\) let its zero residual become \(m\alpha_0+(m-1)\) and its one residual \(m\alpha_1\). Their difference stays one. Every actual site/pair/word identification inherits without any carry, since only that one site contributes a nonzero offset. The slopes are always \(0,0,0,1\). Hence all six prescribed projections are actual integral idempotents and **every** nonzero commutator entry just computed is unit-native. In particular this is not the common relative twist, wrapped-frame mismatch, or an arithmetic inequality that checks only the degree-zero commutators.

Work in the actual weight-three vacancy sector of the six parity cuts. Write \(w_i=b_{\widehat i}\) for the word with its only zero at site \(i\). The common \(v=\sum_i w_i\) lies in every positive parity cut: on edge \(ij\) the two complementary vacancy coordinates are pinned, and \(w_i+w_j\) is the move line. Its saturated native generator has coefficient one at the least-residue homogeneous \(w_4\), and coefficient \(z\) on the other three coordinates. It lies in all six actual saturated cuts because its generic line does and it is integral. Consequently, on the true kernel of \(A_0(x)=\sum_e x_e\), taking the \(w_4\) coordinate of the six \(x_e\)'s maps onto the whole integral sum-zero relation: for any such tuple use copies of that common primitive generator. This works over the actual root DVR, before reduction.

Define \(P_0\) in the invariant word bases by taking oriented differences of those \(w_4\) coefficients in the six entries and sending each to the top word \(1111\) in the same ambient. Its homogeneous factor is \(z\), since the top has residual exactly one above \(w_4\). At \(p\ge5\) the pair difference image of the sum-zero relation is primitive by division by six, so the resulting genuine primitive price is five copies of \(R_N/(z)\). Every edge participates; there is no separate root branch. The operation has the fixed generic word map and fixed real metric. Introducing fresh primes with starting orders comparable to \(\log p\), and diluting older places by actual refinements, gives the bounded escaped first-layer price of the earlier nested examples. The projection data, the full listed commutators and all inherited pair comparison maps obey the stronger native conditions above. Inherited opposite complements or native two-sided unit block projections on a spanning tree would prevent it.

**Checks.** Companion `directed_native_projection_lp.py` enumerates the tied-block optimization exactly, verifies every displayed three-site commutator on the genuine integer word presentation, computes its native Smith factors, and checks the actual marked vacancy kernel-output before, during and after its single charged grade. The infinite prime tower follows from the same inherited-grade argument, not extrapolation.

[Exact checker](../../computations/directed_native_projection_lp.py) · [Two-sided projection criterion](../../checkpoints/CP-222-native-anchors-and-determinant-cup.md).
