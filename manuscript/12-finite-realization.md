# 12 — A finite nonabelian realization and its spectral limits

**Status:** finite descent and local Euler-factor identities. This is a test extension of C1, not a reconstruction of global absolute cohomology. Tracks F0.7–8.

**Sources.** The torsor and descent mechanisms belong to classical finite étale Galois descent (Grothendieck's SGA 1; [references](../references.md#hyperelliptic-radius-and-finite-étale-classification)). The Euler factors are Artin's, with the inertia-invariant and Frobenius conventions in Neukirch ([references](../references.md#ramified-descent-and-global-spectral-benchmark)). Kottwitz and Fargues–Scholze are related geometric realization precedents, not a theorem identifying this elementary separate coefficient/local-system test with absolute shtukas.

## AFG1. Separate coefficient geometry and Galois local systems

Let $L/\mathbb Q$ be a finite Galois extension with group $G$. Choose a positive integer $D$ divisible by all ramified primes, and set $`A=\mathbb Z[1/D]`$, $`B=\mathcal O_L[1/D]`$. Then $\mathop{\mathrm{Spec}}B\to\mathop{\mathrm{Spec}}A$ is a finite étale $G$-torsor. The standard torsor identity is $`B\otimes_A B\simeq\prod_{g\in G}B`$.

Let $\rho:G\to\mathrm{GL}(V)$ be a finite-dimensional rational representation. Choose a full stable $\mathbb Z$-lattice $\Lambda\subset V$: starting with any full lattice, take the sum of its finitely many $G$-translates. Extend it to $A$ when needed.

Set $`R=A[q,q^{-1}]`$, $`R_B=B[q,q^{-1}]`$. On $`M_B=R_B\otimes_\mathbb Z\Lambda`$ put the semilinear action

```math
g(b(q)\otimes v)=g(b(q))\otimes\rho(g)v.
```

Here $g$ acts on the coefficients and fixes $q$. For $n\ge1$ let the coefficient map send $q\mapsto q^n$ and fix $B$. Give $`M_B`$ the cyclotomic modification with factor $`[n]_q^j`$ for a chosen integer $j$ (the Tate twist). These maps commute with the semilinear $G$-action, since their coefficients are fixed and the action on the lattice is independent of $q$.

**Proposition AFG1.** The module with its modifications descends by finite étale descent to a finite projective cyclotomic modification object over $R$; the equivariant construction is compatible with tensor products, and the original rational representation can be retained as a separate finite Galois local system.

**Proof.** Faithfully flat descent for finite projective modules along the $G$-torsor identifies $`M_B`$ with the base extension of the invariant module $`M_B^G`$ over $R$. The commuting modification maps descend along the same torsor after the indicated localizations; the localization factors belong to $R$. The cocycle follows from C1 and may be checked after faithful flat base change. Tensor compatibility follows from tensor descent. The finite étale torsor together with the linear representation separately defines the associated local system on the unramified open. ∎

The local system is essential data. Forgetting it and retaining only the underlying descended algebraic module need not recover the representation. We therefore do **not** identify Galois Frobenius with $`\Phi_n(1)`$. The latter are still commuting coefficient modification maps. Moreover the substitution on $`B[q,q^{-1}]`$ is a relative coefficient map fixing $B$; it is not asserted to lift absolute Frobenius on every residue field of $B$. On the base $`A[q,q^{-1}]`$ the usual lift property at non-inverted rational primes holds.

This removes the elementary commuting obstruction of Chapter 4 at the level of a test category with separately specified local systems. The representation and torsor are inputs, not constructed from cyclotomic geometry; the hoped-for intrinsic absolute descent theory is still open.

## AFG2. Recovering the actual finite local factors

At an unramified prime $p$, let $T$ be the set of geometric points of the finite étale torsor fiber. It is a right $G$-torsor. Arithmetic Frobenius $F$ commutes with the right action. Choose a point $t\in T$ and write $`F(t)=t\cdot g_p`$. Replacing $t$ by $t\cdot h$ replaces $`g_p`$ by $`h^{-1}g_ph`$.

Over a characteristic-zero coefficient field consider the space of equivariant functions $f:T\to V$ satisfying

```math
f(t\cdot h)=\rho(h)^{-1}f(t).
```

Evaluation at $t$ identifies this space with $V$. Frobenius acts on the functions by $(Ff)(s)=f(F^{-1}s)$. Under evaluation at $t$ its action is exactly $`\rho(g_p)`$, since $`F^{-1}(t)=t\cdot g_p^{-1}`$.

Consequently the finite local factor is exactly the Artin factor

```math
L_p(s,\rho)=\det(1-p^{-s}\rho(g_p))^{-1}.
```

At a ramified prime the conventional Artin factor uses $`V^{I_p}`$, the invariants of an inertia subgroup, and arithmetic Frobenius in the decomposition group modulo inertia acting on that subspace. This factor is part of the ordinary local-system input; the construction over the unramified open does not derive its extension across ramification.

In all cases the Frobenius action $`F_p`$ on the relevant subspace has finite order. For $`|z|<1`$ the determinant identity gives

```math
-\log\det(1-zF_p)=\sum_{m\ge1}\frac{z^m}{m}\mathop{\mathrm{tr}}(F_p^m),
```

with the branch vanishing at $z=0$. One may verify the identity by diagonalizing the finite-order operator over $\mathbb C$ and applying the scalar logarithm series to each root-of-unity eigenvalue. This realizes the local trace terms with the correct nonabelian Frobenius conjugacy classes.

### Noncommuting example

Take the splitting field of $X^3-2$ over $\mathbb Q$, with Galois group $`S_3`$ (the cubic is Eisenstein at 2 and its discriminant $-108$ is not a square). Use the two-dimensional standard representation on the sum-zero subspace of the three-dimensional permutation representation.

At $p=5$ the cube map on $`\mathbb F_5`$ is bijective, so the cubic has one linear and one irreducible quadratic factor. Frobenius is a transposition. At $p=7$ the only cubes are $0,\pm1$, so there is no root and the cubic is irreducible; Frobenius is a three-cycle. Both primes are unramified.

The local characteristic polynomials in the variable $T$ are respectively

```math
\det(1-TF_5)=1-T^2,\qquad
\det(1-TF_7)=1+T+T^2.
```

These can be obtained by removing the invariant one-dimensional summand from the permutation matrices. No transposition commutes with a three-cycle in $`S_3`$. Thus the finite local-system realization passes a test that the directly specialized commuting coefficient operators cannot pass. It does not depend on any assumed Artin holomorphy theorem.

## AFG3. A regularized Euler determinant

Let $d=\dim V$. On the complex spaces of the local factors choose a Hermitian metric making the finite-order $`F_p`$ unitary (average a positive metric over the finite group, or diagonalize it). Consider the Hilbert direct sum of these finite-dimensional spaces over rational primes. The diagonal block operator $`T_s`$ has blocks $`p^{-s}F_p`$.

For $`\Re(s)>1`$, its singular values are summable because the block dimensions are at most $d$. It is trace class, and its Fredholm determinant is

```math
\det(1-T_s)=\prod_p\det(1-p^{-s}F_p)=L(s,\rho)^{-1}.
```

Here the equality is only in the common half-plane of absolute convergence. It can also be interpreted purely as a convergent product of ordinary finite determinants.

At every unramified prime the block has dimension $d$. If $`d>0`$, then for $\Re(s)\le1$ the operator is not trace class: the sum of its singular values includes $`d\sum_{p\nmid D}p^{-\Re(s)}`$, which diverges. Merely naming the operator a global determinant does not continue the L-function. For $\Re(s)\le0$ it is not compact either (for $`\Re(s)<0`$ the diagonal blocks are unbounded).

For $`\Re(s)>1/2`$, the operator is Hilbert–Schmidt. Define the regularized product explicitly by

```math
\mathcal D_2(s)=
\exp\left(-\sum_p\sum_{m\ge2}
\frac{p^{-ms}}{m}\mathop{\mathrm{tr}}(F_p^m)\right).
```

The double sum converges absolutely and locally uniformly on this half-plane: on any compact set with $`\Re(s)\ge\sigma>1/2`$, use $`|\mathop{\mathrm{tr}}(F_p^m)|\le d`$ and the majorant $`d\sum_p p^{-2\sigma}/(1-p^{-\sigma})`$. Thus $`\mathcal D_2`$ is holomorphic and nowhere zero there. This is the ordinary second regularized Fredholm determinant of $`1-T_s`$, but the convergent series suffices for the claim.

On $`\Re(s)>1`$ the exact identity is

```math
L(s,\rho)=\mathcal D_2(s)^{-1}
\exp\left(\sum_p p^{-s}\mathop{\mathrm{tr}}(F_p)\right).
```

It identifies a genuine analytic bottleneck: the prime-linear sum, not the absolutely convergent higher-prime-power terms, must account for analytic continuation and possible singularities in the half-plane $`\Re(s)>1/2`$. This identity does not assert that the prime-linear sum itself has a single-valued holomorphic continuation; zeros or poles of the L-function can obstruct such a logarithm.

The unitary local metrics give no Weil-form positivity for the global zeros. In the example above the trace at a three-cycle is negative; local trace terms are not automatically nonnegative. Further, no Archimedean gamma factors, global cohomological cancellation, or functional equation have been derived by this construction. The correct finite factors are necessary but far from sufficient for ERH or Artin holomorphy.

## Next proof obligations

1. Construct the finite local system as a realization of an intrinsic absolute object, rather than inserting an arbitrary torsor and representation as additional input.
2. Extend the realization across ramified places and recover the inertia-invariant factors and conductor from the same modification theory.
3. Identify an actual global trace formula including the infinite places, and prove a pairing or other estimate that controls the prime-linear contribution or the zeros. The prime-diagonal Fredholm product alone cannot supply this.

These obligations remain open. No target analytic conjecture is used in the test model.
