# A score cut and a marked row after a paid section

**AP-007.26m.3b.** On the fixed AP26J rank-one name allocation, a genuine common endpoint-score restriction leaves a projected raw target of rank two. The actual paid section still has rank two on the same marks, but it misses a subgroup of exact index 62,174. This is the least possible index for any rank-one graph section with that same allocation and full rational projected rank. The observation does not add a fourth source projector, and it does not claim failure for other allocations.

## The two literal restrictions

Use AP26B’s original unchanged delays and bands, inherited from [AP25X §1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/research/foundations-rebuild/a-two-word-section-across-opposite-tied-bands.md). Distinguish the sign-switch times from the attached delays: t_L=t_M=t and t_H=t_K=s, with s<u<t. In the retained two-site pair the actual right total is X₁+X₂+t_i+t_j. In the three-pair product put Δ=t−s>0, let k be the number of L/M letters among the six original letters in a tuple, and write its right total as X_tot+6s+kΔ. In each pair choose narrow interior A and B scalar intervals centered in (−u,−s) and (−t,−u). Their actual primitive same-frame patches have positive rank, and the original disjoint product gives a common nonempty patch with |X_tot−X₀|<Δ/4. The actual physical swaps identify every paired band with the same scalar patch and preserve X_tot pointwise; sums and thresholds are the original ones. Before the new test all 512 names have their original scalar rank by the fixed AP26J allocation. The one additional right inequality X_tot+6s+kΔ ≥ X₀+6s+(9/2)Δ therefore keeps exactly k≥5 on all of the original physical copies. It is not a relabeling or a separate clipping threshold for each sheet. Leave the left cut unchanged.

For the added observation, use the existing b_M coordinate of the marked two-coordinate quotient in AP25X and AP26B. Explicitly, on the original five ambient coefficients its pullback reads z₄+qp* z₅ on A and z₄ on B, with q=14 and p*=2221. This follows by requiring 1 on b_M=e₄+e₂ and 0 on e₁,e₂,b_L and respectively the actual removed b*=e₅−qp*b_M or e₅. These are precisely the already supplied unimodular quotient coordinates, not new linear forms fitted to the numerical gap. Tensor the b_M extraction across the two physical sites of each pair and across the three pairs, hence reading the original all-M coordinate (index 63). This reading is unchanged by the physical swap of the two sites. Record its two values on the original marked sheets 1 and 3 of the retained block {1,3}. The observation neither forces any source projector on those sheets separately nor mixes their names.

## Exact arithmetic and sharpness on the fixed allocation

The fixed block {1,3} has 128 original ordered names. Its intersection with the one score cut has 14 names, including both names with k=6. Only the following survive the actual row reading. The last two columns list the true per-sheet readouts after dividing the common displayed factor \(q^5\), and the actual AP26J graph coefficients, respectively.

| Original address | Ordered name | Original pure pair of readings | AP26J graph pair |
|---:|---|---:|---:|
| 436 | (MH, MM, MM) | (2, 2) | (−1, 0) |
| 439 | (KM, MM, MM) | (−31087, −31087) | (1, 1) |

The two original occurrences of each survivor individually lie in the same full raw target; no nonunit multiplier is needed for either sheet. At the changed pair site the MM offers have nonnegative raw surplus, so the two sheets use their genuine raw data. Equivalently verify the full integer triangular target coordinates in the replay below. The other 12 names have zero original readout, for every admissible choice of raw multipliers. Thus the literal projected image before selecting one graph line per name is \(q^5\mathbb Z^2\): the two independent physical occurrences on each sheet give gcd(2,31087)=1. This comparison uses only the same 14 names in the already assigned block, not all independently available names in other blocks.

In any exact rank-one named graph on that fixed allocation, after the same filter and reading there are only the two columns 2(a,b) and −31087(c,d), once the displayed \(q^5\) is stripped from the readout for comparison. Their index, if rank two, is 62,174·|ad−bc| and is therefore at least 62,174. The actual two graph pairs attain |ad−bc|=1, and the remaining relative Smith factor is 1. This obstruction compares equal generic ranks. It is not an inference from failure of a fourth original projector, and cannot be fixed by tuning the given graph coefficients while keeping those names, that allocation and one rank per name. It leaves open a different allocation, changed observation, or more ranks.

An ordinary reduction modulo p^h sees extra length \(\min(h,5v_p(q)+v_p(62174))-\min(h,5v_p(q))\). Thus precisely one extra digit appears at depth 6 for p=2,7 and at depth 1 for p=4441, and persists at higher depth. Here depth is in the actual ambient coefficient, not in the rescaled rank-two picture. This is a raw image comparison, not a fresh solution. The original marks, source metrics, original q-scalings, and the names of the independent prices were never changed. The conclusion is an obstruction to preserving literal raw exactness under this added restriction, not a recalculation or failure of the full AP26J uncut real budget.

## Standalone exact replay

Use Node.js. The embedded mask is the fixed AP26J paid literal selector for the same block (dots are names assigned to the other two blocks); its actual pricing digits are not used in calculating the score or the row map. Only the two graph pairs with potentially nonzero readout need to be recorded. The displayed result is 14 names, pure \(q^5\) generators 537824 each and relative Smith (1,62174).

The exact verifier is `computations/original-restrictions-after-paid-section/verify-scored-row.js`.
