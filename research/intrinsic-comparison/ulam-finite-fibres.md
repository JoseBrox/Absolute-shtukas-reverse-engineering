# CP-S19-G. The binary sums exclude finite-dimensional measurable fibres

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Proposed proof for Main/D

**Claim (last question of Ulam.ai, Problem 12.1).** Even without S2 there is no realisation of the Gaussian structure by measurable fields of finite-dimensional vector spaces with integrated dimension. The fibre dimensions need not be bounded. In fact only G1, the marginal second moments in G2 and sums in G4 on binary indicators and their relabellings are used. There is no assumption of a pointwise action of the symmetric groups. This sharpens the last assertion of Theorem 8.3, independently of [the integral obstruction](ulam-bounded-torsion.md). It does not exclude continuous rank geometries.

## 1. Sums are read in each fibre

Suppose such a rank realisation exists, even just on the specified subobjects preserving finite joins and meets, with ranks given by integrated dimensions. This includes faithful exact realisations with the stated rank formula. Put the dimension of the ambient fibre into the probability measure and use normalized dimension in each nonzero fibre. Use rational thresholds for the countably many flags below. Faithful additive rank and continuity in the source imply that the corresponding fibre flags, reconstructed with left limits from rational thresholds, are exhaustive, separated and correct at each fixed rational threshold almost everywhere. For example the gap at a given cut from the limit of cuts below has integral zero by monotone convergence. Zero-dimensional fibres can be discarded. Joint laws therefore disintegrate, by their values on rational rectangles. In particular every squared distance is the integral of the corresponding squared distance.

For two flags in finite dimension choose a common adapted basis. It exists by lifting bases of each intersection modulo the sum of its two stricter neighbors, in descending order of the two weights. The multiplicities telescope to the dimension. The sum has the two scores added in that basis. Its steps, sums of the corresponding intersections, are independent of this choice.

If a sum $H=F\boxplus G$ is prescribed upstairs, its image agrees almost everywhere with this fibrewise sum. Indeed use clipped downward rational quantizations $q_n$ of mesh $1/n$ on $[-n,n]$. Form the finite flag $C_n$ by summing intersections for which the two rounded scores add to at least the threshold. In every fibre this adds the two rounded scores in a common basis. Test the upstairs midpoint at $C_n/2$ and use the integrated two-score law, exactly as in [CP-S17-I §2](ulam-disjoint-heights.md). This gives
$$
 d(C_n,H)^2\le\mathbf E\big(q_n(X)+q_n(Y)-X-Y\big)^2\longrightarrow0.
$$
For each fibre, eventually distinct values of the finite list of score sums are separated by the rounding. Ties may split, so the rounded flag refines the true sum flag. With an arbitrary third flag one can adapt a basis to this refinement and the third flag. In that basis the change of scores tends uniformly to zero. Thus the fibre distance to $H$ converges to the distance of the true sum from $H$. Fatou and faithfulness in finite dimension give the assertion. This argument needs no essential surjectivity on test flags.

Use the normalized inner product from joint weights in each fibre. An important sign is
$$
                 \langle R,F\boxplus G\rangle
                 \ \ge\ \langle R,F\rangle+\langle R,G\rangle .        \tag{1}
$$
For each step $A$ of $R$, intersecting the sum flag with $A$ dominates the sum of the two flags restricted by intersection to $A$. The latter has total score equal to the sum of the restricted scores, by a common adapted basis on $A$. Sum against the positive jumps of $R$ and use equality on the whole space for the possibly negative bottom value. This proves (1) without a simultaneous basis for three flags.

## 2. Spectra forced by the binary relabellings

For each finite nonempty set $I$ of the countably many binary coordinates put $Y_I=F(u_I)$. Use **all** identities below simultaneously off a single null set. For disjoint $I,J$ the flag $Y_{I\cup J}$ is the fibre sum of $Y_I,Y_J$, and the integral of $\|Y_I\|^2$ is $|I|\log2$.

For disjoint blocks $I,J$ of the same size $n$, label the two factors by $a,b\in\mathbb F_2^n$. In addition to the partitions by $a$ and $b$, use the partition by $a+b$ with the same two distance levels. Each ordered pair is a relabelling of the first two, fixing the discrete metric on the union. As in Ulam Theorem 3.1(b), G1 and G4 give the **same sum flag** $H$ for all three pairs.

In a finite fibre, the multiset of scores of the second summand of $H=X\boxplus Y$ is recovered from $X,H$. Take the multiset of differences $h-x$ in their two-flag law, with dimension multiplicities. Indeed a basis adapted to $X,Y$ also adapts to $X,H$. Applying this with each of the three legs fixed in turn shows that the three spectra agree. Using a fresh disjoint block to compare overlapping ones, we get a **single multiset** $\lambda_n$ for all $Y_I$ of size $n$ in that fibre. Write $a_n$ for its normalized squared norm.

Now $\langle Y_{\{i\}},Y_J\rangle=b_n=(a_{n+1}-a_1-a_n)/2$ for $i\notin J$, $|J|=n$. By (1), $b_n\ge n b_1$. Each $b_n$ has integral zero by the second moments above, so equality holds almost everywhere for all $n$. Consequently
$$
                   a_n=n a_1+n(n-1)b_1 .
$$
Nonnegativity for arbitrarily large $n$ forces $b_1\ge0$. Its zero integral forces $b_1=0$. Hence $a_n=n a_1$ pointwise almost everywhere.

## 3. A finite set of increments cannot do this

Fix a fibre with $a_1>0$, which occurs on a set of positive measure. Write $d$ for its dimension. Starting at $x_0=0$ we can order each multiset $\lambda_n$ as $x_n\in\mathbb R^d$ so that
$$
 x_{n+1}=x_n+v_n,\qquad v_n\in\{\text{permutations of }\lambda_1\},
 \qquad x_n\cdot v_n=0 .
$$
For each new sum match the common-basis order of the previous scores to the order already chosen, including arbitrary ties. The orthogonality follows from $a_{n+1}=a_n+a_1$. Divide by $\sqrt{d a_1}$ so all increments have length one and $|x_n|=\sqrt n$.

**Lemma.** For a fixed finite set $P$ of unit vectors, every such walk has bounded length, even with arbitrary starting point. Induct on $|P|$, starting at bound zero for the empty set. Let $L$ be the maximum bound for proper subsets and $s=L+1$. Every consecutive $s$ steps must use every vector. Thus at the start $x$ of such a run, $|x\cdot v|\le s-1$ for each $v\in P$, using orthogonality at its occurrence and at most $s-1$ intervening steps. On the span of $P$ put
$$
       \alpha=\min_{|z|=1,\ z\in\operatorname{span}P}\max_{v\in P}|z\cdot v|>0.
$$
The squared norm of the projection of $x$ to this span is at most $((s-1)/\alpha)^2$. It increases by one every step. Apply this at the start of the final $s$ steps. The total length is at most $s+((s-1)/\alpha)^2$, also valid for shorter walks. ∎

This contradicts the required infinite sequence. The obstruction holds over any field. It needs no positivity theorem, no pointwise relabelling covariance and no S2 independence.

**Finite consequence.** For fixed $d$ there is some uniform finite length bound for walks with increments permuting one normalized vector. Otherwise, by compactness of the unit sphere and successive extraction on the finite choices of permutations, there would be an infinite walk from zero of the stated kind for a limiting unit vector. The proof does not give a dimension-independent bound. In particular a sequence of finite approximations with dimensions tending to infinity is a different question. In a finite block test one must also justify the step $b_1=0$ above before applying this consequence. For the project this supports retaining unbounded packet sizes and the actual joint rank tests, even when the full independent product calculus is deferred.
