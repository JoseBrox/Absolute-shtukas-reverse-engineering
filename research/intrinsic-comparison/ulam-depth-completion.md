# CP-S19-D. Complete the ranks and local lattices separately

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Proposed construction and tests for Main/D

This is a partial replacement for Ulam.ai Definitions 4.1 and 7.3 taken together. Keep an arithmetic category satisfying Z1–Z4, without requiring the generic category to be complete, or work on finite arithmetic presentations where the stated operations and exactness are available. Complete the generic subobject lattices and the local metrics. A completed generic point need not have an integral model in the category. [N](ulam-bounded-torsion.md) explains why that distinction is necessary. For limits of project packets the statements below use common normalized ranks and lengths, with averaging before taking any limit. A compatible global system of marks remains an input.

## 1. What must survive at every fixed depth

Let $\Delta(A,B)=r(A+B)-r(A\cap B)$ on generic subobjects. At level $p^h$ use the same expression with $\operatorname{len}_p/h$ on subobjects of $(W/p^h)^n$. These are metrics. The directed distance from $A$ to $B$ is the rank of the image modulo $B$ and satisfies the triangle inequality by inserting $A\cap B$ in $A$. Joins, meets, matrix images and preimages are contractions in each argument, first for comparable inputs by additivity, then by inserting the intersection. They extend to the metric completions. All lattice identities persist by continuity, including modularity in the unconditional identity $A+(B\cap(A+C))=(A+B)\cap(A+C)$. Monotone sequences with bounded ranks converge because distance along a chain equals rank difference. In particular these completions have the monotone bounds with the correct values.

For a saturated model $S$ write $S_h=S/p^h S$, inside the ambient reduction by purity. This map preserves order and normalized rank, hence is a contraction. It extends uniquely into the level completion. The maps of reduction from level $h$ to smaller $j$ are Lipschitz with constant at most $h/j$, by the image bound on lengths. Their compatibility passes to the limit. Inclusions such as $u_h S_h\subseteq (u_*S)_h$ for **generic** image $u_*S$ persist as well. Equality with the intersection formed after reduction is not required.

For a fixed integer matrix $u$ let $T$ be the saturated model of its generic image and $Q=T/uS$. Then
$$
     D_{p,h}(S)=\operatorname{len}_p(Q/p^h Q)
        =h\, r(u_* S)-\operatorname{len}_p(u_h S_h).                \tag{1}
$$
This is right exactness and purity of $T$. For $A\subseteq B$ both terms on the right increase by numbers in $[0,h(r(B)-r(A))]$. Thus
$$
     |D_{p,h}(A)-D_{p,h}(B)|\le h\Delta(A,B)
$$
also without nesting, by inserting the intersection. This sharpens the continuity statement of [CP111-D §1](column-degree.md) to a constant independent of matrix and ambient sizes. For any modulus $M$ put $D_M=\sum_{p^h\parallel M}(\log p)D_{p,h}$, with constant $\log M$. Equality is possible on adding a coordinate killed modulo $M$ by multiplication by $M$. The corresponding version for an appended fixed column follows by using the sum map on $S\oplus W$.

The entries $d_{p,h}=D_{p,h}-D_{p,h-1}$, with $D_{p,0}=0$, are nonnegative and decrease in $h$ by the surjections of successive layers. These closed inequalities persist on completions. Put
$$
                D=\sup_M D_M=\sum_p\log p\sum_{h\ge1}d_{p,h}.
$$
This is lower semicontinuous and may be infinite. It is the **least** function majorizing every fixed reading. The identities of CP111-D and [CP119-P](persistent-loss.md) already give the cost and its Smith interpretation. What the proposed heart adds is much stronger. For every one of its matrices and saturated inputs,
$$
  \exists\,N\ge1\quad D_N=D \qquad
  \Longleftrightarrow\qquad d_{p,h}=0\ \text{if } h>v_p(N)
                       \text{ for some common }N.                  \tag{2}
$$
Indeed $NQ=0$ suffices, and conversely vanishing of the omitted layers for bounded torsion forces $NQ=0$ by faithfulness and the primary decomposition. For abstract limiting readings only the numerical equivalence in (2) is asserted.

**Specific CP119 test.** With CP119-P's normalization $D_{p,h}=h(r_{p,h}-r_0)$ and $d_{p,h}=t_{p,h}-r_0$. An exact realisation of that presentation and every fixed reading in one Z2 heart would require $t_{p,h}=r_0$ outside a finite set of pairs $(p,h)$. Infinitely many strict inequalities, even if summable, would refute that upgrade. The model sequence with mass $2^{-j}$ on a single Smith entry $p^j$, $j\ge1$, has $d_{p,h}=2^{1-h}$, finite cost $2\log p$ and no finite cutoff. Realize it by finite normalized diagonal arrays, using the first $n$ masses and putting the remaining $2^{-n}$ on a unit. Thus (2) must not be added as a requirement for CP119-P. The persistent lower bound at two by itself does not decide the three-cut cost, or even nonattainment in (2), when the rational share is unknown.

**Passing full prices.** For $S_i\to S$ with $D(S)<\infty$ and finite-stage full prices, equality $\lim_i D(S_i)=D(S)$ holds exactly when
$$
        \lim_{j\to\infty}\limsup_i
                 \big(D(S_i)-D_{j!}(S_i)\big)=0.                  \tag{3}
$$
For each fixed $j$, subtract the convergent fixed reading, then use cofinality. This includes expectation-normalized packets whenever every fixed reading converges. It is the missing uniform tail condition if a full stage price is to be recovered. An upper bound on full stage prices already gives the same upper bound on the limit by lower semicontinuity. Large stage prices alone give no lower bound. For example take a single entry $2^n$ on mass $1/n$ and units elsewhere. Its stage cost is $\log2$, but every fixed reading tends to zero.

## 2. A comparison complex at every prime power

In Ulam §8 let $K$ be the integral augmented alternating intersection complex of saturated $A_i\subseteq W^n$, with $W^n$ in degree zero. Let $K'_h$ be made from their reductions at depth $h$. For every nonempty $U$ write
$$
 f_U:W^n\longrightarrow\bigoplus_{i\in U}W^n/A_i,\qquad
 E_U=\operatorname{coker} f_U .
$$
There is a short exact sequence of complexes
$$
       0\longrightarrow K/p^h K\longrightarrow K'_h
                 \longrightarrow J_h\longrightarrow0,\quad
       J_h^{-s}=\bigoplus_{|U|=s} E_U[p^h]\ (s>0),\quad J_h^0=0.   \tag{4}
$$
The arrows on $J_h$ are alternating projections induced by forgetting summands. Indeed factor $f_U$ through its image. Both image and target are torsion-free, so the kernel after reduction modulo the reduced kernel is $E_U[p^h]$ by the snake lemma. The reduced target is the sum of the quotients by the reduced $A_i$. Naturality identifies the differentials, proving (4). In parallel
$$
 0\to H^a(K)/p^h H^a(K)\to H^a(K/p^h K)\to H^{a+1}(K)[p^h]\to0
$$
by termwise injectivity. This upgrades Proposition 8.4. The kernel and cokernel lengths of $H^a(K/p^h K)\to H^a(K'_h)$ are at most the lengths of $H^{a-1}(J_h)$ and $H^a(J_h)$ respectively. Use the actual differentials when possible.

For three subobjects the comparison yields an especially short correction
$$
  E_{123}[p^h]\longrightarrow E_{12}[p^h]\oplus E_{13}[p^h]\oplus E_{23}[p^h].
$$
The differential has the alternating deletion signs. In degree $-1$ the comparison is **surjective** with kernel the image of the connecting map from this displayed cokernel. In degree zero it is an isomorphism. If all three pair sums have torsion-free quotient in the ambient module, then all pair terms vanish (each pair cokernel is the quotient by its sum), so degree $-1$ agrees too. The universal coefficient term $H^0(K)[p^h]$ can still be present. Rational pairwise transversality alone does not justify discarding the pair terms. For two lines spanned by $(1,0),(1,p^k)$ the error at depth $h$ has length $\min(k,h)$ despite zero rational intersection. These statements compare finite diagrams and do not assume reduction of the entire derived category is exact.

## 3. Real chains and a contractive extension of the flag map

Here we start with Ulam Definition 5.1 and Theorem 5.2 on an arithmetic core. Write $d_p=\operatorname{rel}+\operatorname{rel}^{op}$ for its symmetric lattice distance, with the analogous definition for ordinary lattices. The ind function is 1-Lipschitz by index additivity, and differences of ind give distance for ordered lattices. All statements below are metric statements. No new module with literal real powers of $p$ is postulated.

**Description of the completion.** First complete the ordinary lattice metric, retaining its order via meet. All operations of §5(a,b) with lattice-valued outputs extend by continuity. For clarity, $u_*A+B$ and $A\cap u^*B$ are nonexpanding in each variable by bounding the change of a nested quotient by the corresponding input quotient, then inserting meets. Multiplication by $p$ is an isometry with inverse. A completed real lattice is equivalently a decreasing left-continuous chain $A(a)$ in this ordinary completion with $A(a+1)=pA(a)$, in the integrated distance over a period.

To verify this, a Cauchy sequence has a subsequence with summable successive integrated distances. Off a null set of parameters, made invariant under integer translation, this subsequence converges pointwise. Order and periodicity pass there. On a period the total variation on that dense set is at most $n$ in $n$ rows, by telescoping the index from any point to its translate. Thus left limits exist everywhere and restore periodicity. The representative agrees almost everywhere since a monotone real index has only countably many jumps and distance along the chain equals index change. Integrated convergence follows by bounding the distance to the limit by the summable tail, and the representative is unique by left continuity. Conversely sample a completed chain at $0,1/q,\ldots,1$, taking right endpoint values on left-open intervals. Integrated error is at most $n/q$. To approximate these samples by ordinary ones, approximate the first value by $B$, force the last to $pB$, clamp each intermediate approximation $C$ to $(C\cap B)+pB$ and take successive meets with the preceding corrected value. For a fixed finite grid continuity gives convergence to the prescribed samples. Extend periodically. This proves both directions. Shifts remain isometries, with displacement $n|t|$, and all the continuous lattice identities survive. Monotone sequences with bounded indices converge by telescoping.

**Flag map.** For finite flags on the core the formula of §5(e) is
$$
       \lambda_p(Y)^a=\sum_i p^{\lceil a-\beta_i\rceil}Y^{\beta_i}.
$$
It is increasing for pointwise order by its upper-bound description. Its index is the mean of the scores. Put $M^s=Y^s\cap Z^s$. Then $\lambda_p(M)$ lies below both images. Consequently
$$
 \begin{split}
 \operatorname{rel}(\lambda_p(Y),\lambda_p(Z))
 &\le\operatorname{ind}\lambda_p(Y)-\operatorname{ind}\lambda_p(M)\\
 &=\int_{\mathbb R}\operatorname{rel}(Y^s,Z^s)\,ds,\\
 d_p(\lambda_p(Y),\lambda_p(Z))&\le\mathbf E|Y-Z|\le d(Y,Z).
 \end{split}                                                       \tag{5}
$$
Here the expectation uses only the joint two-flag rank law. Equivalently the first integral is $\mathbf E(Y-Z)_+$. For ordered flags equality holds in the directed estimate. Thus the constant one is sharp and **uniform in $p$**.

Finite core flags are dense for the integrated symmetric rank distance on flags with finite first moment in the completed generic lattice. Clip and round down on a bounded grid. The integrated error is the mean absolute rounding error by nestedness. For each fixed grid approximate its steps by core points and restore decreasing order by successive meets, retaining the two endpoints. It follows that (5) extends $\lambda_p$ uniquely to this entire domain in the completed real lattice. Index equals mean by continuity, constant shifts of scores give the corresponding inverse shifts of lattices, and order is preserved by the directed version of (5). In particular the extension covers every Gaussian flag. For the zero flag the image is the unit lattice. No bound on a sum of the distances over all primes follows.

These constructions address the metric part of Problem 12.6. A lattice isometry action compatible with the specified operations on a dense core extends uniquely. An action only on generic and residue ranks does not supply such a core action at greater depth. We have not verified every original numerical submodule axiom, a global Arakelov degree or A5. The [CP116-S separation](ordered-separation.md) remains a reason to require an independent argument for ordered estimates.
