# NC8. Squarefree polynomial values and proliferation of quadratic fields

**Importance:** 9/10. **Status:** established implications of abc from the literature, with application details below. Input: AbcInequalityRationals. The released PolynomialValues concerns upper bounds for the size of sets of polynomial values; it does not assert these square-divisor densities or asymptotic square-class counts.

## A. Squarefree values in one variable

Let $`f\in\mathbb Z[x]`$ be nonconstant and squarefree over $\mathbb Q$. Write

```math
c_p=\#\{x\bmod p^2:f(x)\equiv0\bmod p^2\}.
```

Assume $`c_p<p^2`$ for every prime $p$, equivalently no prime square divides every value. Then

```math
\#\{1\le n\le X:f(n)\text{ squarefree}\}
\sim X\prod_p(1-c_p/p^2)>0\cdot X.
```

Here squarefree allows negative values, and zero is not squarefree.

**Reduction and proof of positivity.** The rational abc statement implies the usual qualitative abc for every real $`\epsilon>0`$: choose an integer parameter $n$ with $1/(n+1)\le\epsilon$ and use the explicit constant from the release. By Granville's squarefree-value theorem, or the one-variable case of Poonen's Theorem 3.2, this supplies the density equal to the displayed Euler product. To isolate the arithmetic content of the application, for a finite set of primes $S$ the Chinese remainder theorem on $`\prod_{p\in S}\mathbb Z/p^2\mathbb Z`$ gives a proportion exactly $`\prod_{p\in S}(1-c_p/p^2)`$ of allowed residue classes. Each residue class in a fixed modulus has frequency tending to the reciprocal of the modulus. The cited abc-dependent theorem controls the loss caused by prime squares outside a growing finite set; this is the crucial step beyond finite sieving.

To see positivity, let $d=\deg f$. Outside the finite set of primes dividing the leading coefficient or the nonzero resultant $\mathop{\mathrm{Res}}(f,f')$, the polynomial modulo $p$ has at most $d$ roots and all are simple. Hensel's lemma gives exactly one lift modulo $p^2$ for each such root. Thus $`c_p\le d`$ for these primes. Since $`\sum_p p^{-2}`$ converges, the product over large primes converges to a positive number (apply $\log(1-u)=-u+O(u^2)$ for $0\le u\le1/2$). All remaining factors are positive by hypothesis. This gives the stated asymptotic. It is also possible to test the local obstruction effectively: include the finitely many primes dividing the resultant or leading coefficient and all primes with $p^2\le d$ and count their roots modulo $p^2$ by finite enumeration. For the other primes $`c_p\le d<p^2`$. No effective error term for the density is extracted in this note.

## B. Several variables

Let $`f\in\mathbb Z[x_1,\ldots,x_r]`$ be squarefree as a polynomial over $\mathbb Q$. Define $`c_p`$ by counting zeros in $(\mathbb Z/p^2\mathbb Z)^r$. Poonen's Theorem 3.2 gives

```math
\mu_r(\{x:f(x)\text{ squarefree}\})=\prod_p(1-c_p/p^{2r})
```

when $`x_r`$ appears in every irreducible factor, using his iterated-box density: the $r$-th side length tends to infinity first (upper and lower limits), then the other side lengths tend to infinity. His Corollary 3.3 gives the weak iterated density without this condition. The local factor follows from CRT exactly as above, now with $p^{2r}$ residues. The theorem supplies existence of the stated weaker density and the large-prime tail. It does **not** justify taking simultaneous equal-sided box limits for arbitrary $f$ in the number-field setting; we make no such assertion.

## C. Asymptotically one distinct quadratic field per input

Write a nonzero $`f\in\mathbb Z[x]`$ as $`f=c\,g^2 h`$, where $`c\in\mathbb Z\setminus\{0\}`$, $`g\in\mathbb Z[x]`$, and $`h\in\mathbb Z[x]`$ is primitive and squarefree. Suppose $\deg h\ge2$. Then

```math
\#\{\mathbb Q(\sqrt{f(n)}):1\le n\le X,\ f(n)\ne0,\ f(n)\notin\mathbb Q^{\times2}\}=X+o(X).
```

**Proof.** Poonen's Theorem 3.5 asserts that the number of images of $f(1),\ldots,f(\lfloor X\rfloor)$ in $`(\mathbb Q^\times/\mathbb Q^{\times2})\cup\{0\}`$ is $X+o(X)$ when $\deg h\ge2$, assuming abc if $`\deg h>3`$. We have supplied abc above. Remove at most two classes, zero and the trivial square class.

For nonsquares $a,b\in\mathbb Q^\times$, equality of the resulting quadratic fields holds exactly when $a/b$ is a square in $\mathbb Q$. Indeed, if $\mathbb Q(\sqrt a)=\mathbb Q(\sqrt b)$, write $\sqrt a=u+v\sqrt b$ with $u,v\in\mathbb Q$ and $v\ne0$. Squaring and using irrationality of $\sqrt b$ forces $2uv=0$, so $u=0$ and $a=v^2b$. Conversely this relation identifies the fields. Thus the remaining classes correspond bijectively to the fields counted in the display. This proves the claimed asymptotic.

This is not a count of all quadratic fields by discriminant and does not imply a corresponding statement for multivariable polynomials.

## References and proof boundary

- A. Granville, *ABC allows us to count squarefrees*, International Mathematics Research Notices 1998, no. 19, 991–1009, [author's copy](https://dms.umontreal.ca/~andrew/PDF/polysq3.pdf).
- B. Poonen, *Squarefree values of multivariable polynomials*, Duke Math. J. 118 (2003), 353–373, [author's copy](https://math.mit.edu/~poonen/papers/sqfree.pdf), Section 2, Theorems 3.2 and 3.5 and Corollary 3.3.

These give rigorous deductions with the cited theorems as inputs. Their large-prime-square sieve estimates are not reproved here. In particular, having an explicit abc constant does not automatically make every asymptotic estimate in the literature effective.
