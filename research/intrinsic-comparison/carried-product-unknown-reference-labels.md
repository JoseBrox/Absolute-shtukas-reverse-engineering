# How many anchor labels do undisclosed phase-25 references need?

**Proved and independently reviewed on the signed variable-embedded CP408 subclass.** The [two-bit result](carried-product-phase25-interface.md) assumes that the two cap-11 reference values are supplied in advance. Here the anchor does not know those values. The physical observation is the same: a converted-left cap 11 discloses a signed lead in $A=\mathbb F_{16}\times\mathbb F_{16}$, and cap 10 hides it. We count the smallest alphabet of a uniform marker at one fully open reporting anchor, not the information needed if one reads the whole list and applies the direct cap criterion.

## The embedded block

Fix the requested phase-25 value $k$, and let $s$ be the number of its nonzero field components. At the anchor the embedded possibilities are $(x,y)$ with $xy=k$. A nonanchor row may disclose either lead, both, or neither through its actual cap-11 words. Such a disclosure applies to the complete signed pair, not a synthetic product tag. The other caps and lower reads retain the signed subclass of the [phase-25 comparison](carried-product-phase25-interface.md).

Two versions differ in whether repeated raw disclosures have already been checked.

| Support of $k$ | If repeated raw reports agree | If the star must detect raw disagreement too |
| --- | ---: | ---: |
| zero | 4 | 961 |
| exactly one nonzero field component | 30 | 465 |
| both field components nonzero | 225 | 225 |

**With consistent raw reports.** On each nonzero component of $k$, record the first lead (15 possibilities; the second is fixed by division). On a zero component record only whether the first lead is zero. In the first case of that bit the second can be arbitrary; in the other the second must be zero. Each marker fiber is a rectangle in the two ordered lead values. Pairwise matches with the anchor therefore combine to one lead pair, because repeated disclosures of each lead already agree. The number of labels is $15^s2^{2-s}$.

Conversely, on every nonzero component use the 15 choices $(x,k/x)$; on a zero component use $(0,1)$ and $(1,0)$. Take their Cartesian product. For any two different choices there is a component in which at least one crossed pair has the wrong product. If those choices have the same marker, choose two leaves which disclose just the offending crossed leads, with caps $(11,10)$ and $(10,11)$. Each leaf has a lift with the anchor and the common label, and the leaves alone have a compatible lift since they do not read the phase-25 tag. But no lift of all three gives $k$. CP408's signed lead changes affect precisely the actual converted-left words at phase 10, and the leaves keep the genuine product leg below cap 26. The example uses compatible lower reads, and does not add a demand that every leaf's full hidden product be in $F$. This proves the lower bound even for a marker of the full physical anchor lift.

**Without checking repeated reports.** Any two distinct compatible anchor lead pairs that share a label differ on at least one operand. Two leaves can disclose the two different values of that same operand at cap 11. Both match the anchor separately, but not jointly. Thus the label must distinguish every lead pair in the fiber. There are 15 possibilities per nonzero component and 31 per zero component (the two coordinate axes with the origin counted once). Recording the entire lead pair attains the exact count $15^s31^{2-s}$. This second lower bound uses raw-inconsistent leaves; it does not apply when the raw records were already cross-checked.

## The independent saturated block

The phase-23 drift is $d=\nu_2\mu_1+\nu_1\mu_2$. Assume it is in $\nu_2A+\nu_1A$; otherwise the open anchor itself has no lift. With the same actual short cap-15/16 seals and right cap 14, the two phase blocks are independent: the signed embedded lead changes are seen at left phase 10 and the common-total variations at phases 15, 17, and 19. If $d=0$, zero variations always satisfy the saturated block. If $d\ne0$ but only one single-operand variation can realize $d$ (or neither can), incompatible seals on impossible axes already fail their pair checks with the anchor. There is then no need for a saturated label. The optimum in either table column is multiplied by two exactly when $d\ne0$ and $d\in\nu_2A\cap\nu_1A$.

In that case the original ordered bit gives the upper bound. For the lower bound, cross the relevant embedded lower-bound set with the two actual saturated witnesses, one on each axis. A collision changing embedded leads is detected by the embedded leaves just constructed with saturated variations left free. A collision with the same embedded leads but different saturated witness is detected by two opposite short-cap-16 zero seals, leaving the embedded leads hidden. The lower caps do not disclose the requested drift. Thus the product lower bound is for genuine physical lifts, not merely for an abstract count of coefficient pairs.

The [replay](../../computations/check_carried_unknown_reference_labels.js) exhausts all coefficient products, checks the rectangular fibers and both lower-bound sets. A separate exact monic-ring replay verified the carried cap tests and physical cases. The counts apply to fixed requested $(d,k)$ and an anchor marker independent of which leaves will be asked for. No claim is made for arbitrary higher observations or Lean verification.
