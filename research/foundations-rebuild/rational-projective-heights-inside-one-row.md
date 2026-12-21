# Rational projective heights inside one row

**AP-007.20d.** In the rebuilt signed geometry, every finite rational projective space occurs inside **one** row. The same coordinates work at the generic point and at every prime and depth, including 2. All log covolumes satisfying the scalar rules of [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) see the usual primitive Plücker height in these coordinates up to a bounded error. The bound is uniform over the rational spaces of a fixed ambient dimension and over the choice of log covolume.

The complementary triple and the use of graph coordinates for three middle flags are familiar from [CP108-R](../intrinsic-comparison/independent-blocks.md#2-positive-theorem-for-simultaneous-arithmetic) and [CP108-D](../intrinsic-comparison/anchored-flags.md#1-scope-and-reduction). We use the cuts of the rebuilt system itself, including their given integral lifts. We will not choose a scalar model that replaces those lifts.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3fed68d27d7466f53edeb3c2a5f3b077128984b/research/foundations-rebuild/rational-projective-heights-inside-one-row.md).*

## 1. Integral coordinates from three physical paths

Use [the signed frames](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input) obtained in [AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison), with [the rebuilt input](prime-volumes-on-the-full-word-space.md). On four actual letters take the three binary partitions
$$
                  x_1=x,\qquad x_2=y,\qquad x_3=x+y
                       \quad\text{over }\mathbb F_2 .
$$
For each $i$ take the upper zero cut $U_i$ of the score with weights $(1,-1)$ in the frame $(x_i,x_j)$, for either $j\ne i$. Indeed, the path reports the two-bit partition through level $-1$, just $x_i$ from there through $1$, then nothing. This proves independence of $j$, including after a common raise.

For any pair $i\ne j$ use the frame $(x_i,x_j)$. The two scores there are opposite nonconstant Gaussians. The one-frame rule therefore gives
$$
       r(U_i)=\tfrac12,\qquad U_i\oplus U_j=M,\qquad
       (\Lambda_p U_i)_n\oplus(\Lambda_p U_j)_n=O_p/p^n O_p          \tag{1}
$$
by addition, with $M$ the unit row. Equalities are in the faithful geometry, or equivalently modulo zero length at each finite level. These are simultaneous statements about the **same three** subobjects. They need no joint classical distribution of the three signs.

Put $A=U_1$. In $U_1\oplus U_2$, $U_3$ is the graph of an isomorphism $\phi:A\to U_2$. Explicitly $\phi(u)=w$ means $u\in U_1$, $w\in U_2$ and $u+w\in U_3$. The identical formula works integrally by (1), with unique values in both directions. Thus
$$
                    \sigma:A^2\longrightarrow M,\qquad
                    (u,v)\longmapsto u+\phi(v)                     \tag{2}
$$
is an isomorphism given by linear equations, memberships and witness projection. Its inverse is given by the reversed graph. The three cuts have directions $e_1,e_2,e_1+e_2$ in these coordinates.

Use $k$ disjoint four-letter blocks. Write
$$
    D=2^k,\qquad a=D^{-1},\qquad A_k=\boxtimes_{i=1}^k A^{(i)} .
$$
The independent products of (2) give an isomorphism $\sigma_k:A_k^D\to M$, of rank one in total, with $r(A_k)=a$. In detail, distribute the external product over the two summands in each block. On a component use the indicated products of the inclusions and graph isomorphisms, and sum. These products are products of the defining graphs and their membership, image and witness maps; they do not treat $\phi$ as a scalar row matrix. All the inverse identities survive multiplication by a disjoint primitive object by [AP-007.5c (1)–(2)](primitive-products-at-every-depth.md#1-statement). Apply this in one variable at a time, factoring a product map into changes of the separate factors. The same proof applies to the integral graphs at every level. For $k=0$ use the identity.

## 2. A full family of scalar tests

For $W\subseteq\mathbb Q^{mD}$ a rational subspace of dimension $s$, take a basis matrix $P$ of $W\cap\mathbb Z^{mD}$. Use $m$ copies of $\sigma_k$, denoted by $\sigma_{k,m}$, and set
$$
     F_W=P A_k^s,\qquad S_W=\sigma_{k,m}F_W\subseteq M^m .
$$
Then
$$
   r(S_W)=a s,\qquad
   (\Lambda_p S_W)_n=\sigma_{k,m}\big(P((\Lambda_p A_k)_n)^s\big).     \tag{3}
$$
In fact $P$ completes to a unimodular matrix. Its image in $A_k^{mD}$ is a direct summand, with the displayed integral summand at all levels. Transporting both summands by (2) gives complementary integral towers, so the first tower is the primitive lift of its generic object by [AP-006.2](../intrinsic-comparison/geometry-from-prime-power-tests.md). In particular $W$ can be read back from $S_W$ by testing containment of rational directions. For a direction outside $W$ one of the complementary coordinates is nonzero and has full rank $a$ on that copy of $A_k$.

All matrix units of size $D$ now act inside one row. Conjugate the ordinary coordinate matrices by (2) and its products. This gives faithful copies of $\mathrm{Mat}_D(\mathbb Q)$ generically and $\mathrm{Mat}_D(\mathbb Z/p^n)$ at depth $n$. Indeed a nonzero entry at depth $n$ of valuation $b<n$ has image of length $(n-b)a>0$ on its input copy. Here we use purity and the reduction rules for $A_k$.

More generally, all rational row diagrams in these coordinates have their usual dimensions multiplied by $a$. All finite linear tests on (3), including arbitrary internal matrix entries and hidden variables, have their usual lengths multiplied by $a$. To see this, replace every membership by the corresponding matrix image with extra variables, and put the equations in a single kernel. The image length of a scalar matrix follows by Smith reduction on the copies of $(\Lambda_p A_k)_n$. The projected kernel length is the whole kernel length less the kernel length with visible variables set to zero. This also proves the assertion for indices by passage to the limit. The construction respects products on disjoint lists of blocks,
$$
                    S_W\boxtimes S_{W'}=S_{W\otimes W'},             \tag{4}
$$
with the ordinary ordering of the indices understood. Indeed the tensor of the two primitive basis matrices completes to a unimodular matrix by tensoring their completions.

For example, already for $k=m=1$ the two primitive directions $(1,0)$ and $(1,t)$, $t$ a nonzero integer, fill the row rationally. The deficiency of their integral sum at depth $n$ is $\tfrac12\min(n,v_p(t))$. Choosing $t=2^b7^c$ allows arbitrary separate exponents. This is an example of the integral coordinates, not an identification with the project's original marked comparison at those primes.

## 3. Every admissible absolute height detects these coordinates

Let $f$ be **any** log covolume satisfying the scalar conclusions of AP-006.5, without assuming its product law. In this section all covariances are the identity unless indicated. Write
$$
      h(W)=\tfrac12\log\det(P^tP),\qquad
      R=\operatorname{graph}(\sigma_{k,m})\subseteq M^{mD+m}.
$$
We have the explicit sandwich
$$
\begin{split}
   s f(A_k)+a h(W)-f(R)-\tfrac m2\log 2
             &\le f(S_W)\\
             &\le (s-mD)f(A_k)+a h(W)+f(R)+\tfrac m2\log 2 .
\end{split}                                                         \tag{5}
$$
In particular
$$
             \left|f(S_W)-D^{-1}h(W)\right|\le m C_k                \tag{6}
$$
with $C_k$ independent of $m,W$ and $f$.

First the induced metric formula [AP-006.5 (12)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#5-empty-rows-and-change-of-metric) gives
$$
       f(F_W)=f(A_k^s;(P^t P)^{-1})=s f(A_k)+a h(W).                \tag{7}
$$
For the second equality an invertible rational matrix $B$ of size $s$ preserves $A_k^s$ and has signed index $a\log|\det B|$ by Smith reduction. Apply covariance transport and approximate an arbitrary real square root by rational matrices.

On $R\oplus F_W$ use the scalar map $(x,y,z)\mapsto x-z$. Its image is $A_k^{mD}$ of rank $m$, its norm is $\sqrt2$, and projecting its kernel onto $y$ gives $S_W$ by a contraction. Use [AP-006.5 (5)](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#1-statement) twice. Dropping nonnegative indices and kernel terms gives
$$
             f(S_W)+mD f(A_k)\le f(R)+f(F_W)+\tfrac m2\log2 .
$$
On $R\oplus S_W$ instead take $(x,y,z)\mapsto y-z$, with full image $M^m$. Project the kernel onto $x$ to get $F_W$. This gives the other inequality in (5).

Now $f(A_k)\ge0$ and $0\le s\le mD$. Also $R$ is a direct sum of $m$ copies of the fixed one-output graph. That graph has a fixed presentation using the elementary cuts, and hence a uniform upper bound $B_k$ on $f$ by [AP-007.20a (3)](a-tensor-product-degree-from-asymptotic-column-tests.md#1-data-and-test). Thus $C_k=B_k+\tfrac12\log2$ works. Even across different realizations one can bound all ranks in that upper estimate by the numbers of rows.

## 4. Consequences for one-row origins

All rational projective spaces embed by padding to a power of two and using $m=1$. At fixed $k$ a bound on the height of these rows leaves only finitely many of them, since the primitive integral Plücker vectors have bounded Euclidean norm by (6). The leading part of the height is exact under iteration. For a nonzero primitive integral vector $z$ of length $D$, and an integer $q\ge2$, take the lines $W_n$ spanned by $(z_i^{q^n})_i$. For **every** such $f$,
$$
               \lim_{n\to\infty} q^{-n} f(S_{W_n})
                          =D^{-1}\log\max_i |z_i|.
$$
Indeed the powered vectors remain primitive and their Euclidean norms are within a factor $\sqrt D$ of their largest entry.

Thus the zero origins of [AP-007.20c](an-absolute-product-degree-for-split-relations.md#5-maps-and-other-origins) cannot persist through unrestricted projections. The obstruction already uses one output row of rank $1/2$, for example the directions $(1,t)$ as $|t|\to\infty$. More directly, take the sum from the two input rows with directions $(1,0)$ and $(1,t)$ into the full unit row. Its kernel is zero and its integral charge is $\tfrac12\log|t|$. Input covariance $\operatorname{diag}(1/2,1/2)$ and unit output make this a coisometry; the covariance change adds $\tfrac12\log 2$ to the sum of input origins. Thus admissibility forces their sum to be at least $\tfrac12\log(|t|/2)$. In particular zero origins already fail at $|t|>2$. The map changes the multiset of one-row pieces, so this does not contradict AP-007.20c. This does not obstruct the existence of other origins or force their bounded part. A choice of the latter from the actual symmetries of these three paths is a separate question.
