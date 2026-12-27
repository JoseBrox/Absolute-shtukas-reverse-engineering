# Polynomial first-order addition and its ambient height cost

This scoped AP1 extract is credited to the C research contribution in [PR #9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/9), [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/60e3871f4672cdc74dfb9677a310105dda2a0f1b/research/additive-period-geometry/01-local-periods.md). It adopts the elementary polynomial obstruction only, not the draft’s period globalization or the later additive-geometry route.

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

### Uniform leading profile

If \(p_m\) is the highest coefficient of \(P\), the displayed geometric sum also gives, uniformly for \(1\le a<c\),
\[
 c^{1-m}\frac{x'_0}{x(1-x)}
 =-p_m\sum_{j=0}^{m-2}(a/c)^j+O_P(c^{-1}).
\]
Thus taking \(a/c\) to an endpoint or a specified real shape does not remove this first-order cost. The profile only concerns ordinary division and a *fixed* polynomial law over the dual numbers.
