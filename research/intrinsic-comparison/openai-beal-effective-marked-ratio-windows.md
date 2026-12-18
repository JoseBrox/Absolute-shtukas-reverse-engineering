# An effective marked ratio window in Beal's two-cube family

This strengthens the qualitative marked density in the [shape-sensitive height note](openai-beal-shape-sensitive-height-and-marked-density.md). On the actual [OpenAI source curve E9 and point Q, L3088–3166](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L3088-L3166), arbitrary specified formal congruences and any rational archimedean ratio interval admit a primitive-recursive witness search with an explicit stopping bound. No effective elliptic logarithm theorem, other source height lemma, or headline result is needed here.

## 1. One effective congruence progression

Use \(E:Y^2=X^3-\mathcal B\), \(\mathcal B=34992\), \(Q=(73,595)\), with \(t=-X/Y\) the formal parameter of \(O\). Input finitely many primes \(S\) and depths \(e_p\ge1\), meaning the translated formal congruences \(Q+U_p(e_p)\), where \(U_p(e)\) is \(O\) and the formal points with \(v_p(t)\ge e\). These sets form a basis of neighborhoods of \(Q\) at each \(p\). If preserving the source orders is also required, take \(S\) to include its five marked primes and the neighborhoods small enough to preserve their local \(x,y\) valuations. We require specified depths, not effective extraction of depths from an arbitrary unnamed open neighborhood.

The integral formal group on the given Weierstrass model has \([n](t)=nt+\) terms of degree \(\ge2\) with integral coefficients, hence \([p]\) increases depth by at least one and arbitrary integer multiplication does not lower depth. For the formal-group facts see [Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., Ch. IV §§1–2](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=133), [the multiplication series](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=140), and Ch. VII §2 on reduction. Values at good \(p\) enter the depth-one subgroup upon multiplying by \(b_p=\#E(\mathbb F_p)\); all primes except \(2,3\) are good. At \(2\), the source's doubled point satisfies \(v_2(t(2Q))=1\). At \(3\) the exact addition formulas give
\[
 X(3Q)=\frac{587359987541570953}{2974800420476361},\qquad
 Y(3Q)=-\frac{449124902039929747817071565}{162250764312308573520891},
\]
of valuations \(-2,-3\), so \(v_3(t(3Q))=1\). Thus take \(b_2=2,\ b_3=3\), and
\[
 N=\prod_{p\in S} b_p p^{e_p-1},\qquad P=NQ .
\]
Counting each good-prime group by finite-field enumeration is PR. This one \(P\) is nontorsion and lies in every specified congruence subgroup. All points \(Q+kP\) meet the marks simultaneously. The same result with any already supplied nonzero progression step on this curve needs none of the local counts.

## 2. A uniform finite real hitting certificate

A rational target interval \(0<r_-<r_+<1\) asks that the positive variables \(x=(Y+324)/(6X)\), \(y=(Y-324)/(6X)\) satisfy \(r_-<(y/x)^3<r_+\). The argument returns an index in that interval after any given starting index \(k_0\ge0\). It only tests exact rational inequalities on rational points.

Write \(R=\mathcal B^{1/3}>16\). The period of the invariant real differential \(\omega=dX/(2Y)\) is
\[
 \Omega=\int_R^\infty\frac{dX}{\sqrt{X^3-\mathcal B}}
 =R^{-1/2}\int_1^\infty\frac{ds}{\sqrt{s^3-1}}<1.
\]
Indeed the pieces on \([1,2]\) and \([2,\infty)\) are at most \(2/\sqrt 3\) and \(4/\sqrt 7\), respectively, since \(s^3-1\ge3(s-1)\) and \(s^3-1\ge(7/8)s^3\) there. Normalize this invariant coordinate to the circle \(\mathbb R/\mathbb Z\). For any finite point \(D\) the shorter angle distance to \(O\) is \(\Omega^{-1}\int_{X(D)}^\infty (2\sqrt{W^3-\mathcal B})^{-1}dW\): either sign of \(Y\) gives the same one-sided distance, and the integral is at most \(\Omega/2\). Consequently this distance is strictly greater than \(1/\sqrt{X(D)}\). This uses the exact real geometry, not an assumed separation of irrational elliptic logarithms.

On the desired arc, \(Y>324\) and \(r=((Y-324)/(Y+324))^3\). Its derivative in \(Y\) is at most \(1944/(648)^2<1\), and \(\omega=dY/(3X^2)\) on this branch. On the ratio interval \(X<V\) for
\[
 V=\left\lceil (1944/(1-r_+))^2+\mathcal B\right\rceil .
\]
Indeed \(v=r^{1/3}\) satisfies \(1-v=(1-r)/(1+v+v^2)\), and \(Y=324(1+v)/(1-v)\le1944/(1-r_+)\). Thus the normalized angle length of the target arc exceeds \(\ell=(r_+-r_-)/(3V^2)>0\).

Set \(m=\lceil4/\ell\rceil\). Let \(M_0\) be the maximum of \(34992\), \(2\), and the absolute numerators and positive denominators of the coordinates of \(P\). Let \(\varphi(t)=2t^2\), and put \(U=\varphi^{[\,64\lceil\log_2(m+1)\rceil\,]}(M_0)\). Each exact rational operation on two rationals bounded by \(t\) in numerator/denominator is bounded by \(\varphi(t)\). The addition or doubling formulas, when not on the exceptional identity/vertical branch, require fewer than 32 such operations; the exceptional branches are handled by copying an input or returning \(O\). Binary scalar multiplication therefore gives \(X(jP)\le U\) for \(1\le j\le m\).

By pigeonhole applied to \(0,P,\ldots,mP\) in the normalized circle, some \(j\le m\) has nonzero angle distance \(\epsilon\le1/m\le\ell/4\). The lower bound above gives \(\epsilon>1/\sqrt U\ge1/U\). From any point, successive additions of \(jP\) through \(\lfloor1/\epsilon\rfloor\) steps give a circular grid of gaps at most \(\epsilon\) (in either direction). This grid must hit the desired arc. In particular a bounded exact search of \(Q+(k_0+k)P\) for \(0\le k\le mU\) finds a hit. The bound is uniformly PR in the rational interval, finite local depth data and starting index; computing \(P\) and the group formulas is exact rational arithmetic. It is enormous and not intended to optimize the original paper's finite computations.

After a hit, clear the least common denominator of \(x,y\) exactly as in the source. This yields the genuine primitive \(3\)-full triple when its \(v_3(h)\ge1\) mark is retained. The same construction can be repeated starting past any previously found index, giving infinitely many distinct triples. No claim is made for a varying curve, for unrestricted arbitrary local targets not already in a common translate of the orbit, or for solving their choice by unrelated prime-by-prime arithmetic.

Run **python3 check-openai-beal-effective-marked-ratio-windows.py** for exact bad-prime seeds, finite-field local multipliers, and independent finite rational examples of window hits. This does not simulate the worst-case bound or estimate a real period numerically.
