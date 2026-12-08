# NC5. Quantitatively many non-Wieferich primes

**Importance:** 8/10. **Status:** complete direct conditional deduction, using only the announced rational abc inequality. The qualitative implication and logarithmic lower bound are classical; no priority claim. We give an elementary proof with an explicit symbolic threshold.

## Statement

Fix an integer $a\ge2$. Call a prime $p\nmid a$ non-Wieferich for $a$ when $`v_p(a^{p-1}-1)=1`$. Under the rational abc statement, there are effectively computable constants $`C_a`$ and $`X_a`$ such that

```math
\#\{p\le X:p\nmid a,\ v_p(a^{p-1}-1)=1\}
\ge \frac{\log X}{40\log a}-C_a
\qquad (X\ge X_a).
```

In fact for every sufficiently large integer $n$ satisfying $\varphi(n)\ge n/2$, there is a non-Wieferich prime with multiplicative order of $a$ equal to $n$.

## Proof

Use AbcInequalityRationals with parameter 19, so $\varepsilon=1/20$ and its constant is $`K= T_3(318)`$, where $`T_0(t)=t`$ and $`T_{j+1}(t)=2^{T_j(t)}`$. Write

```math
a^n-1=u_n v_n,\qquad u_n=\prod_{v_p(a^n-1)=1}p.
```

Every prime divisor of $`v_n`$ has exponent at least 2. Thus $`\mathop{\mathrm{rad}}(v_n)\le\sqrt{v_n}`$ and

```math
\mathop{\mathrm{rad}}(a^n-1)\le\sqrt{u_n(a^n-1)}\le \sqrt{u_na^n}.
```

The triple $1+(a^n-1)=a^n$ is primitive. Abc gives

```math
a^n\le K\bigl(\mathop{\mathrm{rad}}(a)\sqrt{u_na^n}\bigr)^{21/20},
```

hence

```math
u_n\ge c_a a^{19n/21},\qquad c_a=K^{-40/21}\mathop{\mathrm{rad}}(a)^{-2}.
```

For $`p\mid u_n`$ the order $`d=\mathop{\mathrm{ord}}_p(a)`$ divides $n$. If $`d<n`$, then $p$ divides $`a^d-1=\prod_{e\mid d}\Phi_e(a)`$, and therefore divides the integer $`\prod_{e\mid n,\ e<n}\Phi_e(a)`$. Because $`u_n`$ is squarefree, its part supported on such primes divides that integer. Each cyclotomic factor satisfies $`|\Phi_e(a)|\le(a+1)^{\varphi(e)}`$, by its product over complex roots of unity. The sum of $\varphi(e)$ over proper divisors is $n-\varphi(n)$. Consequently, for $\varphi(n)\ge n/2$ the nonprimitive part of $`u_n`$ is at most $(a+1)^{n/2}\le a^{4n/5}$. For the last inequality, $a+1\le(3/2)a\le a^{8/5}$, since $a\ge2$ and $`(3/2)^5<2^3`$.

Choose an integer $`n_0\ge2`$ such that $`c_a a^{11n_0/105}>1`$. This can be done by exact rational power comparisons after clearing the denominators of the exponents. Since $19/21-4/5=11/105$, the lower bound for $`u_n`$ exceeds the upper bound for its nonprimitive part whenever $`n\ge n_0`$ and $\varphi(n)\ge n/2$. Some prime $p$ in $`u_n`$ then has order $n$.

For that prime $n\mid p-1$. The ratio $(a^{p-1}-1)/(a^n-1)$ is a sum of $(p-1)/n$ powers of $a^n$, so is congruent to $(p-1)/n\not\equiv0\bmod p$. As $`p\mid u_n`$, the valuation of $a^{p-1}-1$ is exactly one. Distinct orders $n$ give distinct primes, and $p\le a^n-1$.

It remains to count eligible orders. The inequality

```math
1-\frac{\varphi(n)}n=1-\prod_{p\mid n}(1-1/p)\le\sum_{p\mid n}1/p
```

gives

```math
\sum_{n\le M}\left(1-\frac{\varphi(n)}n\right)
\le M\sum_p p^{-2}
\le M(\pi^2/8-3/4).
```

Here we used $`1/4+\sum_{j\ge3,\ j\text{ odd}}j^{-2}=\pi^2/8-3/4`$. Every $n$ with $`\varphi(n)<n/2`$ contributes more than $1/2$. Thus the number of eligible $n$ up to $M$ is at least $`(5/2-\pi^2/4)M>M/40`$, the latter inequality following, for example, from $`\pi<22/7`$. Take $M=\lfloor\log X/\log a\rfloor$. Removing the orders below $`n_0`$ costs at most $`n_0-1`$; the resulting primes are all at most $X$. Taking $`C_a=n_0+1`$ and $`X_a=a^{n_0}`$ proves the claimed bound.

This does not show positive density among all primes, and it gives no bound on the number of Wieferich primes. 

## Literature

J. H. Silverman, *Wieferich's criterion and the abc-conjecture*, J. Number Theory 30 (1988), 226–237, [DOI](https://doi.org/10.1016/0022-314X(88)90019-4), proves a logarithmic lower bound and related results. The above argument is included as a direct proof from the explicit input in the bundle, rather than as an appeal to Silverman's theorem.
