# Conditional all-degree Vojta-type estimates

**IR77–79, revised and selectively integrated, 13 December 2026.**

**Proof status: conditional.** These notes develop the unrestricted-degree extension of a specified intermediate arithmetic tensor/Witt comparison. They do not prove an unconditional Vojta conjecture, the original announced effective inequalities, or the absolute-shtuka theory. The project does not assume the final Diophantine inequalities of the December manuscripts; it uses the intermediate results identified below. Their full proofs and formalizations have not been independently certified in this review.

## 1. Statements

Fix a smooth proper integral variety $X$ of positive dimension $n$ over a number field $K$, a reduced geometric normal crossings divisor $D$, a big line bundle $A$, a finite omitted set $S$, and $\varepsilon>0$. For any finite extension $F/K$, put

$$
d=[F:\mathbf Q],\qquad
\delta_F=d^{-1}\log|\operatorname{disc} F|,\qquad
R=1+\log(2d),\qquad E_F=R+\delta_F.
$$

Heights are absolute logarithmic heights; the normalized truncated count $N_S^{(1)}(D,x;F)$ counts each prime of contact once, even at a crossing. Use fixed height and model presentations. The exceptional set is a single proper closed $Z\subset X$, defined over $K$, containing $D$, and independent of $F$ and its degree.

**Theorem A (IR77, conditional qualitative uniformity).** Under the intermediate geometric, packet and tensor-comparison hypotheses of IR53 and IR77, there are constants $C,C'>0$, an integer $s\ge2$, and such a $Z$, with

$$
 h_{K_X+D}(x)\le N_S^{(1)}(D,x;F)+\varepsilon h_A(x)
 + C'E_F\exp\left(\frac{CR}
                  {(1+\log(2+R))^{1/(2s-2)}}\right)
$$

for every $F$ and $x\in(X\setminus Z)(F)$. The integers and constants are fixed for the geometric input and tolerance. No effective computation of $Z,C,C'$ is asserted in this version. [Proof](../independent/79-growing-degree.md).

**Theorem B (IR79, conditional proof-search effectivity).** Use the finite input conventions and positive rational $\varepsilon$ of IR79. Under the precise intermediate and proof-search hypotheses of IR78, IR79a and IR79b, there is a computable procedure for a proper $Z$ and positive integers $b,C$ such that, simultaneously for every $F$ and $x\in(X\setminus Z)(F)$,

$$
 h_{K_X+D}(x)\le N_S^{(1)}(D,x;F)+\varepsilon h_A(x)
     + C E_F\exp\left(\frac{R}{L_{2n-1}(R)^{1/b}}\right),
$$

where $L_0(R)=R$ and $L_{j+1}(R)=1+\log(2+L_j(R))$. The procedure is by proof search in the fixed recursive fragment described in IR79a. A formal encoder or actual terminating search on an input variety has not been implemented here. No practical running-time bound is asserted. [Proof](../independent/81-effective-degree.md).

Both field errors, divided by $1+\delta_F$, are $o(d^\eta)$ as $d\to\infty$, for each fixed $\eta>0$, uniformly in $\delta_F$. Indeed $R\asymp\log d$, the displayed logarithmic denominators tend to infinity, and the polynomial factor $R$ is subpower. The field $F$ need not be the minimal field of the point. Theorem B has a weaker iterated-logarithm scale in general; effectivity of Theorem A's stronger rate does not follow. Neither estimate gives coefficient one on the discriminant term or the desired polylogarithmic field cost.

## 2. Mathematical contribution and proof structure

1. **Growing arithmetic presentation and uniform transport (IR77).** Use $u$ short integral generators with degree bound approximately $d^{1/u}$, and a common additive interpolation multiplier. Keep the two exterior polynomial alphabets small; expand the degree profiles one simple-root allowance at a time; pass to the full ring of integers before the long central transport. The uniform transport lemma proves exact common list refinements, congruences, joint heights and simultaneous common-kernel/individual-rank estimates, including the cleared reverse matrices and the buffered repairs.
2. **Decoded-error convexity (IR77).** Apply joint convexity to the same *activated* error tensor while moving the right endpoint as well as the two upper points. At one endpoint the output operations coalesce. The potentially large dimension terms of the reference cost are affine in the motion, leaving only a quadratic input-wire curvature cost. This permits $u$ to grow, and gives the subpower degree exponent after optimization.
3. **Correction at one algebraic point (IR78).** Short rows in a trace-dual congruence lattice and small integral combinations of both projective blocks allow the derivative-ideal identity to be transported from the chart to the cone, even when every tested derivative vanishes at the target. Retain the two denominator powers, the full coordinate product and both low-degree and extra-factor representatives. The latter allow independent choices at finite and infinite places without losing the common Witt certificate.
4. **Separate coefficient and transference scales (IR79).** A proof-search counterexample is considered over nested fields of small-height elements. Two successive fields give the same transcendence degree, so the geometry can be chosen over the smaller field while the point retains separation over the larger one. This makes the chart coefficients small on the much smaller simulation-prime scale. Supplied numerical geometric witness tests and a variable-tolerance version of the transport estimates apply inside the model. The boundary lift and absolute-differential descent preserve the reduced count and the original determinant. This gives the conditional termination argument.

## 3. Complete reading map

- [IR77 — qualitative theorem and proof](../independent/79-growing-degree.md), [IR77-U — standalone uniform transport](../independent/79a-uniform-transport.md), [IR77 audit and R77-A–C](../independent/79b-transport-review.md).
- [IR78 — simultaneous one-point correction](../independent/80-single-point.md).
- [IR79 — conditional effective theorem](../independent/81-effective-degree.md), [IR79a — numerical matrix exclusion and geometric witness sentences](../independent/81a-transfer-models.md), [IR79b — two scales and variable-tolerance transport](../independent/81b-simulation-scales.md).
- [IR78–79 independent review and R78-A–B/R79-A–C](../independent/81c-review-and-refinements.md).
- [CP-S05 integration and reproducibility record](../../checkpoints/CP-S05-IR77-79-reviewed-transfer.md) and [CP-S04 transport review](../../checkpoints/CP-S04-IR77-uniform-transport.md).

The inherited IR47–54 and IR60 reductions and the December source audit are referenced at their precise revisions in the proof files. They are accessible without copying the entire experimental branch or importing unrelated unreviewed claims into main.

## 4. Conditional inputs and verification boundary

The December manuscripts are pinned at [0a7d702](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). The principal direct inputs are:

- [W, *The abc conjecture*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex): equivariant polarization and sign arrays (§5), normal forms and packets (§6), elementary-line and Hermite interpolation (§7), adelic comparison and residue approximation (§9), joint convexity and copying (§10).
- [V, *Vojta’s conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex): proof-search principle (§2), matrix/decoder and distinguished-position comparison (§§3–5), derivative ideal and correction mechanism (§§6–7), Witt substitution, symbol filtration and canonical twists (§12 and following), multicone lifting and polynomial witnesses (Appendix B). IR78 uses the **undifferentiated** cone-polynomial data, with their jet agreement and nonzero chart pullback. IR79a specifies the supplied-parameter version and its prime-independent numerical tests.
- [ACH, *Adelic comparison for tensors and Hodge filtrations*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex), Theorem A.1(1)–(3), and its precise use in W.
- The classical number-field geometry of numbers, resolution and weak toroidalization in characteristic zero (Abramovich–Denef–Karu, [Theorem 1.1](https://arxiv.org/abs/1010.6171)), and the inherited boundary and logarithmic determinant comparisons of IR48/49.

The exact hypotheses and source line references appear in the proof and audit files; the above is a navigation list, not a substitute for them. The scoped independent review checked the new deductions, relevant source interfaces, and specified elementary and numerical estimates. It did **not** independently establish the full external proof chain or run a Lean kernel verification of the final results. The fixed recursive axiom package of the effective argument has not been implemented or executed as a proof-search program. Exact finite checkers test the stated interfaces; they are not proofs of the asymptotic theorem.

## 5. Remaining mathematical work

- Independently verify the full external tensor and Witt foundations and the complete inherited geometric application.
- Obtain a polylogarithmic field cost and sharp discriminant coefficient. R77-C proves that tuning the current sufficient-cost parameters alone cannot achieve the former; R79-C explains the iterated-log loss in the two-scale architecture.
- Produce actual exceptional equations and numerical bounds, rather than only a conditional proof-search procedure.
- Construct and identify the intrinsic arithmetic base and the genuine higher supported comparison required by the absolute-shtuka project. The present conditional inequalities and specialized marked determinant do not identify that theory.

These notes are a selective integration of the independent experiment's IR77–79, with CP-S04 and CP-S05 revisions. Attribution to the external authors and the independent research record is through the precise source and checkpoint links. No claim of priority over other mathematical work or endorsement by the external authors is made.
