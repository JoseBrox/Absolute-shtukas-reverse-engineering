# The first joint obstruction for two upper-window physical words

Use the [actual CP399 upper common grade](multi-grade-selective-window.md) and the [CP400 one-word upper record](source-deleted-aggregate-clocks.md). Observe the union of two distinct two-positive conjunctions, and keep no singleton source sums. The two words may share one endpoint site (incident) or use four different sites (complementary). Each upper-stage constraint stays in a physical source sector, with all six ordered tags left in place until the physical sums are taken.

## Exact products and minimum records at small arity

For at most three actual stages the joint projection of the true intersection is the Cartesian product of its two single-word projections. This holds over every commutative coefficient ring. For complementary words it holds at **every arity**: their endpoint source sectors are disjoint, and the original upper pinning constraints do not couple source sectors. For incident words, a fully unpinned observed port makes its word sum free without affecting the other. If both words have every port pinned, a three-stage list necessarily forces at least one of the two words to zero:

* A stage that hits four of the eight observed ports must be an internal low-fill cut on one of the two words. It ties the central high port on that word, zeros its leaf low port, and suppresses both ports of the uncarried other leaf on the second word.
* Without such a cut, reaching all eight would require at least two three-port stages. Such a three-port stage is a crossed central graph with foreign suppression and cannot pin a leaf port. The remaining stage cannot supply all four leaf ports.
* With exactly one four-port cut, the missing high port on its native leaf must be filled by a stage that does not constrain the central ports of the second word. The remaining stage must suppress both those central ports, making that second sum zero. With two distinct four-port cuts, exactly the two central low ports remain to be filled; one stage reaching both uses a native tie and foreign suppression, again making a sum zero. Repeating the same four-port pattern does not help, and three four-port cuts still do not supply a central low port.

Thus the product statement follows from the actual forms. Independently, the exact checker sums the admissible unit columns of the original pinning graph before testing the integral image. An integral equality of generated lattices gives the corresponding equality over any coefficient ring because both sides are given by the same mutually expressing integer columns. This is not a rank-only test.

For any shared linear record factoring the two-word observation, exactness for both outputs forces each single-word kernel criterion. Conversely the two criteria suffice through three stages by the just-proved product rule. The sharp ranks for at most one, two, three and four stages are therefore **2, 4, 16, 21** for incident words and **2, 4, 20, 28** for complementary words. At arity three, the two incident ten-coordinate records overlap in just the central source and its three high ports. At arity four and beyond, take all seven aggregates per endpoint source of the union, with shared center counted once; their sufficiency does not assume product output. All required independent sums have primitive free sections, so this also rules out smaller free records obtained by arbitrary tag mixing.

## First coupling at four; full-rank parity already at five

For incident words $01,02$, use the internal cuts on quarters $01,02$, each with the common center $0$ plus, its partner minus and carry $3$. They tie the two high ports of origin $0$ to its source, and suppress both visible ports at the opposite origins $1,2$. Add the two actual crossed cuts setting the respective central low ports to zero. The exact joint image is $(x_0,x_0)$ although each marginal is the entire ring. Thus arity four is the first possible failure. The exact signature enumeration finds 25 coupled arity-four lists up to endpoint signatures and stage order, all rank one over the rationals, with generators $(1,1),(1,2),(2,1),(2,2)$.

Here is an actual full-rank parity case at arity five. In the table $M$ is the matching, $E$ the quarter, signs are in increasing site order, and $k$ is the carried site.

| $M$ | $E$ | signs | $k$ |
|---|---|---|---|
| $01\mid23$ | $01$ | $-,+$ | 2 |
| $01\mid23$ | $01$ | $+,-$ | 2 |
| $02\mid13$ | $01$ | $-,+$ | 3 |
| $02\mid13$ | $02$ | $-,+$ | 3 |
| $02\mid13$ | $23$ | $+,+$ | 1 |

Both high ports at origin $0$ equal $x_0$ and its two low ports vanish; the origin-$1$ ports of $01$ vanish and both origin-$2$ ports of $02$ equal $x_2$. The remaining constraints allow $x_0,x_2$ independently. Hence the image is $(x_0,x_0+2x_2)$, equivalently $Y_{02}-Y_{01}\in2R$; the Smith profile over the integers is $(1,2)$. In particular both word marginals are free separately, but a pair of different parities is not an actual joint read. This is the first full-rank coupled arity by the exact arity-four table. There is no odd-prime torsion for two upper-window words in this scope: when no observed port is free, the surviving columns for two incident words are $(a,c),(b,0),(0,d)$ with entries in $\{0,1,2\}$, whose nonzero maximal minors divide four or are powers of two. When at least one observed port is free, eliminate its unit column first. In fact the exhaustive search through five stages finds four full-rank coupled signature sets, all of index two. The cover search is complete: whenever an observed port has not been pinned, branch on every signature pinning that port; after all eight are pinned, branch on any remaining signature up to the cap. A free port would make the two-word image a product, so no coupled case is omitted by this search.

The upper bound four is attained at **six** actual stages. One such list in the same notation is
$$(01\mid23,01,-+,2),\ (01\mid23,02,-+,3),\ (01\mid23,03,+-,1),\
 (01\mid23,13,++,2),\ (02\mid13,02,+-,1),\ (02\mid13,23,-+,1).$$
The exact image is $(x_0+2x_1,2x_0)$, equivalently $Y_{02}-2Y_{01}\in4R$. To see sufficiency, write the latter difference as $4t$ and choose $x_1=-t$, $x_0=Y_{01}+2t$. The two marginal images are $R,2R$. Modulo four the point $(0,2)$ satisfies both marginal tests and the joint reduction modulo two, but fails the joint test at depth two. This realizes the maximal dyadic torsion of these two-word projections, not a bound for three or more words.

[Exact controls](../../computations/check_upper_two_word_joint_record.py).
