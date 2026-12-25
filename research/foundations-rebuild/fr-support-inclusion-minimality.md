# AP27FU. The 180 original permissions are inclusion-minimal under restriction

Let \(M_B\) be the actual outside-name permissions in the AP27FO masks on the three fixed original new blocks \(B=\{0,1\},\{2,3,4\},\{5,6,7\}\). AP27FR attains all three masks with an ordinary paid integral graph, having exactly \(47,76,57\) changed names. Restore any one name from \(M_B\) to its own old-block restriction and keep every other allowance, the original raw targets, and all three literal marked rows. Then no ordinary integral graph on those nested permissions can be an ordinary basis of the affected target. Therefore no proper subset of the original 180 permissions suffices, even without imposing a price condition. This is **inclusion-minimality, not a global lower bound of 180**. The second FU note finds a 179-name graph on a nonnested exchange of permissions.

## 1. Exact relative offers and the rank obstruction

Use the old AP26J.3 paid assignment \(O_i\) and new FJ assignment \(B_i\) read from the exact stock and the FO literal metadata. The allowed sheets of a name in \(M_B\) in block \(B\) are all of \(B\); those for a name not in the mask are \(O_i\cap B\). The three clipped fixed rows \(436,438,439\) are always held on the literal sheets \(1,0,1\), with coefficient one. To restore \(i\in M_B\) means retaining only \(O_i\cap B\) for that name. If the intersection is empty its coefficient vector must vanish, immediately ruling out a basis.

The stocks of both relative sheet bases \(P_0,P_1\) are the same actual raw lattices as in AP26B.2 and FR. At site level their triangular inverse numerators are checked on all four basis vectors in each of the two physical orientations. The Python checker tensors the actual original letter vectors, respects the stock's three physical transpose bits, and multiplies by the grade factor \(14^{k(i)}\). If its relative rational row is \(\rho_{i,s}\), let \(m_{i,s}\) be the smallest positive integer with \(m_{i,s}\rho_{i,s}\) integral. The verifier obtains \(m\) by gcd of all integer numerators and the common denominator. The integral relative offer obtained with the least admissible multiplier on its sheet is \(u_{i,s}=m_{i,s}\rho_{i,s}\), embedded in the full block. This offer is not required to be primitive as an integer row; in particular one must not divide its content after reducing to this lattice. Since the sheets of the raw target form a direct sum, a row of any ordinary raw-contained graph must be an integral linear combination of its allowed \(u_{i,s}\). This remains true for the held unit rows; their allowed singleton spans can be used as an upper bound.

For an affected block and a prime \(p\), write \(I\) for its original ordered set of \(64|B|\) names. Take its exact original FO pure selector for \(p\), which picks a single allowed \(u_{x,\sigma(x)}\) at each \(x\in I\). Its row matrix is invertible modulo \(p\), as checked independently. For a proposed restored name \(i\) the certificate gives \(X\subseteq I\) containing \(i\), with the property
\[
  \overline{u_{x,s}}\ \in\
    \operatorname{span}_{\mathbb F_p}\{\overline{u_{y,\sigma(y)}}:y\in X\setminus\{i\}\}
    \quad\text{for every }x\in X
    \text{ and every sheet }s\text{ still allowed for }x.
\]
Thus all \(|X|\) candidate ordinary rows on \(X\) lie in a space of dimension at most \(|X|-1\). This forces dependence of the complete block modulo \(p\), for **arbitrary** allowed ordinary integer coefficients, not only for pure selectors or a one-row edit of FR. A signed unit over the actual raw lattice would be invertible modulo every \(p\), a contradiction. Monotonicity then rules out every strict subset of the masks, with no assumption that fewer permissions attain any real budget.

One way to find the sets is to view the current pure selector as a coordinate basis, start with vacant name \(i\), and follow a directed edge from \(x\) to \(y\) whenever a still-allowed nonbasis offer at \(x\) has nonzero basis coordinate \(y\). If no old-allowed offer from the reachable names has a component at the vacant coordinate \(i\), the reached set has the displayed property; unchanged basis offers at any reached name other than \(i\) contribute only their own coordinate. The stored certificate is checked directly by modular inversion, not by trusting this search or its maximality.

## 2. Result on the actual 180-name graph

| New block | Permissions | No old sheet | \(p=2\) | \(p=7\) | \(p=3\) | \(p=11\) | \(p=2221\) | Certificate-set size range |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,1 | 47 | 13 | 20 | 0 | 2 | 2 | 10 | 1–127 |
| 2,3,4 | 76 | 0 | 36 | 8 | 0 | 0 | 32 | 1–167 |
| 5,6,7 | 57 | 17 | 25 | 0 | 0 | 0 | 15 | 1–123 |

A column records one sufficient obstruction per name; it is not a classification of all failing primes. Exactly 180 permissions are accounted for. The checker verifies actual outside-name sets from the pinned FR coefficient rows against the mask, the three held unit rows, and 2,783 incidences in the prime certificate sets and 4,252 memberships of genuine allowed relative offers. The 30 no-old-sheet entries are checked separately without a rank test. No numerical optimization, assumption of generic rank, or replacement of an original named carrier is used.

## Replay and provenance

Run **python3 -I verify.py STOCK_JS FO_VERIFY_PY FR_COEFFICIENTS_TXT CERTIFICATE_JSON**. STOCK_JS is the exact **computations/three-original-pattern-blocks/verify.js** at **d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e** (13,361 bytes, SHA-256 **80571d6e80b3860f414114492dea08ca07c07ae821c02c2e1538416a657351e6**), FO_VERIFY_PY the accepted ordinary overlap checker (17,396 bytes, **0783165f91bc5bba82cad50e38c63a38149e40750d97dbb7b9f3ccba97f7acf5**), and FR_COEFFICIENTS_TXT the new accepted FR 512-row literal (16,350 bytes, **b2ac58f05e987c4a2b5952bf2b8ebe19d427046cbe2a083ba042d3956b9e2f6d**). CERTIFICATE_JSON is the sibling file (12,530 bytes, **6ffc601acd4a22585e80e2239d7fda945d7396243f62c8087a03b7ae54587624**), with three arrays of triples consisting of the restored address, a prime or zero for no old sheet, and the obstruction names. Accepted mathematical and computational inputs are AP26B.2 (raw bases), AP26J.3 (actual old paid blocks and original offer tensor), AP26M.3b (held clip), FO (frozen new allocation, permissions and prime selectors), and FR (actual 180-name graph). The exact conditional rank argument and inclusion-minimality certificate are this note's result.

## Editorial scope and navigation

Together with the other two FU notes, the accepted interval is **[167,179]** for the measured fixed original roster and the retained clip. The finite-prime lower is ordinary and independent of price. The 180-name result is inclusion-minimality for the old masks, not a global lower; the paid 179 witness exchanges permissions rather than deleting a subset. None of the three results settles the optimum, a native real metric, or a comparison uniform across unrestricted moving overlaps. Exact replay notes and all operands land together under `computations/original-paid-roster-support-gap/`.

- [AP27FO: the marked lower benchmark and its original sheets](the-marked-old-support-rank-debit-on-the-new-paid-roster.md#2-necessary-literal-two-prime-moves-and-the-exact-middle-mask-constraint).
- [AP27FR: the actual 180-name graph](independent-literal-paid-unit-on-the-180-original-permissions.md#2-a-512-row-exact-certificate).
- [Original AP26B.2: local integral sheet bases](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md#1-the-actual-two-physical-bands).
- [FU: the global finite-prime lower on the fixed roster](three-prime-support-lower-167.md#2-middle-block-71-impossible-then-72-impossible).
- [FU: entering a new name allows two old permissions to leave](single-exchange-paid-ordinary-unit.md#1-one-nonnested-change-of-the-actual-support).
