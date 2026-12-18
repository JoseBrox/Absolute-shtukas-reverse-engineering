# The same finite phase family: eight by four levels, exact refinement bands, and interior dual bounds

This strengthens the [exact coarse two-level calibration](finite-crossed-two-threshold-calibration.md) on its **same** literal bit-cell scaffold and on the same phase family (equal copies of shifts $2$ and $4$). The new positive refinement is exact for deliberately refined coarse scores, not a claim of matched joint laws on the full native Gaussian axes.

## 1. An exact eight-by-four table, retaining the old levels

Keep the original hidden sixteen-level values, two physical bit levels, free parity graph and three-class ordinary scalar values. On the reused private coordinate keep the same commuting shift on the positive contrast in both target edges; take the same two whole copies, phase $2$ and phase $4$, with equal multiplicity. The thresholds now are
$$
\begin{split}
 X:&\quad -2.915,-2.619,-2.431,-2.322,-.465,-.268,1.215,1.275,\\
 Y:&\quad -3,-.25,.75,3 .
\end{split}
$$
Every old threshold still occurs literally. The exact common normalized intersection rank table, in units of $1/1024$, is
$$
\begin{pmatrix}
1&8&8&8\\
2&16&16&16\\
3&24&24&24\\
4&32&32&32\\
16&272&344&392\\
16&306&397&456\\
16&468&653&813\\
16&468&654&820
\end{pmatrix}.
$$
All listed thresholds represent genuine rank levels of their individual flags; in particular the new lowest and highest $Y$ cuts are nonempty proper cuts (they omit the other score classes). Those two exterior $Y$ levels happen not to introduce a new phase constraint; the original two middle $Y$ levels are phase sensitive. The [exact rational checker](../../computations/check_crossed_richer_grid.py) certifies every entry with the same rational enclosure of $p$ as the original calibration. Its test against all 95 nontrivial $X$ cut classes shows these are **all eight** compatible classes for the two old $Y$ levels with this fixed phase mixture; boundary cuts 0/full are not counted. Also the old data require the equal mixture among shifts $2$ and $4$, because their nonzero differences have equal magnitudes and opposite signs. The checker exhausts thresholds by ordering the distinct affine score labels at both ends of the certified $p$ interval and testing their separating midpoints, without floating inequality decisions.

Both complementary crossed comparisons retain the same actual $U$ register (the same $H$ label is used in every occurrence) and share this table by exchanging the active/inactive edge roles. All pair sums in each of the two chains are primitive by the original local graph test, so the equal table determines the normalized arithmetic of any fixed declared two-flag scalar-array expression on these levels, at every prime and depth, with its summed Smith charge.

## 2. Arbitrarily rich exactly compatible bands without changing phases

The last two selected $X$ cut classes are consecutive and straddle just one literal score atom $x_*=2p+.461$; the middle two $Y$ classes straddle just the atom $y_*=.5$. The previous table gives the desired pair of marginal cut ranks and all four rectangle corners. Its inclusion--exclusion mass at $(x_*,y_*)$ is exactly $1/1024$, so this rectangle is not a vacuous flat region.

Give $X$ and $Y$ separate extra independent scalar jitter coordinates of amplitude $\epsilon=1/1000$ with dyadic ranks in $[-1,1]$, tensoring the old phases with identity on these coordinates. Use the same $X$ coordinate for both occurrences of the source and the same $Y$ coordinate for both targets in the comparison. These are **unshared** mixed observations: no originally shared physical bit or bit-product mask is perturbed. The two added coordinates are part of the chosen ordinary coarse scalar presentations, and all chart comparisons before and after conjugation remain exact. No other score atom lies within the band (this follows from the score list and the certified $p$ interval). Conditional on the jitter coordinates, a threshold within $[x_*-\epsilon,x_*+\epsilon]$ selects exactly one of the old before/after-$x_*$ cuts, and similarly on the other axis. The normalized intersection is exactly the weighted average of the four old common corner entries. Hence **every** pair of new threshold choices in this rectangle matches, with arbitrarily many actual different levels when the jitter multiplicity grows. All pair sums remain primitive block by block; equal two-flag arithmetic follows as before. The same construction applies to unions of bands between the consecutive matched $X$ classes in the table, provided the jitter is chosen smaller than their separation from other score atoms.

Choose midpoint realizations of successive equal dyadic subdivisions of the jitter intervals. A threshold at an earlier bin boundary cuts literally the union of the same bins on a finer subdivision. Thus this is one compatible refining family, with the same two old hidden shifts and same physical masks at every stage. It is refinement of engineered coarse scores, not of the native Gaussian conditional law. The earlier out-of-band dual obstruction is not bypassed: for $X=-.465$ and $Y=-2,-1,2$ the chosen jitter amplitude changes none of the literal cut decisions on this coarse scaffold.

## 3. Exact interior dual obstructions, even with much freer phases

Fix $X=-.465$ and take one of the other interior $Y$ rank classes, represented by $Y=-2,-1,2$. No substitution of other cyclic shifts, arbitrary hidden permutations, or even arbitrary integral invertible hidden maps fixing the literal contrast cells and every exterior scalar tuple can attain equality at one of these levels, on this coarse scaffold with the stated parity flags. Such maps may depend on the exterior bit pair and the private $C$ scalar, and may differ between the two comparisons.

Here is the exact finite upper-bound certificate. In an exterior block fix the other bit pair and $z$. In each $S$ fibre, let $d_-,d_+$ be the sizes of the hidden input cuts in the two contrast cells (there is just one cut size for $S=\pm2$). For $S=0$, if $Y$ selects the parity graph half, the image of that half after any contrast-preserving gauge is the graph of an invertible hidden linear map. Thus its intersection with the two input cuts is at most $\min(d_-,d_+)$ and at least $\max(0,d_-+d_+-16)$. These inequalities hold over every field and regardless of hidden gauge. If $Y$ selects the entire fibre or none, the reading is fixed. The $S=\pm2$ coordinate half cases are also fixed because a hidden map acts identically on their parity coordinate half. The two graph bounds are exactly the Fr\'echet bounds (or the local assignment linear-dual certificate). Sum the upper bounds independently for the low side and the lower bounds independently for the high side. In twice the old unnormalized units the resulting $(\mathrm{low}\le,\mathrm{high}\ge)$ pairs are
$$
                         (70,75),\qquad(166,177),\qquad(380,386).
$$
These are certified by direct summation in the checker. They give strict negative differences $-5,-11,-6$ at all three interior levels, and survive arbitrary mixtures. Hence at the retained $X=-.465$ the displayed 4-level $Y$ list already contains **all possible nontrivial $Y$ cut classes** on this scaffold under the specified class of gauges. This is stronger than infeasibility of an exact calibration using the old two cyclic shifts.

An extreme additional check is $X=-3,Y=-2$. Here $X$ selects the two inside bit values $-1$, its one outside extra bit $-1$, and the lowest $H$ label. On the low side only $S=-2$ occurs, and the four exterior conditions give $Y$ masses $1,1/2,1/2,0$ for total $2$. On the high side the $S=-2$ contribution is $3/2$ and its possible $S=0$ input occupies only one contrast cell, so the parity graph intersects it trivially. The difference is exactly $1/1024$ after the original normalization. This single cut alone rules out full coarse-law equality in this phase class. Neither finite obstruction is a lower bound on a sequence with changing fitted Gaussian meshes or with genuinely non-contrast-local operators.
