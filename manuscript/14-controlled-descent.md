# 14 — Controlled stable reduction and exact genus-zero calibration

**Status:** explicit descent bounds and a conditional reduction of the global problem to semistable marked curves. The descent and genus-zero metric comparisons are unconditional; the final sharp height inequality is not. Tracks F0.5a–d. Uses Chapters 2 and 13.

**Sources.** Controlled stable reduction uses the Deligne–Mumford Jacobian criterion (Theorem 2.4), Grothendieck's potential semistability and inertial criterion (SGA 7 I, Exposé IX, Proposition 3.5 and Théorème 3.6), and Serre's different bound (*Local Fields*, Ch. III §6). See [controlled reduction](../references.md#controlled-reduction-and-effective-charts). The field-degree and additive conductor-budget calculation below specializes these classical inputs to the marked-disc comparison.

## DSR1. A bounded-degree splitting and stable-reduction field

Let $C/K$ be a smooth projective geometrically connected curve of genus $g$, with a rational distinguished point $P$ and a reduced divisor of degree $n$ away from $P$. Assume $`2g-2+n+1>0`$. Let $B$ be the set of finite primes at which the pointed curve with its entire divisor does not admit smooth proper separated finite étale marked reduction. In particular the distinguished section is disjoint from the other marks in the good model.

For $g\ge1$ put

```math
M_{g,n}=n!\,|\mathop{\mathrm{GL}}_{2g}(\mathbb F_3)|\,|\mathop{\mathrm{GL}}_{2g}(\mathbb F_5)|,
```

with $`|\mathop{\mathrm{GL}}_m(\mathbb F_\ell)|=\prod_{i=0}^{m-1}(\ell^m-\ell^i)`$. For $g=0$ put $`M_{0,n}=n!`$. Write $`d_K=[K:\mathbb Q]^{-1}\log|\mathop{\mathrm{Disc}}K|`$ and $`r_K(B)=[K:\mathbb Q]^{-1}\sum_{v\in B}\log Nv`$.

**Theorem DSR1.** There is an explicitly specified finite Galois extension $E/K$ of degree dividing $`M_{g,n}`$ such that all marks split and the marked curve has stable reduction at every finite place of $E$. The extension is unramified outside $B$ and the primes above 3 and 5 (outside $B$ alone for $g=0$). If $`B_E`$ denotes the actual bad-prime set for smooth separated marked reduction after extension, then

```math
r_E(B_E)+d_E\le r_K(B)+d_K+\log M_{g,n}+\log15.
```

The $\log15$ may be omitted in genus zero.

**Proof of existence and degree.** Adjoin the field of definition of all geometric marks. For positive genus also adjoin the coordinates of the entire 3- and 5-torsion subgroups of the Jacobian $J$ of $C$. The extension is Galois, with group a subgroup of the product of the permutation group on the marks and the two linear groups indicated above. This proves divisibility of the degree.

At a finite place of $E$ choose $\ell=3$ if its residue characteristic is not 3, and $\ell=5$ otherwise. Inertia acts trivially on $`J[\ell]`$, hence its matrices on the $\ell$-adic Tate module lie in $`1+\ell M_{2g}(\mathbb Z_\ell)`$. Potential semistability of the abelian variety implies that each inertia matrix has all eigenvalues roots of unity: a positive power acts unipotently. The congruence to the identity implies every eigenvalue $\alpha$ satisfies $`v_\ell(\alpha-1)\ge1`$ (apply the integrality of eigenvalues to the matrix $(A-1)/\ell$). A nontrivial root of unity cannot satisfy this for odd $\ell$: if its order has a nontrivial prime-to-$\ell$ part, its reduction is not one; otherwise its order is $\ell^a$ and $`v_\ell(\alpha-1)=1/(\ell^{a-1}(\ell-1))<1`$. Thus every inertia matrix is unipotent. Grothendieck's inertial criterion gives semistable reduction of $J$.

For $g\ge2$ the Deligne–Mumford criterion gives stable unmarked reduction of $C$ from semistable reduction of its Jacobian. For $g=1$ the rational point identifies the curve with its Jacobian, and semistable elliptic reduction gives a semistable curve model. For $g=0$ the rational point identifies the curve with a projective line, already admitting a smooth proper model. In each case the rational markings can be separated on a semistable model without further ramified extension. One standard construction is to resolve the nodal singularities of the total model (a local equation is $xy=\pi^e$ after a possible unramified splitting of the branches), obtaining a regular semistable model; rational sections then cannot meet nodes, since at a regular node $xy=\pi$ both coordinates cannot have positive integral valuation. Blow up their finitely many collisions in smooth parts of the special fiber until they are disjoint, and contract unstable components in the pointed model. Blowing up such a smooth point preserves the reduced semistable fiber. Any unramified local branch splitting used for this construction descends by uniqueness of the stable marked model and faithfully flat unramified descent. This is the usual marked semistable-model construction and proves existence over each indicated local DVR.

**Ramification and support.** At a prime of good separated reduction outside 3 and 5, the marked divisor extends finite étale, and the good-reduction Jacobian has finite étale 3- and 5-torsion. Therefore the constructed extension is unramified there. A good marked model remains good after any extension, so $`B_E`$ is contained in the inverse image of $B$.

**Budget.** Put $`B^+=B\cup\{v:v\mid15\}`$ in positive genus, and $B^+=B$ in genus zero. The logarithmic different identity of L3, applied to this enlarged boundary, gives

```math
r_E(B_E)+d_E\le r_K(B^+)+d_K+
\frac1{[E:\mathbb Q]}\sum_{w\text{ finite}}
(\delta_{w/v}-(e_{w/v}-1))\log Nw,
```

where outside $B^+$ the extension is unramified and the summand is zero. For local extensions of number fields the different exponent satisfies

```math
e_{w/v}-1\le\delta_{w/v}\le e_{w/v}-1+\mathop{\mathrm{ord}}_w(e_{w/v}).
```

For the upper bound, pass first to the maximal unramified subextension, then use an Eisenstein polynomial for a uniformizer of the totally ramified extension. The different is generated by its derivative. Its nonzero terms evaluated at the uniformizer have distinct valuations modulo the ramification index, and the leading derivative term has valuation $`e-1+\mathop{\mathrm{ord}}_w(e)`$. The minimum is no greater than this value. This is the standard different estimate in Serre, *Local Fields*, Ch. III, §6.

Since $E/K$ is Galois, each $`e_{w/v}`$ divides $`[E:K]`$ and thus $`M_{g,n}`$. For a rational prime $p$, its part in the normalized wild excess is bounded by

```math
\frac{\sum_{w\mid p}e(w/p)f(w/p)}{[E:\mathbb Q]}
 v_p(M_{g,n})\log p
=v_p(M_{g,n})\log p.
```

Summing over rational primes bounds the excess by $`\log M_{g,n}`$. Finally $`r_K(B^+)-r_K(B)\le\log15`$, by $`\sum_{v\mid p}f(v/p)\le[K:\mathbb Q]`$. This proves the claimed bound. ∎

This bound does not require the extension to be tame. It gives a uniform additive loss, independent of the original field degree and the size of the original conductor. The extension is computably specified by finite algebraic data: the marked point scheme and the two finite torsion group schemes. Given equations for the curve and its Jacobian, exact polynomial elimination and splitting-field algorithms suffice to compute it. No actual Jacobian computation or local stable-model algorithm has been executed here.

### DSR2. The sharp leading coefficient survives descent

Suppose one could prove the target sharp inequality for *already stable-reducible split marked curves over their given ground fields* of degree at most $D$, with constants uniform in that degree range. For original degree at most $d$, take $`D=d M_{g,n}`$ and the field of DSR1. The stable cotangent degree is unchanged by extension, by S5. Applying the assumed inequality over $E$ and then DSR1 gives the same leading coefficient $1+\epsilon$ over $K$, with an additional additive constant at most $`(1+\epsilon)(\log M_{g,n}+\log15)`$. Thus it is enough to prove the cornerstone in the everywhere-stable case; wild ramification need not consume any part of the desired leading coefficient. This is a conditional reduction, not a proof of that inequality.

## DSR3. The actual genus-zero difference height in the source

In SharpMordellConjecture.lean, the genus-zero part of Pair.DiscLe uses IsPolynomial and diffHeight: a generator $u$ of the rational function field with a pole at the distinguished point, and the projective height of all pairwise differences of the roots of the reduced marked polynomial.

In the classical formulation $u$ is a degree-one coordinate on the projective line, taking $P$ to infinity. After splitting the $n\ge2$ marks, write their distinct coordinates as $`\alpha_1,\ldots,\alpha_n`$. Two such coordinates $u$ differ by an affine transformation, so the projective height of the vector $`(\alpha_i-\alpha_j)_{i,j}`$ is independent of the coordinate. It is also invariant under permutation of the roots and normalized field extension. Put

```math
M_v=\max_{i,j}|\alpha_i-\alpha_j|_v.
```

The projective logarithmic height of this vector is the normalized sum of $`\log M_v`$, including the usual infinite multiplicities. Zero entries pose no problem, since the vector is nonzero.

Use $t=1/u$ as the reference formal parameter at $P$ and the affine coordinate $`z=1/(u-\alpha_1)`$ near $P$. These have the same leading coefficient at $P$. The omitted marks in $z$ are infinity and $`1/(\alpha_i-\alpha_1)`$ for $`i>1`$. The argument of R1, using the zero-free criterion at finite places and Koebe at infinity, gives exactly

```math
R_{{\mathrm{emb}},v}(t)=M_v^{-1}\quad(v\text{ finite})
```

and

```math
M_v^{-1}\le R_{{\mathrm{emb}},v}(t)\le 8 M_v^{-1}\quad(v\text{ infinite}).
```

For the infinite inequality use $`\max_i|\alpha_i-\alpha_1|\le M_v\le2\max_i|\alpha_i-\alpha_1|`$. For the finite equality the ultrametric inequality gives equality of those two maxima. Therefore the geometric embedded-disc height $`h_{\mathrm{emb}}`$ and the source difference height $`h_{\mathrm{diff}}`$ satisfy

```math
h_{\mathrm{diff}}-\log8\le h_{\mathrm{emb}}\le h_{\mathrm{diff}}.
```

Combining with S5 yields the comparison with the intrinsic cotangent degree

```math
h_{\mathrm{diff}}-\log8-2\pi\le h_\psi^{\mathrm{st}}\le h_{\mathrm{diff}}.
```

This handles the actual separate genus-zero height definition, rather than mistakenly applying the positive-genus pole band at $g=0$. For $n=2$ the difference height is zero, as expected for three marked points. For the hyperbolic source range $n\ge3$ it gives a uniform comparison with the usual logarithmic cotangent height. This is a classical comparison, not a Lean kernel verification of IsPolynomial or IsHeightOfPsi.

## What is left

DSR1 controls the field degree and conductor-plus-discriminant cost of passing to stable models. S5 and DSR3 identify the intrinsic height on those models. A separate global arithmetic inequality for that height remains mandatory. The existence of bounded-degree torsion fields and exact local metric descent do not impose an upper bound on the height of their marked moduli point.
