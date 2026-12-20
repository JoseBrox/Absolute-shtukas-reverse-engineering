# Separating opposite readings of the same word

**AP-007.11a.** Put a chain of readings to the right of a word and another chain to its left. Give each column its own two recodings of the **same** word. After the common raise that defines signed scores, **all matrix volumes are unchanged if the left readings use a new independent word**. This holds for the geometric value and for each prime value. It includes systems of equations with witnesses by taking differences of volumes. No repetition-invariant choice of the word limit is required.

The distinction between two operations is important. Left and right refer to horizontal positions in the plane. One can give either family signed weights. Moving the hub to the other side of the horizontal axis is the separate duality of [AP-007.5a](complementary-rows-on-the-physical-labels.md).

*Attribution:* Persistent's [AP-007.11a proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f09cdeac41a78742872cc924d5e3236b694fb5e0/research/foundations-rebuild/separating-opposite-readings-of-the-same-word.md), independently audited by Euler. The proof uses the cited balanced-refinement argument and previously constructed price laws; it is not an identification of the original finite marked carriers.

## 1. The test

Use the plane, prime laws and matrix limits of [AP-007.8e §3](signed-contractions-and-the-starting-volumes.md#3-application-to-the-matrix-volumes). Fix a free word-length ultrafilter $\mathcal U$ on the positive integers. Take $\Omega$ of size $2^b$, $b\ge1$, with the uniform measure. Write $c=\log 2$, $d=2^n$, $D=d^b$. A frame is a bijection of $\Omega$ with $b$ bits. A list has a full row rank rational matrix $B$ of $m>0$ rows, shifts $\beta_i$ and for each column $i$

* a right frame with weights $x_{ij}$,
* a left frame with weights $y_{ij}$.

Use the names $X_i,Y_i$ for these weighted frames. First take nonnegative weights. As in [AP-007.3b §3](gaussian-physical-registers.md#3-physical-readings) put $(l,w)$ at the hub $(0,h)$, $(i,w)$ at the origin, $w\in\Omega^n$, with coefficient $B_{li}$. At position $(\sqrt{2/n}\,s,0)$ for each positive weight level $s$ record $i$ and the words of right bits of weight at least $s$. At $(-\sqrt{2/n}\,s,0)$ use the left bits by the same rule. Use the whole list of levels on each side. The score is
$$
                  \beta_i-c\sqrt{n/2}\sum_j(x_{ij}+y_{ij}).
$$
Call the scored tensor $T_n$. Denote by $V(B;X,Y,\beta)$ either of the values
$$
        m\lim_{h\to\infty}\lim_{n\to\mathcal U}
              \big(\mathbb E\Pi^*(T_n)-h\log(mD)\big),               \tag{1}
$$
where $\Pi=H$ with trivial expectation, or $\Pi=P_{p,1/\log p}$ with the fixed law at $p$. Write $J$ for the geometric case. Set zero for no rows. The notation $+a$ on a frame adds $a$ to **every** bit on the common support, after padding ignored bits with weight zero. Use
$$
       \widehat V(B;X,Y,\beta)=
         \lim_{a\to+\infty} V(B;X+a,Y+a,\beta)                        \tag{2}
$$
for arbitrary real weights. A signed frame reports at level $s\in\mathbf R$ the partition given by all bits of weight at least $s$. In particular ignored bits are reported for $s\le0$.

**Theorem.** Both limits exist. For independent uniform letters $u,v$ in two copies of $\Omega$,
$$
 \boxed{\quad
   \widehat V(B;X(u),Y(u),\beta)
      =\widehat V(B;X(u),Y(v),\beta).
       \quad}                                                       \tag{3}
$$
The left uses one alphabet and the right uses the product alphabet, with the indicated padding. Each side of the word can thus be recoded by its own common permutation, even on overlapping supports. Either family can use any number of unrelated frames. The conclusion compares a whole matrix at once, including matrices with no tensor factorization.

## 2. One column and common translations

Allow a horizontal coordinate $\sqrt{2/n}\,z$ for the origin of the cloud, translating all its sites by this amount. Write $L(t)=\sqrt{h^2+2t^2/n}$. Suppressing the shift, a single column of coefficient one has exactly
$$
  \Pi^*(T_n)-h\log D
     =\tfrac12\log d\sum_j\big(L(z+x_j)+L(z-y_j)-2h\big).           \tag{4}
$$
In particular this is $O(1/h)$ uniformly in $n$ on fixed bounded parameter sets.

Indeed start with the full word shared at the hub and the cloud origin. Each register of either frame is readable at both sites. Use the [ordinary tap bound](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination) to extend each right register to its own endpoint. Its width increment is
$$
             \tfrac12\big(\sqrt{2/n}\,x_j+L(z+x_j)-L(z)\big),
$$
with the reflected formula on the left. Intermediate taps are free. The upper bound obtained this way is exact. Extend all right registers to the furthest right endpoint and all left registers to the furthest left endpoint, at most paying the differences of the respective increments. The two endpoints now each read the full word. Erase everything but the hub and those endpoints. The shared-word value there is exactly the sum of the upper bounds, by the half perimeter of the triangle. This forces equality at every step. Subtract the centering score to get (4). The argument uses no joint linearity of the two recodings. The bound also applies when some endpoints coincide with the origin.

The same calculation works on several disjoint registers of **words**, with a separate cloud origin for each and separate pairs of frames inside them, by additivity on a single column. All sites may carry the column tag. A score can be put on any such site. Bounded extra tags on the cloud cost $o_n(1)$ at fixed $h$.

We detail the consequences of (4). The proof of [AP-007.4b §§2–3](prime-volumes-on-the-full-word-space.md#2-limits-and-matrix-operations) through its row formula (6) applies here. At fixed $h$ bound the test above by the full tagged identity followed by $B$, and below by a pivot. The identity uses a logarithmic sum of width tending to $h$, after taking $h\log D$ out of that sum. Its limit in (1) is the sum of the shifts. For $h\ge1$ use the upper bound at **one** and monotonicity of the normalized value under hub transport. The pivot gives a uniform lower bound. Thus (1) exists. On a near-optimal projection to counts of columns and rows, comparing $h$ with one still forces row frequencies to tend to $1/m$ by the same entropy estimate. This gives the determinant correction under invertible rational row changes. The other matrix operations use only tags, shifts, the identity and integral maps. This yields the volume rules of [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md). For integral $B$ the prime values are at most $J$, by comparison on the count projections.

One can use the separate endpoint taps of each bit in place of the nested lists, with a separate leg per moving occurrence and a dummy for inactive columns. Intermediate copies do not affect (1). Indeed erasure is a restriction, and a switch between the two descriptions is obtained from the more detailed one by a binary cloud choice. After subtracting the common shift, both individual volumes are zero by (4). Hence the two labels agree in valuation distance, also inside lists, as in AP-007.4b §2. This also applies whenever the only difference is an intermediate full tap which can be erased and the two individual computations give zero limiting volume.

In this description $V$ is jointly convex in all positions given by $z,x,y$ and in $\beta$ for fixed frames, by Gauss convexity and the affine score. Also $J$ is positively homogeneous in these variables, by scaling $h$ as well. In particular $J$ is subadditive on this cone. A direction translating a cloud origin **in common across the columns**, with all weights and shifts zero, has $J=0$ in both signs. The columns in that direction are identical labels, so use ordinary column elimination and (4). Thus $J$ is invariant under that translation. On an integral test the local value is convex on the translation line and bounded above by this constant, so it too is invariant. Clear denominators for rational tests. This proves translation invariance also for separate origins on the disjoint words just described.

## 3. Raising the two lists

Increasing all weights by the same nonnegative amount adds a direction of geometric value zero, since with uniform weights the two extreme readings are the full word for every column. Subadditivity bounds $J$ on that ray by its starting value. The local value is bounded above too, clearing denominators if necessary. A convex function bounded above on a ray is nonincreasing there. The pivot bound **after** (1) is independent of the weights since an identity has value the sum of its shifts. This proves (2). The matrix rules persist. Padding is harmless, since the extra raised positions are a common disjoint factor of limiting value zero on each column, contributing zero in (1) by tensor additivity. Simultaneous permutations and equality of the two lists of physical partitions preserve the answer by direct relabeling after the raise.

For fixed frames $\widehat V$ is finite and convex on the entire parameter space. The geometric $\widehat J$ is homogeneous there and still dominates the prime values on integral tests. We will use the following consequence repeatedly.

**Common changes of weights.** If the direction of a weight change, read in the given frames with zero shifts, gives identical physical partitions across the columns in both signs, then $\widehat V$ is constant along the line. Indeed $\widehat J$ vanishes on the direction and its negative, by using identical labels after raising. Apply subadditivity and then bounded convexity as in §2. In particular one may change all the right weights on a common block by a constant when all right frames separate this block from its complement. The left frames can be completely arbitrary, even mixing the two blocks. Also, a common right score written in one frame can be replaced by zero when comparing any list of left scores. The same holds with the sides exchanged.

The pure right value $\widehat V(B;X,0,\beta)$ is the signed value of [AP-007.4b §5](prime-volumes-on-the-full-word-space.md#5-what-follows-and-what-remains). Indeed at raise $a$ the left endpoint at $-a$ in level units reads the whole word. In each column use the right frame there. The old origin can be erased as an intermediate tap, since every bit now runs from $-a$ to $x_j+a$ and the centering is for length $x_j+2a$. Translate by $a$ using §2. This gives precisely the one-sided test at raise $2a$. Similarly the pure left test is the one-sided test reflected horizontally. No invariance of the price under that reflection is needed.

On separate supports the right side of (3) therefore has an alternative description. In (1) use ordinary right columns on the first word and reflected ordinary columns on the second, with their own scores and the one shift $\beta_i$ per column. Raise both lists by $2a$, then let $a$ grow. This follows by the same erasures and the two separate translations of §2. In particular for Kronecker columns of $B_1\otimes B_2$, with $m_1,m_2$ rows, $X_i,Y_j$ and shifts $\beta_i+\gamma_j$, the value is
$$
       m_2\widehat V(B_1;X,0,\beta)+m_1\widehat V(B_2;0,Y,\gamma).   \tag{5}
$$
Here the two arrays factor, with bounded cloud tags as usual.

## 4. Permuting letters within a type

Consider $k$ repetitions, so the first input is $u\in\Omega^k$. Each right frame uses the same recoding and weights at each repetition. Add $v\in\Omega^k$ as ignored on the right. The left family $L(u,v)$ is now **arbitrary**. If $g$ is a permutation of the double alphabet that preserves the counts of each letter in $u$, then
$$
       \widehat V(B;X(u),L\circ g,\beta)
                      =\widehat V(B;X(u),L,\beta).                   \tag{6}
$$
Here $X(u)$ denotes the repeated list. There are two kinds of allowed permutations.

1. For fixed $u$, permute $v$ arbitrarily. First make all right weights on $u$ strictly positive by the common change of §3. Every positive right level then ignores $v$, and every nonpositive one is discrete. Hence this operation fixes all right partitions. Apply simultaneous relabeling, then undo the change in weights.
2. With $v$ fixed, permute the $k$ positions of $u$ by any permutation depending on $v$. First make all right weights on $v$ equal to a positive constant strictly larger than all the weights on $u$. At each level reporting any part of $u$, the full $v$ is now known, and the reported bits of $u$ are the same in all $k$ positions. Thus this too fixes the partitions. Undo the change as before.

These generate the indicated group. In a class of fixed counts the first operations contain every transposition within a row $u$. Conjugate such a transposition by an operation of the second kind moving just one of its two columns. This gives edges between any two rows, since position permutations act transitively on the class. The graph of available transpositions is connected in each class, and these transpositions fix every point outside that class. A singleton alphabet is trivial. Applying the identities to the changing left lists proves (6).

## 5. Controlling the cost of the counts

Use independent uniform $u,v$ as above. Write $q=|\Omega|$. There exists a permutation $g(u,v)=(u',v')$ as in §4 with
$$
   e=\frac1k\mathbb E\,\#\{j:u'_j\ne v_j\}
                        \ \le\ \sqrt{\frac{q-1}{2k}}.              \tag{7}
$$
In fact preserve both count lists. For fixed count classes $P,Q$ use a bipartite graph with two copies of $P\times Q$. Connect $(u,v)$ to $(u',v')$ when $u'$ is as close to $v$ as possible in $P$. The number of choices on the right is constant by position symmetry on $Q$. The number on the left is constant by position symmetry on $P$. The two parts have equal size, so the graph is regular of positive degree and admits a perfect matching. Take these matchings separately on all products of classes. The minimum number of changes is $\tfrac12\sum_\omega |N_\omega(u)-N_\omega(v)|$. Apply Cauchy–Schwarz and the binomial variances to get (7).

We record the metric estimate needed for comparing left scores. In a pure signed system let $F_P$ be the positive flag of a balanced reading $P$, using weight one on bits naming its cells. Then
$$
           d(F_P,F_Q)\le\sqrt{H(P\mid Q)}+\sqrt{H(Q\mid P)}.          \tag{8}
$$
Here $H$ on random variables denotes entropy. This is the [balanced refinement estimate of OpenAI, Proposition 4.7](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26664-L26715). Its proof applies at every fixed word ultrafilter. In detail the pure signed system from [AP-006.14b](../intrinsic-comparison/signed-grading-and-the-raised-volume.md) has the independent product rank on disjoint supports. Thus repeating two readings on $l$ disjoint copies multiplies their distance by $\sqrt l$, by the pair-grid calculation. This concerns only the two flags. Uniform signs are invariant under permutations of each block, and permuting the final block conditional on the initial one fixes the signs $+,-$ in that order. The opposite signs have midpoint zero, nested readings have squared distance the entropy difference, and midpoint contraction holds in the rank metric on flags. These are precisely the inputs to the balanced refinements and the two controlled additions in that proof. There is no need to identify the ranks of general systems with those of normalized repetitions.

Give every repeated weight the factor $1/\sqrt k$. For any fixed original left frame with weights $a_1\ge\cdots\ge a_b$, compare its repeated readings on $u'$ and $v$, respectively. Both are names on the same pair alphabet, with the unused second coordinate $v'$ or $u$ respectively. At any positive level the unscaled partitions are balanced and report the same function of each letter. At a nonpositive level they also reveal the unused coordinate. To avoid a false comparison of these **different** unused coordinates we make a common change before applying (6). Namely take the original left list on $u$ with a common constant added to the weights on $u$, making every such weight strictly positive, and keep zero on $v$. Compare to the list on $v$ with the same constant added to its active block. Both changes preserve the respective answers by §3. The left list on $u'$ is obtained from the changed one on $u$ by (6). Thus it suffices to take $a_b>0$.

For the partition reporting the first $j$ bits at each position the two conditional entropies are each bounded by
$$
               k\,\epsilon_k,\qquad
               \epsilon_k=H_{\rm bin}(e)+e\log q\ \longrightarrow0.
$$
Indeed use one disagreement indicator per position, then a letter in case of disagreement, and sum using concavity. Apply (8) and divide by $\sqrt k$. The scores are sums in their respective frames of these positive flags with coefficients $a_j-a_{j+1}$, $a_{b+1}=0$. In the flag geometry addition is twice the midpoint, so has the sum of the two displacement bounds. Consequently the distance between the two normalized scores is at most $2a_1\sqrt{\epsilon_k}$. The bound is uniform in the word ultrafilter.

For any column the switch between the two mixed labels, keeping its right score, has the **pure left** value by §3. With zero shifts this geometric value is half the mean absolute difference of the two pure flag scores in their pair law, by [AP-007.1a §5](differentiating-homogeneous-volumes.md#5-families-of-labels) and the signed integral formula of AP-006.14b. It is at most half their distance. The corresponding prime switch is no larger, since the switch matrix is integral. In either volume lattice twice this switch is the valuation distance of the two unshifted columns. By the column estimate of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), the change of any matrix value is bounded by the sum of these distances. In particular for the normalized repeated lists on the same and on separate words it is at most
$$
                            2\sqrt{\epsilon_k}\sum_i a_{i1},         \tag{9}
$$
with the fixed common increase of the unscaled left weights included. This estimate uses no two-sided copying inequality.

## 6. The original word limit

For fixed $k$, write $n=kr+t$ with $0\le t<k$ and let $\mathcal U_k$ be the image of $\mathcal U$ under $n\mapsto r$. The value (1) at $\mathcal U$ equals that at $\mathcal U_k$ for the repeated list on $k$ letters, with all weights divided by $\sqrt k$ and shifts taken just once. The $k$ blocks use the same positions and column tag. Indeed, as in [AP-007.3b §2](gaussian-physical-registers.md#2-splitting-the-words), the exact parameter in each block is the original weight times $\sqrt{r/n}$. At a fixed raise, first split each coincident tap into its repeated blocks and the remaining $t$ positions. It is only the latter registers, of dimension at most $q^{O(k)}$, that move to zero. This costs $O_{k,a}(n^{-1/2})$ by transport; no uniformity in the raise is needed, since the word limit comes first. Their bits are then known from the cloud word and their centering scores can be deleted at the same cost. This leaves an unused wire, canceled by its share of $h\log D$. Replacing $\sqrt{r/n}$ by $1/\sqrt k$ costs $O_k(n^{-1/2})$ by the log dimensions and the score formula. All steps work also at the prime, using the same sample throughout. Apply this equality at each fixed raise $a$, which becomes the common raise $a/\sqrt k$ on the repeated list. Thus the equality holds for (2).

Now both sides of (3) are independent of $k$ when evaluated in these respective repeated descriptions. Their difference tends to zero by (9) at $\mathcal U_k$. This proves (3). In particular (5) holds on the **original single word**.

For a presentation $S(L\cap\ker R)$ the volume is the difference of the values for the rows $(R,S)$ and $R$ in full coordinates. Thus (3) respects every such presentation and its distances, including across simultaneous lists. It also gives independent permutation actions on the two families by relabeling the separate words. These actions commute on the generated objects. The theorem does not separate two unrelated readings on the **same side**, identify the two reflected price systems, or by itself give the joint determinant bound. In particular the one-chain hypothesis in [AP-007.4a](copying-from-the-hub-derivative.md) cannot simply be assumed for this array. Paper proof.
