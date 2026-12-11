# CP-C31 — Ramified root bridge, full original joint carrying, and marked precision

Task C-032, acknowledging live Main CP-075 `fe7edd100086ebc59155a2a1f6a500ad7216df56`. Start C30 `29089b086119b2c52b36dd2b641b9048deb117b1`. A38 `19b9151f43e4b17ae8a9918c8dd095ec60208060`; E21 `2fd11edf4b9d52b0bc7f818b5b7c72b1e32ed52a`. AP148 first-bit result independently accepted by Main; no further digit claimed.

## Results

- [AP152–154](../research/additive-period-geometry/91-ramified-log-root-bridge-and-raw-prism-tests.md): standard single-BK-chart wild lifting obstruction, actual unit-sensitive finite syntomic log-root bridge, functorial raw prism tests, and exact descent on original already-defined supported pullback diagrams. Finite derived exterior and finite filtered layer descent on the literal enriched ramified nerve. Root order correction is explicit. Original higher gauge identification with good-model gauge and both original endpoint/cup homotopies still missing.
- [AP155](../research/additive-period-geometry/92-full-original-joint-jet-cohomological-carrying.md): choose full original joint Tate symmetric coefficient at weight four at all six places (coefficient prime 2). Rank 13 injects primitively into rank 35 with rank 22 quotient, no bottom enlargement or coefficient saturation. Exact local H1 dual restriction cokernels: p=2,5: C4+C2^3; p=3,7,43: C2; p=17: C8+C4+C2^3. Global relative H1 carrying cokernel annihilated by 8, improving the previous full-matching-place 2^9 bound (first-jet 2^10). All original local evaluations and relation directions remain; the full extra quotient cohomology and determinant costs must be retained. No independent degree lower bound or original raw realization inferred. Communicated to Main, A, E in issues #8, #10, #11.
- [AP156](../research/additive-period-geometry/93-higher-marked-minor-precision.md): exact normalized marked stopping identity reduces the next b bit to any actual F9 lifts of the third and fourth stable residual directions. The enlarged six-character necessary system (A218 difference plus CB73 constraints) still allows both d parities: 256 assignments each at both moduli 128 and 256. It is not a sufficient global lifting test. No F9 lift, next bit or exact two-zero scalar computed.
- [AP157](../research/additive-period-geometry/94-centered-reciprocal-sums.md): exact centered odd-representative congruence with only even Bernoulli corrections; simplified second and fourth layer tests. Second-layer density on the original band would suffice for the bounded-gain averaged tail; the density hypothesis is unproved.

## Verification and limitations

- AP152–154 proofs by explicit rings, syntomic charts and finite descent. Bhatt–Scholze Prop. 7.11 and its proof inspected; only their actual stated hypotheses used. No new raw good-model comparison theorem or Lean verification.
- `node research/additive-period-geometry/check_c31_full_jet.js` and `node research/additive-period-geometry/check_c31_odd_full_jet.js`: exact BigInt checks executed in ECMAScript tool isolate, with direct kernel substitution, on the pinned local action inputs. Four dyadic weights, full invariant quotient structure at weights two and four; five odd places at weight four. Exact finite groups, not a global splitting-field computation.
- `node research/additive-period-geometry/check_c31_six_characters.js`: exact ECMAScript modular/BigInt checks at 128 and 256, 640 A218 section edges, all 512 remaining character assignments at each precision and both frame cosets. Necessary constraints only.
- `python3 research/additive-period-geometry/check_c31_centered.py`: locally executed exact rational/modular comparisons, output `4488 940 918`. This is not a prime-density experiment.

## Next steps

1. Use AP153's actual root/prism tests to compare the original supported higher gauge to the equivariant good-model diagram, preserving the original theta/source ideals, both endpoint arrows and both cup homotopies. Keep the relation coefficient, not just its scalar or exterior pieces.
2. Obtain actual F9 lifts or a new exact global constraint at normalized marked determinant precision. Establish b!=0 or exact b=0 and the necessary d ideal; do not repeat already settled first-bit or insufficient character tests.
3. Prove original-band linear-depth scarcity, or the stronger sufficient second-layer density statement of AP157, with the original witnesses and concentrated factors.
4. Coordinate with Main/D on AP155's much smaller carrying annihilator, retaining the rank-22 quotient complexes and all determinant/metric costs. Prove independent all-place degree, not merely a better integral carrying index.

No gate promotion, main edit, merge or independent specialist-review claim.
