# 37 — Universal Hilbert-atlas parameters and a worked genus-two mass chart

**Status:** exact finite rank-equation specification of the universal log-tricanonical Hilbert parameter space and executed dimension calculations; an explicit uniform analytic comparison on a nodally degenerating genus-two family at a non-Weierstrass distinguished point. The full stable locus and normalized universal atlas have not been materialized, and universal numerical constants for arbitrary pointed curves remain open. Track F0.5d. Independent review pending. This is separate from the sharp conductor inequality.

## UA1. A concrete finite input for the universal chart programme

Let $g\ge1$ and let $n\ge0$ count the omitted marks, in addition to the one distinguished mark. The stable range is $2g-2+n+1>0$. By the standard log-tricanonical construction of stable marked moduli (Deligne–Mumford–Knudsen; see Abramovich, *Logarithmic geometry and moduli*, §6.3), the line
$$\bigl(\omega_C(P+Q_1+\cdots+Q_n)\bigr)^3$$
is very ample on every stable fiber. Its degree is $D=3(2g+n-1)$ and its first cohomology vanishes by Serre duality and stability on every component. Thus its complete linear system embeds each fiber in $\mathbb P^N$, where $N=D-g$. Its Hilbert polynomial is $p(T)=DT+1-g$.

The following specifies the actual rank equations for the ambient Hilbert parameter space, rather than taking an unspecified family as input. For this polynomial the Gotzmann binomial expansion is
$$
p(T)=\sum_{j=0}^{D-1}(T+1-j)+k,\qquad
k=\binom{D-1}{2}-g\ge0.
$$
The summands after the displayed $D$ linear ones are $k$ terms of degree zero, each one. The Gotzmann number is therefore
$$r=D+k=\binom D2+1-g.$$
This is the usual regularity/persistence construction of the Hilbert scheme; see, for example, Brachat–Lella–Mourrain–Roggero, *Extensors and the Hilbert scheme*, and the constructive Grassmannian description cited there. We use only the ordinary Hilbert point-set characterization and its universal family.

Write $V_t=\mathbb Q[X_0,\ldots,X_N]_t$, $b_t=\binom{N+t}{N}$ and $s_t=b_t-p(t)$. A Hilbert point is specified by a subspace $I_r\subset V_r$ of dimension $s_r$ for which the multiplication map
$$
I_r^{\oplus(N+1)}\longrightarrow V_{r+1},\qquad
(f_0,\ldots,f_N)\longmapsto\sum_{i=0}^N X_i f_i
$$
has rank exactly $s_{r+1}$. On each standard Grassmannian chart write a row basis of $I_r$ in reduced pivot form, with free entries in the nonpivot columns. The multiplication matrix has entries given simply by shifting degree-$r$ monomials by each variable; impose its minors of size $s_{r+1}+1$ to vanish and at least one minor of size $s_{r+1}$ to be nonzero. Gotzmann persistence identifies the resulting geometric points with saturated ideals of Hilbert polynomial $p$. Their projective subschemes are cut out by the degree-$r$ rows; saturation does not change Proj. This is a finite formula using only integer coefficients, combinatorial monomial indexing, and matrix ranks. One can use the complementary quotient Grassmannian charts instead to avoid a literal list of almost all degree-$r$ monomials as ideal generators.

The $n+1$ marked-point incidence conditions are the homogeneous evaluations of these rows, with pairwise disjointness and smoothness at the marked points imposed. To obtain the stable log-tricanonical atlas itself, one must further restrict to the geometrically connected reduced nodal curve locus and impose $\mathcal O(1)\cong\omega_C(P+\sum Q_i)^3$. On that locus the isomorphism groupoid is the projective-linear coordinate-change relation, as in the log-tricanonical construction. We have **not** executed these subsequent scheme operations in general, nor constructed the relative boundary matrices, normalized blowups and cubic sections of Chapters 10 and 31 over the full atlas. The rank prescription is a concrete starting input, not a certificate that the entire universal moduli calculation has finished.

The standard-library program [moduli_hilbert_parameters.py](../computations/moduli_hilbert_parameters.py) computes every parameter of these rank equations exactly. Executed examples (columns $g,n,D,N,r,b_r,p(r)$) are
$$
\begin{array}{c|c|c|c|r|r|r}
0&3&6&6&16&74613&97\\
1&0&3&2&3&10&9\\
2&0&9&7&35&26978328&314\\
2&1&12&10&65&828931106355&779\\
3&0&15&12&103&6166523522157180&1543 .
\end{array}
$$
This explains why the naive general Grassmannian equations are not a practical immediate route to the numerical constant. The genus-one case without other marks gives the expected plane cubic Hilbert space: $I_3$ is one-dimensional and its multiplication columns are the three independent multiples of a cubic by the three coordinate variables (here $N+1=3$). The distinguished log-tricanonical mark is a flex, since $\mathcal O_C(1)=\mathcal O_C(3P)$. The higher-genus compact-family computation below avoids the enormous universal matrices for one nontrivial test family.

## UA2. An explicit family through a nodal degeneration

Over $\mathbb C$ consider the genus-two family
$$
C_s:\ y^2=F_s(x)=((x-1)^2-s)(x+1)(x+2)(x+3),
\qquad 0<|s|\le1/16 .
$$
Its smooth proper completion has genus two: the five finite roots are distinct in the stated range and the sixth branch point is infinity. At $s=0$ the two roots at $x=1$ coalesce into an ordinary node, giving a stable irreducible fiber with genus-one normalization. Distinguish $P=(0,y_0)$ where $y_0^2=6(1-s)$; choose either root, and omit no other marks. This section is not a Weierstrass point, and remains in the smooth locus throughout the degeneration. Work on the base double cover adjoining $y_0$, with $2<|y_0|<3$. The algebraic parameter at the mark is $x$.

**Theorem UA2.** On this entire smooth family a normalized genus-two pole-band disc exists with scale $1/512$ in the $x$ frame, and the Wolpert norm in that frame is at most $e^{2\pi}10^{12}$. Consequently
$$
R_{\rm band}(x)\ge (512e^{2\pi}10^{12})^{-1}\|dx\|_{\rm W}.
$$
Together with the general upper-radius inequality of S4/M3, this supplies an explicit upper comparison error $2\pi+\log(512\cdot10^{12})$ on the given family. It is not a constant for all genus-two curves or all choices of marked point.

### Pole-band functions

On $|x|\le r_0=1/32$ the normalized square root $Y(x)=y(x)/y_0$ with $Y(0)=1$ is holomorphic on a neighborhood of the closed disk. All normalized factors of $F_s(x)/F_s(0)$ have modulus less than two there; the first factor differs from 1 by $(-2x+x^2)/(1-s)$, and each other factor is $1+x/j$ for $j=1,2,3$. None vanishes there. Thus $|Y|\le4$ on this disk.

Let $B_{k-1}(x)$ be the Taylor polynomial of degree $k-1$ of $y(x)$ on the branch at $P$, and set, for $4\le k\le8$,
$$
h_k=\frac{y+B_{k-1}(x)}{2y_0 x^k}.
$$
At $P$ this has leading polar coefficient one. At the conjugate point $(0,-y_0)$ the numerator vanishes to order at least $k$. At infinity the order of the pole of $y$ is five and that of $x$ is two, so $y/x^k$ and $B_{k-1}/x^k$ are regular for $k\ge4$. Hence these functions have no other poles. On $|x|\le1/64$ their regular factors satisfy
$$
|x^k h_k|=\left|\tfrac12\left(Y+B_{k-1}/y_0\right)\right|\le6,
$$
because the Taylor polynomial of $Y$ has modulus at most $4\sum_{j\ge0}2^{-j}=8$ there. Its constant term in this expression is one. Cauchy's estimate with scale $\nu=1/512$ now bounds each positive-degree coefficient of the regular factor after $x=\nu X$ by $6/8^j\le3/4$. Thus $\nu^kh_k$ gives the normalized disc in the precise pole band. These functions are defined algebraically over the field of $(s,y_0)$, since their Taylor coefficients come from the formal square root with initial value $y_0$.

### A cubic differential and its uniform mass

Put $b_1=y'(0)=(-1-11s)/(2y_0)$; thus $|b_1|<1/2$. Consider
$$
\eta=-\frac{y_0^2}{2}\frac{(x-1)(y+y_0+b_1x)}{x^2}\left(\frac{dx}{y}\right)^3 .
$$
At $P$ the leading coefficient in the frame $x^{-2}(dx)^3$ is one. At the conjugate point the numerator cancels to order at least two, so $\eta$ is regular there. At a smooth finite branch point $dx/y$ is regular, and at infinity it has zero order two while the rational prefactor has pole order at most three. Hence $\eta$ is holomorphic except for its allowed double pole at $P$. The factor $x-1$ also vanishes at the node in the central fiber. This is an explicit instance of the vanishing mechanism in PM1–3.

We give coarse but uniform bounds for its mass. Outside the branch values and $x=0$, projection to the $x$ plane has two sheets; all exceptional points have measure zero. On $|x|\le8$, we have $|F_s(x)|\le82\cdot9\cdot10\cdot11<300^2$, hence $|y+y_0+b_1x|\le307$ and its power $2/3$ is less than 50. Also $(|y_0|^2/2)^{2/3}<3$. Thus the mass over these sheets is bounded by 300 times the plane integral of
$$
H_s(x)=\frac{|x-1|^{2/3}}
{|x|^{4/3}|(x-1)^2-s|\,|x+1|\,|x+2|\,|x+3|}.
$$

Partition the plane disk into the disjoint neighborhoods $|x|\le1/4$, $|x-1|\le1/2$, the three disks $|x+j|\le1/4$, and the remaining portion.

- At the origin, $|(x-1)^2-s|\ge1/2$, the product of the other three factors is at least one, and $|x-1|^{2/3}<2$. Thus the integral there is at most $12\pi$, from $4|x|^{-4/3}$.
- Near the node, put $z=x-1$. There $H_s\le3|z|^{2/3}/|z^2-s|$. On the part $|z|\ge2\sqrt{|s|}$ the last quotient is at most $(4/3)|z|^{-4/3}$, whose integral up to radius $1/2$ is at most $4\pi$. On the inner part set $z=\sqrt{s}\,w$; the integral acquires the factor $|s|^{1/3}\le1$ and is bounded by the integral of $|w|^{2/3}/|w^2-1|$ on $|w|\le2$. Since $|w-1|+|w+1|\ge2$ and $|w|^{2/3}\le2$, its integrand is bounded by $|w-1|^{-1}+|w+1|^{-1}$, with integral at most $12\pi$. Including the factor three gives $48\pi$. This explicitly handles the collision, independently of its depth.
- At each of the three other branch disks, $H_s\le12/|x+j|$, by the elementary separation bounds $|x|\ge3/4$, $|x-1|\le5$, $|(x-1)^2-s|\ge1$, and the other linear factors at least $3/4$. Each disk contributes at most $6\pi$.
- On the remainder all denominators have the indicated lower bounds: $|x|\ge1/4$, $|(x-1)^2-s|\ge3/16$, and $|x+j|\ge1/4$. The numerator is at most 5. This gives $H_s\le12000$, hence integral at most $768000\pi$.

On $|x|\ge8$, write $r=|x|$. We have $r^5/16\le |F_s(x)|\le16r^5$, $|y+y_0+b_1x|\le5r^{5/2}$ and $|x-1|\le2r$. The two-sheet mass integrand is bounded by $576r^{-4}$, whose plane integral over this exterior region is $9\pi$. The combined mass is consequently less than
$$
300(12+48+18+768000)\pi+9\pi<3\cdot10^8\pi.
$$
The numerical constants in these elementary estimates can all be checked by rational inequalities; no numerical integration or uniformization is used. PM2 yields $R_{\rm emb}(x)\le(\operatorname{mass}(\eta)/(3\pi))^{3/2}\le10^{12}$, and S4 gives $\|dx\|_{\rm W}\le e^{2\pi}10^{12}$. Combined with the constructed disc this proves the theorem. ∎

This example executes the small-disc and integrable-mass method on a genuinely degenerating non-Weierstrass family. Its upper error is intentionally coarse. It does not cover the whole genus-two moduli space. To obtain universal constants via the Hilbert route, generate the stable marked locus and universal relative cohomology data using a smaller effective presentation, then execute PM4. No global arithmetic cotangent/conductor estimate has been used or established here.
