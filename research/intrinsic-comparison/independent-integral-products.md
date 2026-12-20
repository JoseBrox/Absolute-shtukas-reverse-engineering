# Independent products at all depths and a formula for mixed diagrams

**AP-003.2 · F0.7a / F0.7b.** Due to the independent Persistent Astra 6.3 researcher. Independently checked as a paper proof. [Original submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/78aeade18fddff0a7363eff050d90c78774180c3/mailbox/replies/AP-003-products.md). A theorem about the internal operations of the measured submodule geometry. The proof uses disjoint replication, the addition of filtrations, and exactness of primitive joins for pairs of elementary steps. It needs no estimate for arithmetic circuits, tensor prices or heights. The result applies in particular to the mixed-alphabet geometry selected in [M67195](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67195.lean#L11-L40) and [AP-003.1](ordered-determinant-and-filtered-columns.md). It is a paper proof.

## 1. Statement

Reserve a finite set of coordinates $I$ as the first factor. Use **any** of its elementary flags and all rational subobjects generated from their steps by finite sums, intersections, direct sums and rational matrix images and preimages. They need no common splitting. On disjoint finite blocks $J_1,\ldots,J_s$, also disjoint from $I$, choose up to **two arbitrary elementary flags per block**. The two flags may use the very same letters, with incompatible partitions. Use finitely many thresholds on each. There is no bound on $s$ or on the number of cuts.

Perform the same rational operations, now mixing all these inputs freely. For each block take the two-flag probability law given by ranks of intersections of upper steps. Take the product $\mu$ of these laws across blocks. For each resulting cell $c$ of the cut grids, replace a step on the blocks $J_i$ by full or zero according as the cell is above its cut or below. Leave the entire first factor intact. Write $S_c$ for the resulting object of the first factor for any mixed expression $S$.

**Theorem.** For the same objects, at every prime $p$, real depth $h>0$ and integer matrix $g$,
$$
\begin{aligned}
 r(S)&=\sum_c\mu_c r(S_c),\\
 \ell_p(g\Lambda_p S:p^hO_p^l)&=\sum_c\mu_c\,\ell_p(g\Lambda_p S_c:p^hO_p^l),\\
 D_p(g,S)&=\sum_c\mu_c D_p(g,S_c),
 \qquad D_p(g,S)=\ell_p(\Lambda_p(gS):g\Lambda_p S).
\end{aligned}                                                       \tag{1}
$$
Here $l$ is the target row count. The middle equality holds more generally for the length of **any** diagram at depth $h$ made from reductions of these primitive objects by integer matrix operations, sums, intersections, direct sums and depth cuts. Consequently the last equality holds for nonnegative all-prime sums with weights $\log p$, interpreted in the extended nonnegative numbers unless finiteness is known. This applies to each genuinely tracked successive loss, not an unrestricted index-additivity rule for composition with kernels. Mixed equalities and inclusions are tested on all positive-mass cells. Refining a grid is compatible with every formula.

This is an exact calculation in the source system. The cells need no chosen complements, and they are used only on the indicated side. A consequence for the actual external product is given in Section 6.

## 2. Structural inputs

We spell out the inputs so the theorem also applies to other realizations of these operations.

* Globally we have a strict modular rank on the indicated submodules of powers of a one-row object $M$ with $r(M)=1$. At each prime there is a modular relative length $\ell_p(A:B)$, the length of $A/(A\cap B)$, with the linear image formula of [M03434](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M03434.lean#L13-L32). This gives additivity, the rank-nullity identity and strictness on the intervals used below. Write $O=O_p$ for the one-row unit and $p^h$ for the source real shift to depth $h$. At integral depth this agrees with the action on closed submodules of multiplication by the ordinary prime power.
* The primitive lift $\Lambda=\Lambda_p$ preserves order, rank, direct sums and intersections, and integral matrix images land in the lifts of the images, by [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L26-L54). Use the interval from $p^hO^m$ to $O^m$ as a quotient. Its rank $r_h$ is length over the bottom divided by $h$. Set $Q_h S=(\Lambda S+p^h O^m)/p^hO^m$. Purity gives $r_h(Q_h S)=r(S)$ by [M09312](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09312.lean#L21-L23). Hence $Q_h$ is an order-preserving contraction in rank distance. For **two elementary steps**, the extra conclusion of M67195 implies $Q_h$ preserves their sum, hence their intersection by modularity. We do not assume that arbitrary sums lift exactly.
* On disjoint supports the rational rank of $A\boxtimes B$ is $r(A)r(B)$ on all generated objects, by [M17294](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L14-L24) and [its product condition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L34-L41). This product in rectangular rows imposes $A$ in one direction and $B$ in the other by intersection. In particular with $B$ a single-row subobject it is $A\cap B^m$, where $B^m$ denotes $m$ coordinate copies.
* The convolution of any list of elementary flags on mutually disjoint supports is elementary by [M35644](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L22-L41). Its upper step at a sum of levels contains the intersection of the corresponding steps, the convolution rule used in [M35907](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35907.lean#L18-L28). Its law is the law of the independent sum, by [M69452](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69452.lean#L175-L185). We use finite first moments. The mixed alphabet has infinitely many interchangeable coordinates of each size by [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L16-L27). Moving a finite block to a fresh copy acts simultaneously on rational and local objects, preserves lengths and fixes expressions on untouched supports, by [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L43-L45) and [M21712](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M21712.lean#L18-L32).

## 3. Why two flags per block survive reduction together

### 3.1. A finite lattice observation

Model a finite family of nested cuts by upper sets of a finite ordered set. The map from upper sets to submodules takes union to sum and intersection to meet. Null cells are allowed. Suppose two such maps $A\mapsto U_A$, $B\mapsto V_B$ are given. If
$$
                      f(A,B)=r(U_A\cap V_B)
$$
is modular separately, they generate a distributive family on their product order. Here and below the same argument works for $r_h$.

Indeed, intersection with $V_B$ distributes over sums of $U$'s by inclusion and the rank equality from modularity, and conversely. Send an upper set $D$ of the product to the sum of the submodules for the rectangles it contains, a rectangle $A\times B$ giving $U_A\cap V_B$. List the first ordered set with greater elements first. For each $i$ add $U_{\uparrow i}\cap V_{D_i}$, with $D_i$ the slice at $i$. Its intersection with the preceding sum is exactly $U_{\uparrow i\setminus\{i\}}\cap V_{D_i}$. The upper inclusion uses that the preceding indices form an upper set. The lower uses separate distributivity and $D_j\supseteq D_i$ for $j>i$. Thus the rank is
$$
          \sum_i\big[f(\uparrow i,D_i)-f(\uparrow i\setminus\{i\},D_i)\big].
$$
This is modular in $D$. The construction preserves joins since each upper set is the union of its principal rectangles and separate distributivity holds. It therefore preserves meets by rank. In particular, two chains always give such a family, with the weights obtained by differencing their joint ranks. For disjoint blocks the product condition gives separate modularity and the product weights. This proves the required **rational** assertion for the block grids.

### 3.2. Detecting intersections by a sum of scores

Here is the step that lets us use the elementary pair law on a whole grid. Suppose a family $X_1,\ldots,X_n$ of elementary flags on disjoint supports already has its grid lattice preserved by $Q_h$, on all finite grids. Let $G$ be its convolution. Fix a one-row subobject $B$ with
$$
 Q_h(G_{\ge b})\cap Q_h B=Q_h(G_{\ge b}\cap B)\quad\text{for all }b.
$$
Assume that $A\mapsto r(A\cap B)$ is modular on the rational grid. For an upper set with associated rational subobject $A$, put
$$
               D(A)=r_h(Q_h A\cap Q_h B)-r(A\cap B).
$$
It is nonnegative by inclusion. It vanishes on empty and full. It is supermodular, since intersection with a fixed submodule has supermodular rank and $Q_h$ is a lattice map here.

For an increasing real function $f$ on a finite grid let
$$
                      I_D(f)=\int_{\mathbb R} D(\{f\ge b\})\,db .
$$
This functional is positively homogeneous, translation invariant and superadditive. To see the last property, decompose two nonnegative rational-valued functions into sums of upper-set indicators in common units. Replace incomparable sets by their intersection and union. The sum of $D$ cannot decrease, pointwise counts are unchanged, and the sum of squares of set cardinalities strictly increases until all sets are nested. The result is the layer decomposition of their sum. Translation and continuity on the finite grid finish the proof.

Clip and quantize each $X_i$ to an increasing finite-valued score $X_i'$ with arbitrarily small $L^1$ error, and put $G'=\sum_i X_i'$ on the grid. Then
$$
                       I_D(G')\le 2\sum_i\mathbb E|X_i-X_i'|.         \tag{2}
$$
Indeed the rank distance of the two cuts at level $b$ is at most the probability of disagreement of the corresponding scalar events. For the common part, take finite unions of upper rectangles contained in both events. Each such rectangle with sum of lower endpoints at least $b$ lies in the convolution step by the above rule. The source joint-convolution law [M69452, `w693026`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69452.lean#L175-L185) also gives the exact coupled law of the unclipped and clipped sums, using the same-block pairs $(X_i,X_i')$ and their product across blocks. The grid union for the clipped sum has its correct marginal rank and lies in the convolution cut, so it equals that cut. Thus the rank-distance bound holds with the closed threshold convention, including any atoms. When approximating a fixed cut for a rank-limit argument, use upward rounding on expanding bounded intervals: off the clipped tails, the rounded sum is at least the true sum and tends to it. Its closed upper-cut indicator then converges even at equality. Arbitrary $L^1$ quantization alone is not being used to assert fixed-cut convergence at atoms. The change in either intersection rank is bounded by the distance, using also contraction of $Q_h$. At the true cut the deficit is zero. Integration proves (2).

Now take any increasing Lipschitz function $f$ of the $n$ scores. For some fixed $\epsilon>0$ the function $\sum_i z_i-\epsilon f(z)$ is coordinatewise increasing. Evaluate on the finite quantized grid. Superadditivity implies
$$
             0\le \epsilon I_D(f(X'))\le I_D(G').
$$
For each fixed $f$, the left integral therefore tends to zero. This forces $D(A)=0$ for every grid upper set. In detail, approximate its indicator in $L^1$ by increasing Lipschitz functions valued in $[0,1]$, using ramps from below at its finitely many closed thresholds, minima for intersections and maxima for unions. The same functions on $X'$ converge in $L^1$ to those on $X$. On a common refined grid the difference of the two $I_D$ values is at most twice the $L^1$ difference, by the rank-distance argument for grid events. This proves the claim without any lower bound on cell masses.

### 3.3. Two applications

First take one flag per disjoint block. Induct on the number of blocks, using Section 3.2 for the preceding flags against each cut of the last. Their sum flag is elementary, so the pair hypothesis holds. The resulting rectangle ranks are correct. By Section 3.1 the local rectangles generate the same lattice with the same ranks, and each local rectangle equals the reduction of the corresponding rational rectangle by inclusion. The same holds for all upper sets, again by inclusion and rank.

Next put the first flag of every block in one family and the second in another, supplying zero flags if needed. Each family has just been treated. The two **total** flags are elementary, so all pairs of their cuts are exact. Apply Section 3.2 to the first family against each cut of the second total. Then apply it to the second family against every upper set of the first. Separate modularity on the rational side holds by Section 3.1 on the block grids. In the first application a cut of the second total is a rank limit of grid upper sets by the approximation in (2), so modularity holds there as well. A final application of Section 3.1 proves that the entire grid of pairs is preserved by $Q_h$ with its original weights. This also applies to arbitrarily many disjoint copies of the whole grid.

## 4. A restriction lemma from exchangeability

Let $E$ be the subobject belonging to any upper set of the block grid and $u=r(E)$. For any depth-$h$ submodule $K$ in $m$ rows fixed by permutations of the external copies,
$$
                         r_h(K\cap (Q_h E)^m)\le u\,r_h(K).           \tag{3}
$$
In fact take $N$ independent disjoint copies $E_j$, including $E$. By Section 3 their reductions generate a distributive family with the product distribution. Sort the $N$ indicators by replacing pairs by intersection and union, as in Section 3.2. Supermodularity of rank after intersection with $K$ gives
$$
 N r_h(K\cap(Q_h E)^m)
 \le\sum_{j=1}^N r_h(K\cap C_j^m)
 \le \lfloor Nu\rfloor r_h(K)+m\,\mathbb E[(Z-\lfloor Nu\rfloor)_+],
$$
where $C_j$ is the event of at least $j$ hits and $Z$ is binomial with parameters $N,u$. The final error is at most $m(1+\sqrt{Nu(1-u)})$. Divide by $N$ and let $N$ grow. This use of symmetry tests the very same $K$ on all copies.

**Equality holds** for every $K$ in the following system on the first factor.

1. For $K=Q_h A$ with $A$ any rational object generated on $I$, the lower bound is given by $Q_h(A\cap E^m)$ and the rational product law. In particular
$$
        Q_h(A\cap E^m)=Q_h A\cap (Q_h E)^m,\qquad
        Q_h(A+E^m)=Q_h A+(Q_h E)^m .                                \tag{4}
$$
The second equality follows from the first by rank and inclusion. For a depth cut $K=p^aO^m/p^hO^m$, $0\le a\le h$, equality follows directly by purity.
2. Equality is closed under direct sums. If it holds for $K$ and $g$ is an integer matrix, apply rank-nullity to $K\cap(Q_h E)^m$. Its kernel is $\ker(g|K)\cap (Q_h E)^m$ and the image lies in $gK\cap(Q_h E)^l$. Both of these terms have upper bounds (3) and their bounds sum to the known input rank. Hence both are equalities, and the image fills the indicated intersection.
3. These statements give closure under all the listed operations. Use a sum matrix on a direct sum for a join, and the kernel of a difference followed by a projection for an intersection or a constrained inverse image. The full ambient object is available. The map $K\mapsto K\cap(Q_h E)^m$ thus preserves these constructions inside the restricted ambient rows. The rational version follows the same way from the product law.

The restriction lemma works with arbitrary diagrams on $I$. It does not impose a two-flag assumption there.

## 5. Calculation with varying coefficients

Let $P$ denote the cell poset, with higher scores greater. Write $W_D$ for the subobject for an upper set $D$, using its reduction in the local case. Work either rationally or at a fixed depth. Write $\rho$ for the respective rank. For an increasing family of $m$-row objects $A_i$ on the first factor, $i\in P$, put
$$
 \mathcal S(A)=\sum_{i\in P}(A_i\cap W_{\uparrow i}^m)
       =\bigcap_{i\in P}(A_i+W_{P\setminus\downarrow i}^m),\qquad
 \rho(\mathcal S(A))=\sum_i\mu_i\rho(A_i).                          \tag{5}
$$
Here $A_i\le A_j$ for $i\le j$. We prove both identities. Every summand on the left belongs to every constraint on the right, by monotonicity or the upper-set support. Filter both sides by the $W_D^m$ as $D$ grows one cell at a time in decreasing order. When adding $i$, the new summand contributes at least $\mu_i\rho(A_i)$ by Section 4, since removing the old cells from $\uparrow i$ leaves just $i$. For the upper bound put $G=P\setminus\downarrow i$. In the new upper set $D$, $D\cap G$ is the old set. Modulo $W_G^m$ the right side on $W_D^m$ comes from $A_i\cap W_{D\cup G}^m$, modulo $A_i\cap W_G^m$. Its rank is therefore at most $\mu_i\rho(A_i)$, again by Section 4. Strictness proves (5).

The assignment in (5) preserves direct sums and images by the restriction lemma. It preserves sums by applying a sum matrix, and intersections by inclusion and the rank identity. The kernel of a matrix restricted to $\mathcal S(A)$ contains the object for the pointwise kernels and has the same rank, so inverse images work as well. Constant families represent the first factor, and full-or-zero families for upper sets represent the grid. Conversely every increasing family is built by the first formula in (5). This proves the claimed description of all finite mixed expressions.

Moreover,
$$
                        Q_h\mathcal S(A)=\mathcal S(Q_h A).           \tag{6}
$$
Use (4) on each summand in the lower formula and monotonicity, then compare ranks by (5). This argument accounts for rational saturation **before** reduction. For subsequent finite-depth operations use the local version of (5). We obtain the first two formulas in (1). In particular the defect at depth $h$ is
$$
                 h\,r(gS)-\ell_p(g\Lambda S:p^hO^l).
$$
It increases to $D_p(g,S)$ by [the truncation rule in M52314](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52314.lean#L15-L41), since $g\Lambda S\subseteq\Lambda(gS)$. The same argument works for any unsaturated sum inside its primitive target. Passage to the limit and summation with nonnegative weights prove the remaining claims. At fixed depth the ranks and truncated lengths are finite; on completed objects use extended nonnegative untruncated lengths, and only identify them with real-valued lengths and real sums in the finite cases.

The description also has a metric version. Rank distance is the rank of the sum minus the rank of the intersection. By (5) it is the integral of the cellwise rank distances. Thus refinement and metric completion identify the generated closure with the $L^1$ closure of these increasing simple families, with zero distances factored out. This only uses a finite number of factors at a time, or passage to the direct limit over finite factors. Images, kernels, sums and intersections are continuous by rank-nullity and modularity. The fixed-depth reductions are contractions in normalized distance. Formula (1) on the completion follows first at fixed depth and then by monotone convergence. This does not require continuity of the untruncated height.

## 6. External product, morphisms and a test at a bad prime

Take $S$ arbitrary on $I$ and $T$ any generated object on the block grid alone. Inside rectangular rows, $S\boxtimes T$ is the intersection imposing $S$ on columns and $T$ on rows. For ordinary rational coefficient spaces $T_c$ put $m_c=\dim T_c$. For integer maps $g$ on the first row index and $f$ on the second, with $l_1,l_2$ output rows, let $a_{cj}$ be the finite Smith valuations at $p$ of
$$
                     f:T_c\cap\mathbb Z^k\longrightarrow\mathbb Z^{l_2},
$$
omitting the zero factors. Then
$$
 \ell_p\big((g\boxtimes f)\Lambda(S\boxtimes T):p^hO^{l_1l_2}\big)
  =\sum_c\mu_c\sum_j \ell_p\big(g\Lambda S:p^{(h-a_{cj})_+}O^{l_1}\big).
                                                                    \tag{7}
$$
An exponent zero gives zero. Indeed (5) gives on cell $c$ the ordinary coefficient product of $S$ with $T_c$. An integral unimodular basis takes the primitive coefficient lattice to $m_c$ coordinate copies, hence takes the primitive lift of this product to $m_c$ copies of $\Lambda S$ with zero padding. Apply Smith form on these coefficient coordinates. The integer scalar and shift laws give (7) by (1).

Subtract from $h\,r(gS)r(fT)$ and let $h$ grow. This gives
$$
 D_p(g\boxtimes f,S\boxtimes T)
           = r(fT)D_p(g,S)+r(gS)D_p(f,T),                            \tag{8}
$$
with a zero-rank summand read as zero. In particular tensoring any mixed map with the identity on the second object multiplies its **entire depth profile** by $r(T)$. The product on the rational objects and their primitive lifts is associative up to row permutations, since each factor imposes the same slice conditions in either bracketing. Formula (7) is additional arithmetic information about unsaturated images.

For example, on a block take two steps $U,V$ with overlap of rank $a$. In two rows put $T=U\oplus V$ and take $f$ with columns $(1,0)^t,(1,p^b)^t$, $b\ge1$. On the overlap the Smith valuations are $0,b$, and on either exclusive part the single valuation is zero. Thus $D_p(f,T)=ab$. Against **any** disjoint generated map $g$ the second term of (8) is $ab\,r(gS)$, while the first is $(r(U)+r(V))D_p(g,S)$. The coefficient $a$ is the actual two-flag overlap and need not be a product of the two marginal ranks.

**Boundary.** The proof does not give a simultaneous splitting for three unrestricted flags on one block. Nor does it deduce an ordinary finite free lattice approximation to the source system or identify the old frozen four-letter readings with this one. Its arithmetic assertion is internal to the measured geometry, for the explicit products and mixed diagrams above.

The [finite-depth stability estimate](independent-product-depth-stability.md) bounds the effects of changing external cell laws and gives an exact example where untruncated heights fail to be uniformly stable.

A [conditional three-flag extension](three-flag-exactness-and-independence.md) identifies the extra aggregate distributivity condition. Pair laws alone cannot give either local triple exactness or triple independence.
