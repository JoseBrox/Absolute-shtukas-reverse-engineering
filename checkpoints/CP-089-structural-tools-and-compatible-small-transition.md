# CP-089 — Scoped structural-tool integration and compatible small derived transition

14 December 2026. Main baseline 3fe39185e2eed1923e1a927bb6f2b238c837d42f (CP088 plus T onboarding), explicit maintainer request to read, audit and integrate if useful the special Support handoff. Scope issue #37 comment 7684973799. Exact reviewed PR #38 pin 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8. Read [CP-S-Struct](CP-S-Struct-three-bounded-investigations.md), [technical reply](../mailbox/replies/S-Struct-three-bounded-tests.md), [priority reassessment](../mailbox/replies/S-Struct-priority-reassessment.md), and both full proof notes. Preserve Support's independent adaptations and credit to Alex for the motivating toolkit, not a republication of private source material. Relevant dependency refresh: C44 894424f1931e91d17e74221fd66fab78015f1276 (AP206–209); E32 8c119e439dd3316fc788bbf5f0b279b4babcc877 (RA214–216); H10 6873cd3c3e6d40fdf73f2e603abfa503a5868fa7. Reviewed the relevant AP209 and RA214 proof interfaces for this scoped application, not a new complete cross-line audit. A's live branch has unfinished A54 work; no arithmetic-bit result inferred. T-001 stays active on its dedicated branch.

## 1. Mathematical audit and selection

### 1.1. The actual phase quotient and its free model

[Original proofs S-Struct.1/3](../research/intrinsic-comparison/CP-S-Struct-phase-quotient-and-derived-repair.md). Use actual CP087-O/S12 K_G and low quotient Q_G, fixed geometric M, target h, G=kh, actual Z=r^v V and full second-root/splitting base, p-flat D. The proof of the relative phase observation is valid: J=(T^h-1)A_G, I=(T-1)A_G, and J/IJ=(D/kD)omega since the annihilator of omega=T^h-1 is the geometric norm of U=T^h. Its augmentation is kD. The induced H0 kernel observation is D/(Z,k). This is the ordinary augmentation phase, not the true finite-gauge inclusion coefficient.

The largest DG ideal preserving the specified strict low target map and prehomological observation is (IJ,Je,0) in Q_G: degree zero must be in IJ, degree one in Je, degree two zero by regularity of c=k Z^(G-h). These terms do form a differential ideal. Thus minimality is **in that precise class of strict quotients**, not among arbitrary derived encodings. The quotient \tilde Q has B_h/(k omega) in degree zero with B_h=D[T]/((T-1)(T^h-1)), A_he in degree one, D gamma in degree two.

The stated free DG model \mathcal P with B_h, A_he plus D delta, D gamma is correct. The carry identity T^G=1+k omega in B_h and (T-1)omega=omega^2=0 give d(N_he)=-Z omega, d(delta)=k omega, d(gamma)=k Z^(G-1)N_he+Z^G delta. Their combination has square zero. The indicated degree-zero actions and vanishing positive-positive products satisfy the derivation rule. The kernel of the map to \tilde Q is the contractible D delta -> D k omega, so the claimed quasi-isomorphism is genuine. The D-linear chain lift from Q_G uses the wrap correction Z delta exactly once; it is not multiplicative. The rank 2h+3 of this particular free model is not a minimality theorem for free models, and is not an A_G-free rank. Its coefficient base still contains all stipulated monic W and splitting extensions.

The homology block (-Z,k) with incoming column Z^(G-1)(k,Z) is a correct free decomposition; the unit pivot in the target cone gives the claimed two cyclic factors. The exact change of the maximal target's norm coefficient under arbitrary new ordinary reduced lifts is (kR:Z) modulo Z, not the original ideal (k,Ann_R Z). This follows by the first coordinate of cycles of that two-column block. Thus the original and new residual root depths in S7 are correct. See §3 for the exact equality chamber and an application to the genuine forward-output window. Do not claim preservation of all source homology, all allowed higher syntomic homotopies or an E-infinity model.

The strict extension obstruction is also sound: every possible strict lift of T into B_h over the specified actual A_G->A_h map is T+u omega, and its Gth power is 1+k(1+hu)omega. Here 1+hu is a unit on the actual finite p-adic chart, so it cannot be one when k is regular (or k remains nonzero after reduction). The cyclic carry extension classification yields HH^2 over D with the augmentation bimodule D, isomorphic to D/GD; the pullback class k has scalar order h. This is a strict algebra obstruction, not an obstruction to derived module comparison. The homotopy d delta=k omega resolves the degree-zero carry but supplies no higher gauge cup. §2 below settles a specific missing compatibility in the derived cyclic-module category.

**Decision:** adopt the phase quotient/free repair as an optional concrete tool, with originating Support credit. It is not a new foundational category or a replacement for the original source. Integrate the sharper fixed-transition compatibility below; allow it in C/E's existing tasks only where it improves an actual output comparison.

### 1.2. Integral self-dual relations

[Original S-Struct.2 proof](../research/intrinsic-comparison/CP-S-Struct-integral-self-dual-relations.md). On a perfect DVR pairing and saturated isotropic I,J, the actual middle exists integrally iff the difference lies in I+J with the specified source/target orthogonals. Over K the same argument gives the saturated relation, hence the finite defect formula (R2). The claimed perfect linking duality (R3) follows by reducing I∩J, extending linear functionals on the primitive sublattices, and evaluation modulo R on S'/S against S^*/(S')^*. This uses a genuine unimodular symmetric or alternating pairing; its radical formula cannot simply be used for a nonperfect integral cup. The sign of the linking symmetry is as stated, including the residue-two caution.

The actual Hodge calculation avoids this latter issue: for the two primitive pure lines (Y±alpha X)^4 the saturation basis u,(v-u)/(8alpha) has a unit minor, and the explicit pair x_0,z_0 belongs to both required rational orthogonals by the actual cup formulas. Its middle is uniquely x_0-u/(8alpha), so the cyclic defect R/(8alpha) and the precise homogeneous clearing costs follow. The actual norm of recovering the middle has order 1/|x| on the bounded-metric family; the lower test is the explicit pair and the upper bound uses the first two monomial coefficients, not an invented quotient metric. The global positive-log cost orders 2h_F-nbar, 2h_F-bar theta, 2h_F are correct with their **different** output conventions and stated actual Hodge metric/product-formula assumptions. AHE44's different selected retraction and the original higher marked map are not these relations. No height-sized cost is eliminated in the native/base-cleared convention.

**Decision:** archive as a useful integral composition and cost lemma, available to T, E and H when their actual pairings and subobjects justify it. No independent correspondence-theory line or generic classification task. No new Hodge lower-size or independent degree proof.

### 1.3. Strict marked quadratic reconstruction

The weight-zero unit, two labelled dual weight-one copies and mixed quotient by the split dual of multiplication give a strict faithful contravariant reconstruction of the stated finite projective bounded DG algebra arrows. Indeed the weight-one dual maps respect the marked units; preservation of mixed relations means their product factors through the split multiplication, and evaluation at the two units forces the same unital algebra chain map. This argument concerns strict D-linear maps preserving the stipulated grading, labels and marks. It is not full faithfulness on derived mapping spaces, not a tensor-compatible reconstruction theorem and not a way around the strict lift obstruction. Its total rank 1+d+d^2 is a cost. No further generalization recommended; retain it as an optional negative test.

The original exact Support checker/output are retained with the proof. Main inspected the actual arguments and performed the focused exact checks in §4; no full independent replay of all 246615 originating diagnostics, arithmetic metric recalculation, Lean or higher syntomic proof.

## 2. New concrete compatibility: full strict comparison through the derived small quotient

This resolves the specific compatibility gap identified at the end of S-Struct.1/3, **at the underlying derived cyclic-algebra module level**. It is not a strict A_G action on \mathcal P or an identification of the original higher marks.

Let A=A_G, I=(T-1)A, J=(T^h-1)A, and \mathscr T_G the S12 high DG ideal of K_G: I gamma_1 in degree two, all degrees >=3, zero below. The actual quotient from K_G to the nonflat \tilde Q_{G,h} has kernel

$$
\mathscr B=\mathscr T_G\oplus L,\qquad
L=[Je\xrightarrow{\,Z(1-T)\,} IJ]_{1,0}.
\tag{ST1}
$$

This is a direct sum of **A-module complexes**: d(I gamma_1)=0 by I N_G=0, so no connecting differential enters L; d(Je) lies in IJ. Both parts are preserved by the degree-zero cyclic algebra. This explicit separation is the reason the two previously distinct factorization arguments can be combined.

The lower discarded complex L is itself controlled integrally. J is free over D with basis j_i=T^{h+i}-T^i, 0<=i<G-h, by separating the h residue classes of monomials. Its observation to D/k sends each j_i to 1. Hence IJ is free with basis k j_0 and j_i-j_0 for 1<=i<G-h (k regular). Multiplication by 1-T gives an isomorphism J->IJ of D-modules: it is onto by definition, and its kernel in A is D N_G, whose intersection with J is zero since N_G maps to k N_h and k is regular. In particular L consists, as a D-complex, of G-h copies of the Z-block. Its unreduced H0 is (D/Z)^{G-h}, higher homology zero. Its derived finite reduction retains both adjacent groups of truncated length per D-rank (G-h)min(v,MP). This records a real discarded source cost; it is not an equivalence of individual overlaps.

Work first over D, then apply derived coefficient reduction to R=D/5^P, with A_R=A tensor_D R. The original exact sequence of complexes

$$
0\longrightarrow\mathscr B\longrightarrow K_G
       \longrightarrow\widetilde Q_{G,h}\longrightarrow0
$$

gives a triangle in D(A_R) after derived extension of coefficients. K_G and both terms of \mathscr B are D-free complexes, and may be reduced termwise in that triangle. For the unbounded homological K_G and high ideal, the bounded-below flat complexes compute derived reduction; equivalently use the two-term regular coefficient resolution for A_R over A. **The nonflat quotient must be derived-reduced.** In particular its degree-zero torsion D/k may contribute a coefficient Tor term; reducing the quotient termwise and claiming the kernel sequence stays exact is wrong.

The strict F:K_G(R)->K_h(R) vanishes identically on L(R), because J maps to zero under A_G->A_h. On \mathscr T_G(R) use the actual A_R-linear high nullhomotopy when the S12.5 criterion holds. For the broad schedule 2v_5(k)>=P this is the one-entry homotopy of [RA214](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8c119e439dd3316fc788bbf5f0b279b4babcc877/research/relative-addition-geometry/95-broad-refinement-and-wrapped-monic-transfer.md) (independently overlapping C44/AP206):

$$
H((1-T)\gamma_1)=k Z^{G-h-1}e\gamma_1,\qquad H=0
\quad\text{on degrees at least 3.}
$$

The formula is A_R-linear since the source relation N_G maps to k N_h and k^2=0 in R. Its lower two differential identities are exactly F; all higher images vanish by c^2=0. This verifies it also when the literal image of e gamma_1 is nonzero. Extend H by zero on L(R), using (ST1). Thus F restricted to the entire derived kernel is nullhomotopic by actual A_R-linear maps.

Apply the derived Hom exact sequence to the triangle, or explicitly define the map from the cone by (y,x)->F(y)+H(x) in the usual homological sign convention. We obtain a factorization

$$
K_G(R)\ \longrightarrow\
\widetilde Q_{G,h}\otimes_D^{\mathbf L}R\
\longrightarrow K_h(R)
\qquad\text{in }D(A_R).
\tag{ST2}
$$

The same proof works integrally or at other coefficient precisions whenever the corresponding S12.5 strict high-homotopy criterion is satisfied. By S-Struct.3a, **the underlying D-linear model of the middle derived object** before reduction is the free \mathcal P of ranks h+1,h+1,1; its derived coefficient reduction is modeled by that same free complex tensored with R. The small object therefore has an actual derived A_R-module structure, via the quotient construction and derived reduction. This is not a construction of a strict A_R action on the small free presentation \mathcal P_R: the strict degree-zero lift is in fact obstructed. The explicit A_R-linear cone representative may have larger terms, and no small A_R-projective resolution, strict algebra factorization, multiplicative derived gauge or E-infinity factorization is claimed. Thus (ST2) is a genuine extension of CP088-O, without contradicting the original strict obstruction.

The canonical actual phase path has the same target morphism class under (ST2) by equality of the composite with F; arbitrary new ordinary lifts are still governed by the S-Struct colon calculation. No inference about the two original independently marked higher syntomic maps is justified.

**Compatibility on the actual unwrapped diagrams.** For a family of nested targets h_i dividing h=max h_i, use the same kernel L for h. It is killed by all targets; the high homotopies in RA214 for all i are compatible under subsequent target maps at common P when 2v_5(G/h_i)>=P. Extending by zero on L preserves that compatibility. Under the actual unwrapped fixed-output geometric refinement by Q in RA214/AP206, T->T'^Q, e->Z'^(Q-1)N_Q(T')e', gamma_j->gamma'_j, and G'=QG,h'=Qh. Thus J maps into J', IJ into I'J', Je into J'e', and the high ideal maps to the high ideal. The coefficient extension and separately retained old/new W roots are those of RA214. Its explicitly compatible one-entry homotopy extends by zero on L, so the same cone construction gives commuting derived-module factorization diagrams under these refinements, at the common coefficient precision. This is on the stated actual semilinear unwrapped ordinary diagrams only; wrapped rows, varied-output refinements and the original native Frobenius maps are not inferred. In particular the inherited phase path on source Z'^Q has the transported upper coefficient of RA215, not the recomputed primitive path on Z'. There is no uncharged refinement amplification.

## 3. Sharp preservation chamber and actual-output relevance

Write b=M v_5(k), w=MP, as in S7. The exact old and new residual ideals are determined by their root depths

$$
d_{\rm old}=\min(v,b,(w-v)_+),\qquad
d_{\rm new}=\min(v,(\min(b,w)-v)_+).
$$

A useful sharpening of the sufficient shallow-contact test is the precise equality condition

$$
d_{\rm new}=d_{\rm old}
\quad\Longleftrightarrow\quad
w\le v\ \text{ or }\ b\ge \min(w,2v).
\tag{ST3}
$$

Proof: if w<=v both are zero. Otherwise if b>=w they both equal min(v,w-v); if b<w and b>=2v they both equal v. In the remaining case w>v, b<w, b<2v, if b<=v then the new depth is zero while the old is positive; if v<b<2v then the new depth b-v is strictly smaller than each of v,b,w-v. This proves equality exactly. This is an equality of the ordinary scalar residue ideals, hence applies also to nonprimitive coefficients by their actual valuation, not a general equality of arbitrary reduced syntomic lift spaces. The nested-joint assertion of the original note on b,w>=2v is retained.

At the actual first strict pair M=125,G=25,h=5,N1=2,N2=1,P=2 one has b=125,w=250 and v=1,5,2. The literal higher image is genuinely nonzero (c depths 145,225,165 respectively, all below 250), but k^2=0 at this coefficient precision. Thus (ST2) really does improve the bounded underlying derived comparison for these rows, with small underlying free rank 13 instead of the earlier low rank 51; the canonical and ordinary lift-independent phase residues remain. The discarded L has rank G-h=20 in each of two degrees with its actual Z differential. All numbers are per D-rank, before the actual retained W/deck multipliers.

There is also a direct link to C44's actual forward-output test, beyond the shallow three examples. Use the pinned [AP209](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/894424f1931e91d17e74221fd66fab78015f1276/research/additive-period-geometry/142-true-phase-chamber-and-same-output-test.md) necessary condition from the actual monic cutoff for a nonzero forward weighted factor:
v<=L_1(N_1+1/4), where h=M/L_1>=5. Take P=N_1 and broad N_1>=2N_2. Then
$$
2v/M\le 2(N_1+1/4)/h
       \le N_1/2\le N_1-N_2.
$$
The middle inequality holds for h>=5 and N_1>=2. Hence **every potentially nonzero forward factor on these broad schedules satisfies b,w>=2v**. This gives a precise condition under which use of the small comparison will not enlarge the ordinary lift-independent residue defect of those potential outputs. It does NOT prove that such a forward output is nonzero or that its original higher maps factor through the small object. In particular AP209's additional necessary condition g_1(N_2+3 v_5(ell))<N_1+1/4 for simultaneous true Hodge visibility and forward output still applies. At the minimal broad jumps it obstructs that proposed mechanism; the original nonzero low-contact inverse factor has zero projected TRUE torsion-cup coefficient. The compression retains the ordinary residue, not a fabricated nonzero Hodge cup. No actual same-output finite-real degree gain has yet been obtained.

## 4. Verification

Focused independent [checker](../computations/CP-089/check_structural_compatibility.js) and [output](../computations/CP-089/output.json): exact cyclic-monomial basis calculations in the integer coefficient model verify 308 lower basis, 308 observation and 308 differential tests, 616 kernel-refinement inclusions; 64000 exact depth-equality cases; the three actual first broad-pair depth/rank calculations. These are diagnostics for the general proofs above, not a proof by extrapolation. Original Support checker and output preserved verbatim with originating credit. No actual higher syntomic computation, independent replay of all specialist programs, Lean or general external proof-chain verification. New algebra argument uses actual free coefficient diagrams and the cited RA214/C44 hypotheses; no new arithmetic positivity theorem or bit evaluation.

## 5. Resource decision and integration

Accept Support's priority reassessment: **no additional structural methodology programme, no extra agent or mandatory general reconstruction campaign.** T-001's distinct broad constructive charter stays in force. Integrate the proved scoped original notes and the new (ST2) compatibility, discarded-kernel calculation and (ST3) exact preservation test as optional tools. The useful new compatibility is specifically for the actual broad strict transition, not a pretext to generalize further auxiliary algebras.

C/E may use (ST2) in one focused instance **if they can type the actual original higher supported output and its required arrows** and show a useful cost or solvability gain. Do not impose it on the original marks by definition. Since the latest C44/AP209 already distinguishes the zero true cup at the first low-contact example and the null integrated forward output of its visible defect example, do not spend a session repeating those known tests. Prefer an actual surviving trace-specific output and its original coefficient/second-root/source-ideal maps. If no such typing or improvement is available, retain the present result as a reference and redirect immediately. H/T may use the linking-defect tool only for their actual paired objects with the correct integral metric and finite charges. The quadratic encoding is archived, not assigned.

The standing A-044/C-044/E-042/H-009/D-009/S-010/T-001 assignments are unchanged; add the optional scoped reference to the C/E/T/H inboxes and index. No new publication candidate beyond earlier results, no central gate passed. No original higher supported comparison, independent uniform arithmetic positivity, numerical d/4 or ERH estimate established. No PR approval/merge or specialist branch overwrite. Selective maintainer-directed serial inclusion of public proof files with their provenance and restrictions.
