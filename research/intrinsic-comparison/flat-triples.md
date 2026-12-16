# CP114-G. Three arbitrary Gaussian cuts with zero saturation cost in the flat model

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-114-random-flags-flat-triples.md) · [Mixed charts](random-flags.md) · [Harmonic comparison](pascal-boxes.md)

**Subsequent result.** [CP115-D](strict-tail.md) proves strict separation of the harmonic and flat three-arm relation dimensions throughout the open low region. The proposed lower bound at the flat tail therefore fails for harmonic weights. See [CP115-A](gap-prices.md) for updated arithmetic ranges.

Use the tensor of integral planes with high lines the two axes and the diagonal, as in [CP113-T](three-cut-cost.md). The **flat** law gives every position the same positive absolute score amplitude. It produces Gaussian readings in the limit. No alignment, sign condition or size bound is imposed on the three cutoffs. The harmonic law has unequal amplitudes. We do not replace that law inside a pre-existing diagram.

**Theorem.** For every flat stage, the low triple quotient $T$ of CP113-T and its dual-high version vanish. All three cuts together split integrally into lines and marked planes at every threshold. Arbitrary repetitions of the three rows, disjoint packets, scalar conditioning independent of the word choices, and arbitrary successive integral columns satisfy the ordinary all-prime inequality with no starting entropy. The quadratic, ordered and degree conclusions of [CP113-G §3](moving-arms.md) hold on these templates with their stated assumptions. At Gaussian scale we compute the full distribution of those templates.

## 1. Integral interpolation on layers

We give details of the classical ballot or Bier basis (compare [Ghorbani, Khosrovshahi, Maysoori and Mohammad-Noori, Theorem 1](https://arxiv.org/pdf/0709.3144)) to ensure validity at small primes. Call $J=\{j_1<\cdots<j_s\}\subseteq [n]$ ballot if $j_i\ge2i$. On layer $k$, the functions
$$
             b_{J,k}(I)=\mathbf1_{\{J\subseteq I\}},
        \qquad |J|\le\min(k,n-k),\quad J\text{ ballot}
$$
form a basis over $\mathbf Z$.

Induct on $n$, with singleton endpoint layers immediate. First let $k\le n/2$. Separate rows and labels by whether they contain $n$. On the rows avoiding $n$ we get the inductive basis at $k$ on $[n-1]$ from labels avoiding $n$. At $n=2k$ no such label has size $k$, as required. Labels containing $n$ vanish there and after removing $n$ they give precisely the basis at $k-1$ on $[n-1]$ on the remaining rows. For $k>n/2$ complement the rows. The new function is the sum of $(-1)^{|D|}b_{D,n-k}$ over $D\subseteq J$. Every subset of a ballot set is ballot, and this transformation has unit diagonal up to signs. Subtracting sizes of successive lower-half bases gives $N_s=\binom ns-\binom n{s-1}$ ballot labels of size $s\le n/2$, using zero outside the binomial range.

For the inclusion matrix from layer $l$ to layer $k\ge l$, the image of $b_{J,l}$ is
$$
                 \binom{k-|J|}{l-|J|}b_{J,k}.                  \tag{1}
$$
Count the intermediate subsets. When $k<l$ the matrix is zero. Whenever $J$ is allowed in both bases this formula is a single coordinate.

## 2. Saturation and exact dimension

Let $d_i$ be the largest allowed number of low positions in the $i$-th high word list, with $-1$ for an empty list. A full or empty mark reduces to a pair, so suppose $0\le d_i<n$. A pair has zero intersection if $d_i+d_j<n$, and has full sum if $d_i+d_j\ge n-1$, by opposite word counts. If there is a full pair and a direct pair of different indices, the integral lemma of CP113-G applies after ordering the arms. Otherwise use the low case or dualize a high triple. Taking annihilators replaces $d_i$ by $n-1-d_i$ in dual orientations, again three lines with pairwise unit determinants. The tensor length $n=0$ has only trivial marks.

In the low case all pairs are direct. Use the first two axes as a word basis, with the first axis high at a zero bit. The first two marks remove the layers $k\le d_1$ and $k\ge n-d_2$. In the remaining layers
$$
           d_1+1\le k\le n-d_2-1,\qquad m=n-1-d_1-d_2,
$$
the third mark has precisely the inclusion matrix with columns all subsets of size $l\le d_3$. A low diagonal position fixes the second axis, and a high one expands as the sum of both. If $m=0$ the row quotient is zero.

Permute the arms to put $d_3=\min d_i$. This choice is decisive. Every ballot label on a selected column layer now occurs in **every** remaining row layer, since $d_3\le\min(k,n-k)$. Thus (1) gives a direct sum over ballot labels, with unused zero rows. The matrix at a label of size $s$ is
$$
       \left(\binom{k-s}{l-s}\right)_{
                d_1+1\le k\le n-d_2-1,\ s\le l\le d_3}.
$$
It has rank $\min(m,d_3-s+1)$ with all nonzero Smith entries one. In fact the square minor on the first that many rows and columns is one. Replace consecutive evaluations by successive forward differences at the first row. The identity $\Delta\binom{x}{j}=\binom{x}{j-1}$ gives triangular entries with unit diagonal. This proves $T=0$ integrally, at all primes and depths at once. The proof uses all the column layers down to the empty set and consecutive row layers.

The number $r$ of independent relations among the three marks, equivalently the multiplicity of the plane with three different lines in CP113-T, is
$$
 r=\sum_{s=0}^{d_3} N_s(d_3-s+1-m)_+
   =\sum_{l=0}^{d_1+d_2+d_3-n+1}\binom nl .                    \tag{2}
$$
The last equality telescopes. An empty sum is zero. Each relation is specified by its third input in the kernel of the projected matrix because the first pair is direct. An integral decomposition in the original lattice now follows from CP113-T §1 with index one. This includes $m=0$ in (2).

## 3. Gaussian law of the cells

Normalize the word score to $n^{-1/2}\sum_{l=1}^n\epsilon_l$ with uniform signs. Write $a_i$ for the standardized thresholds and $F(a)=\Pr(Z\ge a)$ for a standard normal. For fixed real $a_i$, $d_i=\lfloor(n-a_i\sqrt n)/2\rfloor$ at large $n$. Thus in the strict low region $a_i+a_j>0$ for every pair we have
$$
        2^{-n}\dim U_i\longrightarrow F(a_i),\qquad
        2^{-n}r\longrightarrow F(a_1+a_2+a_3).                   \tag{3}
$$
Use the binomial central limit theorem in (2). The bounded rounding errors in the index are negligible. For high triples use (3) on the annihilators with thresholds $-a_i$.

Let $u_i=F(a_i)$, and in the low case $v=F(a_1+a_2+a_3)$. In units of ambient dimension the plane multiplicity is $v$ (dimension mass $2v$), the three single-color line masses are $u_i-v$ and the remaining empty mass is $1-\sum_i u_i+v$. In the high case use the dual low numbers and complement the masks. In the intermediate region choose a full pair $A,B$ and direct pair $B,C$. The multiplicity of planes in CP113-G §1 is $\operatorname{rank}((A+C)/A)$, normalized to $\min(u_C,1-u_A)$ since the pair is opposite. On each plane all three marks are different lines. Residual line masses follow by subtraction and inclusion-exclusion. The triple intersection is zero and pair intersection ranks are $(u_i+u_j-1)_+$. At equality boundaries perturb the cutoffs. The limiting proportion of changed words tends to zero and intersection and sum ranks are contractions. For example $a_i+a_j=0$ gives $v=u_k$ on the low boundary. The full template law agrees there. These arguments also give convergence for varying thresholds tending to the specified ones.

Independent scalar shifts are allowed by conditioning and bounded convergence. One may use a random active length going to infinity in probability, with a convergent nonzero overall standard deviation, by the same calculation along subsequences. In [CP114-X §4](random-flags.md) using one plane gives a binomial count of active positions. The all-inactive case has vanishing weight. Scores $(1,-1)$ on the first plane and zero elsewhere have variance $2h$ in the limit.

## 4. Consequences and replication scope

For a fixed triple per packet the decomposition is simultaneous before any row operation. Take tensor products of decompositions on disjoint packets. The forms in the quotient of each starting mark are coordinates and signed differences of coordinates. The output-row expansion of [CP113-G (2)](moving-arms.md) gives, for any terminating scalar column sequence $v_i$ and positive column prices $p_i$,
$$
 b^{-1}\sum_i\log |Q_i|+\sum_i d'_i\log p_i
   \le \sum_{j:c_j>0} c_j\log\left(\sum_i|v_{ji}|p_i\right).
$$
Here $b$ is the stage dimension, $c_j$ the remaining normalized row capacities, $d'_i$ the normalized rank increments, and $Q_i$ the successive index groups. This is a full stage bound including any prime factors of the scalar entries. It excludes only the **extra** torsion from the three initial marks. Independent packets may interact through arbitrary columns. The plane and line metrics, quadratic bound, ordered comparison for the permitted scored flags, and degree under restriction follow as in CP113-G §3. They require no estimate of the original word-basis determinant metric.

At a fixed list and fixed scalar matrices only finitely many integral cell templates occur. The multiplicities above determine all ranks, actual Smith distributions, residue readings and normalized auxiliary heights on generated expressions. Within an independent flat packet, $q$ independent equal replications with normalization $q^{-1/2}$ simply replace $n$ by $qn$, and have the same limits by §3. Different packets may use different positive integer replication counts. This argument also works when active lengths are separately thinned as in §3, by pooling the selected positions before cutting. For simultaneous disjoint packets take independent samples and their product cell laws, or condition first on genuinely common scalar shifts. A unit real vector of nonnegative amplitudes may also be implemented by allocating $\lfloor c_i^2 n\rfloor$ equal-size positions to the $i$-th copy with the remainder distributed to make $n$. This last convention uses proportional stage lengths. [CP114-X §2.1](random-flags.md) constructs one system with this subdivision law and the same marginal rank geometry on every interval. It does not prove arbitrary unequal reweighting at equal stage lengths.

The argument covers arbitrary repetitions and restrictions of one specified triple on a packet. It does not select one degree over every incompatible triple on the same packet. The flat and harmonic limits have the same two-direction Gaussian laws. Neither that fact nor vanishing torsion here proves equality of their three-direction relations or of their fixed-modulus losses. See [CP114-H](pascal-boxes.md) for what can be transferred.
