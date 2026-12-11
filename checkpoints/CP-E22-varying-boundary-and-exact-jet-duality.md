# CP-E22 — Varying boundary, actual log p-divisible coefficient, exact joint duality

Specialist checkpoint F0.5c-E / RAG. Base E21 `2fd11edf4b9d52b0bc7f818b5b7c72b1e32ed52a`. Main start CP-075 `fe7edd100086ebc59155a2a1f6a500ad7216df56`, C30 `29089b086119b2c52b36dd2b641b9048deb117b1`, A38 `19b9151f43e4b17ae8a9918c8dd095ec60208060`. E-030, C-032/A-032, AT-12 acknowledged. Scope recorded on issue #11 comment 7607233256. During the work Main advanced independently to CP-076 `dd50e4b451912048d4f1bec251647048728e47d7`; read its checkpoint and acknowledge the overlapping AKS29/CB98 results and the E-031/AT-13 interface. No Main modification or gate promotion.

## Results and exact scope

1. **RA174 — partial highest-priority comparison.** Identify the actual RA173 unit-sensitive root groups with the finite torsion of the corresponding logarithmic 1-motive, retaining all three original periods and transition laws. Apply the log-prismatic Dieudonné comparison on its actual saturated log-DVR site. Ordinary symmetric powers of the resulting joint coefficient carry the original inclusions; on supported diagrams already admitting the specified scalar ideal/Frobenius maps one can carry them with the genuine tensor maps. The actual two-top mixed extensions have their separate fixed-fiber realization. The literal raw overlap and root-action overlap are not equal: a homogeneous character a has minimal forward and inverse z-exponents a and N-a for the nonzero character, giving the explicit coordinate-algebra budgets. Retain the AP149/150 wild nonabelian obstruction. The equality of the original raw higher supported FW–Nygaard complexes, both genuine endpoint maps, and their full theta/source/cup diagram has **not** been established.

2. **RA175 — varying-unit finite perfect correction and exact line index.** The entire varying analytic fraction-field correction is not perfect (infinite constant finite-coefficient H^1). On the arithmetic series family of RA84, take the ring Q_p[u^±1][[t]][1/t], not its fraction field. The positive-order finite theta-moment terms disappear by actual t-adic roots on their finite row algebras; the monomial, cyclotomic and relative-unit boundary terms survive. Rigidity, purity and the ordered Kummer cups give a genuine cochain splitting into four shifted finite local-field complexes. Its total signed Euler length is zero, with the varying unit retained. Under the good-normalization odd hypotheses and nonzero cyclotomic boundary, the actual distinguished marked-line integral images before/after the boundary-top modification are p^n Z_p and p Z_p, where n is the original contact order. Their index is p^(n-1), not zero. Thus no rank-one cost is erased by the full determinant cancellation. The containing global family complexes have not been proved perfect. This independently developed ring-level construction overlaps Main CP-076/AKS29, which uses a finite-type boundary witness and a homotopy pullback; we credit the overlap rather than counting two independent solutions of the same gate.

3. **RA176 — exact exceptional integral comparison on the full joint coefficient.** On AT-1 (96/215), ordinary weight four, retain the original rank-13 common-bottom coefficient inside the full unmodified rank-35 symmetric power. The inclusion is primitive, including at the off-coefficient primes with unit phases; the free mixed-monomial quotient of rank 22 is retained. Integral Tate duality computes the entire local H^1 restriction cokernel through the finite invariants of the quotient and the full coefficient. Exact generator arithmetic including the matching dyadic translations gives:
   - Matching coefficient/residue primes 2,3,5,7,17,43: nonzero Smith exponents respectively (1,1,1,2), (1), empty, empty, empty, empty.
   - Coefficient 2, odd residues 3,5,7,17,43: (1), (1,1,1,2), (1), (1,1,1,2,3), (1).
   - The global relative H^1 comparison of AKS27 with these full coefficients has cokernel killed by 8 at coefficient 2. This is a bound on the actual H^1 comparison, not on all degrees of its cone.
   This is a cheaper **alternative** to exceptional compression, not the exact old RA171 smaller-quotient adjustment ideal. The rank and metric costs of the extra directions remain. It is not a uniform assertion for every triple or a proof of the horizontal supported comparison.

4. **RA177 — common indexed compact-support detector.** The actual global two-top extension AP70 has common indexed line Q. Integral compact-support duality gives its degree-two evaluation image exactly (Q_l^0)^*; at an active nonzero local indexed map the boundary-origin image is (Q_p^loc)^*, with exact index [Q_p^loc:Q_p^0]. These are the actual mixed lattices. The common indexed quotient is genuine at all coefficient primes, not a simultaneous identification of the ambient cohomology groups. This independently overlaps CP-076/CB98; credit its exact dyadic evaluation and signed determinant benchmark, which are not newly computed here. The real dual-regulator norm only dualizes the original determinant. The tempting independently unit-metrized f-dual target has forward cost at least h-log R_* - O(log(2+h)), by CB41 and the product formula. No independent affordable finite-real transfer has been obtained.

5. **Global degree-one arithmetic status.** CP-075/CB97 proves the first canonical digit is zero, not exact b=0. CP-076/CB99 shows the stronger integral local character constraints still leave d free. No new higher global cocycle or exact two-zero scalar is claimed here.

## Proof files and executable verification

- [RA174](../research/relative-addition-geometry/63-log-dieudonne-and-raw-nerve.md)
- [RA175](../research/relative-addition-geometry/64-varying-formal-boundary-determinant.md)
- [RA176](../research/relative-addition-geometry/65-exact-full-jet-dual-adjustments.md)
- [RA177](../research/relative-addition-geometry/66-common-compact-support-detector.md)

Run from repository root:

    node research/relative-addition-geometry/check_e22_full_jet_invariants.js

The exact JS computation was executed in the connector's isolated ECMAScript runtime; its stored source is the executed function with its runner. It checks the actual AT-1 inverse-nome and unit-phase columns, modular kernel generators, quotient orders and elementary divisors. 1653 generator rows and 320 exhaustive small modular-kernel tests; the exact length tables are in RA176. The precision bounds are proved, not inferred from stabilization. This is not a Lean certificate, a full arithmetic-cohomology solver, or verification of every geometric comparison theorem. The log Dieudonné, ordinary purity/rigidity and fixed-S duality inputs are used only at their stated scopes. Independent mathematical review remains pending.

## Next priorities

1. Highest: compare the actual original raw higher supported FW–Nygaard diagrams with RA174's saturated realization, preserving both unmodified Frobenius endpoints, both theta/source ideals, the adjacent relation-jet differential of AKS28, nonabelian dyadic inertia and genuine higher cup homotopies.
2. Factor the genuine higher secondary/cup operation through a verified finite boundary witness (RA175 or AKS29). Compare the complete finite determinant with the marked line, without dropping the positive degree-one charge or free quotient.
3. Extend the exact integral duality comparison beyond AT-1, and determine the exceptional smaller compressed RA171 ideals if needed. Carry the genuine CB95/A214 global higher-digit problem beyond the necessary local constraints; do not identify compact-support evaluation with a global H^1 solution.
4. Obtain an independent lower bound on the same supported arithmetic object with a genuine independent infinity metric and affordable one-sided comparison. Retain every compensation cost.

**RAG-P1 remains unmet.** No Main edits or specialist merge. No claim of AP4 or a central gate.
