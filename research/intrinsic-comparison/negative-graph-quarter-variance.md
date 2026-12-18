# A shared earlier split regains one late-label comparison, but not the whole late table

This extends [the sharp two-defect graph sector](optimal-two-graph-defect-sector.md). The earlier split need not stay private. An explicit integral half-plane, supported only in its misaligned sector, restores enough variance to allow a **single** late singleton to have both required disjoint-quarter comparisons, without losing the mixed paths of the two future splits. The same construction still cannot give the two disjoint late labels their original mutual covariance. Both conclusions use the actual quarter entropy.

## All-prime graph half-planes

In the misaligned graph type take \(L_i=R(1,z_i)\) for four as-yet variable slopes, indexed modulo four. The full graph is \(G=\{(v,v)\}\) and the singleton halves are \(U_i=L_i\oplus L_{i+1}\), complements to \(G\). Write \(P_i\) for projection onto \(L_i\) along \(L_{i+1}\), and \(w=(0,1)\). Under the difference map \((x,y)\mapsto y-x\), the section in \(U_i\) is
$$
 s_i(w)=(-P_iw,(I-P_i)w).
$$
For an earlier split with fine labels \(i,i'\), put
$$
 K_{ii'}=\left\langle s_i(w),\
     \operatorname{diag}((P_i-P_{i'})w)\right\rangle.
$$
Since \(s_{i'}(w)-s_i(w)=\operatorname{diag}((P_i-P_{i'})w)\), this plane splits with \(G\) and either fine singleton at once. For either merged label \(j\), it is complementary to \(U_j\) if
$$
 \det\bigl((P_i-P_{i'})w,(P_i-P_j)w\bigr)
$$
is a unit, by projecting \(K_{ii'}\) onto \(G\) along \(U_j\).

All of these conditions have one simultaneous algebraic-integral solution. Require the slope differences and the numerators of the displayed determinants to be units. For the cyclic consecutive triple \(i,i+1,i+2\), with corresponding slopes \(a,b,c,d\) in cyclic order, the determinant numerator up to sign is
$$
 -ac+ad+b^2-bc-bd+c^2
$$
and the denominator is \((a-b)(b-c)(c-d)\). Every ordered triple of three out of four indices is a cyclic consecutive triple up to a permutation. The numerator and difference factors are primitive polynomials; their product remains nonzero modulo every maximal ideal of the ring of all algebraic integers. Apply [Skolem's unit-value theorem as stated by Rumely, p. 127 (*)](https://math.uchicago.edu/~shmuel/lg-readings/Rumley.pdf). Use a common finite number ring containing the specialized slopes and units. Then each \((P_i-P_{i'})w\) is primitive (it is in a unit determinant), and \(w\) is primitive, so the displayed splittings are integral. No argument from rational transversality alone is needed.

Use the unit half indicator of \(K_{ii'}\) in misalignment, zero in compensation, normalized as one factor component by \(1/\sqrt\lambda\). It pairs with earlier graph singleton labels by \(0\) on the fine side and \(-\sqrt\lambda\) on the merged side. It pairs zero with the graph direction \(F\) and the independent scalar \(V\), hence with both later split residuals \(C,D\). For a compatible fine singleton it splits jointly with that singleton and \(F\), hence also with \(C,D\). The independent earlier private factors continue to split as before.

## Recovering enough earlier-edge variance

Retain the exact \(r_0\) of the six-anchor singleton pairs. Use graph variance \(t\) in the earlier singleton residual and private variance \(1-t\). Put \(q_0=\sqrt2/(24+\sqrt2)\) and \(\lambda=(1-r_0)/2\). An earlier split now uses three independent unit components:
1. on the mixed six-anchor positions, contributing \((\sqrt M,-\sqrt M)\) to fine/merged pairings, where \(M=(1-t)(1-q_0)/3\);
2. the common earlier scalar, contributing \((\sqrt Q,\sqrt Q)\), where \(Q=(1-t)q_0\);
3. the negative-only unit component combining the old merged-side spare colors and the new graph half-plane, contributing \((0,-\sqrt D)\), where \(D=M+t\lambda\).

The three coordinates have independent tensor splittings along a comparable path; the third is made by distributing variance between its two independent summands in proportion to their squared contributions. If \(x,z,y\ge0\) are their split amplitudes, symmetry of signs requires \(y\sqrt D=2z\sqrt Q\). Under \(x^2+z^2+y^2\le1\) the largest common magnitude squared is consequently
$$
 B(t)=M+\frac{QD}{D+4Q}.
$$
Scale the achieving coefficients to hit \(\rho\), and fill any unused split variance by an independent scalar. This preserves all four earlier singleton-pair values and all six earlier singleton/fine/merged signed comparisons, not every incomparable split/split comparison. It also preserves the two graph defects and the compatible paths to them, since the only new shared earlier component is orthogonal to both later splits.

At \(t=73/4000\) there are strict inequalities
$$
 B(t)>\rho^2,\qquad \sqrt{t(1-\lambda)}>\eta,\qquad \eta=r_0+\rho^2.
$$
Here are rational certificates rather than reliance on rounded optimization. From \(3^{306}<2^{485}\) and \(3^{53}>2^{84}\), take \(331/970<\rho^2<43/126\). Use \(14142/10000<\sqrt2<14143/10000\) in \(q_0\), giving lower/upper \(q_\pm\) and \(r_\pm=(4q_\pm-1)/3\). For the first bound replace \(M,Q,D\) by the lower values
$$
 M_-=(1-t)(1-q_+)/3,\quad Q_-=(1-t)q_-,\quad
 D_-=M_-+t(1-r_+)/2.
$$
Then \(M_-+Q_-D_-/(D_-+4Q_-)>43/126\). For the second bound \(t(1+r_-)/2>(43/126+r_+)^2\). Both comparisons are direct rational cross-multiplications.

A late unit singleton candidate can therefore use the normalized compensation-only score \(X\) at amplitude \(\eta/\sqrt{t(1-\lambda)}<1\), filling the remaining variance independently. It has covariance \(\eta\) with every earlier label (in particular the two that are physically disjoint from it). This is a feasible **single-label comparison** only: its own split pairings and other late-label comparisons have not been prescribed.

## Exact remaining failure for the full late quartet

Take two outside labels on one common-bit side, and the two later labels on the opposite side. All four cross comparisons must have residual covariance \(\eta\). If the later labels avoid the earlier private factors, apply the four-flag rank inequality to the earlier **shared** pair and the full later pair. The first convolution has norm \(2\sqrt{t(1-\lambda)}\); if the later quartet also preserves its original distinct covariance \(r_0\), the second has norm \(2\sqrt{1-\lambda}\). Hence
$$
 4\eta\ \le\ 4\sqrt t(1-\lambda),
 \qquad\text{or}\qquad
 t\ge\left(\frac{\eta}{1-\lambda}\right)^2 .
$$
This requires \(t>0.048\) at the actual entropy and is false at \(73/4000\). The argument does not require any scalar, state-decomposable, or coherent model for the late labels.

Furthermore it defeats the **whole displayed three-coordinate restoration method** with the same private boundary, not just the chosen \(t\). In its permitted range put \(s=1-t\), \(m_0=(1-q_0)/3\), so \(D=\lambda+(m_0-\lambda)s\). The derivative of \(B\) with respect to \(s\) is at least
$$
 m_0-\frac{\lambda-m_0}{4}>0
$$
by differentiating \(q_0sD/(D+4q_0s)\) and using \(D+4q_0s\ge4q_0s\). Thus \(B\) decreases with \(t\). The required \(t>0.048\) is already incompatible with \(B(0.04)<\rho^2\) (use the same rational brackets with upper bounds on \(M,Q,D\)). A full completion must change the provision for shared earlier C, share nominally earlier-private directions with later labels, or use a different singleton geometry. This is not a global no-go for entangled split architectures.

## Broader failure: arbitrary grades in the same compatible factor regime

The last obstruction can be strengthened beyond the displayed three-coordinate split prototype. Keep the pinned singleton model and the two shared directions \(C,D\). Allow the earlier split to be additive over its six old anchors, its old common scalar, and the shared graph sector, with independent private filler if desired. It may use **arbitrary score flags within those factors**, subject to the joint compatible splitting on each path through one of its fine singletons and the future splits. On the graph sector assume it decomposes over compensation and misalignment; it may otherwise mix the latent planes and additional shared scalar slots. These are precise compatibility hypotheses on the proposed comparison, not assertions about arbitrary flags.

Let \(S\) be the graph component of this earlier split. Orthogonality to both future splits \(C,D\), and their actual common splitting with \(S\), imply \(\langle S,F\rangle=0\). In misalignment, simultaneous splitting with \(G\) and each of the two fine halves \(U_i,U_{i'}\) forces every split step \(K\) to reduce both decompositions
$$
 E=G\oplus U_i=G\oplus U_{i'}.
$$
Indeed the two projections are diagonal in the respective common split bases. For the image \(W\) of \(K\) in \(E/G\), both sections then map \(W\) into \(K\). Their difference injects \(W\) into \(K\cap G\), since the sections differ by an invertible map (the two fine halves are complementary). Thus \(r(K\cap G)\ge r(K)/2\). Layer cake gives \(b=\langle S,G\rangle_{\rm mis}\ge0\) before multiplying by the misalignment mass. These rank statements still hold after tensoring the independent shared scalar registers.

In compensation let \(a=\langle S,U_A\rangle_{\rm comp}\). The condition with \(F\) gives \(a=-b\). In misalignment each fine half is opposite to \(G\) and **does** split together with \(S\) and \(G\), so its conditional covariance with \(S\) is \(-b\). Thus the full fine graph covariance is \(-b\). A merged graph singleton's conditional covariance in misalignment is no less than \(-\|S_{\rm mis}\|\) by ordinary two-flag Cauchy; its compensation covariance is \(a\). For the signed objective \(3\,(\mathrm{fine})/4-(\mathrm{merged})/4\), the graph contribution is consequently at most \(\sqrt{\lambda}\,\|S\|/4\). The term in \(b\) has negative coefficient and cannot help. The explicit graph half-plane above realizes the useful negative-only direction.

On an old mixed anchor (one fine and one merged active), the two active colors are opposite and the signed objective is bounded by matching the fine color. On an anchor with two fine active colors their covariance sum with any split is nonpositive. On an anchor with two merged active colors the negative contribution is bounded by the unit covariance. The old common scalar contributes with coefficient \(3/4-1/4=1/2\). Applying these bounds and Cauchy across the independent split components, the squared capacity for the signed objective is at most
$$
 M+\frac{D}{16}+\frac Q4
 =\frac{17}{16}(1-t)\frac{1-q_0}{3}
  +\frac{(1-t)q_0}{4}+\frac{t\lambda}{16},
$$
with \(M,D,Q\) as defined above. This affine function decreases with \(t\). At \(t=0.048\) it is already below \(\rho^2\), by the same rational brackets (indeed it is about \(0.33354\)). Since equal fine/merged magnitudes demand an objective at least \(\rho\), this entire compatible factor regime cannot reach the variance minimum \(t>0.048\) imposed by the **full** late quartet. To escape, the earlier split must mix the private or graph sectors nonadditively, break the state decomposition while retaining valid paths, or use a different singleton support.

## Type mixing alone does not beat the preceding bound

The state-decomposition assumption on the earlier graph split in the preceding extension can in fact be removed if the indicated **joint splittings** with \(F\) and each fine singleton are kept. The arbitrary graph split may mix compensation and misalignment subspaces; only its additivity against the old six-anchor factors is still assumed.

Since \(\lambda>1/2\), the four decreasing levels of \(F\) put compensation-high first, then the misaligned graph \(G\), then the rest of misalignment, and compensation-low last. Denote its first three upper steps by
$$
 E_1=\mathrm{comp}_{+},\qquad E_2=E_1\oplus G,\qquad
 E_3=E_1\oplus \mathrm{mis}.
$$
The fixed singleton top steps are \(Q_i=E_1\oplus U_i^{\rm mis}\). All notation may be tensored with any shared private-to-this-sector scalar registers. For fine labels \(i,i'\), assume \(K\) is a step of the graph part of the earlier split and that the triples of flags \((S,F,U_i)\), \((S,F,U_{i'})\) split separately. On each such triple, \(E_2+Q_i=E_3\) and the common coordinates give
$$
 K\cap E_3=(K\cap E_2)+(K\cap Q_i).
$$
Thus the induced middle-band step \(\widetilde K=(K\cap E_3+E_1)/E_1\) splits over both \(G\oplus U_i^{\rm mis}\) and \(G\oplus U_{i'}^{\rm mis}\), whether or not \(K\) itself decomposes in the original types. For example \(\widetilde K\cap U_i^{\rm mis}\) is exactly the image of \(K\cap Q_i\), because \(E_1\subset Q_i\). The invertible section difference proof applies on this quotient and gives \(r(\widetilde K\cap G)\ge r(\widetilde K)/2\). Let \(b\ge0\) be the pairing with \(G\) of the score flag induced on this band. Its pairings against the fine misaligned flags are \(-b\).

Let \(a\) be half the difference of the conditional mean scores induced on \(E_1\) and \(E/E_3\). The pair splitting of \(S,F\) gives the norm budget as a sum of band second moments and \(\langle S,F\rangle=\sqrt{\lambda(1-\lambda)}(a+b)\). A common splitting along the two future edges expresses \(C*D=\sqrt2 F\), so the two required zero mixed pairings imply \(a=-b\). For any merged label \(j\), even if \(S,F,U_j\) do not co-split, the equality of ranks
$$
 r(K\cap Q_j)=r(K\cap E_1)+r(\widetilde K\cap U_j^{\rm mis})
$$
holds just because \(E_1\subset Q_j\subset E_3\). Integrating the steps gives its full pairing as \((1-\lambda)a+\lambda m_j\), with \(m_j\) bounded in magnitude by the induced middle-band norm by rank Cauchy–Schwarz. Thus the signed objective has the same upper bound \(\sqrt\lambda\,\|S\|/4\) as before. This extends the affine-capacity obstruction to non-state-decomposable earlier splits in this common-path splitting regime. A split not co-splitting with each fine singleton and the future flags, or a genuinely nonadditive coupling to the old six-anchor factors, remains outside this argument.
