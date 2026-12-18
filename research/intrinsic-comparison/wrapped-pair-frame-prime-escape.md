# Stagewise genuine pair frames do not substitute for inherited tensor comparisons

This adversarial example uses one unshifted rank-sixteen word ambient, genuine site symmetry, and all three actual native tensor pair descriptions at each stage. All the word and pair **objects**, their old grades, and a common six-edge primitive relation test are inherited exactly. The escaping price is possible because the **tensor identification itself** is not inherited: its invariant grade-zero map carries a new prime on one fixed word. This is intentionally a weaker chart condition than the positive crossed-frame theorem.

## 1. Wrapped two-bit residues and the common word tower

At a fresh prime \(p\ge5\) choose an initial order \(N_0\ge7\), \(N_0\equiv3\pmod4\). At any later local stage let \(N=M N_0\) with \(M\equiv1\pmod4\), and set
\[
 a=\frac{N+1}{4},\qquad c=\frac{N+M}{2}.
\]
On every physical pair use the same type of primitive homogeneous two-bit lines with residues \(r_j=c-ja\) for two-bit weight \(j=0,1,2\). These are in \([0,N-1]\) since \(c<N\) and \(c-2a=(M-1)/2\ge0\). Give the common actual rank-sixteen ambient the primitive homogeneous word lines with residues
\[
  R_0=M,\qquad R_k=N+M-ka\quad(1\le k\le4).
\]
For \(k\ge1\) these are in \([0,N-1]\), because \(a>M\) and \(R_4=M-1\). In any of the three product frames the product residual sum is \(N+M-ka\). It wraps **only** on \(0000\), where it is \(N+M\); hence these are actual stagewise graded tensor isomorphisms on the primitive word lines, with one invariant carry \(p\). They are compatible with the site permutations at each stage.

Under a genuine \(N\to mN\) chart refinement for \(m\equiv1\pmod4\), replace \(M\) by \(mM\). Then \(a'=ma-(m-1)/4\), \(c'=mc\), and the actual fine residues are
\[
                r'_j=m r_j+j(m-1)/4,\qquad
                R'_k=mR_k+k(m-1)/4 .
\]
The offsets are in \([0,m-1]\), so every inherited pair grade and every inherited word grade agrees literally, with the same invariant bases and generic coordinates. The relative residence of \(0000\) and \(1111\) is always one grade interval: \(R_0-R_4=1\). This contrasts with the unwrapped affine law forced by exact grade-zero product comparisons.

## 2. A symmetric all-edge primitive transfer inside that same ambient

Use the positive parity \(H_e\) and the all-edge constraint \(A(x)=\sum_e x_e\) on their direct sum, with each \(H_e\) the actual saturated native object in \(W\). The cut generators preserve occupancy and are homogeneous, so every label is retained integrally throughout. In the invariant bases, define \(P\) by sending the \(1111\) coefficient of each oriented pair difference to the corresponding \(0000\) word in the output, using copies of the **same** \(W\) in the edge-pair outputs. This is \(S_4\)-equivariant on sites and the oriented pair axes. Since \(R_0-R_4=1\), on the homogeneous top to bottom lines the actual map is multiplication by \(z_N\), relative to the chosen homogeneous bases. Its rational invariant coordinate map is always the same (coefficient one). All the maps remain literal on inherited grades.

The kernel top-word relation among the six sources has rank five. Its pair differences are primitive at \(p\ge5\), by recovering each entry from the six differences divided by six. Thus the primitive charge is five copies of \(R_N/(z_N)\), all in the single charged grade of the bottom word. Quadratic or odd unit changes play no role. Every edge participates in the relation; there is no separate root branch or relative whole-object twist.

In a tower introduce increasing primes \(p_n\), taking \(N_{0,n}\) the least integer at least \(\max(7,\log p_n)\) congruent to \(3\bmod4\). At older primes choose multiples \(m\equiv1\bmod4\) large enough to reduce their summed additional normalized contribution below \(2^{-n}\), as in the nested one-line proof. The added primitive price at the fresh prime is \(5\log p_n/N_{0,n}\), tending to \(5\) before dividing by the fixed common ambient normalization. At every fixed prime its normalized price tends to zero, with only first-depth factors ever present. Possible ordinary baseline arithmetic at \(2,3\) stays fixed. The constrained primitive map and all individual word and pair diagrams are defined by rational spaces and fixed invariant bases, and their native local lattices glue on finite root supports along those invariant bases. Actual generic metrics for this fixed marked primitive map can remain unchanged.

## 3. Necessary failure of compatibility of the tensor identifications

Choose fixed ordinary rational pair and word reference bases. At stage \(n\), each frame identification can be made into a global genuine graded tensor isomorphism by taking its rational map to be the identity on the fifteen nonzero words and multiplication by \(Q_n=\prod_{j\le n}p_j\) on \(0000\). At every activated prime the one carry of the natural product requires valuation one on that word for a graded isomorphism; \(Q_n/p_j\) is a unit there. At unactivated places \(Q_n\) is a unit, so the ordinary frame map is integral and invertible. This verifies existence of all three **actual** frame identifications at each stage. They cannot be taken as fixed inherited maps. At newly activated places the prior product in invariant bases was an ordinary isomorphism, whereas now the same comparison from invariant pair factors has a nonunit carry. The displayed global frame maps change arithmetically (including unit parts at earlier places) and are not isometries of their own fixed generic bases. This example does not give a defect for a tower declaring those frame maps and their finite-real cost in the inherited data.

More generally, if the labeled factor and word invariant bases are inherited and each actual frame isomorphism has fixed rational coefficients on those lines throughout the tower, these coefficients have finite nonunit support. Outside that support a grade-zero carry would force a positive valuation and is impossible. Thus genuinely fixed frame maps in the ordinary invariant bases suffice for the no-carry hypothesis at all but finitely many places of the positive crossed-frame theorem. It is not enough to retain the separate factors, word object, or their grade classes alone.

**Checks.** Companion `wrapped_pair_frame_prime_escape.py` checks the native pair and word residues, exact inheritance in all three frame coordinates, unique carried word, and the actual six-edge primitive one-layer image. The infinite bounded-price construction is algebraic; no extrapolation from finite data is used.

[Exact checker](../../computations/wrapped_pair_frame_prime_escape.py).
