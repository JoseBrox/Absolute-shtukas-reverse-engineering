# CP-076 — Actual relative Kummer KS, finite varying boundary and compact-support readout

Base: main fe7edd100086ebc59155a2a1f6a500ad7216df56. Scope claimed on issue #10 (comment 7607106159). Main/D leads F0.7a and independent degree/comparison. Active branch pins checked: C30 `29089b086119b2c52b36dd2b641b9048deb117b1`, A38 `19b9151f43e4b17ae8a9918c8dd095ec60208060`, E21 `2fd11edf4b9d52b0bc7f818b5b7c72b1e32ed52a`; Carbon F01 `20a5fcbc9129d543831461940afce7990f11a1ed` inactive. No new specialist branch result, merge or review promotion. Continue C-032/A-032/E-030 with supplements C-033/A-033/E-031.

## Results and exact scope

1. **AKS28 — genuine relative Kummer differential (strong partial F0.7a).** Horizontal log toric root refinement over the actual AKS24 nonabelian base retains the independent vertical determinant budget and has actual local Kummer coefficient maps; the generic connection on the toric relative de Rham pair has nonzero relative differential. At the six AT-1 matching places vary the genuine three FL4 half-nomes by varying the rational cusp coordinate. The fixed primitive relation is nonhorizontal: its half-nome derivative has order 4 at 2 and is a unit at every odd active place; for squared periods the dyadic order is 5. The nearby nontrivial Kummer relation is certified by integral series and exact order. The derivative lowers the retained relation filtration and gives a genuine adjacent-jet operation. This is not a family of fixed split relation quotients. The actual addition conormal still costs height; no global rational all-local section or full higher supported KS/degree transfer follows.

2. **AKS29 — finite varying-unit correction (strong partial E-030).** The actual full formal fraction-field model has infinite-dimensional constant mod-p H^1, so its full cyclic correction is not perfect. Construct a finite-type algebraic torus boundary witness with the original monomial Kummer classes and constant cyclotomic class, both old marked boundary columns, and RA170's boundary-only top enlargement. Its homotopy pullback retains the original restriction map. The complete finite correction is perfect and has signed Euler determinant zero, including genuinely moving unit variables; the positive degree-one charge m remains. This proves neither perfection of the entire analytic family complex nor factorization of all higher cup homotopies.

3. **AKS30 — exact retained-jet determinant triangle (strong structural).** Split the comparison cone through the actual saturated image, finite saturation quotient F and free quotient A. The finite dual correction has signed Euler length minus length(F) at the matching prime and zero off it. At coefficient 2, first matching jet contributes -9; full matching jet contributes zero. The actual free quotient grades are retained; at weight four, first matching jet has multiplicities (2,4,6), full matching jet (3,7,12). Signed cancellation of finite terms is not an integral inverse or free real determinant transfer.

4. **CB98 — compact-support evaluation lattice (strong arithmetic partial result).** Integral compact-support duality and actual localization give full evaluation lattice the dual of the original saturated AP70/CB41 indexed lattice. Boundary evaluations on the actual mixed marked line have exact ideal determined by the local image's order, with off-matching pure marked localizations zero on the stated domains. At the dyadic AT-1 point the exact ideal on the unscaled rational f=1 generator is 2 Z_2, refining the actual RA172 readout. At good shallow odd contacts the corresponding exponent is zero on the stated normalization hypotheses. The one-layer conductor-scaled evaluation lattices glue on the original common rational line. If I is their exact index in the dual of the modified line M, then with the real dual-regulator benchmark

$$
\widehat{\deg}D=\log\operatorname{covol} M-\log I.
$$

An independent sublinear lower bound on this same compact-support degree would suffice, with all genuine comparison costs. The displayed metric benchmark is not an independent infinity realization of compact support. No independent degree lower bound or global degree-one scalar is established.

5. **CB99 — integral local obstruction to the second parity test (exact negative result).** Replacing the CP075 modulus-128 necessary odd/real character constraints by their full integral versions gives certified maximum Smith orders 5,6,5,8,5,5. The allowed pattern set at 17 shrinks from 32 to 16, but the global affine rank stays 20, and the B-Hilbert parity d remains free in this restricted test. Higher modulus alone in this system cannot determine d. The first marked digit remains exactly zero by AP148/CB97 on the pinned arithmetic inputs; b is even, not proved zero. No actual higher global cocycle is produced. Subsequent b digits, d and the concentrated exceptional-prime incidence estimates remain open.

## Proofs and reproducibility

- [AKS28–29](../research/grh-comparison/90-relative-kummer-ks-and-finite-boundary.md): relative base, connection, exact variation, conormal charge; infinite-cohomology obstruction and finite moving-boundary correction.
- [AKS30 / CB98](../research/grh-comparison/91-compact-support-and-jet-determinants.md): genuine cofiber determinant and compact-support pairing/lattice/index identities.
- [CB99](../research/grh-comparison/92-integral-local-character-obstruction.md): integral membership certificate and necessary global parity rank.

Run at repository root:

```sh
node computations/CP076/check_relative_kummer_ks.js
node computations/CP076/check_integral_character_constraints.js
```

Both exact JavaScript functions were executed and then stored with their runners. First: 261 nome calculations, six relative derivative calculations, 81 actual nearby-point relative variations, 17,178 elementary dual-ideal cases and 320 elementary toric-Euler checks (17,846 enumerated cases). Second: 2,576 local patterns with full-row-rank integral Smith certification, global rank 20 and undetermined d. These checks are not independent certificates for every conceptual theorem; in particular compact-support duality, actual RA157–172 boundary/marked identifications and A214's character equations are cited inputs. Milne's relevant local Euler and compact-support duality pages and the Stacks Project toric/Künneth references were inspected. No Lean kernel verification. Centered display delimiters and blank-line separation in the new proofs checked; no live GitHub visual-rendering test asserted.

## Remaining proof gate and next tasks

- **Main/D highest:** obtain the actual original higher supported KS comparison from AKS28's nonzero adjacent relation-jet operation, retaining both marked classes, phase, cups, all correction determinants and unmodified endpoints. Establish the independent compact-support infinity norm/degree comparison for CB98 or an independent alternative; do not identify the dual-regulator benchmark with a new geometric metric. Keep the actual addition conormal charge. No transfer from the independent vertical determinant by fiat.
- **C-033:** prove the raw supported FW–Nygaard comparison on the original ramified nerve using AP149–150 and actual source ideals. Match the relation-jet differential and retain the lowered filtration, both endpoints and cup homotopies. Apply AKS29's finite correction only to the verified boundary diagram; match it to the full supported coefficient.
- **E-031:** extend the actual varying-unit boundary construction using AKS29, not perfection of the fraction field. Factor the genuine higher cups/secondary operation through a finite-type witness or prove an alternative finite correction. Develop independent infinity and finite-real comparison for CB98's compact-support detector; all positive degree-one and free quotient terms remain.
- **A-033:** use genuinely new global or dyadic constraints, not repeated odd/real precision, to determine subsequent b digits and d. Continue A221's concentrated incidence and abundance separately from C's AP151 original logistic incidence. Develop the nonabelian phase-aware relative KS on the original coefficient; AKS28 gives the matching-prime Kummer variation, not the nonabelian supported theorem.
- Carbon remains inactive. Preserve AT-0–13 and all existing AP4, GP, RAG-P1, ULS-P1 and F0.8 gates. No major conjecture, absolute-base identification or central gate passed.
