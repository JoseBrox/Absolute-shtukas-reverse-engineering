# Compressing wires by a four-point transfer

**AP-007.9d.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/855ec2fc18eaf794a886c386977bd74c604f31e6/research/foundations-rebuild/compressing-wires-by-a-four-point-transfer.md)); independently reviewed and clarified by Euler’s team. The most substantial remaining geometric input to [AP-007.9c](forcing-the-plane-by-summing-over-rail-orders.md) was the compression of the internal wires of a replicated computation. Here we give a different reduction under the tree hypothesis. Its basic substitution exchanges the two pairings of **four** sites. Its progress measure is the number of bits on the remaining wires.

The problem is that the substitutions can make a vertex acquire many neighbors. We reconnect the resulting ports by a bounded-degree graph. Distances to a median in a tree have an exponential tail on this graph. Consequently an exponential deterioration in a second moment over $r$ steps costs only a **linear** factor in $r$ in the number of bits. Any geometric decrease in the first moment can absorb it. We do not need a contraction in a quadratic norm.

We use the replicated layout, idea of packing thick endpoints, and the need for global correction budgets from [OpenAI's slot construction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor-appendix.tex) and [arithmetic compression](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2866-L3814). Our assignment depends on the means of the individual wires. The shrink uses neither the six-site energy inequality nor the comparison of energies of split parallel slots. The port construction below uses just expansion of vertex sets. We include the estimates on replicas, since an average over all inputs or all histories would not suffice.

## 1. Setting and result

A base graph is a loopless multigraph of bounded degree, with a binary vector space of lanes at every base vertex. Each base edge matches lanes by a fixed XOR translation. A position is a base vertex with a lane. An actual edge is one of the matched pairs. Its nonnegative integer width is the number of binary equality wires there. Widths can be arbitrary functions of the lane, also zero. Different graph blocks can be treated in disjoint union. All operations on edges preserve the blocks. At a position there is a table with entries in $\{0,1,-1\}$. Legs not being compressed are carried together with it. All log counts are binary.

Use $n$ positions, total width $W$, reference bound $X$, and scale $x=X/n$. For the load $\ell$ at a position count its incident widths, so $\sum\ell=2W$. Write $\mu_v$ for the mean load over the lanes at a base vertex $v$, and $\mu_e$ for the mean width at a base edge $e$. Put
$$
     M_1=\max_v\mu_v,\qquad M_2=(n^{-1}\sum\ell^2)^{1/2}.
$$
We will require $x$ sufficiently large. Constants depending on fixed layouts but independent of numerical precisions are called structural. The lanes have high and low coordinates. Only a fixed number of high coordinates per operation may be consumed. A fixed high coordinate vector and all its low coordinates constitute a low coset.

For each of the finite site lists used by the templates, assume **all modular points on that list** give tree metrics. The comparison must hold at every such point; testing a finite sample of points on the list does not suffice. Use the signed wire templates of [AP-007.9a §4](two-tree-substitutions-for-wires.md#4-how-the-rules-act-on-integer-arrays). We first state our width result within the expansion by these templates. In particular we specify exactly which estimates require the arithmetic cutoffs.

**Reduction.** There is an absolute degree bound $d_0$ with the following property. For each fixed $B_0\ge1$, start at degree at most $d_0$, with
$$
                     W\le X,\qquad M_1,M_2\le B_0 x.               \tag{1}
$$
There is a fixed sequence of substitutions, followed by reconnection to degree at most $d_0$, such that for every admitted term
$$
     W'\le X/4,\qquad M'_1,M'_2\le B_1 X/n',\qquad n'\asymp n        \tag{2}
$$
for structural $B_1$ and comparison constants. The final estimate for $n'$ holds separately on every block. The sequence uses a fixed finite set of patterns. At each substitution we allow a sufficiently small fixed multiple of $X$ in corrected multiplicities of each kind, over the whole disjoint union. The ordinary selector rates can be chosen sufficiently small before prescribing the precision. The placement decisions apply to the entire disjoint union. The substitution powers are fixed after prescribing it. For each such choice (2) holds once $x$ is sufficiently large, independently of the widths. All intermediate total widths are structurally $O(X)$.

Position lists, table expressions and the maximum load plus a fixed padding allowance grow by structural factors. In passing to new lanes, old low cosets move intact by translations. A low coset's table arguments may be gathered with other arguments. No original position or table is split between destinations. The decisions that affect this movement can be made from base data, reported sums and comparisons of global totals, with the reports checked locally. We give those details below.

This statement concerns the widths in the retained terms. The control of the two discarded numerical errors and the repeated application with restoration of (1) are separate from the decrease (2).

## 2. Two preliminaries

### The wire rule

Write $uv$ for a binary equality wire. On four vertices every tree metric satisfies
$$
            d(A,B)+d(C,D)\le
              \max\{d(A,C)+d(B,D),\ d(A,D)+d(B,C)\}.               \tag{3}
$$
Indeed in the subtree spanned by the four points each of the two largest pairing sums counts every pendant edge once and the central path twice. The signed templates compare $AB+CD$ to the two alternatives in (3). For a template of power $u$ an ordinary term supplies $i$ copies of $AC+BD$ and $u-i$ of $AD+BC$. This is a joint comparison using the list, with $i$ allowed to depend on the summand. A correction supplies separate vectors. Pinning, local maps, scalar powers and histogram grouping are as in AP-007.9a. In particular the sum over ordered strings of actual choices is kept in the contraction.

Communicate the ordered choices on a fixed spanning tree of the four sites. Codes for ordered sequences of retained ordinary template terms, including restriction choices and type bits, can be made to use at most $\omega u$ bits per template for any fixed $\omega>0$. Extra correction codes use at most $A_0u$ bits with $A_0$ absolute, independent of both precisions and $0<\omega\le1$. Require the same valid word at each vertex and check the histogram. Each ordering contributes once. The exponent is determined by the histogram. For each of the four sites the total new incident width including these wires is bounded by an absolute multiple of the nominal demand width at that site, even on a correction.

Consider two placements in which $C$ joins $A$ or $B$ respectively. The old tables and all their arguments move together. In the first placement the ordinary nonlocal width, excluding selectors, is at most $i+2(u-i)$, and in the second it is at most $2i+(u-i)$. Local wires are summed into the table. The two upper bounds add to $3u$ against two input widths of $u$ **in each placement**. Even if the placement of $D$ is specified elsewhere the bounds remain true. Taking the cheaper of two common placements after summing the widths over all occurrences saves at least one half of the total paired width, counted once per pair. This works only if every use of a moving position sends it to the same destination.

### Averaging over a fixed number of high coordinates

Let a high space of cardinality $b$ and a low space of cardinality $l$ form the lane space. At a step use a common coordinate change from new to old lanes of the form
$$
                      (g,z)\longmapsto (Ag,z+Jg)
$$
over $\mathbf F_2$, with $A$ invertible. Base translations remain translations. For a specified coordinate subspace of the high space of size $F$, average a function $f$ of the old lanes over its cosets in new coordinates. With $A$ uniform invertible and $J$ uniform linear, the expected squared norm of this average minus the full mean is at most $F^{-1}\|f-\bar f\|_2^2$. We use counting measure, so the coset average is repeated at each position. In the character expansion, a nonzero frequency with nonzero low part acquires a uniform high frequency. A nonzero high-only frequency becomes uniform nonzero, giving probability $(b/F-1)/(b-1)\le1/F$ of surviving. Parseval proves the assertion.

For a fixed list of specified subspaces one may take advice of $O(b\log(2bl))$ coordinate changes, with a constant allowed to depend on the list size. Sample independently. For a nonzero frequency and one subspace the probability of survival is at most $1/F$. A binomial upper tail bound and a union bound give frequencies of survival at most $2/F$ simultaneously. This also follows from $\Pr\{Z\ge2N/F\}\le(e/4)^{N/F}$ for a sum $Z$ of $N$ such independent indicators. The chosen list is shared across all graph blocks.

In particular for one specified $F$ and a family of functions, there is a common change for which
$$
       \sum_{f}\sum_{\text{cosets }C}
              \left(\sum_{a\in C} f(a)-F\bar f\right)^2
                            \le 2\sum_f \|f-\bar f\|_2^2 .          \tag{4}
$$
The old argument in $f(a)$ here and below is understood via the change. Take the family of loads for the bases and the widths on the edges, using a fixed endpoint for each edge. Nonnegativity bounds the right side by $4nM_2^2$. The other endpoint permutes the cosets by translation. Selection can use the least total on the left with fixed tie breaking, and only sums for each candidate need leave a block.

## 3. Assigning the pairs by mean width

Here is a single shrink at a current degree bound $d$. It decreases $W$ by a constant fraction up to an arbitrarily small additive multiple of $X$, and it multiplies $M_2/x$ by at most an **absolute** constant, independent of $d$. We can spend any fixed number of high coordinates depending on $d$ and the desired error. Throughout this step suppose $W\le2X$ and $M_2\le B x$ for fixed $B$. Fix a small tolerance $\eta>0$.

Color the base vertices with $d+1$ colors. For each base vertex $v$ and incidence $e$ define
$$
            p_{v,e}= L^{-1}\left\lfloor L\mu_e/\mu_v\right\rfloor
$$
for a large power of two $L$, using zero when $\mu_v=0$. The probabilities sum to at most one. Give the incidences disjoint labels of these proportions among $L$ labels and leave the rest unassigned.

Use a high coordinate group of size
$$
                             K=F\,2^{d+1}L,
$$
where $F$ is a sufficiently large fixed power of two. This $K$ is local to this proof. The factors give free coordinates, a bit per color and a label, respectively. Use (4) for the free coordinates. Separate another fixed high field as a tag $j$ and write $g$ for all remaining coordinates. At each base $v$, tag and $g$ pack the $K$ positions into one new position. More precisely this is the collection of available destinations. Each old position is thick if its own color bit is one, thin otherwise. Thick positions go to their own destination. The thin positions may move as described next. The new bases are $(v,j)$ and the new lanes are $g$, so $n'=n/K$ in this step.

On each base edge and each group, concatenate the thick to thick wires into one bundle with endpoints $A,B$ at the two thick destinations. The bundles match by translation of tag and $g$. Divide each such bundle nearly equally between its two ends, with the first bit of an odd remainder assigned deterministically. Each end uses its share as $AB$ demand, taking itself as $A$.

Fix an old thin position at $v$ with tag $j$ and lane remainder $g$. If its label chooses the incidence $e$, assign it to the bundle for $e$ at $(v,j+\phi_v,g)$, with tag offsets specified below. All its edges to thick neighbors can serve as $CD$ demands, $C$ at this position and $D$ at the thick neighbor. Thus there is at most one use of any such edge. Match that list of widths across the assigned positions to the available $AB$ share, greedily in fixed order of the $CD$ pieces. Use whole templates of power $u$, leaving residual widths unchanged. The lists only involve the fixed-size group and bounded incident slots. Unassigned and thin to thin wires also remain ordinary equality wires.

Use the same two choices for the entire graph. In the first choice each thin position goes to $(v,j+\phi_v,g)$, in the second to the opposite end of the assigned bundle if assigned, otherwise to the first destination. This moves every argument consistently, including each unpaired wire end. The offsets need only avoid base coincidences. For each $v$ let $L_v$ consist of zero and the tag translations of its incident edges. As in the [packing of slots](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor-appendix.tex#L49-L84), choose
$$
     \phi_v\notin \tau_f^{\rm tag}+L_v,\qquad
     \phi_v+\phi_w\notin\tau_f^{\rm tag}+L_v+L_w
                                   \quad(f=vw).                     \tag{5}
$$
A tag space larger than $2d((d+1)+(d+1)^2)$ suffices by greedy choice. The tag of either assigned destination lies in $j+\phi_v+L_v$. A thick neighbor's tag is $j+\tau_f^{\rm tag}$ and a thin neighbor's possible tags lie in $j+\tau_f^{\rm tag}+\phi_w+L_w$. Thus the two packed ends and the thick role $D$ have distinct bases. Any other coincidence of roles within a substitution that we use is a prescribed identification at the very same position. Unpaired wires do not introduce a connection from a base to a different lane of itself.

Use separate slots if necessary, allowing slots of width zero. All list sizes and degrees remain structurally bounded, with translations on $g$. Indeed the choice of bundle, placement and the available pairs of endpoints are independent of $g$ in the new coordinates. One can give each possible $CD$ wire a slot for its portion of the concatenated $AB$ bundle, with offsets determined by the widths. Regrouping at the two thick destinations uses those same offsets. No variable match of individual $AB$ wires to remote $CD$ endpoints needs to be specified in advance.

## 4. Width and load after a shrink

Replacing each free-coset sum in the lists by $F$ times its mean gives the following figures, per group of $K$ lanes.

* The thick bundle on edge $e$ has width $K\mu_e/4$. The two endpoint color bits are distinct, even with arbitrary translations.
* The available $CD$ width for the share at $v$ on $e$ is $K p_{v,e}\mu_v/4$. For each incident edge $f$ the tests are thin at $v$, assigned to $e$, and thick at the other end of $f$. They use the color bit at $v$, the independent label and the other color bit up to translation.
* Thus the smaller of the two ideal widths for this share is at least $K\mu_e/8-K\mu_v/(4L)$. The shares together can use $W/4-dW/(2L)$ or more.

These estimates concern sums, so translating $g$ or $j$ in assigning a share has no effect on the totals. By (4) and Cauchy–Schwarz the total absolute error in the first two figures over all groups is at most
$$
                          C\sqrt{d/F}\, n M_2 .                       \tag{6}
$$
Indeed there are at most $dn/F$ edge cosets, and every mask is constant on one free coset. A thick to thick coset is used once, as is each mixed coset. Using both endpoint conventions changes the bound by at most an absolute factor. The estimate works even when translations of the masks depend on the chosen coordinate change. The minimum loses at most the sum of the two absolute errors. Splitting into halves and using whole templates loses at most $O_d(nu)$ bits by counting the incident pieces. One may scan the pieces one at a time, consuming the smaller of the remaining share and the next piece rounded down to a multiple of $u$. This loses less than $u$ per piece plus a possible final residual.

Choose $L,F$ sufficiently large in terms of $d,B,\eta$, with $F\ge d+2$. Then for large $x$ the total paired width $P$, counted once per pair, is at least $W/4-\eta X/2$. Apply §2 and retain the cheaper placement for the entire graph, after specifying the histograms. The per-bit ordinary code rate may be arbitrarily small. Corrected multiplicities are restricted to a sufficiently small multiple of $X$. Thus including all codes the new total satisfies
$$
                             W'\le (7/8)W+\eta X .                  \tag{7}
$$
The choice of placement can use just the two global totals. Bits on remaining direct wires cost at most their original width.

For the second moment, majorize the load arriving at $(v,j,g)$ by an absolute multiple of the sum of original loads in the following classes.

1. Its thick positions and the thin positions at $(v,j+\phi_v,g)$.
2. For each incident edge $e=wv$, the thin positions at $w$ assigned to $e$ whose opposite destination is $(v,j,g)$.

This follows from the per-site code bound in §2 and division into disjoint pieces of the incident widths. A position listed as a candidate for both placements is harmless. No ordinary or corrected supply creates a new role at which the corresponding nominal demand width was absent. The constant here is independent of $d$ and of the code accuracies.

For the list sum, replacing the coset sums by their means gives at most
$$
          K\mu_v+(K/2)\sum_{e=wv}p_{w,e}\mu_w\ \le\ (3K/2)\mu_v.
$$
This has root mean square at most $(3K/2)M_2$ over the new positions. Each list uses at most $(d+2)K/F$ free cosets. The two potential destinations are considered together only to upper bound loads. The table itself is placed once. A coset of positions appears at most twice in the lists. Thus (4) bounds the sum of squared deviations of the list sums by $8(d+2)(K/F)nM_2^2$. Divide by $n/K$ and use $F\ge d+2$. There is an **absolute** $C_*>1$ with
$$
                         M_2'\le C_* K M_2.                         \tag{8}
$$
The analogous bound for $M_1'$ needs only a structural constant. Each old class selects a slice with at most a fixed number of high coordinates prescribed. Its mean is bounded by the reciprocal slice fraction times the old mean by nonnegativity. The maximum individual load and the list of contributing previous tables also grow by at most structural factors.

Repeat for a fixed number $r$ of shrinks, with $\eta$ so small that $8\eta\le(7/8)^r$. Let $n$ now denote the number of positions **after** these shrinks and set $x=X/n$ again. We have
$$
                W\le 2(7/8)^r X,\qquad
                M_2\le C_*^r B_0 x,\qquad M_1\le C_r x.            \tag{9}
$$
The last constant, degree and changes of position count may depend arbitrarily on the fixed choices. In particular we can construct the finite sequence in order, bounding the next degree by counting slots and using (8) to choose the next averaging size. Only the first two estimates of (9) will have to defeat a loss depending on $r$.

## 5. A logarithmic loss for restoring the degree

### A tree estimate

For every $p\ge2$ there is an undirected graph on $p$ vertices of degree at most $48$ in which each set of $k\le p/2$ vertices has closed neighborhood of size at least $5k/4$. Take 24 independent uniform permutations and add the undirected edges to their images. For any $k$ the failure probability is at most
$$
   \binom pk\binom p{\lfloor5k/4\rfloor}
                    \left(\frac{5k}{4p}\right)^{24k}
       \le \left((ep/k)^{9/4}(5k/(4p))^{24}\right)^k ,
$$
where $e$ here denotes the base of natural logarithms. The factor inside the last parentheses is increasing in $k/p$ and at $1/2$ is less than $1/4$. Summing gives a probability less than one. Remove loops and duplicate edges.

Give its vertices arbitrary locations in a tree, scaled so every graph edge has length at most one. A median $o$ leaves at most $p/2$ locations in each component away from it. For instance minimize the sum of distances in the finite spanned tree and inspect its one-sided slopes. Within a component take the set of vertices at distance more than $j+1$ from $o$. Its whole closed neighborhood stays in that component at distance more than $j$. By expansion, summing over components gives
$$
              \#\{i:d(i,o)>j\}\le (4/5)^j p\qquad (j\ge0).
$$
Hence for some absolute rational $C$ and rational $\sqrt{4/5}<\rho<1$,
$$
                     \sum_i(d(i,o)-a)_+^2\le C^2\rho^{2a}p
$$
for all integers $a\ge1$, by summing the geometric tail. If pairs of ports have demand widths $b_{ij}$ and $t_i$ are the total incident widths, the triangle inequality and Cauchy–Schwarz yield
$$
           \sum_{ij} b_{ij}d(i,j)
              \le a\sum_i t_i+C\rho^a\sqrt p\,\|t\|_2
              =:\mathcal B_p(b).                                  \tag{10}
$$
Count each edge once in the left sum. For general distances multiply the right side by the largest graph-edge distance. If that distance is zero, connectedness makes the estimate immediate. Thus at every spectral test the right side is supplied by **one edge of the graph**, chosen at that test. For a concentration factor $\sqrt p\,\|t\|_2/\|t\|_1$, $a$ need only grow logarithmically in the factor.

### Creating the ports

Return to (9). Write $d$ for the current degree bound. Group $D$ lanes at a time by varying $\log D$ high bits, with $D\ge d+1$ a fixed power of two. Use (4) with $F=D$ on edge widths. For every old base edge $e$ allocate
$$
                         k_e=\max(1,\lceil D\mu_e/x\rceil)
$$
channels. The counts at its two ends agree. For one group concatenate its $D$ wires in source order using the translation at the other end, and divide the result as evenly as possible among the channels. Keep one external wire per channel. No width is lost or duplicated there.

In the group at a base vertex $v$ use $D$ old positions and one port per incident channel, all distinct. These
$$
                             p_v=D+\sum_{e\ni v}k_e
$$
positions are the vertices of the graph in (10). The old position's table remains at that position. Tie each old half-wire piece to the corresponding argument at its assigned channel port. These internal demands, followed by the new external wires, reproduce the old contraction exactly. $M_1$ in (9) gives a structural upper bound on $p_v$. The number of positions $n'$ now satisfies
$$
                 n\le n'=\sum_{\rm groups}p_v
                       \le n+dn/D+2W/x\le6n .                     \tag{11}
$$
For each block separately the ratio is between one and a structural constant. The new base records include the port number. Their edges inside a group have zero displacement, and the channels use the residual translation.

Let $t$ be the vector of the incident internal demand widths over all groups. It has
$$
                 \|t\|_1=4W,\qquad
                 \|t\|_2\le C_4 C_*^r B_0 X/\sqrt n                \tag{12}
$$
for an absolute $C_4$. To see the second assertion, the old positions contribute $n M_2^2$ to the square. For an edge group write $b$ for its actual total and $b_0=D\mu_e$. Its channel widths at each end are at most
$$
                       b_0/k_e+1+|b-b_0|/k_e
                            \le x+1+|b-b_0|/k_e.
$$
Summing squares uses $O(n x^2)$ for the first two terms by (11) and $x\ge1$. The last term contributes at most an absolute multiple of $\sum(b-b_0)^2\le 2nM_2^2$ by (4). This proves (12) with no dependence on $d,D$ or the largest channel count.

Choose $a=\lceil A r\rceil$ with absolute $A$ so large that $\rho^A C_*<7/8$. By (9), (11), (12) and Cauchy–Schwarz across groups, the sum of the budgets (10) is at most
$$
            4aW+C\rho^a\sqrt{n'}\,\|t\|_2
                        \le C_5(r+B_0+1)(7/8)^r X .               \tag{13}
$$
We now fix $r$ large enough, depending only on $B_0$, that this and the external total $W$ together are below $X/8$. All choices of degrees, averaging sizes and tolerances in §4 can be made with this $r$ fixed.

### Finite integer patterns and the two errors

We give details of passing from (10) to fixed templates. In each port group use the fixed list of possible ties between old positions and ports, allowing zero widths. For a nonzero demand vector $b$ put $s=\|b\|_1$. With a large fixed integer $m$ take the vector $v=\lceil m b/s\rceil$ coordinatewise and the integer $q=\lceil\mathcal B_p(v)\rceil$. For the finitely many possible port graphs and any prescribed $\tau>0$, increasing $m$ ensures
$$
                       (s/m)q\le\mathcal B_p(b)+\tau s .
$$
Indeed the incident sum and Euclidean norm in (10) are subadditive and the rounding error per coordinate is at most one. For each such $v$ take as alternatives $q$ copies of any one edge of the graph. Equation (10) supplies the required test against the maximum. All choices form a fixed finite set. No intrinsic bound on the number of these alternatives is needed.

At template power $u$ use $\lceil s/(mu)\rceil$ copies of the template and pin all excess demand bits to zero at the two ends of their wires. For $s=0$ use none. The ordinary supply width in the group is at most $\mathcal B_p(b)+\tau s+u q$, by the triangle inequality for the sum of widths. Communicate the selector words along a fixed spanning tree of the port graph, checking their histograms. This costs an arbitrarily small fixed rate on ordinary terms and a structural multiple of the corrected multiplicity on the two correction types. The scalar is accounted for once. Group counts, powers and tables are fixed before $x$ grows, so the total rounding cost $O(n)$ with these fixed constants is $o(X)$. Taking $\tau$, the selector rates and the correction allowances sufficiently small proves $W'\le X/4$ by (13).

The resulting degree is at most $49$ since there is at most one external wire per port and all repeated wires on a graph edge can be concatenated. Take any $d_0\ge49$ fixed. Even before the correction cap, individual widths are bounded by a structural multiple of the sum of the old widths in their contributing lists plus a fixed padding allowance. The latter can depend on the template powers. This follows by the bound on $u\lceil s/(mu)\rceil$ and the structural correction code rate. Lists and multiplicity of use are bounded since the number of operations, the port sizes and the consumed coordinates are fixed. Cauchy–Schwarz on the lists gives the bound on $M'_2$ in (2), and the fixed slice fraction gives the bound on $M'_1$. Here we take $x$ large compared to the padding allowance. In the successive averaging steps we always require enough remaining high coordinates, a fixed number in total. This also proves the intermediate width, table and maximum load assertions.

## 6. Which information is used

The discrete tests in the proof involve means, fixed-precision rational numbers, fixed sizes, and integer ceilings, including those computed by squaring in (10). The high coordinate changes are chosen from finite advice by sums of the statistics (4). A block computes the means on its bases, the colors, the label assignments, the offsets in (5), and the port counts. Global decisions consist of choosing a coordinate change, comparing costs of the two placements, checking the numerical budgets and adding scalar exponents. A fixed number of totals per candidate per block suffices in addition to the base reports within each block. A choice has deterministic tie breaking. Incorrect reports have to be rejected in the task verification.

In particular the widths inside a lane do not decide where any old table goes. They can decide offsets inside a group and the lengths of its wires. A group has a fixed order of contributors, so these offsets and histograms can be stored in its local table description. A sum of local products of signs is an integer. When an integer table must again be ternary, expand by its signed binary digits, taking one digit level per table in each summand and extracting the corresponding scalar. The bit lengths are bounded by counting hidden indices in the fixed lists. This operation preserves the equality of the expansion.

**Conclusion.** The reduction (2) uses the four-point comparison and one reconnection bound (10). It only uses a finite number of arithmetic templates at any fixed accuracy. In particular there is no assumption of a uniform threshold on the template power as precision tends to infinity. The first-moment estimate is per admitted term. It would be insufficient to show it just for a random selection of terms. This is a paper proof of the width reduction, with the size and arithmetic checks for a repeated contraction treated separately.


**Audit and scope.** Independent exact controls checked 637,440 placement bounds from unequal replicated graphs, 9,600 tail and weighted budgets, 3,588 rounded port patterns and 58,686 endpoint assignments. The two channel endpoints must share the source-coordinate ordering, and normalized demand coordinates must round up before padding. The reduction restores a degree bound and a structural load bound after one fixed procedure. It does not show the same load constant survives arbitrarily many repetitions, control the discarded numerical errors through a whole iteration, or establish the task and advice bounds of the compressor retained in AP-007.9c.
