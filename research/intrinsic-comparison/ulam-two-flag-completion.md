# CP-S19-L. The exact range of primary losses on two opposite flags

16 December 2026 · Support/S · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-S19-arithmetic-shtukas.md) · Supplement at [Main CP-120](../../checkpoints/CP-120-all-primes-and-new-flags.md) · Proof for independent review

**Decision.** The new shift flags make the distinction in [N](ulam-bounded-torsion.md) concrete. The finite support statement of [CP120-U](shift-universality.md) is compatible with every sublinear tail behavior allowed by monotonicity on the completed lattice. Already on two colors in one packet we can compute the full range. No interacting product theorem is needed.

## 1. Hypothesis and its verification for the shift pair

Let $E$ run through free lattices of rank $b\to\infty$. Suppose two increasing flags of primitive steps $A(t),C(t)$, $0\le t\le1$, have limiting normalized ranks $t$ with zero and full endpoints. For each fixed pair of parameters require
$$
 \lim b^{-1}\dim(A(t)+C(s))=\min(1,t+s)                          \tag{1}
$$
both rationally and over each fixed prime field, using the reductions of the original steps there. Take ordinary limits or a common ultralimit throughout. Every formula concerns fixed cuts and fixed moduli before any supremum.

For the shifts of [CP120-S §2](shift-flags.md) one can verify (1) directly. Parametrize upper cuts by Gaussian upper-tail mass. In each factor choose a direction in the box whose two phases are $0$ and the closest multiple of $2\pi/m$ to $\pi$ for the two colors in question. Order by that coordinate. The induced quotient scores $T_1,T_2$ in either field have mean zero, variance one, and
$$
                \|T_1+T_2\|_2\le 8/\sqrt L+2\pi/m.
$$
Indeed in every row off the initial face a unit leading entry gives induced score at least the shifted cosine score. Each induced list is a permutation of the original list, so its mean difference from the cosine model vanishes. The negative part is supported on at most $1/L$ of the rows and all absolute differences are at most $2\sqrt2$. This gives squared error at most $16/L$ for each list. Use the phase choice for the remaining sum.

Use lexicographic tensor order and the actual nonnegative weights of CP120-S with squared sum tending to one and maximum tending to zero. For each color separately a basis adapted to its filtration and the common complete flag gives a triangular tensor basis. The induced scores are the weighted sums of the local ones. Under uniform row choice the indices of different factors are independent. Centering therefore makes the $L^2$ error of the sum of the two scores tend to zero when the minimum box parameters tend to infinity. Boundedness of local scores and infinitesimal weights give a standard normal limit for the first score by Lindeberg's theorem. For instance its characteristic function at fixed $\xi$ is the product of $1-\xi^2 w_j^2/2+O_\xi(|w_j|^3)$, tending to $e^{-\xi^2/2}$. The pair thus tends to $(Z,-Z)$. The proportion of quotient rows activated by at least one cut tends to $\min(1,t+s)$, with no limiting tie mass. Every such row has a vector in the sum with that leading row, so gives a dimension lower bound. The upper bound follows from the individual dimensions. This proves (1) without using the many-color rank optimization or higher-depth universality. The argument does not assert an integral basis splitting both flags.

## 2. A description by measurable rational subspaces

Consider precisely the finite rational linear expressions in these two flags in all fixed row powers, including full and zero powers, direct sums, joins, meets and images and preimages under rational matrices. Equip them with normalized rank distance $\Delta$ as in [D §1](ulam-depth-completion.md). In row power $n$ their rank completion is isometric, with all these operations, to measurable maps
$$
 (0,1]\ \longrightarrow\ \{\text{rational linear subspaces of }\mathbb Q^n\}
$$
modulo almost-everywhere equality, with the integral of the usual (unnormalized) subspace rank distance. The target set is countable and discrete. The two basic steps are the full line on $(0,t]$ and $(1-s,1]$ respectively and zero elsewhere.

For an integer matrix $u$ use the ordinary scalar lattice
$$
 \Lambda(P)=P\cap\mathbb Z^n,\qquad
 Q(u,P)=\Lambda(uP)/u\Lambda(P).
$$
Then the entire fixed-modulus price of a measurable subspace $P(z)$ is
$$
 \begin{split}
 D_M(u,P)&=\int_0^1\log|Q(u,P(z))/M Q(u,P(z))|\,dz,\\
 D(u,P)&=\int_0^1\log |Q(u,P(z))|\,dz\quad\text{in }[0,\infty].  \tag{2}
 \end{split}
$$
Here the left sides are computed on the actual growing lattices at fixed modulus, then extended in rank distance and finally optimized over moduli. Neither equality interchanges full finite-stage prices with limits.

**Proof.** Fix a partition $0=t_0<\cdots<t_k=1$ and take the primitive lattice of
$$
              B_j=A(t_j)\cap C(1-t_{j-1})
$$
in the rational packet. Its rank fraction tends to $t_j-t_{j-1}$ by (1). For each fixed field in (1), the sum of the first $j-1$ blocks lies in $A(t_{j-1})$ and the next lies in $C(1-t_{j-1})$, with intersection of dimension $o(b)$. In the prime field these are inclusions of reduced primitive blocks, which suffice. It follows that the combined bases of the blocks span rank $b-o(b)$ and have only $o(b)$ relations. This proof never identifies reduction of a rational intersection with intersection after reduction.

Over $\mathbb Q$ discard $o(b)$ basis vectors to get independent blocks. Their prefixes and suffixes reproduce the specified steps at partition endpoints up to $o(b)$ dimensions by containment and rank. Linear expressions respect this identification by rank continuity. Filling the missing ambient directions arbitrarily changes only $o(b)$ dimensions for a fixed number of rows. Equivalently, on each interval with value $P_j$ use the rational sum of $B_j\otimes P_j$ in $E_\mathbb Q^n$. Refinement does not change the rank class since subinterval blocks lie in the older block and fill it in limiting rank. These facts give the isometry for interval step maps. Conversely each such map is expressible using the blocks and the columns of rational bases of its values. Interval step maps are dense in the stated measurable maps by truncating the countable range and approximating measurable sets by finite unions of intervals. Completeness follows by a subsequence with summable distances, which stabilizes pointwise almost everywhere since a nonzero distance is at least one.

For a fixed $p$ instead discard $o(b)$ vectors from the original combined block bases to leave vectors independent modulo $p$. They extend to a basis over $\mathbb Z_{(p)}$ by completing modulo $p$ and using a unit determinant. Their rational block sum with the prescribed $P_j$ differs from the original by rank $o(b)$. On these independent coordinates the primitive source, the saturated target and their map localize to the direct sum of the ordinary scalar computations. Missing coordinates have zero source. The error in normalized $D_{p^h}$ tends to zero by the $h\log p$ bound of D at fixed depth. The deletion can depend on $p$ because each computation has already been compared to the same original expression. This proves (2) at prime powers for interval maps. CRT gives arbitrary $M$. The fixed-modulus Lipschitz bound on both sides extends the identity by density. Take $M=j!$ and use monotone convergence for the second equality. ∎

## 3. Every admissible primary profile occurs on a single graph

Write $d_{p,h}$ for the normalized layer of [M](ulam-repair-distance.md), without the factor $\log p$. On a graph of multiplication by a measurable positive integer $m(z)$ in two rows, use projection $y$ to the second row. The rank of the graph and its projected rank are both one. The exact range of its arrays $(d_{p,h})$ is
$$
 \boxed{ \ 1\ge d_{p,1}\ge d_{p,2}\ge\cdots\ge0,\qquad
          \#\{(p,h):d_{p,h}\ge\eta\}<\infty\quad(\eta>0).\ }       \tag{3}
$$
Indeed $d_{p,h}$ is the measure on which $p^h$ divides $m(z)$. Along prime powers tending to infinity the indicators tend to zero pointwise. Conversely take the simultaneous assignment
$$
              m(z)=\prod_p p^{\#\{h:d_{p,h}\ge z\}},\qquad 0<z\le1.
$$
Only finitely many factors or layers occur at every $z$ by (3). The level sets are the initial intervals $(0,d_{p,h}]$. On $[\eta,1]$ this is a finite interval step function for every $\eta>0$. Replacing the tail near zero by the value one therefore gives finite expressions converging in rank, with graph distance at most $2\eta$. The price is exactly $\int\log m=\sum_{p,h}(\log p)d_{p,h}$. This realizes the whole range in the completed two-color system, with one and the same projection.

Examples at one prime are $d_{2,h}=2^{-h}$, finite price $\log 2$ with no finite cutoff, and $d_{2,h}=1/h$, infinite price with zero limiting fraction. With only depth one and $d_{p,1}=1/j$ at the $j$th prime, every individual prime has finite cost but the sum diverges. All other entries in each example are zero. No such example contradicts CP120-U on a fixed finite expression. Here the number of cuts and the scalar coefficients are allowed to change in the approximating sequence.

**Exact repair inside the completion.** For the simultaneous assignment above, enlarge the graph to the full plane on $(0,\epsilon]$, $0\le\epsilon\le1$. This costs rank distance $\epsilon$, keeps the projected image, and gives layers $(d_{p,h}-\epsilon)_+$ simultaneously. It therefore attains the unrestricted lower bound of M (1) inside this generated completion. For every $\epsilon>0$ the repaired object is even a finite expression. This uses the common ordering of divisibility sets. It need not preserve graph rank or a prescribed family of marked steps.

For a variant that **must stay a graph of a nonzero integer**, two distinct slopes cost distance two on their disagreement set. Every change of distance at most $\epsilon$ can remove at most $\epsilon/2$ of each layer. Setting the slope to one on the first $\epsilon/2$ of the interval attains this bound for all layers at once for $0\le\epsilon\le2$. Thus the minimum price in this constrained class is exactly $\sum_{p,h}\log p\,(d_{p,h}-\epsilon/2)_+$. For a given finite budget the least distance in this class is twice the unrestricted answer from M (2). The nested construction is important for this conclusion. For slopes two and three on separate halves, changing half of the interval cannot remove both charges, though both marginal layers have mass one half. See the [finite controls](../../computations/CP-S19/check.py).

## 4. Implications for Main

1. On a single shift pair the finite-expression and completed arithmetic domains differ even though every fixed coefficient calculation admits a cutoff. The appropriate scalar condition for a completed graph is integrability of its log slope. A bounded exponent for this projection would require the integer slopes to divide a common nonzero integer almost everywhere.
2. The criterion (3) and the graph construction explain why equality of the rational and all infinite-depth readings leaves a summability problem. For this class, even imposing the large-prime vanishing condition in M (3) allows arbitrary divergence of the weighted series subject to that condition. They do not decide the original harmonic triple.
3. At the balanced point of the **original** harmonic letters, [CP120-R](radial-loss.md) now sharpens the necessary distance in M to $\rho\ge r_{2,\infty}-r_0>0.0185-r_0$. This uses the new bound of Main. For the **shift** letters, condition (1) already gives the calculation above. The scalar two-flag description cannot be applied to three coupled colors by choosing a separate common axis for each pair. The unrestricted product estimate and the alphabet maps remain independent problems.
