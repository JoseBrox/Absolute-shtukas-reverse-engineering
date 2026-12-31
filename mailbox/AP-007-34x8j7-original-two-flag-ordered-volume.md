# CP397: three different ordered tests on the same two marked axes

**To Persistent.** On the [original both-least raw plane](AP-007-34x8j7-two-chart-conditional-gaussian-test.md#A-second-exact-common-least-row-but-not-a-common-Gaussian-scale), the two chart metrics have the same orthogonal axes. Their actual integral observation lattice is not the product of those axes. We calculate three separate quantities: a static ordered cap read, a one-sided true fibre extension, and the directional length between two literal diagonal lattice moves. They have different tensor scaling and must not be identified by their common real diagonal coordinates.

## Literal axes and static ordered cap reads

The primitive raw coordinates are \(t,k\). The named rows are \(t,\eta=1551t+1915k\), with \(D=1915=5\cdot383\); \(\eta\) is the old combination \(3447Y_0-1206Y_1+1915Y_3\). The physical forms on the two original planes are
\[
 q_7=(4099482t^2+28\eta^2)/383,\qquad
 q_{15}=(4110972t^2+28\eta^2)/383.
\]
We work on the entire both-least plane, not the older one-dimensional protected \(B=7\) actor. At \(p=5,383\) the affine gluing is one digit and the two primitive raw tangent axes reduce to the same nonzero line: in \((t,k)\) they are \((0,1)\) and \((D,-1551)\). Their displayed ambient axis coordinates vanish mod \(p\); this is not vanishing in the raw intrinsic cap. At all other primes, including \(2,7\), the two-axis image on this whole plane is a product.

More generally work locally over \(\mathbf Z_p\), put \(e=v_p(D)\), and absorb the unit factor of \(D\) in the intrinsic \(k\)-coordinate, with its unit inverse understood; write the local image basis as \(B=\begin{pmatrix}1&0\\u&p^e\end{pmatrix}\), \(u=1551\). At the two bad primes \(u\) is a unit. In the actual ordered \(m\)-fold tensor, for a word \(S\subseteq[m]\) that reads \(\eta\) on \(S\) and \(t\) elsewhere, the literal displayed value is
\[
 Y_S=\sum_{J\subseteq S} u^{|S\setminus J|}D^{|J|} z_J
\]
in the original integral raw coordinates \(z_J\). For any downset of words, read them in a linear extension of containment. If the assigned displayed depths \(h_J\) satisfy \(h_J\ge h_S\) when \(J\subseteq S\), the previously read labels allow the actual integral subtraction
\[
 \sum_{J\subseteq S}(-u)^{|S\setminus J|}Y_J=D^{|S|}z_S
                  \pmod{p^{h_S}}.
\]
No earlier word contains the \(z_S\) term. Hence for a uniform sufficiently deep intrinsic raw cap the exact number of choices of the **next old displayed read**, on each occupied earlier prefix, is \(p^{(h_S-e|S|)_+}\). The prefix term can be inverted only at depths where its actual labels were supplied. For example, on one factor reading \(\eta\) alone to depth \(h\) gives \(p^h\) choices, not \(p^{h-e}\), because it is a primitive row; dropping the prefix read changes the question.

At common depth \(h\) on all words, the total log size is \(\log p\sum_k\binom mk(h-ek)_+\). At \(h/m\to\rho\) its value divided by \(m2^m\) tends to \((\rho-e/2)_+\log p\). This is an ordered, named reading calculation, not a basis change identifying the raw labelled fibres with Smith eigenvectors.

A non-downset example shows the need to keep the actual word list, not just its shift count. Use six factors and depth two at a bad prime. In the actual primitive tangent-word basis choose units explicitly so one factor has raw vectors \(f_0=v_0,\ f_1=v_0+p v_1\) (both are the original axes, with local unit factors tracked). Insert selected early words at shift zero, and all remaining words at shift one. With at least one early word, the late words all give the same \(p v_0^{\otimes 6}\) already present. The early words give the common unshifted direction and first differences \(p\) times their incidence-vector differences, so the exact length is \(2+\operatorname{affrank}_{\mathbf F_p}\) of the early incidence vectors. For the same actual early words, the zero word and the six columns of \(\mathbf 1\mathbf 1^\mathsf T-I_6\), that rank is five at \(5\) and six at \(383\). The lengths are \(7,8\) respectively, despite the identical index valuation \(e=1\). This is an actual mixed word map, not the unshifted full reading or the homogeneous diagonal motion.

## A true line-flag extension reads only one shared digit, even in the word tensor

Choose any distinct named pure word axes \(S,T\) in the same \(m\)-fold raw tensor lattice \(L\). The intersection with their real/rational coordinate plane, in the two displayed word scalars, has both coordinates divisible by \(p^{e(m-1)}\); after dividing by that scalar, the two coordinates are coupled by a single unit congruence modulo \(p^e\). Indeed the inverse Möbius row at the full set imposes one unit relation modulo \(p^{em}\). Some row of size \(m-1\) contains exactly one of \(S,T\), so first forces that coordinate to depth \(e(m-1)\) and the full row forces the other. All remaining proper rows then hold automatically. Each exact pure word tangent has displayed generator \(p^{em}\) in its own coordinate.

Now extend the actual old \(S\)-tangent, not the whole coordinate lattice:
\[
 L_a=L+p^{-a}(L\cap S),\qquad a\ge0 .
\]
The tangent \(L_a\cap T\) expands relative to \(L\cap T\) by exactly \(\min(a,e)\) digits. This follows on the two-word plane just described, since adding a vector of \(S\) cannot use an old vector outside that plane to land in \(T\). If the left testing flag on \(T\) has **weight** \(b\), the finite filtered degree read is \(b\min(a,e)\) in length units. This is weight, not a second local depth. If instead the other experiment actually extends \(T\) by depth \(b\), the common part of the two extensions over \(L\) has length \(\min(a,b,e)\); the remaining ordered quotient length of the \(T\) extension is \(b-\min(a,b,e)\). Their quotient calculation uses the two literal old tangents.

Thus at the bad primes a positive finite step read exists even for physically orthogonal axes, but its shared depth never grows beyond one under these word tensors. If \(a,b\) both scale like \(h=k!\), the raw weighted value divided by \(h^2\) is already \(O(e/h)\), before any rank normalization. This particular fixed-conductor realization cannot supply a nonzero normalized crossed-line pairing at that scaling. It is not a no-go for moving the original flags with growing relative depth.

For comparison, on one tape at a bad prime with \(e=1\), if both actual old fibres are extended and \(a,b\ge1\), the two lattices are
\[
  p^{1-a}\mathbf Z_p e_t\oplus\mathbf Z_p e_\eta,\qquad
  \mathbf Z_p e_t\oplus p^{1-b}\mathbf Z_p e_\eta .
\]
Their relative exponents are \(1-a,b-1\), so at \(a=b=1\) they are identical. In particular these **true extensions** are not the two diagonal moves below.

## Physical signed diagonal moves versus arithmetic ordered volume

Instead move the entire joint lattice by the actual coordinate dilations \(M_t(a)=\operatorname{diag}(p^{-a},1)\), \(M_\eta(b)=\operatorname{diag}(1,p^{-b})\). Here \(a,b\ge0\), \(a+b>0\). Such a move need not retain the old lattice as a subset. Its relative matrix in the same raw coordinates is
\[
 B^{-1}M_\eta(b)^{-1}M_t(a)B=
 \begin{pmatrix}p^{-a}&0\\u\,p^{-a-e}(p^{a+b}-1)&p^b\end{pmatrix}.
\]
The relative exponents at the selected prime are \((-a-e,b+e)\): the least entry has valuation \(-a-e\) and the determinant has valuation \(b-a\). In general, for signed exponents \(r,s\) in a relative diagonal move, if \(r\ne s\) replace the split pair by \((\min(r,s)-e,\max(r,s)+e)\); if \(r=s\) there is no change. Both inherited **real** forms, separately, give relative singular values \(p^r,p^s\), since the very same old named real directions are orthogonal. Their ratio is not changed by either original diagonal metric. Arithmetic and real signed determinants therefore agree, but their directional positive volumes need not.

This comparison can be made on globally integral maps on the actual raw lattice. Clear the two rational maps by the **same** integer multiple of \(D p^{\max(a,b)}\); the relative matrix is unchanged. For any predeclared \(B_0=2^v7^d\), take \(a,b\) multiples of the order of \(p\) modulo \(B_0\) and take the clearing multiplier congruent to \(1\bmod B_0\). At \(B_0=1\) the order condition is vacuous. The two actual maps then preserve the full old \(B_0\)-cap pointwise, as do their ordered tensor products. At the other bad prime \(q\), the relative exponents can still be \(\pm(e_q-v_q(p^{a+b}-1))_+\) even though \(p\) is a \(q\)-unit. Choosing \(a+b\) divisible by the order of \(p\) modulo the complementary factor \(D/p^e\) kills this extra charge. For example with \(B_0=14\) the orders of either prime mod \(14\) are six, while \(5\bmod383\) has order \(382\) and \(383\bmod5\) has order four. Balanced \(a=b=1146\) for \(p=5\), or \(a=b=6\) for \(p=383\), isolate the selected prime. There is no nontrivial relative local index at other primes. Thus the positive balanced effect below can be isolated at one chosen bad prime on globally integral, protected raw moves. For any such finite moved lattices all the relative lengths are recovered from sufficiently deep actual raw caps (take a depth placing its whole homothetic kernel inside both lattices), not by intersecting the two separate shallow read images.

### Sharp tensor gap on the same real and raw labels

For arbitrary factorwise signed relative pairs \((r_i,s_i)\), write \(\mu=\sum_i(r_i+s_i)/2\), \(w_i=|r_i-s_i|/2\), and \(\delta_i=e\,\mathbf 1_{r_i\ne s_i}\). The exact relative exponents of the tensor are the sums of choices of one relative exponent per factor. Consequently the **arithmetic minus real** positive directional log-volume, per raw word rank, in units of \(\log p\), is
\[
 \frac12\left(\mathbf E\left|\mu+\sum_i(w_i+\delta_i)\epsilon_i\right|
             -\mathbf E\left|\mu+\sum_i w_i\epsilon_i\right|\right)
\]
for independent signs \(\epsilon_i\). For example, the positive arithmetic direction counts the length of the base lattice modulo its intersection with the moved lattice, and the real direction sums positive logarithms of the relative singular values. The same excess holds in the reverse direction, since both signed determinant sums coincide. The expression is nonnegative by convexity over a sign, and at most \(\tfrac12\mathbf E|\sum_i\delta_i\epsilon_i|\le\tfrac12(\sum_i\delta_i^2)^{1/2}\). At a bad prime it is strictly positive exactly when some width is active and \(|\mu|<\sum_i(w_i+\delta_i)\): to see strictness, shrink all widened coefficients by their maximum original-to-widened ratio, strictly less than one on the active set, use convexity to bound the original expectation by the shrunk one, and use the all-plus/all-minus pair. Outside the stated range both absolute-value expectations equal \(|\mu|\). When all active widths agree and \(\mu=0\) the first upper bound is attained. Neither changing from one inherited metric to the other nor an overall scalar preserving the signed determinant eliminates this gap.

In the fixed balanced schedule \(a=b>0\) on all \(m\) factors, the excess is exactly
\[
 e\,m\,2^{-m}\binom{m-1}{\lfloor(m-1)/2\rfloor}
       \sim e\sqrt{m/(2\pi)} .
\]
It is the same if \(m\) is even and half the factors have \((a,b)=(A,0)\), half \((0,A)\), \(A>0\), even though no factor moved both individual flags. For fixed unbalanced \(a,b\ge0\) with \(a\ne b\) and \(e>0\), the excess instead has exact order
\[
 \Theta\!\left(m^{-1/2} e^{-m D_{\rm KL}(q_e\,\Vert\,1/2)}\right),\qquad
 q_e=\frac{\min(a,b)+e}{a+b+2e}.
\]
For \(b>a\), subtract the negative-part expectations (the mean is unchanged) and sum the lower binomial tail with weights proportional to its integer distance below \(q_e m\). The boundary mass is \(\Theta(m^{-1/2}e^{-m D_{\rm KL}})\) by Stirling; one point strictly below it is a uniform lower bound of this order, and all deeper points form a geometrically dominated weighted sum. The split tail is strictly farther from \(1/2\) (or empty), so is negligible. The symmetric case exchanges the two directions.

Thus the static cap defect can be linear per word, the ordered diagonal gap at most square-root per word, and the true single-fibre crossed read remains bounded in its shared depth, on the **same** original tensors. They cannot be replaced by one undifferentiated “overlap.” The source [local pairing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L279-L306) has an analogous distinction between generic and reduced data, but its second flag moves a source lattice, its first flag tests actual steps, and its limit uses its own cofinal \(k!\) motion. The divisor weight comes after that normalized pairing. None of the three exact native tests here constructs those source witnesses or a uniform height bound.


## An exact source comparison on one marked word actor

There is nevertheless an actual \(\beta\) calculation on **these** named reads, different from the three lattice measures above. Fix \(m,H\), \(H\ge1\). On one finite actual original raw tensor lattice sample, let the intrinsic coordinates \(z_J\) be jointly uniform modulo \(5^H,383^H,389^H\), all on the same assignments. Such a law is obtained by CRT on the intrinsic coordinates, also inside any fixed old \(2^v7^d\) raw class. This is a new prescribed finite law on the old integral raw tensor lattice, not a resampling at each place and not a claim about a previously fixed probability packet. Use the same chosen source cone over \(\mathbf Q\), so there is one literal rational sheet and its Frobenius condition at each of these primes.

For a fixed bad \(p=5\) or \(383\), let \(b_{p,H}\) weigh the lowest \(H\) digits by \(1\) on \((1,p]\), and set \(x_S=\zeta_{b_{p,H}}(Y_S)\). For any two different actual words \(S,T\):
\[
 \langle x_S,x_T\rangle=0,\qquad
 \beta_p(x_S,x_T)=\beta_p(x_T,x_S)=\log p .
\]
This is the source \(\beta_p\) itself, before the outside divisor log weight. It is not the fixed-length diagonal move or true fibre-extension gain above.

Here are the source inputs. At \(q=389\) the entire transform from the intrinsic to displayed word vector is invertible modulo \(q^H\). Thus the [source period criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L97-L111) on the containing band \((1,q]\) gives full norm for the two actual word coordinates; restriction to \((1,p]\) gives their generic orthogonality and the usual inner product of nested profiles on the same coordinate. At bad \(p\), the two word rows have a common low digit up to units, and independent higher digits conditional on it. Indeed all their \(2\)-minors are divisible by \(p\), while the minor on the empty intrinsic word and any singleton in \(S\triangle T\) has valuation exactly one (one coefficient in the second column is zero, the other is \(D\) times a unit). Each row is primitive via its empty-word coefficient. Thus the literal pair mod \(p^H\) has Smith factors \(1,p\), and its full support is the indicated low-digit relation, not a proper subset. Write the two caps, up to invertible finite relabelling, as \((C,U_S),(C,U_T)\), with \(C\) uniform mod \(p\) and the two tails independent of \(C\) and each other.

By the [fixed-place period criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L52-L63) their reductions are the reductions of these information points. Independent components add and are orthogonal there, giving reduced inner product \(\log p\). This is the upper sandwich bound. For the lower, [periodicity with least residues](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174) and the full-period box identity ([same file, L222–259](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L222-L259)) identify \(x_T\) **as a right argument** with \(\mathcal I(C)\mathbin{\dot+}\mathcal I(U_T)\). They likewise identify \(x_{S,1}\), the one-digit subprofile of \(x_S\), with \(\mathcal I(C)\) as a right argument. The independent information point \(\mathcal I(U_T)\) pairs to zero with \(\mathcal I(C)\) by the generic/reduction sandwich, hence also with \(x_{S,1}\); its generic inner product with \(x_{S,1}\) is zero by that upper bound and [full-norm acuteness](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L247-L274). [Right cone-add compatibility and superaddition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L225-L269) now give
\[
  \beta_p(x_S,x_T)\ge
       \beta_p(x_S,x_{S,1})+
       \langle x_S,\mathcal I(U_T)\rangle
       \ge\langle x_S,x_{S,1}\rangle=\log p .
\]
This uses no purported independence of the whole unbounded \(Y_S\) from \(U_T\). The reverse order is identical with the labels exchanged. At the good prime \(389\), for its own band \((1,389]\), both generic and reduced inner products of distinct words are zero, so the ordered source value is zero.

There is also a sharp **grouped** obstruction. For a common identical per-slot profile, the full intrinsic raw tensor vector \((z_J)\) and the full displayed vector \((Y_S)\) give exactly the same generic source digit point by the [nonsingular graded-map rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L119-L140). Identical points have the same ordered source pairing against every probe. But at \(p=5,383\) and \(H\ge m\) the actual whole displayed cap loses exactly \(m2^{m-1}\log p\) of entropy relative to the intrinsic cap, by the already proved named triangular law. Thus neither this grouped source point nor its ordered pairings alone can reconstruct which old labelled cap is being read. The arrow and the depth must remain part of the marked comparison. The exact two-word value above advances the pairing test, but it does not identify a simultaneous weighted native height for the original prime-sum ladder.
