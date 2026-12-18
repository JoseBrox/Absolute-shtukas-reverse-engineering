# Four marked slots: one residual square phase, actual common descent, and its cost

**Status.** Exact integral/symmetric four-slot comparison. With one genuine common coefficient lattice and fixed nonzero edge magnitudes, marked principal minors through three slots leave at most one phase bit relevant at each prime and depth. The resulting all-prime descent test is affine linear on the cycle space, with sharp finite failure witnesses and sharp wild precision cost. These are actual coordinate graph restrictions, not the missing native sixteen-letter realization or a comparison for independently fitted magnitudes.

## 1. The common integral object and exact phases

Fix \(L=R^4\) with labelled coordinate lines, over a number ring or a characteristic-zero DVR. Choose actual diagonal elements \(a_i\in R\), a support graph \(G\subset K_4\), and actual nonzero magnitudes \(b_e\in R\) on its support, so each allowed edge entry is \(\sigma_e b_e\), \(\sigma_e\in\{\pm1\}\). This is an exact square equation: in a characteristic-zero integral domain \(x_e^2=b_e^2\) implies \(x_e=\pm b_e\). Matching square residues at finite precision is **not** this hypothesis. A coordinate subset carries the actual restricted symmetric map and its primitive graph, with exact integral inclusions as in the preceding symmetric graph model.

Vertex sign switches preserve the diagonal and multiply each edge sign by the two endpoint signs. The gauge classes of assignments are precisely the characters of the F₂ cycle space \(H_1(G;\mathbf F_2)\): prescribe tree-edge signs via a spanning forest and read each non-tree sign from its fundamental cycle. This construction is over the same \(R\), commutes with restrictions as characters independently of a forest choice, and is compatible with all prime reductions. An abstract choice of signs at each prime need not produce such a global character.

For a cycle \(C\) write \(P_C=\prod_{e\in C}b_e\) and sign \(\chi(C)\). The three-vertex determinant equals its phase-free expression plus \(2P_T\chi(T)\) for a supported triangle. The four-vertex determinant is
\[
 D_4=D_0+2\sum_T a_{[4]\setminus T}P_T\chi(T)
                   -2\sum_{C_4}P_C\chi(C),
\quad
 D_0=\prod_i a_i-\sum_{ij}b_{ij}^2 a_k a_l
                         +\!\sum_{\{ij,kl\}\text{ matching}}\!b_{ij}^2 b_{kl}^2 .
\tag{1}
\]
Absent-edge terms vanish. This is the permutation expansion: fixed points, transpositions, and two orientations of every longer cycle. At infinite precision, all exact labelled principal minors determine the gauge class: triangles are read from the three-minors, each chordless square from its four-minor; any chorded square is the F₂ sum of the two triangles along a chord. Those cycles generate the entire cycle space for a graph on at most four vertices. Conversely a common cycle character fixes the exact principal minors, with one common integral matrix supplied by the forest construction.

## 2. Only one extra square bit at a finite prime-depth

Fix normalized \(v\), \(e_2=v(2)\), target depth \(k\), and numerical triangle determinant precision \(N\ge k\). Call a triangle **readable** if \(2e_2+v(P_T)<N\) and a square **active** if \(2e_2+v(P_C)<k\), because the phase sign changes its factor \(2P\) by \(4P\). A readable triangle's residue determines its sign, while an unreadable triangle cannot affect the four-minor at the smaller target depth even after multiplication by the fourth integral diagonal. Inactive squares likewise do not affect the target. Let \(V\) be the span over F₂ of readable triangles. Exactly the cycle signs in \(V\) are fixed by these triangle readings.

**One-square lemma.** At most one active square lies outside \(V\). Otherwise two different active squares occur, so all six edges are present. Their shared opposite matching has weights \(a,b\); write the other opposite pairs of weights as \(c,d\) and \(e,f\), where each weight is the valuation of its edge magnitude. Put \(K=k-2e_2\). The two active-square inequalities are \(a+b+c+d<K\) and \(a+b+e+f<K\). The two triangle weights through the shared edge of weight \(a\) sum to \(2a+c+d+e+f<2K\), and similarly those through the edge of weight \(b\) sum to less than \(2K\). Thus a readable triangle exists through each edge because \(N-2e_2\ge K\). These two selected triangles share a cross edge, and their sum is one of the two active squares. Therefore at least one square is in \(V\). This uses nonnegative integral weights, not invertibility of chords or Fourier division by 2.

If every active square lies in \(V\), no extra phase is needed for the full numerical residue mod \(\pi^k\). Otherwise precisely one further square bit is sufficient and necessary: both sign options extend the observed triangle characters by linear algebra, and changing that sign changes the determinant by \(4P_C\) up to terms vanishing mod \(\pi^k\). For a **truncated determinant valuation**, compare the two predicted residues: if both give the same truncated depth that reading cannot force the bit; otherwise it does. This conclusion still uses **numerical** triangle jets, not just separate triangle isometry or length data. The bit is the actual product of four marked edge orientations, invariant under vertex switches.

**Adaptive triangle precision.** For an active square with a nonzero chord \(h\), let \(u_h,w_h\) be the weights of its two boundary paths of length two. Reading both triangles along \(h\) requires exactly
\[
 N_h=2e_2+1+v(b_h)+\max(u_h,w_h).
\]
The square is in the readable span if and only if both triangles along some chord are readable: in \(K_4\) the four triangle vectors have their single relation that their sum is zero, and the two decompositions of a square are the two chord pairs. With only one chord there is just one possible decomposition. Thus the exact least \(N\ge k\) without another bit is the maximum of \(k\) and the active squares' \(\min_h N_h\); an active chordless square has no such triangle precision. A convenient sufficient additive loss for chorded squares is
\[
 \Delta_\mathfrak p=\max_{C\ {\rm active}}
    \min_{h\ {\rm chord}}\bigl(v(b_h)-\min(u_h,w_h)\bigr)_+ .
\tag{2}
\]
This uses \(k\ge2e_2+1+u_h+w_h\). The preceding exact threshold, not necessarily the bound (2), is the least precision at each given target.

## 3. Actual all-prime gluing and inherited precision

At each prime prescribe locally realizable numerical triangle jets and full determinant residues or truncated lengths with the fixed common coefficients and \(N_\mathfrak p\ge k_\mathfrak p\). A prime records one sign equation for every readable triangle and at most one for the full determinant, corresponding to the unresolved active square if the requested reading distinguishes it. Local unrealizability can be checked first. Then **one common integral symmetric matrix exists iff every F₂ relation among the recorded cycle vectors has product of assigned signs \(+1\)**. The conditions give a character on the span of those vectors, extended to the support cycle space, and realized by a single global choice of signs on the non-tree edges. The actual lattice restrictions commute with reduction; the proof does not combine unrelated local numerical magnitudes.

Cycle rank is at most three, so a failure is witnessed by at most four equations, hence at most four primes. Choose independent equations spanning the recorded vectors; a failed additional equation and its expression in that basis certify the contradiction. This remains true for infinitely many prescribed primes. Under coefficient extension of ramification \(r\), base-induced weights and \(e_2\) scale by \(r\), while the signs are unchanged. A visibility test of depth \(k'\) upstairs corresponds to depth \(\lceil k'/r\rceil\) in the base weights, and the same goes for triangle precision. This is inheritance for actual base-induced coefficients, not an assertion for unrelated native changes.

For a full support graph there is a useful aggregate bound for (2). For the three opposite matchings \(m=\{h,h'\}\) put \(J=\prod_m((b_h)+(b_{h'}))\), a product of integral ideals. The chords of a square are an opposite matching, so \(\Delta_\mathfrak p\le v_\mathfrak p(J)\). For a number field \(F\),
\[
 \frac{\sum_\mathfrak p\Delta_\mathfrak p\log N\mathfrak p}{[F:\mathbf Q]}
 \le \frac{\log N J}{[F:\mathbf Q]}
 \le\sum_{m=\{h,h'\}}\min\bigl(h(b_h),h(b_{h'})\bigr),
\tag{3}
\]
where \(h\) denotes absolute logarithmic height. The ideal sum contains each principal ideal and the normalized log norm of a nonzero algebraic integer is at most its height. This bounds additional **jet depth**, not an archimedean comparison norm. For sparse support use existing chords or retain the actual square phase directly.

## 4. Two minimal actual gluing failures

**Three-prime square-only witness, including wild ramification.** Use one coefficient lattice over \(\mathbf Z[i]\). On opposite matchings \(12|34,13|24,14|23\) take magnitudes \(2^4,3^4,5^4\), and use common diagonal \(30^5\). At primes \((1+i),(3),(2+i)\), respectively, just one matching is deep at that prime and the unique active square omits that matching, for depths \(5,1,1\). All triangle jets are phase-blind at these depths. The products of the two unit matchings are 1 to sufficient precision at each prime (at the dyadic prime both are \(1\bmod4\) rationally), and all other terms than their two squares and visible square vanish at the target. Thus square sign \(+\) gives determinant length at least the target, and sign \(-\) gives length 4 at \(1+i\), or 0 at either odd prime. Demand signs \(-,+,+\) via actual local matrices: flip edge 13 at the dyadic prime and use the all-positive assignment at the other two. Every proper jet is consistent and every two primes glue, but all three cannot: the three square vectors sum to zero and the signs multiply to \(-1\). This failure holds for truncated full lengths, not just numerical residues.

**Sharp four-prime witness.** Assign vertices \(1,2,3,4\) rational primes \(2,3,5,7\), denoted \(\ell_i\). Use \(b_{ij}=(\ell_i\ell_j)^{12}\) and common diagonal 1 over \(\mathbf Z[i]\). At \((1+i),(3),(2+i),(7)\) use depths \(2v(2)+1\). At each assigned prime only the opposite triangle is readable and all squares are invisible. Its three edge magnitudes are 1 to target precision (twelfth powers are 1 modulo the relevant rational odd prime, and at 2 the nonincident powers are \(1\bmod8\)). Its determinant is therefore \(0\) or \(-4\) at the target according to the sign, distinguished also by truncated valuation. Demand one negative opposite triangle sign and three positive signs using actual orientations locally. All four triangle vectors sum to zero and any three are independent. Any three primes admit a genuine common integral matrix, but all four do not. The witness bound is sharp even when the locally prescribed triangle readings are these distinguishing lengths.

## 5. Sharp wild loss with no missing coefficients

Let \(\pi=1+i\), use magnitudes \(1\) along the cycle \(12,23,34,41\), both chords \(13,24\) equal to \(t=\pi^H,\ H\ge3\), and all diagonals \(\delta=\pi t\). All entries are nonzero. One can instead use genuinely Witt-marked \(t=\pi^H\omega\) over \(\mathbf Z[i,\omega]\), \(\omega^2+\omega+1=0\), locally \(W(\mathbf F_4)[i]\). Witt Frobenius fixes \(\pi\) and sends \(\omega\) to \(\omega^2\), preserving the valuations and the same cycle character. Compare all-positive edges with flipping edge 12. Pair data are exact and identical. Each triangle has depth \(H+2\) (the term \(2t\) dominates); the changed triangle residues differ by \(4t\) and agree through depth \(H+4\). The all-positive full determinant is
\[
 (\delta-t)^2((\delta+t)^2-4),
\]
of valuation \(2H+4\). The flip changes it by \(4\) modulo \(\pi^5\), so the other depth is 4. At target \(k=5\), numerical triangle precision \(H+5\) is necessary without a square bit and sufficient by the theorem. The loss \(H\) is unbounded at this fixed ramified conductor even though proper triangle lengths agree exactly and all magnitudes live in one integral lattice. The aggregate bound (3) is attained in the Gaussian example: only the high opposite matching contributes, with normalized cost \(H\log2/2=h(t)\); the Witt unit version has the same cost. Keeping the one marked square phase avoids the arbitrarily deep numerical triangle read.

The exact checker tests 312,500 weighted support/depth systems, 150 independent determinant groupings with complete sign enumeration, the minimal 3- and 4-prime conflicts using truncated valuations, and 10 wild precision examples with Gaussian and genuine Witt coefficients. It reuses only the preceding Witt phase checker's arithmetic definitions in that last test. These are finite restriction and descent statements for fixed actual coefficients, not a claim about arbitrary native sixteen-letter amplitudes or a replacement for the integral Frobenius maps.

[Exact checker](../../computations/check-four-slot-all-prime-cycle-phase.py) · [Three-slot phase theorem](../../checkpoints/CP-224-witt-ramified-triangle-phase.md).
