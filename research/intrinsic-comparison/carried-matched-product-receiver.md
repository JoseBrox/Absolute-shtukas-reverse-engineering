# Carrying matched quadratic completions through the named arrow

Use the [actual CP402 arrow and its pointwise moves](typed-three-way-transport-cycle.md)
with the [dyadic matched receiver of CP407](common-quadratic-embedded-saturated.md).
Write \(B=O[U^2]\subset T=O[U]\), \(w=U^2\), \(U^7=6\),
and \(A=O/2\simeq\mathbb F_{16}\times\mathbb F_{16}\).
All caps are on the inherited physical phase; a cap \(N\)
keeps phases \(<N\). Start from known eligible complete old
operands \((A_i,wD_i,R_i)\), in ordered roles
(short, left long, right long). As in CP406/407, the reset
reads need only admit their clipped rectangular lifts. The
reset changes the **type assignment** on the two indicated
physical pairs and keeps the independent reference.

## Conjugating the reset, not repeating a fixed-word comparison

Transport both charts, every word position of their physical
pairs, and the reset policy. In the table, a two-letter word
also gives the order of its two contributing physical words.

| Stage | Arrow | Carried original (short, left long, right long) | Converted (short, left long, right long) |
| --- | --- | --- | --- |
| Start | \(\texttt{0123}\to\texttt{0213}\) | \(cd,be,af\) | \(be,cd,af\) |
| After \((12)\) | \(\texttt{0213}\to\texttt{0123}\) | \(cd,af,be\) | \(af,cd,be\) |
| After \((23)\) | \(\texttt{0312}\to\texttt{0132}\) | \(be,af,cd\) | \(af,be,cd\) |
| After \((13)\) | \(\texttt{0132}\to\texttt{0312}\) | \(be,cd,af\) | \(cd,be,af\) |

The last converted row is the actual CP407 comparison.
The earlier rows are its transported versions, not a claim
that keeping the same literal observer at every stage makes
the same comparison. On each row the reset sends the word
values \((A_i,wD_i,R_i)\) to \((D_i,wA_i,R_i)\) in the
**converted** roles. Transport acts by word permutation,
commutes with coefficient inclusion and the known powers
of \(w\), and sends the full compared pairs to the full
compared pairs. Thus it preserves the physical equality
of matched inputs at the carried caps, and commutes with
both wordwise products, whether of reset inputs or reset
afterwards. This proves an isomorphism of the actual
matched-input product images: the common phase \(22\),
the saturated middle drift at \(23\), and both independent
embedded phase-\(25\) labels keep their physical caps.
The second lap restores the full labels. This argument
does not identify the real grades of unrelated flags.

If the final arrow is **reported** in opposite orientation,
keep the same physical reference. The discrepancy triple
\((g+k,k,g)\) becomes \((g,-k,g+k)\), swapping the two
exterior caps. The old right-marked anchor is now the
reported left one. At phase \(25\), a zero \(g_B\) and
nonzero \(k_B\) are realized by signed \(A_i\)'s with
\(D_i=R_i=0\). Using the reported right leg as the old
anchor falsely reports \(k_B\); this independent error
first appears if that leg is retained through cap \(26\) and is erased by saturation.
This is not a failure of the genuinely oriented transport.

## A compatible three-stage product request need not have a common lift

Fix a single pair of complete embedded operands on all rows
by this genuine transport. Observe the matched physical
reset pairs at stage \(m\), with caps
\((S_{im},L_{im},R_{im})\) for operand \(i\), with \(S_{im}\ge15\).
Let \(\nu_i\in A\) be the fixed leads of their converted
short first words at phase \(8\). The extra saturated
coefficient \(\mu_i\) at phase \(15\) is the same along
the carried arrow, not a new scalar to choose at each
stage. Define
\[
 A_i^{(m)}=
 \begin{cases}
 A & S_{im}=15,\ R_{im}\le17,\ L_{im}\le19,\\
 0 & \text{otherwise}.
 \end{cases}
\]
As in CP407, \(A_i^{(m)}\) describes exactly the possible
change from the mapped embedded lift in that coefficient.
It follows that the locally realizable middle drifts are
\(I_m=\nu_2 A_1^{(m)}+\nu_1 A_2^{(m)}\). In contrast,
one common **transported pair of full \(T\) completions**
has exact drift image
\[
 I_{\mathrm{joint}}
   =\nu_2\bigcap_m A_1^{(m)}+\nu_1\bigcap_m A_2^{(m)}.
\]
Necessity follows by carrying the same \(\mu_1,\mu_2\).
For sufficiency choose those two values in the indicated
intersections and apply the actual old common-total
variations \(U^{15}\mu_i\) on the original lifts before
transport. Their companions on the converted left and
right pairs have phases \(19\) and \(17\); all specified
raw matches are preserved simultaneously. Thus a requested
phase-\(23\) value must be the same on every stage that
retains it (after carrying the orientation), and its drift
must lie in \(I_{\mathrm{joint}}\). On a stage which does
not retain it, only that stage's input constraints restrict this drift. The lower output phases must still match. Only a retained saturated short or exterior leg reads the drift, not the central long equality.
If every stage requests the same drift, the gap between
separate and common realizability is exactly
\((\bigcap_m I_m)/I_{\mathrm{joint}}\).

Here is a **pairwise genuinely realizable** three-stage
failure. On the embedded side take both converted short
pairs signed, with leads \(\nu_1=\nu_2=1\), totals zero,
and all other input rails zero. Use the first three actual
rows of the table. On every operand and row set
\(L_{im}=R_{im}=14\). Use respectively
\[
 (S_{10},S_{20})=(16,15),\quad
 (S_{11},S_{21})=(15,16),\quad
 (S_{12},S_{22})=(15,15).
\]
The first two rows request the product through cap \(23\);
the third requests it through cap \(24\) with drift \(1\).
All three requests keep the same lower phase \(22\).
The three pairs of requests have actual common lifts:
use \((\mu_1,\mu_2)=(0,0),(0,1),(1,0)\), respectively,
for rows \((0,1),(0,2),(1,2)\). Each choice is an old
common-total variation, respects the clipped \(F\)
rectangles, and can be taken with zero long product
comparison. But any lift for all rows has \(\mu_1=\mu_2=0\),
so it cannot deliver the requested drift. This concerns
an independently declared tag cap, not a raw word product
already recoverable there. It is not the additive three
comparisons example of CP401.

On a coefficient factor where only one \(\nu_i\) is
nonzero, no such exchange between the two available
contributions is possible. In general a failure on this
dyadic lane needs at most three rows to witness it. Distinct reported drifts already fail on a pair. For a consistent nonzero drift excluded by the raw masks, pick a reporting row and a row sealing each useful operand on the obstructing coefficient factor.
If every row reports the same drift, at most two suffice.
Storing a separate contracted contribution
\(\nu_2\mu_1\) along with the total drift distinguishes
transport of chosen contributions from their exchange.
For existence of some common drift lift, the displayed
cap-and-ideal test already suffices; no extra marker is
needed if all these caps and coefficients are known.

The [one-bit certification result](carried-product-one-bit-certification.md) gives a different test when only pairs with one reporting row are to be checked. It marks one ordered operand's carried total and is sharp for that local test; the direct cap criterion above is unchanged.

## First obstruction if the physical overlap is frozen instead

At the start the converted short pair is \(be\). After
\((12)\) it is \(af\); the old name \(be\) now denotes the
**retained right long pair**. A move of the downshifted
total at phase \(j\) in one operand, made by an actual
common-total variation, is seen on the three converted
pairs at phases \(j,j+4,j+2\), respectively. Keeping
physical \(be\) through the four stages therefore observes
roles short, right, left, left, with first sealing caps
\(j+1,j+3,j+5,j+5\). It does not impose the cap of the
moved short pair.

For \(j=14\) keep the genuine short cap \(14\), the left
cap \(14\), and after \((12)\) extend just the **literal**
physical \(be\) cap to \(15\). An embedded zero first
operand and a saturated alternative with downshifted
total \(U^{14}\) still match; a genuine converted-short
\(af\) cap \(15\) would distinguish them. Multiply by a
second operand with signed converted-short first word
\(U^8\). Its phase-\(22\) product tag differs at cap \(23\).
The old right variation has phase \(16\), invisible at
the mistaken cap. Phase \(14\) is itself an embedded
coefficient; this first witness tests coverage of a
common mark, not a phase exclusive to saturation.

At the next threshold let the genuine short baseline
cap be \(15\) and extend literal \(be\) to cap \(16\)
instead of the true \(af\). The analogous hidden move
at phase \(15\) is invisible on \(be\) until cap \(18\).
Here the common phase \(22\) is retained, but the
phase-\(23\) drift still differs at cap \(24\), even
with the two realized product outputs in \(F\).
Keeping the correctly carried short cap \(16\) would
exclude that drift. These are actual losses of physical
overlap coverage, not changes of a scalar merely
because the old word name has a new type.

[Exact controls](../../computations/check_carried_matched_product_receiver.py).

[Lean checks for the additive common-lift criterion](../../computations/formal/cp408/SealedOperandGluing.lean) verify the abstract two- and three-request bounds, independently of physical placement.
