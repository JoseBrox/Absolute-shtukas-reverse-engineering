# CP-C51 — Released additive vanishing calculus and finite Witt jet comparison

15 December 2026. **C-051**, post-release strategic pivot. Starting main c3d9cb0018d18d7d152a397ba505eadb15a26a94 (CP097), starting branch C50 9f27755f5d952b7c66e4b7881cf335d6250b277e. [Issue scope](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8#issuecomment-7717835767). [Live assignment](../mailbox/additive-geometry.md#c-051--decode-the-released-additive-vanishing-calculus).

## Result

[AP227–229](../research/additive-period-geometry/149-released-witt-vanishing-and-vertical-jet-rank.md) records the source-level reconstruction and two direct finite theorems.

- **Source audit (AP227):** actual Witt-coordinate polynomial filtration, Witt-addition coefficient derivatives, relation subspace and bounded two-stage null recursion. Reconstructed the three-factorization inputs, first-stage pullbacks and second-stage homogeneous ideal argument, nonzero final polynomial evaluation, local length predicates, common q/p denominator transport and the actual arithmetic rule/degree interface. This is a source reading and dependency trace, not an independent proof of the global existence or degree theorem.
- **Proved here (AP228):** on the exact finite polynomial dual with the source's opposite meet/join interpretation, the directed rank defect normalized by the dimension of P_(<3 epsilon N) realizes the upper/lower predicates of M67108:w877795 for N,epsilon>0. Upper defect is exactly zero under its premise; lower defect is at least one by injection of the entire small multiplier space. Proof by Witt Hasse coefficient identities and lowest-weight products, allowing partially selected coordinate sets.
- **Proved here (AP229):** exact rank of the join of all annihilators in a highest-digit shift family, by decomposition into weighted univariate Hermite blocks. In the full interpolation regime the integral jet-lattice index is the product of pairwise offset differences to the products of the multiplicities. Includes p-saturation for distinct residue offsets and explicit monomial-metric bounds. This is a genuine restricted joint rank/defect comparison on the released digit spaces, not a simultaneous splitting of arbitrary released subobjects.
- **Finite instance:** specialize the actual factorization of (1,8,9), r=3, leaving two Witt variables. At p=5, depth two, points (1,8) and (1,13) have the same residues but the second digit of the additive relation separates them. The homogeneous relation space in the weight-one cutoff has dimension 8 in dimension 23. At integer-scaled thresholds 4, cutoffs 5 and 10 give respectively joint ranks 16 and 30, although each individual jet rank remains 15. Offset collision (0,5) with two jets each gives determinant 625 and local length four. Explicit finite null-recursion example shows why membership without the global arithmetic hypotheses is insufficient.
- **Precisely limited obstruction:** ordinary first differentials vanish on the lifted Y_0^5, but its nonzero evaluation and Witt Hasse coefficient of order one persist. Thus first differential/exterior data or lower-digit evaluation alone cannot realize the specified jet operators and rank family. This does not exclude richer full supported derived comparisons.

## Dependencies and provenance

Main CP096/097 and operative C-051. Actual active branch pins checked at start and again before publication: E 20c6382730916f85a5c6bd999737b6d1acd3440a; A fdf912fd8d1e1e8cf9772b71701691798cad985d; H 5a6782f1bb6a7ad990a58e5fae8afdfd4ecbb262; T 6ffe7d5a628191d2ae75df91a0e9053cf5af0ee2. No unreviewed parallel result used as a premise. The finite proofs are independent of their unfinished comparisons.

Released source inspected: [unofficial pinned mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P), commit e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92. Six assigned modules M41697, M35199, M67108, M64596, M35315, M51623 and the specific operative dependencies traced in AP227. CP096 records the official provenance and matching published manifest. Direct official archive/report endpoints were inaccessible this turn; no new archive identity check, full dependency audit or Lean kernel replay. No unlicensed source redistribution; identifiers and independently worded reconstruction only.

## Exact verification

    node research/additive-period-geometry/check_c51.js

Executed the exact check function in ECMAScript V8, committed its source for standalone Node replay. Output:

| Check family | Count |
|---|---:|
| W_2 ring pairs (addition and multiplication) | 3,107 |
| Witt carry coefficient terms | 12 |
| Joint rank instances | 76 |
| Relation/evaluation checks | 5 |
| Simultaneous denominator transport examples | 9 |
| Integer Hermite determinants | 36 |
| Hermite modular ranks | 108 |
| Factor exponent pairs | 9,000 |

Counts are overlapping diagnostics, not proof counts. Exact sample: digits (1,0),(3,3),(4,2) for 1,8,9; translated relation difference (0,1). At scaled cutoff 5: ambient 23, single 15, join 16, intersection 14. At 10: ambient 111, single 15, join 30, intersection 0. Integer Hermite determinant 625. Symbolic proofs of general AP228–229 are separate from these checks. No execution of the released Lean program or syntomic spectrum computation.

## Missing bridge and next action

Prove or quantify the discrepancy in the arithmetic rule M67108:w903476 for the same finite realization, with its released normalization and common auxiliary-prime transport. The local upper/lower length predicates and these exact jet ranks do not prove the joint degree inequality. Coordinate with E-049 on the genuine Witt/Frobenius operations and T-008/D-016/S-017 on the simultaneous rank/entropy-filtration comparison. The earlier supported high-root and logistic directions are paused, not invalidated. Their results are not preconditions for the released proof. No new abc/Vojta theorem, absolute-shtuka identification or full ATG equivalence claimed. No qualifying breakthrough notification.
