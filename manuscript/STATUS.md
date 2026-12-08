# Claim and proof status ledger

Vocabulary:
- **Known:** established background with a suitable reference.
- **Proved here:** a complete mathematical argument is written here; independent review and formal verification are separate fields.
- **Conditional:** deduced from explicitly named assumptions. Not part of the unconditional P0 proof.
- **Experimental:** finite or numerical evidence only.
- **Open:** no proof, or a gap remains.
- **Refuted / obstruction:** a counterexample or limitation of a precisely stated proposal.

| Claim ID | Claim | Status | Evidence / review |
| --- | --- | --- | --- |
| C1 | Cyclotomic modification category and Tate objects | Proved here (elementary) | Ch. 1; independent review pending |
| C2 | Divided q-jet and orbit vanishing identity | Proved here (elementary) | Ch. 1; independent review pending |
| C3 | Thickened prime-power layer gluing, exact index | Proved here | Ch. 1; 17 finite exact checks; independent review pending |
| C4 | Reduced support is not a multiplicative Tate cocycle | Proved here | Ch. 1 |
| L1 | Marked-line calibration of height and radical | Proved here (elementary) | Ch. 2 |
| L2 | One-layer local Frobenius defect and jet index | Proved here (elementary) | Ch. 2 |
| L3 | Logarithmic different identity, tower defects | Proved here | Ch. 2 |
| G1 | Rational adelic determinant minimization | Proved here | Ch. 3 |
| G2 | Bare interpolation criterion equivalent to abc | Proved here (equivalence, not abc) | Ch. 3 |
| E1 | Explicit normalized genus-one discs and finite good-reduction calibration | Proved here (coefficient bound, not conductor bound) | Ch. 5 |
| E2 | Archimedean pluriform estimate on an embedded disc | Proved here (elementary) | Ch. 5 |
| M1 | Arbitrary-positive-genus normalized marked discs at smooth separated reduction | Proved here (standard relative Riemann–Roch construction) | Ch. 6 |
| M2 | Effective small marked discs from explicit implicit presentations | Proved here | Ch. 6; model-dependent constants |
| M3 | Bounded consecutive Laurent pole orders imply embedded complex subdisc and mark avoidance | Proved here | Ch. 6; uniform radius 1/8 |
| F0.5 | Intrinsic comparison and positivity | Open | Ch. 3; partial calibration in Chs. 5–6 |
| F0.7 | Nonabelian descent | Open; obstruction to naive model | Ch. 4 |
| F0.8 | Actual L-function trace formula | Open | Ch. 4 |
| D1 | Vojta-to-abc deduction | Conditional | Consequences/height-deductions |
| D2 | Explicit S-unit estimate | Conditional | Consequences/height-deductions |
| D5 | ERH + Artin implications | Conditional on inputs | Consequences/analytic |
| A3 | Greedy prime-assignment bounds | Conditional and elementary reductions | Consequences/greedy-primes |
| A4 | Explicit fixed-sextic height bound | Conditional | Consequences/diophantine-integers |

No major conjecture is independently established in this initial record. No Lean kernel verification has been performed. The elementary proofs are not asserted to be novel. The current guide and master plan reflect this status.
