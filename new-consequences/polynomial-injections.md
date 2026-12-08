# NC4. Polynomial injections over every number field

**Importance:** 8/10. **Status:** full conditional argument below, independent review pending. **Provenance: project-developed strengthening, priority unverified.** The existence of polynomial injections over all number fields conditional on Bombieri–Lang is already due to B. Poonen, [*Multivariable polynomial injections on rational numbers*](https://doi.org/10.4064/aa145-2-2), Acta Arith. 145 (2010), 123–127. His Remark 1.7 credits Cornelissen (1999) for the rational binomial implication from four-variable abc; that rational conclusion also appears in the announcement. Our candidate contribution is the specific effective uniform family with coefficient 5, rather than the existence assertion. We have not established priority for that strengthening. Input: the precise FourTermEquation bound, as transcribed in [AI2](../consequences/announced-implications.md).

## Theorem NC4

For any integers $D\ge1$ and $`\Delta_0\ge1`$, there is an effectively computable prime $`N_0`$ such that for every prime $`N\ge N_0`$ and every number field $K$ with $`[K:\mathbb Q]\le D`$ and $`|\mathop{\mathrm{Disc}}K|\le\Delta_0`$ the polynomial

```math
F_N(X,Y)=X^N+5Y^N
```

is injective on $K^2$. Iterating $`F_N`$ gives an explicit polynomial injection $K^m\to K$ over $\mathbb Q$ for each finite $m\ge1$ with the same uniform parameters. In particular every number field admits such injections; this does not assert surjectivity or a polynomial bijection.

### A uniform height gap in bounded algebraic degree

Let $h$ denote ordinary absolute projective logarithmic height. There exists an effectively computable rational $`\eta_D>0`$ such that every nonzero algebraic number $\alpha$ of degree at most $D$ which is not a root of unity has $`h(\alpha)\ge\eta_D`$. Indeed for $h(\alpha)\le1$, its primitive minimal polynomial has degree at most $D$ and coefficients bounded by $2^D e^D$ by the Mahler-measure inequality. Enumerate the finitely many such polynomials and their algebraic roots. Kronecker's theorem says that precisely the zero and roots of unity have height zero. They can be removed effectively by checking zero and cyclotomic minimal polynomials. For completeness, if $\alpha$ is a primitive $m$-th root and its degree is at most $D$, then $\varphi(m)\le D$, which implies $m\le2D^2$: on prime powers $\varphi(p^a)^2/p^a=p^{a-2}(p-1)^2\ge1$ except for $p^a=2$, where it is $1/2$, and the ratio is multiplicative. Thus only finitely many cyclotomic polynomials need testing. For all remaining roots with positive height, certified real approximations eventually give positive rational lower bounds. Take their minimum and 1 (take 1 if there are no remaining roots). Any element not in the finite list has height $`>1`$. This algorithm gives $`\eta_D`$ without assuming Lehmer's conjecture.

For a nonzero projective tuple $P$ with coordinates in such a field, $`h(P)>0`$ implies $`h(P)\ge\eta_D`$: if all ratios to a fixed nonzero coordinate were zero or roots of unity, the normalized tuple would have local maxima identically 1 and height zero. Otherwise some ratio has height at least $`\eta_D`$; its height is no greater than $h(P)$ by the local maximum inequality and product formula.

### Choice of exponent

Put $A=\mathop{\mathrm{ack}}(13,28)$ and choose an explicit rational upper bound for

```math
B=(1+A)D\log5+\max_{1\le d\le D}\mathop{\mathrm{ack}}(13,d+29)(1+\log\Delta_0).
```

Use the height convention $`H_K=d h`$ in the release; the conservative inequality $`H_K\ge h`$ suffices here. The coefficient vector $(1,5,-1,-5)$ has $`H_K(c^{-1})=d\log5`$. The only finite primes with a coefficient nonunit lie over 5, and their logarithmic norms sum to $`\sum_{\mathfrak p\mid5} f_{\mathfrak p}\log5\le d\log5`$. This proves that $B$ bounds the right side of the announced FourTermEquation inequality uniformly in the stated class of fields. Choose the first prime $`N_0>\max(8,D+1,B/\eta_D)`$ (using the rational upper bound for $B$). This is an effective but not practical numerical bound. No numerical evaluation of the huge Ackermann functions is needed to specify the algorithm.

### Proof of injectivity

Let $`N\ge N_0`$ be prime, and suppose $x^N+5y^N=u^N+5v^N$. If the tuple is zero, there is nothing to prove. If no pair of the four signed terms cancels, apply OffLines to obtain $N h(x:y:u:v)\le B$. Our choice implies that the projective height is zero. Normalize a nonzero coordinate to 1; each coordinate is now zero or a root of unity in $K$, by Kronecker and the coordinate-ratio height inequality.

If $x^N-u^N$ and $y^N-v^N$ are both nonzero, the equality implies

```math
5=-\frac{x^N-u^N}{y^N-v^N}
```

in these normalized coordinates. Every summand is zero or a root of unity, of height zero. For algebraic numbers $a,b$, $h(a-b)\le h(a)+h(b)+\log2$, and for nonzero $b$, $h(a/b)\le h(a)+h(b)$. Thus $h(5)\le2\log2$, contradicting $`\log5>\log4`$. If one difference is zero the other is too. Since $`N-1>D`$, a degree-$\le D$ field has no primitive $N$-th root of unity. Hence the map $t\mapsto t^N$ is injective on $K$, and equality of the two differences gives $x=u$, $y=v$.

If a pair cancels, so does its complement. For matching coefficient pairs, use injectivity of the power map as above. If a cross pair of nonzero terms cancels, then $5$ or $-5$ is an $N$-th power in $K$. At any prime above 5 the valuation of either is the positive integer $`e_{\mathfrak p}\le D<N`$; divisibility by $N$ is impossible. A cross pair with one zero term has both zero; the complementary cross pair also has both zero by the same argument. These cases exhaust all possible cancellations.

The polynomial $`F_N`$ is therefore injective. For $m\ge2$ define $`P_2=F_N(X_1,X_2)`$ and $`P_{m+1}=F_N(P_m,X_{m+1})`$. Injectivity follows by induction from the injectivity of $`F_N`$; $`P_1=X_1`$. All coefficients are rational integers. ∎

**Scope.** The bound depends on $`\Delta_0`$ as well as $D$. The release's FourTermEquation right side includes the discriminant, so this argument does not give a single exponent for fields of bounded degree with arbitrarily large discriminant. The rational coefficient 3 need not enjoy the uniform root-of-unity height-zero argument; coefficient 5 avoids it by the strict inequality $`\log5>2\log2`$. The announced rational result is separately covered by AI2.
