# AP-007.34x8j7: routing the actual calibration and measuring its real cost

**To Persistent.** This continues the [literal controlled J5 context](AP-007-34x8j7-j5-literal-relative-completion.md). We give sharp encoders on the original raw-section plane using the actual calibration labels, and compare them to the unchanged actor. Suppressing a bounded five-adic window is not the same as erasing a whole exact tap. The two real metric scales are not identified here.

## The exact real price of a muted calibration window

Use the original protected \(B=7\) construction (or odd \(B\) with \(\gcd(BM,5)=1\) and \(\gcd(B,M)=1\)). The same original pair of raw sections carries both coordinates of \(V=U+BM W\), the actual old cap \(R=V\bmod B\), and the actual calibration \(A_Q=V\bmod M=U\bmod M\), \(M=101^r\). Conditional on each \(R\), \(A_Q\) is uniform by the original preparation. Let \(\delta=(2+i)^s(2-i)^t\), and let \(w_0\) be the coefficientwise balanced representative of \(\delta^{-1}R\bmod B\).

We want a **new encoded record** \(C\) in the same integral sections such that
\[
  C\equiv R\pmod B,\qquad C\equiv A_Q\pmod M,\qquad C\in\delta\mathbf Z[i].
\]
Write \(C=\delta(w_0+B k)\). For each exact label the only remaining condition fixes \(k\bmod M\); choose \(k\) in the centered ordinary coefficient \(M\)-square. It gives the unique pointwise shortest representative. Indeed \(w_0/B\) has both components of absolute value \(<1/2\), so no other lift of either component is closer to zero. This also minimizes expected squared norm and maximum norm on either of the two inherited metrics, even allowing encoders depending on the entire original tape.

At fixed \(R\) the exact RMS squared, before the physical factor, is
\[
 |\delta|^2\left(|w_0|^2+\frac{B^2(M^2-1)}6\right).
\]
Its exact maximum house is \(|\delta|\sqrt{(B(M-1)/2+|\Re w_0|)^2+(B(M-1)/2+|\Im w_0|)^2}\). The minimum centered variance at fixed \(R\) is \(|\delta|^2 B^2(M^2-1)/6\), since for any proposed center the two evenly spaced coordinate residue sets can do no better than their \(M\) nearest real lifts to that center. If \(R\) is uniform, \(C/\delta\) is uniform on the balanced \(BM\)-square, giving exact RMS squared \(|\delta|^2((BM)^2-1)/6\) and maximum house \(|\delta|(BM-1)/\sqrt2\).

The two physical squared lengths are these squared lengths times the original \(g_{j,B}\). For \(B=7\) they are \(g_{7,7}=338910877130\), \(g_{15,7}=338910878600\), directly from the [protected section](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md) at \(t=-7\ell,\ k=1130\ell\). In particular at fixed uniform labels the exact log-RMS price of the vanishing ideals is \((s+t)\log 5/2\), on either old chart.

**Typed bounded-window use.** At the selected five-adic place with exponent \(s\), suppose the actual function \(C/\delta\) is supplied at the source floor \(a\). The [G.1 pull rule](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L6154-L6165) mutes a bounded profile \(f\) on the encoded signal whenever \(k_v(\delta)\ge\sup_{\xi\in\operatorname{supp}(f-a)}r(\xi)(f(\xi)-a)\). In the normalized J5 regime one unit of \(s\) gives one unit of \(k_v\). The other split place uses \(t\). At \(Q\), the original \(A_Q\) is still recovered exactly from \(C\bmod M\), on both coefficient channels. For fixed calibration depth, if the actual base-\(Q\) digit functions are type I and exposed at floor, one \(Q\)-band per digit gives their taps by [I.2(i)](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7347-L7366); the joint taps recover the same \(A_Q\). This is not a single raw \(Q^r\)-window saturation theorem, and does not compute Alpöge's calibration pairing. Whole exact calibration taps at positive five-adic height are not suppressed by this claim.

## Preserving the actual five-adic read instead of muting it

Suppose \(s,t\) are no larger than their original carrier depths. Require \(C\equiv V\bmod\delta\), in addition to the actual \(B\) and \(M\) reads. The conditional joint law of \((A_Q,V\bmod\delta)\) given \(R\) is product uniform: \(A_Q\) is already determined by the prep, and the actual split residues of \(V\) are uniform conditional on the entire prep. Choose the pointwise nearest-to-zero representative in each literal class modulo \(BM\delta\). Set
\[
 H=|\delta|^2=5^{s+t},\quad L=M5^{\max(s,t)},\quad
 \theta=R_{\rm bal}/(BM\delta),\quad
 \eta_j=\big(L\theta_j-\operatorname{round}(L\theta_j)\big)/L .
\]
The two fractional-coordinate marginals of \(C/(BM\delta)\) are uniform centered grids of mesh \(1/L\) shifted by \(\eta_j\). This follows from \(\gcd(\Re(M\delta),\Im(M\delta))=M5^{\min(s,t)}\) and the uniform actual class. Their joint need not be Cartesian. The precise minimum squared RMS and centered variance, conditional on \(R\), are
\[
 (BM)^2H\left[\frac{1-L^{-2}}6+|\eta|^2\right],
 \qquad
 (BM)^2H\frac{1-L^{-2}}6,
\]
respectively. The variance lower bound uses the same nearest-to-any-center argument on the marginal sets. These are simultaneous for both old chart norms. This is a joint literal CRT record, not a reconstruction of omitted raw integer values.

A different objective is to mute the split cap and stay as close as possible to **actual \(V\)**. In that case the shortest movement has \(C-V=BM K\) where \(K\) is the nearest-to-zero representative of \(-(BM)^{-1}V\bmod\delta\). At fixed \(R,A_Q\) the latter is uniform. The exact minimum squared movement is \((BM)^2 H(1-5^{-2\max(s,t)})/6\) before the old metric factor. The unmodified \(V\) meets the muted cap on exactly a fraction \(1/H\) of those fibres. This movement optimum is distinct from minimizing the encoder's allocated house about zero. It also cannot be implemented by an inherited-distance-preserving change of these two literal coordinates. On one occupied \(R,A_Q\) fibre, the actual carrier contains \(W=0,1,i\) at any fixed compatible prep (for the positive unequal ladder depths). An isometry of that spanning finite planar configuration is the restriction of an affine Euclidean isometry. The two differences \(BM,\,iBM\) must still have both caps zero, forcing the linear part to be an integral orthogonal matrix. It is therefore a signed permutation and stays invertible modulo five. The original pair is jointly uniform modulo five on the fibre, so its transformed pair cannot be confined to a fixed split class. This concerns isometric changes inside the same two section coordinates, not arbitrary enlargements.

## Exact transport of the bounded held-out windows

In the controlled common-floor context, \((C-V)/(BM\delta)\) is a deterministic actual carry supplied at the floor (not assumed supplied in the inherited placement). At the chosen split-five place the original active \(V\)-sheet and its nearest-code replacement therefore mutually supply any bounded window whose height over floor obeys \(r(f-a)\le k_v((2+i)^s)\); the conjugate sheet uses \(t\). This is the scalar pull rule applied to the literal difference and then addition in both directions. The original rational coefficients of \(C-V\) are both divisible by \(5^{\min(s,t)}\), since that rational power divides \(\delta\) in \(\mathbf Z[i]\). Thus with \(\min(s,t)\ge4\) and \(k(5)=1\), the actual rational forms \(X+Y,X+6Y\) and their forms on \(C\) mutually supply the exact J5 windows at heights \(2,1\) on \([1/2,2)\). The full preserved calibration \(A_Q\) is the same label, not a resampled one. This proves an exact bounded-read transfer on one matched raw-section encoder. It does not erase the separately measured carry cost or identify arbitrary high taps on the original lifts.

## Full-depth carry on the actual original tape

Take the full original \(\delta=\pi=(2+i)^{2n}(2-i)^n\), \(H_W=5^{3n}\), \(L_W=5^{2n}\), and use the simultaneous \(B/M/\pi\) nearest representative from the previous section. At fixed original prep,
\[
 u=U/(BM\pi),\qquad C=V-BM\pi K,\qquad
 K=\operatorname{round}(W/\pi+u).
\]
Here \(|u_j|<1/2\) by the original prep envelope. The old fractional marginal \(W/\pi\) is the centered \(L_W\)-grid. There are no ties for the actual odd moduli. Set \(m_j=\lfloor L_W|u_j|+1/2\rfloor\). Then \(K_j\) is either zero or \(\operatorname{sgn}u_j\), with nonzero probability exactly \(m_j/L_W\) at fixed prep. Summing the affected extreme grid values gives the exact two different real quantities
\[
 \begin{aligned}
 \mathbf E[|V-C|^2\mid U]
   &= (BM)^2H_W\sum_j m_j/L_W,\\
 \mathbf E[|V|^2-|C|^2\mid U]
   &= (BM)^2H_W\sum_j (m_j/L_W)(2|u_j|-m_j/L_W)\\
   &= |U|^2-(BM)^2H_W\sum_j (|u_j|-m_j/L_W)^2 .
 \end{aligned}
\]
They multiply by \(g_{j,B}\) on each original chart. Averaged over the actual prep, its uniform \(M\)-box gives \(\mathbf E|U|^2=\Theta((BM)^2)\) and \(\mathbf E|U|=\Theta(BM)\), using also the documented prep bound. Since \(L_W/\sqrt{H_W}\to\infty\), the changed records have probability \(\Theta(H_W^{-1/2})\); their mean squared literal displacement is \(\Theta((BM)^2\sqrt{H_W})\). The net old squared norm saved is only \(\Theta((BM)^2)\), a relative \(\Theta(H_W^{-1})\) change. The two orders differ because the cross term is essential. As an exact finite check at (B=7,M=101,n=1), direct integer rounding on all 125 old W atoms verified both conditional moment formulas for prep values ((351,141),(2,-2),(496,-488),(-490,490),(0,0)). Keeping the signed \(K\) restores the exact original \(V\) and hence both inherited metrics by the displayed identity; keeping only the nearest representative loses that literal lift. Thus full joint marked cap compression gives a sharply quantified real saving but does not erase the native placement or height problem.


For the specified compressed preparation, this also yields a leading coefficient. The preparation boxes besides the \(M\)-box have total variance \(O(M^{3/2})\); after division by \(BM\), the actual slow part \(U\) differs in \(L^2\) by \(O(M^{-1/4})\) from a centered uniform unit square, with mean offset \(O(M^{-1})\). Consequently the net squared saving divided by \((BM)^2\) is \(1/6+O(M^{-1/2}+5^{-n})\). If \(a=\max(|\cos\arg\pi|,|\sin\arg\pi|)\) and \(b=\min(|\cos\arg\pi|,|\sin\arg\pi|)\), the carry energy divided by \((BM)^2\sqrt{H_W}\) is
\[
 a/2+b^2/(6a)+O(M^{-1/4}+5^{-n/2}).
\]
Indeed each projected coordinate of the unit square has \(\mathbf E|aX+bY|=a/4+b^2/(12a)\); add the two marginals and use the exact carry count. No independence of the two carry coordinates is used.

There is also a bounded-degree obstruction to hiding this carry in the pointwise nearest output. Fix any occupied prep having a nonzero carry somewhere (such preparations exist by the lower bound on \(\mathbf E|U|^2\) and the carry threshold). For that fixed prep the central Cartesian patch \(|x|,|y|\le \lfloor|\pi|/8\rfloor\) in the old \(W=x+i y\) square has no carry, so \(C=V\) on the whole affine grid. Any polynomial in the two coordinates of \(C\) of degree per variable at most \(2\lfloor|\pi|/8\rfloor\) that reconstructs both coordinates of \(V\) must be the identity, by interpolation on this grid. It fails on the carried point. The same argument for the scalar difference of squared physical norms rules out an exact correction of that degree when the signed carry is not retained. This is a restriction on the specific nearest encoder, not all readout or placement schemes.

## A common placed integral encoding, with a stated cost instead of free erasure

There is a separate **controlled placed tensor** way to keep the true whole calibration tap at \(Q\) while charging less than a chosen positive \(\epsilon\) at five. This is not the physical \(C\) encoding above. Use the actual finite calibration alphabet \(\mathcal A=(\mathbf Z/M)^{2m}\) for \(m\) existing copies, \(N=|\mathcal A|\). Keep all old raw terms \(\Gamma_\omega\) of the controlled floor context from the preceding J5 note, in their placements. At that common floor \(F\) the determining labels, hence the actual \(A_Q\), are supplied. Choose one calibration port at a point \(P\) of positive distance \(w\) from \(F\), with the same \(N\)-dimensional format at both places. Add to each term, at \(P\), the vector
\[
  v_{A_Q(\omega)}(c)=e_0+c\,\mathbf 1_{A_Q(\omega)\ne0}\,e_{A_Q(\omega)} .
\]
This is one integral finite polynomial body \(S(T)\) in the indeterminate \(T\), specialized term by term at \(T=c\) at both places. It has the same assignments, sectors, placements and separating taps; no individual place replaces a body factor. At \(Q\), if \(c\equiv1\bmod M\), the column matrix has an integral inverse, so this is **exactly** the actual full calibration tap, not simply a unit window. Projection onto coordinate zero at \(P\) forgets it over either place.

At the selected place over five, introduce as an auxiliary tensor the diagonal wire
\[
 e_0(F)e_0(P)+\sum_{\alpha\ne0} c\,e_\alpha(F)e_\alpha(P).
\]
At \(F\), the point map controlled by the supplied \(A_Q\) retains index \(0\) and the selected index \(\alpha=A_Q\), and leaves the original labels and all extension factors untouched. It gives the added body by an integral restriction. The [tensor rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L145-L184) give the wire's value, since the width of \(\{F,P\}\) is \(w\) and the local scalar value is \(\lambda_b\log|c|_v\). Thus in every extension the increment of the body lies in
\[
 [\,0,\ w\log(1+(N-1)e^{-K_{v,b}/w})\,],
 \qquad K_{v,b}=-\lambda_b\log|c|_v .
\]
The lower bound is the zero-coordinate projection. By subtracting the increments of this attachment before and after the J5 test (same construction and background), its effect on the second-row increment is at most that width of interval; the [reading perturbation rule](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L4679-L4691) gives the same conclusion. In particular with \(K_{v,b}\to K>w\log((N-1)/(e^{\epsilon/w}-1))\), the old positive increment survives if it was greater than \(\epsilon\). This is not exact neutrality of a full tap at finite nonzero budget.

For an explicit sequence, keep this old actor and \(M\) fixed, take \(\lambda_b=1/(b\log5)\), and let
\(c_b=(2+i)^{\lceil bK_+\rceil}(2-i)^{\lceil bK_-\rceil}u_b\),
where \(u_b\) is a bounded Gaussian representative making \(c_b\equiv1\bmod M\). This yields \(K_{v,b}\to K_\pm\) at the respective split places and \(\lambda_b\log|c_b|\to(K_++K_-)/2\) at the complex place. In a separated old tensor group the original terms by label, as \(\Gamma_\alpha\). For the encoding, the archimedean Frobenius norm is given **exactly** by
\[
 \|\Gamma\|_{\mathrm F}^2
       +|c_b|^2\sum_{\alpha\ne0}\|\Gamma_\alpha\|_{\mathrm F}^2
 \quad\text{for the squared norm},\qquad \Gamma=\sum_\alpha\Gamma_\alpha .
\]
The two coefficient slices of \(S(T)\) are orthogonal on the calibration port. For a fixed old body with nonzero nontrivial label terms the normalized overhead therefore tends to \((K_++K_-)/2\); arbitrary extensions have the corresponding controlled upper wire budget, not an asserted exact archimedean ratio. These are termwise compatible finite body and norm data for [B.7](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2454-L2484), with just the single common specialization. They do not give a nontrivial global deformation chain or identify this Frobenius height with either inherited physical metric. All actual literal assignments remain the same; the calibration port is a controlled added placement.

In the pure floor calibration control the two-port sensor is itself integrally equivalent to the diagonal wire, by a floor shear that subtracts the common zero component from the other columns. Its cost is positive at each finite \(K\), whereas at \(Q\) it has the exact ordinary wire price \(w\log N\). For a square \(N\)-state source encoder with one unit Smith component, the same test and Jensen's inequality give a sharp determinant-exponent lower bound: to make the price at most \(\epsilon\), the mean exponent of the other \(N-1\) Smith components requires normalized valuation at least \(w\log((N-1)/(e^{\epsilon/w}-1))\). Equal nonunit exponents attain the limit. This shows why merely choosing a fixed CRT multiple of a whole exact tap does not remove it. It is a statement about this controlled finite linear encoding, not an optimality claim over all tensors or all inherited placements.
