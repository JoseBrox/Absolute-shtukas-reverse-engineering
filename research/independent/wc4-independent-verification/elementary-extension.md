# WC4: a longer elementary certificate and its exact limit

For the odd character modulo four, the scalar clipping argument in
[WC4](../../../manuscript/28-window-spectral-certificates.md#wc4-an-exact-elementary-certificate-the-odd-character-modulo-four)
gives a strict lower gap exceeding $3/10^6$ for support length
$L\le0.93230$. The exact optimal threshold within this argument lies in
$(0.93230,0.93231)$. The separate finite-matrix argument in Chapter 33
already reaches length one. Neither this result nor the audit is a
formalization of the analytic proof in Lean.

## The scalar optimization

There are no prime shifts for $L<\log3$: the inertia invariants at two
vanish. Let $S(y)=\log(4/\pi)+\Re\psi(3/4+iy/2)$. The digamma difference
series makes $S$ even and strictly increasing on $y>0$, from $S(0)<0$ to
infinity; the last assertion follows by taking successively larger finite
partial sums of the nonnegative series. Write $G(x)=\int_0^x S(y)\,dy$.
Then $G$ strictly decreases up to the zero of $S$, increases without
bound thereafter, and has exactly one positive zero $r_*$. For each
plateau $\beta>0$, let $r_\beta$ solve $S(r_\beta)=\beta$ and put
$$
 A_\beta=\frac{1}{\pi}\int_0^\infty(\beta-S(y))_+\,dy
         =\frac{\beta r_\beta-G(r_\beta)}{\pi}.
$$
With the manuscript's Fourier convention, Plancherel has factor
$1/(2\pi)$; evenness of the symbol gives the factor $1/\pi$ in the mass.
Cauchy–Schwarz bounds the squared Fourier transform by $L\|f\|_2^2$.
Thus $Q(f)\ge(\beta-LA_\beta)\|f\|_2^2$.

Since $G(r_*)=0$, clipping gives
$$
 \pi A_\beta\ge\int_0^{r_*}(\beta-S(y))\,dy=\beta r_*,
$$
with equality precisely at $\beta=S(r_*)$ by strict monotonicity.
The unique best ratio $\beta/A_\beta$ is therefore $\pi/r_*$. At the
ceiling this estimate gives nonnegativity only; beyond it the scalar
estimate gives no positive bound.

## Exact numerical bounds without quadrature

For $c_j=j+3/4$, let
$$
 d_j(y)=\frac{(y/2)^2}{c_j(c_j^2+(y/2)^2)}.
$$
Its integral from zero to $y$ is $y/c_j-2\arctan(y/(2c_j))$. For $N$ terms
and $a=N+3/4$, the positive omitted series is at most
$(y/2)^2(a^{-3}+1/(2a^2))$ by decreasing integral comparison. The
corresponding tail of the primitive is at most
$y^3(a^{-3}+1/(2a^2))/12$.

The checker evaluates the finite sum and primitive using exact fractions
and outward integer rounding of each summand to $10^{-18}$. For the
initial term $S(0)=\pi/2-\gamma-\log(2\pi)$, Machin's formula and the
alternating arctangent series enclose $\pi$, and the positive series in
$(x-1)/(x+1)$ encloses $\log x$ using a geometric tail. For $\gamma$ use
$$
 H_k-\log k-\frac1{2k}<\gamma<H_k-\log k-\frac1{2(k+1)}.
$$
Indeed, the difference $H_k-\log k-\gamma$ is a sum for $j\ge k$ of
$\int_j^{j+1}(j+1-t)/(t(j+1))\,dt$. Bounding $t$ between $j$ and $j+1$
and summing gives the upper telescoping bound and strict lower integral
bound. We use $k=2048$ and $N=1024$.

For a certified bracket $l<r_\beta<h$, monotonicity bounds the omitted
clipped area by $(h-l)(\beta-S(l))$. Therefore
$$
 A_\beta\le
 \frac{\beta l-G(l)+(h-l)(\beta-S(l))}{\pi}.
$$
At $\beta=19/25$ the bracket is $3.371<r_\beta<3.372$; substitution
certifies the stated strict gap. The signs
$G(3.36969)<0<G(3.36972)$ yield the strict bracket for $\pi/r_*$. The
checker also gives a gap above $4/1000$ at $L=9/10$ with $\beta=1$.
All endpoints and comparisons are rational. Independently of the
optimization it checks the contributor's planted shift by using
$S_{\rm shift}(0)=S(0)-\pi$ and replacing $c_j$ by $j+1/4$.

The independent Arb verification in [PR #60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/60)
by xaviercallens / SocrateAI Lab motivated this optimization. Their
preliminary varying-plateau estimate was not itself a rigorous certificate.
