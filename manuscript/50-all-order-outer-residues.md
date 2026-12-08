# 50 — All finite mirror stencils: the outer boundary via divided moments

**Status:** unconditional all-order outer-boundary obstruction at every prime $p\ge5$ dividing $c$, for the unpowered multiplicative mirror stencils of Chapters 42 and 45, and more generally arbitrary nonzero finite integer weight vectors on distinct integral labels. The corresponding sharp global capacity estimate is not proved. Track F0.5c-B. Independent review pending. This supersedes the order restriction in OR3–4; the nonlinear powers of the *difference from one* in B35 are a different family.

## DM1. The first nonzero divided moment

Use the outer coordinate $s=2ct$ of OR1, the actual rational function
$$f=\frac{ab\,s^3}{(2c+as)(2c+bs)(1-s/2)},\qquad f_j=f(1-js/2),$$
and let $W(j,s)=s\,\partial_s\log Q(f_j)$, where this denotes the actual logarithmic derivative. Suppose $p^k\Vert c$, $p\ge5$, and use the incoming annulus $p^{-k}<|s|_p<1$. Every integral label has $|f_j|_p=|s|_p<1$. As in OR1, $W(j,s)$ has integral bounded Taylor coefficients in the label around every integral center, with norm at most one on this annulus.

Let $(n_j)$ be any nonzero finitely supported integer weight vector, with distinct integer labels after combining repetitions. For a residue representative $a\in\{0,\ldots,p-1\}$ define the moments
$$M_{a,\nu}=\sum_{j\equiv a\bmod p}n_j(j-a)^\nu\qquad(\nu\ge0).$$
For each nonempty nonzero group the moments are not all zero: the Vandermonde matrix on the finitely many distinct $j-a$ is invertible over $\mathbb Q$. Moreover $v_p(M_{a,\nu})\ge\nu$ for every $\nu\ge1$. Thus
$$e=\min_{a,\nu}v_p(M_{a,\nu})$$
is a finite nonnegative integer, and the minimum is attained with $\nu\le e$. All moments beyond $e$ vanish after dividing by $p^e$ and reducing modulo $p$.

The actual meromorphic logarithmic derivative of the finite product of mirror values, divided by $p^e$, therefore satisfies the convergent Taylor identity
$$Z(s)=p^{-e}\sum_j n_j W(j,s)
=\sum_{a=0}^{p-1}\sum_{\nu\ge0}p^{-e}M_{a,\nu}D_j^{[\nu]}W(a,s).$$
Here $D_j^{[\nu]}$ is the Hasse derivative in the label, not an ordinary derivative divided after reduction. The infinite series converges on the incoming annulus and has norm at most one there. Its part with $\nu>e$ has norm at most $|p|_p$. This follows from the moment valuation and the bounded-coefficient Taylor expansions, and is valid even for enormous orders or weights. At least one of the finite coefficients $p^{-e}M_{a,\nu}$ is a residue unit. This avoids the nilpotence of the first ordinary divided shift in OR1 at large order.

## DM2. All residue characters are distinct

At the outer Gauss point the arguments reduce to
$$h_a(s)=\frac{s(1-as/2)}{1-s/2}\qquad(a\in\mathbb F_p).$$
Put $m=(p-1)/2$ and let $H=H_p$ be the simple-root Hasse polynomial of MS3, of degree $m$, constant term one and coefficient of $s$ equal to $m^2$. Over $K=\overline{\mathbb F}_p(s)$ let $X_a^m=H(h_a)$, in a common finite Kummer splitting field. We claim the $X_a$ belong to pairwise distinct nontrivial Galois character lines over $K$.

For $p\ge7$ we have $m\ge3$. The maps $h_0,h_1$ have degree one ($h_1=s$); all others have degree two, with poles at $2$ and infinity. Each zero of $H(h_a)$ has multiplicity one or two, hence strictly between zero and $m$. All its poles have orders divisible by $m$. It follows that its class in $K^\times/K^{\times m}$ is nontrivial, and equality of two classes would require equality of their complete zero divisors, including multiplicity. Degree-one and degree-two maps cannot give equal divisors, since the total zero degrees are $m$ and $2m$ respectively.

For distinct $a,b\ne0,1$ the polynomials
$$P_a(s)=(1-s/2)^m H(h_a(s))$$
have degree $2m$ and constant term one, with no zeros at $2$. Equal divisors would imply $P_a=P_b$. Their coefficient of $s^2$ differs by $-m^2(a-b)/2$, nonzero in $\mathbb F_p$, by expanding $h_a=s+(1-a)s^2/2+\cdots$. For $h_0$ versus $h_1$, if $H(-2)=0$ then the first zero divisor contains infinity and the second does not. Otherwise $P_0$ has degree $m$, and equality would require $P_0=H(s)$. Their linear coefficients differ by $-m/2\ne0$. This proves the claim for $p\ge7$.

For $p=5$ the degree-one zero polynomials are $-2s^2-2s+1$ and $s^2-s+1$; the three degree-two numerators for $a=2,3,4$ are respectively
$$s^4-s^2-2s+1,\quad s^4+2s^2-2s+1,\quad -s^4-2s+1.$$
All five polynomials are squarefree, and the degree-two numerators are nonzero at $2$. This is an elementary derivative-gcd calculation over $\mathbb F_5$ (also checked in the companion script). They give distinct nonzero classes modulo squares. In every case, equality of Galois characters would imply that $X_a/X_b$ is fixed, hence rational, which is exactly the excluded equality of Kummer classes. Nontriviality is proved in the same way.

## DM3. Hasse derivatives in each character cannot cancel at their first residue

For formal expansion near $s=0$ in the residue field, take $X(h)=H(h)^{1/m}$ with constant term one, and write
$$\overline W(j,s)=\frac{s\,\partial_s h_j}{h_j}\,
\frac{X(h_j)}{1-h_j},\qquad
h_j=\frac{s(1-js/2)}{1-s/2}.$$
This is a power series in $s$ with polynomial coefficients in $j$. For any $a$ and $\nu$, its Hasse derivative in the label at $a$ belongs to $X_a K$: use the identity
$$X(h_{a+T})=X_a\left(H(h_{a+T})/H(h_a)\right)^{1/m},$$
solved recursively with unit $m$ and constant coefficient one in $T$. Multiplication by the rational factors preserves that character. No division by a large factorial in characteristic $p$ occurs.

More precisely, for $\nu=0$ the residue series has constant coefficient one, and for **every** $\nu\ge1$ it satisfies
$$D_j^{[\nu]}\overline W(a,s)=-2^{-\nu}s^\nu+O(s^{\nu+1}).$$
Indeed
$$\frac{s\,\partial_s h_j}{h_j}=1+\frac{s/2}{1-s/2}-\frac{js/2}{1-js/2}.$$
In degree $l\ge1$ its coefficient is a polynomial in $j$ of degree $l$ with leading coefficient $-2^{-l}$. In the second factor $X(h_j)/(1-h_j)=1+\sum_{d\ge1} A_d h_j^d$, every coefficient of degree $l\ge1$ has degree in $j$ at most $l-1$: each summand starts with $s^d$ and acquires at most $l-d$ factors of $j$. Hence in the product the degree-$l$ coefficient retains exactly the leading term $-2^{-l}j^l$. Taking Hasse derivatives proves the formula, even when $\nu$ exceeds $p$.

Consequently any nonzero finite **constant-coefficient** combination of these derivatives at a single label is nonzero (choose its least derivative order with nonzero coefficient). This is not a claim of linear independence over $K$, since the terms lie in one character line. Applying it to the reduced normalized moments of DM1, at least one group gives a nonzero character component. By DM2 the different groups cannot cancel each other or yield a rational function. The conclusion persists under every choice of roots of the $H(h_a)$: it merely multiplies each whole character component by a nonzero root of unity.

## DM4. The actual continuation obstruction

Suppose the finite product $\prod_j Q(f_j)^{n_j}$ is continued meromorphically to the outer Gauss point along the incoming arc. (For a mirror stencil the weights sum to zero, so it is a unit at the original mark; the argument only needs the meromorphic logarithmic derivative.) Then the normalized derivative $Z$ is a meromorphic germ at the Gauss point. It has norm at most one there by continuity and DM1, so has a rational residue in the residual function field of that Gauss point. Allowing a finite unramified coefficient extension does not help.

Here are the details connecting the incoming functions to the algebraic residue calculation. Use the actual functions $f_a$ in the rational multipliers of the finite Taylor expression. The identity $G(f_a)^{-m}\equiv H(f_a)\bmod p$ is a congruence of integral formal power series evaluated on $|f_a|<1$, from Lucas. Its Taylor expansion in the label is legitimate coefficientwise in the integral bounded series; solving the resulting power equation for the finite Hasse coefficients uses only the unit $m$ and the inverses of $H(f_a)$, whose norms are one on that disk. The other rational denominators in the expression are nonzero after reduction at the Gauss point (including the factors of $f_a$, $1-f_a$ and their rational denominators). Their norms on the arc tend to one. Thus, after clearing these denominators, the finite divided-moment expression has the indicated polynomial relations, up to errors bounded by $|p|_p$ times rational factors with bounded norm tending to one. The omitted higher moments have the same strict error bound by DM1. The coefficients of the multipliers reduce at the Gauss point to the rational functions in DM3, since $f_a$ reduces to $h_a$.

Equivalently take the monic product polynomial with roots all the possible sums in DM3, one choice of an $m$-th root for each label with nonzero moment coefficients. It is defined over the residual rational function field. Form the analogous product using lifts of the rational multipliers and the actual polynomials $X_a^m-H(f_a)$. The preceding congruences give its value at $Z$ of norm strictly less than one on the arc sufficiently near the Gauss point (one may bound it by a fixed constant less than one by shrinking the arc, since the finitely many denominator norms tend to one). This follows as a polynomial identity modulo the monic Kummer relations, rather than assuming any of the individual periods has an analytic continuation. At the point itself continuity gives the reduced product polynomial vanishing at the rational residue of $Z$. DM2–3 prove that none of its roots is rational, a contradiction.

**Theorem DM4.** For every nonzero finite integer weight vector on distinct integral labels, the indicated product has no meromorphic continuation across the outer boundary at any $p\ge5$ dividing $c$. In particular this holds for every finite order $r$ of the multiplicative difference $U_r$, without a bound comparing $r$ to $p$, $p^2$, or the contact depth.

For the unpowered $U_r$, MS4 already excludes the two inner boundaries at every order. The original common small-argument tube of B31 supports every $U_r$ (all factors remain analytic units after the common zero is canceled). Thus its exact maximal adapted capacitary radius at such a prime remains $p^{k/3}$ for **all** orders. This is the same radius as in OR4, now with no order restriction. It supplies no new positive net adelic gain.

The method does not handle arbitrary nonlinear transforms such as $(U_r-1)^M$ at the inner boundaries by the same moment calculation (B6 treats certain such transforms via the different unit-root obstruction). Nor does it analyze arbitrary families of rational arguments not of the shape $f(1-js/2)$, primes $2,3$, or a rank-two connection invariant that genuinely avoids scalar unit-root extraction. The independent small-norm arithmetic comparison remains open.

## Verification

The companion [check_moment_stencils.py](../computations/check_moment_stencils.py) was executed in Python with SymPy 1.14.0. It verified 1,595 distinct Hasse character classes in pairwise tests for primes 5 through 31 and 1,098 exact divided-moment identities on polynomial test functions, including stencil orders above $p^2$ and deterministic arbitrary signed weight vectors. The first attempted polynomial calculation used rational coefficients directly in a finite-field constructor and was rejected; the successful calculation uses the modular inverse of 2. A SymPy modular-factor sorting deprecation warning does not affect the checks. The proof of the analytic assertion is above, not inferred from these finite computations.
