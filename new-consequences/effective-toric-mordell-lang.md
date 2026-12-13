# NC1–NC2. Effective multi-term S-unit equations and toric Mordell–Lang

**Importance:** 9/10. **Status:** complete conditional mathematical deductions; independent review and Lean formalization pending. These conclusions are not explicitly stated in the release. The qualitative finiteness and coset structure are classical (Evertse–van der Poorten–Schlickewei, Laurent); effectivity in arbitrary length is the point here. **Provenance: project-developed, priority unverified.** The particular finite recursion using the announced exceptional-relation bound (NC1), and the algorithm for the resulting coset and exponent-lattice description (NC2), were developed in this project. The classical qualitative induction and toric coset structure are not new.

**Only conjectural input:** EffectiveSubspace.ExplicitBounds.SubspaceTheorem.exists_hyperplane_of_singleBound, with the exact small-height exceptional relation appearing in EffectiveSubspace.lean. Ordinary qualitative Subspace does not provide this finite, computable set of relations.

## NC1. Effective solution of every S-unit equation

Fix an explicitly presented number field $K$, $`d=[K:\mathbb Q]`$, and a finite set $S$ of finite primes. Put $`U_S=\mathcal O_{K,S}^{\times}`$, and write $h$ for absolute logarithmic projective height. Finite absolute values are $`(N\mathfrak p)^{-v_{\mathfrak p}(z)}`$; infinite values are ordinary absolute values with multiplicity 1 or 2. Thus $dh(z)$ is the sum of the weighted logarithms of the coordinate maxima and the product formula holds. In the Lean file this $h$ is called affineHeight; despite its name it is projectively invariant on nonzero tuples.

**Theorem NC1.** There is an algorithm which, given $K,S,m\ge2$, outputs all projective solutions

```math
[u_1:\cdots:u_m]\in\mathbb P^{m-1}(K),\quad u_i\in U_S,\quad \sum_{i=1}^m u_i=0,
```

for which every nonempty proper subset of the terms has nonzero sum. The output is finite. It also gives a computable height bound depending only on $K,S,m$. Arbitrary fixed nonzero coefficients are handled by enlarging $S$ and checking the original unit conditions.

The finiteness input is Northcott's theorem and the classical absolute-height formalism; see Bombieri–Gubler, *Heights in Diophantine Geometry*, Ch. 1–2, in [Arakelov slopes and Diophantine geometry](../references.md#arakelov-slopes-and-diophantine-geometry). The finite recursion uses the announced exceptional-relation bound, rather than a new proof of the qualitative S-unit theorem. See also the literature and scope section below.

### Effective Northcott enumeration

The following algorithm is used repeatedly. All points of $\mathbb P^{t-1}(K)$ of height at most $A$, for any explicitly given computable real upper bound $A$, lie in an effectively enumerable finite set. Choose a rational number $`A'>A`$ by certified approximation. Normalize a nonzero coordinate to 1. Each ratio of coordinates has absolute height at most $A'$, by the local maximum inequality and product formula. If $\alpha\in K$ has degree $e\le d$ and primitive integer minimal polynomial with positive leading coefficient, then its Mahler measure is $\exp(e h(\alpha))\le\exp(d A')$. Each coefficient has absolute value at most $2^d\exp(d A')$ (expand the products of roots and use the defining Mahler measure). Enumerate integer polynomials of degree at most $d$ and coefficients up to a larger explicit integer bound, factor, and find their roots in $K$ by exact number-field algorithms. Include zero. Form every possible normalized coordinate tuple, without needing to decide equality of a computed logarithmic height with $A$. The resulting list may contain extra tuples, but is finite and contains all required ones. All equations and $S$-unit conditions are then tested exactly; the latter by factoring fractional ideals.

### The local frames

For $m=2$, the unique projective solution is $`[1:-1]`$. Assume $m\ge3$, set $r=m-1$ and $`x=(u_1,\ldots,u_r)`$. Use the $R=m$ forms on $K^r$ consisting of $`X_1,\ldots,X_r`$ and $`-\sum_{i=1}^r X_i`$. Their values at $x$ are exactly $`u_1,\ldots,u_m`$. Any $r$ of them are independent: if a coordinate form is omitted, the coefficient of that coordinate in the sum form is -1. Their affine coefficient heights (formHeight and listHeight) are zero since all coefficients are 0 or $\pm1$.

At each infinite place and each prime of $S$, omit a form whose value has maximum absolute value among the $m$ values. Ties can be resolved arbitrarily. Let $`M_v=\max_{i\le m}|u_i|_v`$ and $`M'_v=\max_{i\le r}|u_i|_v`$. The normalized product of the selected $r$ forms is

```math
\frac{\prod_{i=1}^m |u_i|_v}{M_v(M'_v)^r}.
```

Use infinite multiplicities. At all finite places outside $S$, every $`u_i`$ is a unit, so every factor in this expression is 1. The product formula for the $`u_i`$ gives the exact equality

```math
\mathrm{leftHandSide}=\exp(-d\,h(u_1:\cdots:u_m)-rd\,h(x))\le\exp(-md\,h(x)).
```

The inequality follows because the projective coordinate maximum of the whole tuple is at least that of $x$ locally. This is precisely the input with parameter $n=0$, since $r+1=m$. The required frames are independent, and $x\ne0$.

Let

```math
T=\mathop{\mathrm{singleBound}}(r,m,d,0)\left(1+\log|\mathop{\mathrm{Disc}}K|+\sum_{\mathfrak p\in S}\log N\mathfrak p\right),\qquad C=4^r(r+1)^2.
```

The singleBound function is the explicit integer power of 2 in EffectiveSubspace.lean. If $h(x)\le T$, enumerate the finitely many projective $x$ using the preceding algorithm, append $`u_m=-\sum_{i=1}^r u_i`$, normalize, and keep precisely the nondegenerate $S$-unit tuples.

If $`h(x)>T`$, the assumed theorem gives a nonzero vector $`b=(b_1,\ldots,b_r)`$ with $h(b)\le C$ and $`\sum b_i u_i=0`$. Normalize and enumerate a finite superset of every such $b$ by effective Northcott. A vector with only one nonzero entry cannot occur. We do not need to compute which vector is the one furnished by the theorem.

### Strictly descending recursion

For each enumerated $b$, consider each subset $J$ of its nonzero support with $2\le |J|\le r$. Every actual relation contains a minimal nonempty vanishing subsum, and its index set is one such $J$. Enlarge $S$ to $`S_1`$ by the prime supports of the nonzero $`b_j`$ for $j\in J$. By induction on the number of terms, compute all nondegenerate projective $`S_1`$-unit solutions $`[v_j]_{j\in J}`$ of $`\sum_{j\in J} v_j=0`$. The actual tuple $`(b_j u_j)_{j\in J}`$ occurs for at least one branch.

Choose $`j_0\in J`$. Each such projective solution determines ratios

```math
q_j=u_j/u_{j_0}=\frac{v_j}{v_{j_0}}\frac{b_{j_0}}{b_j},\qquad q_{j_0}=1.
```

Discard if a ratio is not in $`U_S`$. Put $`a=\sum_{j\in J}q_j`$. If $a=0$, the corresponding original subsum vanishes; discard this branch. Otherwise collapse the terms in $J$ of the original equation into $`w=a u_{j_0}`$, keeping every term outside $J$. The collapsed sum has $`m-|J|+1<m`$ terms. Enlarge $S$ to $`S_2`$ by the prime support of $a$. The collapsed tuple has entries in $`U_{S_2}`$ and is nondegenerate: any vanishing proper subsum would lift to a vanishing proper subsum of the original tuple, replacing $w$ by the entire block $J$ if it occurs.

Invoke the induction hypothesis again, this time for the collapsed sum over $`S_2`$. For every output, expand $w$ using $`u_{j_0}=w/a`$ and $`u_j=q_j w/a`$. Normalize and verify exactly the original equation, all unit conditions and all nondegeneracy conditions. This generates only actual solutions, and the branch associated with any original solution is present by the argument above.

Both recursive calls have strictly fewer terms, all enumerations are finite, and every enlargement of the prime set is computable. This proves termination, soundness and completeness. The finite output gives a computable height bound (one may also accumulate the coefficient bounds used in the enumeration). For a nonhomogeneous equation $`a_1x_1+\cdots+a_t x_t=1`$, include the final term $-1$, enlarge $S$ for the $`a_i`$, use projective normalization by the last coordinate, and verify $`x_i\in U_S`$. For degenerate equations partition all terms into minimal vanishing blocks as below rather than asserting finiteness.

## NC2. Effective Mordell–Lang for algebraic tori, and exponential Diophantine equations

**Theorem NC2.** Let $V$ be a closed subvariety of $`\mathbb G_m^n`$ over a number field $K$, given by finitely many Laurent polynomial equations, and let $\Gamma\le (K^\times)^n$ be a finitely generated subgroup given by generators. Assuming NC1, there is an algorithm that produces a finite union of explicit cosets of finitely generated subgroups of $\Gamma$ whose union is exactly $V(K)\cap\Gamma$. Empty intersections are detected, and the output may be empty. In particular, systems of exponential polynomial equations with fixed algebraic bases and integer exponents admit a decision procedure and a full finite coset-of-lattices description of all exponent vectors.

**Proof.** It suffices first to solve one nonzero Laurent polynomial $`f(X)=\sum_{i=1}^m c_i X^{\alpha_i}`$ with $`c_i\in K^\times`$ and distinct $`\alpha_i\in\mathbb Z^n`$. The identically zero polynomial imposes no condition; a single monomial never vanishes on the torus. Choose $S$ containing the supports of all nonzero coefficients and all coordinates of the generators of $\Gamma$. Then for $x\in\Gamma$, every term $`u_i=c_i x^{\alpha_i}`$ is an $S$-unit.

Whenever $`\sum u_i=0`$, partition the index set into minimal nonempty zero-sum blocks by repeatedly choosing a minimal zero-sum subset and removing it. Each block has at least two elements, and within it the homogeneous equation is nondegenerate. Conversely, if every block sums to zero, so does the full sum. Enumerate the finitely many set partitions into blocks of size at least 2.

For each block $J$, compute by NC1 its finite list of projective nondegenerate zero-sum $S$-unit vectors. Choose one such vector, normalize at $`j_0\in J`$, and denote the ratios by $`r_j=u_j/u_{j_0}`$. The condition that the actual terms have exactly these ratios is equivalent to the finite system of monomial equations

```math
x^{\alpha_j-\alpha_{j_0}}=(c_{j_0}/c_j)r_j \qquad (j\in J).
```

These equations suffice: they make the block terms a common scalar times a zero-sum vector. For several blocks and several polynomial equations take all finite combinations of the corresponding ratio choices. Every actual solution occurs in some combination, and every solution of one combined monomial system belongs to $V$.

It remains to solve one combined monomial system in $\Gamma$ explicitly. If generators are $`\gamma_1,\ldots,\gamma_t\in(K^\times)^n`$, write $`x=\prod_{\ell=1}^t\gamma_\ell^{z_\ell}`$ with $z\in\mathbb Z^t$. Each monomial constraint becomes a multiplicative equation

```math
\prod_{\ell=1}^t(\gamma_\ell^\beta)^{z_\ell}=a.
```

The right side and all bases lie in $`U_S`$ (otherwise the equation is impossible; one may enlarge $S$). Standard effective number-field arithmetic computes the $S$-unit group, in the form $\mu(K)\times\mathbb Z^q$ with algebraic generators and exact coordinate representations. This follows from the computable unit group and ideal class group and the valuation lattice at $S$; equivalently use a certified $S$-unit group algorithm. To express a known $S$-unit in a proved basis, exhaustive enumeration of exponent vectors and the finite roots of unity terminates, with exact arithmetic. No conjectural regulator or class-number algorithm is required.

In these coordinates every equation is a finite collection of integer linear equations and a congruence modulo $|\mu(K)|$. Introduce integer slack variables for the congruences and apply Smith normal form to the resulting integral matrix. The solution set is empty or an explicit affine lattice $`z_0+\Lambda`$; projection of the slack variables gives an explicitly generated lattice in $\mathbb Z^t$. Its image under the generator homomorphism is the explicit coset $`x_0\prod_{\ell}\gamma_\ell^{\Lambda_\ell}`$ (that is, the group generated by the images of lattice generators, translated by $`x_0`$). Relations among the given generators cause no problem; the homomorphism need not be injective. For multiple equations use the combined matrix. Taking the finite union proves the theorem.

For an exponential polynomial in integer variables $`z_1,\ldots,z_t`$ with fixed nonzero algebraic bases, choose a common number field containing the bases and coefficients, and use the monomial expressions in the generators to put it in this setting. Alternatively retain the explicit affine lattices in exponent space before taking their images. Intersecting with $`z_i\ge0`$ is decidable by integer linear arithmetic if desired. Neither variable bases nor expressions involving products of unknown exponents are permitted. There is no implication of a decision procedure for arbitrary Diophantine equations.

### Literature and scope

Classical multiplicative-group finiteness and toric Mordell–Lang give the qualitative structure. The new input needed for the algorithm is exactly the bounded-height relation supplied by the announced EffectiveSubspace, which turns the exceptional-subspace induction into a finite computation. Compare Evertse, Schlickewei and Schmidt, *Linear equations in variables which lie in a multiplicative group*, Annals of Mathematics 155 (2002), 807–836, and Laurent, *Équations diophantiennes exponentielles*, Invent. Math. 78 (1984), 299–327. The effective algorithm above is conditional, not a claim that those papers already supply the required computable height bound in characteristic zero.

For a comparison with known effective results in restricted multi-term cases, see P. Bajpai and M. A. Bennett, [*Effective S-unit equations beyond three terms: Newman's conjecture*](https://doi.org/10.4064/aa230725-14-9), Acta Arith. 214 (2024), 421–458. The literature audit did not establish priority for the exact conditional algorithm in NC1–NC2.

**Alternative input (AI7).** [AI7](../consequences/skolem-local-growth-from-vojta.md) derives the same effective toric coset algorithm and arbitrary-length S-unit conclusion directly from EV, via finite-stabilizer logarithmic general type and dimension-decreasing exceptional equations. The NC1–NC2 EffectiveSubspace recursion above remains a separate proof; neither route claims unconditional effectivity. See [CP-S09](../checkpoints/CP-S09-skolem-and-local-growth-audit.md).
