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
| J1 | Intrinsic high-pole principal-part comparison, determinant and integral defect | Proved here (standard cohomological construction); no exceptional points | Ch. 7 |
| J2 | Uniform finite-place embedded disc and logarithmic pluriform coefficient bound | Proved here, using one-variable Tate algebra and valuation theory | Ch. 7 |
| J3 | Uniform local determinant bounds for disc-induced norms | Proved here | Ch. 7; not independent global norms |
| J4 | Local disc-to-pluriform transfer, including finite extension normalization | Proved here; global conductor conclusion conditional on disc bound | Ch. 7 |
| R1 | Four-pointed line embedded-disc height equals cross-ratio height up to log 4 | Proved here; global conductor bound equivalent to abc | Ch. 8 |
| I1 | First $2g-1$ Taylor coefficients determine the integral differential norm on a smooth residue disc | Proved here; independent review pending | Ch. 9 |
| I2 | Integral high-pole principal-part stabilization on models with reduced connected special fiber | Proved here; includes stable nodal models | Ch. 9 |
| I3 | Normalized marked discs at smooth sections of reduced nodal models | Proved here; no smooth reduction of the entire curve asserted | Ch. 9 |
| U1 | Regular normalized high-pole lifts after normalized blowup in stable families | Proved here, using I2 in equal characteristic zero; independent review pending | Ch. 10 |
| U2 | Uniform one-sided Archimedean comparison to a cotangent metric on compact base subsets | Proved here for specified algebraic stable families; no reverse or conductor estimate | Ch. 10 |
| F0.5 / GP | Intrinsic global positivity for the stable cotangent line | Open | Ch. 16; independent global estimate missing |
| CB2–3 | Higher Eisenstein class coefficient-lattice refinement and real regulator rank restriction | Proved here using AP19 at its stated audit scope | [CP-041](../checkpoints/CP-041-C05-priority-audit.md); Hodge metrics open |
| CB5–8 | Exact reduced residue relative determinant, coordinate correction, rank-selective support and coefficient shortness obstruction | Proved here from AP19/CB2; exact finite tests, expert review pending | [CP-043](../checkpoints/CP-043-reduced-residue-carrying.md); no full-height Hodge covolume or AP4 map |
| CB9–12 | Full-support selected real metric, matched absolute and relative determinant, CRT columns, balanced-family obstruction, tower restriction | Deductions from pinned AP19–20/AP24/A68; analytic estimates and exact finite tests; expert review pending | [CP-044](../checkpoints/CP-044-full-support-comparison.md); cusp term only, full arithmetic height and AP4 open |
| GT7–10 | Even-weight local descent, actual normalized inertia and boundary matrices, cross-weight vanishing, central cone retract | Local algebraic proofs; improved integral range uses pinned AP25b and CGM strict exactness preprint; finite tests; expert review pending | [CP-044](../checkpoints/CP-044-full-support-comparison.md); canonical small-prime integral lattices and relative filtered global operation open |
| CB13–15 | Geometric collision divisor, full-height relative determinant, explicit columns and forgetting/shortness obstructions | Proved here on the pinned AP/CB inputs; expert review pending | [CP-045](../checkpoints/CP-045-collision-relative-comparison.md); new relative lattice, not original cohomology; global regulator and shortness open |
| GT11–13 | Mean-free first-grade logarithmic connection, local three-leg repair and nonzero relative commutator | Local algebraic deductions on A13 inputs; expert review pending | [CP-045](../checkpoints/CP-045-collision-relative-comparison.md); motivic boundary identification and wild tower/bad-chart descent open |
| GT14–16 | Arbitrary-weight Nygaard splitting, effective BK endpoint transport and small-prime application | Deduction using CGM v3 exactness and rational comparison inputs; expert review pending | [CP-045](../checkpoints/CP-045-collision-relative-comparison.md); original-model geometric wild descent and global comparison open |
| CB16–18 | Exterior determinant selection, full-support determinant and large-deficit shortness/abundance; ordinary pure-lattice and cup-product obstructions; C07 quotient interface | Proved here on CB and stated classical inputs; AP29 used at its pinned scope, not independently rederived | [CP-046](../checkpoints/CP-046-exterior-path-wild-descent.md); independent lower determinant bound and global relative map open |
| GT17–20 | Constant relative path action, raw dilation, semilinear different/trace descent, bounded potentially crystalline invariant lattice and ordinary crystalline obstruction at 2 | Proved here on actual tower and stated crystalline-evaluation inputs; expert review pending | [CP-046](../checkpoints/CP-046-exterior-path-wild-descent.md); original geometric filtration and original motivic boundary comparison open |
| CB19–22 | Corrected AP29 scalar; actual universal modular de Rham log-jet exterior, complete cusp divisor, matched geometric line with bounded norm comparison, positive-degree regular-map obstruction | Proved here on cited classical de Rham and pinned CB inputs; independent review pending | [CP-047](../checkpoints/CP-047-modular-detector-descent.md); geometric detector is not the independent arithmetic lower bound or full filtered fiber comparison |
| GT21–22 | Different/trace bounds on all saturated filtration quotients, tensors, exteriors and duals; wild dyadic e divides 24 and improved invariant descent | Proved here with stated crystalline-evaluation inputs; expert review pending | [CP-047](../checkpoints/CP-047-modular-detector-descent.md); actual original-model geometric filtration comparison open |
| RA1–4 / F0.5c-E | Relative Addition Geometry: exact marked isometric transport, odd/dyadic finite and infinitesimal defects, chart and Smirnov normalization | Proved here (elementary test model); Gestalt relative realization exploratory/open | [CP-048](../checkpoints/CP-048-relative-addition-poles-marked-descent.md); no identification with Mon or absolute shtukas |
| CB23 | Linear finite-place cost for every fixed rational detector from partial collision line to trivial target, on some balanced triples | Proved here from CB16 and elementary pole approximation | [CP-048](../checkpoints/CP-048-relative-addition-poles-marked-descent.md); restricted fixed-map obstruction, independent lower bound open |
| GT23 | Bounded geometric log-pluriform comparison on marked good-field dyadic models and original-base invariants | Proved here on AP37/GT22 inputs; expert review pending | [CP-048](../checkpoints/CP-048-relative-addition-poles-marked-descent.md); full higher arithmetic filtered comparison open |
| CB24–26 | Dyadic cyclotomic bottom primitivity and fixed-weight local detector; exact powering transport and high-power anisotropic local Tate lattice; Bernoulli residue criterion | Proved here on indicated actual class-level, absolute period and integral Tate inputs; higher evaluated collision application and polynomial dyadic refinement conditional on AP47 | [CP-049](../checkpoints/CP-049-cyclotomic-boundary-anisotropic-tate.md); no common global detector or independent lower bound |
| GT24–25 | Refined absolute integral lifting; actual marked degree-one and tensor-generated geometric/prismatic pulled-back endpoint comparison at potentially good 2 | Proved here on indicated absolute, smooth proper and AP40 inputs; independent review pending | [CP-049](../checkpoints/CP-049-cyclotomic-boundary-anisotropic-tate.md); genuine higher extension and full original-model integral comparison open |
| CB27–30 | Exact finite Kummer unit filtration and first surviving Tate grade modulo p; critical cancellation and truncated all-level sufficient divisibility; growing-rank ordinary full-class carrying obstruction | Proved here on actual class-level AP34b/AP42a inputs; A21 overlaps independently; no reliance on AP47 higher evaluated coordinates | [CP-050](../checkpoints/CP-050-finite-moment-filtration-and-carrying.md); independent global lower bound and genuinely relative target open |
| CB31–33 | All stable local symmetric Kummer coefficient lattices, exact minimal pure carrying profile and marked cone at primitive parameters; simultaneous diagonal local lift bounds | Proved here under stated local hypotheses; exact finite algebraic model checks | [CP-051](../checkpoints/CP-051-minimal-pure-carrying-syntomic-projector.md); independent global lower bound and genuine relative comparison open |
| GT26–27 | Fixed-fiber logarithmic scalar syntomic lattice via integral multiple of degree-one symmetric tensor projector and bounded-field invariant comparison | Bounded comparison from Fontaine–Messing theorem at fixed weight; A22 exact normalized transfer for particular theta classes is separate | [CP-051](../checkpoints/CP-051-minimal-pure-carrying-syntomic-projector.md); higher horizontal realization, AP47 and growing-weight/global norms open |
| CB34–35 | Exact dyadic depth-two rational moment torsion/primitivity and least stable pure carrying at nonprimitive large odd parameters | Proved here under stated local Kummer/class-level hypotheses, no AP47-dependent higher periods | [CP-052](../checkpoints/CP-052-dyadic-torsion-channel-switching.md); deeper exact orders and common arithmetic comparison open |
| CB36–37 | All-channel real exterior estimates for even weights k>=4, bounded rational geometric channel switching and active-place forward budget | Proved here using actual AP24/CB9 real metric and AP16/CB16 finite geometry; certified finite real minors | [CP-052](../checkpoints/CP-052-dyadic-torsion-channel-switching.md); no common arithmetic regulator, independent lower bound or RAG-P1 |
| CB38–39 | Common rational marked rank-two arithmetic diagram and active-place quotient with uniform forward budget; joint finite first grades and exact kernel/exterior order | Proved here on actual class-level moment and finite Kummer inputs; shallow odd primitive ranges and stated deeper sufficient bounds | [CP-053](../checkpoints/CP-053-marked-arithmetic-quotient-real-rank.md); deeper/exceptional inverse and common higher filtered comparison open |
| CB40–41 | Full actual real regulator rank at weight four; actual global indexed arithmetic quotient with bounded finite-real comparison and marked kernel | Analytic large-Y bound and exact compact-interval certificate; actual original cohomology-image lattice quotient | [CP-053](../checkpoints/CP-053-marked-arithmetic-quotient-real-rank.md); fixed weight, same height-deficit degree, independent lower bound and RAG-P1 not obtained |
| CB42–43 | Uniform full actual real rank and finite-real common indexed quotient on cofinite growing even-weight family | Proved here on AP24 real metric, with explicit analytic bounds; conservative threshold k/2+1>=2^32 | [CP-054](../checkpoints/CP-054-growing-real-rank-vertical-periods.md); independent lower bound open |
| GT28 / AP63 | Modern rational vertical replacement proofs (relative Dwork section and actual monodromy/contraction) | GT28 coefficient lemma proved here; rational comparison application on pinned inputs, two proofs pending independent full review | [CP-054](../checkpoints/CP-054-growing-real-rank-vertical-periods.md); historical AP47 ring and full higher integral comparison not identified |
| CB44–45 | Bottom-dominance joint exterior order; one simultaneous growing band and conditional ordinary inverse budget | Lattice formula and band selection proved; period-dependent bound conditional on rational specialization review; C15 extension retains cyclotomic mass | [CP-054](../checkpoints/CP-054-growing-real-rank-vertical-periods.md); exceptional inverse and independent lower bound open |
| GP1 | Stable cotangent inequality implies fixed-curve bounded-degree Vojta | Conditional on GP | Ch. 16; comparison constants not made effective |
| GP2 | Function-field logarithmic differential degree inequality | Known argument reproduced | Ch. 16 |
| GP3 | Fixed algebraic comparisons to lower-degree targets cannot have reduced local pole distortion | Proved here (divisor and approximation obstruction) | Ch. 16; includes finite libraries and determinant maps |
| AD1–4 | Arithmetic logarithmic quotient, exact slope identity and congruence index | Proved here (Pasten-style input; no abc bound) | Ch. 18; lower slope bound open |
| DM1–4 | All-order outer residue obstruction for arbitrary finite integer mirror stencils | Proved here; 2,693 exact checks | Ch. 50; different scalar family/net capacity gain open |
| NC1–2 | Exact neutral capacity suprema for the same rational-iteration germ | Proved using actual iteration domains and BCL rationality; 36 exact checks | Ch. 62; no positive degree possible for this germ |
| RI1–3 | Integral nonalgebraic rational-iteration germ, actual open domains and exact negative degree | Proved here; 20 exact series tests | Ch. 57; positive global gain open |
| OR1–4 | Divided outer-stencil obstruction for all orders through p²-p | Proved here; 8,970 exact operator checks | Ch. 45; higher orders and global gain open |
| MS1–4 | Nonalgebraic A-analytic mirror stencils and all-order inner-boundary obstruction | Proved here; 20,200 denominator and 23 modular checks | Ch. 42; outer continuation/net gain open |
| CA1–2 | Uniform Cartier detector and nonzero-residue primitive A-analyticity obstruction | Proved here using established graph-size formula | Ch. 38; positive capacity estimate open |
| TN1–3 | Arbitrary finite étale codifferent minimum quotient slope and exact least trace-comparison norm to any line | Proved here; independent review pending | Ch. 34; sharp target slope open |
| KS1–4 | Kummer codifferent has nonnegative minimum quotient slope; trace refinement; conditional transfer to T | Source slope and trace proved; target comparison open | Ch. 30; no GP proof |
| HL1–2, WD1–2, CD1–2 | Arbitrary jet truncation indices; Witt-carry valuations and balanced sizes; scalar defect rigidity | Proved here; independent review pending | Ch. 29; global slope open |
| MJ1–4 | Full first-layer mixed jet variation lattice and exact coefficient-norm minima | Proved here; 30 exact finite checks | Ch. 23; no independent smallness estimate |
| NF1–4 | Number-field relaxed quotient, normalized extension defect and higher-rank Plücker degree | Proved here | Ch. 24; lower slope and moving-moduli GP open |
| CJ1–4 | Exact cyclotomic Taylor denominators, one-variable obstruction, prime-separated jet interpolation and optimal cancellation | Proved here (elementary); independent review pending | Ch. 20; global size estimate open |
| GP4 | Exact divided additive Frobenius valuation and elementary cyclotomic logarithmic derivative | Proved here (elementary) | Ch. 16; not global bounds |
| S1–S2 | Recover pointed proper curves and smooth marked reduction from formal Laurent algebra conditions | Proved here (classical interpretation); independent review pending | Ch. 13 |
| S3 | Exact finite-place embedded and positive-genus pole-band radius from the stable cotangent model | Proved here using minimal skeleta | Ch. 13 |
| S4–S5 | Two-sided qualitative disc–cotangent comparison over stable moduli; invariant stable degree under extension | Proved here, using cusp geometry and U2; uniform effective pole-band constant open | Ch. 13 |
| DSR1 | Explicit bounded-degree stable reduction with additive logarithmic conductor/discriminant loss | Proved here using standard semistability criteria and local different bound | Ch. 14 |
| DSR2 | Reduction of sharp cotangent inequality to split everywhere-stable models | Conditional on that inequality in the stable case | Ch. 14 |
| DSR3 | Comparison of actual source genus-zero difference height and stable cotangent degree | Proved here | Ch. 14 |
| PQ1–4 | Counterexample to blanket motion quotient and determinant lower bounds; selective forgetful comparison | Proved here; 212 configurations, 1,084 local checks | Ch. 55; proposed blanket theorem false; original GP open |
| LT1–4 | Motion lattice as actual stable log tangent modification; metric and forgetful flag identities | Proved here using classical stable moduli; 288 exact local tests | Ch. 53; blanket quotient-slope target now refuted by Ch. 55 |
| GM1–4 | Marked configuration logarithmic motion lattice, exact tree degree and interpolation saturation | Proved here; 345 exact finite checks | Ch. 51; blanket higher-rank slope target refuted in Ch. 55 |
| FC1–2 | Sharp transfer on fixed moduli curves with degree budget | Conditional on bounded-degree abc and the stated degree comparison | Ch. 52 |
| MP1–2 | Moving-plane Plücker comparison to triangle height | Elementary inequality proved; sharp transfer conditional on abc and subpower plane height | Ch. 58 |
| CT1–2 | Symmetric triangle-height cluster comparison and collision-weighted conductor | Comparison proved; sharp estimates conditional and restricted | Ch. 46 |
| MT1–3 | Norm-dominating anchor height bound and conditional number-field abc to marked-line/hyperelliptic transfer | Elementary comparison proved; arithmetic estimates conditional, sharp only on specified loci | Ch. 44 |
| BT1–3 | Half branch-line height comparison, tame conductor inclusion for invariant marks and conditional hyperelliptic GP transfer | Geometric comparison proved; transfer conditional on multi-marked genus-zero GP | Ch. 36 |
| HM1–3 | Uniform explicit metric comparison on the hyperelliptic Weierstrass locus | Proved here using cusp covering, involution and Koebe | Ch. 25; general pointed higher-genus locus open |
| ELL | Explicit uniform genus-one marked disc–cotangent comparison | Proved here using classical elliptic functions; independent review pending | Ch. 19; upper error $2\pi+\log512$ |
| CS1–4 | Actual separating smoothing; relative Hodge and marked log-tricanonical frames; higher-plane budget | Proved for specified family; four exact fiber computations; selective transfer | Ch. 64; full atlas/mass searches open |
| BG1–2 | Stable fixed-graph section-ring gluing and exact compact-type genus-two example | Proved on supplied component data; actual relation check executed | Ch. 59; universal smoothing/mass charts open |
| RC1–3 | Explicit relative cohomology and log-tricanonical section-ring multiplication on non-Weierstrass hyperelliptic chart | Proved and symbolically executed in genus two; full stable atlas open | Ch. 48 |
| LA1–3 | Log-tricanonical ideal generated in degrees at most three; actual family relations | Proved using Franciosi–Tenni normal generation; three exact fiber tests | Ch. 40; universal atlas execution pending |
| UA1–2 | Universal Hilbert rank-equation specification and explicit degenerating genus-two non-Weierstrass comparison | Parameter generation and family estimate proved; universal stable chart execution not done | Ch. 37 |
| PM1–4 | Logarithmic cubic mass bound and effective two-sided comparison from algebraic atlas data | Proved here; universal chart execution pending | Ch. 31; no GP estimate |
| EFF1–2 | Effective algebraic lift and uniform scale algorithm with explicit atlas/metric presentations | Proved algorithmically on specified input; implementation and moduli-wide input production pending | Ch. 15 |
| W1 | Explicit weak radius-height bound for rational marked lines | Unconditional deduction from established S-unit estimate | Ch. 11; not sharp |
| AFG1 | Finite Galois descent compatible with cyclotomic coefficient maps | Proved here (standard descent applied to test category) | Ch. 12 |
| AFG2 | Artin local trace and regularized Euler determinant | Proved here (standard local factors and convergent product) | Ch. 12 |
| RS1–2 | Ramified constructible Galois descent, inertia traces and nonabelian test | Proved here using classical finite local systems | Ch. 17; intrinsic absolute category and wild integral descent open |
| RS3 | Signed global Artin explicit formula including gamma factors | Classical identity derived here from known Brauer–Hecke meromorphy | Ch. 17; no absolute geometric trace |
| RS4 | Signed global positivity criterion | Proved here (Weil-type criterion, not positivity) | Ch. 17 |
| RS5 | Unconditional support-dependent positivity bound and nonabelian example | Proved here | Ch. 17; not unrestricted positivity |
| WI1–5 | Integral inertia reduction, Frobenius homotopy, refinement obstruction and intrinsic continuous local cochains | Proved here using elementary group cohomology; absolute realization still open | Ch. 21 |
| FE1–3 | Power-compatible finite étale Laurent coefficient covers recover the ordinary Galois category | Proved here; test category only | Ch. 26; Habiro/full absolute base open |
| HE1–2 | Full-power normalized finite étale classification over the inverse-limit formal Habiro ring | Proved here; stricter than localized modifications | Ch. 27; general absolute descent open |
| CI1–3 | Continuous inertia degree-one torsion and exact cyclic cofiber cohomology | Proved here; 178 projection columns and 4 determinants | Ch. 63; full geometric trace open |
| CF1–4 | Frobenius cofiber limit retaining ramified coefficients, Galois traces and refinements | Proved here; 178 exact trace checks | Ch. 56; full absolute geometric trace open |
| QL1–5 | Iterated q-Witt image bounds, nonadjacent Tor and pro-zero transitions; unramified Frobenius limit | Proved here using actual ghost and perfect-Lambda comparisons; 35 exact enumerations | Ch. 54; full ramified geometry/trace open |
| HQ1–3 | Actual higher prime-power q-Witt graph, index, nonflatness and periodic Tor | Proved using Wagner's established ghost operations; 75 exact second-stage tests | Ch. 47; full ramified realization open |
| RG1–4 | Ramified first overlap graph, periodic Tor and nontrivial wild action | Proved for specified test ring; 150 ranks and four wild tests | Ch. 41; higher stages/full realization open |
| TH1–5 | Twisted finite-stage relative Habiro realization, exact index and full faithfulness on good levels | Proved here using established relative gluing and finite étale lifting; five exact stage checks | Ch. 35; ramified coefficient/full trace open |
| LH1–4 | Localized finite étale isomorphisms extend over literal Habiro ring; relative twist distinction | Proved here, with established Wagner obstruction; full twisted category open | Ch. 32 |
| F0.7 | Intrinsic nonabelian absolute descent | Literal Habiro localized finite étale subcategory classified; twisted finite-stage realization on arithmetic opens; ramified/full realization open | Chs. 4, 12, 17, 21, 26–27, 32, 35 |
| SP1–4 | Gamma multiplier bounds, bounded-support self-adjoint realization, negative-index bound and failure semidecision | Proved here using classical signed explicit formula; algorithm not executed | Ch. 22 |
| WC1–4 | Convergent finite-matrix lower/upper spectral certificates and exact odd-character example | Proved here; example executed; see implemented extension in Ch. 33 | Ch. 28; routines now implemented in Ch. 33; unrestricted sign open |
| PL1–3 | One-sided Dedekind/split-prime criterion; classical Heilbronn transfer | Conditional reduction proved; actual bound and critical-line poles unresolved | Ch. 61 |
| MA1 | Fixed-representation frequency-modulation averaged form lower bound | Proved here; not the unaveraged infimum | Ch. 60; required AS1 bound open |
| TA1–3 | Exact joint prime cancellation and positive growing-window bounds for twist-averaged forms | Proved here; rational example executed; fixed-representation sign open | Ch. 49 |
| AS1–4 | Linear/exponential window instability on failure; equivalent sublinear lower-bound criterion | Proved here using signed divisor and compact cutoff | Ch. 43; required bound open |
| SE1–4 | Exact gamma increment energy and sharp individual compressed shift norm; window lower certificate | Proved here; exact character-43 test executed | Ch. 39; unrestricted sign open |
| SC1–4 | Rational lower/upper window certificates and conditional strictness on each window | Implemented and tested; strictness conditional on global positivity | Ch. 33; no unrestricted sign proof |
| F0.8 | Global geometric L-function trace formula and unrestricted positivity | Open; bounded-window certificates implemented, conditional strictness and exact shift-energy bounds proved | Chs. 4, 12, 17, 22, 28, 33, 39 |
| D1 | Vojta-to-abc deduction | Conditional | Consequences/height-deductions |
| D2 | Explicit S-unit estimate | Conditional | Consequences/height-deductions |
| D5 | ERH + Artin implications | Conditional on inputs | Consequences/analytic |
| A4 | Explicit fixed-sextic height bound | Conditional | Consequences/diophantine-integers |

No major conjecture is independently established in this initial record. No Lean kernel verification has been performed. The elementary proofs are not asserted to be novel. The current guide and master plan reflect this status.
