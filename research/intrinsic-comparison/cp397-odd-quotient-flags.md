# CP397: the odd sample needs more than quotient flags

Take the actual uniform odd specimen from [the fixed-prime CP397 test][fixed], using the original common-held raw chart. Here \(G=(\mathbf Z/7^4)^2\) is the uniform \((\kappa,c)\) sample, with source sheets \(V_\pm=\kappa\pm i c\) over \(\mathbf Q(i)\). Adding a genuine odd sample removes the binary-support obstruction, but merely scoring two nested chains of literal raw quotient observations still cannot reproduce the actual source pairing. The failure is at the generic filtration and its reduction, even if the native cap maps are faithfully represented.

## 1. Two raw subgroup flags lie in one genuine coordinate frame

Let \(0=H_0\subseteq\cdots\subseteq H_r=G\) and \(0=K_0\subseteq\cdots\subseteq K_s=G\) be any subgroups in two chains. These may include all congruence kernels of chosen nested \(\kappa,c,d,\rho\) linear readings, with \(d=-7\kappa+4c,\ \rho=7\kappa\). They may be nonsplit. Put \(P_{ij}=H_i\cap K_j\), and choose additive representatives \(S_{ij}\), including zero, for
\[
 P_{ij}/(P_{i-1,j}+P_{i,j-1}).
\]
The product of the \(S_{ij}\) maps to \(G\) by addition. It is a bijection of **sets**: the filtration of \(H_i/H_{i-1}\) by \((P_{ij}+H_{i-1})/H_{i-1}\) has precisely the displayed successive quotients by the modular identity. Choosing the representatives successively across a row and then across rows covers \(G\) once. Doing it in the other order gives the same sum (the group is abelian). In the \(H_i\) quotient the remaining rows are exactly its coordinate read; for \(K_j\) the remaining columns are the read. No section as groups is asserted. Counting provides an independent check:
\[
 |S_{ij}|=\frac{|P_{ij}||P_{i-1,j-1}|}{|P_{i-1,j}||P_{i,j-1}|},
 \qquad
 \prod_{a\le i,b\le j}|S_{ab}|=|P_{ij}|.
\]
Under uniform \(G\) the coordinates are therefore actually independent and uniform. A nontrivial cell has size \(7^k\) and can be represented by \(k\) independent ordinary 7-symbol sites. One local permutation implements the whole product frame for both operands: on the finite union of the original specimen support and the reference sites, the two uniform product readings have equal fibre sizes, so match those fibres bijectively. This does not add a separate random sample to either operand.

For an original marked example, the \(c\) and \(d\) readings at depth one depend on the same \(c\bmod7\) because \(4\) is invertible there. At depth two the actual pair determines \(c\bmod49\) and \(\kappa\bmod7\), not \(\kappa\bmod49\). Thus there are \(7^3\) joint outcomes and \(7^5\) raw specimens per outcome, with the original \(\rho\bmod49\) retained. These exact kernel/cap facts do not represent the two source operands.

## 2. Why that frame kills the analytic gain

By a scored quotient flag here we mean the information points of its successive uniform quotient readings, used as the nested steps of a partition profile; equivalently, assign the corresponding nonnegative scores to the independent blocks determined by the flag. In the common product frame from §1, the **same** local permutation writes the two points as ordinary Gaussian partition-profile points. The source [reduction of partition profiles][reduction] sends each to the same partition profile in the special fibre, with the same norm normalization. In this fixed coordinate frame the sum of the coefficient vectors is the cone sum of the points, both generically and in the residue model. Polarization therefore preserves the pair's generic inner product under reduction at every prime, regardless of site alphabet. The source [pairing sandwich][pair] then forces
\[
   \langle y,x\rangle \ \le\ \beta_p(y,x)
     \ \le\ \langle\overline y,\overline x\rangle
     =\langle y,x\rangle .
\]
This is a class of **generic** interpretations of two flags, not a claim about arbitrary models of their finite caps, arbitrary nonlinear observations, unbounded moving supports or general HN-generated points. In the actual fixed-prime test, the lower one-digit profile and the upper polygon lie on disjoint generic periods, but the source pairs the high input positively with the polygon. Hence the two-chain interpretation cannot realize both the generic and prime pairings in that test, even ignoring the inherited physical real metric.

Three actual linear reads already escape the *common-coordinate* premise: \(\kappa\bmod7,\ c\bmod7,\ (\kappa+c)\bmod7\) are pairwise independent, but their joint entropy is \(2\log7\), not \(3\log7\). If they were readings of blocks in one independent site frame, pairwise independence would make those blocks disjoint, which contradicts their joint dependence. This does not on its own construct a two-operand prime gain; it identifies one place where extra joint structure can enter without replacing the original raw chart.

## 3. A held-out source pairing changes when the kernels and full real Gram do not

Use the concrete fixed-prime test with \(I=(1,8/7]\). Let \(a_H\) be the one-digit unit profile on the identity sheet on \(7I=(7,8]\). The original upper polygon \(u\) is on the conjugate sheet, at \(49x\) for \(x\in I\), with digit weights \(8x,x\). Change only its sheet to the identity sheet to obtain \(u'\), keeping the same raw specimen, ranges and weights.

The source [same-pairing polygon theorem][move] applies with lower period starting at \(7\), other start \(8\), two digits and this very same \(V\) uniform modulo \(7^4\). Choose the base slope functions \(\mu,\mu/7\) on the identity sheet on \((7,8]\) and zero off it. Both satisfy that theorem's upper bound by \(\mu\). Moving the polygon from the upper interval back into this period swaps sheets by Frobenius and preserves the pairing in its **second** argument. Thus \(u\) moves to \(b\) on the identity sheet with weights \(8\mu/7,\mu/7\); \(u'\) moves to the identical weights \(b'\) on the conjugate sheet. This does not move the polygon down to the period starting at \(1\), where the corresponding first slope would exceed the allowable value.

On the period starting at \(7\), decompose \(b\) into \(\mu\) on the first digit and \(\mu/7\) on the first two digits, on the selected sheet and band. These are precisely central components on the one-digit and two-digit full period stacks by the source [central orbit extension][orbits]. The source's [central pairing rule][central] computes the first by preserved reduction and adds the second by the exact inner product with \(a_H\). It follows that
\[
  \beta_7(\zeta(a_H,V),\zeta(u,V))
    =\int_7^8(8\mu/7)\,\frac{d\mu}{\mu}=\frac87,\qquad
  \beta_7(\zeta(a_H,V),\zeta(u',V))=0 .
\]
This is not a symmetry argument for the first argument of \(\beta\).

Both upper polygons have the same generic norm squared \(975/98\), and both have zero generic inner product with either of the two lower one-digit points. The lower points have norm squared \(\log(8/7)\) and zero cross product by their disjoint supports. These are the source's [full generic Gram identities][full-norm] for the uniform list of digit periods, not fitted numerical norms. At \(7\), the two sheet values \(V_\pm\) have exactly the same divisibility kernels at every depth, namely both \(\kappa,c\) divisible by \(7^h\). The prime over \(2\) is also conjugation-stable, so its conjugate divisibility kernels agree there as well. In both tests the same \(\kappa,c,d,\rho\) maps and their caps are present. Thus the full generic Gram and these joint scalar kernel data fail to determine even that one source pairing. The signed, sheet-resolved maps and their actual Frobenius orbit distinguish the outputs; a model retaining them or the full cofinal labelled Rees operands is not ruled out.

## 4. Separately, whole-chart isometry is obstructed

For the uniform rational sample choose the balanced representatives \(-1200,\ldots,1200\) in each of \(\kappa,c\). Then conjugating the source sheet is implemented by one involution \((\kappa,c)\mapsto(\kappa,-c)\) on that very specimen, not by choosing separate representatives for the two sheets. Its action in the source is isometric and equivariant on the genuine digit points. On the [original two held lifts][literal] \(U,V\), however, the literal Frobenius Gram is
\[
 \begin{pmatrix}19898&-960\\-960&5123047750\end{pmatrix}.
\]
Thus \(U+V\) and \(U-V\) have a squared-norm difference of \(-3840\) under the proposed involution. This forbids an isometric intertwiner for the **whole** inherited chart, even up to multiplying the metric by one common positive scalar. It does not by itself forbid a bridge for two particular scalar pairings.

The inherited least-raw metric with the same two fifth holds does not repair it. Polarizing the [anchored least-energy formula][least] for the aggregate vectors \((1,-2,4,-8),(0,1,-2,4)\) uses
\[
  \frac{\sum_i w_i X_iY_i}{5}
   +\frac{289\,g(X)g(Y)}{46759}
   +\frac{q(X)q(Y)}{86190},
  \quad w=(4,4,4,3),\quad g=6X_0+17X_1,\quad
  q=(-153,-18,21,-36)\cdot X
\]
on this held plane, and gives \((A,B,C)=(4804584757/79022710,-1214797526/39511355,125401469/7902271)\), in the notation \(A\kappa^2+2B\kappa c+Cc^2\). The unique linear isometric involution fixing \(\kappa\) and negating its kernel acts by \(c\mapsto-c-2(B/C)\kappa\). In the least metric \(B/C\equiv5\bmod7\); in the literal raw one \(B/C\equiv3\bmod7\). At the primitive \(U\) this changes the first \(c\) digit by \(4\) or \(1\), respectively, whereas the actual specimen involution fixes \(c=0\) there. Thus the usual orthogonal recentering changes a named cap. On a fixed \(\kappa\) slice, differences still see only \(C(\Delta c)^2\); a paid new kernel metric or a nonlinear pairing-only bridge remains open. The [exact replay][replay] checks the physical metric, counts and rational integrals; the source pairing argument is not a new Lean formalization.

[fixed]: cp397-held-volume-row.md#5-a-nonzero-fixed-prime-test-on-the-original-raw-sampling-chart
[least]: cp397-anchored-gaussian-calibration.md#L50-L60
[reduction]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Reduction.lean#L90-L107
[pair]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L279-L303
[move]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean#L209-L227
[orbits]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Orbits.lean#L408-L428
[central]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L273-L291
[full-norm]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L422-L469
[replay]: ../../computations/support/cp397-odd-quotient-flags.js
[literal]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4cb9fa1955351bf8ec3814a28169d5829d3a3200/computations/support/cp397-marked-spectral-slope.js#L5-L9

## 5. The missing pairing has a positive source height cost

The quotient-flag obstruction is not just about the choice of alphabet. In the actual fixed \(\mathbf Q(i)\) source family, put \(\nu=\log7\) and let \(H_\Lambda\) be the source Lipschitz height. The [divisor excess bound][excess] with divisor \(7\) uses the [divisor decomposition][height-bound], so the excess here is \(\nu\beta_7-\nu\langle\cdot,\cdot\rangle\), since \(7\) is inert of order one and its normalized prime weight is \(\nu\). For the actual high input \(y=\zeta(a_H,V)\) and target \(z=\zeta(u,V)\) from §3, the excess is exactly \((8/7)\nu\). Their norm squares are \(\ell=\log(8/7)\) and \(975/98\), respectively. Thus for \(\Lambda\ge2\nu\sqrt{975/98}\),
\[
 H_\Lambda(y)+\sqrt{2\nu\ell H_\Lambda(z)}\ \ge\ \frac{8\nu}{7}.
\]
In particular \(H_\Lambda(y)+H_\Lambda(z)\ge \nu(8/7-\ell/2)\), since \(\sqrt{C h}-h\le C/4\) for \(h\ge0\), \(C=2\nu\ell\). If the first point is required to have height zero, the target instead needs height at least \(32\nu/(49\ell)\). These are lower bounds for the source height on points reproducing the stated pair and norm data, not for the Frobenius norm of an arbitrary native specimen.

The source's [height-zero rules][height-free] apply to given partition profiles, information points of arbitrary local observations (including nonlinear ones), and the specified opposite-information points. The free class stays free under conditional projections, nonnegative scaling and cone addition by the same height inequalities, and under metric limits by continuity. Any two points in that class have zero divisor excess. Thus such operations cannot repair the CP397 pairing even after adding genuine odd observations; they require a non-free step in this chosen source model. This does not claim that every HN construction stays free or that algebraic subtraction in an arbitrary cone is defined.


### Each operand separately costs height

The same original sample also gives a free probe for each operand. For a profile \(a\) here with \(n\) active digits, write the fixed uniform sample as \(V=D+7^nT\), where \(D\) is the literal low residue and \(T\) the independent upper digits. There are enough upper digits for the relevant full-norm use (\(n=1\) for \(a_H\), \(n=2\) for \(u\)). The source full-norm translation rule and acuteness give \(\langle\mathcal I(D),\zeta(a,V)\rangle=0\). The profile lies under its period stairs, so the [box-representative pairing rule][box] replaces the **second** argument by the low representative \(D\); the free information point is the full-period digit point of \(D\). The full-period centrality and the pairing sandwich then give
\[
  \beta_7(\mathcal I(D),\zeta(a,V))=\operatorname{profileMass}(a).
\]
Here \(\mathcal I(D)\) has height zero and squared norm \(2n\log7\), since the residue field has degree two. Applying the same divisor height bound gives \(H_\Lambda(\zeta(a,V))\ge\operatorname{profileMass}(a)^2/(4n)\) at that operand's admissible \(\Lambda\). In particular the high input has height at least \(\log^2(8/7)/4\), and the upper polygon has height at least \(81/392\). This establishes positive height separately for each actual operand, not just for their sum; the earlier bound on the joint cost is numerically stronger.

## 6. A coherent period ladder obstructs a fixed Euclidean Gram chart

On the same uniform \(V\), for each \(j\ge0\) put \(a_j\) on one digit of the band \(7^j(1,8/7]\) on sheet \(\varphi^j(\mathrm{conj})\). The source orbit move takes each band to the next, uses an admissible unit slope and needs uniformity only modulo \(7^2\). Thus the entire second-argument pairing agrees for all these points. For any two different \(j,k\), the source full-norm theorem uses just their two complete periods, with no bound on their separation: their generic inner product is zero and their squared norms are both \(\ell=\log(8/7)\). The pairing sandwich gives \(\beta_7(\zeta(a_j,V),\zeta(a_k,V))=\ell\) and equality of their reductions.

A Euclidean or Hilbert chart retaining **all** these generic pairwise values must have dimension at least the number of retained indices: its Gram matrix on any finite sublist is \(\ell I\). This does not assert that the source contains an infinite Euclidean flat, that arbitrarily many periods satisfy the same joint full-norm hypothesis, or that finite arithmetic rank is impossible. The distinction is real: in ordinary arithmetic rank two the moving lines \(\langle e_1+7^{h}m e_2\rangle\), for distinct integral \(m\), are generically orthogonal for each scale \(h\); at that scale all their moved lattices \(7^{-h}\mathbf Z_7(e_1+7^{h}m e_2)+\mathbf Z_7^2\) are the same. The rank argument concerns a fixed inherited **Euclidean** Gram realization, not such moving arithmetic lines.

[height-bound]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L66-L71
[height-free]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L589-L626
[excess]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L177-L185

[box]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L222-L229
