# CP-072 — Ramified prismatic local base, coupled contact differential and finite-real lift obstruction

Base CP-071 f1a735fc8bcd888c02f332cba043c35c1f5d503e. F0.7a/F0.5c-D Main serial continuation. Scope comment on issue #10 (7604158473). [AKS9–13 proofs](../research/grh-comparison/84-ramified-prismatic-base-and-marked-log-comparison.md). No specialist merge, PR approval or foundational promotion.

## 1. Attribution and decision

The README now explicitly credits Peter Scholze for the Weil-type base/differentials/arithmetic Kodaira–Spencer direction that motivated CP-071, linking his public MathOverflow answer as well as comments. The answer's disclaimer is binding: he does not know the mathematical content of the announcement, and the key definition might not be the shtuka definition. No endorsement, priority claim for the project's constructions, or identification of its new test base with his space. F0.7a and F0.5c remain co-primary. Carbon inactive, no new task.

## 2. New mathematical results

- **AKS9 (substantial construction):** the explicit compatible tower of bounded Breuil–Kisin prisms with varying ideals and genuine relative variable-power maps at all levels. It starts at any finite local field, including the FL20/23 good fields. The maps preserve the prism ideal to the new endpoint, not within the original ring. The general coefficient-field version fixes W; no false absolute Witt-Frobenius assertion.
- **AKS10 (substantial structural progress):** exact reduced-prime/log-different decomposition of the ramified log cotangent, actual multi-mark transitivity cones and their transition maps. In contrast with AKS6 the relation coordinate survives at first order in the radical tower; normalized logarithmic different grows exactly n log p. The free projection carries one reduced prime when the contact list has a p-unit, but the torsion retains the log different. The underlying relative FW statement uses AKS6/Mao. Not unscaled wild descent.
- **AKS11 (substantial local progress):** the root and actual second FL4 Frobenius lift have consecutive contact orders, giving a primitive reduced log differential at every active prime in the stated domains (use the root at dyadic depth one). The common ramified cone retains this contact with the actual log-different multiplier. No identification with the primitive elliptic residual or CB95 bit.
- **AKS12 (substantial comparison progress at odd primes):** explicit log chart and modified endpoint factorization preserving the original endpoints as distinct maps. Exact principal divisor discrepancy, unit digit and logarithmic Taylor/Hodge leakage on the genuine FL3/16 pure Legendre connection for the equal-monoid modified pair. Dyadic unit computation only; no integral dyadic connection transport or original higher supported comparison.
- **AKS13 (substantial negative result for the globalization route):** independent finite-real rank-one line of degree log rad with exact reduced FW quotient. Any integral map lifting the actual marked reduced FW residues has positive real log norm >=h+O(1) on an infinite squarefree family, even though its signed degree difference is favorable. The proof uses an elementary progression and squarefree sieve; the target is not a genuine Weil cotangent. This excludes integral CRT gluing as an affordable globalization, not arbitrary higher/derived or auxiliary-denominator comparisons.

The most promising local finding is the survival of the relation coordinate on genuine ramified prism transitions, not a mere reduction to a rank calculation. The independently bounded line benchmark is now explicit, and the CRT obstruction identifies why its naive gluing fails. The required global arithmetic base and same-object degree transfer remain open.

## 3. Verification

The exact ECMAScript checker [check_ramified_base.js](../computations/CP072/check_ramified_base.js) was executed in the previous interrupted session and replayed in the continuation. Command: node computations/CP072/check_ramified_base.js.


    {"bkPolynomials":360,"bkMarkBudgets":3600,"cuspContacts":3892,"unitLeakage":3892,"symmetricShear":129672,"atlas":6,"crtFamilies":9}

Total 141431 finite checks (including overlap of related checks, not independent theorem certificates). The code uses BigInt, bounded exact valuation counts, polynomial coefficient identities, binomial crossing exponents and CRT tests. It computes the six actual FL4 contact/units rows; the nine squarefree progression examples are finite illustrations, while the infinite family follows from the written elementary sieve argument. No computation of an actual prismatic stack, Lean kernel proof, original wild descent, CB95 global primal class or complete determinant bound. The Taylor result uses FL3/16's actual pure connection input, and the FW cofiber identification is conditional on the cited AKS6 external theorem. The classical prism input was checked at Bhatt–Scholze Example 1.3(3), including page images; the public Scholze answer and its disclaimer were re-read.

## 4. Live coordination

Main was CP-071; scope and mailbox consulted. The branch/PR inspection found C28 3febbcb4c13df043546cdeba0f4eaf7d8f2d54cb, A36 2a815ce5fe19f444e02ca284b6c149ba084ec9bb, E19 fd7d8cefbca7825ceab3e0b80606da910b8ed2ad and Carbon/F01 20a5fcbc9129d543831461940afce7990f11a1ed unchanged. Open PRs #9/#13 unchanged; no new acknowledgment, approval or merge. C-029/A-029/E-027 supplement the CP-071 messages; no branch overwrite, no active Carbon instruction.

## 5. Next priorities

1. **Main/D, F0.7a highest:** construct a uniformizer-independent relative base/diagonal over actual ramified Cech data, comparing AKS9/10 with FL24. Preserve the surviving relation, actual log-different line and coherent pointed maps; justify any renormalization rather than subtracting n log p from a degree. Seek the global finite-real realization whose genuine arithmetic comparison avoids AKS13's integral residue-lift obstruction, and matches FL19/24 with the original marked cups and primitive residual. Do not assign the independently known degree of D_S to a different object.
2. **C-029:** apply AKS9–12 on actual good-field supported coefficients, first weight four. Derive log/supported FW and Nygaard specialization on the true endpoints with the original source ideal and both marks. The modified-endpoint Taylor comparison is only a typed local test, and the dyadic unit digit is not an integral coefficient lift. Continue C-028 and intrinsic original wild descent over the genuine nerve.
3. **E-027 / RAG:** build the relative groupoid for the actual root and lifted charts, gluing uniformizer changes and retaining both pointed extensions and the nontrivial relation/connecting direction. AKS11 is a primitive base test, not the elliptic residual. Resolve the actual secondary boundary carrying problem with both cups, node kernels, and independent metric; AKS13 excludes relying solely on integral CRT gluing of local FW residues.
4. **A-029:** use AKS11/12's true cusp unit and both original endpoint data to test nonabelian relative arithmetic KS transport. Keep the extra divisor rather than identify the original and modified endpoint. Continue the global primal b/marked bit at 3 and exact two-zero scalar, and remaining concentrated high-order prime contacts with C.
5. Apply AT-9 alongside all relevant previous atlas tests. Preserve AP4, GP, RAG-P1, ULS-P1 and F0.8 gates and Carbon's paused status. No major conjecture established.
