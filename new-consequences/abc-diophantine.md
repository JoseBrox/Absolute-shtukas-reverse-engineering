# NC3. Effective Fermat–Catalan, Hall, and Pillai

**Importance:** 8–9/10. **Status:** complete conditional deductions with explicit symbolic constants, pending independent review; familiar consequences of abc, not priority claims. These problems do not occur as target declarations in the 41-file bundle.

**Input:** AbcInequalityRationals.AbcStatement.AbcInequality. Write $`T_0(t)=t`$, $`T_{j+1}(t)=2^{T_j(t)}`$ and $`K_n=T_3(12n+90)`$ for integers $n\ge0$. The input gives $`c\le K_n\mathop{\mathrm{rad}}(abc)^{1+1/(n+1)}`$ for positive coprime triples $a+b=c$. No number-field conjecture is needed in this note.

## NC3a. An explicit finite search for Fermat–Catalan

**Theorem.** For positive integers $x,y,z$, pairwise coprime power values $A=x^p,B=y^q,C=z^r$ with $A+B=C$, and exponents $p,q,r\ge2$ satisfying $`1/p+1/q+1/r<1`$,

```math
C\le K_{41}^{1764}=T_3(582)^{1764}.
```

In particular the set of power-value triples is finite and computable, uniformly over all hyperbolic signatures, and all their exponent representations are computable except for the arbitrary exponents on the base 1 (which can be represented symbolically).

**Proof.** For integers at least 2 the largest reciprocal sum strictly below 1 is $41/42$, attained at $(2,3,7)$. To see this, sort the three exponents for this numerical comparison. If the smallest is at least 4 the sum is at most $3/4$. If it is 3, the case $(3,3,3)$ is excluded and the sum is at most $1/3+1/3+1/4=11/12$. If it is 2, the second is at least 3. For second exponent 3 the third must be at least 7; for second exponent 4 the third must be at least 5, giving $19/20$; for second exponent at least 5 the sum is at most $9/10$. This proves the numerical bound.

The radical of $ABC$ equals $\mathop{\mathrm{rad}}(xyz)\le xyz\le C^{1/p+1/q+1/r}\le C^{41/42}$, since each power value is at most $C$. Apply the assumed inequality with $n=41$:

```math
C\le K_{41} C^{(43/42)(41/42)}=K_{41}C^{1763/1764}.
```

Divide and raise to the power 1764. Enumerate positive integers $A,B$ with $`A+B\le K_{41}^{1764}`$ and $\gcd(A,B)=1$; test perfect power representations using integer factorization. For a value greater than 1 every exponent is at most $`\lfloor\log_2 C\rfloor`$. For a value 1 all positive exponents are possible; the reciprocal-sum condition determines a computable set of admissible choices. For signed nonzero integer solutions of a signed sum of three powers, rearrange the absolute power values into a positive triple. This is the effective finiteness of primitive Fermat–Catalan values, not the conjecture that a particular list of known examples is exhaustive without doing the finite search. ∎

## NC3b. Weak Hall conjecture with effective constants, without a coprimality assumption

**Theorem.** For every real $`\delta>0`$, all positive integers $x,y$ with $`k=|x^3-y^2|>0`$ satisfy

```math
k\ge c_\delta x^{1/2-\delta}
```

with an effectively computable positive $`c_\delta`$ for a given positive rational $\delta$.

**Proof.** Fix $n$ sufficiently large that $\epsilon=1/(n+1)$ obeys $3\epsilon/(1+\epsilon)\le\delta$, and put $`K=K_n`$. Set $A=x^3,B=y^2,g=\gcd(A,B)$. Then $g\mid k$. After dividing by $g$ and arranging the positive equation $\min(A,B)/g+k/g=\max(A,B)/g$, the summands are coprime. Its radical satisfies

```math
\mathop{\mathrm{rad}}((A/g)(B/g)(k/g))\le\mathop{\mathrm{rad}}(xy)\,(k/g)\le xy k/g.
```

Hence $x^3/g\le K(xy k/g)^{1+\epsilon}$, so $x^3\le K(xy k)^{1+\epsilon}g^{-\epsilon}\le K(xy k)^{1+\epsilon}$. If $k\ge x^3$, the desired inequality holds with constant 1. Otherwise $`y^2\le x^3+k<2x^3`$, so $`xy<\sqrt2 x^{5/2}`$. Solving the previous inequality for $k$ gives

```math
k\ge 2^{-1/2}K^{-1/(1+\epsilon)}x^{3/(1+\epsilon)-5/2}\ge 2^{-1/2}K^{-1/(1+\epsilon)}x^{1/2-\delta}.
```

The coefficient is at most 1, so it covers the first case too. Cases with zero coordinate, if included, are immediate, and $x^3=y^2$ is explicitly excluded. This is the usual weak exponent version of Hall, not the stronger assertion of a fixed constant at exponent exactly $1/2$. ∎

## NC3c. Effective Pillai conjecture on gaps between distinct perfect powers

**Theorem.** For each fixed integer $k\ge1$, the equation $x^p-y^q=k$ with $x,y\ge2$, $p,q\ge2$ has finitely many solutions, all effectively enumerable. When $(p,q)\ne(2,2)$ the larger value satisfies

```math
x^p\le K_5^{36} k^{42}.
```

For $(p,q)=(2,2)$, solve the finite factorization equation $(x-y)(x+y)=k$. Consequently the gaps between consecutive distinct positive perfect powers tend to infinity effectively.

**Proof.** Put $A=x^p,B=y^q,g=\gcd(A,B)$, so $g\mid k$. As in NC3b, $`A/g\le K_5(xy k/g)^{7/6}`$ and hence $`A\le K_5(xy k)^{7/6}`$. Unless both exponents are 2, $1/p+1/q\le5/6$. Thus $xy\le A^{5/6}$, giving $`A^{1/36}\le K_5 k^{7/6}`$ and the displayed bound. Both powers are greater than 1, so all exponents are bounded by the base-2 logarithm of the larger value and can be enumerated. The square-square case is finite from the displayed factorization, with parity and positivity checked. For any gap bound $G$, take the maximum of the explicit bounds (including the finite square-square solutions) over $1\le k\le G$. Beyond that maximum no distinct perfect powers differ by at most $G$. This proves effective divergence of the gaps. It does not purport to decide the zero-gap equation or count repeated representations of one value as distinct powers. ∎

For background on these well-known abc connections see M. Waldschmidt, [*Perfect powers*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PerfectPowers.pdf). The explicit constants above use the precise rational abc input in the release, rather than a numerical abc constant from the literature.
