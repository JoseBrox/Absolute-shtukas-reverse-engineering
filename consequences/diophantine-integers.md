# Explicit Diophantine definition of the integers over the rationals

**Status:** conditional height improvement and a concrete outer polynomial template, not a compiled full defining polynomial or an independent proof of the published construction. Track A4.

We use Bhargava–Burungale, [arXiv:2611.16130v2](https://arxiv.org/html/2611.16130v2), 19 November 2026. Version 1 uses different parameters and should not be mixed with version 2. Our new input is the intended superelliptic assertion of EffectiveMordellSharp (Arithmetic.CurveHeights.Superelliptic), independent of abc.

## A4.1. Explicit replacement for Proposition 3.1

Assume the stated superelliptic estimate: for $y^N=f(x)$ over a degree-$d$ number field $K$, squarefree $f$ of degree $m$ satisfying the specified superelliptic condition,

```math
h(x)\le(15(m+1)d)^{2\cdot10^8d}(1+h_U(f)+\log|\mathop{\mathrm{Disc}}K|)
 +(15(m+1)d)^{4\cdot10^{15}d},
```

where $`h_U(f)`$ sums absolute logarithmic heights of nonzero coefficients. For $N=2,m=6$ its condition holds with the auxiliary integer 3.

Set

```math
G(X)=(X^2-1)(X^2-9)(X^2-25)=X^6-35X^4+259X^2-225.
```

For rational $x$ with $G(x)\ne0$, let $M(x)$ be the product of primes $`p>25`$ at which $G(x)$ has positive odd valuation. Write $G(x)=D r^2$ with $D$ a signed squarefree integer, $r\in\mathbb Q^\times$. If $`v_p(x)<0`$, the monic sextic gives $`v_p(G(x))=6v_p(x)`$, since the leading term has strictly smallest valuation. Therefore the valuation is even, and $|D|$ divides $`P_{25}M(x)`$ with

```math
P_{25}=223092870=\prod_{p\le25}p.
```

For $K=\mathbb Q(\sqrt D)$, its degree is at most 2 and its discriminant satisfies $`|\mathop{\mathrm{Disc}}K|\le4P_{25}M(x)`$, including the trivial field. Over $K$, $(x,\sqrt{G(x)})$ lies on the fixed squarefree sextic curve. The height bound applies with the correct absolute normalization.

Define exact integers in power form:

```math
A=210^{400000000},\quad B=210^{8000000000000000},\quad H=40A+B.
```

The coefficient height is $\log(35\cdot259\cdot225)=\log(2039625)$, and $`1+\log(2039625)+\log(4P_{25})<37`$. Monotonicity in $d\le2$ yields

```math
h(x)\le37A+B+A\log M(x)\le H M(x)^{24}.
```

The final inequality follows from $\log M\le M-1$ for $M\ge1$. This recovers the required estimate with a specified $H$, and actually gives logarithmic rather than power dependence on $M$. The enormous coefficient means that this is an effectivity result, not a practical numerical algorithm.

For Theorem A choose

```math
C_0=2^{2H+10}.
```

Then $`\log C_0>H+\log16`$. In the proof, a candidate rational $q$ of denominator $n$ obeys $M(16q+8)\mid \mathop{\mathrm{Num}}(u)$ and $\log(n/16)\le H\mathop{\mathrm{Num}}(u)^{24}$. An interval of length below $`C_0^{-\mathop{\mathrm{Num}}(u)^{24}}`$ containing both $q$ and an integer therefore forces equality. The original paper supplies the other parts of this implication and the existence argument.

## A4.2. Selecting the squaring parameter

Use the version-2 elliptic curve over $F=\mathbb Q(\sqrt{13})$, $`d_0=(1+\sqrt{13})/2`$, $`E:y^2=x^3-d_0^2x`$, and its cyclic group $`\Gamma=2E(F)=\mathbb ZP_0`$ as in the paper. Write $`P_j=n_jP_0`$ and $`\Delta=n_1^2-n_2`$. For the five shifts in Lemma 5.5 the local test in Lemma 5.4 implies $M(s+\beta)^{24}\mid\Delta$. If $\Delta\ne0$, the preceding bound gives $h(s+\beta)\le H|\Delta|$.

Write $`x(m_0P_j)=x_{j,0}+x_{j,1}\sqrt{13}`$, with zero coordinates for the identity. Subtraction of the shift $\beta=0$ gives $`h(x_{j,i})\le2H|\Delta|+\log2`$. Consequently

```math
h(x(m_0P_j))\le4H|\Delta|+3\log2+\tfrac12\log13.
```

Let $c\ge0$ be a certified uniform bound for $|h(x(R))-2\widehat h(R)|$, and let $`h_0>0`$ be a certified lower bound for $`\widehat h(P_0)`$. For $`N_0=n_1^2+n_2^2\ge1`$, use $`|\Delta|\le N_0`$ and sum the two height inequalities to obtain

```math
2m_0^2 h_0 N_0\le 8H N_0+6\log2+\log13+2c.
```

Thus any positive integer satisfying $`2m_0^2h_0>8H+8+2c`$ suffices for Lemma 5.5. This reduces the remaining choice to ordinary certified elliptic height computations. For example, an explicit resultant/Bezout height bound for the degree-four duplication morphism on $\mathbb P^1$ yields a uniform $c$ by telescoping. Canonical heights of a specified non-torsion generator can be certified by repeated doubling with the corresponding error bound. Neither a generator certificate nor these height constants have yet been computed here.

## A4.3. Explicit outer quartic compiler

Let $`T_{C_0}(u,a,b)`$ be the interval predicate of the paper. Suppose a finite system of rational quadratic equations $`Q_\ell(u,a,b,\mathbf v)=0`$ defines it, with $r$ auxiliary variables $\mathbf v$. The following is an explicit outer template implementing Remark 6.1.

Use nine intermediate variables $`U,V,g,c_1,\sigma_1,\sigma_2,\tau_1,\tau_2,\tau`$, three variables $`s_0,t_0,z_0`$, and four variables $`w_1,\ldots,w_4`$. Impose the eleven quadratic residuals

```math
\begin{aligned}
E_1&=U-(16q+8)^2,\\
E_2&=V-(U-1)(U-9),\\
E_3&=g-V(U-25),\\
E_4&=c_1 g-u^2,\\
E_5&=\sigma_1-s_0^2,\quad E_6=\sigma_2-t_0^2,\\
E_7&=\tau_1-\sigma_1^2+c_1^2,\quad E_8=\tau_2-\sigma_2^2+c_1^2,\\
E_9&=\tau-\tau_1\tau_2,\\
E_{10}&=(1-c_1)\tau-z_0^2,\\
E_{11}&=(q-a)(b-q)-\sum_{j=1}^4 w_j^2.
\end{aligned}
```

Since the interval predicate has $`u>0`$ and $a\le b$, $`E_4=0`$ implies $g\ne0$, and $`E_{11}=0`$ is equivalent to $a\le q\le b$ by the four-square theorem over $\mathbb Q$. Under $`c_1=u^2/g`$, the substitution $`(s_0,t_0,z_0)=(us,ut,u^4z/g^2)`$ identifies $`E_5=\cdots=E_{10}=0`$ with the equation in Theorem A; its inverse exists because $u,g\ne0$.

Thus after clearing rational coefficient denominators in the $`Q_\ell`$, the polynomial

```math
P=\sum_{\ell}Q_\ell^2+\sum_{i=1}^{11}E_i^2
```

is an integer polynomial of total degree at most four, with $r+19$ auxiliary variables besides $q$, and projects to the integers provided the input predicate and the theorem's other hypotheses hold. The eleven residuals above are fully specified. The system $`Q_\ell`$ is not yet compiled, so this is not the final requested polynomial.

## A4.4. Remaining tasks

1. Certify the elliptic generator and canonical-height comparison constants, fixing $`m_0`$.
2. Compile the local predicates, field-coordinate operations, elliptic group operations, nonvanishing conditions and a constructive DPRM representation of the recursive interval relation; obtain the actual $`Q_\ell`$ and its variable count.
3. Produce the coefficient list or a compact straight-line arithmetic description with exact expansion rules. Test both membership and witness evaluation on explicit integers and nonintegers.
4. Distinguish finding a witness for an integer (enumeration terminates once a correct explicit polynomial exists) from deciding arbitrary rational polynomial solvability. Seek constructive witnesses from the proof; no polynomial-time bound is implied by these arguments.

The announced effective height result makes a particular constant explicit but does not replace the other inputs of the paper, including the elliptic local tests and existence of suitable prime progressions. A practical witness generator and full quadratic presentation remain open here.
