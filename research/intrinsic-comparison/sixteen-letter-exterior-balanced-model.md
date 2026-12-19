# An integral exterior-algebra model for the balanced zero cuts

**Proved on the original sixteen words, simultaneously for all fifteen nonzero binary linear observations.** The model realizes the required upper zero cuts for independent sets and triangles. For each triangle it also realizes the refined comparisons with one common discrete quotient and **both** independent spectator bits, on the same integral lattice. This repairs the two-spectator failure of the [earlier integral model](../astra63/B-007-G-009-balanced-spectator-restriction.md). It is not a construction of the full signed or Gaussian flag systems, and it does not yet solve the sixteen-letter comparison.

## Fifteen edges and their exterior ideals

Identify the physical alphabet with $\Omega=\mathbb F_2^4$ and label its fifteen nonconstant linear observations by the nonzero elements of the dual space. Choose coordinates on the dual space and the six points
$$
S=\{0,e_1,e_2,e_3,e_4,e_1+e_2+e_3+e_4\}.
$$
Their fifteen unordered differences are distinct: they give the four vectors of weight one, the six of weight two, the four of weight three and the vector of weight four. Label each edge of the complete graph on $S$ by its actual linear form.

Let $L=\{z\in\mathbb Z^S:\sum z=0\}$ be the integral rank-five root lattice. For an oriented edge let $v_e$ be the difference of the corresponding coordinate basis vectors. On the rank-32 lattice $\Lambda^\bullet L$ give observation $e$ the upper cut
$$
A_e=v_e\wedge\Lambda^\bullet L .
$$
Changing orientation does not change the cut. For a graph forest the edge vectors extend to an integral basis of $L$: extend the forest to a spanning tree and use the tree paths to express all differences from a fixed vertex. In this basis the exterior ideals of the forest edges are just coordinate occupancy cuts, and the basis changes and direct summands are integral.

A binary-independent set of form labels is a forest because every graph cycle gives a binary relation. A binary triangle (three distinct forms summing to zero) comprises graph edges that are either an actual triangle or a matching of three disjoint edges. Indeed, odd-incidence vertices in their graph must sum to zero. There is no zero sum of two or four distinct vertices of $S$, because the differences are distinct. If there are no odd-incidence vertices the three edges form a triangle; if there are six they form a matching. Exactly 20 of the 35 binary triangles are graph triangles.

For a graphic triangle take its primitive rank-two edge span $W$. Its own exterior algebra has an empty coordinate in degree zero, the three marked lines of a rank-two plane in degree one, and a fully marked coordinate in degree two. The three lines are two primitive axes and their primitive sum or difference. In particular any pair splits integrally on the plane. For a binary triangle that is a matching its three marks are instead independent occupancy cuts.

## A single carrier with the physical label action

Average exterior blocks over all invertible binary linear relabelings $g$ of the form labels, with total normalized weight $7/12$. In block $g$, the observation $\ell$ is the edge with label $g^{-1}\ell$. A relabeling $h$ sends block $g$ to $hg$, with the identity map on the root lattice and its exterior algebra. This gives composing integral maps carrying the named observations.

The remaining weight $5/12$ uses rank-32 coordinate blocks with basis $(\omega,c)\in\Omega\times\mathbb F_2$ and mark $\ell(\omega)+c=1$. For any independent set of forms the occupancy patterns are uniform, and for a binary triangle the extra common bit $c$ supplies the missing bit of its three signs. Its pattern is therefore uniform as well, jointly with either or both independent spectators. The physical change of words acts dually on $\omega$ and fixes $c$, so the marks transport as named observations. These group maps need not be a single permutation of a previously chosen coordinate basis of physical word cells for every description at once.

One may take one block for each of the 20,160 binary linear relabelings and 14,400 coordinate blocks, and use common free repetitions for refinements. For any chosen four independent forms both parts have all sixteen occupation patterns with equal mass, so the four upper zero cuts identify integrally with the literal four-bit masks after padding. This is a fixed zero-cut identification, not an identification of their entire score filtrations.

A given binary triangle is graphic on normalized mass
$$
\frac7{12}\frac{20}{35}=\frac13.
$$
It is independent occupancy on the other $2/3$. The triple therefore has empty and full coordinate mass $1/6$ each, mass $1/12$ for each singleton or double pattern, and a three-line plane of total rank mass $1/6$. The triangle sum is $5/6$, its intersection $1/6$, and its distributivity defect $1/12$. A binary-independent triple, including each physical star, has sum $7/8$, intersection $1/8$ and no defect. These statements hold on this same carrier, over the rationals and after reduction at every prime.

## Both spectators and the refined discrete quotient

Choose a triangle $T$ of actual forms and either or both spectators whose forms extend its binary two-dimensional span independently. If $T$ is graphic in a block, two of its edges and the spectators form a forest, so an integral basis splits $L$ into the triangle plane, the spectator lines and remaining directions. If $T$ is nongraphic, the entire set of its three edges and the spectator edges is a forest: a cycle would give a binary relation among these labels, and their only relation is the original triangle, which consists of disjoint edges. Thus the spectator exterior occupancy factors split off in **every** block. The coordinate blocks give the same spectator independence by their explicit basis patterns. Consequently each of the four simultaneous spectator cells has one quarter of the same integral triangle diagram, not just the same sum rank. The modularity defect becomes $1/24$ after either spectator alone and $1/48$ after both. This is the restriction the prior model failed.

For completeness the **named** discrete quotient for each triangle also has a compatible flag at any rational quantile grid. It marks the physical join of two of the three parity partitions. At zero cuts of the three parities, the required conditional type from the [prior comparison](../astra63/B-007-G-009-balanced-spectator-restriction.md#2-carry-one-genuine-common-discrete-quotient-at-more-than-two-levels) is as follows. “Single” and “double” are the density of each such pattern; a plane of density $\tau$ has rank density $2\tau$.

| Quantile $v$ | Empty | Single | Double | Full | $\tau$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $0\le v\le1/3$ | $1-3v$ | $v$ | 0 | 0 | 0 |
| $1/3\le v\le1/2$ | 0 | $1-2v$ | 0 | 0 | $3v-1$ |
| $1/2\le v\le2/3$ | 0 | 0 | $2v-1$ | 0 | $2-3v$ |
| $2/3\le v\le1$ | 0 | 0 | $1-v$ | $3v-2$ | 0 |

In the graphic part, assign degree zero and two half the empty and full densities and assign the degree-one plane the full plane density. The three quantile supports are ordered. The resulting upper steps are the canonical integral ideals
$$
F^j(W)=(\Lambda^j W)\wedge\Lambda^\bullet L .
$$
They do not require a fixed complementary lattice.

In the independent part use the remaining half empty/full densities and all the single/double densities. Their normalized probability densities, in occupation sizes 0 and 1, are respectively $6(1-3v)$ on $[0,1/3]$, and $12v$ then $12(1-2v)$ on the first two intervals. The size-0 cumulative distribution dominates the size-1 distribution: up to $1/3$ their difference is $6v-15v^2$, and thereafter the first distribution is already full. The size-2 and size-3 comparison follows by reflection, and the size-1 support precedes the size-2 support. Use the same replica quantile for all four sizes, assigning levels by these ordered inverse distribution functions. Then on each replica the upper step is an upper occupancy filtration, defined by sums of intersections of the named ideals. It does not depend on a chosen basis complement. This ordering is necessary; assigning degree bins independently would not prove it.

On a fixed rational grid the bin probabilities are rational. Clear their denominators using **one common replica index** for both types and all triangles. Refining the grid subdivides the earlier replica intervals, so the earlier steps are preserved under common padding. Relabelings carry each named triangle and its primitive span or occupancy filtration to the corresponding one, and preserve the replica index. For that triangle the discrete-quotient steps and the displayed cuts depend only on the triangle factors in any integral forest completion; the spectator factors remain independent at all selected levels. This proves the claimed simultaneous two-spectator comparisons and the common discrete refinements for each triangle, with the same integral diagrams after specialization. Unscaled tested sums and intersections on the local plane use unit minors. A fixed scalar matrix on the corresponding rows has the same integral restricted maps in all spectator cells, which is stronger than numerical equality of ranks.

## A remaining product test: two complementary triangles

The failure extends beyond this model. A [six-cycle obstruction](sixteen-letter-complementary-triangle-obstruction.md) rules out exterior algebras of arbitrary partial quotients of the six-vertex edge lattice by graph cycle relations, with inactive cuts and arbitrary coordinate decorations. The proof tests distributivity of a mixed sum and intersection, not just the rank of the sum of all six cuts.

This construction does not yet satisfy the original four-by-four product when **both** independent factors each carry a triangle. Two complementary binary two-planes have disjoint triples of nonzero labels. Among the 280 unordered complementary pairs, 100 are both graphic, 120 have one graphic triangle, and 60 are two matchings. Indeed a graphic triangle has ten complementary graphic triangles (at most one common vertex) and six complementary matchings. If both are graphic their combined edge span has rank four. If just one is graphic the matching attaches all three remaining vertices and the rank is five. Two disjoint perfect matchings form a six-cycle and again have edge rank five. The normalized codimension of the sum of exterior ideals spanning $r$ directions is $2^{-r}$. On the coordinate component, the six signs of a complementary pair are not independent in the rank-32 realization above: for each triangle their sign parity is the common bit $c$. The all-lower probability is $1/32$ (only the choice $c=0$ and all four linear coordinates zero). Thus in this particular rank-32 version the mixed zero-cut sum has codimension
$
\frac7{12}\left(\frac{5/14}{16}+\frac{9/14}{32}\right)+\frac5{12}\frac1{32}
=\frac{29}{768},
$
whereas the product of the original triangle codimensions is $1/36$. One can instead use independent coordinate signs on all fifteen labels, which gives the same single-triangle and spectator theorem and makes the last probability $1/64$. Even that gives codimension $1/32$, a discrepancy of $1/288$ from the required $1/36$.

No reweighting of the **coordinate sign part alone** repairs this second version while retaining its successful single-triangle and spectator laws and the fixed exterior part. Every proper subset of the six marks sits in one triangle with at most two independent spectators. Thus its coordinate marginals would still have to be uniform, by recovering cell probabilities from the subset sum ranks. The required probability of the all-lower cell on the six marks would be
$
\frac{1/36-19/768}{5/12}=\frac7{960}.
$
With every proper marginal uniform, the expectation of the product of these six signs would be $64(7/960)-1=-8/15$. Take three pairwise complementary planes, for example the two axes and the diagonal in a binary two-plane times itself. The three six-sign products for the three pairs multiply identically to $+1$, so their sum is at least $-1$. Three expectations of $-8/15$ contradict this. This only rules out altering the coordinate remainder of the particular mixture, not other integral constructions.

## What this does not prove

All fifteen upper zero cuts and all these named discrete flags coexist, but the theorem compares **one triangle quotient at a time** with its parity cuts and independent spectators. It does not prescribe joint laws of different discrete quotients, derive them as sums of full continuous bit-score lists, identify reset signed complements under a physical rechart, or prove the original nonzero-threshold, unbalanced, real-degree or Witt comparisons. For instance, take the negative complements supplied by an adapted exterior tree for two literal upper bit cuts. In the graphic triangle's exterior plane, projecting its parity line onto the first upper bit along that complement has one unit of leakage per four coordinates. There is no leakage in the corresponding coordinate splits of the other blocks. The combined normalized rank is $1/12$, not the original signed comparison's $1/4$. Thus these convenient complements cannot be declared the full carried signed architecture. A genuine signed operation must transport its actual complementary partition. The construction advances the first foundational comparison on the original labels without lowering its requirements.

The [exact replay](../../computations/check_sixteen_letter_exterior_atlas.js) verifies the difference set, the 20 graphic and 15 matching triangles, every binary basis, both-spectator forest completions, and the rational type table. The integral basis and quotient arguments, not numerical rank simulation, give the fixed-prime statements. The exterior-algebra construction and independent checks were developed by the Ultra team. The rank-four exterior model on the five-vertex graph independently recovers the corresponding ten-observation case; the six-vertex model above provides all fifteen observations and the full binary-linear label action. We count the shared exterior comparison as one result. No Lean verification is asserted.
