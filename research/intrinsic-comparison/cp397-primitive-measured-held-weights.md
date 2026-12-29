# G3040: primitive measured weighting on the existing held blocks

The [seven-axis held blocks of G3020](cp397-shared-digit-held-relative-quotient.md) can approximate two supplied measured amplitudes **without losing primitive relative covolume**. All arithmetic changes use the same seven named digit axes. Copies carry frozen relative clock labels; one declared stage normalization controls the real moments. The result is a measured, relative comparison, not unchanged absolute inherited norm or a phase read from fixed raw caps.

This approximation does not replace an unavailable exact finite match. In a log-grid cell \([\mu,r\mu]\) with \(r=p^{1/H}\), the ratio of the target quadratic to linear mass for the calibrated profile \(\delta(\mu)=\mathfrak h\mu\) is \(\mathfrak h\mu(1+r)/2\). Adjacent cells therefore require their ratios to differ by \(r\). For any finite rational-counting completion on the original rational Gram, each ratio is a quotient of sums of rational squared norms and their square roots, with one common pair of stage units. After cancelling these units, adjacent ratios belong to a totally real multiquadratic field. But \(p^{1/H}\) has non-real conjugates for \(H>2\) by Eisenstein. So exact finite moment matching of that form is impossible even with rational-counted old-axis padding. The construction below asserts **convergence**, with declared calibration and protected marked reductions, not this exact identity.

## A primitive two-amplitude repair

Use the seven old transverse words \(Q_i\), of common squared norm \(g\), and the original vectors \(A,B',D=(B'-A)/7\). Set
\[
 u=Q_4-Q_5,\qquad v=Q_6-Q_7,\qquad
 \widetilde A=q_AA+7Mu,\quad
 \widetilde B=q_BB'+7Mv .
\]
Here \(M>0\) is any protected product of prime powers including \(7\), and choose positive integers \(q_A,q_B\equiv1\pmod{7M}\). The two new directions are orthogonal; their squared norms are \(49g(q_A^2+2M^2)\) and \(49g(q_B^2+2M^2)\). Indeed \(u,v\) are of squared norm \(2g\), perpendicular to one another and to both old vectors. The difference divided by \(7\) is
\[
 \widetilde D=q_BD+dA+M(v-u),\qquad d=(q_B-q_A)/7.
\]
Let \(x_i\) denote the old coefficient row of \(Q_i\). The original split rows \(R=x_1+x_2+2x_3\) and \(S=x_1+5R\) take respective values \((q_A,d),(0,q_B)\) on \((\widetilde A,\widetilde D)\). The rows \(x_6-x_3\) and \(x_4+x_6-2x_3\) give \((0,M),(7M,0)\). Bézout first recovers the second coefficient using \(\gcd(q_B,M)=1\), then the first using \(\gcd(q_A,7M)=1\). These are actual integral splits on the old axes, not a rescaling of a rational saturation. The congruence modulo **\(7M\)** is intentional: it ensures the divided difference, as well as both held columns, agrees with its undeformed counterpart modulo \(M\).

On a shared actual digit, multiply by the same balanced digit function \(f\) and evaluate at an actual unit sample as in G3020. The primitive numerator is exactly the integer span of \(f\widetilde A,f\widetilde D\), and the actual denominator uses \(f\widetilde A,f\widetilde B\). The quotient remains \(\mathbf Z/7\) and the real primitive **relative** covolume ratio remains \(7\). On independent digits the two exclusive unit samples separate the held columns; their individual primitive splits follow from a row reading \(q_A\) or \(q_B\) and the respective difference row reading \(7M\). That denominator stays saturated. The old named factor and scalar projections still kill these transverse changes, and each transformed numerator and denominator column agrees with the old one through the specified protected cap at birth. No all-depth baseline equality is claimed.

The absolute numerator area of a shared block has changed, by the factor \(\sqrt{(q_A^2+2M^2)(q_B^2+2M^2)}\) relative to its original area. The unchanged relative ratio is not free absolute height.

## Frozen relative clocks and two moments

Use the published G3020 copy slots of total length \(14N+1\). For the \(i\)-th copied factor one can use the disjoint clock word with the same two old \(Z\)-legs but supports \(\{2,14i+1\}\) instead of \(\{1,s+1\}\). The clock words are mutually orthogonal and orthogonal to the seven-axis digit words; their old coefficient rows use the two original \(B\) taps and \(\kappa\) elsewhere. They are retained by the same published prefix recipe. No original digit word is relabelled. Put \(s_i\) equal to the binary radical inverse of its literal copy ordinal and choose a rational representation \(s_i=m_i/H_i\) with arbitrarily increasing denominators \(H_i\). The actual clock displacement has integer coefficient \(7^{m_i}\); its relative norm ratio reads that coefficient exactly, and the declared phase is \(\mu_i=7^{s_i}\). The clock is an extra relative mark: on a positive band away from \(1\), its raw prime-\(7\) value eventually vanishes at every fixed depth. The phase does not come from those fixed caps.

Let two nonnegative bounded target amplitudes on the log-phase interval be supplied. On epoch \(j\), choose a common real scale \(Q_j\to\infty\), protected modulus \(M_j\), with \(M_j/Q_j\to0\), and choose \(q_A,q_B\) at birth nearest to \(Q_j\) times the two target amplitudes at each copy, in the progression \(1\bmod 7M_j\). With the same old inherited metric and an explicitly divided-out common real unit, the two normalized function-column amplitudes are
\[
  \sqrt{q_A^2+2M_j^2}/Q_j,\qquad
  \sqrt{q_B^2+2M_j^2}/Q_j .
\]
They differ from their supplied targets by at most \((7/2+\sqrt 2)M_j/Q_j\). This follows from the actual column norm \(14\sqrt g\,\sqrt{q^2+2M_j^2}\), since \(\mathbb E f^2=4\). The squared and product moments have corresponding bounded-amplitude error. Every installed clock and every \(q_A,q_B,M_j\) is **frozen**. Prefixes retain both old deformed columns and clock data on existing copies and drop later ones, rather than recalibrating earlier arithmetic values.

Take \(N_j=j!/2\) for \(j\ge4\), so earlier epochs have weight \(N_{j-1}/N_j=1/j\). For bounded-variation profiles the ordinary binary radical-inverse interval discrepancy is at most \(2(1+\log_2N)/N\), by decomposition of a prefix into aligned binary blocks. It controls the moment errors on labelled subbands, in addition to rounding and the vanishing old-epoch fraction. For bounded measurable profiles use their supplied averages on dyadic cells of order \(k_j\to\infty\) with \(2^{k_j}\mid N_{j-1},N_j\). Each new aligned epoch then visits every such cell equally often, since its low \(k_j\) ordinal bits cycle uniformly. Dyadic averages converge in \(L^2\), giving the two first and second moments and their product by boundedness and Cauchy–Schwarz. This is a declared spectral dictionary, not a recovery of arbitrary measurable values from raw caps. In particular exact finite rational occupation matching is neither needed nor asserted. Taking stage units nondecreasing bounds all old installed amplitudes after normalization, so the discarded old-epoch contribution is controlled.

## Exact scalar-weighted source comparison; what changes

Keep the same fixed G3020 actual two-digit actor in every copy. Choose **one** full period \((t,7t]\), with \(t\ge1\) bounding all normalized right amplitudes, before using [right periodicity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174). For weights \(a_i,b_i\) from the respective actual normalized column lengths, the left source point is the weighted sum of the actual low-box information points and the right is the actual unboxed digit point of the independent \(Y_i\)-tuple, with profiles \(b_i\,1_{(t,7t]}\) on both digits. Each scaled right profile satisfies the stairs inequality itself; no right homogeneity shortcut is used. Vector right box replacement and the joint common-info decomposition in generic and reduced boxes give
\[
  \beta_7 = (\log7)\sum_i a_i b_i .
\]
Here each fixed base actor has one actual shared digit; masking a copy sets the corresponding amplitude to zero. This is exactly the weighted count of the native length-one shared relative quotients. The raw integer lengths themselves have not been reweighted by an integral operation. If the real normalization includes an additional common factor \(\sqrt{\log7}\), the two normalized inherited Gram diagonals of the paired digit blocks also match the source generic norms for these scalar-weighted copies; cross inner products are zero by independence and the actual unboxed shift. This tests weights on **copies**, not arbitrary spectral cut operations inside a period.

Convergence is along completed epochs with their declared units, not every intermediate prefix; the prefixes remain exactly compatible arithmetically. Thus the cofinal measured phase moments, normalized actual source pairing, inherited **relative** real metric and marked arithmetic quotients can be compared on the same stated growing copy family. The construction deliberately divides out a growing real stage unit and changes the full transverse absolute placement. It neither supplies an absolute near-height witness or a norm-Cauchy family in the fixed source cone, nor acts on the old isolated scalar cap or recovers phase at a fixed prime depth. Independent algebra, cap and measured-limit audits; no new Lean formalization.

## Addendum: no norm limit for exact completed-epoch right classes

Even changing the representatives of the completed-epoch source classes does not turn the measured limit into a Cauchy family in the fixed source cone. Keep the actual independent copied boxes, and let \(b_{i,j}\) be the installed amplitudes read with the \(j\)-th completed epoch's declared real unit. The properly normalized right source class is represented by
\[
  B_j=\sum_{i\le N_j}^{\dot+}\frac{b_{i,j}}{\sqrt{N_j}}\,
       \mathcal I(Y_i\bmod49).
\]
Here the class equality is obtained by applying periodicity to the **already scaled** unboxed profiles; it does not follow from assuming right homogeneity. The independent residue boxes have identical inner products before and after the relevant fixed-prime reduction. In particular this formula identifies a full right class, not just its pairings against a selected finite set of left tests.

Suppose the specified target right amplitude \(b\) has \(\int b^2\,ds>0\) in normalized log-phase \(s\). Let \(W_j\) be the sum of the same boxed terms over just the genuinely new indices \(N_{j-1}<i\le N_j\). Its norm tends to \(s_b=\sqrt{2\log7\int b^2\,ds}\), by the moment convergence and the uniformly bounded installed amplitudes on the \(1/j\) earlier fraction. The actual unit information probe \(W_j/\|W_j\|\) pairs at prime \(7\) with \(B_j\) by \(\|W_j\|\); it pairs with \(B_k\) by zero for every \(k<j\). Indeed, the shared terms with the new epoch give the norm-square contribution, and earlier factors are independent before and after reduction. The local pairing sandwich gives both equalities.

Consequently any representatives \(x_j,x_k\) of two such exact right classes with \(k<j\) satisfy
\[
 d(x_j,x_k)\ \ge\ \|W_j\|\ \longrightarrow\ s_b>0
\]
by the [right Lipschitz bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/BusemannPairing.lean#L132-L155). The same obstruction applies if the classes have errors tending to zero uniformly on left unit tests: subtract the two errors. There is no Cauchy subsequence of exact representatives. In particular a sequence of also chosen near-height witnesses at vanishing real distance from the actual epoch operands cannot be Cauchy. It is not enough to replace each operand by a different point with the same exact local response. This is stronger than nonconvergence of the specific unboxed points, but concerns the literal installed profiles and copy labels. It does not exclude matching only integrated moments, changing how the marks are related, or using a separate summable weighting rather than the original completed-epoch normalization.
