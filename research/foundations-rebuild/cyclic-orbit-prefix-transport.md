# Prefix transport on the cyclic rectangular orbit

**AP-007.26r, incidence companion.** On the [actual cyclic rectangular orbit](cyclic-rectangular-orbit-common-minors.md), a common permutation preserving the coefficient prefix transports the labelled primitive images. A permutation exchanging prefix and tail positions need not do so. On one unchanged positive primitive physical slice, a fixed-type list with one primitive coefficient direction can acquire \(2^s\) independent directions, with \(s\le L_N/2\) and exact ordinary factors \(2^{|S|}\). This concerns the full incidence of a named sublist, not the limiting mixed determinant or even the rank of the full orbit image.

## 1. The original, genuinely supporting array

Use the numerical common-aperture member of the [three-pair cycle](sharp-score-transport-in-a-three-pair-cycle.md), §2, with \(a=0\). On the right, in pairwise plus/minus order, the coefficient columns are
\[
 b_{1+}=(1,2,0)^t,\ b_{1-}=e_1,\qquad
 b_{2+}=(1,1,1)^t,\ b_{2-}=e_2,\qquad
 b_{3+}=(1,0,3)^t,\ b_{3-}=e_3 .
\]
The three plus scores are \(S_1+t_j\), and the minus scores are \(S_3-t_1,S_3-t_2,S_2-t_3\). Here \(\Phi(t_j/\sigma_R)=(2/3,3/4,5/6)\). On the distinct left support use the [asymmetric original section](exact-prime-rates-for-asymmetric-marked-cuts.md), with scores \(S_1+U,S_2-U,S_3-V,S_1+V\), where \((\Phi(U/\sigma_L),\Phi(V/\sigma_L))=(5/6,2/3)\). Its columns at right label \(r\) are
\[
 c_{r1}=e_1,\quad c_{r2}=e_2,\quad c_{r3}=e_1+e_2,\quad c_{r4}=e_1+q_re_2,
 \qquad (q_r)=(2,7,7,2,2,7).
\]
Use the 24 actual columns \(B_{ri}=b_r\otimes c_{ri}\), with the original right and left scores on the actual disjoint supports. The common left aperture does not identify the different integral \(q_r\) images.

For clarity, the actual right bands \(P_1,H_{12},H_{23},Q_3\) have active labels respectively \((1+,2+,3+)\), \((1-,2+,3+)\), \((1-,2-,3+)\), \((1-,2-,3-)\). The last band's minus 1 and 2 are sourced on the original \(R_3\) graph over \(Q_3\); minus 3 is sourced on \(Q_3\). Similarly on the last left band, label 3 uses its original \(R_0\) graph over \(Q\); label 2 uses \(Q\). Equality of the corresponding truncated marginal laws is not an identification of their actual subcuts. The literal right primitive determinants are \(-1,3,3,1\); the paired left lists have determinants \(q_r,1,-1\). Neither graph can be dropped on the strength of the band ranks.

The profile is the actual supporting profile, not a marginal fit. At the common aperture the left generic flags are equal at every threshold: the rational change of \(c_{r4}\) uses only \(c_{r4}\) and \(c_{r1}\), whose named left score is higher in the same frame. The [common-minor comparison](cyclic-rectangular-orbit-common-minors.md#1-original-cuts-numerical-instance-exact-supporting-data) proves the joint derivative at this common aperture, including shifts of individual columns, by the primitive positive sections and the thin endpoint band estimate. The normalized frequencies are therefore
\[
 \rho_{ri}=\frac{d^R_r d^L_i}{6},\qquad
 d^R=(2/3,1/3,3/4,1/4,5/6,1/6),\qquad
 d^L=(5/6,1/6,1/3,2/3).
\]
In particular every frequency is positive. Write
\[
 \alpha_R=\frac13\sum_{j=1}^3\mathbb E|S_R+t_j|,
 \qquad \alpha_L=\frac12\bigl(\mathbb E|S_L+U|+\mathbb E|S_L+V|\bigr)
\]
for the supporting endpoint derivatives, with \(S_R,S_L\) denoting their respective marginal centered normals. The following construction uses this exact [AP-007.24c §4 orbit](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions), not a finite unit-minor fixture in place of it.

## 2. What the prefix-preserving subgroup transports

Put \(k_{ri}=\lceil N(\rho_{ri}+\eta_N)\rceil\) and \(L_N=\sum k_{ri}-N=o(N)\). A word in the exact type class is \(\omega=(\omega_1,\ldots,\omega_{N+L_N})\), with coefficient
\[
 C'_\omega=\bigotimes_{j=1}^N B_{\omega_j}.
\]
It retains both original score thresholds \(N(\alpha_h-\eta_N)-K L_N\), \(h=R,L\), on all \(N+L_N\) physical positions. One common permutation of those positions transports the two scores, all their paths and signs and the exact type; hence it transports the primitive cut domains and their actual reductions. It does not in general transport the coefficient prefix.

For a permutation preserving the prefix set, use the same induced permutation of its \(N\) coefficient tensor legs. This is one integral row permutation for the entire labelled array. Together with the original physical permutation, it intertwines each restricted column map. It therefore takes the raw images, their saturations and ordinary reductions to the corresponding objects, and transports the actual cumulative images if their word filters are carried along. No same-array conclusion follows from choosing a different coefficient row permutation for each column.

There is also no common classical sign-atom model which could recover this incidence from the three marginal paths. In the actual right carrier, \(P_1,R_1,Q_3\) have pairwise zero intersection by the indicated opposite pairs and their signs. Their ranks sum to \(2-a_3>1\). Their incompatibility is a fact of the original physical flags, not additional independence between scores. The transport assertion uses the actual primitive objects and their original signs.

## 3. A literal width obstruction across the prefix boundary

Let \(A=(1+,1)\) and \(B=(1+,4)\), in the array of Section 1. They have the same right column and the same-frame left scores \(S_1+U,S_1+V\). In their independent left factor the original coefficient vectors are respectively \(e_1,e_1+2e_2\), since \(q_{1+}=2\).

Choose \(s\ge1\) such that \(2s\le L_N\), \(s\le N\), \(2s\le k_A\), and \(s\le k_B\). Fix \(s\) designated prefix slots at \(A\). Reserve \(s\) pairs of tail slots, each with its two labels either \((A,B)\) or \((B,A)\). Fill every other slot identically in all words to complete the exact type. This gives a labelled list of \(2^s\) words, with identical coefficient prefixes.

These words can be tested on one common *actual* positive primitive product subobject \(D\). At the reserved positions use identical high \(S_1\) cuts on the right and left (on their respective supports), sufficiently high for both labels. On every unchanged slot choose high primitive cuts in its single original label's score frames. The high levels can be taken so that the original shifted score in each slot exceeds the corresponding unchanged orbit threshold divided by \(N+L_N\); normal tails of finite height have positive rank. Thus every listed word satisfies both original thresholds on \(D\). This is not a joint sample distinguishing \(S_1,S_2,S_3\) at the same slot. Every reserved slot uses the same frame for each of the two allowed labels.

Perform **one** common physical permutation exchanging each designated prefix slot with the first position of its tail pair. The exact type is unchanged, and the same product subobject \(D\) is fixed under these exchanges because all reserved factors are identical. In particular both actual thresholds still hold on that very same slice, not on unrelated supports. The new coefficient prefixes range independently over \(A,B\) on their \(s\) designated slots. Completing the fixed primitive columns in the other positions, including the fixed right column \(b_{1+}\), to integral bases isolates the changed left coefficient factor. Before the permutation the list has one primitive image direction over \(D\); afterwards its variable coefficient columns are exactly
\[
 v_\epsilon=\bigotimes_{j=1}^s(e_1+2\epsilon_j e_2),
 \qquad \epsilon\in\{0,1\}^s.
\]

For each \(S\subseteq\{1,\ldots,s\}\) write \(e_S\) for the corresponding coordinate basis word, with \(e_2\) at \(S\) and \(e_1\) elsewhere. The actual raw span is \(\bigoplus_S 2^{|S|}\mathbb Z e_S\) on the coefficient factor, tensored with \(D\). One inclusion follows by expanding each \(v_\epsilon\). For the reverse inclusion use the finite signed sum over all subsets of \(S\), equivalently the tensor of the differences \((e_1+2e_2)-e_1\) on \(S\). Those terms are all actual named words in the retained list. More generally, filter the list by the **recorded choice count** \(|\epsilon|\le j\), carrying this extra bookkeeping filter with the word labels, not changing either original threshold. Before the permutation every nonempty cumulative image is the same primitive line. Afterwards the exact cumulative image is the sum of those scaled axes with \(|S|\le j\): the signed expansions require only subsets of each such \(S\). This gives generic rank \(2^s r(D)\) for the full permuted list and ordinary Smith factors \(2^k\) of multiplicity \(\binom sk\) relative to its saturated coefficient span, with the corresponding ranks and clipped lengths multiplied by \(r(D)\) on the actual primitive slice.

This is a width obstruction for any linear separator required to preserve every labelled output of that sublist: after the permutation its coefficient image has rank \(2^s\), despite just two choices in each marked pair. More basically, whenever a permutation moves a tail position into the prefix and there are two available tail positions, two original words with identical prefixes can be made to differ by exchanging \(A,B\) in the tail. Their new prefixes have different independent coefficient directions, whether the second differing tail position stays in the tail or also moves into the prefix. The same high-cut construction applies on the moved slots. Thus there cannot be a general single target intertwining map on all labelled sublists across that boundary.

The full orbit as an **unlabelled** set is invariant by reindexing all its words; the example does not change that image or assert that all words in the full orbit have the displayed defects. Also \(s\le L_N/2=o(N)\), and \(D\) is only a positive-rank slice, not a set of asymptotically full rank. The example rules out a uniformly small literal separator for this action; it does not force any leading normalized arithmetic, real, or assembly loss. This distinction is essential for the [common-minor estimate](cyclic-rectangular-orbit-common-minors.md), which retains the coefficient prefix and uses the actual tail multiplicity bounds instead of an equivariance across that boundary.

**Exact replay.** The standalone verifier (`computations/cyclic-orbit-prefix-transport/verify.py`) reconstructs the twelve original strict coefficient blocks and the fixed-type prefix/tail lists. It checks the common-prefix and crossed-prefix ranks and the signed cumulative spans at every choice level in the test range. The integer bookkeeping verification does not replace the original primitive high slice or its two threshold conditions.
