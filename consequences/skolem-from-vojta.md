# AI3–AI4 — Two routes to effective Skolem

We give two routes from effective Diophantine inequalities to the same algorithmic result: for a linear recurrence of arbitrary order, one can compute every zero, including the finite exceptional indices and the arithmetic progressions of zeros. Both proofs handle repeated and zero characteristic roots.

| Route | Input | Main idea |
| --- | --- | --- |
| **AI3** | Effective truncated Vojta | Logarithmic geometry of tori; induction on dimension |
| **AI4** | Effective Subspace with bounded-height exceptional relations | Northcott enumeration; induction on the number of terms |

Neither argument uses the arithmetic Jacobian theorem. The key observation is common to both: powers of algebraic numbers have height growing linearly in the exponent, while polynomial factors introduce only logarithmic height and reduced prime-support costs.

**Contents:** [Vojta input](#1-exact-effective-input-for-ai3) · [AI3: geometric escape theorem](#2-ai3a--effective-escape-from-every-proper-algebraic-locus-along-a-power-orbit-with-a-slow-coordinate) · [The Skolem algorithm](#3-ai3b--general-skolem-and-effective-full-zero-set) · [AI4: the shorter Subspace proof](#4-ai4--separate-shorter-deduction-from-the-announced-effectivesubspace)

## 1. Exact effective input for AI3

We use the following form of **effective truncated Vojta (EV)**. Let $`F`$ be a number field, $`X`$ a smooth projective geometrically integral variety over $`F`$, $`D`$ a reduced geometrically normal crossings divisor, and $`A`$ an ample line bundle.

Given these data, finite height presentations, a proper model with its boundary contact scheme, a finite set $`S`$ of excluded places and a positive rational $`\epsilon`$, EV computes a proper closed subset $`Z\subsetneq X`$ containing $`D`$, and a constant $`C`$. For every $`F`$-rational point outside $`Z`$,

```math
h_{K_X+D}(x)\le \delta_F+N_S^{(1)}(D,x)+\epsilon h_A(x)+C.
```

Here all heights are absolute logarithmic heights, and

```math
\delta_F=\frac{\log|\mathrm{Disc}(F)|}{[F:\mathbb{Q}]}.
```

The truncated count $`N_S^{(1)}`$ counts each nonexcluded prime of contact once, with normalization by the degree of $`F`$.

This is the rational-point case (degree bound one) of [Theorem A of *Vojta's conjecture and strong Bombieri–Lang* (OpenAI, December 11, 2026)](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L224-L292). The computable equations for the exceptional locus are as important here as the constant. We do not need an all-degree inequality or uniformity over changing fields.

## 2. AI3a — Effective escape from every proper algebraic locus along a power orbit with a slow coordinate

**Theorem AI3a.** Let $`K`$ be a number field and let $`\beta_1,\ldots,\beta_r\in K^\times`$ be multiplicatively independent modulo roots of unity. Put

```math
T=\mathbb{G}_m^{r+1},\qquad p(n)=(n,\beta_1^n,\ldots,\beta_r^n).
```

Given a proper closed subvariety $`W\subsetneq T`$, EV yields a computable integer $`B_W\ge 0`$ such that

```math
p(n)\notin W\qquad (n>B_W,\ n\ge 1).
```

Rank zero is allowed. Independence means that the product $`\prod_i\beta_i^{b_i}`$ is not a root of unity for any nonzero vector $`b\in\mathbb{Z}^r`$.

In particular, the theorem gives an effective bound on the positive integer zeros of any nonzero Laurent polynomial evaluated at $`p(n)`$.

**Proof strategy.** Induct on the dimension of $`W`$. Remove the connected stabilizer, use logarithmic general type on the quotient, apply Vojta, and recurse on the exceptional locus. The base case is a finite set of points.

At each node, decompose the locus into geometrically irreducible components over a computable finite extension of $`K`$. Work over a fixed number field $`F`$ containing the coefficients and the orbit bases, and take the maximum of the component bounds. Assign the empty locus bound zero. We may therefore assume that $`W`$ is geometrically integral and nonempty.

### 2.1. Remove its connected stabilizer

Let $`H`$ be the identity component of the translation stabilizer of $`W`$ in $`T`$. Take the quotient of split tori

```math
q:T\longrightarrow T'=T/H.
```

Write $`Y=q(W)`$. Since every fiber meeting $`W`$ is contained in $`W`$, a splitting of the quotient identifies $`W`$ with $`H\times Y`$. The variety $`Y`$ is proper in $`T'`$ and has finite stabilizer: a positive-dimensional connected stabilizer would lift to a larger connected subgroup stabilizing $`W`$.

**Computing the quotient.** In Laurent coordinates, introduce translation parameters $`t`$ and reduce the translated ideal generators $`f(tz)`$ modulo a Gröbner basis of the ideal of $`W`$. Their vanishing gives finitely many equations for the stabilizer: containment of a translate in the irreducible variety $`W`$ is equality. Compute its identity component by geometric component decomposition.

The annihilator lattice of $`H`$ is saturated. Enumerate characters $`\chi`$ for which $`\chi-1`$ lies in its ideal until independent characters of rank $`\dim T-\dim H`$ are found; saturation by Smith normal form gives the full lattice. Extend a basis to split the quotient. Elimination computes $`Y`$ and inverse images of its subvarieties. All these operations use finite polynomial data over number fields.

**Height of the quotient orbit.** Choose a basis of the annihilator lattice with rows $`(a_j,b_j)\in\mathbb{Z}\oplus\mathbb{Z}^r`$, for $`1\le j\le l`$, where $`l=\dim T'>0`$. The monomial quotient coordinates satisfy

```math
q_j(p(n))=n^{a_j}\gamma_j^n,
\qquad \gamma_j=\prod_{i=1}^{r}\beta_i^{b_{ji}}.
```

If $`b_j\ne 0`$, the height inequalities give

```math
h(q_j(p(n)))\ge n h(\gamma_j)-|a_j|\log n.\qquad (1)
```

By Kronecker's theorem, $`h(\gamma_j)>0`$. Certified approximation to the algebraic-number height computes a positive rational lower bound. If $`b_j=0`$, then $`a_j\ne 0`$, and the quotient coordinate has height $`|a_j|\log n`$.

**Zero-dimensional quotient.** If $`Y`$ is finite, compute a common upper bound for the heights of its points in one quotient coordinate. Either (1) or the logarithmic height formula bounds $`n`$ effectively. This includes all translates of subtori and the case $`r=0`$.

Otherwise $`\dim Y>0`$. As $`Y`$ is proper in $`T'`$, we have $`l\ge 2`$. The characters with $`b=0`$ form a lattice of rank at most one, so some quotient coordinate $`j`$ has $`b_j\ne 0`$. Fix it for the next steps.

### 2.2. The correct log compactification and truncated boundary

Embed $`T'`$ in $`(\mathbb{P}^1)^l`$ with reduced toric boundary $`D_{\mathrm{tor}}`$, consisting of the coordinate zeros and infinities. Take a smooth projective resolution of the closure of $`Y`$,

```math
f:X\longrightarrow \overline{Y}\subset (\mathbb{P}^1)^l,
```

such that the reduced inverse image

```math
D=(f^{-1}(D_{\mathrm{tor}}))_{\mathrm{red}}
```

has geometric normal crossings. Choose a dense open subset $`U\subset Y`$ over which $`f`$ is an isomorphism. These data are obtainable by characteristic-zero resolution and principalization algorithms, or by enumerating finite projective presentations with birational and normal-crossings certificates and checking them algebraically.

**Why the log canonical bundle is big.** The relevant result is Abramovich's [*Subvarieties of semiabelian varieties*, Theorem 3 and §2.1.4](https://www.numdam.org/item/CM_1994__90_1_37_0/) (Compositio Math. 90 (1994), 37–52, especially pp. 45–47).

His absolutely logarithmic pluricanonical forms are regular at divisorial valuations centered over $`Y`$ and logarithmic over its complement. They are thus sections of powers of the log canonical bundle $`L=\mathcal{O}_X(K_X+D)`$: check the prime divisors on the smooth resolution with the specified boundary. Since $`Y`$ has finite stabilizer, the theorem gives Kodaira dimension $`\dim Y`$, so $`L`$ is big.

The boundary convention is essential: exceptional divisors over singular points of $`Y`$ **inside the torus are not included in** $`D`$. They are not toric boundary contacts. No claim about finiteness of the first-order logarithmic Gauss map is required.

**Why the truncated count is small.** Spread the projective morphism and the boundary over $`\mathcal{O}_{F,S}`$, enlarging the computable set $`S`$ to contain the archimedean places, the nonunit places of the bases and the denominators of the presentations. Use the inverse image of the toric boundary as the model contact scheme. Clearing denominators and taking a projective graph provides such a model and morphism.

For an orbit point with $`p(n)\in W`$ and $`q(p(n))\in U`$, denote its unique lift by $`x(n)\in X(F)`$. At every nonexcluded prime not dividing $`n`$, all quotient coordinates are units. Properness supplies the reduction of $`x(n)`$ and compatibility with $`f`$ puts it off the contact scheme. Hence

```math
\begin{aligned}
N_S^{(1)}(D,x(n))
&\le \frac{1}{[F:\mathbb{Q}]}\sum_{\mathfrak{p}\mid n}\log N\mathfrak{p}\\
&\le \log\mathrm{rad}(n)\le \log n.\qquad (2)
\end{aligned}
```

Here $`\mathrm{rad}(n)`$ is the product of the distinct prime divisors of $`n`$. The middle inequality uses the local degree formula: for a rational prime $`p`$, the sum of the residue degrees over $`p`$ is at most $`[F:\mathbb{Q}]`$. Additional model exclusions only reduce the count.

### 2.3. Effective ample-height comparison

We need a computable comparison between the log canonical and ample heights, not merely an unspecified bounded error.

Choose a very ample bundle $`B`$ on $`X`$ and set

```math
A=B\otimes f^*\mathcal{O}(1,\ldots,1).
```

Use all products of the embedding sections of $`B`$ and the pulled-back standard coordinate sections as the height presentation. The Segre height identity gives

```math
h_A(x)=h_B(x)+\sum_i h(f_i(x)).
```

In particular $`h_A(x)\ge h(f_j(x))`$, where $`f_j`$ denotes the selected coordinate projection of $`f`$.

Present $`h_L=h_P-h_Q`$ with $`Q`$ and $`P=L\otimes Q`$ very ample, using generating sections $`q_i`$ and $`p_i`$. These presentations can be computed by twisting by powers of a very ample bundle and searching for embeddings; global sections are computed by exact polynomial and module operations.

By Kodaira's lemma, there is an integer $`m>0`$ and a nonzero section

```math
s\in H^0(X,L^m\otimes A^{-1}).
```

Find them by enumeration. We may require that every section of $`P^m`$ is represented by a homogeneous polynomial of degree $`m`$ in the chosen embedding coordinates for $`P`$. Serre vanishing gives this for all sufficiently large $`m`$. Arbitrarily large multiples of an initial eligible exponent still admit a nonzero section of $`L^m\otimes A^{-1}`$, by taking powers and multiplying by sections of positive powers of $`A`$. Thus the simultaneous search terminates.

For each generator $`a_i`$ of $`A`$ and each ordered product of $`m`$ generators of $`Q`$, express the section $`s a_i q_{j_1}\cdots q_{j_m}`$ of $`P^m`$ as a homogeneous polynomial. This is finite linear algebra.

The polynomial coefficients give local constants $`C_v\ge 1`$, equal to one at almost every finite place. With compatible fiber trivializations, put

```math
M_A(v)=\max_i|a_i(x)|_v,\quad M_Q(v)=\max_j|q_j(x)|_v,
```

and define $`M_P(v)`$ similarly. The polynomial bounds give

```math
|s(x)|_v M_A(v) M_Q(v)^m\le C_v M_P(v)^m.
```

At archimedean places use sums of absolute coefficients, and at finite places their maxima. Off the zero divisor of $`s`$, sum the normalized logarithms. The product formula cancels the nonzero scalar representing $`s(x)`$, and the coefficient bounds compute an upper bound $`C_0`$ for the weighted sum of $`\log C_v`$. We obtain

```math
h_A(x)\le m h_L(x)+C_0.\qquad (3)
```

### 2.4. Use Vojta once and descend the exceptional set

Apply EV to $`(X,D,A)`$ with the height presentations above and $`\epsilon=1/(2m)`$. Let $`Z,C`$ be its output. Outside $`Z\cup V(s)`$, where $`V(s)`$ is the zero locus of the section, (3) and EV imply

```math
h_A(x)\le 2m(\delta_F+N_S^{(1)}(D,x)+C)+2C_0.\qquad (4)
```

For the lifted orbit point, (1), (2) and (4) now give

```math
n h(\gamma_j)\le 2m(\delta_F+C)+2C_0+(2m+|a_j|)\log n.\qquad (5)
```

This is the decisive estimate: the left side grows linearly and the right side only logarithmically.

For an explicit stopping rule, choose a rational $`c>0`$ below $`h(\gamma_j)`$ and rational nonnegative $`A_0,B_0`$ bounding the constant and logarithmic coefficients. Inequality (5) implies $`cn\le A_0+B_0\log n`$. Since $`\log n\le\sqrt{n}`$ for $`n\ge 1`$, no such index exceeds

```math
\max\left(1,\frac{2A_0}{c},\left(\frac{2B_0}{c}\right)^2\right).
```

The same estimate applies to the linear-height zero-dimensional case in §2.1; the purely logarithmic case uses exponentiation of the height bound.

**Exceptional points.** The remaining visits to $`Y`$ lie in

```math
E=(Y\setminus U)\cup(f(Z\cup V(s))\cap Y).
```

This is a computable proper closed subset of $`Y`$. Properness of $`f`$ makes the image closed, and birationality gives $`\dim X=\dim Y`$, so the images of the proper closed subsets $`Z`$ and $`V(s)`$ have smaller dimension than $`Y`$.

The inverse image $`W_{\mathrm{exc}}=q^{-1}(E)`$ is closed in $`W`$ and has strictly smaller dimension, since $`W`$ splits as $`H\times Y`$. Apply the induction hypothesis to its geometric components and take the maximum of all their bounds and the bound in (5).

Every recursive branch decreases dimension, even if degrees and coefficient heights increase. Neither a uniform degree estimate for the exceptional equations nor a height bound on all their rational points is needed. This proves AI3a. ∎

## 3. AI3b — General Skolem and effective full zero set

**Theorem AI3b.** From EV one obtains an algorithm computing the entire zero set of any integer, rational or explicitly represented number-field linear recurrence, as a finite set together with finitely many arithmetic progressions. For integer inputs of order $`N\ge 1`$ with coefficients and initial values of absolute value at most $`M`$, there are total computable functions $`B(N,M)`$ and $`P(N,M)>0`$ bounding the first zero when one exists and giving exact eventual periodicity beyond $`B(N,M)`$.

The following reduction also supplies the starting point for AI4.

### 3.1. Remove the transient and torsion

Compute the characteristic splitting field $`K`$. The zero-root primary component of the companion matrix is nilpotent of index at most $`N`$. The binomial Jordan expansion on the other primary components gives, for $`n\ge N`$,

```math
u_n=\sum_{\alpha\ne 0}F_\alpha(n)\alpha^n,
\qquad F_\alpha\in K[X].
```

All polynomial coefficients are computed by exact linear algebra. Repeated roots are retained in the polynomial factors.

Choose a positive integer $`P`$ divisible by the order of the finite roots-of-unity group of $`K`$. On each residue class $`0\le j<P`$, substitute $`n=N+j+Pm`$, merge equal powers $`\alpha^P`$, and discard identically zero coefficient polynomials. This gives

```math
u_{N+j+Pm}=\sum_i Q_i(m)b_i^m.\qquad (6)
```

An empty sum means that the entire residue class consists of zeros. In a nonempty sum the bases $`b_i`$ are distinct nonzero $`P`$-th powers; their pairwise quotients are not roots of unity.

### 3.2. Encode the sum on a torus

The group $`\Gamma`$ generated by the surviving bases is torsion-free: if a product of the $`P`$-th powers is torsion, the corresponding product before taking $`P`$-th powers is torsion, and its $`P`$-th power is one.

Compute a basis $`\beta_1,\ldots,\beta_r`$ of $`\Gamma`$ from the exact $`S`$-unit group of $`K`$ containing the bases. Use the certified multiplicative-group and Smith-normal-form arithmetic of [NC2](../new-consequences/effective-toric-mordell-lang.md#nc2-effective-mordelllang-for-algebraic-tori-and-exponential-diophantine-equations). This basis is independent modulo roots of unity. Write $`b_i=\beta^{e_i}`$ with distinct exponent vectors $`e_i\in\mathbb{Z}^r`$.

The Laurent polynomial

```math
G(t,z)=\sum_i Q_i(t)z^{e_i}
```

is nonzero, since the monomials in $`z`$ are distinct and the coefficient polynomials are nonzero. Its zero locus is proper in $`\mathbb{G}_m^{r+1}`$.

For $`m\ge 1`$, a zero of (6) is precisely a visit of the orbit $`(m,\beta_1^m,\ldots,\beta_r^m)`$ to $`V(G)`$. AI3a therefore gives a computable cutoff. Rank zero and a polynomial times a single exponential are included.

### 3.3. Return every zero

The complete algorithm is now:

1. Evaluate the initial transient at indices below $`N`$.
2. Record an arithmetic progression for each identically zero residue class in (6).
3. For each nonempty class, compute its AI3a cutoff and test every index up to it, including $`m=0`$.
4. Return the union of the finite list and the recorded progressions.

This uses exact recurrence evaluation, not numerical zero testing. An identically zero recurrence and the order-zero convention (zero sequence) are immediate cases.

For fixed integer bounds $`N,M`$, there are finitely many coefficient and initial-value blocks. Run the algorithm on all of them. Take the maximum of the finite-zero indices and the starts of the zero progressions, together with $`N`$, and the least common multiple of the periods (or one if none). This produces uniform computable stopping and periodicity bounds.

A period depending only on $`N`$ is also possible. The splitting field has degree at most $`N!`$. All its roots of unity have order $`l`$ satisfying $`\varphi(l)\le N!`$; there are effectively finitely many such $`l`$, for instance by $`\varphi(l)\ge\sqrt{l/2}`$.

Thus AI3 computes the full Skolem–Mahler–Lech description, without using that theorem as input. ∎

## 4. AI4 — Separate shorter deduction from the announced EffectiveSubspace

This second proof uses the precise effective Subspace statement from [NC1](../new-consequences/effective-toric-mordell-lang.md#nc1-effective-solution-of-every-s-unit-equation). It avoids the geometric quotient and Vojta entirely.

The input is the local independent-frame product inequality with threshold proportional to

```math
1+\log|\mathrm{Disc}(K)|+\sum_{\mathfrak{p}\in S}\log N\mathfrak{p}+h_{\mathrm{list}}.
```

Here $`h_{\mathrm{list}}`$ is the list height of the forms. Beyond the threshold, the theorem supplies a nonzero exceptional linear relation of bounded projective height depending on the fixed forms and dimension, not on $`S`$ or the point. We use its parameter zero and forms of height zero.

**Theorem AI4.** This Effective Subspace input yields the same zero-set algorithm and uniform computable bounds as AI3b.

**Proof.** Use the exact residue-class decomposition of §3. It remains to bound the zeros of a nonempty exponential polynomial

```math
V(m)=\sum_{i=1}^{s}Q_i(m)b_i^m,
```

where the polynomial coefficients are nonzero and the base quotients are not roots of unity.

### 4.1. Moving coefficients have low cost

Compute and check the finitely many nonnegative integer roots of the $`Q_i`$ separately. For the other indices, standard height inequalities give computable constants $`A,B`$ with

```math
h(Q_i(m))\le A+B\log(m+1).
```

Put $`x_i=Q_i(m)b_i^m`$, and let $`S_m`$ consist of the fixed support primes of the bases and the supports of all the polynomial values. If $`d=[K:\mathbb{Q}]`$, the product formula gives

```math
\frac{1}{d}\sum_{\mathfrak{p}:\,v_{\mathfrak{p}}(a)\ne 0}\log N\mathfrak{p}\le 2h(a)
```

for every nonzero algebraic number $`a`$ in $`K`$. Consequently the unnormalized prime sum in the Subspace threshold satisfies

```math
\sum_{\mathfrak{p}\in S_m}\log N\mathfrak{p}=O(\log(m+1)),
```

with computable constants. Meanwhile, for distinct indices,

```math
\begin{aligned}
h(x_i/x_j)&\ge m h(b_i/b_j)\\
&\quad-h(Q_i(m))-h(Q_j(m)).
\end{aligned}
```

The slope is strictly positive by Kronecker's theorem, with a computable positive rational lower bound. This is the linear-versus-logarithmic height gap.

### 4.2. The exceptional relation shortens the sum

Induct on the number $`s`$ of terms. For $`s=1`$, find the polynomial roots. For $`s=2`$, a zero forces $`x_1/x_2=-1`$; the height gap gives a computable cutoff directly.

For $`s\ge 3`$, consider an actual zero outside the polynomial-root exceptions. Use exactly the local frames of NC1: the forms

```math
X_1,\ldots,X_{s-1},-\sum_{i=1}^{s-1}X_i
```

on the vector $`x=(x_1,\ldots,x_{s-1})`$. At every included place omit the form of maximum absolute value. The remaining forms are independent and their coefficient heights are zero. Outside $`S_m`$ and infinity all terms are units.

By the product formula the normalized product of these forms equals

```math
\exp(-d h(x_1:\cdots:x_s)-(s-1)d h(x))
```

and is at most $`\exp(-sd h(x))`$. This is precisely the required Subspace product inequality with parameter zero. Moreover, $`h(x)\ge h(x_1/x_2)`$ grows at least linearly minus a logarithmic error, while the threshold grows only logarithmically. The preceding height bounds compute an index beyond which the threshold is exceeded.

Every sufficiently large zero therefore produces a shorter relation

```math
\sum_{i=1}^{s-1}c_i Q_i(m)b_i^m=0,
\qquad c\ne 0,\quad h(c)\le C_s,
```

with $`C_s`$ the fixed exceptional-height bound from the assumed statement.

### 4.3. Finite enumeration and descent

By effective Northcott enumeration, there are only finitely many possible projective vectors $`c`$ of that height, and a finite superset can be computed. For each nonzero candidate, discard its zero coefficients and recursively bound the zeros of the new exponential polynomial. It has at most $`s-1`$ terms, nonzero polynomial coefficients and the same pairwise non-torsion property.

Take the maximum of all these recursive cutoffs and the small-index bounds. Every recursion decreases the number of terms, so the procedure terminates. There is no need to compute the sets $`S_m`$ in advance or solve a varying $`S`$-unit equation: only their computable logarithmic cost enters the argument.

The exact finite evaluation of §3 then gives the full zero set. This extends NC1 to moving polynomial coefficients and closes the repeated-root case. ∎

## 5. Boundaries, provenance and follow-up

AI3 derives Skolem from the effective Vojta inequality itself. AI4 is a separate derivation from the announced bounded-height exceptional-relation theorem. Ordinary qualitative Vojta alone is not claimed to give computable cutoffs.

Both routes establish decidability and the full zero-set algorithm, not the particular tower bounds in the announcement. Effective local growth of a nonzero sum and positivity require further arguments. The mathematical reductions above were independently audited on their stated inputs in [CP-S09](../checkpoints/CP-S09-skolem-and-local-growth-audit.md); formal verification and a numerical implementation of the underlying effective solvers remain outstanding. [AI5–AI7](skolem-local-growth-from-vojta.md) give the additional local-growth, positivity and toric coset deductions from EV.

**Related work.** The [Baccetti–Astra Skolem proof, release v1.0.0](https://github.com/fcescob/skolem/tree/31fa2fa0a4895f0bd7d2bbe0518a1d750a43c5fb), authored by GPT-6.3 Astra, piloted and directed by [Francesco Baccetti](https://github.com/fcescob), uses the arithmetic Jacobian estimate behind OpenAI's Vojta proof and also treats local growth and positivity for simple recurrences. Neither its theorem nor its proof machinery is an input to AI3 or AI4. The external proof and its further applications are audited separately in [CP-S09](../checkpoints/CP-S09-skolem-and-local-growth-audit.md), with upstream OpenAI and TauCeti/PaperLib attribution. No independent external Lean replay or priority claim is made here.
