# AP1–AP3 — Polynomial rigidity and local logarithmic period estimates

**Status.** Elementary mathematical arguments; proof audit recorded in [AUDIT.md](AUDIT.md); literature priority audit and Lean verification pending. No announced inequality is assumed. The local period maps are genuinely defined at each place, but not a compatible global object. This distinction is essential.

## AP1. Fixed polynomial deformations of addition cannot supply small ambient cross-ratio derivatives

Let $`A=\mathbb Q[\tau]/(\tau^2)`$ and consider a polynomial first-order law on its affine line:

```math
X\oplus_\tau Y=X+Y+\tau f(X,Y),\qquad f\in\mathbb Q[X,Y].
```

Assume 0 is an identity and the law is associative. We do not assume distributivity with any specified multiplication. We form cross-ratios using the ordinary ambient division in $A$, not an independently deformed multiplication/division.

**Proposition AP1a.** There is $`P\in\mathbb Q[X]`$ with $P(0)=0$ such that

```math
f(X,Y)=P(X+Y)-P(X)-P(Y).
```

In particular the law is conjugate to ordinary addition to first order.

**Proof.** Associativity gives

```math
f(X,Y)+f(X+Y,Z)=f(Y,Z)+f(X,Y+Z).
```

Let $`g(X)=\partial_2 f(X,0)`$. Differentiate the displayed polynomial identity in $Z$ and put $Z=0$, obtaining $`\partial_2 f(X,Y)=g(X+Y)-g(Y)`$. Take the polynomial antiderivative $P$ of $g$ with $P(0)=0$ (characteristic zero). Since $f(X,0)=0$, integration in $Y$ proves the formula. Conversely every such coboundary obeys the identity and is symmetric. The invertible coordinate map $`\chi(X)=X-\tau P(X)`$ carries the deformed law to ordinary addition. The ambiguity in $P$ is a linear term. This is a classical polynomial cocycle calculation; no priority is asserted. QED.

Let $n_\tau$ be the sum of $n$ copies of the ordinary element 1 using the deformed law. Then $`\chi(n_\tau)=n\chi(1)`$, so

```math
n_\tau=n+\tau(P(n)-nP(1)).
```

**Proposition AP1b.** Suppose $f\ne0$, so $P$ has degree $m\ge2$. For positive integers $a,b$ with $c=a+b$, put $`x_\tau=a_\tau/c_\tau`$, $x=a/c$ and $H(X)=P(X)/X$. Then

```math
\frac{x'_0}{x(1-x)}
=-c\,\frac{H(c)-H(a)}{c-a}.
```

There are constants $`k_P>0,C_P`$ and a threshold depending only on $P$ such that for every $1\le a<c$ beyond that threshold,

```math
k_P c^{m-1}\le
\left|\frac{x'_0}{x(1-x)}\right|\le C_P c^{m-1}.
```

**Proof.** Inverting $c_\tau$ in $A$ gives $`x'_0=(a/c)(H(a)-H(c))`$. Divide by $x(1-x)$. For the bound let $p_m$ be the leading coefficient of $P$. The difference quotient of the leading monomial of $H$ is

```math
p_m\sum_{j=0}^{m-2}c^{m-2-j}a^j.
```

All monomials in this sum have the same sign after multiplication by $p_m$, and their unsigned sum is between $c^{m-2}$ and $(m-1)c^{m-2}$. The difference quotients of all lower monomials are uniformly $O_P(c^{m-3})$ for $m\ge3$; for $m=2$ the constant lower term cancels. Multiplying by $c$ proves the bounds. QED.

The logarithmic cost is $(m-1)\log c+O_P(1)$, not sublinear in the height. The q-integer first-order example corresponds to $P(n)=n^2/2$: addition has first-order term $XY$, and the derivative is $-c/2$, agreeing with [GP4b](../../manuscript/16-global-cornerstone.md). AP1b is a **restricted coordinate-dependent obstruction**. It does not exclude arbitrary nonpolynomial, tuple-dependent, deformed-multiplication, higher-categorical or cohomological constructions. A rational rescaling of the deformation parameter can shift local norms, not erase their normalized global sum.

## AP2. The logarithmic power flow

Let $a,b,c$ be positive integers, $a+b=c$, $\gcd(a,b)=1$. Set $x=a/c$, $h=\log c$, $R=\mathrm{rad}(abc)$ and $`D=\{0,1,\infty\}`$. Write $L_x$ for the fiber at $x$ of the logarithmic cotangent line $`\Omega^1_{\mathbb P^1}(\log D)`$.

### Fixed metric and chart frames

In the coordinate $t$ on the same three-punctured line let $`\omega_t=dt/(t(1-t))`$. It is a generator near 0 and 1, and has one zero in the logarithmic line at infinity (with $u=1/t$ it equals $du/(1-u)$). Over the standard integral model, equip the line with the model metric, and at infinity use the ordinary sup metric on its identification with $\mathcal O(1)$ sending $\omega_x$ to the homogeneous denominator section. These metrics are fixed on the whole projective line and do not depend on $a,b,c$ except through evaluation at $x$. In the x frame they give

```math
\|\omega_x\|_v=\min(1,|x|_v^{-1}),\qquad
\widehat{\deg} L_x=-\sum_v\log\|\omega_x\|_v=h.
```

Use $|p|_p=p^{-1}$ and ordinary absolute value at infinity. The degree equality follows from the elementary height formula, since $x$ is reduced and $0<x<1$.

The three chart coordinates are $t=x,1-x,1/x$. Their frames are, respectively, $\omega_x,-\omega_x,x\omega_x$. At finite primes the ultrametric inequality gives $\max(1,|1-x|_p)=\max(1,|x|_p)$, so in each chart

```math
\|\omega_t\|_p=\min(1,|t|_p^{-1}).
```

At infinity, for this positive rational locus, $x,1-x$ lie between 0 and 1, so the first two frames both have norm 1 and the third has norm $x=1/t$. Thus the same expression holds on this locus. No claim is made that the sup metric is invariant under every permutation of the punctures on the entire complex projective line. Any other fixed continuous positive metric on this line over the compact complex projective line differs from this one by a bounded log factor, so AP2b is unchanged up to a constant.

### Actual local analytic deformations and functional norms

For $t$ equal to any of these three rational values, put $u=1-t\ne0$. At an odd prime write the canonical decomposition $`u=p^k\zeta\langle u\rangle`$ with $\zeta^{p-1}=1$, $\langle u\rangle\in1+p\mathbb Z_p$. At 2 use $\zeta\in\{1,-1\}$ and $\langle u\rangle\in1+4\mathbb Z_2$. The Iwasawa logarithm used here is

```math
\log_p u=\log(\langle u\rangle),
\quad
\log_p p=0,\quad\log_p\zeta=0.
```

Here the last log is the convergent principal-unit power series. Fix the valuation and root-of-unity factor. For $s$ in a p-adic neighborhood of 1 set

```math
t(s)=1-p^k\zeta\exp(s\log_p u).
```

This is analytic, has $t(1)=t$, and $t'(1)=-u\log_p u$. At infinity take the analytic germ $`t(s)=1-\exp(s\operatorname{Log}u)`$, with $\operatorname{Log}u=\log|u|$ for positive real $u$, and $\log|u|+i\pi$ for negative real $u$. Its derivative is the analogous complex expression. Near $s=1$ the germs avoid the punctures by continuity.

Define the local linear functionals $`\Phi_{p,t}:L_x\otimes\mathbb Q_p\to\mathbb Q_p`$ and $`\Phi_{\infty,t}:L_x\otimes\mathbb C\to\mathbb C`$ by

```math
\Phi_{p,t}(\omega_t)=-\frac{\log_p(1-t)}{p\,t},\qquad
\Phi_{\infty,t}(\omega_t)=-\frac{\operatorname{Log}(1-t)}{t}.
```

They are obtained from the logarithmic tangent velocity of the displayed flows; the factor $1/p$ at the finite place is a **chosen local normalization**. It is not a globally justified Tate twist or an arithmetic connection. The target scalar line has its ordinary metric. At infinity this map is complex-linear; for the negative argument the chosen branch need not be real. We use its absolute value, not a purported real comparison.

Let $`\log^+s=\max(0,\log s)`$ for $s>0$ and $\log^+0=0$.

**Theorem AP2a (exact finite budget).** For odd $p$, the norm of the channel with $v_p(t)>0$ is exactly $p$; all other channels have norm at most 1. At $p=2$, the corresponding norm equals 2 when $v_2(t)\ge2$, and every channel with valuation less than 2 has norm at most 1. Hence

```math
\boxed{\sum_p\log^+\max_{t=x,1-x,1/x}\|\Phi_{p,t}\|_p
=\log R-\mathbf 1_{v_2(abc)=1}\log2.}
```

**Proof.** By the model norm formula, for any nonzero value of the logarithm the exponent of $p$ in the operator norm is

```math
\log_p^{\mathrm{real}}\|\Phi_{p,t}\|_p
=1+\max(0,v_p(t))-v_p(\log_p(1-t)).
```

Here $\log_p^{\mathrm{real}}$ is the real logarithm to base $p$, not the p-adic logarithm; a zero value gives a zero map.

The logarithm of any rational p-adic unit after removing the valuation and torsion factors belongs to $p\mathbb Z_p$ for odd $p$ and to $4\mathbb Z_2$ for $p=2$. If $p$ is odd and $v_p(t)>0$, the first term of $-\sum_{j\ge1}t^j/j$ has strictly smallest valuation: for $j\ge2$, $(j-1)v_p(t)>v_p(j)$. Thus $v_p(\log_p(1-t))=v_p(t)$. At $p=2$ the identical argument holds when $v_2(t)\ge2$. When $v_2(t)=1$, the Iwasawa logarithm is in $4\mathbb Z_2$ so the exponent is at most 0. For nonpositive $v_p(t)$ the general integrality bound makes the exponent at most 0 (at most $-1$ for 2). These include the cases in which the map is zero.

Since $a,b,c$ are pairwise coprime, $v_p(x)>0$ exactly for $p\mid a$, $v_p(1-x)>0$ exactly for $p\mid b$, and $v_p(1/x)>0$ exactly for $p\mid c$. A prime divides at most one member. All three are nonzero and one is even. Summing the exponents just proved gives the stated formula. QED.

For each individual channel the finite positive cost is at most $\log\mathrm{rad}(a)$, $\log\mathrm{rad}(b)$ or $\log\mathrm{rad}(c)$, respectively, with the same dyadic rule if that integer is even.

**Theorem AP2b (uniform Archimedean budget).**

```math
\max_{t=x,1-x,1/x}\|\Phi_{\infty,t}\|
\le 2+2\log c+\pi.
```

Consequently the positive part of the log of the maximum norm is $O(\log(2+h))$ with an absolute constant.

**Proof.** For $t=x$ or $1-x$ the norm is $-\log(1-t)/t$. If $t\le1/2$, integrate $1/(1-u)$ from 0 to $t$ to bound the ratio by 2. If $t\ge1/2$, then $1-t\ge1/c$ and the ratio is at most $2\log c$. For $t=1/x>1$, the $t^{-1}$ in the functional cancels the cotangent norm $1/t$; the norm is $|\operatorname{Log}(-b/a)|\le|\log(b/a)|+\pi\le\log c+\pi$. This proves the claimed bound. QED.

The two cost estimates are local arithmetic facts. The triple of local maps at each place is *not* shown to come from a global rational or motivic map with those norm bounds. In particular nonvanishing at all places is not asserted: a p-adic logarithm may vanish. These local maps are not asserted to form an adelic morphism with standard integral lattices outside finitely many places: vanishing or divisibility at good primes can give additional negative log norms, and the normalization is chosen separately at each prime. This is compatible with the earlier [Cartier primitive obstruction](../../manuscript/38-cartier-primitive-obstruction.md); we have not produced a single globally A-analytic formal logarithm.

### Audit clarification: actual channel compatibility

In the common frame $\omega_x$, let $A_v,B_v,C_v$ be the values of the three channels in the order $x,1-x,1/x$. At a finite prime their definitions give
$A_p=-\frac{\log_p(1-x)}{px},\qquad B_p=\frac{\log_p x}{p(1-x)},\qquad
C_p=x A_p+(1-x)B_p.$
The last identity uses $\log_p(-1)=0$. At infinity with the specified complex logarithm on the negative real argument,
$C_\infty=x A_\infty+(1-x)B_\infty-i\pi.$
Thus these channels are not three independent period coordinates, nor three coordinate expressions of one tangent vector. The complex channel also cannot literally be the scalar extension of a real rational functional with ordinary real realization; incorporating its branch and conjugation data is a separate issue. The inequalities in AP2 are unaffected. For $(a,b,c)=(1,1,2)$ all three channels vanish at $p=2$, so an exact nonzero rational comparison cannot even match the entire local family in that example. The comparison problem is about norm control in a new geometry, not identifying these raw values by ordinary rational descent.

## AP3. Scalar and split globalization obstructions

For an actual nonzero rational functional $\varphi:L_x\to\mathbb Q$ with the metrics above, the product formula gives

```math
\sum_v\log\|\varphi\|_v=\widehat{\deg} L_x=h.
```

In fact if $\varphi(\omega_x)=\alpha\in\mathbb Q^\times$ then $\|\varphi\|_v=|\alpha|_v/\|\omega_x\|_v$. In particular $h\le\sum_v\log^+\|\varphi\|_v$.

**Proposition AP3a (a channel cannot globalize with its local budget).** There does not exist for every primitive positive triple a nonzero rational $\varphi_x$ whose total positive finite-place cost is at most $\log\mathrm{rad}(a)+O(1)$ and whose Archimedean logarithmic cost is $O(\log(2+h))$, with constants uniform over the triples. The analogous obstruction holds for the $1-x$ channel.

**Proof.** The degree identity would imply $\log c\le\log\mathrm{rad}(a)+O(\log(2+\log c))$. Take $a=1$, $b=c-1$ and let $c\to\infty$; this is impossible. Interchanging $a,b$ proves the second assertion. QED.

The analogous assertion for the $1/x$ channel follows by taking $a=1$, $c=2^k$, $b=2^k-1$ and using its individual finite budget at most $\log\operatorname{rad}(c)=\log2$. Thus none of the three individual uniform globalization requirements can hold. A zero rational projection cannot recover a nonzero local Archimedean channel.

**Proposition AP3b (split ambient maps do not help).** Give $\mathbb Q^n$ its standard maximum norms, with $n\ge1$. Then

```math
\inf_{0\ne F:L_x\to\mathbb Q^n}\sum_v\log\|F\|_v=h.
```

The same holds if the infinite norm is Euclidean instead of maximum.

**Proof.** Write $`F(\omega_x)=(\alpha_1,\ldots,\alpha_n)\ne0`$. Select one nonzero coordinate $\alpha_i$. The sum of log operator norms is $h+\sum_v\log\max_j|\alpha_j|_v\ge h+\sum_v\log|\alpha_i|_v=h$; the Euclidean infinite norm only enlarges the left side. Equality holds for the map with coordinates $(1,0,\ldots,0)$ in the frame. QED.

Thus even a global map with the **joint maximum** local bounds in AP2, without individually globalized projections, would immediately imply

```math
h\le\log R+O(\log(2+h)).
```

**Audit correction (AP3c: the exact joint budget is impossible).** This asserted consequence is not merely stronger than ordinary abc: it is false. Curtis Bright's published lower-bound theorem, *A new lower bound in the abc conjecture*, Canad. Math. Bull. 67 (2024), 369–378, [DOI](https://doi.org/10.4153/S0008439523000784), proves that infinitely many primitive positive triples satisfy
$h-\log R>6.563\,\frac{\sqrt h}{\log h}.$
The ratio of this lower bound to $\log(2+h)$ tends to infinity. Therefore no family of nonzero rational comparisons into the fixed split targets of AP3b can satisfy the joint AP2 budgets uniformly. More generally, any proposed degree identity that would give $h\le\log R+O(\log(2+h))$ is incompatible with these examples, regardless of its categorical formulation. The local estimates remain true. A viable coupled comparison must introduce additional arithmetic-dependent losses, without building the unknown deficit into its metric, and aim for $\epsilon h+C_\epsilon$ overhead for each $\epsilon>0$. This is consistent with the known lower bounds and is the target of AP4b. AP3c does not disprove such an epsilon-dependent comparison or all nonsplit geometries. See [TN2](../../manuscript/34-trace-norm-obstruction.md) for the trace-linear obstruction and [AUDIT.md](AUDIT.md) for the audit scope.

## Finite exact verification

The companion [Python script](check_local_periods.py) determines the valuations of the rational p-adic logarithms without approximating logarithms. Remove the valuation factor from $u$, obtaining a rational p-adic unit $z$. At odd primes, $z^{p-1}\in1+p\mathbb Z_p$, so $v_p(\log_p u)=v_p(z^{p-1}-1)$ unless the logarithm is zero. At 2, $z^2\in1+8\mathbb Z_2$ and $v_2(\log_2 u)=v_2(z^2-1)-1$. Exact equality of the rational powers to 1 detects the zero-log cases. The script tests the norm exponent, both dyadic depths and the rational j-height bounds of AP4. See the [checkpoint](../../checkpoints/F0-5c-C01-additive-periods.md) for the executed range and output. Proofs above do not rely on these finite tests.
