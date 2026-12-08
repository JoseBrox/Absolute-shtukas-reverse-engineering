# AP24 — The real Eisenstein metric and a cusp-height covolume

**Status:** independent estimates for the real Hodge realization of the actual higher Eisenstein classes of AP19, using published polylogarithm formulas. A positive definite intrinsic metric and a two-sided negative covolume estimate are obtained on a selected growing-rank subspace, not on all AP20 classes. The height term is the Archimedean cusp height, not the global arithmetic height. No AP4 comparison or inequality. Independent review and mathematical priority verification pending.

Notation: [AP19–20](09-eisenstein-arithmetic-lattice.md). Let $c>32$, $h=\log c$, $x=a/c$, and write $s=\min(x,1-x)$ and $h_\infty=-\log s=\log(c/\min(a,b))$. Fix the nominal level 4 and even weights $2\le k\le K$. Write $\mathrm{Eis}_k(T)$ for the higher polylogarithm class, with compatible motivic/real and étale realizations (the latter are AP19). Our finite arithmetic lattice is always the inverse image of the **actual** integral étale cohomology, as in AP20; we do not define its integral structure from the real estimates.

## AP24a. Actual real formula and the obstruction to using the entire span

Use the real Hodge realization of the small elliptic polylogarithm in Beilinson–Levin, in the explicit presentation of K. Bannai, S. Kobayashi and T. Tsuji, *On the de Rham and p-adic realizations of the elliptic polylogarithm for CM elliptic curves*, Ann. Sci. ENS 43 (2010), 185–234, [PDF](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf), Appendix A. In particular Definition 2.8, (A.27), Lemma A.28 and Theorem A.29 apply to the real Hodge realization of an arbitrary complex elliptic curve, not just CM curves. We do not apply their CM p-adic theorem at non-CM fibers. The higher motivic Eisenstein class is obtained by the small-polylogarithm contraction and torsion splitting, with Kings's étale realization (arXiv:1304.7161, §1.1 and §§4.1–4.2). These are the established compatible realizations of the polylogarithm, not a comparison inferred from numerical residue values.

On $E(\mathbb C)=\mathbb C/\Gamma$, put $A=\operatorname{area}(\Gamma)/\pi$. Write $u=\omega^\vee,v=(\omega^*)^\vee$ for the dual basis of BKT, where $\omega=dz$, and $\omega^*$ represents the anti-holomorphic cohomology class $d\bar z/A$. Indeed the BKT period/conjugation formulas identify the latter two cohomology classes. The untwisted real representative (A.27) of the specialization of a class in $\operatorname{Ext}^1_{\mathrm{MHS}_{\mathbb R}}(\mathbb R(0),\operatorname{Sym}^k H(1))$ is an element of $\operatorname{Sym}^k H_{\mathbb R}$: the coefficient has only strictly negative Hodge indices after twist, so the real representative is unique. Use its polarized Hodge norm, with the normalization $\|\omega\|^2=A$ on the holomorphic line and fixed unit normalization of the Tate generator; use the quotient Hilbert tensor metric on $\operatorname{Sym}^k H$. In particular the monomials $u^iv^j$, $i+j=k$, are orthogonal with squared norms $A^{j-i}/\binom{k}{i}$. This is intrinsic under rescaling the complex uniformization. Changing the fixed polarization convention costs at most an exponential in $k$; it does not affect the logarithmic estimates below.

In the graded-normalized torsion splitting, the real representative of the contracted small polylogarithm in weight $k$ is
$$
P_k(T)=\sum_{i+j=k}(-1)^j A^{i+1}e^*_{-i-1,j+1}(T)\,u^iv^j,
\qquad
e^*_{-i-1,j+1}(T)=\sum_{\gamma\in\Gamma\setminus\{0\}}
\frac{\langle\gamma,T\rangle}{\bar\gamma^{\,i+1}\gamma^{j+1}} .
$$
Here the unitary pairing is the usual lattice character $\exp((\gamma\bar T-T\bar\gamma)/A)$. All these series converge absolutely since $k+2\ge4$. For the formula, take degree $k+1$ of BKT Theorem A.29 using A.28. The two summands contributing to $u^iv^j$ give the same coefficient, multiplied respectively by $(i+1)/(k+2)$ and $(j+1)/(k+2)$ under the contraction of Kings §4.2. Their sum is 1. This is why the contraction used here is not simply an unweighted sum of two contractions. The representative (A.27) is used as written, rather than its half.

The nominal-level factor in Kings Definition 4.2.2 is $-4^{k-1}$. In comparing conventions, the isogeny-induced torsion splitting of §4.1.4 acts by $4^n$ on graded degree $n$, while the BKT splitting is identity on the graded pieces. One must undo that factor when using the graded-normalized splitting (cf. the explicit division by the isogeny power in Kings Proposition 4.4.1). Equivalently one can carry the extra $4^{k+1}$ if the unnormalized degree-$(k+1)$ identification is used. Below only the logarithmic bound for the fixed, nonzero weight-dependent normalization scalar is needed. Write $\mathcal R_k(T)=s_kP_k(T)$ for the actual real Eisenstein regulator in the AP19 convention. The preceding comparison gives $|\log|s_k||=O(k)$, independently of $x$ and $T$; allowing ordinary versus divided symmetric powers, fixed Tate conventions or the fixed factorial convention in the literature would change this at most by $O(k\log(2+k))$. We will not infer an exact real leading constant from the nominal-level convention. The same scalar applies to all three torsion points of that weight.

**Rank warning.** The real-place realization is invariant under the involution of the real elliptic curve on the untwisted representative. On $H_{\mathbb R}$ that involution has one positive and one negative eigendirection. Thus for even $k$ its invariant symmetric power has dimension $k/2+1$ (the Tate conjugation in the twisted Ext quotient is canceled by the conjugation on the imaginary direction). At $k=2$ this is only 2, whereas AP19 gives 3 independent arithmetic classes if all channels are active (e.g. $(3,7,10)$). Consequently the pullback of the intrinsic real regulator norm is only a seminorm on the *whole* 3-dimensional real coefficient span in this case. Étale independence at every finite place cannot be cited as independence of the real regulator images. We therefore seek a genuine positive definite subspace rather than falsely metrizing the entire lattice by this seminorm.

## AP24b. Uniform upper estimate and exponentially short colliding-torsion difference

For $0<x\le1/2$ take the rectangular period lattice $\Gamma=\mathbb Z+iY\mathbb Z$ where $Y=K(1-x)/K(x)\ge1$ and $K(t)=\int_0^{\pi/2}(1-t\sin^2\theta)^{-1/2}\,d\theta$. The three roots are the three half-period values of the Weierstrass function. In this normalization the point $T_1=(1,0)$ is the isolated half-period $1/2$, and the other two points $T_0,T_x$ are $iY/2,(1+iY)/2$ (interchanging these only changes a sign below). This also follows from the real Weierstrass root ordering. For $1/2<x<1$ apply $x\mapsto1-x$, interchanging $T_0,T_1$ via the affine root change and the complex quadratic twist. On the complex polarized norm the change is an isometry; even weights are unaffected by the sign ambiguity. We use $Y=K(1-s)/K(s)$ throughout.

The intrinsic contribution of the $(i,j)$ coefficient has modulus
$$
\frac{|s_k|A^{(k+2)/2}}{\sqrt{\binom{k}{i}}}\, |e^*_{-i-1,j+1}(T)|.
$$
Uniformly for $Y\ge1$ the absolute value of each series is at most $\sum_{(m,n)\ne(0,0)}(m^2+n^2)^{-2}$, a fixed finite constant. Inserting the AP19 inverse residue matrix, whose rational height is $O(k\log(2+k))$, proves
$$
\log^+\|\mathcal R_k(\gamma_{k,j})\|\ll k\log(2+k+Y).
$$
No lower bound for all three classes is asserted.

Let $i_*$ be channel $b$ if $x\le1/2$, and $a$ otherwise. Both $i_*$ and channel $c$ are active when $c>32$. Consider the actual normalized arithmetic difference
$$
\xi_k=\gamma_{k,i_*}-\gamma_{k,c}
=\frac{\mathrm{Eis}_k(T_{i_*})-\mathrm{Eis}_k(T_c)}{b_k(1-r_k)}.
$$
The equality holds because $A_k$ acts as $b_k(1-r_k)$ on differences. All $\xi_k$ are nonzero arithmetic classes by AP19. More is true: with the actual intrinsic real regulator norm,
$$
\boxed{\log\|\mathcal R_k(\xi_k)\|=-\pi Y+O(k\log(2+k+Y)).} \tag{24.1}
$$
In particular the real regulator of each $\xi_k$ is nonzero at every fiber, even at $Y=1$. The implied constant is absolute.

**Proof of the upper bound.** For the two colliding torsion points, at the cusp $\Gamma=\mathbb Z+iY\mathbb Z$ the difference of the two characters on $\gamma=m+inY$ is, up to sign, $(-1)^m(1-(-1)^n)$. Thus the difference in each coefficient is
$$
2\sum_{n\ {\rm odd}}\sum_{m\in\mathbb Z}
\frac{(-1)^m}{(m-inY)^{i+1}(m+inY)^{j+1}} .
$$
For $B=|n|Y\ge1$, apply Poisson summation in $m$ to the rational function $F_{n}(z)=((z-inY)^{i+1}(z+inY)^{j+1})^{-1}$. The twist $(-1)^m$ selects frequencies $\nu\in\mathbb Z+1/2$. In the Fourier transform with kernel $e^{-2\pi i\nu z}$ shift the integration line by imaginary displacement $-\operatorname{sign}(\nu)(B-1/2)$; the poles are not crossed. On this line both denominators in absolute value are at least $(t^2+1/4)^{1/2}$, and the integral of $(t^2+1/4)^{-(k+2)/2}$ is at most $C^{k+2}$ for an absolute $C$. The vertical edges vanish by the decay of the rational function. Therefore
$$
|\widehat F_n(\nu)|\le C^{k+2}\exp(-2\pi|\nu|(B-1/2)).
$$
The sums over half-integer frequencies and nonzero odd $n$ are bounded by an absolute multiple of $e^{-\pi Y}$. Poisson summation is legitimate for these smooth decaying functions and the resulting absolutely summable transforms. Multiplication by $A^{(k+2)/2}$, the weight normalization and the inverse residue scalar yields the upper bound of (24.1).

**Proof of the lower bound.** For the central coefficient $i=j=k/2$ put $r=k/2+1\ge2$. The alternating sum in $m$ becomes a positive Poisson sum: the Fourier transform of $(t^2+B^2)^{-r}$ is
$$
\frac{\sqrt\pi}{\Gamma(r)}\int_0^\infty z^{r-3/2}
 e^{-B^2z-\pi^2\nu^2/z}\,dz>0.
$$
This follows by the gamma integral and the Gaussian Fourier transform. Every summand for nonzero odd $n$ and half-integer frequency is positive. Retain just $n=1$, $\nu=1/2$. At $z_0=\pi/(2Y)$ the exponent has value $-\pi Y$; for $z_0\le z\le z_0(1+Y^{-1/2})$ its loss is at most $\pi/2$, using $(1+w)+(1+w)^{-1}-2=w^2/(1+w)$. The interval length is $z_0Y^{-1/2}$ and $z^{r-3/2}\ge z_0^{r-3/2}$. The integral is at least an absolute constant times $(\pi/2)^{r-1/2}Y^{-r}e^{-\pi Y}/\Gamma(r)$. The norm of the central monomial times its coefficient contributes the factor $A^r/\sqrt{\binom{k}{k/2}}$. Thus the central contribution is bounded below by
$$
e^{-\pi Y}\exp(-O(k\log(2+k))),
$$
using the nonzero normalization scalar and the rational height of $b_k(1-r_k)$ in AP19. This also proves nonvanishing. Orthogonality ensures that the full norm dominates the central contribution. Together the estimates prove (24.1). QED.

The relation with height is $\pi Y=h_\infty+O(1)$. For clarity, $K(s)=\pi/2+O(s)$ when $0<s\le1/2$. For the complementary integral, set $\theta=\pi/2-t$ and near $t=0$ compare $s+(1-s)\sin^2 t$ with $s+t^2$. Their difference is $O(st^2+t^4)$; the difference of their reciprocal square roots is bounded by $C t^2/\sqrt{s+t^2}$ there, with integrable bound independent of $s$. Away from $0$ both integrals are uniformly bounded. The comparison integral is $\operatorname{arsinh}(\mathrm{const}/\sqrt s)=\tfrac12\log(1/s)+O(1)$. Finally $s|\log s|$ is bounded. These estimates give the claimed relation without any arithmetic height inequality.

## AP24c. Negative actual covolume on a growing-rank subspace

Let $U^{\rm coll}$ be the rational direct sum of the lines $\mathbb Q\xi_k$ through even weight $K$, of rank $r=\lfloor K/2\rfloor$. Give it the actual pullback real regulator norm, orthogonal across the distinct pure coefficient weights, and the finite lattices obtained by intersecting the AP20 integral étale lattices. The construction in AP20 uses no auxiliary global field extension. On each coefficient weight the difference basis is primitive in the standard rational coordinate lattice; the inverse-image bounds of AP20 therefore restrict to
$$
D\mathbb Z_\ell^r\subseteq\Lambda^{\rm coll}_\ell
 \subseteq(2M')^{-1}\mathbb Z_\ell^r .
$$
Here $D$ and $M'$ are exactly the weight and depth denominators of AP20. These are actual finite lattices on the nonzero arithmetic class span, not rescalings chosen using the covolume. Formula (24.1) proves the real metric is positive definite on this space. By the two-sided index bounds and its diagonal real Gram matrix,
$$
(2M')^{-r}\prod_{2\le k\le K,\ k\ {\rm even}}\|\mathcal R_k(\xi_k)\|
 \le\operatorname{covol}(\Lambda^{\rm coll})
 \le D^r\prod_{2\le k\le K,\ k\ {\rm even}}\|\mathcal R_k(\xi_k)\|.
$$
In particular
$$
\boxed{
\frac{\log\operatorname{covol}(\Lambda^{\rm coll})}{r}
=-h_\infty+O\big(\log D+\log(2M')+K\log(2+K+h)\big).
} \tag{24.2}
$$
With AP20's cutoff $K=\max(2,\lfloor(1+h)^{1/5}\rfloor)$, the error is $O(\sqrt{1+h})$ and $r\to\infty$ as $h\to\infty$. The independent columns $D\xi_k$ belong to every actual integral étale lattice; their real log lengths are bounded above by $-h_\infty+O(\sqrt{1+h})$. This is an independent two-sided covolume estimate with a negative cusp-height term and short *arithmetic* sections, not just a local eigenbasis or a coefficient norm. The use of a subspace and its polarized real metric is essential. The underlying polylogarithm realization is established work; novelty of the estimates here is not asserted before a priority search.

## AP24d. Exactly what the result does not give

For $(a,b,c)=(1,c-1,c)$ or more generally $\log\min(a,b)=o(h)$, the negative leading term in (24.2) is $-h+o(h)$. For balanced triples, e.g. $(n,n+1,2n+1)$, $h_\infty=O(1)$ however large $h$ is. The fixed complex Legendre period ratio lives in a compact interval on any compact set of real parameters away from the three cusps. Permuting the same three torsion points by the finite Legendre chart changes does not turn balanced triples into degenerating complex elliptic curves. Thus (24.2) cannot substitute the full arithmetic height in a uniform AP4 argument.

There is also a precise metric-transfer warning. The nonzero residue map of AP20 on each $\xi_k$ has coordinates $d'_p$ at the corresponding channels with opposite signs, and has ordinary coefficient-target norm at least one, since $c$ is active. Its real operator norm in the new metric is consequently at least $\exp(h_\infty-O(k\log(2+k+Y)))$. Thus the earlier sublinear *coefficient-metric* two-sided comparison is not retained on the inverse passage to this real regulator metric at a deep cusp. The short columns and negative covolume are real, but an independent small-norm morphism to the arithmetic reduced-support Hodge target has not been produced. The arithmetic comparison needed for $h-\log R$ is still missing, as is a genuine global correspondence realizing all local monodromy columns; see [AP25–26](12-integral-filtered-comparison.md).
