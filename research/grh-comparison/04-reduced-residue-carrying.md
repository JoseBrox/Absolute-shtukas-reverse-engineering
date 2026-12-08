# 04 — Reduced-support carrying on the actual higher Eisenstein class lattice

**Tracks:** F0.5c-C/D, issue #10, following CP-041. **Status:** exact elementary consequences of AP19's arithmetic residue theorem and CB2's audited lattice inclusions; independent expert review pending. This is a reduced-support **relative determinant** construction, not a Hodge comparison or a proof of AP4. C remains on its independent branch.

Use the [pinned AP19–20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8c3f1cf5336cc7148de23c90508220b1b1c821a7/research/additive-period-geometry/09-eisenstein-arithmetic-lattice.md) and [CB1–4](03-C05-audit-and-lattice-bridge.md). Keep the primitive positive triple, $h=\log c$, even weights $2\le k\le K$, $w=\lfloor K/2\rfloor\ge1$, active channels $i$ and corrected depths $d'_p>0$. Let $S_i$ be the primes in channel $i$, $P_i=\prod_{p\in S_i}p$, $R_*=\prod_i P_i$, $g_i=\gcd_{p\in S_i}d'_p$, and $R=\operatorname{rad}(abc)$. Then $R/R_*\in\{1,2\}$: only the potentially good dyadic place can be missing. Write $U=\bigoplus_{k,i}\mathbb Q e_{k,i}$, and $\Lambda$ for the actual integral inverse-image lattice of AP20, with completions $\Lambda_p$ and the CB2 bounds. No new assertion about ambient integral cohomology is needed.

## CB5. Exact reduced-support determinant of the actual residue images

For $p\in S_i$, collect the actual arithmetic tests at coefficient prime $\ell=p$ into
$$
\rho_p:U_{\mathbb Q_p}\longrightarrow\mathbb Q_p^w,\qquad
t\longmapsto(d'_p t_{k,i})_k.
$$
This is AP19's restriction, Tate quotient, and Kummer valuation, not a proposed Hodge operation. For any rational subspace $W\subset U$, write $\Lambda_p^W=\Lambda_p\cap W_{\mathbb Q_p}$ and let $I_p^W=\rho_p(\Lambda_p^W)$. The image is a finite free $\mathbb Z_p$-module of rank $r_i=\dim_{\mathbb Q}\pi_i(W)$, where $\pi_i$ projects onto the $w$ coordinates in channel $i$. Define the reduced carrying lattice at $p$ by
$$
N_p^W=\{t\in\Lambda_p^W:\rho_p(t)\in p I_p^W\}.
$$
At all other places put $N_p^W=\Lambda_p^W$. In particular reduction is in the actual image lattice, not in an arbitrarily saturated ambient integral lattice. It is unchanged by multiplying the residue map by any nonzero rational scalar, including division by the contact depth.

**Lemma CB5.** The full global lattices $\Lambda^W$ and $N^W$ have the indicated completions, and
$$
\Lambda_p^W/N_p^W\simeq I_p^W/pI_p^W,\qquad
[\Lambda^W:N^W]=\prod_i P_i^{r_i}.
$$
Their relative determinant line $\det\Lambda^W\otimes(\det N^W)^\vee$ is, under canonical rational contraction to $\mathbb Q$, precisely $\big(\prod_i P_i^{-r_i}\big)\mathbb Z$. Give both determinant factors the same underlying real Euclidean metric on $W$ (or any common positive definite real metric). The resulting real norm on the relative line is ordinary absolute value. Thus its arithmetic degree is exactly $\sum_i r_i\log P_i$.

**Proof.** The map onto $I_p^W$ is surjective by definition, so its reduction modulo $pI_p^W$ has the displayed kernel and quotient. The rational rank follows from $d'_p\ne0$, AP19, and preservation of matrix rank under extension from $\mathbb Q$ to $\mathbb Q_p$. The global lattice intersection and index follow from finite-index sublattices at finitely many places, using CRT in any integral basis of $\Lambda^W$. For determinants, $\det N^W=[\Lambda^W:N^W]\det\Lambda^W$ as lattices in the same determinant space, and the common Archimedean determinant metric cancels in the contraction. QED.

In particular for $W=U$ every $r_i=w$. The relative line is exactly $R_*^{-w}\mathbb Z$ with its ordinary infinite norm. It is canonically compared to AP4's prescribed reduced-support line $\mathcal B_{\mathbb Q,S}^{\otimes w}=R^{-w}\mathbb Z$, in both directions, with total positive log operator cost at most $w\log2$. This supplies the entire reduced-support part, once per weight, using actual residue tests. It does not construct an arithmetic cotangent sheaf; the operation is simply a relative determinant of an elementary modification. It has no Hodge-height main term. In particular tensoring it formally by the stable line $\overline L^{-2w}$ produces the *target* of AP4 up to that dyadic constant, not an independently nonnegative-slope source for it.

## CB6. Fixed-coordinate reduction and exact correction cost

At $p\in S_i$ in weight $k$ write
$$
(d'_p)^{-1}\rho_{p,k}(\Lambda_{p,k})=p^{a_{p,k}}\mathbb Z_p.
$$
By CB2, $-v_p(2g_i)\le a_{p,k}\le v_p(D_k)$. Define $M^0$ and $M^1$ by imposing $t_{k,i}\in\mathbb Z_p$ and $t_{k,i}\in p\mathbb Z_p$, respectively, on $\Lambda_{p,k}$ at every active prime and otherwise leaving the lattice unchanged.

**Lemma CB6.** The literal-coordinate carrying index is
$$
\log[M^0:M^1]=w\log R_*-\Delta,\quad
\Delta=\sum_i\sum_{p\in S_i,k:a_{p,k}\ge1}\log p,\quad
0\le\Delta\le\sum_k\log\operatorname{rad}(D_k).
$$
Moreover $\log[\Lambda:M^0]\le w\sum_i\log(2g_i)$. For $N=N^U$,
$$
\log[N:N\cap M^1]+\log[M^1:N\cap M^1]
\le w\sum_i\log(2g_i)+\sum_k\log\operatorname{rad}(D_k).
$$

**Proof.** For a coordinate with image $p^a\mathbb Z_p$, impose the two conditions within that image. Their indices are $p^{\max(0,-a)}$ and $p^{\max(0,1-a)}$. Hence the incremental index is $p$ exactly when $a\le0$, and otherwise one. A positive $a$ forces $p\mid D_k$. The image-based version instead imposes exponent $a+1$. The sum of the two log indices to the intersection of this image ideal and $p^{\max(a,1)}\mathbb Z_p$ is $|a+1-\max(a,1)|\log p$: this is $-a\log p$ for $a\le0$ and $\log p$ for $a\ge1$. The kernels are common, so these are also source-lattice indices. Sum over the independent weights and active primes. QED.

These corrections are bounded by $O(w\log(2+h)+K^2\log(2+K))$, using at most three channels, $g_i\le h/\log2$, and AP20's bounds on $D_k$. The correction divided by the actual weight exponent $w$ is $O(\log(2+h)+K\log(2+K))$. This is an independently controlled finite carrying error, not the entire AP4 error; the latter cannot in general be logarithmic in height (AP3c).

## CB7. Absolute coefficient covolume and short-column obstruction

CB2 and the actual image exponents give a two-sided global bounding lattice:
$$
\bigoplus_{k,i} D_kP_i\mathbb Z e_{k,i}
\subset N\subset
\bigoplus_{k,i} \frac{P_i}{2g_i}\mathbb Z e_{k,i}.
$$
Indeed at an active prime in channel $i$ the relevant image exponent in $N$ is $a_{p,k}+1$, between $1-v_p(2g_i)$ and $1+v_p(D_k)$; the other coordinates have their old bounds. The inclusions hold at every prime and hence globally. In the fixed coefficient norm,
$$
\log\operatorname{covol}(N)=w\log R_*+\log\operatorname{covol}(\Lambda).
$$
The final term has the independent bounds of CB2. The principal term is positive in log covolume (negative in the degree of $N$), not the sought Hodge-dependent lower determinant estimate.

When there is an active channel, let $P_{(j)}$ be the ordered list of $P_i$ repeated once per weight, $G=\max_i 2g_i$, and $D_{\max}=\max_k D_k$. For the Euclidean successive minima of $N$,
$$
P_{(j)}/G\le\lambda_j(N)\le D_{\max}P_{(j)}.
$$
The upper bound follows from the indicated axis vectors. For the lower bound, a vector of length strictly less than $P_{(j)}/G$ has zero coordinates wherever $P_i\ge P_{(j)}$, leaving fewer than $j$ coordinates in its linear span. This argument bounds the span of *all* vectors of length at most a specified threshold, regardless of how columns are mixed.

An infinite family shows a genuine obstruction to importing GRH-style shortness directly into this coefficient metric. Take $(a,b,c)=(1,p-1,p)$ with $p>32$ prime. There are exactly two active channels: an integer without an active prime must be a power of 2 at most 16. The $c$-channel has $P_c=p$ and $g_c=1$. Every vector of $N$ of coefficient norm strictly below $p/2$ has zero $c$-coordinates. Thus for every fixed $\eta<1$, for sufficiently large $p$ all vectors of length at most $\exp(\eta h)$ span at most half the rank $2w$, for **every** $w$. Increasing the weight cutoff or arbitrary rational mixing of integral columns cannot give near-full-rank coefficient-metric shortness here. This concerns the specified reduced carrying lattice and its fixed coefficient metric, not all possible Hodge metrics, twist lattices or filtered operations.

## CB8. Retaining full support under selection

The rank exponents in CB5 make selection testable. Dropping a whole weight block and retaining $w'$ weights simply gives conductor exponent $w'$; one may drop the weight-two block whose usual real regulator has the CB3 dimension obstruction. For a general rational subspace to retain the full exponent $w$ at all active primes it must have $r_i=w$ for every active channel. Assuming at least one active channel, a minimal-dimensional such subspace has dimension $w$. For such a subspace, every active $\rho_p|_W$ is injective, so $N_p^W=p\Lambda_p^W$ and globally
$$
N^W=R_*\Lambda^W .
$$
In particular the diagonal subspace spanned by $\sum_i e_{k,i}$ gives one actual class direction per weight with full conductor coverage, but its entire carrying lattice is just a scalar radical multiple. It avoids the dimension-count obstruction at weight two, not the need to prove real regulator nonvanishing. This is another warning against counting extra multiplicity by compressing the class rank and then treating the full conductor exponent as a new independent gain. Higher-dimensional selections with nontrivial kernels at individual primes are not ruled out.

## Continuation and verification

1. C should find a surviving rational filtered comparison or rigorously defined regulator subquotient with positive definite real realization, charging any lost weights or channel ranks by CB5. Real rank alone does not establish injectivity or a lower singular-value bound.
2. C and A should compare the actual integral filtered and monodromy lattices with this residue modification, including $\ell=p$ and wild 2; retain the central and filtration parameters, not just the residue image.
3. D should seek an independently constructed Hodge-biased twist family or central-sensitive operation providing simultaneous shortness and a lower *absolute* Hodge covolume in the same surviving realization. The relative line supplies the exact radical budget, but both CB7 and CB8 forbid treating its coefficient realization as the short-column family. GT6's central-packet projection is a separate bounded-cost mechanism, not a comparison to these classes. Preserve the actual weight exponent in the normalization.
4. Only then attempt AP4 or the GRH-style determinant sandwich with $\varepsilon h+C_\varepsilon$ normalized overhead. F0.6/GP and F0.8 remain separate open extensions.

Exact finite checks are in [check_reduced_residue_carrying.py](check_reduced_residue_carrying.py) and [CP-043](../../checkpoints/CP-043-reduced-residue-carrying.md). They test the lattice identities on synthetic lattices and active channel arithmetic on actual primitive triples, not actual cohomology or real regulators. The elementary proofs use AP19/CB2 at their already stated audit scope; no new external theorem or mathematical priority claim is made.
