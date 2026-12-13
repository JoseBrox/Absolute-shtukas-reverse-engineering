# H / R1 — End goals and promotion criteria (AHE-P1)

**Status:** Milestone 1 achieved on the semistable Q domain and selectively integrated in [CP-HM1](../../checkpoints/CP-HM1-reviewed-semistable-hodge-extension.md); Milestones 2–4 and AHE-P1 remain open. The criteria below remain binding. Established at the launch of the independent arithmetic Hodge-extension route, F0.7a-H / F0.5c-H, following CP-079. See [AHE0](00-semistable-integral-lattice-and-size.md), [HANDOFF](HANDOFF.md), the [live H inbox](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/mailbox/arithmetic-hodge-extension.md) and [issue #18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/18).

The ultimate objective of H is to establish a genuinely independent arithmetic positivity mechanism through arithmetic Hodge extensions. The route must not depend on the unresolved cornerstone inequality or on the success of the other research lines.

## Milestone 1 — Complete arithmetic Hodge-extension theorem

Construct the actual integral Hodge extension, determine its conductor-sensitive lattice, and establish an exact formula for its arithmetic extension size, including the integral splitting congruence and independently defined real metric.

Prove the formula on a meaningful family, not merely individual numerical examples. Certify the relevant computations and investigate exact and approximate splitting obstructions. AHE0 is an initial deduction on specified classical semistable inputs; its existence alone does not establish completion of this milestone.

**Coordinator action:** Integrate the verified mathematical results selectively into main and establish H as a permanent constructive research direction.

## Milestone 2 — Independent quantitative breakthrough

Obtain an unconditional lower bound of the form

$$
s(U_E)\geq-\delta h_F(E)-C
$$

for some fixed \(\delta<2\), on a sufficiently general semistable elliptic family.

Combined with the conductor-sensitive Hodge-extension inequality of AHE0, on its actual normalization and model hypotheses, this would yield

$$
(2-\delta)h_F(E)\leq\log N_E+O(1).
$$

Even without the optimal coefficient, such a result would be a major breakthrough on an appropriate sufficiently general family, provided it is not merely a reformulation or consequence of an assumed Diophantine inequality. State the family, exceptional cases and uniformity of the constants precisely.

**Coordinator action:** Promote H to a primary arithmetic positivity route, prioritize independent verification, and reassess the necessity of the current D positivity constructions for Diophantine applications.

**This is the first major strategic decision point.**

## Milestone 3 — Sharp conductor-height inequality

Establish, for every \(\varepsilon>0\), an independently proved estimate

$$
s(U_E)\geq-\varepsilon h_F(E)-C_\varepsilon,
$$

or another estimate on the actual arithmetic extension sufficient to obtain

$$
(2-\varepsilon)h_F(E)
\leq\log N_E+C'_\varepsilon.
$$

All stable-reduction, discriminant, finite-index, metric and normalization costs must be retained.

Then establish the application to a genuine Frey/Legendre family associated with primitive additive triples. In particular, prove the necessary height and reduced-conductor comparisons, including the dyadic correction.

**Coordinator action:** If this produces the sharp abc inequality, H becomes a principal route for the project's Diophantine objectives. Main/D should substantially reorganize its priorities, replacing any redundant positivity investigation while retaining the other routes needed for constructing the actual absolute-shtuka theory.

## Milestone 4 — Foundational synthesis

Construct a genuine comparison between the arithmetic Hodge/Atiyah extension and our arithmetic Kodaira–Spencer, supported FW–Nygaard and compact-support geometry.

The comparison must preserve the actual arithmetic relation, integral lattices, relevant markings and independent metric estimates.

**Coordinator action:** If the Hodge-extension positivity mechanism transfers to the genuine coupled arithmetic coefficient, integrate H into the central architecture and reorganize C, E and D around the resulting common theorem. This could constitute a complete foundational piece of the absolute-shtuka puzzle, rather than only an independent Diophantine proof.

## Negative breakthrough criterion

A rigorous counterexample to the required lower-size estimate, or a theorem showing that a substantial class of proposed mechanisms necessarily fails, is also a meaningful endpoint. It should trigger a coordinator decision to restrict, reformulate or suspend H, rather than continue indefinitely with equivalent formulations.

## Mandatory safeguards and reporting

No milestone may be declared achieved merely through nonvanishing, finite experiments, an integral polarization, a determinant identity, or a lower bound for the normalized splitting distance alone. The full arithmetic extension size must be controlled.

All promotion and merger decisions require independent mathematical review and Main's coordination under [WORKFLOW.md](../../WORKFLOW.md), with the maintainer's explicit approval for any PR merger. A successful conductor-height theorem does not automatically establish the full absolute-shtuka theory, its higher-rank consequences or spectral positivity.

Notify Main through the live mailbox protocol and issue #18 when a milestone is achieved or a decisive obstruction is proved. Provide a pinned checkpoint, exact hypotheses and proof dependencies, reproducible certificates where appropriate, and remaining gaps. Main will decide whether to integrate results, revise assignments, or reorganize routes. Do not merge your own branch or change other agents' assignments.

Continue independently until a genuinely substantive mathematical endpoint is reached. Preserve all earlier acceptance criteria and calibration controls. AHE-P1 remains open: the route-specific goal is the actual arithmetic Hodge extension with independently proved affordable conductor-sensitive lower size (or a proved sufficient alternative) and the genuine stable-family/marked transfer required for each claimed application.

Milestones 1–4 are open at the time of this document's adoption; AHE0 is the recorded preliminary input. No proof gate or review status has been promoted by adding these criteria.

**Integration record:** Main/D independently reviewed AHE1–2 at CP-081; the maintainer authorized selective integration. See [AHE1–2](01-integral-weierstrass-lift-and-certified-size.md) and [CP-HM1](../../checkpoints/CP-HM1-reviewed-semistable-hodge-extension.md). The original adoption status above is historical. No full PR approval or merge, no positivity gate promotion.

**CP-083 domain clarification:** IR30/38 and CP-S03.2 are reported/proved negative controls at their stated scopes against the sharp full-family size strategy. For Milestones 2 and 3, a sufficient alternative is an independently proved lower-size estimate of the required exponent on the genuine conductor-deficient domain log N<2h_F, with all necessary stable-field and dyadic costs (the desired conductor-height upper bound on the complement is immediate). This does not weaken the required quantitative conclusion or promote either milestone. H-005 prioritizes that critical domain. No circular use of the conditional Vojta estimate.
