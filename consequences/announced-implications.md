# Alternative deductions among the announced statements

**Status: conditional.** The conclusions in this note are already present in the 41-file statement-only release. None is an additional conjecture beyond the announcement. This note gives written mathematical deductions, not Lean source. A separate external check of AI2 is linked below. The original source declarations were checked directly.

## AI1. Artin holomorphy implies both Dedekind quotient assertions

**Input:** ArtinHolomorphy.ArtinLSeries.ArtinConjecture (ArtinHolomorphy.lean). It gives an entire extension for the L-function of every nontrivial irreducible complex representation of a finite Galois group over a number field, with inertia-invariant Euler factors at every finite place.

**Outputs already announced:** DedekindConjecture.Quotient and DedekindConjecture.Compositum (DedekindConjecture.lean).

The induction and Euler-factor identities are classical Artin formalism; see the number-theory and L-function references in [ramified descent and global spectral benchmark](../references.md#ramified-descent-and-global-spectral-benchmark). The explicit local-factor argument below checks the convention in the released statement.

### Artin formalism, including ramified factors

Let $T/F$ be a finite Galois extension with group $G$. For a prime $\mathfrak p$ of $F$, choose a prime $\mathfrak P$ of $T$ above it, decomposition group $D$, inertia group $I\triangleleft D$ and a lift $\sigma\in D$ of arithmetic Frobenius in $D/I$. For a representation $V$, write

```math
L_{\mathfrak p}(s,V)=\det(1-(N\mathfrak p)^{-s}\sigma\mid V^I)^{-1}.
```

The congruence in IsFrobeniusAt makes $\sigma$ preserve $\mathfrak P$: for integral $x\in\mathfrak P$, $\sigma(x)\in\mathfrak P$, and equality of primes follows. Its induced residue action is arithmetic Frobenius, as required. Changing the lift by an element of $I$ does not change the action on $V^I$. Changing $\mathfrak P$ conjugates the data. In particular these factors are the conventional Artin factors. On direct sums inertia invariants and determinants split, so $L(s,V\oplus W)=L(s,V)L(s,W)$ initially for $`\Re s>1`$.

For a subgroup $H\le G$ put $E=T^H$. The permutation representation $`V_H=\mathbb C[G/H]`$ has an inertia-invariant basis given by sums over $I$-orbits. The $D$-orbits on $G/H$ are in bijection with primes $\mathfrak q$ of $E$ above $\mathfrak p$ (choose a representative $g$, with stabilizer $D\cap gHg^{-1}$). On each such $D$-orbit the action of $D/I$ on its $I$-orbits is transitive. The length of the resulting Frobenius cycle is

```math
[D:I(D\cap gHg^{-1})]=f(\mathfrak q/\mathfrak p).
```

This is the residue-degree identity in the local tower: the image of the stabilizer in $D/I$ is the subgroup fixing the corresponding residue field. A cyclic permutation matrix of length $f$ has determinant polynomial $1-X^f$. Thus the local factor of $`V_H`$ is the product over $\mathfrak q\mid\mathfrak p$ of $(1-(N\mathfrak q)^{-s})^{-1}$. Multiplying all finite factors gives $`L(s,V_H)=\zeta_E(s)`$, including ramified primes.

### Ordinary quotient

For any finite extension $E/F$, take a finite Galois closure $T/F$ and $H=\mathop{\mathrm{Gal}}(T/E)$. The invariant subspace of the transitive permutation representation is precisely the one-dimensional space of constants. By Maschke's theorem,

```math
V_H\simeq \mathbf 1\oplus W,\qquad W^G=0.
```

Decompose $W$ into irreducibles. No summand is trivial because $W^G=0$. Each nontrivial irreducible has an entire L-function by the input, so their finite product with multiplicities gives an entire function $g(s)$ (the empty product is 1). For $`\Re s>1`$ the local identity proves $`g(s)\zeta_F(s)=\zeta_E(s)`$. This is precisely the analytic identity asserted by Quotient. No hypothesis that $E/F$ is Galois is needed.

### Compositum quotient

Let $K,M$ be finite subfields of a fixed algebraic closure of $\mathbb Q$. Write $F=K\cap M$ and $E=KM$. Choose a common finite Galois closure $T/F$; let $G=\mathop{\mathrm{Gal}}(T/F)$, $H=\mathop{\mathrm{Gal}}(T/K)$ and $J=\mathop{\mathrm{Gal}}(T/M)$. Galois correspondence gives

```math
E=T^{H\cap J},\qquad \langle H,J\rangle=G.
```

Use functions on $G$ invariant under right multiplication by a subgroup to realize $`V_H`$ and $`V_J`$ as $G$-subrepresentations of $`V_{H\cap J}`$, where $G$ acts by left translation. A function lying in their intersection is invariant under right multiplication by both $H$ and $J$, hence by their generated subgroup $G$. Thus the intersection is exactly the constants $`V_G=\mathbf1`$.

There is an exact sequence of representations

```math
0\longrightarrow\mathbf1\longrightarrow V_H\oplus V_J\longrightarrow V_H+V_J\longrightarrow0,
```

where the first map sends $a$ to $(a,-a)$ and the second adds the two functions. Maschke splitting gives $`V_H\oplus V_J\simeq\mathbf1\oplus(V_H+V_J)`$. Choose an invariant complement $W$ to $`V_H+V_J`$ inside $`V_{H\cap J}`$. The latter has invariants exactly the constants, already in the sum; consequently $W^G=0$. Combining decompositions,

```math
V_{H\cap J}\oplus\mathbf1\simeq V_H\oplus V_J\oplus W.
```

Artin formalism at every prime and the holomorphy assumption give the entire product $g(s)=L(s,W)$ satisfying

```math
g(s)\zeta_K(s)\zeta_M(s)=\zeta_{KM}(s)\zeta_{K\cap M}(s)\qquad(\Re s>1).
```

This handles even non-linearly-disjoint fields and coincident or nested fields, when $W$ may be zero. In the case $K\subseteq M$, the resulting quotient is 1. This proves both asserted continuations conditional on Artin holomorphy.

## AI2. Four-term height bound implies eventual rational polynomial injectivity

**Provenance:** the conditional rational binomial implication was already observed by Cornelissen (1999), as credited in Poonen's [2010 paper](https://doi.org/10.4064/aa145-2-2), Remark 1.7. This note specializes the argument to the exact announced FourTermEquation bound, not a new implication.

**Input:** FourTermEquation.Arithmetic.PlaneOctic.OffLines and HeightLe (FourTermEquation.lean). For $N\ge7$, $N\ne8$, coefficient vector $c\in(F^\times)^4$, and nonzero tuple $x$ with $`\sum_i c_ix_i^N=0`$ and all distinct-index two-term subsums nonzero, the specified bound is

```math
N H_F(x)\le H_F(c^{-1})+\mathop{\mathrm{ack}}(13,28)\sum_{\mathfrak p:\,\exists i\,v_{\mathfrak p}(c_i)\ne0}\log N\mathfrak p+\mathop{\mathrm{ack}}(13,[F:\mathbb Q]+29)(1+\log|\mathop{\mathrm{Disc}}F|).
```

Here $`H_F`$ is the projective logarithmic height with the field-degree factor (over $\mathbb Q$ it is the ordinary logarithmic height), and $c^{-1}$ denotes componentwise inversion. The parameter 29 in the release is fixed, **not** the exponent $N$. Zero entries of $x$ are allowed. The proof does not evaluate the Ackermann integers.

**Output already announced:** eventual injectivity of $(x,y)\mapsto x^N+3y^N$ over $\mathbb Q^2$ for odd $N$. The release supplies different explicit cutoffs via FueterPolyaConjecture.RationalCase and FueterPolyaExplicit.Statement. Our bound is not claimed to match or improve them.

Take $F=\mathbb Q$, $c=(1,3,-1,-3)$ and suppose a collision $x^N+3y^N=u^N+3v^N$ occurs. The zero tuple is trivial. If no pair of the four signed terms cancels, OffLines applies. Since $`H_{\mathbb Q}(c^{-1})=\log3`$, the only coefficient prime is 3, and the discriminant of $\mathbb Q$ is 1, set

```math
C_3=(1+\mathop{\mathrm{ack}}(13,28))\log3+\mathop{\mathrm{ack}}(13,30).
```

Then $`N h(x:y:u:v)\le C_3`$. If $`N>C_3/\log2`$, choose a primitive integer representative of the rational projective tuple. Its height is the logarithm of its largest absolute coordinate, and if positive would be at least $\log2$. Thus the representative has entries only in $`\{-1,0,1\}`$. Because $N$ is odd, powers leave these entries unchanged. The expression $a+3b$ is injective on that nine-element set of pairs: if $a-a'=3(b'-b)$, the left side has absolute value at most 2, forcing both differences zero. Homogeneity of the original equation under common scaling proves $x=u$ and $y=v$.

If a pair cancels, the complementary pair also cancels since the total is zero. Matching coefficients (the pair with coefficients 1 and -1, or 3 and -3) give equality of matching variables, and the other matching pair gives the other equality, since odd powers are injective in $\mathbb Q$. For a cross pair, if both terms are nonzero, cancellation would imply that $3$ or $-3$ is an $N$-th power in $\mathbb Q$, impossible by the valuation at 3 for $`N>1`$. If a cross pair cancels with a zero term, both its variables vanish; its complement is again a cross pair and must also have both variables zero. These exhaust all pairs. Hence every odd integer $N\ge7$ satisfying the displayed strict height threshold works.

This is an alternative, elementary conditional derivation, not an additional result of the release. An effective uniform binomial strengthening over number fields, with coefficient 5 (priority unverified), is proved in [NC4](../new-consequences/polynomial-injections.md).

A [separate external Lean replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/17) reported by parasxos checks AI2 and its explicit threshold against the original archive declarations. The four-term bound remains a hypothesis; this is not a maintainer replay.

## AI3–AI4. General Skolem from effective truncated Vojta or effective Subspace

See the separate [proof note](skolem-from-vojta.md): AI3 descends computable exceptional loci of torus subvarieties after stabilizer quotients, retaining the slow polynomial coordinate. AI4 extends NC1's bounded-height relation descent to moving polynomial coefficients. Both compute the full zero set, conditional on their respective stated effective hypotheses; no announced numerical tower cutoff is proved.
