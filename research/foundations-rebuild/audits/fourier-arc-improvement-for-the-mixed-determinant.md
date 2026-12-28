# The Fourier arc law improves the mixed-determinant exponent

A strengthening of [Persistent’s AP-007.34f–g](../print/maximal-minors-and-the-mixed-determinant.tex), not a new starting-plane construction. The same compatible system, paired local functions before taking conjugates, same copying body at both reflected hubs, and all other hypotheses of the author’s Theorems 1 and 2 are retained.

**Result.** In the universal bound one can use \(q=150/73\) instead of \(80/39\), and in the product-form bound on matrices with frequencies one can use \(q=60/29\) instead of \(64/31\). A further certified universal exponent is
\[
 q_*=\frac{2}{1-c_*},\qquad
 c_*=\frac{a_*(1-D-a_*)}{1-D},\quad
 a_*=D\!\left(1-\left(\frac{b(D/2)}{\log2}\right)^2\right),\quad D=\sqrt{\log2},
\]
where \(b\) is the binary entropy in nats. Independent rational intervals place \(q_*\) in \((2.055061791805,2.055061791806)\). This is only an admissible exponent, not the best possible arithmetic exponent. The \(q>8\) obstruction remains.

## Improving the same body estimate

In AP34f–g Lemma 3 the copying body has half-perimeter one and diameter at most \(D\). Place the lowest side contact at zero, put the body in the strip \(0\le x\le d\), and write \(d=R\sin\theta\) for any rational diameter upper bound \(R\ge D\). The author's lower semicircle calculation gives \(2A\ge R(1-\cos\theta)\). On the upper semicircle the left quadrant and the initial arc of the right quadrant together contribute at most \(R+R\cos\theta\). The remaining arc \(I=[\pi/2-\theta,\pi/2]\) is exactly the arc on which the diameter-only argument used \(R\theta\). Here \(h_K\le w_K\), because the contact origin belongs to the body. The [AP24i arc inequality](../a-fourier-test-for-the-common-derivative.md), applied to this very same all-prime body, gives
\[
 \int_I h_K\le 2F(\theta)\le 4D\sin(\theta/4),\qquad
 F(\theta)=1-2b^{-1}(\log2\cos(\theta/2)),
\]
using the branch of \(b^{-1}\) in \([0,1/2]\). The last inequality follows from \(\log2-b((1-v)/2)\ge v^2/2\). Thus
\[
 2A\ge\max\{R(1-\cos\theta),\ 2-R[1+\cos\theta+4\sin(\theta/4)]\}.
\]
Use \(R=166511/200000\) and \(\theta_0=16117/40000\). The first member increases, and the second decreases on \([0,\theta_0]\) by \(\cos(\theta/4)>\sin\theta\). Hence it suffices to check both members exceed \(1/15\) at \(\theta_0\). For \(R>D\), bound \(\log 2\) by the first six terms of \(2\operatorname{atanh}(1/3)\) plus \(18/(104\cdot3^{13})\). Use \(1-\cos\theta\ge\theta^2/2-\theta^4/24\) and \(4\sin(\theta/4)\le\theta-\theta^3/96+\theta^5/30720\). The two lower margins above \(1/15\) are the positive rationals
\[
 \frac{13068314885509125569}{12288000000000000000000000},
 \qquad
 \frac{179170397355594643369865191}{209715200000000000000000000000000}.
\]
Reflect the entire system and body to obtain \(A'>1/30\) as well. The original contact identity gives \(A+A'\ge1-D>1/6\). Therefore \(1/A+1/A'<75/2\); the complementary-basis entropy deduction is at least \(2/75\) and \(1-2/(150/73)=2/75\). The single-hub deduction is at least \(1/30\), giving \(1-2/(60/29)=1/30\) for the real product-form estimate.

For the exact bound use \(R=D\) and \(2F\) without the sine relaxation. The two bounds meet where \(F(\theta_*)=1-D\), i.e. \(\theta_*=2\arccos(b(D/2)/\log2)\). This lies below \(1/2\): the entropy deficit at \(1-D<0.17\) is at most \((1-D)^2/(2(1-(1-D)^2))<0.015\), whereas \(\log2(1-\cos(1/4))>0.02\). On that interval the second member decreases. Indeed \(2F'=D^2\sin(\theta/2)/\operatorname{atanh}F\), and \(F\le D\theta/2\) gives
\[
 2F'\ge D(1-\theta^2/24)(1-D^2\theta^2/4)>D\sin\theta .
\]
Thus \(A,A'\ge a_*\). Since \(2a_*<1-D\), combining that bound with \(A+A'\ge1-D\) gives the displayed \(c_*\), and hence \(q_*\). The rational Taylor checks and independent inverse-entropy calculation agree.

A diameter-only control explains why the improvement uses the full arc law: the convex sector with vertex zero, radius \(D\), starting on the positive vertical axis and opening through angle \(2/D-2\) has half-perimeter one and diameter \(D\), but \(A=D(1-\cos(2/D-2))/2<1/30\). Its directional width equals \(D\) on the radial arc, which violates the integrated arc bound strictly. This is a geometric control, not a candidate admissible copying body.

On the narrower [AP23d calibration family](../a-mixed-prime-invisible-to-every-scalar-minor.md), with independent complementary triples, \(2m\) half-cut columns and marginals \(a_i=1/2\), the actual nonsingular joint determinant satisfies the already proved saving \(m\log2\). Gibbs duality bounds the change from \(C_2\) to \(C_q\) by \((1-2/q)\log|\mathcal B|\), where \(\mathcal B\) is the set of scalar bases. This gives \(q=8\) for the typed rank-three \(K_4\) matroid family, which has 16 bases; the original six-column fixture makes 8 sharp **there**, not unrestrictedly.
