# When three mixed-depth views have a common lift

**Proved and independently checked on the actual finite CP391 carrier.** With one cap on each shared physical tag, genuine pairwise lifts of the three two-arm views always give a common lift. If a tag can be clipped differently in two views, pairwise lifts can miss a digit. The exact missing information is one residue of the same six-term sum that defines the named observer.

## The physical readings

Use the [G-005 comparison](B-003-G-005-mixed-depth-carrier.md) on the [common integral compensation graph](../intrinsic-comparison/common-active-filtered-comparison.md). Keep a distinguished source $s$. View $i$ fixes the positive bit $B_s$ and excludes one of the other three sites using $B_i=-$, retaining the source and the other two arms. In the $s$-sector there are six coefficients $u_t$, two native copy-zero tags on each arm. Each coefficient occurs on its original source row and all three lows of its descriptor. High rows are independent. The view reads the four retained tags, the retained highs and the source-resolved aggregate at the source and each retained endpoint. Every one of those aggregates is the same sum $A=\sum_tu_t$, not just the two tags of that arm.

A depth $h$ is a reading modulo $p^h$ (depth zero imposes no condition). These are actual named readings followed by clipping. If one starts by clipping raw rows instead, the marks must first descend as in G-005. Neither operation means strict support.

## The exact obstruction

For a nonempty subfamily $I$, first reconcile repeated tags, highs and all copies of the shared aggregate at their overlaps. This is necessary even when different endpoint names report the same source-resolved sum. Let $a_I$ be the greatest supplied aggregate depth, and $d_{I,t}$ the greatest supplied depth of tag $t$, or zero if unread. Set
$$
q_I=\min(a_I,\min_t d_{I,t}).
$$
Choose deepest reconciled representatives $A_I,u_{I,t}$. There is a common integral lift of $I$ if and only if the overlap checks pass and
$$
A_I-\sum_tu_{I,t}=0\pmod{p^{q_I}}.
$$
Indeed, the legal changes in the six-term sum are exactly $p^{\min_t d_{I,t}}\mathbb Z$, since a single weakest tag can provide any such correction. This progression meets the required aggregate progression exactly under the congruence. Fill the actual weakest tag, put its chosen value in all four copies of that descriptor, and fill the independent highs. The test uses no division or increase of a reported cap.

Set $N=q_{\mathrm{all}}$ and $H=\max_{|I|=2}q_I$. Pairwise liftability implies all overlap checks, and enforces the common discrepancy $\Delta=A-\sum_tu_t$ only modulo $p^H$. Consequently the exact quotient of pairwise-liftable records by jointly-liftable records is
$$
p^H\mathbb Z/p^N\mathbb Z,\qquad [\text{record}]\longmapsto[\Delta].
$$
Set all tags and highs to zero and report a chosen multiple of $p^H$ at each actual aggregate cap to see surjectivity. This is a missing condition, not a missing data field: the three supplied records determine the residue. Lowering caps simply reduces that same discrepancy at the new depths. A physical rechart transports the labels, caps and sums together and leaves the residue unchanged. This is not a statement for frozen observer labels.

With a single cap per shared tag, each pair sees all six tags at their full supplied depths. A pair containing a deepest aggregate report therefore attains $N$ and the obstruction vanishes. Agreement only on common labels does not imply a genuine pair lift: for example, at depth one set every tag to zero and every aggregate to one. Each view separately lifts through its omitted arm, but its pair with a different view covers all six tags and rejects.

### First failure with independent clipping

For the three views omitting arms $1,2,3$ in order, place the unique deep read of the aggregate in view 1. Of the two physical tags on arm 1, place the unique deep read of the first in view 2 and of the second in view 3. Other reads of those three requirements are shallow; the four remaining tags are deep whenever read. Use shallow depth $h$ and deep depth $h+1$. Report $A=p^h$ wherever read and all tags and highs zero. Views 1 and 2 can lift by assigning $p^h$ to the second tag, views 1 and 3 by assigning it to the first, and views 2 and 3 by assigning zero everywhere. A triple lift is impossible because the six tags are forced to be zero modulo $p^{h+1}$. This is an integral construction for every prime. It first fails at $h=1$ among positive-depth profiles; $h=0$ gives the depth-zero boundary.

At any layer $r\le N$, a pair detects the congruence exactly when the omitted view is not the unique supplier of an $r$-deep reading for any of the seven requirements (the aggregate and six tags). Thus a layer is missed by every pair exactly when each view uniquely supplies at least one such requirement. If no view uniquely supplies the aggregate, failure requires three exclusively deep tag requirements. A witness using only whole-arm clipping lets the deep arm cycle among the three views, with the other arm and source shallow and aggregate $p^h$ at each cap. This has a genuine deep endpoint sum on each deep arm and does not rely on clipping co-located tags independently.

## What extends to the rest of the carrier

On the same 168 physical rows, a peripheral source $t\ne s$ retains only the word $\{s,t\}$, visible in the two views that do not omit $t$. Its other four tags are unread. After shared reads agree, one of those four tags can supply any required sector sum. There is thus no extra obstruction for these masks when endpoints remain source-resolved. Under the deliberately different observer that reports the sum of the two source-resolved aggregates on each endpoint, that sum reads $A_s+A_t$. The peripheral $A_t$ can be adjusted independently after any choice of $A_s$, so such combined endpoints do not deepen the distinguished aggregate: use only its actual source-word caps in the seven-requirement calculation, after reconciling repeated combined-endpoint readings. Raw physical coordinate readings alone instead merge at their deepest repeated cap, without an extra aggregate target. Strict support removes the low/source diagonals here rather than hiding their digits.

This establishes neither a theorem for arbitrary masks or observers nor a reconstruction of global real grades, Frobenius or absolute shtukas.

## Provenance and replay

Noether’s returning Astra pair supplied the [construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/01b2ec76ad2a1670333d644191f2906f08d30ea0/mailbox/replies/G-006-astra-construction.md) and a separately pinned [hostile review](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a467fbdcf8b981131f7a44e2a36a9da81ed10892/mailbox/replies/G-006-astra-hostile.md). Boltzmann’s Ultra pair independently derived the same deficit and checked physical whole-arm clipping, all four source sectors and carried masks. The integrated statement uses both proofs; it is one result family.

The [construction replay](check_B004_G006_native_three_depth.js) tests 188,419 candidate readings against direct finite images, including 565,257 pair checks. The [hostile replay](check_B004_G006_hostile.js) separately uses finite sumsets and literal witnesses, including malformed overlaps and all 24 site permutations. Both were re-run independently when integrated. These tests are not the all-prime proof and no Lean verification is asserted.
