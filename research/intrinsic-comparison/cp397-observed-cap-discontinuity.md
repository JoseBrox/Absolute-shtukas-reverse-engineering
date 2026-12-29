# CP397: the generic source point is not continuous in the observed cap topology

**G2780.** Fix the original finite phase-labelled CP397 sample once and for all, and use its literal integral split section. There are integral signed actors on this same sample that converge *uniformly* to the original actor at all four observed odd primes (and along the dyadic caps), with exactly the same four right-local pairing functionals for a fixed two-digit profile, but whose generic source points remain at distance greater than \(0.30\) from the original point. There is also a cofinally agreeing pair of sequences with the same whole native law at each level that both fail to approach their common generic base point. These statements concern the integral chart, not sequences confined to the fixed finite range of old representatives.

## 1. Discontinuity at the original actor

Use the notation and one-actor permutation \(\tau\) of [G2770](cp397-depth-three-tape-counterexample.md). Let \(V=\kappa+ic\) be the original actor, \(V'=V\circ\tau\), and \(s\) their common actual sign on the sample. Set \(N=7\cdot11\cdot19\cdot23\) and \(m=31^2=961\). For every integer \(n\ge4\), take
\[
  D_n=(2N)^n e_n,\qquad
  1\le e_n<m,\qquad e_n\equiv ((2N)^n)^{-1}\pmod m .
\]
This is possible since \(31\nmid2N\); in particular \(D_n>0\), \(D_n\equiv1\bmod m\), and \(D_n\) is divisible by \(2^n\) and each old \(p^n\). On the existing sample take fixed nonnegative offsets \(\delta_\kappa,\delta_c\in[0,m)\) representing the two differences
\[
 \kappa'-\kappa,\qquad |c'|-|c|\pmod m .
\]
Define a new actual integer actor on the old integral chart by
\[
     V_n=(\kappa+D_n\delta_\kappa)
                +i s\bigl(|c|+D_n\delta_c\bigr).
\]
The unsigned \(c\) magnitude stays positive, the old signed involution still acts by conjugation, and both old residue bits and the literal phase are unchanged. In the fixed integral raw section \(S(\kappa,c)=\kappa U+cV_{\rm col}\), every coordinate of the new section agrees with that of the original mod \(2^n\) and all four observed \(p^n\), pointwise on the sample. Thus the convergence to the original actor is uniform in these nonarchimedean topologies. The old \(p^4\) laws are unchanged, exactly, for \(n\ge4\), not merely approximated. Indeed this fixed equal-weight phase packet has \(8Q^2\) atoms, and full rank-two uniformity mod \(p^r\) would require \(p^{2r}\) to divide \(8Q^2\), so \(r\le4\) at every tested odd prime.

Fix either ordered right profile \(a\) of [G2770](cp397-depth-three-tape-counterexample.md#4-the-right-pairing-still-does-not-distinguish-them), on \(B=(20,21]\), with first weight \(1\) and second weights \(1/2,1/4\) on the two equal logarithmic halves. Its norm squared is \((37/32)\log(21/20)\). At the four observed primes the one-window two-digit right-period theorem applies to \(V\) and \(V_n\) just as it does to \(V,V'\): \(V_n-V\) is divisible by \(p^2\) and finitely dependent, with the same signed sheet data. Their right pairing functionals are identical for this fixed profile at each of those primes. The individual generic norms of the points also agree, by the full-norm theorem in the old \(23\)-window.

On the other hand \(V_n\equiv V'\pmod{31^2}\) pointwise. Therefore \((V,V_n)\bmod31^2\) has **exactly the same law** as the pair in G2770's generic-distance test. Its product-uniform comparator uses coordinate offsets in \([0,31^2)\) only on the coupled mismatches. Applied separately to these actual integers, the very same finite coupling and entropy bounds give
\[
      d(\zeta(a,V),\zeta(a,V_n))>
           \sqrt{2(37/32)\log(21/20)}-\frac4{\sqrt{30000}}
           >0.30
           \qquad(n\ge4).
\]
The coupling may be realized with one fixed auxiliary uniform site for the proof, since the finite residue pairing is unchanged with \(n\). Neither the native sample nor the native actors use that site. This proves discontinuity at the original \(V\) in the observed cap topology, even on a class with the same local right functionals and an exact fixed generic norm. It is not a failure of the source entropy-continuity bound: the literal difference variable is a nonzero scalar multiple of a fixed finite offset tuple, so its entropy does not go to zero merely because its old residues do.

## 2. A matched-law cofinal version

A separate construction keeps the **whole native law at each level** between the two displayed actors, not only their cap laws and generic norms. It converges to a different fixed base actor \(B\) on the same integral chart and sample.

For each old prime put \(d_p=p^4\) and \(\beta_p(u)=\lfloor d_p u/Q\rfloor\) on the original uniform core range \(0\le u<Q=N^4\). Let \(\beta(u)\in[0,Q)\) be the CRT representative with \(\beta(u)\equiv\beta_p(u)\bmod p^4\); do the same for \(w\). Every \(\beta_p\) is individually uniform, since each level has exactly \(Q/d_p\) original core values. We make **no joint CRT uniformity claim** for the quantizers. Put
\[
 B=m\bigl[4\beta(u)+2h+k+i s(4\beta(w)+2l+2-(h\oplus\lambda))\bigr] .
\]
This actor is zero mod \(m\), retains the old dyadic bits and sign since \(m\equiv1\bmod4\), and is uniform mod \(p^4\) individually at all four old primes in the fixed phase. The weights and phase are not fitted to the quantiles.

Let the cut intervals of the joint four quantizers on \(u\) be the intervals between their actual consecutive breakpoints. Their number is at most \(\sum_p d_p\). Within each interval, partition into consecutive complete blocks of length \(m^2\) and one possible tail. On complete blocks, interchange the two base-\(m\) digits within the block; leave each tail fixed. Do this for both \(u,w\), with the original bits and sign unchanged. This gives one finite sign-equivariant involution \(\pi\) preserving \(B\) pointwise. On two complete blocks the old original actor \(X=V\) and \(X'=X\circ\pi\) have exactly uniform joint residues mod \(m\) in the product Gaussian ring: in each coordinate the two block digits are independent uniform, and the original offsets, signs and factor \(4\) are affine units or constant translations modulo \(m\). The discarded tail mass over either core is at most \((\sum_p d_p)m^2/Q\), so the bad mass for both cores is bounded by
\[
          \epsilon_0=\frac{2m^2\sum_p d_p}{Q}<\frac1{1600000}.
\]
This is another finite residue calculation on the very same original packet. The checker counts exactly \(427201\) cut intervals and total scalar tail length \(258105456856\); the stated conservative bound suffices.

Now put \(Y_n=B+D_n X\), \(Y'_n=B+D_n X'\). Each is still an integral signed actor, with old dyadic/phase labels, and \(Y'_n=Y_n\circ\pi\). Thus the entire one-view raw law and inherited physical norm agree between the two actors **at each level**. Both converge uniformly at the old places and dyadic caps to \(B\), retain its individual \(p^4\) laws for \(n\ge4\), and have the same fixed-profile right pairings as \(B\). Modulo \(m\) their joint residue distribution is that of \(X,X'\). The G2770 entropy comparison with bad mass bounded by \(\epsilon_0\) gives entropy \(<30/1600000<1/50000\) for either residue correction, hence \(d(\zeta(a,Y_n),\zeta(a,Y'_n))>0.31\) uniformly. Here the same full-norm distance term exceeds \(0.33\), and \(4/\sqrt{50000}<0.018\). The source [local permutation equivariance](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L77-L88) is isometric and fixes \(\zeta(a,B)\) because \(\pi\) fixes \(B\) pointwise. Hence the two distances to that base point are equal, and each exceeds \(0.155\) by the triangle inequality. Again a comparison site is used only to estimate distance, not to choose the native actors.

## 3. Boundary of the two constructions

The [exact checker](../../computations/support/cp397-observed-cap-discontinuity.js) verifies the CRT scalar guards, quantizer and block counts, and the rational tail/entropy comparisons against the pinned G2770 hypotheses. These are uniform convergences in the observed-place topology on a fixed sample, **not** convergence in an archimedean raw norm, bounded coordinate height, convergence at \(31\), or simultaneous convergence at all places. The coefficients escape the original bounded representative range. In fact the primary construction has sharp exponential raw growth in the depth parameter: every nonzero literal raw difference satisfying those same dyadic and four odd congruences lies in \((2N)^n\mathbb Z^{168}\) and so has norm at least \((2N)^n\) times the positive shortest-vector length of the fixed raw metric. Our offsets and the factor \(e_n\) are uniformly bounded, giving a matching upper order. The literal example \(u_0=961,i=0,w=0\) from G2770 gives \(\delta_\kappa=405,\delta_c=0\) and raw norm \(405D_n\sqrt{19898}\) for the change. Thus the maximum raw displacement grows as \(\Theta((2N)^n)\). In a fixed bounded integer set high enough old caps would instead force actual equality. One cannot infer an example with both independently fixed original Walsh anchors, a mesh-uniform prime bound, or a full common marked source map. What fails is determining the generic lift *continuously* from the observed-place tower and unchanged local right functionals alone, even though a full raw marked actor remains available.
