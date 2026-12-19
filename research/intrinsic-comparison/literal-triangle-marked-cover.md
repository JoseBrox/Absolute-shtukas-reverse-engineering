# The least marked cover of the literal matching triangle

Use the [actual three labelled matching charts](three-matching-labelled-triangle.md)
on one selected arithmetic lane. The arrows below are the existing
site permutations transporting the full coefficient tuple and the
named read and reciprocal frames. The overlap condition concerns
their literal two-word sets. No new equality of real scores or
commutation of stationary projections is asserted.

## Two sheets, with the arrows chosen

Use the pointwise overlap-preserving site moves $(12),(23),(13)$
on $M\to N\to K\to M$, reading a route left to right. One lap
returns by $(23)$, not by the identity. Repeat the same route.
The site-image sequences are
$$
 0123,\ 0213,\ 0312,\ 0132,\ 0231,\ 0321,\ 0123 .
$$
Thus the full tuples return, not just the unlabelled lattice.
On the old ordered middle words, a shared pair occupies diagonals
at depth $U^5$ or off-diagonals at depth $U^4$. Transport on the
chosen edges preserves the literal pair, its old position type
and its reciprocal reads in the transported basis. The six edge
powers are $4,5,4,5,4,5$. Matching transported tags therefore
retain the original integral evaluation; signs cancel under
the contragredient transport. Adjacent edges within a chart
use different word pairs, so this is not composition of a
single scalar evaluation along the loop.

Every overlap-preserving triangle has odd return, as shown
in CP-366, so a one-sheet full marked return is impossible.
Equivalently each chart has one short and one long incidence;
the resolved edge powers alternate and cannot close around
an odd cycle. The six-step route proves that two sheets are
sufficient *for a choice* of allowed edges. This is a minimum
in the marked triangle comparison, not a simultaneous atlas
with all old real grades.

## Fixed edge labels can require four sheets

The pointwise choices on the three edges are respectively
$\{(12),(03)\}$, $\{(23),(01)\}$ and $\{(13),(02)\}$.
Relative to the chosen route above, changing an odd number
of these choices gives a return of order four; changing an
even number gives order two. Indeed the four possible odd
returns in the matching stabilizer each occur twice among
the eight choices, and by direct composition the square is
$(01)(23)$ exactly at odd toggle parity, otherwise identity.
The same four odd returns occur sixteen times each among the
64 setwise choices.

For instance the fixed pointwise route $(12),(23),(02)$ has
order four. Two repetitions reverse the ordered words in the
original chart, move the tuple $(3,0,3,0)$ to $(0,3,0,3)$,
and exchange its labelled rows. The unlabelled arithmetic
lattice is nevertheless unchanged by that simultaneous reversal:
in the original source variables one may take
$$
 \alpha'=-\alpha+U^3\beta,\qquad \beta'=\beta,\qquad
 \gamma'=-\gamma-U^2\beta .
$$
The variable change is invertible over the original order.
This is a full-mark failure invisible to a lattice-only test.
If the second lap may choose different admissible arrows,
one can use the inverse return and close in two laps; that is
not the double cover of a diagram with those original arrows
held fixed.

If every legal pointwise arrow is retained, the four odd
first-lap returns and their even products give all eight
elements of the matching stabilizer. They act faithfully on
the actual ordered word rows (the four site columns are
distinct). Thus the least reachable full-mark state graph has
eight states over each matching. It is an eight-sheet cover
of the *edge-labelled transportation multigraph*, not of the
bare triangle with one arrow per edge.

## Forgetting the sheets has a cost

On a physical shared pair, forgetting its two labels identifies
the $U^4$ and $U^5$ projected lines. Evaluating the short line
with the old reciprocal $U^{-5}$ of the long one forces
$U^{-1}T$, exactly one layer over 2 and 3. This is the least
aggregate target for the old projected evaluations in this
folding, not a cost on matching tags in the cover. Nor is it
the larger cost of simultaneously insisting on all old true
cuts on a stationary parity hull.

The [exact permutation and marked-edge checker](../../computations/check_literal_triangle_cover.py)
verifies the six-step route, all fixed pointwise and setwise
returns, the 24 ordered states and the typed edge positions.
