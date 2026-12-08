# Research handoff — Relative Addition Geometry (RAG)

**Track F0.5c-E**, supporting F0.7 and, only after separate realization results, F0.8. Dedicated independent investigation, coordinated with the primary C/D arithmetic comparison and A's nonabelian relative comparison. [Issue #11](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/11).

**Working branch:** research/F0-5c-E-relative-addition-geometry

**Research folder:** research/relative-addition-geometry/

**Mailbox:** main:mailbox/relative-addition-geometry.md, starting with E-001. Before every session fetch main and read the live [mailbox index](../../mailbox/README.md), E inbox, and the current C and A inboxes; do not rely on an outdated copy of this handoff. Read AGENTS.md, WORKFLOW.md, MASTER_PLAN.md and manuscript/STATUS.md. Record the pinned main and starting branch SHA, acknowledge the message ID, and publish branch-local checkpoints CP-E01, CP-E02, etc., with exact theorem IDs, assumptions, proofs or counterexamples, actual verification and a precise next subgoal. Coordinate on issue #11; keep the branch independent, no self-approval or merge.

## 1. Objective and priority

Investigate the relative geometry of two additions on one marked metrized multiplicative structure. The motivating independent sketch proposes a relative self-product over a monoid moduli object. Our aim is to find an actual new arithmetic operation or a rigorously delimited obstruction connecting this relative geometry to C/D's existing arithmetic period objects. Do not start a parallel attempt to reprove all of Scholze's framework or to replace the productive additive-period programme. Do not identify this candidate with Alpöge's absolute shtukas. The original motivating sketch is described in the supplied handoff; its public author/title/URL is not established by that handoff, so pin the original source if available before assigning specific attribution. The public competing Lean reconstruction in [PR #1](https://github.com/jconorgrogan/statements_only/pull/1) is a separate comparison record, not evidence that the relative self-product is a definition in that file.

## 2. Source-grounded relative base

Read Peter Scholze, [Geometry and Higher Category Theory](https://people.mpim-bonn.mpg.de/scholze/Gestalten.pdf), Winter 2025/26, joint work with Germán Stefanich. Focus on Lectures VII–IX and XIII, especially the definitions of Gestalt morphisms, descent, the two distinct Conjectures 13.3 and 13.7, Proposition 13.4, Theorem 13.6 and the appendix to Lecture IX. The following scope distinctions are mandatory.

- The candidate base is precisely the non-Archimedean cyclotomic motive Gestalt
$$
X_{\rm na}=[\mathcal M_{\rm arc}(\mathbb Z^{\rm cycl})_{\rm na}]_{\rm mot},
\qquad f:X_{\rm na}\longrightarrow{\rm Mon}.
$$
Mon is not the ordinary category of multiplicative groups, nor the moduli of all abstract fields. In Lecture XIII it has additional internal geometric conditions, divisibility, zero, ultrametric compatibility and a chosen cyclotomic map from Q/Z. Verify the defining axioms, actual categorical level and base changes; separate internal objects and external realizations. Conjecture 13.7 asks for surjectivity of this map in the Gestalt sense, not a global functor choosing an addition, and not surjectivity on ordinary field-valued sets.
- The end of Lecture XIII **states** that f is 1-affine and 0-proper independently of the surjectivity conjecture; it also sketches the construction and properties of Mon (with Aoki work invoked). Record what is proved in the notes, what is announced or deferred, and what you have independently established. The restricted rational locus is specifically d(1,zeta_p)=0 after rationalizing the coefficient category. There the stated absence of maps between different Tate twists is part of the argument. Do not extrapolate to the whole integral mixed-characteristic base. Conjecture 13.3 is a different cover problem for the motive Gestalt of the arc spectrum of Z; the Habiro mod-p example in Prop. 13.4 and the rational characteristic-p theorem 13.6 have precise loci and coefficient restrictions.
- Subject to existence of the requisite limits, the research candidate is the relative homotopy self-product S_na=X_na times_Mon X_na. Its points should be interpreted via the functor of points and a specified equivalence of the underlying Mon data, not just unordered pairs of additions. Construct a valid comparison functor, or a restricted model where one exists. The Čech nerve can be considered before proving global surjectivity; recovering the target or descending arbitrary realizations requires an actual descent theorem on a specified locus.
- For kernels, check the exact six-functor conditions, including truncation, 1-étaleness, 1-properness, !-ability and Beck–Chevalley/projection formula as applicable. Definition 9.14 and Proposition 9.17 restrict the hypotheses. Do not assume the two properties asserted of f alone give arbitrary convolution or an intersection product. The notes explicitly distinguish the remaining coherence/compatibility questions.

Read Lahoti–Manam, [Cohomology theories in the moduli of ring stacks](https://arxiv.org/abs/2510.09582v3), v3 (1 Dec 2026), particularly Theorem 1.7.4 and Remarks 1.7.5–1.7.8, the characteristic-zero filtered de Rham, étale and Betti sections, and Conjectures 5.9–5.10. Their theorem is a fully faithful syntomification map with an essential-image characterization for A-algebra stacks over p-nilpotent bases, via an appropriate local underlying monoid-stack condition; it does not assert every metrized monoid has an addition, and does not identify our relative period objects with these ring stacks. The broader moduli statements have conjectural parts. Look for an applicable relative construction (e.g. the relative transmutation in Remark 1.7.7) and verify its hypotheses on an actual A/C test object. Consult the cited Aoki work by precise available version; do not use an unpublished thesis as an established proof. Compare with the pinned Habiro constructions in our F0.7.

**First categorical deliverable:** a restricted relative comparison/diagonal construction with an explicit realization functor and a precise source ledger, or a proof why the naive construction cannot be used. Do not spend the first round trying to prove all of 13.7.

## 3. Concrete marked local model (already proved benchmark)

Read [RA1–RA4](01-marked-local-model.md), developed in CP-048. At odd p write x=p^v omega(x)u(x), u in 1+p Z_p; at 2 use the sign and 1+4 Z_2. For s in p Z_p use
$$
f_s(x)=x\exp(s\log_p x),\quad f_s(0)=0,\qquad
x\oplus_s y=f_s^{-1}(f_s(x)+f_s(y)).
$$
The map is multiplicative, invertible and isometric. It transports field structure, with fixed marking of the multiplicative set. Distinct additions in that marked fiber are distinct, but all transported fields are isomorphic after forgetting the marking. Fixing every rational as an underlying marked element forces the continuous map to be identity. This is a local elementary test, **not yet a point of Mon**: Q_p is not divisible and does not carry the full cyclotomic labeling. The literal principal-unit exponent on all p-power roots of unity would also violate fixing those labels for nonzero s. Investigate a genuine compatible cyclotomic/derived realization rather than assert one by extending notation.

The exact finite and infinitesimal discrepancy laws are proved in RA2, not just the first derivative. For primitive a+b=c and odd p|abc, the derivative D_p=a log a+b log b-c log c has valuation d=v_p(abc), and the finite discrepancy f_s(a)+f_s(b)-f_s(c) has valuation v_p(s)+d. The same holds at 2 if d>=2. At 2 with d=1 move to a signed relation A+B=C with A even and B,C odd. Put w=A/(2B); the correct derivative valuation is **2 v_2(1+w)**, with infinite valuation if w=-1. The finite discrepancy adds v_2(s). Thus the family (2,2^m-1,2^m+1) shows unbounded extra dyadic valuation at contact depth 1. Do not apply a blanket depth-free dyadic division or substitute this quantity for the corrected elliptic Tate depth.

On the normalized coordinate x=a/c, H(x)=D_p/c=x log x+(1-x)log(1-x). RA3 proves the reflection and inversion laws, H'(x)=log(x)-log(1-x) and dH'(x)=dx/[x(1-x)]. Its first-order additive defect is a strict symmetric additive coboundary of x log x. The metrics already determine the contact orders, and those orders are invariant under these transported additions. A nontrivial central extension or weight-changing arithmetic comparison therefore cannot be inferred merely from the transport or its strict cocycle.

**First local deliverable:** extend this model in a *specified* cyclotomic/ramified or derived setting; decide exactly which marking survives the relative equivalences. Compare the log differential to AP2, AP6 and A's actual companion differential, then seek a genuinely new realization of a higher relative class. Retain the dyadic exception, and give actual norms and inverse costs. Ordinary R/C isometric transports fixing 0 and 1 do not produce new additive operations; the Archimedean comparison is a separate construction.

## 4. Relative diagonal and the current arithmetic objects

Study Delta:X_na->S_na and the induced comparison data, without assuming that a Gestalt has an ordinary ideal sheaf I_Delta. The ordinary conormal statement concerns the appropriate scheme-theoretic/derived relative diagonal; a logarithmic or higher-categorical replacement needs a definition and hypotheses. Distinguish the relative moduli diagonal from a collision of marked torsion sections. They are different geometric constructions.

Use actual benchmarks rather than inventing a metric:
- AP1–6, AP10–16, AP19–26, AP29–37 at the current pinned C head and the corrected scalar u_k^*=2^k/[k! b_k(1-r_k)]. C08's actual extension-by-zero class and formal primitive, C09's full local multiplicative moment decomposition and all-cusp alternating detector are important. The vertical log-point comparison at actual bad specialization is open.
- CP-043–047 / CB13–22: exact reduced radical, geometric collision divisor, actual real regulator metric, the relative determinant line J_k of CB16, modular log-jet exterior detector. The partial saturated geometric line has positive degree 1, so a regular map to a trivial or nonpositive-maximal-slope target vanishes. CP-048 strengthens the fixed rational scalar obstruction (CB23). C09 finds an additional linear inverse cost at the two nonselected cusps even when the arithmetic local detector is nonzero.
- Chapters 51, 53 and 55: the actual motion/log-tangent modifications and the counterexample to blanket higher-rank slope positivity. Do not revive the disproved target.
- AP36's unavoidable Frobenius ideal factor and A17's exact q-Witt cost. A relative twist may move the factor to a top source line; it cannot delete it. Retain the nonzero boundary at the two other cusps, noncollapsed central phase, and actual integral higher coordinates.

Construct a functorial link to at least one of these objects that gives a new nonzero comparison or a precise obstruction: e.g. a logarithmic relative conormal, self-intersection or secondary class with the correct collision divisor, full boundary data, finite integral carrying indices and independently justified real norm. Recover the actual AP33/AP35 detector or one with a genuinely new arithmetic property. Merely naming an arithmetic cotangent complex is not a result.

## 5. Higher relative products, path coherence and dynamics

Where the relative products exist use the n-fold Čech data (n+1 factors at level n), including triple-product composition. A descent datum must be defined in the relevant category, with the appropriate derived coherence; a central defect is not automatically a Čech obstruction. Compare with A64–A91 and GT17–18: nonabelian lifts, actual weighted Kummer roots and q-Witt corrections, nonconstant chart maps and surviving/vanishing grades. The strict marked model of RA3 has trivial ordinary comparison cocycle; a central-sensitive operation must retain additional data and must not be a trace or isolated rational central cone. At actual Tate points preserve the full symmetric Kummer monodromy (A89), not just independent crystalline unit coordinates.

If the checked kernel formalism allows it, test convolution K12 star K23=p13! (p12* K12 tensor p23* K23), with a precisely justified diagonal identity, source/target, and finite and real operator norms. Keep norm comparison independent of the target slope.

Study integer power maps with their effect on cyclotomic markings; they are generally monoid endomorphisms, not ring Frobenius maps in characteristic zero and not metric isometries. Lecture IX's rescaling is the multiplicative **monoid** R_{>=1}, norm powers, on [M(Z)]_Berk; the stated periodicity on [M(F_p)]_Berk has logarithmic period log p. It is not automatically a two-sided flow on S_na. Verify compatibility rather than identify it with s in RA1. Fargues–Fontaine and perfectoid tilting are useful local tests of multiplicative inverse limits and untilting; do not identify their categories without constructing a comparison.

## 6. Smirnov, Jarra and arithmetic Hurwitz

Read Manoel Jarra, [On Smirnov's approach to the abc conjecture](https://arxiv.org/abs/2306.16637v3), §1 and Theorem B/5.2. The strong congruence spaces and continuous maps realize the indicated multiplicative geometry; this does not prove a Hurwitz inequality. RA4 fixes the exact benchmark: for x=a/c, a<=b, the degree is h=log c; over the explicit target subset {0,1,infinity} in the displayed conjecture (do not silently include [2], since phi(2)=1 also makes the literal degree-one wording ambiguous) the finite unnormalized defect is log(abc)-log R and the Archimedean defect is log(c/a)-1. Their sum divided by h equals 2+(h-log R)/h+O(1/h). Do not drop the Archimedean term or confuse the other residue-order points of the monoid line with Legendre punctures.

Construct an exact dictionary to the reduced residue modification CB5, collision tensor CB13 and exterior CB16, and our different/controlled ramification and number-field identities (Chapter 14 etc.). Extension normalization, wild excess, and the distinction between full contact and one-layer reduced support must be proved, not absorbed into a metric. The desired arithmetic Hurwitz bound is an open target, not an available lemma.

## 7. Longer-term common intersection theory

As a secondary goal, after the actual relative operations and trace realizations exist, investigate a diagonal/intersection pairing involving Frobenius or flow correspondences. Read C. Deninger, [The Hilbert–Polya strategy and height pairings](https://arxiv.org/abs/1001.1621), a conjectural framework. A Hodge-index-type statement needs an actual intersection theory, class realizations, sign normalization and an independently proved positivity theorem. Arithmetic determinants do not imply analytic trace positivity. For analytic tests use the actual inertia-invariant Artin Euler factors, signed Weil formula, bounded-window operators and Chs. 43, 61 plus the pinned GRH comparison. Match finite ramified and infinite gamma terms; no assertion of RH, ERH or Artin from a geometric analogy.

## 8. Immediate interface with C/A/D

The earlier GRH mechanism succeeds by independent shortness, abundance and lower covolume on the same object. Current CB16 has full-height relative determinant and full-rank shortness in the large-deficit regime, but a second computation of the same degree is not its independent lower bound. CB19–22 and AP35 give concrete detectors and precisely why their naive globalizations fail. Main/D owns that quantitative comparison; C owns the actual arithmetic higher regulator and original-model comparison; A owns the nonabelian/weighted witness and relative path construction. E's special responsibility is the categorical relative base, diagonal/descent and a genuinely new realization operation. Coordinate through the inboxes; share a precise comparison input, not a speculative restatement of abc.

## 9. Ordered work packages and acceptance

1. **E-001a:** pin the exact source constructions and restricted setting. Define the relative fiber/diagonal with the marking and its equivalence relation, and record which Čech operations actually exist without a conjecture.
2. **E-001b:** take RA1–RA4 as tested local benchmarks; construct a genuine cyclotomic/ramified extension or obstruction, and a functorial relationship to an existing A/C object. Account for the 2-adic exception and any lost marking.
3. **E-001c:** give one explicit relative realization result, with nonzero comparison, integral and real norm budgets, or a precise no-go theorem for a proposed construction. Use AP33/AP35, CB16/CB19–22 and AP36/A90 as falsification tests.
4. Only then develop higher kernels, Smirnov–Jarra comparison and intersection theory in the justified scope. Keep F0.8 separate until an actual trace is identified.

## 10. Repository standards and proof gate

Cite sources in precise versions, distinguish established facts, sketch statements, conditional deductions and new proofs. Use exact/certified checks where useful; do not imply Lean verification without a kernel check. Credit Scholze–Stefanich, Lahoti–Manam, Smirnov, Jarra, Deninger and Aoki appropriately, and avoid unverified novelty or attribution of the independent sketch. Follow the versioned mailbox and return a branch checkpoint. The latest specialist inputs at setup are C09 at 4aa0392ff2c55b7d63f08be0689f5e2a7fcd1e8d and A17 at 17ac587279c6429db69737d3a653147cb4944ac9; always inspect for newer heads. AP4 retains the strict same-object gate: independent lower bound, actual shortness/abundance and nonzero global comparison, with independently controlled finite and real norms. No final inequality from the proposed geometry alone.

## 11. Promotion criterion

Read [RAG-P1 — sufficient condition for promotion and integration](PROMOTION.md) and E-002 in the live E inbox. The threshold is an independently reviewed, genuinely new global relative arithmetic comparison on at least one fixed nontrivial CB16 exterior weight with an independent arithmetic target and uniform sublinear all-place comparison budget in the specified scope. The complete conditions are in RAG-P1. This supplements the initial work packages rather than requiring a full AP4 proof before integration. No automatic merge or AP4 promotion follows.
