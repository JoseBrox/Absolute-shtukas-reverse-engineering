# 36 — Cotangent height and the hyperelliptic branch configuration

**Status:** unconditional all-place comparison of the stable cotangent height at a Weierstrass point with half the branch-line difference height, and a conditional moving-moduli GP transfer. This is not a deduction from rational abc alone. Tracks F0.5c/F0.6 and geometric calibration. Independent review pending. Continues Chapter 25.

**Sources.** The hyperelliptic quotient and tame local involution calculations use classical algebraic geometry; the stable-model and radius input comes from Deligne–Mumford–Knudsen, the Berkovich/analytic disc setting, and the Wolpert cusp metric as in Chapters 13–14 and 25. See [intrinsic stable disc metrics](../references.md#intrinsic-stable-disc-metrics), [controlled reduction](../references.md#controlled-reduction-and-effective-charts) and [standard algebraic and analytic tools](../references.md#standard-algebraic-and-analytic-tools). The height comparison and the conditional moving-moduli transfer are for the specific marked hyperelliptic setting described below; no general GP theorem is imported.

## BT1. Setup and the finite radius comparison

Let $C$ be a smooth hyperelliptic curve of genus $g\ge2$ over a number field $K$, with rational distinguished Weierstrass point $P$ and reduced marking divisor $Q$ away from $P$. The double cover is defined over $K$: the hyperelliptic involution is unique, and its genus-zero quotient has the rational point given by $P$, so is a projective line. Split the marks and branch values in a finite extension for the height computations. Use the model and local parameter of HM1,
$$
y^2=\prod_{i=1}^{2g+1}(x-\alpha_i),\quad \alpha_1=0,\qquad
x=t^{-2},\qquad y=t^{-(2g+1)}\prod_i(1-\alpha_i t^2)^{1/2}.
$$
The parameter is formal at $P$ with a choice of sign, as in Chapter 25. Put $\mathcal B$ equal to the finite set of distinct values consisting of all $\alpha_i$ and all $x(Q_j)$, without repetitions. The distinguished point on the quotient line is infinity, so its omitted divisor consists of $\mathcal B$. At each place put $M_v=\max_{\beta\in\mathcal B}|\beta|_v>0$. For local radius computations use absolute values extending the ground local absolute value, including on the completed algebraic closure.

**Theorem BT1.** At every finite place,
$$
|2|_v M_v^{-1/2}\ \le R_{\rm emb,C}(t)\ \le |2|_v^{-1}M_v^{-1/2}.
$$
Here $R_{\rm emb,C}$ is the supremum of absolute derivatives of embedded open unit discs centered at $P$ and avoiding the marks of $Q$. At every odd place the comparison is exact. The bounds hold with no invariance assumption on $Q$.

**Proof of the lower bound.** The formal binomial square root of $1-z$ converges for $|z|<|2|_v^2$. For instance its nonconstant coefficients are integer multiples of powers of $1/2$ with denominator dividing $2^{2j}$ at degree $j$, by the elementary recurrence for the square root (or its binomial formula); at odd primes the coefficients are integral by Hensel's lemma and recursion with unit 2. Thus on $|t|<|2|_v M_v^{-1/2}$ the displayed formula defines an analytic map to the proper curve, including its center $P$. All nonzero points in the disc have $|x|>M_v$, so avoid every finite branch and marked value. If two parameters give the same $x$, they are equal or opposite. In the latter case the two $y$ values have opposite signs and are nonzero, because the degree is odd and all square-root factors are units on the disk. Hence the map is an embedding (locally it is regular and has nonvanishing derivative, at $P$ by the choice of parameter and away from $P$ by $dx/dt=-2t^{-3}$). Scales in the algebraic closure's value group approaching the displayed radius give the lower bound.

**Proof of the upper bound.** First forget $Q$. The distinguished point is fixed by the involution $\iota$; pass to a stable model of the unmarked curve with this point after a finite extension. By S3, every embedded disc about $P$ lies inside the single maximal residue ball of its smooth section. The argument uses the minimal skeleton of the *unmarked* proper curve, so every marked embedded disc lies in this same ball. The involution preserves this ball by uniqueness, since it is an automorphism of the pointed curve. Give the ball its integral coordinate $X$ centered at $P$.

An analytic embedded open unit disc mapping into this ball has image a concentric open subball, not an arbitrary smaller analytic domain. To verify this, let $X=f(Z)=a_1Z+\cdots$ be its expression, $a_1\ne0$. For every radius $s<1$ in the value group, $f(Z)/Z$ is zero-free on the closed $s$-disc by geometric injectivity. The one-variable Tate algebra unit criterion gives $|a_j|s^{j-1}<|a_1|$ for every $j\ge2$. Let $s$ tend to 1. The series $f(Z)/a_1=Z+\cdots$ has integral coefficients, hence has an inverse for formal composition with integral coefficients, convergent on the open unit disc. Thus $f$ identifies the unit disc with the subball $|X|<|a_1|$. Every automorphism of the original ball fixing the center is given by an integral series with unit linear coefficient and an integral inverse, and therefore preserves every concentric subball. In particular the image of the marked disc is invariant under $\iota$ even if its omitted marks were not.

Take a normalized coordinate $Y$ on that subball, centered at $P$, so that the derivative $dX/dY$ at $P$ has absolute value $|a_1|$. In this coordinate $\iota$ is given by an integral series with linear coefficient $-1$: its derivative at a Weierstrass fixed point in characteristic zero is $-1$. On the smaller ball $|Y|<|2|_v$ the series
$$Z=(Y-\iota(Y))/2$$
is a coordinate with linear coefficient one. Indeed after scaling by an element of absolute value $|2|_v$ its higher coefficients are integral, so the same inverse-series argument applies. The smaller ball is invariant and $\iota$ acts in $Z$ as $Z\mapsto-Z$. It has no other fixed point, since a fixed point would have $Z=0$. Thus the function $1/x$ is holomorphic there, avoiding the point $x=0$ which is another branch point. The function is invariant, so is an analytic function of $W=Z^2$ on the disk $|W|<|2|_v^2$. Its linear coefficient in $W$ has absolute value $\lambda^2$, where $\lambda$ is the absolute derivative of the original embedded disc in the reference frame $t$: the two coordinate changes have unit derivative in the normalized subball and $1/x=t^2$.

This quotient map omits every value $1/\beta$ for $\beta\in\mathcal B$ nonzero. The other branch values are excluded because their fibers consist of fixed points. If a fiber over a marked value met the smaller ball, its entire orbit under the involution would lie there, so the ball would contain a mark; this is impossible. The non-Archimedean zero-free unit criterion applied to the analytic function of $W$ minus each omitted value on closed subdiscs now yields
$$\lambda^2 |2|_v^2\le\min_{\beta\ne0}|\beta|_v^{-1}=M_v^{-1}.$$
This proves the upper bound. ∎

In this argument all finite local radii are computed geometrically after finite extension or over the completed algebraic closure, as in S3. Bounds in the value group can be approached from below. No assertion about invariant *complex* discs follows from the non-Archimedean subball argument.

## BT2. Global height comparison

Let $h_{\rm diff}(\mathcal B)$ be the projective height of the vector of all pairwise differences of the distinct finite values in $\mathcal B$ (the genus-zero height of DSR3). At a finite place their maximum absolute value equals $M_v$, since $0\in\mathcal B$ and the ultrametric inequality holds. At an infinite place their maximum lies between $M_v$ and $2M_v$.

At infinity the explicit square-root expression in BT1 gives an embedded disc of radius $M_v^{-1/2}$ (open boundary), by the same injectivity argument with the analytic branches of the square roots. The upper bound HM2 of Chapter 25 uses the unmarked cusp cover, then the involution quotient on an invariant cusp subdisc; it applies with precisely this $M_v$ even for arbitrary omitted marks. It gives $R_{\rm emb,C}(t)\le 2e^{2\pi}M_v^{-1/2}$. S4 then shows
$$
M_v^{-1/2}\le\|dt\|_{\rm W,v}\le 2e^{4\pi}M_v^{-1/2}.
$$
At finite places use the exact finite stable cotangent norm of S3, now for the marked curve (after passing to stable models), and BT1. The finite total error from $|2|_v$ is at most $\log2$ after degree normalization. Summing and accounting for the difference between $M_v$ and the pairwise maxima at infinity proves
$$
\boxed{\tfrac12 h_{\rm diff}(\mathcal B)-4\pi-\tfrac52\log2
\le h_\psi^{\rm st}(C,P,Q)\le
\tfrac12 h_{\rm diff}(\mathcal B)+\log2.}
$$
This is a uniform bounded-error identity, valid also as branch points collide at finite or infinite places. The reference sign and any affine change in $x$ do not affect normalized heights. Stable descent and field-degree normalization are those of S5. Combining with DSR3 compares the curve's stable cotangent degree with half the genus-zero stable cotangent degree of the marked branch line, up to another universal additive constant. This is stronger than just a bound on the existence of a normalized Laurent disc.

## BT3. Conductor and conditional moving-moduli transfer

For this part **assume the reduced divisor $Q$ is invariant under the involution**; the case $Q$ empty is included. Let $B_C$ be the primes of bad smooth separated marked reduction of $(C,P,Q)$ over $K$, and let $B_0$ denote the corresponding bad primes of the marked quotient line with omitted divisor $\mathcal B$.

**Proposition BT3.** Away from primes over 2, $B_0\subset B_C$.

**Proof.** At a good prime of the pointed marked curve, the involution extends to the smooth proper model by uniqueness of stable models (it can permute the markings; invariance of the marking scheme is enough). The standard tame involution quotient is a smooth proper genus-zero model over the local DVR, since its order is invertible there. In detail the involution remains nontrivial on the special fiber (separated unramified automorphism scheme of the stable curve), and its geometric fixed points have tangent eigenvalue $-1$ in odd characteristic: if the derivative were $+1$, an automorphism of order prime to the characteristic acting trivially on the tangent would be the identity on the complete one-variable local ring by comparing the first nonzero nonlinear term. The relative formal smooth coordinate at a fixed point can be linearized by the averaging formula $(u-\iota u)/2$; after lifting a fixed point by the étale fixed-point equation, this coordinate identifies the local quotient with the square-coordinate formal disc. Away from the fixed locus the action is free and the quotient is étale locally smooth. These local descriptions also show that the fixed scheme is finite étale, with distinct image branch points. The quotient has genus zero by its smooth proper generic fiber and constancy of genus, and the distinguished section remains disjoint from the other branch images.

The marking scheme and its involution are separated finite étale at the good prime. If two distinct orbits of markings, or a nonfixed marked orbit and a branch point, had coinciding reductions in the quotient, then two members of the full invariant marking scheme would collide (in the branch case a nonfixed marked point and its conjugate would collide). This is excluded by separated marked reduction. A mark that is already a fixed point is simply part of the branch divisor. Hence the union of branch images and distinct marking orbits is finite étale and separated, as is required for good reduction of the marked line. ∎

It follows that $r_K(B_0)\le r_K(B_C)+\log2$. No field extension is needed to *define* the quotient divisor: the branch points and image of $Q$ form a reduced divisor over $K$ by the algebraic double cover. If one chooses to split it, one may adjoin its points in a Galois extension of degree dividing $(2g+1+n)!$, unramified outside $B_C$ and the primes above 2; Chapter 14's different estimate bounds the resulting normalized conductor-plus-discriminant increase by $\log((2g+1+n)!)+\log2$ for the enlarged boundary. This bound uses only splitting of the branch and image points; for splitting the original marks as well include their number in the degree bound. The stable height is independent of such extensions.

Assume now GP from Chapter 16 for *genus zero with the entire reduced omitted divisor* of degree at most $2g+1+n$ over fields of degree at most a fixed $D$. Then BT2, DSR3 and BT3 imply, for every $\epsilon>0$,
$$
h_\psi^{\rm st}(C,P,Q)
\le \tfrac12(1+\epsilon)(r_K(B_C)+d_K)+O_{g,n,D,\epsilon}(1).
$$
Indeed replace half the difference height by half the quotient's stable cotangent degree up to the uniform constant of DSR3, apply the assumed genus-zero GP, and use the conductor inclusion. Thus the rational-to-number-field *multi-marked* genus-zero problem would transfer with room in the coefficient to this moving hyperelliptic locus. This is not a deduction from the three-omitted-point abc inequality alone; the hypothesis controls the projective vector of **all** branch differences. There is no proof of the required genus-zero bound here.

Without invariance of $Q$, BT1–2 remain valid, but BT3 can fail: the image marking scheme can acquire collisions between reductions of points that are distinct on the original smooth marked curve. Counting those new primes would require a separate bound. Likewise for a distinguished point that is not Weierstrass the local quadratic invariant-coordinate argument is not applicable.

No global abc or stable-moduli inequality has been proved in this chapter. The new comparison is an independent geometric transfer, with the exact restriction on the conductor. Standard inputs are tame finite quotient of a smooth relative curve, stable model uniqueness, the minimal-skeleton ball result of S3, and the one-variable unit criterion. The estimates and height accounting above are included explicitly.
