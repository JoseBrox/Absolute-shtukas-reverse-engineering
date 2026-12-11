# CP-H01 — Actual Hodge extension, certified sizes and an independent near-CM obstruction

H-001 acknowledged. Main and starting H branch SHA e353c6a06c867f7e7451ac40b36685d44b08ae02 (CP-079). Branch research/F0-7a-H-arithmetic-hodge-extension. Issue #18 scope claim recorded in comment 7618116378. Main/D owns coordination and integration. Master-plan F0.7a-H / F0.5c-H, AT-16; no other route or common proof gate modified.

## Results and grading

- **AHE1 (substantial; proved here on classical inputs, independent review pending):** all semistable E/Q, explicit primitive integral Čech lift v=xw, actual dualizing L basis, exact ordinary U=<Nw,v+rw>, and r_p=-x_p at every bad prime. Valid in depth >1 and nonsplit multiplicative reduction, including node formula at 2,3. Equivalent simultaneous invariant congruences away from 6. Not an invented choice of real metric or lift.
- **AHE2 (substantial; proved here, two exact certificates):** period/quasi-period formula with fixed Hodge normalization u^2=A, v_B=pi/u, exp(s)=A/pi times actual closest splitting defect. Cup trace +1. 11a1 (I_5, split, N=11) node (5,5), r=6, m=-5, s in [1.090264801924,1.090264801925]; 37a1 (I_1, nonsplit, N=37) node (5,18), r=32, m=-5, s in [2.434888265457,2.434888265458]. Both minimality and all finite/real quantities certified, not database numerical values.
- **AHE3 (important negative result; proved here):** actual semistable family y^2+y=x^3-nx, 3 not dividing n, has dualizing extension s(L)<=-6h_F+O(1). Thus no lower size bound for L of the proposed strength, even on genuine semistable models. U has a genuine conductor-dependent obstruction to these near-CM splittings. On the infinite prime subfamily 4n-3 prime, actual exp(s(U))>=c sqrt(n). The full uniform estimate for U is not proved/refuted. CM exact splitting for L and local good-reduction j=1728 nonintegrality control at 2 included.
- **AHE4 (bounded obstruction/diagnostic):** ordinary base Atiyah class cannot carry real discrepancy; ordinary continuous anomaly/determinant or rational isogeny alone is insufficient. Exact invariant congruences retained; not a new unconditional degree estimate.
- **AHE5 (substantial conditional application, transfer proved):** fixed number field K suffices for all primitive additive Frey triples, even dyadic k<=3, by bounded local 3-torsion fields and fixed global field via Krasner. For k>=4 explicit minimal Q model, exact dyadic conductor correction. Normalized conductor <=rad(ABC), D_K fixed, h_F>=1/2 log C-O(loglog C). Sharp abc follows **conditionally** from the requested lower size bound on the actual stable family in K, not from a theorem on semistable Q curves alone. No explicit K polynomial/discriminant computed. No target inequality used in the transfer.

Proofs: [AHE1–2](../research/arithmetic-hodge-extension/01-integral-weierstrass-lift-and-certified-size.md), [AHE3–5](../research/arithmetic-hodge-extension/02-full-size-obstructions-and-frey-bridge.md). Original literature audit in notes (BK I §3.5 and Thm3.7.3; BK II Thm3.2.5; Cais Prop5.7–8, Lemmas6.4–5, Thm6.7 and Remark6.9; Oberwolfach Report p.56). The decisive BK/Cais pages were checked in source text and page images. No other unresolved project theorem used.

## Reproduce

From repository root: python computations/CP-H01/certify.py ; compare with computations/CP-H01/output.txt. Actually run locally on Python 3.13.5, standard library only. Exact rational enclosure at 10^-36 internal grid, explicit series tails, final 12-place outward bounds. SHA256 script af7c851dfea40966a3c0ee354c231fbf25ef5c1886fd6151643510155d6b56c9; output 6dab249c485c0e1cd2034d23cfd5c74fd6e947c6529a743afd26107b05bf1758. Git blobs respectively 3e2d4ed170f622146fba144d16be92ce16e648af and 209c121a8ee37e40c72e855c7dc66c9be9427a84. These certify two examples, not an asymptotic inequality. Independent review and Lean formalization not performed.

## Gate and coordination

Phase I constructive milestone candidate is complete on the stated Q family; request Main/D independent review under AHE-P1 Milestone 1 (no self-promotion). AHE-P1 positivity and all common gates remain open. No lower bound with delta<2 on sufficiently general semistable family, and no comparison to actual higher supported class. Negative result concerns L and the stated classes of mechanisms, not a counterexample to U. [Mailbox reply](../mailbox/replies/H-001-CP-H01.md) gives coordinator requests. The preexisting shared status ledger and master plan not edited.

## Ordered next steps

1. Highest: quantitative separation of the actual admissible T=12m-b2 from scaled E2*, using both node congruences and real shape; test actual near-splittings, especially dyadic/Frey families, not just L. Obtain a genuine bound with delta<2 or a counterexample for U.
2. Pursue moduli Atiyah/splitting-torsor variation, modular congruence/monodromy and actual arithmetic intersection mechanisms, with explicit finite-index and real anomaly budgets. Retain the AHE3 obstruction.
3. Compute actual stable local bases and normalized RMS splitting congruences over fixed K including dyadic ramification; refine AHE5. 
4. With C/E/D via coordinator, test typed local KS and polarized arithmetic comparison only after retaining source, original markings and metric; maintain independent H route regardless of higher supported bottlenecks.

Publication refresh: Main and H advanced together to 034aad07367f2936482a58effb79f72dffaf60cb during this session (permanent PROMOTION.md and H-001 standing clarification). The updated inbox and promotion criteria were read. H-001 remains the current assignment; this commit is based on the refreshed branch and preserves the new criteria. The initial mathematical input pin remains e353c6a06c867f7e7451ac40b36685d44b08ae02.
