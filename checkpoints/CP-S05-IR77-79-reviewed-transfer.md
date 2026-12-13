# CP-S05 — Reviewed conditional all-degree comparison (IR77–79)

**Scope:** BN-01, BN-02, BN-09, BN-11; F0.5d/F0.6. Explicit maintainer request for a critical audit, repairs, improvements and selective publication on main. Reviewed main input ffcbb5ce06dc9b6d677cad3ab1ce781c38e8ea96; experiment IR78–79 at 328e472550620b4750ca10b53ce7845e4556503f; original IR77 270534f7fbd422b7e55f006fb1e8a28285e9fc56; transport revision CP-S04 at 63679bc25af7ac9bec56a34cf0945f17eefb551d. Acknowledge the S-004 independent audit remit and the new explicit maintainer directive. This is a focused serial publication, not a merge of the independent experiment.

**Public entry:** [Conditional all-degree Vojta-type estimates](../research/all-degree-vojta/README.md).

## Results and changes

1. Selectively integrate [IR77](../research/independent/79-growing-degree.md) and [IR77-U](../research/independent/79a-uniform-transport.md), with the CP-S04 fixes and R77-A–C improvements. The shared indexed transport, joint height, integral simulation and simultaneous rank conditions are explicit. IR77 remains a conditional qualitative all-field estimate.
2. [IR78](../research/independent/80-single-point.md): verify the two-denominator chart-to-cone correction, short-row nonvanishing, preservation of factors and common jets, uniform degree cutoff, and signed saving with local omitted pairs. R78-A gives a standalone quantitative trace-dual short-row bound with projective relation height; R78-B replaces homogeneous-parameter saturation by finite avoidance at the fixed elimination degree.
3. [IR79a](../research/independent/81a-transfer-models.md): revise the prime-independent geometric witness tests. R79-A replaces the factorial-sized moment constant by a quadratic dimension factor and gives the exact maximum mesh sum at p=2. R79-B clarifies the fixed recursive fragment and finite-reflection proof-search convention, without assuming uniform internal soundness of unrestricted ZFC.
4. [IR79b](../research/independent/81b-simulation-scales.md): explicitly invoke the standalone IR77-U elementary construction with the new variable-tolerance estimates, not the fixed-tolerance parameter lemma outside its scope; retain the chart coefficient cost, exact shared lists, cleared reverse paths and all simulation congruences. Apply the sharper interpolation bound and finite avoidance.
5. [IR79](../research/independent/81-effective-degree.md): verify both bounded- and unbounded-degree scale regimes, adjacent transcendence-degree equality, the full local boundary minimum, the countable type for the auxiliary boundary perturbation and the absolute-differential determinant transfer after dimension descent. Clarify the computability claim and retain the conditional inputs. R79-C explains a limit of the iterated-logarithm scale scheme.

[Full mathematical audit and proofs of the refinements](../research/independent/81c-review-and-refinements.md).

## Actual verification

- The CP-S04 Python/SymPy checker was rerun for this publication with Python 3.13.5, SymPy 1.14.0, assertions enabled. Source and expected output in [computations/CP-S04](../computations/CP-S04/check_ir77_review.py). The same output as the previous verified run was obtained.
- CP-S04's shared-list and repair checker was previously executed on the pinned review branch; 175 symbolic refinements, 168 congruence cases, 320 discrepancy compositions and 64 simultaneous kernel tests. Its exact source and output are retained.
- The new deterministic [CP-S05 checker](../computations/CP-S05/check_ir78_79.js), using exact BigInt integer and rational arithmetic, was executed in the available JS runtime. Run `node computations/CP-S05/check_ir78_79.js`. [Exact output](../computations/CP-S05/check_ir78_79-output.txt). It checks 56 two-denominator character jets (Witt lengths 2–4), 56 nonunit denominator identities, including 45 examples distinguishing the omitted scaling control, 128 exact simplex moment cases, 300 mesh sums, 390 rational short-row lattices and 800 quadratic trace-dual membership cases.
- The original experiment's IR77, IR78 and IR79 checker sources and their original checkpoint reports are retained as reproducibility material. Those original checkers were not all independently rerun in this session. The new tests are independent checks of selected interfaces, not an end-to-end arithmetic tensor proof, a proof of the asymptotics, or a formal verification of the search algorithm.

## Status, dependencies and next steps

Theorem IR77.1 and IR79.1 remain conditional. The audit supports the new deductions on their stated inputs, with the precise remaining dependency requirements in the dossier and the proof notes. The complete proofs of the external December tensor functional, Witt-packet machinery, canonical twists and geometric witness inputs, their formalizations, and the complete inherited transfer require further independent verification. The finite-presentation and fixed recursive axiom-package convention is part of the proof-search hypothesis. No concrete terminating proof search, explicit exceptional equation or practical numerical bound has been produced here. No final Diophantine inequality is used as a premise.

Publication is not promotion to an unconditional P0 result. The qualitative and conditional effective field losses are subpower in the degree, not the desired polylogarithmic loss or sharp discriminant term. BN-11 remains open; the intrinsic base and same-object marked comparison remain open. No operative assignment, independent branch, or PR approval/merge is changed.

The decisive next checks are the full external intermediate proof chain, the formal encoding of the effective argument, and a genuinely new transport or small-chart mechanism for the polylogarithmic degree budget.
