# CP397: exact weighted pairing and failure of right-scale linearity on the same actor

**To Persistent.** The [complete-period block comparison](AP-007-34x8j7-block-quotient-exact-source-pairing.md) extends to genuinely unequal digit weights and nonconstant ramps on actual old reads, within the right staircase. Beyond that regime there is a genuine nonlinear effect in the same source cone: for a fixed pair of literal weighted rays we have an exact linear initial segment but sublinear growth for arbitrarily large right scale. On the existing Gaussian prime-sum tape we also obtain a tested linear range for the **actual** calibration ray, not a rescaling of an unboxed digit profile.

## Exact weighted law in one period

Fix a prime over \(p\) and a period \(I=(t,pt]\) with \(t>0\). For the same actor \(V\), uniform to the required depth \(H\), use two bounded nonnegative digit profiles \(f,g\) supported on \(I\) and the lowest \(H\) digits, decreasing in the digit index. This holds in the actual rational integer coordinate frame with identity Frobenius, and in a specified valid Frobenius sheet frame with the same full joint coordinate uniformity.

Reduction at this prime preserves the generic inner product of \(\zeta_f(V),\zeta_g(V)\) exactly. To see it, on the larger current prefix of depth \(h\) peel from its profile the last-grade \(\mu\)-function, repeated on all its first \(h\) digits. The remainder is again a nonnegative decreasing profile and has smaller depth. The repeated function is central under this **own** full prefix by [Frobenius interval centrality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Orbits.lean#L408-L436). The [central addition identity for the reduced inner product](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L269-L297) says that removing that summand removes exactly its generic profile inner product with the other profile, which fits in the same current depth. Use symmetry of **the reduced inner product**, not symmetry of \(\beta\), to peel whichever side is longer. Descend to zero. This proves preservation without applying centrality of a short prefix to a longer left operand. The source sandwich then gives \(\beta(\zeta_f(V),\zeta_g(V))=\langle f,g\rangle_{\rm prof}\) for the same actor and period.

If the actual right actor \(W\) is congruent to \(V\bmod p^M\), both have the required uniformity there, and the actual right profile \(g\) is supported on that period and satisfies \(g_j(\mu)\le(M-j)\mu\), the [right periodicity theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174) allows replacing \(W\) by \(V\) **on the right**. Thus the exact ordered value is again \(\langle f,g\rangle_{\rm prof}\). The left profile may use genuinely deeper individually uniform digits, since it is not being reboxed; those extras have zero contribution to the product with the right. The reverse order needs its own right-stair check. Multiple coordinates with a matched right prefix can be treated in the same integer vector, at the same profile when doing a nonsingular grouped recoding, with zero weights on unused right slots. There is no unrestricted equality for different periods, nonfull input caps or arbitrary reindexing of unequal slots.

## A right ray that is linear at small scales and sublinear at large ones

Take the [actual word amplifier](AP-007-34x8j7-block-quotient-exact-source-pairing.md) at \(k=m\), with pure old \(Y=Y_{[m]}\) and derived proper-word \(W=u^mY_\varnothing+Du P_m\). Use one original intrinsic raw sample at depth \(M\le m\), with independent coordinate representatives (and a fixed compatible \(2,7\)-cap if desired). At \(p=5\) or \(383\) the literal \(Y,W\) are uniform and congruent modulo \(p^M\). The existing top raw variable is independent of the other raw coordinates, \(Y=W+D^m z_{[m]}\), and \(W\) uses only the others. Nonzero scalar invariance and the [full-norm translation/acuteness rules](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L140-L160) therefore give generic inner product zero for the following actual two rays. No auxiliary noise or prime is required.

Use weights \(a_j\mu,b_j\mu\) on \((1/2,3/2]\) for \(0\le j<r\le M\), zero elsewhere, with nonnegative decreasing coefficient lists. This band lies inside the complete \(p\)-period \((1/2,p/2]\). Write \(y=\zeta_a(Y), x=\zeta_b(W)\), and let \(G=\sum_j a_j b_j>0\). Then
\[
  \beta_p(y,sx)=sG
      \qquad \left(0\le s\le \min_{b_j>0}\frac{M-j}{b_j}\right).
\]
The rule takes the \(\mu\)-ramp of the right ray as a genuine new profile and checks its stairs: no right homogeneity has been used. For example take \(M=r=2,\ a=(1,1/2),\ b=(1,1/3)\). Then the exact ordered value is \(7s/6\) for \(0\le s\le2\), with genuinely different digit weights in the two rays. This is on the raw protected word actor and its actual derived read.

For the **same fixed actor, same cone and same two rays**, this linear law is false at large \(s\). Rewrap the same cone as [HeightScales](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/Scales.lean#L38-L57) with digit depth \(r\), integer \(L\) tending to infinity, \(U=L^{512r}\), \(J=U^{4096}\), \(\Lambda=U^{4128}\). The finite integer readings are fixed, so eventually their actual pointwise houses satisfy the small-integer cutoff. By the [ordinary small-integer height bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/SmallIntegers.lean#L132-L174) on each lowest band prefix, and ordinary height homogeneity and subadditivity, the decreasing coefficient decompositions give
\[
 H_\Lambda(y)\le a_0U^{4068},\qquad H_\Lambda(x)\le b_0U^{4068}.
\]
This is an ordinary source height bound, not an assertion about the inherited physical norm. Over \(\mathbf Q\) the divisor motion by \(p\) uses \(\log p\) times \(\beta_p\). With the generic cross term zero, the [divisor excess inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L178-L187), at \(\Lambda\ge2(\log p)s\|x\|\), gives
\[
 (\log p)\,\beta_p(y,sx)
 \le a_0U^{4068}+\|y\|\sqrt{2(\log p)s\,b_0U^{4068}}.
\]
Choose the least sufficiently large integer \(L\) meeting the cutoff and Lipschitz bound. With \(r\) fixed, \(U^{4128}\asymp s\), so \(\beta_p(y,sx)=O(s^{683/688})=o(s)\). There is no new source cone as \(s\) changes. Swapping the two still-orthogonal rays gives the corresponding ordered statement for the other direction with its own stair ceiling.

For an exact right *information* ray \(z=\mathcal I(Y\bmod p^M)=\mathcal I(W\bmod p^M)\), the same fixed-tape reasoning starts with \(\beta_p(y,s z)=s\sum_j a_j\int_{1/2}^{3/2}\mu\,d\mu/\mu\) for \(0\le s\le1/2\): represent \(s z\) by the full \(M\)-period on the least box, and the small weight is stair-admissible. Its generic inner with the literal unboxed \(y\) is zero by the same independent top variable. Since the information point has [ordinary height zero](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/LocalGain.lean), the square-root term disappears and the large-scale estimate improves to \(O(s^{339/344})\). This is a true failure of large-right linearity, not a claim that every staircase ceiling is sharp.

## Tested linear range for the actual Gaussian calibration ray

Return to the [actual growing Gaussian ladder](AP-007-34x8j7-growing-marked-ladder-height-separation.md) in \(\mathbf Q(i)\), with the original same \(V\), the original \(Q\)-record \(A_Q=V\bmod Q^r\) in the coefficient basis, the original finite copying roster of size \(m\), and its split identity Frobenius at each actual place of the chosen \(Q\). The original rung \(i\) uses \(N_i\) digits and its exact grade intervals \(I_{ij}=(L_{ij},U_{ij}]\), where
\[
   L_{ij}=\frac{2N_i S^i}{2N_i-j},\qquad
   U_{ij}=\frac{10N_i S^i}{N_i+j+1},\qquad 0\le j<N_i .
\]
These are supported in the corresponding one \(Q\)-period. For the actual left stack \(y_i\) and actual information ray \(F_Q=\mathcal I(A_Q)\), use at scale \(s\) the comparator on the same period with weight \(\min(s,(r-j)\mu)\) on the first \(r\) digits of \(V\). It is decreasing by digit, below the right stairs at the actual depth \(r\), and is dominated after boxing by the constant \(s\) period representing \(sF_Q\). Right periodicity and monotonicity on the same box give the lower bound. Full-period central preservation and the reduced sandwich give the upper:
\[
 m\sum_{j=0}^{N_i-1}\int_{L_{ij}}^{U_{ij}}\min(s,(r-j)\mu)\,\frac{d\mu}{\mu}
   \ \le\ \beta_Q(y_i,sF_Q)\ \le\ m s N_i\log5.
\]
These are values at either split \(Q\)-place, before its outside divisor weight. In the actual regime \(r\ge2N_i\), the first clipping threshold is exactly \(rS^i\), because the gradewise \((r-j)L_{ij}\) is nondecreasing. Thus
\(\beta_Q(y_i,sF_Q)=msN_i\log5\) for \(0\le s\le rS^i\), and all three rungs are exact on the **same** probe for \(0\le s\le r\). This is an exact linear range, not a claim that the true pairing ceases to be linear immediately afterward. For an interval \((L,U]\) with \(c=r-j\), the lower integral is explicitly \(s\log(U/L)\) for \(s\le c L\), \(s-cL+s\log(cU/s)\) between \(cL\) and \(cU\), and \(c(U-L)\) above.

At the source's full calibration \(s=rt\), this lower is the [already accounted for weighted stair debit](AP-007-34x8j7-extra-calibration-opposite-compensation.md), not a new improvement of that endpoint. The tested linear range and the fixed-actor failure of extrapolation are the new conclusions. Neither identifies the exact full calibration of the growing Gaussian ladder, transfers its opposite or net charge, nor supplies a uniform native height.


## A check on the actual inert Frobenius direction

On the original Gaussian actor with enough of the actual \(103^4\) box in its preparation, keep the same \(V\) and both old sheet names. At the inert prime \(103\) the true Frobenius swaps the sheets. On the identity sheet on the low band \((1,103]\), take left weights \((\mu,\mu/2)\) and the right polygon with slopes \((\mu,\mu)\), i.e. weights \((2\mu,\mu)\). The [actual orbit move](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean#L209-L227) places the right weights \((2\mu/103,\mu/103)\) on the **conjugate** sheet of \((103,103^2]\) with the same right pairing. The high identity-sheet probe instead moves back to the low conjugate sheet. The same-period formula therefore gives \(13260\) for the high conjugate probe on each copy and \(0\) for the high identity probe. Both high/low generic inner products are zero by their disjoint bands in the actual four-period envelope. This is a fixed two-grade control on actual inert transport, not an assertion that either control replaces the originally selected rough probe or its charged height.
