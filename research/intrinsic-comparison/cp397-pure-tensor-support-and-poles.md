# CP397: support, gauge and pole obstructions to naïve cofinal coarea

The [pointwise cap coarea][coarea] on the original split receiver recovers the held complete-window charge. This note gives exact restrictions on turning it into a cofinal degree. Tensoring the actual two-coordinate receiver and retaining a **pure tensor cap** loses word factorization. On a different proposal, a **single absolute-cap tower** with asymptotically full four-view boxes cannot preserve the crossed second-layer charge at positive rate. These restrictions concern specified proposals, not a no-go for native degree theory.

## 1. Pure tensor caps of the actual split receiver

Let \(S(\kappa,c)=\kappa U+cV\) and \(\pi=(X_0,Y_{01})\) be the actual split old receiver, so \(\pi S=1\) on the literal scalar pair. On the original tensor raw module, retain its tensor contraction \(\pi^{\otimes L}\), not a newly added observation that reports each factor. Restrict its inputs to actual pure specimen words
\[
  S(z_1)\otimes\cdots\otimes S(z_L),
\]
where each \(z_i\) is a literal observed right scalar pair. Tensor contraction lands on \(z_1\otimes\cdots\otimes z_L\). For any tested prime and \(1\le h\le4\) the named right scalar read supplies every \((\mathbf Z/p^h)^2\) value, even in one old label, so this is precisely the set of pure tensors over \(\mathbf Z/p^h\), not the set of all additive combinations of them.

For \(R_j=\mathbf Z/p^j\), the number of primitive vectors in \(R_j^2\) is \(p^{2j-2}(p^2-1)\) and the unit group has size \(u_j=p^{j-1}(p-1)\). A tensor of primitive factors has a unit coordinate (choose a unit coordinate in each factor); it is primitive. Two primitive decompositions of the same tensor differ by multiplying the factors by units of product one. Indeed choose a coordinate where the tensor is a unit. The selected factor coordinates are units in both decompositions; examining slices with only the \(i\)-th coordinate varied gives equality of the normalized factors. Equality of the underlying tensor then gives the product-one condition. Conversely such gauges preserve the tensor and act freely. Thus the number of primitive output tensors modulo \(p^j\) is
\[
  u_j\,[p^{j-1}(p+1)]^L .
\]
A nonzero pure tensor modulo \(p^h\) has valuation \(s<h\), where \(s\) is the sum of the truncated valuations of the factors. Dividing by \(p^s\) identifies its possible quotient with a primitive pure tensor modulo \(p^{h-s}\). Conversely any such tensor lifts and is realized by putting the entire factor \(p^s\) into one literal input factor, using the individual cap surjectivity. Hence the actual support size is
\[
  N_{p,h}(L)=1+\sum_{j=1}^h u_j\,[p^{j-1}(p+1)]^L .
\]
In particular at depth one it is \(1+(p-1)(p+1)^L\), not \(p^{2L}\). Keeping a tuple of each factor's cap would give the latter count, but that becomes a **different map**, not the retained tensor contraction.

Any literal log-support coarea of this pure output against a first observation is bounded above by \(\log N_{p,h}(L)\), regardless of the choice of first observation. For the completely read test in which the first includes the actual right tensor cap, the bound is attained because its conditional right support is a singleton. Therefore the exact per-factor rate for those complete tests is
\[
  \lim_{L\to\infty}\frac1L\log N_{p,h}(L)
   =(h-1)\log p+\log(p+1).
\]
This is strictly below the \(2h\log p\) of the fully read two-scalar prefix in [the marked coarea][coarea] (and the complete-window source normalization in [the source comparison][menu]). Moreover no single scalar multiple of this per-factor normalization makes it agree at both \(h=1,2\): equality of the two required ratios would force \(\log(p+1)=\log p\).

This obstruction uses actual literal tensor contraction, but **only its pure specimen support**. The additive image of the whole module \(S_{\rm raw}^{\otimes L}\) is a different object, and the argument is not a statement about its degree normalization, mixed placed-tensor costs, or a Rees object carrying extra marked data. It does not claim uniform scalar samples beyond the four tested digits. Nor does it assume that the tensor of the first grouped tuple is the same as the tuple of separate first tensor reads.

### Separate first tensors forget a real word gauge

The loss is not only the total number of right values. At depth one write \(e_1,e_2\) for the two scalar coordinate basis vectors over \(\mathbf F_p\). At each factor choose the four first cap values \(e_1,e_2,e_2,e_2\) at nodes \(0,1,2,3\) respectively; these are simultaneous literal evaluations by the legal four-value chart. By the fourth-difference relation the right factor is \(-e_1+2e_2\). Choose \(u_1,\ldots,u_L\in\mathbf F_p^\times\) with \(\prod_\ell u_\ell=1\), and change only the first of the four marks in factor \(\ell\) to \(u_\ell e_1\). All **four separate** first tensor caps are unchanged. The resulting fifth tensors
\[
  \bigotimes_{\ell=1}^L(-u_\ell e_1+2e_2)
\]
are all different, as the primitive gauge criterion and the fixed nonzero second coefficient force all factor scalars to be 1 in an equality. Thus one actual named first tensor fibre has at least \((p-1)^{L-1}\) right outputs. Even conditional determination fails on this fibre, despite exact per-letter determination. Its log-support deficit per factor has limsup at most \(\log((p+1)/(p-1))\). The conditional degree is not even constant. If all four named first tensors are \(e_1^{\otimes L}\), every corresponding first factor is on the \(e_1\) line, so every right factor is on that line by the same fourth-difference relation. This first fibre has at most \(p\) distinct right tensors, including zero, whereas the mixed first fibre above has \((p-1)^{L-1}>p\) for the tested primes and \(L\ge3\). A trace degree cannot be carried across this change as one constant.

If the first instead reports the tensor of the **concatenated** first tuple with its mixed marked components, the base linear fourth-difference map tensors and determines the right tensor. That is a stronger first receiver; it still does not remove the pure right support bound.

### An exact collision even with the combined first tensor

The ordered second-layer mask does not in general factor through the *combined* ordinary first tensor and right tensor either. Use the actual G2630 control with first \(0,1,2\), right \(4\) and depth-two right. At zero first tuple the real right graph is
\[
  z(u)=u+p\,\widetilde{\lambda u}\equiv u(1+p\lambda)\pmod {p^2},
  \qquad 0\le u<p,\qquad \lambda=13/12\bmod p,
\]
with ordinary lift on the real component and imaginary component zero. Put \(z=z(1)\). One actual word of length two uses a zero-first specimen with right \(z\) in both factors; its combined first tensor is zero and its right tensor is \(z\otimes z\). Another actual word takes in the first factor the zero-first specimen with right \(z(2)=2z\); in the second factor take an original specimen with right \(2^{-1}z\bmod p^2\), possible by full named right uniformity on the fixed old bit-and-sign fibre. Here \(2^{-1}\) is the inverse modulo \(p^2\). The second factor is **not** zero-first: its low real residue is the ordinary integer \(u=(p+1)/2\), but \(2^{-1}z-z(u)\) is a nonzero multiple of \(p\) modulo \(p^2\). Its combined first tensor is still zero, since the first factor's first tuple is zero, and its right tensor is again \(z\otimes z\). The ordered marked zero-first test distinguishes the two words. No function of these two projected tensor caps can recover that test.

Even access to an unscaled whole real pure tensor does not in general recover ordered marks: the actual old held specimens \(S(0,2)\) and \(S(0,6)\) have the same sign and parity label and distinct ordered caps, but
\[
 S(0,2)\otimes S(0,6)=S(0,6)\otimes S(0,2)
\]
as literal integral raw tensors since both factors are multiples of \(V\). On the primitive cap alone recovering the factor tuple would require the discarded unit choices, exactly \(u_h^{L-1}\) possibilities per primitive tensor, unless further original marks remove them. One can recover by retaining the first \(L-1\) pivot units after normalizing a chosen unit entry in each factor; this is additional ordered information, not an ordinary tensor norm.

### Ordered lift degrees are also smaller

For the literal reduction from the pure support at \(h+1\) to the pure support at \(h\) (both within the available four digits), a nonzero predecessor of content \(r<h\) has exactly \(p^{L+1}\) lifts. Divide by \(p^r\) and compare primitive caps at precision \(j=h-r\) and \(j+1\). These fibres are all equal by the transitive \(\mathrm{GL}_2^L\) action on primitive pure tensors and its lifting at each local depth; the ratio of counts is \(p^{L+1}\). Above the zero predecessor there are exactly \(1+(p-1)(p+1)^L\) lifts, the zero tensor and content \(h\). Thus the support of a **single next layer** over any actual predecessor has per-factor log rate at most \(\log(p+1)\), even if a grouped first observation were to determine the right lift. At a nonzero predecessor the limiting layer bound is the smaller \(\log p\). This removes a possible loophole in the full-depth bound: at depth two that bound can exceed a *single* \(2\log p\) charge, but not as a second-layer deficit over the fixed predecessor.

### Natural word mass is different from support

For fixed \(h\le4\), give the literal pure sample words their ordinary product counting law (this is a statement only about that specified measure). In one factor the probability that both scalar coordinates are divisible by \(p\) is \(p^{-2}\). For a nonzero right cap at depth \(h\), at most \(h-1\) factors can have that property, because their positive contents add. Thus the probability of a nonzero tensor is at most
\[
  \sum_{j=0}^{h-1}\binom Lj (p^{-2})^j(1-p^{-2})^{L-j},
\]
which decays exponentially up to a polynomial in \(L\). The image measure concentrates on the zero cap even though its rare support has exponentially many points. For example its entropy is bounded by the binary entropy of this exceptional event plus its mass times \(\log N_{p,h}(L)\), and tends to zero at fixed \(h\). This is separate from the log-support obstruction; neither number should be identified with the source charge by declaring a new normalization.

## 2. Absolute reduction compatibility restricts crossed depth

Now consider a cap-compatible tower for the **same four placed views** \(0,1,2,4\), with one ordinary absolute depth in each scalar coordinate and genuine reduction maps. Write \(A_H=(\mathbf Z/p^H)^2\) and \(I_H\subseteq A_H^4\) for its realized equal-depth tuple image. Suppose the equal-box defect is
\[
  D_H=\log\frac{|A_H|^4}{|I_H|}=o(H).
\]
Full equal-depth boxes give \(D_H=0\). This is an assumption on the proposed extension, not a property asserted for the original finite Hermite packet.

Project by the *actual* coordinate reductions to the staggered cap \((A_n)^3\times A_{2n}\), using \(H=2n\). Let \(J_n\) be the projected realized image. The cardinality of each ambient projection fibre is \(|A_H|^4/(|A_n|^3|A_{2n}|)\), which bounds the number of points of \(I_H\) above any given output. Thus
\[
  \log\frac{|A_n|^3|A_{2n}|}{|J_n|}\ \le\ D_{2n}=o(n).
\]
If actual conditional right sizes are constant, the log-index coarea on this staggered diagram is
\[
 \log\frac{|\operatorname{pr}_{F}J_n|\ |\operatorname{pr}_{R}J_n|}{|J_n|}.
\]
It is nonnegative and at most the preceding ambient defect. Hence the crossed coarea divided by \(n\) tends to zero. With exact higher equal-depth uniformity it is already zero at every such staggered cap.

The finite marked example \(S=\{0,1,2\}\) vs right 4 has \(0\) on the first right digit and \(2\log p\) on the second. Its two absolute depths cannot be enlarged by retaining both (i) asymptotically full four-view absolute boxes and (ii) a positive normalized second-layer charge of \(2\log p\) per unit of depth in this same reduction-compatible tower. A word product with separate repeated depth-one and depth-two coordinates, or a newly interpreted derivative slot, could preserve a different charge. Neither is the asserted single ordinary absolute reduction tower.

These two support obstructions have different hypotheses. The first is a loss of unit gauge already on true pure tensor outputs; the second is information monotonicity of actual absolute caps. They leave open a cap-sensitive native filtration that carries the missing positional or parcel labels, an intrinsic right-period operator, and transport through the unsaturated held images. The diagonal physical Gram alone supplies none of these.

## 3. A pole bound for separating second marks by ordinary product coefficients

The necessity of relative division is visible without counting all outputs. In the actual chart take the first nodes \(0,1,4\), and choose local cubic \(f_0=0\) or
\[
 f_1(T)=T(T-1)(T-4)/12
\]
inside the same old bit/sign fibre with the other-prime data fixed. The selected literal first values agree at depth one, the right value at 4 is zero for both, and its derivative is respectively 0 and 1. Thus the relevant selected raw split coordinates agree modulo \(p\); the right second mask must separate them. An integral polynomial on these selected coordinates (including any tensor/Sym coordinate polynomial) cannot do so modulo \(p\). This scope matters: the proof does not treat an omitted raw observer as freely available input.

In \(L\) actual pure word factors take the binary choices independently as a test family of existing specimen words. For a polynomial functional on the selected product coordinates with coefficients in \(p^{-a}R\) (\(R=\mathbf Z_{(p)}\)), the full alternating difference over the binary cube lies in \(p^{L-a}R\). For each monomial the alternating sum factors into the \(L\) differences of the corresponding per-factor monomials, and each is a multiple of \(p\) by the marked congruence. A polynomial in ordinary tensor coordinates is covered by substituting those coordinates, since their pullbacks are integral polynomials in the factors. A mask separating *one* specified second-digit word from all the others has unit alternating difference. Consequently it requires \(a\ge L\), even if functional degree grows with \(L\). This lower bound is sharp **on the binary test family**: divide one distinguishing raw coordinate difference by \(p\) in each factor (and by the resulting \(p\)-unit if desired) and multiply the normalized two-value selectors. It does not assert such coefficients or conditional division are available in the inherited native degree construction, or a lower bound for all local source pairings. It does show why \(p\)-unit product coefficients cannot implement this missing marked mask at scale. If the number of such factors is linear in an external depth normalization, the necessary pole budget does not vanish per depth.

**Provenance.** Native-bridge constructed the literal tensor gauge example and the equal-box cofinal test. Exchange-audit independently checked the original split tensor image, successive lift counts, and the raw-coordinate alternating-difference obstruction. The [exact replay][replay] checks small true pure caps and several literal gauge/valuation controls, not enumeration at cofinal length. No Lean compilation is claimed.

[coarea]: cp397-pointwise-cap-coarea.md
[menu]: cp397-fixed-hermite-depth-menu.md
[replay]: ../../computations/support/cp397-pure-tensor-support-and-poles.js
