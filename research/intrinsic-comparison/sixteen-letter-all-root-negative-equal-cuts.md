# Equal negative cutoffs at every root, and the limit of common blocks

The [designated-triangle comparison](sixteen-letter-common-coordinate-conditional-comparison.md) makes the first coordinates and the conditional-output ranks identical on that triangle. It cannot simply impose this equality on all neighboring edges while retaining the disjoint edge products. A site-symmetric construction instead chooses one triangle and its opposite star at random.

## Every negative equal-cut comparison

Choose the distinguished site \(J\) uniformly among the four sites. Give the triangle on the other three sites one private pair of ranks and the star at \(J\) an independent pair. For each nonquarter edge use the [conditional output rule](sixteen-letter-common-coordinate-conditional-comparison.md) with its assigned pair. Each one-edge table is unchanged. For the rooted transports, carry the distinguished site by the private address permutation and keep the two private pairs relative to that address. The output lookup then uses the actual transported sign and ranks, not a pure target reset. Disjoint edges lie in different blocks for every \(J\); their conditional tuple law is the same product for every \(J\), hence the product also holds without conditioning on \(J\).

Fix adjacent edges \(ab,ac\) on the negative sign slice for the three sites. They share their private pair exactly when \(J=a\) or when \(J\) is the fourth site. If \(p\) denotes their common marginal upper probability at cutoff \(d\), their auxiliary intersection is \((p+p^2)/2\): the outputs are identical in the common block and independent in different blocks.

For the literal scores put \(f(a,b)=1_{\{a+b>\sqrt2d\}}\) and \(g(a)=\mathbb E[f(a,b)\mid a]\) under the independent negative site laws. The literal intersection is \(p^2+\operatorname{Var}(g(a))\). The functions \(g(a)-p\) and \(g(b)-p\) are the two orthogonal one-site projections of \(f-p\); they have identical variances by symmetry. Thus \(2\operatorname{Var}(g(a))\le p(1-p)\). This proves the claimed upper intersection comparison for every root and every equal negative-cell cutoff, on the exact finite stages as well as in the limit. The result is a two-edge score comparison; different blocks do not share the same first coordinate.

An [independent equal-cut comparison for two mixed edges](sixteen-letter-all-root-mixed-equal-cuts.md) treats the same site-symmetric blocks at every native threshold and on sufficiently fine physical stages; it requires a different argument because the shared and leaf sign laws are not identical.

## A native unequal-cut obstruction for this class of partitions

Take Gaussian literal scores, \(Y_{ab}=(a+b)/\sqrt2\), with \(a,b,c<0\), and use cutoffs \(d=-2\), \(e=-1/10\). Write \(p=1-\delta=\Pr(Y_{ab}>d)\) and \(q=\Pr(Y_{ac}>e)<p\). If the two edges share a private pair with probability \(\theta\), the auxiliary intersection is \(q[p+\theta(1-p)]\). For \(\theta\le1/2\) it is at most \(q(1-\delta/2)\).

In the literal law \(Y_{ac}>e\) implies \(a>\sqrt2e\). Independently of this condition the negative variable \(b\) has its usual conditional negative law, so
\[
 \Pr(Y_{ab}\le d\mid Y_{ac}>e)\le 2\Phi\bigl(\sqrt2(d-e)\bigr)<.009 .
\]
The usual Gaussian tail bounds give the last inequality. But \(\delta/2=2\Phi(-2)(1-\Phi(-2))>\Phi(-2)>.02\); the identity follows by integrating the negative sign-cell Gaussian density. The literal overlap is strictly larger than the auxiliary overlap. Since these fixed Gaussian cut boundaries have zero probability, the strict discrepancy also occurs on sufficiently fine physical grids.

More generally, suppose a private random partition of the six edges is independent of literal fine levels, each block is pairwise intersecting, and the output ranks are common within blocks and independent between blocks. Each block contains at most three edges (a triangle, or edges incident to one vertex). The partition places at most six of the twelve adjacent edge pairs within common blocks. Thus some pair has \(\theta\le1/2\), and the same cut excludes simultaneous unequal comparisons in this entire partition class. This does not exclude other correlated edge assignments.

## An independent restriction on equal first-coordinate flags

On the all-negative four-site cell, at a cut of common marginal probability \(p\), disjoint edges \(ab,cd\) have independent cut events and symmetric-difference probability \(2p(1-p)\). The path \(ab,ac,cd\) shows by the triangle inequality that at least one of its two adjacent pairs has symmetric-difference probability at least \(p(1-p)\). In particular all adjacent first-coordinate flags cannot be identified, even asymptotically at a median cut, while retaining the disjoint products. This does not obstruct compatible distinct flags.

The site-symmetric construction and unequal-cut test are due to the marked-index construction worker, with independent verification of the carries, the product law, the projection bound, and the partition count by its paired worker.
