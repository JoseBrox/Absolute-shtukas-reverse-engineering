# AI3–AI4 — Effective Skolem from truncated Vojta and, independently, effective Subspace

**Track:** A1 / D4 / D2. **Status:** conditional mathematical proofs; independent Support audit [CP-S09](../checkpoints/CP-S09-skolem-and-local-growth-audit.md) confirms the deductions on their stated inputs; formal verification pending. These are alternative deductions of already announced qualitative algorithmic conclusions, not independent proofs of the input inequalities or priority claims. AI3 assumes only the effective bounded-degree truncated Vojta statement below (in fact only rational points over each input number field). AI4 separately assumes the precise EffectiveSubspace relation bound used by NC1. Neither assumes the Baccetti–Astra cancellation theorem, arithmetic Jacobian bound, effective S-unit solver, moving-target Subspace Theorem, Skolem–Mahler–Lech theorem, or positivity. The algorithms are specified as terminating reductions relative to the stated effective input; no implementation of the Vojta solver or numerical cutoff is claimed.

## 1. Exact effective input for AI3

Assume EV: given a number field $`F`$, a smooth projective geometrically integral $`F`$-variety $`X`$, a reduced geometrically normal crossings divisor $`D`$, an ample line bundle $`A`$, finite height presentations, a proper model with the contact scheme and a fixed finite set $`S`$ of excluded places, and rational $`\epsilon>0`$, one can compute a proper closed subset $`Z\subsetneq X`$ containing $`D`$ and a constant $`C`$ such that, for $`x\in X(F)\setminus Z`$,

```math
h_{K_X+D}(x)\le \delta_F+N^{(1)}_S(D,x)+\epsilon h_A(x)+C,
\qquad \delta_F=\frac{\log|\operatorname{Disc}F|}{[F:\mathbb Q]}.
```

Heights are absolute logarithmic; the count is normalized by $`[F:\mathbb Q]`$ and counts each nonexcluded prime of contact once. The result is a special case ($`r=1`$) of the stated Theorem A in [OpenAI, *Vojta's conjecture and strong Bombieri–Lang*, December 11, 2026](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L224-L292). We use the theorem as a hypothesis, not its proof, and in particular its computable exceptional equations as well as its constant. The ordinary qualitative conjecture, with noncomputable witnesses, is not asserted to suffice. No all-degree version or uniformity over changing fields is needed.

## 2. AI3a — Effective escape from every proper algebraic locus along a power orbit with a slow coordinate

**Theorem.** Under EV, given a number field $`K`$, elements $`\beta_1,\ldots,\beta_r\in K^\times`$ multiplicatively independent modulo roots of unity, and any proper closed subvariety $`W\subsetneq T=\mathbb G_m^{r+1}`$, compute a nonnegative integer $`B_W`$ such that

```math
p(n)=(n,\beta_1^n,\ldots,\beta_r^n)\notin W\qquad(n>B_W,\ n\ge1).
```

The rank $`r=0`$ is allowed. Independence means that $`\prod_i\beta_i^{b_i}`$ is not a root of unity for every nonzero $`b\in\mathbb Z^r`$. In particular this theorem also covers a Laurent polynomial in $`n`$ and the powers of the $`\beta_i`$ with arbitrary fixed algebraic coefficients, provided the polynomial is not zero as a Laurent polynomial.

**Proof.** Work by induction on the dimension of $`W`$, with the empty locus assigned bound zero. Decompose into geometrically irreducible components over a computed finite extension of $`K`$ and take the maximum of the component bounds. At each node all coefficients, the fixed bases and the entire orbit lie in a fixed explicitly presented number field $`F`$; any finite extension is made before taking a height bound at that node. Thus every occurrence of $`\delta_F`$ is a fixed computable constant. In what follows $`W`$ is geometrically integral.

### 2.1. Remove its connected stabilizer

Let $`H=\operatorname{Stab}_T(W)^0`$ and $`q:T\to T/H=:T'`$ be the quotient by its connected stabilizer. These are split tori. In coordinates $`q`$ is a monomial map with rows $`(a_j,b_j)\in\mathbb Z\oplus\mathbb Z^r`$ forming a basis of the saturated annihilator lattice of $`H`$. Its rank $`l`$ is positive, since $`W`$ is proper and nonempty. The quotient splits (extend a basis of the saturated sublattice), and in a splitting $`W=H\times Y`$ for a closed geometrically integral proper $`Y=q(W)\subsetneq T'`$. Indeed every fiber intersecting $`W`$ is entirely in $`W`$. The stabilizer of $`Y`$ is finite, by maximality of $`H`$: the inverse image of a positive-dimensional connected stabilizer of $`Y`$ would strictly enlarge $`H`$ and stabilize $`W`$.

All these data can be obtained by finite exact algebraic algorithms. For clarity, write the ideal of $`W`$ in Laurent coordinates $`z`$ and compute a Groebner basis using inverse-coordinate variables if desired. Introduce translation parameters $`t`$ in another torus. The condition $`tW\subset W`$ is that the translated ideal generators $`f(tz)`$ vanish modulo the ideal of $`W`$; reducing their $`z`$-monomials gives finitely many Laurent polynomial equations in $`t`$. As $`W`$ is irreducible, inclusion is equality. This computes the stabilizer, and geometric component decomposition finds the identity component. Its annihilator lattice is saturated. One may enumerate the characters $`\chi`$ with $`\chi-1`$ in the ideal of $`H`$ until independent ones of rank $`\dim T-\dim H`$ are found, then saturate their lattice by Smith normal form. Its saturation is the full annihilator. Elimination or the split coordinates give $`Y`$ and the inverse images of its subvarieties. All ideal tests here concern finite polynomial data over number fields.

For a quotient coordinate,

```math
q_j(p(n))=n^{a_j}\gamma_j^n,\qquad
\gamma_j=\prod_i\beta_i^{b_{ji}}.
```

If $`b_j\ne0`$, its height satisfies

```math
h(q_j(p(n)))\ge n h(\gamma_j)-|a_j|\log n. \tag{1}
```

The constant $`h(\gamma_j)>0`$ by Kronecker's theorem; a positive rational lower bound can be computed by certified approximation to the algebraic-number height. This uses $`h(xy)\ge h(x)-h(y)`$ and $`h(n)=\log n`$. If $`b_j=0`$, then $`a_j\ne0`$ and $`h(q_j(p(n)))=|a_j|\log n`$.

If $`\dim Y=0`$, compute a common height upper bound for its finitely many points in any one quotient coordinate (exact zero-dimensional algebra and algebraic-number height bounds suffice). If that coordinate has $`b_j\ne0`$, inequality (1) bounds $`n`$ effectively. Otherwise $`|a_j|\log n`$ does so. This handles all translates of subtori, all zero-dimensional cases, and in particular $`r=0`$. From now on $`\dim Y>0`$. Since $`Y`$ is proper in $`T'`$, $`l\ge2`$; the sublattice of characters with $`b=0`$ has rank at most one. Choose a quotient coordinate $`j`$ with $`b_j\ne0`$.

### 2.2. The correct log compactification and truncated boundary

Embed $`T'`$ in $`(\mathbb P^1)^l`$ with reduced boundary $`D_{\rm tor}`$ consisting of coordinate zeros and infinities. Take a smooth projective resolution $`f:X\to\overline Y\subset(\mathbb P^1)^l`$ for which

```math
D=(f^{-1}(D_{\rm tor}))_{\rm red}
```

is a geometrically normal crossings divisor, and choose a dense open $`U\subset Y`$ over which $`f`$ is an isomorphism. The characteristic-zero resolution and principalization algorithms provide these data. Alternatively one can enumerate finite projective presentations, birational maps, a dense isomorphism open and normal-crossings certificates, checking the algebraic conditions by exact ideal tests; existence follows from resolution.

**Important boundary convention:** do not put exceptional divisors over singular points of $`Y`$ inside the torus into $`D`$. They are not toric boundary contacts. The logarithmic Kodaira-dimension theorem for subvarieties of semiabelian varieties (D. Abramovich, [*Subvarieties of semiabelian varieties*, Compositio Math. 90 (1994), 37–52, Theorem 3 and §2.1.4, pp. 45–47](https://www.numdam.org/item/CM_1994__90_1_37_0/)) applies to this convention, including singular $`Y`$. His absolutely logarithmic pluricanonical forms are regular at divisorial valuations centered over $`Y`$ and logarithmic at those over its complement. They are therefore sections of the corresponding powers of $`K_X+D`$: check the prime divisors of $`X`$, using smoothness and normal crossings. Theorem 3 gives their Kodaira dimension $`\dim(Y/\operatorname{Stab}(Y))=\dim Y`$, so $`L=K_X+D`$ is big. This is the classical geometric input; we do not need a claim that the first-order logarithmic Gauss map is finite.

Spread the projective morphism and the boundary over $`\mathcal O_{F,S}`$ after enlarging a finite computable $`S`$ to include all nonunit places of the $`\beta_i`$, the archimedean places and denominators of the presentations. Take the model contact scheme to be the inverse image of the toric boundary; its generic support is precisely $`D`$. A projective model and the extended morphism can be obtained by clearing denominators and using a projective graph. For $`p(n)\in W`$ with $`q(p(n))\in U`$, its lift $`x(n)\in X(F)`$ exists uniquely. At every nonexcluded prime of $`F`$ not dividing $`n`$, all $`q_i(p(n))`$ are units. Properness supplies the reduction of $`x(n)`$ and compatibility with $`f`$ places it off the model contact scheme. Consequently

```math
N_S^{(1)}(D,x(n))\le \frac{1}{[F:\mathbb Q]}\sum_{\mathfrak p\mid n}\log N\mathfrak p
\le \log\operatorname{rad}(n)\le\log n. \tag{2}
```

For the middle inequality use $`\sum_{\mathfrak p\mid p}f_{\mathfrak p}\le [F:\mathbb Q]`$ for each rational prime $`p`$. No prime count of an interior resolution center occurs. Any additional finite model exclusions in EV only decrease the left side.

### 2.3. Effective ample-height comparison

We detail the effectivity of the comparison, not just the existence of an $`O(1)`$. Choose a very ample bundle $`B`$ on $`X`$ and take the ample bundle

```math
A=B\otimes f^*\mathcal O(1,\ldots,1).
```

Present its height using all products of the chosen embedding sections of $`B`$ and the pulled-back standard coordinate sections. By the Segre height identity $`h_A=h_B+\sum_i h(f_i(x))`$; in particular $`h_A(x)\ge h(f_j(x))`$ on our open. Present $`h_L=h_P-h_Q`$ with $`Q`$ and $`P=L\otimes Q`$ very ample, using embedding generators $`q_i`$ and $`p_i`$. Such presentations, and sections of specified line bundles, are computable by finite polynomial/module operations on projective presentations. Twisting by a sufficiently high power of a very ample bundle and searching for embeddings gives $`Q,P`$.

Bigness of $`L`$ yields $`m>0`$ and a nonzero section $`s`$ of $`L^m\otimes A^{-1}`$ (Kodaira's lemma). We can find them by enumerating $`m`$ and computing global sections. Moreover we may impose that every section of $`P^m`$ lifts to a homogeneous polynomial of degree $`m`$ in the chosen embedding coordinates for $`P`$: this holds for all large $`m`$ by Serre vanishing on the embedded ideal sheaf. There exist arbitrarily large eligible $`m`$ with a nonzero $`s`$, by taking powers of an initial section and multiplying by sections of positive powers of $`A`$. Thus a simultaneous search terminates. For every generator $`a_i`$ of $`A`$ and every ordered product of $`m`$ generators of $`Q`$, express the section $`s a_i q_{j_1}\cdots q_{j_m}`$ of $`P^m`$ as such a homogeneous polynomial, by exact linear algebra. These finite polynomials give computable local coefficient bounds $`C_v\ge1`$, with $`C_v=1`$ at almost every finite place, such that outside the zeros of $`s`$,

```math
|s(x)|_v \max_i|a_i(x)|_v\,(\max_j|q_j(x)|_v)^m
\le C_v(\max_i|p_i(x)|_v)^m.
```

Use compatible fiber trivializations at $`x`$ so the products are scalars; at an infinite place use the sum of absolute coefficients and at a finite place their maximum. Summing normalized logarithms, the product formula for the nonzero scalar representing $`s(x)`$ gives, with a computable upper bound $`C_0`$ for the sum of the $`\log C_v`$,

```math
h_A(x)\le m h_L(x)+C_0. \tag{3}
```

In particular no ineffective height comparison is being inserted into EV.

### 2.4. Use Vojta once and descend the exceptional set

Apply EV to $`(X,D,A)`$, with the specified heights and $`\epsilon=1/(2m)`$. It gives $`Z,C`$. On $`X(F)\setminus(Z\cup V(s))`$ combine (3) and EV:

```math
h_A(x)\le 2m\bigl(\delta_F+N_S^{(1)}(D,x)+C\bigr)+2C_0. \tag{4}
```

For an orbit point lifting there, (1), (2) and (4) yield

```math
n h(\gamma_j)\le 2m(\delta_F+C)+2C_0+(2m+|a_j|)\log n. \tag{5}
```

This bounds $`n`$ by a computable integer. For example choose rational $`c>0`$ below $`h(\gamma_j)`$ and rational nonnegative $`A_0,B_0`$ above the constant and logarithmic coefficients. Since $`\log n\le\sqrt n`$ for $`n\ge1`$, any $`n>\max(2A_0/c,(2B_0/c)^2,1)`$ violates $`cn\le A_0+B_0\log n`$. The zero-dimensional cases use this same bound or exponentiation of a fixed height.

The remaining points of $`Y`$ lie in

```math
E=(Y\setminus U)\ \cup\ \bigl(f(Z\cup V(s))\cap Y\bigr).
```

The image is closed by properness. This is a computable proper closed subset of $`Y`$: $`f`$ is birational and the proper closed subsets $`Z,V(s)`$ have dimension less than $`\dim X=\dim Y`$. Its preimage $`W_{\rm exc}=q^{-1}(E)`$ is closed in $`W`$ and has strictly smaller dimension, using $`W=H\times Y`$. Apply the induction hypothesis to its geometric components. Take the maximum of their bounds and the bound in (5). This completes the proof.

The construction terminates because each recursive exceptional branch decreases dimension, even if its degrees or coefficient heights increase. Neither a uniform degree estimate for the exceptional equations nor a height bound on all their rational points is needed. The use of a quotient with finite stabilizer is essential: for a positive-dimensional translate of a subtorus $`K_X+D`$ need not be big. The quotient-coordinate argument also prevents loss of the linear power height when the stabilizer contains all power directions (then the quotient is one-dimensional and its proper locus is finite).

## 3. AI3b — General Skolem and effective full zero set

**Theorem.** Under EV, given any integer, rational, or explicitly represented number-field linear recurrence and its initial block, compute its entire zero set as a finite set and a finite union of arithmetic progressions. For integer inputs of order $`N\ge1`$ with coefficients and initial values of absolute value at most $`M`$, there are total computable functions $`B(N,M)`$ and $`P(N,M)>0`$ bounding the first zero when one exists and giving exact eventual periodicity beyond $`B(N,M)`$. No prescribed tower bound is claimed.

**Proof.** Compute the characteristic splitting field $`K`$ and the exact generalized-eigenspace expansion after the first $`N`$ terms. The companion matrix's zero-root primary component is nilpotent of index at most $`N`$, and the nonzero primary components have the binomial Jordan expansion. Hence for $`n\ge N`$,

```math
u_n=\sum_{\alpha\ne0}F_\alpha(n)\alpha^n,\qquad F_\alpha\in K[X].
```

All polynomials are computed by exact linear algebra in the splitting field. Take $`P`$ divisible by the order of the finite roots-of-unity group $`\mu(K)`$. For every $`0\le j<P`$, substitute $`n=N+j+Pm`$, merge equal $`\alpha^P`$ and discard identically zero polynomial coefficients. This gives

```math
u_{N+j+Pm}=\sum_i Q_i(m)b_i^m.
```

The remaining $`b_i`$ are distinct nonzero elements, all $`P`$th powers in $`K`$. Their generated subgroup $`\Gamma`$ is torsion-free: if a product of the $`P`$th powers is torsion then the corresponding product before taking $`P`$th powers is torsion and its $`P`$th power is 1. Compute a basis $`\beta_1,\ldots,\beta_r`$ of $`\Gamma`$ from the exact $`S`$-unit group of $`K`$ containing the bases, using the same certified group and Smith-normal-form arithmetic as [NC2](../new-consequences/effective-toric-mordell-lang.md#nc2-effective-mordelllang-for-algebraic-tori-and-exponential-diophantine-equations). The basis is multiplicatively independent modulo torsion. Express $`b_i=\beta^{e_i}`$ with distinct exponent vectors $`e_i`$. Rank zero is allowed.

If the expansion is empty, the entire class is zero. Otherwise the Laurent polynomial

```math
G(t,z)=\sum_i Q_i(t)z^{e_i}
```

is nonzero, since its distinct monomials in $`z`$ have nonzero coefficient polynomials. Its zero locus is proper in $`\mathbb G_m^{r+1}`$, and for $`m\ge1`$ the zeros on this class are precisely the visits $`(m,\beta_1^m,\ldots,\beta_r^m)\in V(G)`$. AI3a computes their cutoff; check all indices up to that cutoff, including $`m=0`$. Check the initial transient separately. Collect all finite zeros and the whole zero classes as the promised union. This also handles a polynomial times a single exponential, and an identically zero recurrence. The standard order-zero convention (zero sequence) is immediate if included.

For fixed integer bounds $`N,M`$, there are finitely many possible coefficient/initial blocks. Run this terminating algorithm for each, take the maximum of finite-zero indices and of the starts of all zero progressions, together with $`N`$, and take the least common multiple of the computed periods (use 1 if none). These operations give the uniform computable stopping and periodicity bounds, albeit without any useful complexity estimate. A period depending only on $`N`$ can also be chosen from the finite possible orders of roots of unity in degree at most $`N!`$ (enumerate $`\varphi(l)\le N!`$, or use the elementary bound $`\varphi(l)\ge\sqrt{l/2}`$). The recurrence itself is evaluated exactly, so no numerical zero decision is used.

This proves the qualitative algorithmic content of SkolemDecidable and SkolemZeroSet, not the particular numerical cutoff functions of the announcement. It is an effective proof of the Skolem–Mahler–Lech description without using that theorem as input.

## 4. AI4 — Separate shorter deduction from the announced EffectiveSubspace

The project already has a second route, independent of AI3 and of the external Jacobian proof. Assume only the precise EffectiveSubspace statement used in [NC1](../new-consequences/effective-toric-mordell-lang.md#nc1-effective-solution-of-every-s-unit-equation): the local independent-frame product inequality with threshold proportional to $`1+\log|\operatorname{Disc}K|+\sum_{\mathfrak p\in S}\log N\mathfrak p+\text{listHeight}`$ implies a nonzero exceptional linear relation of bounded projective height depending on the fixed forms/dimension, not on $`S`$ or the point. In particular use its $`n=0`$ parameter and zero-height forms.

After the same exact residue-class decomposition of §3, consider a nonempty sum $`V(m)=\sum_{i=1}^s Q_i(m)b_i^m`$ with nonzero polynomial coefficients and pairwise non-torsion quotients of bases. Compute and exclude the finitely many integer roots of the $`Q_i`$ (check them in $`V`$). Standard height inequalities give computable $`A,B`$ with $`h(Q_i(m))\le A+B\log(m+1)`$ for all $`m\ge0`$. At an actual zero outside those roots let $`x_i=Q_i(m)b_i^m`$, and let $`S_m`$ consist of the fixed support of the bases and the supports of the $`Q_i(m)`$. For each nonzero algebraic number $`a`$ the sum of normalized logarithms of its support primes is at most $`2h(a)`$ by the product formula. Therefore $`\sum_{\mathfrak p\in S_m}\log N\mathfrak p=O(\log(m+1))`$ with computable constants. Also, for distinct indices,

```math
h(x_i/x_j)\ge m h(b_i/b_j)-h(Q_i(m))-h(Q_j(m)).
```

The case $`s=1`$ is polynomial root finding. For $`s=2`$ the equality $`x_1/x_2=-1`$ forces a computable cutoff by this lower bound. For $`s\ge3`$ apply exactly the NC1 forms $`X_1,\ldots,X_{s-1},-\sum X_i`$ to $`x=(x_1,\ldots,x_{s-1})`$. At every included place omit the form of maximum absolute value. They are independent, their coefficient heights are zero, and the product formula gives precisely $`\exp(-d h(x_1:\cdots:x_s)-(s-1)d h(x))\le\exp(-s d h(x))`$ with $`d=[K:\mathbb Q]`$. Outside $`S_m`$ and infinity all terms are units. This meets the announced threshold inequality, while $`h(x)\ge h(x_1/x_2)`$ grows at least linearly minus a logarithmic error. Above a computable cutoff it follows that

```math
\sum_{i=1}^{s-1} c_i Q_i(m)b_i^m=0,\qquad c\ne0,\quad h(c)\le C_s
```

for the fixed exceptional-height bound $`C_s`$ supplied by the assumed theorem. There are finitely many candidate $`c`$ up to scalar, computably enumerated via NC1's Northcott construction (a finite superset suffices). For each nonzero candidate, discard zero coefficients and recursively bound the zeros of that new exponential polynomial with at most $`s-1`$ terms. It has nonzero polynomial coefficients and still pairwise non-torsion base quotients. The recursion decreases the number of terms and terminates. Taking all candidate cutoffs and the small-index bounds yields a cutoff for $`V`$. Evaluation of the original recurrence then gives the full exact zero description as in §3. It is not necessary to compute any $`S_m`$ in advance or solve a varying $`S`$-unit equation: only its explicit logarithmic cost is used.

Thus the repeated-root gap in NC1's approach is closed under the exact announced EffectiveSubspace assumption. This does not derive that exceptional-relation theorem from ordinary Vojta; AI3 instead derives Skolem from EV directly.

## 5. Boundaries, provenance and follow-up

- Both routes concern exact zeros. They do not give the quantitative local noncancellation of a nonzero sum needed for positivity; positivity and the explicit announced tower bounds remain separate.
- The two arguments use only classical torus geometry and effective height/number-field operations together with their explicitly stated alternative effective inequalities. The geometric theorem of Abramovich is essential to AI3; its logarithmic convention was checked in the original article. Priority for these exact implications has not been established.
- The public [Baccetti–Astra repository, release v1.0.0 (31fa2fa0a4895f0bd7d2bbe0518a1d750a43c5fb)](https://github.com/fcescob/skolem/tree/31fa2fa0a4895f0bd7d2bbe0518a1d750a43c5fb) is a distinct, motivating comparison. Its own route uses the arithmetic Jacobian estimate behind OpenAI's Vojta proof and also treats local growth and simple positivity. Neither its theorem nor proof machinery is an input to AI3 or AI4. The external authorship is GPT-6.3 Astra, piloted and directed by [Francesco Baccetti](https://github.com/fcescob), with the pinned OpenAI arithmetic Jacobian and TauCeti/PaperLib inputs. [CP-S09](../checkpoints/CP-S09-skolem-and-local-growth-audit.md) audits this distinct route; source inspection is not an independent Lean replay.
- No new unconditional foundational gate or independent verification of the December Vojta proof is claimed. The reduction is algorithmic at the level of mathematical existence/termination; we have not run a Vojta proof search or implemented the general resolution-and-height pipeline.

**Further deductions:** [AI5–AI7](skolem-local-growth-from-vojta.md) obtain effective local growth, simple and restricted repeated-root positivity, and effective toric Mordell–Lang directly from EV. These do not follow from the zero-set algorithm alone.
