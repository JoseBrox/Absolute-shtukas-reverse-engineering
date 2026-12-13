# AHE43–44 — Actual selected Hodge flags and a sharp joint-retraction cost

CP-H09 / H-007 / F0.7b / BN-07. Dependencies AHE41–42; [S10.4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a8c4c53b60641be7427f438bde2c82a71be6ca76/research/grh-comparison/S10-integral-tensor-comparison.md) and [CP085-S](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a8c4c53b60641be7427f438bde2c82a71be6ca76/research/grh-comparison/113-interval-width-rank-one-semistability.md). Originating Support/Main credit for their interval and angle lemmas. We apply them to actual selected weight-four Hodge rows, with the original Hodge metric. The two retractions here are selected from the actual integral splitting torsor; they are **not** the two higher supported marked arrows of C/E.

## AHE43. Two genuine neighboring retractions and all interval kernels

Keep the semistable lattices, line metrics and normalized h,nbar of AHE41. Select an actual minimizing integral section s_0 of B into U, and a nonzero section \(a\in\operatorname{Hom}(B,I W)\). Both exist: the first by discreteness of the affine lattice, and the second since the projective rank-one lattice has nonzero sections. Write \(s_\pm=s_0\pm a\), also actual integral sections, with retractions \(\ell_\pm:V\to W_K\) equal to identity on W and vanishing on s_\pm B. They are actual integral retractions in the native Hodge sequence, i.e. retractions onto the native W line whose degree-zero lattice is I W. Indeed \(\ell_\pm(U)\subset I W,\ \ell_\pm(L)\subset W\), by the primitive local frames; thus they preserve the full chain. Their symmetric fourth powers give actual rows
\[
 A_\pm: M_4\longrightarrow T,\quad T=I^2 W^4,
\]
with its true metric (as the coarse W^4 of the native root coefficient). Both maps are surjective on the coarse lattice, as verified below. Form \(A=(A_+,A_-):M_4\to T\oplus T\). This is generically rank two, since a is nonzero. Its joint image is not in general saturated in this target.

At a finite place use the chosen splitting f=s_0(b), with local minimal cup-dual generators w,b, and write \(a(b)=t_v w\). At a multiplicative place \(v(t_v)\ge1\); at a good place \(v(t_v)\ge0\). Set \(g_i=\pi_v^{\lceil i/2\rceil}\) at a multiplicative place, and \(g_i=1\) at a good place. In the actual local frame \(e_i=g_i w^i f^{4-i}\), and target generator \(g_4 w^4\), the two rows have coefficients
\[
 A_+(e_i)=(-1)^i c_i,\quad A_-(e_i)=c_i,\qquad
 c_i=(g_i/g_4)t_v^{4-i}.
\tag{43.1}
\]
All are integral and nonzero. Their valuations are nonincreasing with i, since an increment in the g exponent is at most one at a multiplicative place, and zero otherwise. In particular \(c_4=1,c_3=t_v\). No finite-field division by 2 is used.

Take the coordinate interval flags in the monomial order \(i=0,1,2,3,4\). For a single row every nonempty interval has kernel dimension its length minus one. Its adjacent primitive syzygies have first coordinate 1 and adjacent coefficient \(\pm c_i/c_{i+1}\) (with the row-dependent sign). These span the integral kernel of every interval by elimination from its first coordinate; the last coefficient is nonzero. The signs in (43.1) make the common kernel separate even and odd indices over the characteristic-zero fraction field. The common row on any interval of length >=2 has rank two, including when coefficients repeat on nonadjacent indices. The integral common kernel has primitive three-coordinate syzygies \(e_i-(c_i/c_{i+2})e_{i+2}\) (middle entry zero), within each interval. They span by the same elimination on the two parities. The leading triangular minor is 1, so these decompositions are saturated. This proof includes residue 2: it uses the full integral kernel of the two rows, not their common kernel after reduction mod 2. Equivalently the kernels are given by multiplication by the actual monic factors \(f\pm t_v w\) and their product, respectively, in the symmetric algebra, with the integral root factors in the monomial generators. Globally the adapted projective blocks glue from the actual W,B lines and s_0. In particular S10.4's finite interval torsion charges all vanish, individually and jointly, for these **evaluated** rows.

In the same notation the single-row kernel is the image of multiplication by \(s_\pm(B)\) from \(M_3\otimes B\); the common kernel \(\mathcal K\) is the image from \(M_2\otimes B^2\) by the product of the two sections. These are native integral maps and the kernel equalities hold already on the root chart: use polynomial division by the monic linear factors, and over the domain a polynomial divisible by both distinct linear factors is divisible by their monic product (evaluate the quotient at the other root, and cancel the nonzero difference). Taking degree zero is exact. The resulting adapted projective block of index i for q=1 or 2 is \(I^{\lceil i/2\rceil} W^i B^{4-i}\), for \(0\le i\le 4-q\); its actual induced metric is from the indicated product, not an independently assigned product metric.

### Real flag charges in the actual positive Hodge metric

At embedding sigma choose orthogonal unit vectors W_0,V_0 for W and the Hodge orthogonal complement, using the quotient B metric. Then \(s_0\) on a unit B vector is \(V_0+y W_0\), and a on the same vector is \(x W_0\). Here \(x=x_\sigma\ne0\) and \(y=y_\sigma\) can be complex. The two sections are \(V_0+(y\pm x)W_0\). If \(|x|,|y|\le C\) at all embeddings, the following bounds are uniform in E. The adapted blocks, after their local line norm scalings, have vectors
\[
 z_i=W_0^i(V_0+yW_0)^{4-q-i}
           \prod_{j=1}^q(V_0+(y+\epsilon_j x)W_0),\quad 0\le i\le4-q.
\tag{43.2}
\]
Here q=1 and epsilon=+ or -, or q=2 and epsilons=+,-. Use the actual symmetric quotient metric, with squared norms of monomials \(1/\binom4i\). Each vector is bounded in norm in terms of C, by symmetric multiplication (quotient of tensor norm). Its first nonzero coefficient in increasing monomial order is one, in position i; hence their leading square coefficient minor is triangular of determinant one. Cauchy–Binet gives a wedge lower bound \(\prod_{i=0}^{4-q}\binom4i^{-1/2}\) in these units. In particular the block sum map is uniformly bounded above and below in singular values, relative to the orthogonal sum of its product line metrics. No assumption on a lower bound for x is needed for this assertion.

The total S10.4 angle charge at an embedding is precisely
\[
 \frac12\log\frac{\prod_i\|z_i\|^2}{\det(\langle z_i,z_j\rangle)_{i,j}}.
\tag{43.3}
\]
Indeed the adapted direct sum is saturated, and comparing its product line norms to the true Gram determinant gives exactly the telescoping angle identity of S10.4. The line scalings cancel. It is nonnegative and uniformly bounded in terms of C. It even tends quadratically to zero near x=y=0 (the Gram matrix there is diagonal with positive entries, and the smooth nonnegative log ratio vanishes there). This proves actual flag cheapness, not a Fubini–Study replacement of the true Hodge metric.

### When the bounded-metric hypothesis is automatic

For rational semistable E choose the adjacent neighbor \(a(b)=N w\) in the global minimal frame. In the strict deficit region \(\log N<2h\), the real \(x=N\exp(-2h)/\pi_{\mathbb R}<1/\pi_{\mathbb R}\), and the actual minimizing y has \(|y|\le x/2\). This is exactly the original residue coset, not a relaxed progression.

For the low-dyadic rational Frey family use any one of the ten actual stable fields of AHE34. In the generic raw frame choose neighbor coefficient \(8R_{\rm odd}\), where \(R_{\rm odd}\) is the odd radical of abc. This lies in the actual difference ideal J of AHE34 at all places (including the dyadic good-frame scaling), and defines a global map a:B→I W. Its real size is \(8R_{\rm odd}A_{\rm raw}/\pi_{\mathbb R}\); the raw area \(A_{\rm raw}=\exp(-2h)2^{-(k+2)/3}\) for k=1,2,3. We have \(\log R_{\rm odd}-\bar n\le\log\operatorname{rd}(K)\) by the local different bound \(e-1\), since the good dyadic prime contributes no conductor and the odd support at every place above a bad rational prime is multiplicative. Thus \(\bar n<2h\) gives a uniform bound for x over the finite reference list. The AHE35 actual upper bound \(2h+s\le \bar n+\log\operatorname{rd}(K)-\log(2\pi_{\mathbb R})\) and \(|y_\sigma|\le\sqrt{[K:Q]}S\) give uniform bounds for y too. These constants depend on the proved degree and root-discriminant bounds and the stated dyadic costs, not on treating an arbitrary extension field as free. A stricter charge-inclusive deficit is a subset of this region. The actual field/radical barrier of AHE35/38 persists.

### What the CP085-S interval test does and does not give

After rescaling each generic column of (43.1) by its nonzero first row value, the two rows have ratios \((-1)^i\). In monomial order there is no adjacent repetition, but there are repeated nonadjacent coefficients. The exact CP085-S two-row test therefore applies to this rank pattern: for two equal positive modification weights, total weight tau, and rank 5, gap Delta>=tau/10 is the sufficient singleton/common-kernel width condition, with the sharp common-kernel threshold, **provided** the geometric CP084-S setup and its narrow-character hypothesis hold. This is a genuine evaluation of its interval ranks, not an assertion of full spark.

There is a specific mismatch if one attempts to use the **native** root grades for those separated characters. At a multiplicative prime the normalized grades of the five weight-four monomials are 0,1/2,0,1/2,0. Refining the root order does not change those fractions. The two rows have a common kernel line supported on two equal-parity coordinates, hence equal grade. For example take the relation between positions 0 and 2. Its Plücker width is zero if these are the chosen character representatives, and both rows vanish on it. If these actual evaluated rows are inserted as constant rows in the CP084-S geometric model with those native weights, the necessary constant-subspace semistability inequality S2 fails for every tau>0. Reordering equal grades cannot help. Unwrapping grades by individual integer shifts is not a free change of the actual frame/rows, and assigning independent new separated weights would require a new realization with its costs. Thus the verified interval flags do not by themselves establish semistability of a Hodge arithmetic-surface modification. No global CP085-S surface with the required metric cancellation is claimed.

## AHE44. The sharp finite-real charge of the actual joint map

The common kernel decomposition just proved is cheap on the deficit family, but the joint image is not the independent product of the outputs. At a finite place every even column of (43.1) is a multiple of (1,1), and every odd column is a multiple of \(t_v(-1,1)\). These generators occur at i=4,3. Hence the image lattice is exactly their span, of Smith profile (0,v(2t_v)) in T⊕T. The same profile gives the least clearing exponent of any rational right inverse at the place. Explicitly write a target pair as \((c_++c_-)/2\) in the W^4 direction and \((c_--c_+)/(2t_v)\) in the W^3 B direction. The two native coarse exponents at i=3,4 are equal, so no additional local denominator is hidden in this formula. Target W^4 has grade zero, and a cleared map integral on degree zero is integral on the full chain from that target (its first two lattices are equal, those of the source are increasing). Thus the finite cost is also exact for the native comparison. This includes the dyadic factor 2.

Put
\[
 d_a=\frac1{[K:\mathbf Q]}\sum_{v<\infty}v(t_v)\log Nv .
\]
This is the divisor length of the actual nonzero map a in Hom(B,W); it is at least nbar. The normalized finite logarithmic cost of the joint right inverse is \(d_a+\log 2\). From the true metric and cup trivialization,
\[
 \widehat{\deg}\operatorname{Hom}(B,W)=2h+\log\pi_{\mathbb R},
 \qquad
 \frac1{[K:\mathbf Q]}\sum_\sigma\log|x_\sigma|
    =d_a-2h-\log\pi_{\mathbb R}.
\tag{44.1}
\]
This is the ordinary determinant product formula for the rational section a, not the desired independent inequality.

At infinity the two rows are fourth powers of the linear forms \((1,-(y+x)),(1,-(y-x))\) in orthogonal Hodge units. Let \(A_0=1+|y+x|^2,\ B_0=1+|y-x|^2,\ C_0=1+(y+x)\overline{(y-x)}\). Then \(A_0B_0-|C_0|^2=4|x|^2\). The Gram determinant of the two symmetric-fourth rows is
\[
 (A_0B_0)^4-|C_0|^8
 =4|x|^2 R_\sigma^2,\qquad
 R_\sigma^2=\sum_{j=0}^3(A_0B_0)^{3-j}|C_0|^{2j}.
\tag{44.2}
\]
This is exact in the actual quotient metric, since the norm and inner product of pure dual fourth powers are the fourth powers of the underlying norms and inner products. Let \(\sigma_1\ge\sigma_2>0\) be the singular values of A. Then \(\sigma_1\sigma_2=2|x|R_\sigma\), \(\sigma_1\ge1\), and R and \(\sigma_1\) are bounded above and below uniformly when x,y are bounded. The least Hermitian right-inverse norm is \(1/\sigma_2\). Consequently the independently charged real inverse is of order \(1/|x|\) on this family. This is a small angle of the **two quotient normals**, not the interval-kernel angle in (43.3).

For any rational right inverse J of the actual joint map define its total cost to be the sum of positive log operator norms, normalized by field degree, at finite places and at embeddings, using the actual coarse lattices and true metrics. Every such J incurs the exact finite lower index bound above and real norm at least \(1/\sigma_2\). By (44.1)–(44.2),
\[
 \operatorname{cost}(J)\ge d_a+\log2
       -\frac1{[K:\mathbf Q]}\sum_\sigma\log(2|x_\sigma|R_\sigma)
 \ge 2h-O_C(1).
\]
There is a single explicit global rational inverse attaining this order: for \(c_+,c_-\in W_K^4\), take their half-sum in \(W^4\), and their half-difference \((c_--c_+)/2\) transformed by the inverse of a on one W factor into \(W^3 B\), then insert s_0(B) in the monomial. The two rows evaluate it to the prescribed outputs. It has exactly the finite clearing exponents \(v(2t_v)\), by the local computation. Its real norm is at most \((1+\sqrt{1+|y|^2}/|x|)/\sqrt2\) in Hodge units, by the symmetric multiplication bound. The positive log of this upper estimate differs from \(-\log|x|\) by a bounded amount when x,y are bounded, including if x is not small. Thus
\[
 \boxed{\quad\inf_{A J=1}\operatorname{cost}(J)=2h+O_C(1).\quad}
\tag{44.3}
\]
This sharp order applies to the actual high-dyadic rational and low-dyadic fixed-field deficit families just described, with all field costs in the constant. It also applies on any bounded-metric family of these two actual selected retractions. It is a nontrivial independent comparison lower bound on the joint map, not a proof of the desired lower Hodge size. No uncharged global right inverse to the independent two outputs can exist with cost o(h) along such a sequence of unbounded height, even though its two-flag decomposition has no finite saturation charge and bounded real angle charge. Choosing instead the actual joint image as target can remove the finite index, but changes the arithmetic determinant degree; changing its metric to the quotient metric also removes the small singular value only by changing that degree.

For completeness the exact ordinary kernel degree makes this explicit. The image with quotient metric has degree \(2\widehat{\deg}T-(d_a+\log2)+[K:Q]^{-1}\sum_\sigma\log(\sigma_1\sigma_2)\). Hence
\[
 \widehat{\deg}\mathcal K
 =-6h-2\bar n-9\log\pi_{\mathbb R}+\tfrac12\log96
    -[K:Q]^{-1}\sum_\sigma\log R_\sigma.
\tag{44.4}
\]
Here \(\widehat{\deg}M_4\) is (41.2), \(\widehat{\deg}T=4h-2\bar n\). The native corrected kernel degree adds \(\bar n/2\), from its two even grades and one odd grade. This formula includes the finite image index and the true quotient metric; a negative determinant degree alone is not a bound for an individual section.

One can also control nonzero integral sections of this actual kernel, rather than only its determinant. Its adapted projective blocks from AHE43 are \(I^{\lceil i/2\rceil}W^iB^{4-i}\), i=0,1,2. Their product-metric degrees are \((2i-4)h-(4-i)\log\pi_{\mathbb R}-\lceil i/2\rceil\bar n\). For h>=0 and \(\bar n<2h\) the largest is \(-\bar n-2\log\pi_{\mathbb R}\), at i=2. The actual metric is uniformly comparable to the product-sum metric by the leading-minor argument (43.2). Any nonzero integral section has a nonzero block component, whose normalized RMS norm is at least the exponential of minus that block's degree by the scalar product formula and AM–GM. Conversely the i=2 block is \(I\) times the cup-trivialized \(W^2 B^2\), with norm \(\pi_{\mathbb R}^2\). Minkowski's first theorem for the house ball of the ideal lattice gives a nonzero element of I of house at most \(2\operatorname{rd}(K)^{1/2}\exp(\bar n)\) (its covolume is \(2^{-r_2}\sqrt{|\mathrm{disc}K|}\operatorname{Norm}I\)). The true kernel norm of the resulting block is bounded above by (43.2). Thus, on the bounded-metric fixed-field deficit families,
\[
 \boxed{\min_{0\ne v\in\mathcal K}\|v\|_{\rm RMS}\asymp \exp(\bar n),}
\tag{44.5}
\]
with explicit field dependence in the upper bound. This is a conductor-scale estimate on an independently metrized, genuine kernel, not on CB100's actual marked D²; it cannot be substituted for that degree. In particular it does not remove the low-dyadic radical-growth barrier.

## Certified actual strict-deficit control

Use the positive gaps \(L=11^2=121,\ R=3^2 5^6 7^3=48234375,\ H=2^{21}23=48234496\). The signed Frey equation with a=-L, b=H has sorted gaps R,L (so the grid with L,R is reflected). Its actual global minimal equation is [1,12058654,0,364773376,0] and conductor N=53130. The checker verifies c4, discriminant coprimality, singular point and primitive lift congruence at every bad prime. The exact AGM intervals of CP-H04 (source pinned) certify \(m_{\min}=766084\), reflected shadow \(8327/131072\), signed physical minimizing defect
\[
 y\in[-0.004606597447,-0.004606597446],\quad
 x\in[0.069034591018,0.069034591019],\quad
 \exp(2h)\in[244975.801309,244975.801310].
\]
Since \(\exp(2h)>N\), this is a genuine rational conductor-deficient example; it is not one of IR30/38's asserted surplus countercontrols. The strict half-grid inequality certifies the minimum. The joint image index is 106260. The independently optimal real inverse norm lies in [5.121236941446,5.121236941447], so the product of optimal local finite and real multiplicative costs lies in [544182.637398,544182.637399], about 2.221373027415 times \(\exp(2h)\). These intervals are for local minima, not a certified exact global optimum; (44.3) bounds the global optimum to constant factors. The exponentials of twice the total single +, single -, and joint kernel angle charges are respectively near 1.007954488166, 1.015566778139, 1.000214583237 (rigorous outward intervals in output.txt). The finite kernel saturation charge is zero. This quantifies the difference between cheap interval flags and expensive joint inversion on an actual arithmetic point. The proof of (44.3) and (44.5) holds on the whole indicated families; it is not extrapolated from the sample.

## Scope of the interface

AHE41–44 provide a native pure Hodge realization, integral contractions and an explicit, nonzero weight-four pair of maps with independent comparison and kernel estimates. They fulfill the local pure-object and finite-real tests without arbitrary weights or replacing the Hodge metric. However the two chosen neighboring retractions are not the original AP197–199/RA206–207 supported marks. No map of their original two Frobenius endpoints, supported ideals, both conormals and simultaneous higher homotopies has been constructed. The obstruction (44.3) is only for this actual joint-retraction mechanism. It must not be extended to every potential native source or to an external tensor theory. The original independent normal-degree bound on AHE12's arithmetic surface is still open; CP085-S remains a generic-fiber criterion whose hypotheses cannot be imposed on the native weights for free. Neither AHE39's polynomial radical-growth gap nor AHE40's minimizer-classification gap is closed. No gate passed.

Verification: CP-H09/check.py checks local integral row/index/interval decompositions, actual cup/determinant exponents, and the above real Gram/AGM intervals. Dependencies are the CP-H04 exact interval implementation and the proved algebra above. No approximate factorization, numerical rank test, conditional Vojta theorem or external ACH result used.
