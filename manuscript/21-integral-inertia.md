# 21 — Integral wild inertia and derived descent

**Status:** exact cochain-level integral comparison and two obstructions to naive descent. This extends the finite Galois realization in Chapter 17 without assuming Artin holomorphy or any arithmetic height inequality. The full intrinsic absolute-shtuka realization is still open. Track F0.7.

**Sources.** The norm map, failure of exactness of integral invariants, ordinary group cochains, reduction long exact sequences and contracting homotopies are classical group cohomology. See K. S. Brown, *Cohomology of Groups*, Chs. III and VI ([references](../references.md#standard-algebraic-and-analytic-tools)). The local arithmetic setting is the ramification/descent theory of Serre and Grothendieck, and Artin's use of inertia invariants ([background](../references.md#background), [ramified spectral references](../references.md#ramified-descent-and-global-spectral-benchmark)). The exact finite-level correction and refinement obstruction are our applications of these tools to the test realization.

## WI1. Finite inertia: integral invariants cannot be exact at all primes

Fix a rational prime $\ell$, let $`\mathcal O=\mathbb Z_\ell`$, and let $M$ be a finite free $\mathcal O$-module with an action of a finite group $I$. In the local Galois application, $I$ is the inertia subgroup in a finite Galois quotient, and $\ell$ is the coefficient prime, not necessarily the residue characteristic.

The invariants $M^I$ are saturated in $M$: if $\ell^n x$ is fixed then $\ell^n(hx-x)=0$ for every $h\in I$, and torsion-freeness makes $x$ fixed. The norm map

```math
N:M_I\longrightarrow M^I,\qquad [x]\longmapsto\sum_{h\in I}hx
```

is well defined. Its kernel and cokernel are killed by $|I|$: in coinvariants the class of $N(x)$ is $`|I|[x]`$, and the norm of an invariant is $|I|$ times that invariant. Thus the rational norm is an isomorphism. If $\ell\nmid |I|$, the usual averaging projector $`|I|^{-1}\sum_h h`$ is integral and invariants are exact.

If $\ell\mid |I|$, exactness fails already for the regular representation. The augmentation of $`\mathcal O[I]`$ onto the trivial module $\mathcal O$ is surjective, but the invariants of the source consist of multiples of $`\sum_h h`$, whose augmentation is $|I|$. The invariant map is not surjective. In particular a category requiring wild integral descent to be the exact degree-zero averaging functor on all integral local systems cannot work.

## WI2. The derived replacement and its exact reduction formula

Let $C^\bullet(I,M)$ denote the ordinary group cochain complex (inhomogeneous cochains are functions from $I^r$ to $M$ in degree $r$). Every term is finite free over $\mathcal O$. For each $n\ge1$ there is an exact sequence of complexes

```math
0\longrightarrow C^\bullet(I,M)
 \xrightarrow{\ell^n} C^\bullet(I,M)
 \longrightarrow C^\bullet(I,M/\ell^n M)\longrightarrow0.
```

It gives the canonical exact reduction sequence

```math
0\longrightarrow H^r(I,M)/\ell^n H^r(I,M)
\longrightarrow H^r(I,M/\ell^n M)
\longrightarrow H^{r+1}(I,M)[\ell^n]\longrightarrow0.
```

For $r=0$ the additional mod-$\ell^n$ invariants are measured **exactly** by $`H^1(I,M)[\ell^n]`$, not by an unjustified integral projector.

For completeness, every positive-degree cohomology group is killed by $|I|$. In homogeneous cochains (equivariant functions on $I^{r+1}$ with diagonal left action), define the operator in positive degree by

```math
(sf)(x_0,\ldots,x_{r-1})=\sum_{h\in I}f(h,x_0,\ldots,x_{r-1}).
```

It preserves equivariance by reindexing the sum. The alternating face differential gives $ds+sd=|I|\mathop{\mathrm{id}}$ in positive degree: the initial face of $`df(h,x_0,\ldots,x_r)`$ gives $`f(x_0,\ldots,x_r)`$, and all other faces cancel those of $ds$. This proves the claimed torsion bound directly. Tensoring the cochains with $`\mathbb Q_\ell`$ therefore leaves cohomology only in degree zero, namely $`(M\otimes\mathbb Q_\ell)^I`$. This agrees with the rational Artin local factors in RS1.

The exact sequence also says that if $\ell\nmid|I|$, reduction commutes with invariants. When $\ell\mid|I|$, the error is killed by $`\ell^{v_\ell(|I|)}`$ and is computed by the finite cochain complex through degree one higher than the desired cohomology. These are explicit finite integral data on a given quotient; no bound on a number-field height is inferred.

### Frobenius acts canonically up to homotopy

Suppose $I$ is normal in a finite decomposition group $D$ acting on $M$. A lift $g\in D$ of a residue Galois element acts on inhomogeneous cochains by

```math
(gf)(h_1,\ldots,h_r)=g\,f(g^{-1}h_1g,\ldots,g^{-1}h_rg).
```

The formula commutes with the cochain differential. Its homotopy class is independent of the lift. Here is an explicit verification: on homogeneous cochains the action of $g\in I$ is right translation of all arguments, by left equivariance. The prism homotopy between that translation and the identity is

```math
(Hf)(x_0,\ldots,x_{r-1})=
\sum_{j=0}^{r-1}(-1)^j f(x_0,\ldots,x_j,x_jg,x_{j+1}g,\ldots,x_{r-1}g).
```

All these tuples are equivariant under left translation. The alternating face formula cancels adjacent prism faces, leaving $`dH+Hd=R_g^*-\mathop{\mathrm{id}}`$. For degree zero the same identity follows from $df(x,xg)=f(xg)-f(x)$. Thus inner inertia acts trivially up to homotopy, so residue Frobenius has a well-defined homotopy action. After rationalization this is precisely the canonical Frobenius action on inertia invariants. We claim an action in the homotopy category, not a fully specified homotopy-coherent action of a new absolute category.

## WI3. Exact nonabelian example at wild inertia

Use the standard integral representation of $`S_3`$ at the coefficient prime $\ell=3$,

```math
M=\{(x_1,x_2,x_3)\in\mathbb Z_3^3:x_1+x_2+x_3=0\}.
```

At the rational prime 3 in the splitting field of $X^3-2$ the inertia group is $`S_3`$ (RS2), so this is a genuinely ramified example. Over $`\mathbb Z_3`$, an invariant vector is diagonal, and its sum forces it to be zero. In reduction modulo 3 the diagonal vector $(1,1,1)$ is nonzero and belongs to the sum-zero subspace; these span the whole invariant subspace over $`\mathbb F_3`$.

The exact sequence of permutation modules

```math
0\longrightarrow M\longrightarrow\mathbb Z_3^3
 \xrightarrow{x_1+x_2+x_3}\mathbb Z_3\longrightarrow0
```

identifies the invariant image in the last term as $`3\mathbb Z_3`$. Also $`H^1(S_3,\mathbb Z_3^3)=0`$. This last assertion follows from the elementary Shapiro isomorphism for the permutation module induced from the stabilizer $`C_2`$, since $`H^1(C_2,\mathbb Z_3)=\mathop{\mathrm{Hom}}(C_2,\mathbb Z_3)=0`$. Hence

```math
H^1(S_3,M)\cong\mathbb Z_3/3\mathbb Z_3.
```

WI2 now exactly explains the extra mod-3 invariant. This is a finite integral calculation, not a purported lifting of the mod-3 invariant to an Artin factor. The rational inertia-invariant space is still zero, as required by RS2.

## WI4. Refining the splitting extension creates a genuine obstruction

The rational stalk $V^I$ of Chapter 17 is independent of the finite splitting extension. The complex $R\Gamma(I,M)$ for the finite inertia group is **not** invariant under arbitrary refinement.

For example take the trivial rank-one $`\mathbb Z_\ell`$-representation, initially with trivial inertia quotient. Its finite cohomology has no positive degrees. Refine to a Galois splitting extension with a cyclic inertia quotient of order $\ell$. Such examples exist already by taking, at a prime $p\ne\ell$ with $p\equiv1\bmod\ell$, the cyclic degree-$\ell$ subfield of $`\mathbb Q(\zeta_p)`$. The trivial representation factors through both quotients. The standard two-periodic resolution of $`C_\ell`$ has alternating maps $g-1$ and $N=1+g+\cdots+g^{\ell-1}$. On the trivial module these are 0 and $\ell$, so

```math
H^2(C_\ell,\mathbb Z_\ell)=\mathbb Z_\ell/\ell\mathbb Z_\ell.
```

This differs from zero for the original quotient. Thus simply deriving the finite-stack direct image of Chapter 17 does not give a splitting-independent integral local object. It is not enough to construct the rational quotient first and to ignore this refinement problem.

## WI5. An intrinsic local cochain construction, and its limitation

Let $`I_v`$ now denote the actual profinite inertia group of a local field inside its absolute Galois group. Fix a finite-monodromy $`\mathbb Z_\ell`$-lattice $M$. Use continuous cochains

```math
C^\bullet_{\mathrm{cont}}(I_v,M)=
\varprojlim_n C^\bullet_{\mathrm{cont}}(I_v,M/\ell^n M).
```

This is intrinsic to the given Galois lattice and the inertia group, not to a chosen finite splitting quotient. Continuous cochains to a finite module are locally constant; any such function has a continuous lift to $M$ by assigning a chosen lift on each of its finitely many clopen fibers. The reduction sequence of complexes in WI2 is consequently exact also for these continuous cochains (the kernel consists of cochains divisible by $\ell^n$). The same prism homotopy uses continuous maps and gives Frobenius up to homotopy. The invariant stalk of this construction is the correct integral one, with the exact continuous cohomology reduction sequence.

However this construction is **not** obtained by using finite-quotient cohomology and then declaring higher degrees rationally zero. Actual profinite inertia can have non-torsion continuous higher cohomology. For example, with $\ell\ne p$ at residue characteristic $p$, tame inertia has a quotient isomorphic to $`\mathbb Z_\ell(1)`$ as a profinite abelian group (forgetting the residue Frobenius action, this is a copy of $`\mathbb Z_\ell`$). One obtains this quotient by adjoining compatible $\ell^n$-th roots of a uniformizer over the maximal unramified field, which contains all $\ell^n$-th roots of unity. The Eisenstein polynomials give the requisite degrees and compatible cyclic quotients. For the trivial lattice a nonzero continuous homomorphism to $`\mathbb Z_\ell`$ gives a non-torsion class in

```math
H^1_{\mathrm{cont}}(I_v,\mathbb Z_\ell)=\mathop{\mathrm{Hom}}_{\mathrm{cont}}(I_v,\mathbb Z_\ell).
```

There are no degree-one coboundaries for the trivial action. Thus simply taking a rational alternating determinant of all the continuous inertia cohomology cannot be justified as the degree-zero Artin determinant by the finite averaging argument.

The local construction is intrinsic *once the ordinary Galois representation is given*. It neither constructs that representation from a Habiro/prismatic coefficient object, nor proves a global geometric trace formula. Those requirements of F0.7–8 remain open. A future absolute category must distinguish the rational degree-zero Artin realization, integral derived correction data, and the continuous inertia object, with their actual refinement compatibilities. The three cannot be identified without proof.
