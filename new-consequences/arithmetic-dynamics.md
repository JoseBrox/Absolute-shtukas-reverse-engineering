# NC7 and NC12. Arithmetic dynamics

**Status:** conditional deductions via published theorems. Neither the dynamical boundedness nor primitive-divisor statements below is explicitly asserted in the release. The reduction from Vojta to generalized abc is supplied in detail. Looper's theorem and Gratton–Nguyen–Tucker's theorem are cited rather than reproved.

## NC7. Polynomial uniform boundedness and dynamical Lang

**Importance:** 9/10.

Fix a number field $K$ and an integer $d\ge2$. If the announced VojtaBothDegrees assertion holds in its intended usual geometric sense, then there are constants $B(d,K)$ and $`\kappa(d,K)>0`$ with the following properties simultaneously for every polynomial $`f\in K[z]`$ of degree $d$:

- At most $B(d,K)$ points of $K$ are preperiodic under iteration of $f$ (on $\mathbb P^1(K)$ add the point at infinity).
- Every wandering point $P\in K$ has
  ```math
  \widehat h_f(P)\ge\kappa(d,K)\max\{1,h_{\mathrm{crit}}(f)\}.
  ```

Here $`\widehat h_f(P)=\lim_{j\to\infty}d^{-j}h(f^{\circ j}(P))`$ is the canonical dynamical height, and $`h_{\mathrm{crit}}(f)`$ is Looper's critical height (the sum of local maximal critical escape rates, with the local-degree weights). Both assertions are uniform in the coefficients of $f$; the constants can depend on the field. The latter bound is the dynamical Lang assertion for these polynomial maps, in the critical-height formulation.

### Step 1: the generalized abc hypothesis

Let $n\ge3$. In $`\mathbb P_K^{n-1}`$ take the smooth linear hyperplane

```math
H:Z_1+\cdots+Z_n=0,\qquad H\simeq\mathbb P_K^{n-2},
```

and let $`D=\sum_{i=1}^n D_i`$, where $`D_i`$ is the coordinate divisor $`Z_i=0`$ on $H$. This is a reduced simple-normal-crossings divisor. To check this, any subset of at most $n-2$ coordinate forms is linearly independent modulo the defining equation of $H$, as at least two coordinates remain outside the subset. Their intersections thus have the expected codimension in $H$. Intersecting $n-1$ coordinate hyperplanes with $H$ would force all coordinates zero, which is not a projective point. These observations imply the SNC condition, including in dimension one.

Write $L$ for the hyperplane class on $H$. The canonical class is $`K_H=-(n-1)L`$ and $D=nL$, so $`K_H+D=L`$. In the bounded-degree part of VojtaBothDegrees choose base field and point field both $K$, degree bound $r=1$, and big divisor class $A=L$. Choose an actual representative of the canonical class and compatible Weil heights; the sums of heights for linearly equivalent divisors differ by a bounded amount. The log root discriminant is a constant for this fixed field. Take $S$ to include the infinite places. The inequality outside a proper Zariski closed subset becomes

```math
h(P)\le N_D^{(1)}(P)+\epsilon h(P)+C,
```

where all heights are absolute, i.e. divided by $`[K:\mathbb Q]`$.

For clarity, at a finite prime $\mathfrak p$ of $K$ write $`P=[z_1:\cdots:z_n]`$ with every coordinate nonzero outside $D$. A choice of the usual local hyperplane height of $`D_i`$ is

```math
(v_{\mathfrak p}(z_i)-\min_j v_{\mathfrak p}(z_j))\log N\mathfrak p.
```

The sum for $D$ is a nonnegative integer multiple of $\log N\mathfrak p$. Its truncation at $\log N\mathfrak p$ is precisely $\log N\mathfrak p$ if at least two valuations differ, and zero otherwise. This local calculation is independent of the projective representative. Thus

```math
N_D^{(1)}(P)=\frac{1}{[K:\mathbb Q]}\sum_{\mathfrak p:\,\exists i,j,\ v_{\mathfrak p}(z_i)\ne v_{\mathfrak p}(z_j)}\log N\mathfrak p.
```

This is the projective radical in the generalized abc conjecture. The discriminant, any bounded metric differences, and the normalization (if using heights multiplied by the field degree) are absorbed into the constant. For a prescribed $`\delta>0`$, set $\epsilon=\delta/(1+\delta)$ and rearrange to obtain

```math
h(P)\le (1+\delta)\mathop{\mathrm{rad}}(P)+C',
```

outside a proper closed subset of $H$. This is exactly the generalized abc/abcd hypothesis for each $n$ used by Looper, with the radical interpreted in the same normalization as the height. The exceptional set need not be just the partial-sum hyperplanes, and no such restriction is needed in this application.

### Step 2: apply Looper

Nicole R. Looper, [*The Uniform Boundedness and Dynamical Lang Conjectures for polynomials*](https://arxiv.org/abs/2105.05240), Conjecture 2.1 and Theorems 1.2–1.3, establishes the two assertions from this generalized abc conjecture. Step 1 supplies that hypothesis for $K$. Its degree quantifiers match: the number of variables in generalized abc can depend on $d$ and $K$, whereas VojtaBothDegrees permits each finite $n$. The degree-$d$ polynomial is then arbitrary. Looper's canonical height vanishes exactly on preperiodic points over a number field: the implication from zero height follows by the bounded difference with the Weil height, the scaling identity under $f$, and Northcott's theorem; the converse follows from boundedness of the heights in a finite orbit. This identifies the nonzero-height case of Theorem 1.3 with the wandering case stated above.

**Scope:** fixed $K$, arbitrary polynomials of fixed degree. This is not the full Morton–Silverman conjecture for all rational maps or for arbitrary endomorphisms of projective space, nor does the fixed-field result automatically give a bound uniform over number fields of bounded degree. We have not extracted effective numerical values of Looper's constants from the explicit Vojta assertion.

## NC12. Primitive divisors in polynomial orbits

**Importance:** 8/10.

Let $K$ be a number field, $`f\in K[z]`$ of degree at least 2, and $\alpha\in K$ wandering. Suppose $f^{\circ n}(\alpha)\ne0$ for every $n\ge1$ and that zero has infinite backward orbit under $f$ (the nonexceptional condition). Assume abc over $K$, supplied by AbcInequalityFields for the fixed degree and field discriminant (or by the $n=3$ case of Step 1, whose proper exceptional subset is finite and can be absorbed into the constant outside the boundary).

Then for all sufficiently large $n$ there exists a finite prime $\mathfrak p$ of $K$ such that

```math
v_{\mathfrak p}(f^{\circ n}(\alpha))>0,\qquad
v_{\mathfrak p}(f^{\circ m}(\alpha))\le0\quad(1\le m<n).
```

Moreover, if there are infinitely many distinct unramified backward iterates of zero (zero is not dynamically ramified, in the sense of the cited theorem), then $\mathfrak p$ can be chosen with $`v_{\mathfrak p}(f^{\circ n}(\alpha))=1`$.

**Deduction.** Use Gratton, Nguyen and Tucker, [*ABC implies primitive prime divisors in arithmetic dynamics*](https://arxiv.org/abs/1208.2989), Theorems 1.1 and 1.2 ([journal DOI](https://doi.org/10.1112/blms/bdt049)). Their input is number-field abc; the nonexceptional condition above avoids monomial/exceptional cases. The orbit here is finite-valued and nonzero after the starting point because $f$ is a polynomial and the explicit nonzero assumption is imposed. Wandering is their height-positivity condition by the Northcott argument just given. For the second assertion, an unramified backward iterate is a point $\beta$ with $f^{\circ j}(\beta)=0$ and local degree one for the map $f^{\circ j}$ at $\beta$; equivalently the polynomial $f^{\circ j}(z)$ has a simple zero there. Infinitely many such points is the additional hypothesis of their squarefree-primitive-divisor theorem. Apply that theorem. The valuations above are the precise interpretation of prime divisibility for these possibly nonintegral orbit elements.

The cited proofs supply the hard step, bounding contributions of old primes versus the radical of a growing orbit term. This note does not obtain a computable threshold $n$ or general arboreal Galois-index bounds. The stronger extra hypothesis for valuation one cannot be dropped.
