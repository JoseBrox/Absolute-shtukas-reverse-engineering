# One ordered bit certifies CP408 product gluing

**Proved and independently reviewed on CP408's actual carried receiver.** This is a local certification rule for existence of a common lift. It does not repair the published inconsistent triple or transport previously chosen coefficient values.

## The observation at one reporting row

Use the [same complete embedded baseline, carried word pairs, caps and orientation](carried-matched-product-receiver.md#a-compatible-three-stage-product-request-need-not-have-a-common-lift) as CP408. Write $A=O/2\cong\mathbb F_{16}\times\mathbb F_{16}$. The allowed variations are two common coefficients $u=\mu_1$, $v=\mu_2$ in $A$. At any row each is either arbitrary or sealed to zero, exactly as determined by the original physical caps. Each reporting row asks for a drift $d=\nu_2u+\nu_1v$. As in CP408 the lower phases must already match; no additional higher raw product-word constraints are imposed.

Choose one reporting row as the anchor. On the two words of **operand 1's actual converted-short pair**, compare their total with its fixed mapped total through cap 16. The difference vanishes below phase 15; its coefficient at phase 15 is $u$. Thus the single bit $b=[u\ne0]$ is physically readable without introducing a second product or changing any previous lower reading. It is not a read of only the first word.

A common lift exists exactly when some single value of $b$ works at the anchor and for every pair consisting of the anchor and another row. This is equivalent to common realizability for each fixed $b$, not a choice of a separate bit on each pair. With no reporting row, zero variation suffices and no bit is needed.

## Proof of the star test and its sharpness

A common lift gives all star lifts. Conversely the star forces every reporting row to request the same drift as the anchor. If there are no sealed operands anywhere, the anchor witness fits all rows. If just one operand is ever sealed, choose the witness on the anchor and any row sealing that operand (or just the anchor if it already seals it); that witness satisfies every constraint. If both operands are sealed somewhere, the anchor paired with a row sealing operand 1 forces $b=0$. The anchor paired with a row sealing operand 2 must then have both variations zero, so the common drift is zero. The zero variations give the joint lift. This reasoning does not divide by either lead, so it includes zero-divisor leads. The original CP408 common-total moves on the actual old operands, followed by transport, realize the chosen coefficients with their compulsory companion phases.

A constant marker cannot work: the signed unit-lead CP408 triple has first-seal witness $(u,v)=(0,1)$ and second-seal witness $(1,0)$ at the same reporting row, but no joint witness. At that row the complete operands in the two witnesses are exchanged, since their embedded baselines are identical. Therefore even the entire native commutative wordwise product at the reporting row, or any other swap-invariant anchor observable, cannot distinguish them. One bit is sharp for this uniform anchor-based certification problem. This does not claim that a bit is required to decide CP408's direct cap-and-ideal test.

The [exact replay](../../computations/check_carried_product_one_bit.js) checks all support-normalized lead pairs, all target drifts, both bit values, and all patterns of additional sealing masks. Absorbing the nonzero lead in each field component into its associated variable preserves the zero test and whole-operand seals, so the additive enumeration is valid for arbitrary leads. An independent replay checked the actual carried cap read and the monic witness. No arbitrary affine/componentwise sealing, higher raw product request, or Lean verification is asserted.

A [second result](carried-product-phase25-interface.md) treats the true carried phase-25 leg. A fixed complete embedded baseline contributes only a constant check. If the embedded inputs must be jointly completed from their caps, one bit can fail and a second ordered bit is sharp on the signed subclass.
