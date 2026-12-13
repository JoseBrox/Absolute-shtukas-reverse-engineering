# S07-F — Controlled field classes, cyclic normalization and relative closures

Arithmetic appendix to [S07-T](controlled-towers.md). The field constructions and finite-group lemmas below are ordinary arithmetic/group-theoretic deductions. Their Diophantine consequences retain the intermediate hypotheses and proof-search convention of S07-T. We distinguish inherited estimates (especially IR61's radical construction) from the improvements in their use.

Throughout let $d=[F:\mathbb Q]$, $W=1+\log(2d)$, $\delta_F=\log|\mathrm{disc}(F)|/d$, $E=W+\delta_F$, and use the adaptive cost $\mathcal G$ of (T1). The geometric input and positive rational tolerance are fixed. The same exceptional locus and constant from S07-T may be used for every supplied presentation; the arithmetic conversion factors below can then enlarge the constant without changing that locus.

## 1. Bounded steps and every subfield of a division tower

Let a tower have relative degrees $r_i\le M$. By the small primitive integer construction in S07-T §3, choose its generators with

$$
 h(\theta_i)\le h_\square(\theta_i)\le4 E_{F_i}\le4E.
$$

The log root discriminant is nondecreasing through extensions by the discriminant tower formula; the log degree is too. Every strict step has degree at least two, so $l\le\log_2 d\le2W$. Consequently

$$
 \mathcal G(F;\mathfrak t)
 \le (1+l)^2(1+4M)E
 \le 9(1+4M)W^2E.                                                \tag{F1}
$$

The arithmetic multiplier is explicit in $M$. Thus (conditional on S07-T) one obtains a proof-search effective estimate with field error $O_M(EW^2)$, i.e. $O_M((1+\delta_F)W^3)$. This strengthens CP-S06.1 by effectivity.

**Subfields, not just full division fields.** Main's [CP083-T](CP083-normal-filtration-towers.md), published while this work was in progress, independently establishes the elementary normal-filtration subfield lemma and its qualitative conditional application. More generally, if $G$ has a descending chain of subgroups normal in $G$ with successive indices at most $M$, then $HP_i$ gives the same bounded-step tower for every subfield. Thus the new effective theorem applies to the entire CP083-T class, including subfields of arbitrary finite composita of bounded-rank division fields with a fixed finite set of coefficient primes. The elementary tower construction is not claimed as new relative to CP083-T. We spell out the congruence example to make the actual field cost explicit.

Let $N/K$ be finite Galois, with a faithful representation of its group $G$ in $\mathrm{GL}_a(\mathbb Z/p^j)$ for a prime $p$, fixed rank $a$, and $j\ge1$. Let $F=N^H\supset K$ for any subgroup $H$, not necessarily normal. Put $P_i=G\cap\ker(\mathrm{GL}_a(\mathbb Z/p^j)\to\mathrm{GL}_a(\mathbb Z/p^i))$ for $1\le i\le j$, $P_0=G$. Each $P_i$ is normal, $P_j=1$, and $HP_i$ is a subgroup. The descending chain

$$
 G=HP_0\supset HP_1\supset\cdots\supset HP_j=H
$$

gives a tower from $K$ to $F$ after deleting repetitions. For $i\ge1$, its step index is

$$
 [HP_i:HP_{i+1}]=[P_i:P_i\cap HP_{i+1}]
     \le[P_i:P_{i+1}]\le p^{a^2},
$$

by the additive matrix congruence quotient. The first index is at most $|\mathrm{GL}_a(\mathbb F_p)|\le p^{a^2}$. Insert $K/\mathbb Q$ as one initial step if needed. Thus take $M=\max([K:\mathbb Q],p^{a^2})$ in (F1). No discriminant or degree of the full Galois field $N$ is charged to $F$; only the actual field's degree and different enter (F1). This works uniformly in the level, the representation and the subgroup. For fixed $K,p,a$ the exponent is three on $W$ after removing $1+\delta_F$; if $p$ grows, the displayed dependence on $p$ is explicit.

For elliptic curves take $a=2$ and the faithful Galois action on the full finite division module $E[p^j]$. This covers every intermediate point field inside a full division field over a fixed base, including non-Galois coordinate fields. If a desired point field does not contain $K$, first compose with the fixed $K$ and use the different base-change inequality; it adds only a fixed degree and discriminant cost. If the point lies in a varying larger field not of this form, this lemma alone supplies no bound on its auxiliary overfield.

## 2. A mixed cyclic normalization theorem

The direct cost (F1) charges large relative degrees even when the step is cyclic. IR61 and IR67 address cyclic steps by radical normalization. We recall the exact arithmetic and combine it with S07-T's adaptive schedule, so large retained steps need not be charged at every level.

**Theorem S07-F1.** Given any tower $\mathfrak t$ of $F$, select any subset of its cyclic Galois adjunctions to normalize, and keep the remaining generators $\theta_i$ (the retained steps). There exists an overfield $L/F$ with an actual tower presentation $\mathfrak u$ for which

$$
 \mathcal G(L;\mathfrak u)
 \le C_{\rm ar}\left[
 W^3E+
 \left(\sum_{i\text{ retained}}\sqrt{r_i h(\theta_i)}\right)^2
 \right],                                                        \tag{F2}
$$

where $C_{\rm ar}$ is an absolute computably bounded constant. One may use the coarse value $10^5$ in the estimates below (using the short-basis bound of IR52). In particular all cyclic towers admit the cost $O(W^3E)$, now proof-search effective by S07-T. With one large retained step the cost is $O(W^3E+r_i h(\theta_i))$, regardless of the number of cyclic adjunctions.

The arithmetic proof is a specialization of the radical construction in [IR61 §§3–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/63-small-generators.md), with new use of the adaptive cost. The earlier theorem already gives qualitative cyclic-discount estimates; no novelty is claimed for its Kummer and Minkowski construction.

### 2.1. The cyclic ramification support

First adjoin $\mu_d$ to all stages. The resulting top $F'=F(\mu_d)$ has $W_{F'}\le2W$, $\delta_{F'}\le\delta_F+\log d\le E$. The latter follows from the derivative of $X^d-1$ and the relative different divisibility. Actual degrees $r_i'$ divide $r_i$ for cyclic steps, and are no larger for other steps; their logarithmic sum is at most $\log d$. Delete trivial steps.

A selected cyclic step $K'/K$ of degree $r$ in this enlarged tower is Kummer, since $\mu_r\subset K$. Choose $\theta\ne0$ with $K'=K(\theta)$, $\theta^r=c\in K^\times$. A primitive character projector for the cyclic group is nonzero by linear independence of automorphisms, and a nonzero vector in its image generates the extension. No height bound on $c$ is assumed.

Write $v_{\mathfrak p}$ for the normalized discrete valuation on $K$, and define

$$
 R_c=\frac1{[K:\mathbb Q]}
       \sum_{r\nmid v_{\mathfrak p}(c)}\log N\mathfrak p.
$$

If $r\nmid v_{\mathfrak p}(c)$, the valuation of $\theta$ at every prolongation, in the retained base normalization, is fractional. Thus every such component has ramification index at least two. The different exponent is at least $e_w-1$, and the local normalized relative discriminant cost is at least half the prime weight. Hence

$$
                  R_c\le2(\delta_{K'}-\delta_K).                 \tag{F3}
$$

This sharper bound uses the actual Kummer relation, not the general pair-average support estimate of IR67. The sum of $R_c$ over all selected steps is at most $2\delta_{F'}$ by telescoping the different.

### 2.2. Integral small radicands

Let $J=\lceil\log_2 r\rceil$. We construct $J+1$ nonzero integers $b_j\in\mathcal O_K$, $0\le j\le J$, with

$$
 \begin{split}
 h_\square(b_j)&\le3(R_c+(J+1)\delta_K),\\
 s_K\!\left(\prod_{j=0}^J b_j\right)
     &\le R_c+(J+1)\delta_K/2,                                   \tag{F4}
 \end{split}
$$

where $s_K$ denotes the normalized log weight of the prime support. Adjoining their $r$-th roots supplies $\theta$. The following proof also handles a nonintegral $c$.

Use weighted Minkowski on the fractional ideal $\prod\mathfrak p^{-\lfloor v_{\mathfrak p}(c)/r\rfloor}$, with archimedean radii $e^T|\sigma(c)|^{-1/r}$, where $T$ is the normalized sum of the fractional parts $\{v_{\mathfrak p}(c)/r\}$ times log norms. Their product equals the ideal norm, and $0\le T\le R_c$. The weighted Minkowski bound gives a nonzero $\lambda$ in the ideal, with each radius enlarged by $e^{\delta_K/2}$. Then $u_0=\lambda^r c$ is integral, with $h_\square(u_0)\le r(R_c+\delta_K/2)$ and support weight at most $R_c+\delta_K/2$: the added ideal of $\lambda$ has normalized log norm at most $\delta_K/2$.

For $0\le j<J$ choose a nonzero $u_{j+1}$ in the ideal of exponents $\lceil v_{\mathfrak p}(u_j)/2\rceil$ by the same weighted bound, with radii $e^{T_j/2}|\sigma u_j|^{1/2}$, where $T_j$ is the normalized weight of the primes with odd order in $u_j$. Then $b_j=u_{j+1}^2/u_j$ is integral,

$$
 h_\square(b_j)\le T_j+\delta_K,\qquad
 h_\square(u_{j+1})\le\tfrac12(h_\square(u_j)+T_j+\delta_K).
$$

Each new prime in the union of supports costs at most the added ideal norm $\delta_K/2$, so $T_j\le R_c+(j+1)\delta_K/2$. Put $b_J=u_J$. The recurrence and $2^J\ge r$ give

$$
 h_\square(u_J)\le 2R_c+(J+3)\delta_K/2.
$$

This and the preceding individual bounds imply (F4). The exact identity is

$$
 \lambda^r c=u_0=b_J^{\,2^J}\prod_{j<J} b_j^{-2^j}.
$$

Thus after adjoining roots and $\mu_r$, the actual Kummer generator is recovered, up to a known factor in $K^\times\mu_r$. No assumption about the individual degrees of the radicands is needed; they may be redundant.

### 2.3. Auxiliary field budget and adaptive cost

Let $L$ be obtained from $F'$ by adjoining all the selected roots in (F4). Each $r$ divides $d$, so $L/F'$ is Galois, being a compositum of splitting fields of binomials over the field containing $\mu_d$. Its relative degree has logarithm at most

$$
 \sum_{\text{selected }i}(J_i+1)\log r_i'\le5 W^2,
$$

because $J_i+1\le3\log_2 r_i'\le5\log r_i'$. The total number of radicands is at most $5W$. Their union of supports has weight at most $2\delta_{F'}+(5W/2)\delta_{F'}\le5WE$, by (F3)–(F4) and monotonicity of $\delta$; support weight cannot increase after extension. Apart from primes dividing $d$, this contains every possible ramified prime of $L/F'$. The primes dividing $d$ cost at most $\log d\le W$ in normalized weight. The local different exponent for a characteristic-zero Galois extension is at most $e_w-1+v_w(e_w)$, using the discrete valuation upstairs. One proof passes to the maximal unramified subextension and differentiates an Eisenstein polynomial: its nonzero differentiated terms have distinct valuations modulo the ramification index. Thus the tame part costs at most the support weight, and the wild part costs at most the log relative Galois degree, since $e_w$ divides that degree. Therefore

$$
 \delta_L\le12WE,\qquad
 W_L\le7WE,\qquad E_L\le24WE.
$$

These deliberately loose constants also cover $F=\mathbb Q$, empty selections, and bounded degrees. Each $h_\square(b_j)\le30WE$ by (F3)–(F4).

An actual tower to $L$ begins at $\mathbb Q(\mu_d)$. Traverse the original enlarged stages in order. At a selected cyclic step adjoin the indicated $r_i'$-th roots of the small integers, which are already defined in the preceding enlarged field; the exact product identity recovers the original stage. At a retained step adjoin the original generator. Every intermediate field lies in $L$, and the final one contains $F'$ and all auxiliary roots, so it equals $L$. There are at most $1+l+5W\le8W$ nontrivial adjunctions. A radical generator has relative degree times absolute height at most $h_\square(b_j)\le30WE$, since the degree is at most $r_i'$ and the height of the root is $h(b_j)/r_i'$. The root-of-unity initial generator has height zero. Retained generators have relative degree at most the original $r_i$ and unchanged height.

It follows that the square root of the adaptive cost of this actual tower is at most

$$
 72W\sqrt{WE}+\sum_{i\text{ retained}}\sqrt{r_i h(\theta_i)}.
$$

For the common part use $\sqrt{E_L}\le5\sqrt{WE}$, each root step at most $8\sqrt{WE}$, and for a retained step use $\sqrt{E_L+r_i h}\le\sqrt{E_L}+\sqrt{r_i h}$. Squaring and using $(a+b)^2\le2(a^2+b^2)$ proves (F2), with the stated safe absolute constant. This is a true auxiliary-field calculation, not an assertion that the primitive generator of a large cyclic extension has small height in its original field.

**Division fields at varying prime.** For a full division field $F=K(E[p^j])$ over fixed $K$, let $r_1=[K(E[p]):K]$. The extension from the first division level to the full one is Galois with a finite $p$-group, and can be traversed by cyclic prime-degree steps. Include $K/\mathbb Q$ and the first level as retained steps, using integral primitive generators of height at most $4E$. Normalize the later cyclic steps. Formula (F2) gives an effective conditional error

$$
                  O_K\big(E(W^3+r_1)\big).                       \tag{F5}
$$

The potentially expensive residual-image field is paid once, rather than multiplied by the square of the entire tower length. For fixed $p$, (F1) is stronger; for growing $p$ the two bounds may be minimized. Formula (F5) is for full fields or an actual presentation with the stated cyclic tail; for arbitrary nonnormal subfields use (F1) or the controlled overfield lemma below. It does not assert a uniform polylogarithmic bound for arbitrary residual images of unbounded order.

## 3. Sharper relative normal closures: solvable and bounded nonabelian factors

IR61 §5 passes to a compositum of *relative* normal closures rather than the possibly huge absolute normal closure. We improve its field-size bound using established finite-group theorems.

**Theorem S07-F2.** Suppose $F/K$ has solvable normal closure over a fixed $K$. There is an actual overfield $P/F$ with $W_P=O_K(W)$, $\delta_P=O_K(\delta_F)$, and a tower over $K$ consisting of cyclic adjunctions. Consequently (F2) and S07-T give a proof-search effective field error

$$
                       O_K(W^3E)
                =O_K((1+\delta_F)W^4).                           \tag{F6}
$$

More generally, if the orders of the nonabelian simple composition factors of the normal closure group are bounded by a fixed $M\ge2$, the same estimates hold with constants depending on $M,K$, with the tower consisting of cyclic and bounded-degree ($\le M$) steps. Effectivity with a constant uniform in that class follows with a supplied effective primitive-group order bound for this $M$; the unconditional field arithmetic and the qualitative consequence only need the classical existence of the bound. The solvable case has an explicit absolute order exponent, so it has no such extra numerical input.

This improves the degree/discriminant dependence of the qualitative general solvable and bounded-factor class in IR61 Theorem 2, which used $W^6(W^2+\delta_F)$. The sharper primitive group order theorem is a classical input, not a new group theorem.

**Primitive group bounds used.** P. P. Pálfy, *A polynomial bound for the orders of primitive solvable groups*, J. Algebra 77 (1982), 127–137, [DOI](https://doi.org/10.1016/0021-8693(82)90281-2), and independently Wolf, give $|G_0|\le h^4$ for every finite solvable primitive permutation group of degree $h\ge2$ (a safe weakening of their sharp exponent). L. Babai, P. J. Cameron and P. P. Pálfy, *On the orders of primitive groups with restricted nonabelian composition factors*, J. Algebra 79 (1982), 161–168, [DOI](https://doi.org/10.1016/0021-8693(82)90323-4), give $|G_0|\le h^{c(M)}$ if the orders of the nonabelian composition factors are bounded by $M$. Their more general bounded-classical-dimension statement is not needed here. We checked the primary bibliographic/abstract statements and the explicit solvable order bound; no new proof of these group theorems is claimed.

### 3.1. Motion and normalized discriminants

We recall the exact comparison of IR61 (7). For a finite separable $L_1/K_1$ of degree $h$, with normal closure $N_1/K_1$, let $G_0$ act faithfully on its $h$ embeddings. Suppose every nonidentity element moves at least a fraction $a>0$ of them. For a subgroup $I$ the normalized codimension of fixed vectors in the permutation representation equals

$$
 \frac1{|I|}\sum_{g\in I}\mu(g),\qquad
 \mu(g)=\frac{\#\{\text{points moved by }g\}}{h}.
$$

For the regular representation that codimension is $1-|I|^{-1}$, so it is at most $a^{-1}$ times the former. The Artin conductor–discriminant formula applies to the two permutation representations at every finite prime, with the same nonnegative ramification-group weights. After normalizing by representation dimension and $[K_1:\mathbb Q]$ it gives

$$
             \delta_{N_1}-\delta_{K_1}
        \le a^{-1}(\delta_{L_1}-\delta_{K_1}).                    \tag{F7}
$$

This is a finite arithmetic conductor identity; it uses no analytic Artin holomorphy.

In a primitive solvable group a minimal nontrivial normal subgroup is elementary abelian and regular (its orbits are blocks, and an abelian transitive faithful group is regular). Thus the action is affine on a finite vector space, and each nonidentity affine permutation either has no fixed points or a proper affine subspace of fixed points. One can take $a=1/2$.

If the nonabelian simple factors have order at most $M$, the same lower bound up to a constant holds for primitive groups, as in IR61 §6. Here is the full short argument. Let $V$ be a minimal nontrivial normal subgroup, transitive by primitivity. In the abelian case use the affine argument. Otherwise $V=S^t$ for a nonabelian simple group $S$ of order at most $M$. If a nonidentity $g$ centralizes $V$, it has no fixed point, by transitivity and faithfulness. Otherwise choose $v$ in a single simple factor with $w=[g,v]\ne1$. Conjugation by $g$ permutes the factors, so $w$ belongs to a product of at most two of them. Its $V$-conjugacy class has at most $M^2$ elements. The fraction of points fixed by $w$ in the transitive $V$-action is the fraction of that conjugacy class contained in one point stabilizer: write the action on $V/H$ and count all conjugates. Faithfulness excludes the whole class. Hence $w$ moves at least a fraction $M^{-2}$. Its support lies in the union of the supports of $g$ and a conjugate of $g^{-1}$, so it moves at most twice the fraction moved by $g$. Thus $a=(2M^2)^{-1}$ suffices (including the affine case).

The relative different after base change divides the extended old different, so for any $P_1\supset K_1$,

$$
        \delta_{P_1N_1}-\delta_{P_1}
          \le\delta_{N_1}-\delta_{K_1}.                           \tag{F8}
$$

One can prove the local divisibility after passing to the appropriate unramified extension by taking a local integer generator: the derivative of the new minimal polynomial divides the derivative of the old one evaluated at it; the new different divides the former. Equivalently use the standard different base-change inequality. Normalizing the norms yields (F8); no disjointness is required.

### 3.2. Construct the actual overfield

Choose a maximal strict chain of intermediate fields

$$
 K=F_0\subsetneq F_1\subsetneq\cdots\subsetneq F_m=F.
$$

Each neighboring extension has no intermediate field, hence its relative normal closure $N_i/F_{i-1}$ acts primitively and faithfully on $h_i=[F_i:F_{i-1}]$ embeddings. Its group is a quotient of a subgroup of the original normal closure group over $K$. For solvability this property passes to sections. For the bounded-order-factor hypothesis it also passes to sections: intersect a composition series with the subgroup, then refine the successive embedded subgroups of simple factors. A subgroup of a simple factor of bounded order has bounded-order composition factors; a subgroup of a cyclic prime factor has only cyclic factors. Taking a quotient preserves the bound.

Set $P_0=K,\ P_i=P_{i-1}N_i,\ P=P_m$. Each $P_i$ contains $F_i$; $P_i/P_{i-1}$ is Galois with group a subgroup of the relative closure group. The primitive order bound gives

$$
 \log[P:K]\le\sum_i\log|\mathrm{Gal}(N_i/F_{i-1})|
             \le c(M)\sum_i\log h_i=c(M)\log[F:K].
$$

For solvable groups take $c(M)=4$. By (F7)–(F8) and telescoping,

$$
 \delta_P-\delta_K
     \le a^{-1}\sum_i(\delta_{F_i}-\delta_{F_{i-1}})
      =a^{-1}(\delta_F-\delta_K).
$$

Use $a^{-1}=2$ in the solvable case and $2M^2$ in the bounded-factor case. This gives the asserted controlled log degree and root discriminant, without using the absolute normal closure. Each Galois step $P_i/P_{i-1}$ has a composition chain yielding cyclic prime-degree adjunctions or Galois adjunctions of degree at most $M$. Prepend the fixed field $K$ as a bounded step. For each noncyclic bounded-degree step choose a primitive integer of height at most $4E_P$. Their number is $O_{K,M}(W)$. Formula (F2) over $P$ has retained sum squared $O_{K,M}(W^2E)$, with $W_P=O_{K,M}(W)$, $E_P=O_{K,M}(E)$; hence the cost is $O_{K,M}(W^3E)$. Descend to $F$ as in S07-T.

In particular for solvable normal closures the elementary arithmetic conversion constants can be bounded by explicit constants depending on $K$ using $h^4$, (F3)–(F4), and the small primitive integer bound. Thus the locus and resulting constant in (F6) are computable by the same tower proof search, not just separately for each degree. For the more general fixed bounded-order class, the numerical primitive order exponent $c(M)$ is an additional classical constant; a uniform algorithm in the *input* $M$ can be claimed when an effective bound for it is supplied. This is distinct from the universal computed constant for the supplied cost (T1).

## 4. An explicit quotient-discriminant lemma for virtually nilpotent groups

This subsection is a separate elementary arithmetic strengthening. Unlike the preceding relative-closure construction, it produces an auxiliary extension of **bounded relative degree over the actual point field**, with constants independent of the primes in a nilpotent radical. It may be useful when the field extension itself, rather than only its log degree, must be controlled.

### 4.1. A motion lemma for a normal p-subgroup

Let $G$ act faithfully and transitively on a finite nonempty set $\Omega$, with a normal $p$-subgroup of index at most $M$. Replace it by $P=O_p(G)$, the largest normal $p$-subgroup; its index $m=[G:P]\le M$. Then

$$
       g\notin P\quad\Longrightarrow\quad
            \mu(g)\ge\frac{1}{2M^2}.                             \tag{F9}
$$

**Proof.** The $P$-orbits are blocks of equal size, and their number is at most $m$. A nonidentity element $x$ of order prime to $p$ moves at least a fraction $1/(2m)$. If it moves a block, this is immediate. Otherwise it acts nontrivially on some block by faithfulness. If it has no fixed point there, it moves the whole block. If it fixes a point $\omega$, identify that block with $P/Q$, $Q=P_\omega$. Its coprime conjugation action on $P$ preserves $Q$. Every fixed coset has a representative in $C_P(x)$: the condition $u^{-1}xu\in Qx$ gives a complement to $Q$ in $Q\rtimes\langle x\rangle$, conjugate to $\langle x\rangle$ by $Q$ by the coprime complement theorem (Schur–Zassenhaus, conjugacy since $Q$ is solvable). This adjusts $u$ by an element of $Q$ to commute with $x$. The converse is immediate. The fixed fraction in this block is therefore

$$
           \frac{|C_P(x)|}{|C_P(x)\cap Q|\,[P:Q]}.
$$

It is a power of $p$; if the action is nontrivial, it is at most $1/p$. Thus at least half the block is moved, proving the claimed bound for $x$.

Now $G/P$ has trivial normal $p$-subgroup (otherwise its preimage would be a larger normal $p$-subgroup). For $g\notin P$, the normal closure of its image contains an element of prime order different from $p$, by Cauchy's theorem. That element is a word of length at most $m-1$ in conjugates of the image of $g$ and its inverse: take a shortest path in the corresponding finite Cayley graph. Lift the word to $G$, then take the power which removes the $p$-part of its order. Its image is still nontrivial, and the resulting element has order prime to $p$. Taking a power cannot increase the support; the support of a product is contained in the union of the supports of its factors. Hence the element moves at most $m\mu(g)$, and at least $1/(2m)$ by the first part. This gives (F9). If $m=1$ the assertion is vacuous. $\square$

### 4.2. The nilpotent version

Let $G$ act faithfully and transitively on $\Omega$, and admit a normal nilpotent subgroup of index at most $M$. Let $P$ be a maximal normal nilpotent subgroup containing it (one may take the Fitting subgroup). Then

$$
      g\notin P\quad\Longrightarrow\quad
                    \mu(g)\ge\frac1{2M^2}.                       \tag{F10}
$$

**Proof.** The number $m_0$ of $P$-orbits is at most $[G:P]\le M$. If $g$ moves a block, its motion is at least $1/M$. Let $J$ be the kernel of the block action; it is normal and contains $P$.

On a block $B$, fix $\omega_B$. Write $P=\prod_p P_p$ for its Sylow decomposition, $Q_B=P_{\omega_B}=\prod_p Q_{B,p}$ (every subgroup of a finite nilpotent group splits this way). The block is the Cartesian product of the coset sets $P_p/Q_{B,p}$. Every $g\in J$ acts coordinatewise: choose $t\in P$ with $g\omega_B=t\omega_B$; for $u\omega_B$ the image is $gug^{-1}t\omega_B$. Conjugation preserves each $P_p$ and $t$ decomposes into the same factors. This defines homomorphisms $\phi_{B,p}$ from $J$ to the permutation groups of the coordinate sets. Their images $\Gamma_{B,p}$ are faithful transitive permutation groups with a normal $p$-subgroup of index at most $[J:P]\le M$, namely the image of $P_p$.

Consider the subgroup

$$
                  J_0=\bigcap_{B,p}\phi_{B,p}^{-1}
                                           (O_p(\Gamma_{B,p})).
$$

It contains $P$. It is normal in $G$: conjugation sends blocks to blocks and preserves the Sylow label, hence identifies the coordinate images by conjugacy (the choice of block basepoint only changes the identifications). The combined coordinate actions of $J$ are faithful, so $J_0$ embeds in a product of finite $p$-groups over the various $B,p$. This product is finite nilpotent and so is its subgroup $J_0$. By maximality $J_0=P$. If $g\in J\setminus P$, at least one coordinate action is outside its $p$-core. Apply (F9) with the sharper quotient bound $M_1=[J:P]$ rather than $M$. The motion on that coordinate set, hence on the block, is at least $1/(2M_1^2)$. Globally this is at least $1/(2m_0M_1^2)$. Since the block action is transitive, $m_0\le[G:J]$, and $m_0M_1^2\le[G:J]^2[J:P]^2=[G:P]^2\le M^2$. Thus the fraction is at least $1/(2M^2)$. Trivial coordinate sets cause no problem; if $P=1$ the block action itself is the original faithful action. $\square$

### 4.3. Controlled bounded extension of a point field

Let $F/K$ be any finite separable extension with normal closure $N/K$ whose group $G$ has a normal nilpotent subgroup of index at most $M$. For a subfield of some larger Galois extension with that group property, first pass to its normal closure, i.e. the quotient by the core of its stabilizer; the group property persists under quotients. Put $P$ as in §4.2 and $K_0=N^P$.

Apply the normalized permutation conductor comparison, now to the original action on $G/H$ for $F$ and the inflated regular action on $G/P$ for $K_0$. For any subgroup $I$ the fixed-codimension of the latter is

$$
 1-\frac{|I\cap P|}{|I|}
     =\frac{\#\{g\in I:g\notin P\}}{|I|}.
$$

By (F10) this is at most $2M^2$ times the average motion in the original action. Summing with the conductor weights as in (F7) proves

$$
 \delta_{K_0}-\delta_K\le 2M^2(\delta_F-\delta_K).
                                                                    \tag{F11}
$$

Thus $F^*=F K_0$ has

$$
 [F^*:F]\le M,\qquad
 \delta_{F^*}\le\delta_F+\delta_{K_0}-\delta_K
       \le\delta_F+2M^2(\delta_F-\delta_K).                        \tag{F12}
$$

The extension $N/K_0$ has nilpotent Galois group $P$. Every subgroup of a finite nilpotent group has a subnormal chain to the whole group with prime-index steps. Indeed decompose into Sylow factors; a proper subgroup of a finite $p$-group is strictly contained in its normalizer (the elementary normalizer condition for finite $p$-groups). Enlarge by one order-$p$ subgroup of the normalizer quotient and repeat. Reversing the chain gives cyclic prime-degree extensions. Consequently $F^*/K_0$ has an actual tower consisting of cyclic steps. Over a fixed $K$, the initial field $K_0$ has bounded absolute degree $M[K:\mathbb Q]$; take a primitive integral generator of the stated height bound. Formula (F2) now gives a proof-search effective error $O_{M,K}(W^3 E)$, with explicit arithmetic control (F11)–(F12) and constants independent of the primes dividing $P$.

This specializes to virtually $p$-group towers with a bounded residual quotient, and it applies to nonnormal point fields without charging the degree or discriminant of the entire nilpotent extension. The explicit bounded-degree overfield is the main new feature compared with the general relative-closure result of §3. It does not imply the same for arbitrary large nonabelian residual groups.

## 5. Relation to the general field problem

All the field constructions above concern actual number-field presentations and absolute heights. On the external tensor/Witt hypotheses of S07-T they give effective polylogarithmic errors for the specified classes, and a sharper mixed-presentation estimate. The one exceptional locus comes from the tower theorem, not a union of degree-dependent loci. The metric/model presentations are fixed for the effective theorem.

The class of arbitrary primitive fields with unbounded nonabelian factors or costly generators is not covered by the same polylogarithmic bound. R77-C's limitation of dense growing exterior alphabets remains. Nor do these field-cost results by themselves identify the specialized logarithmic determinant with the original relative marked CB100 coefficient. For A/C/E the next concrete use is to classify the actual finite fields in a fixed-coefficient-prime Kummer/Steinberg construction, check their subfields and different charges using (F1), (F5) or (F12), and then prove the independent comparison of their actual marked coefficients. The new field-class result is not an argument for the missing scalar bit or cup.

[Main theorem](controlled-towers.md) · [Transport appendix](tower-transport.md) · [Exact finite checks and checkpoint](../../checkpoints/CP-S07-effective-adaptive-towers.md)

## 6. Incorporating Main's concurrent CP084-T

[CP084-T](CP084-short-relative-generators.md), published on main during this work, obtains the sharper elementary bound $h_\square(\theta_i)\le 2\delta_{F_i}+3\log(2r_i)$ for relative primitive integral generators (and $2\delta_{F_i}$ in prime degree). Substitute these bounds directly into (T1). In particular when $r_i\le M$,

$$
\mathcal G(F;\mathfrak t)\le 9 W^2\big(E+M[2\delta_F+3\log(2M)]\big).
$$

Thus CP084-T's improved controlled-field cost is now also proof-search effective on the S07-T hypotheses. The sharper stepwise estimate, rather than the displayed maximum bound, is preferable if intermediate root discriminants and step degrees vary significantly. CP084-T's generator lemma is Main's independent contribution; the effectivity and adaptive assembly are S07-T. No general-field polylogarithmic result follows without controlling the large relative steps.
