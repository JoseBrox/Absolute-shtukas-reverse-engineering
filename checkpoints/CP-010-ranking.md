# CP-010 — Ranked search for F0.5c

Initial audited base: `6a1f573ae4ec98f0cc028ef67655f1f5ad019108`; topic branch fork: `6f1988e73a9f3b05ebc13a2219580358e7a00b9b`. Concurrent main changes reconciled at `7d9b1dfc1c4a00f1ac3fcdef86c5414cfb6c0adc`. Research task [#2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/2). Status: exploratory; no proof of abc or F0.5c. See [the serious attempt and proved lemmas](CP-010-kummer-character-positivity.md).

## Method

The catalogue contains exactly 500 individually specified research routes, organized in 25 families of 20. These are not 500 independent proofs, nor are all viable: the lower-ranked entries are often useful falsification tests, reductions or deliberately screened-out variants. Each entry states its first obstacle. Scores are subjective 0–100 priorities assigned by quick mathematical screening, not calibrated success probabilities. Criteria (roughly equal importance): noncircularity, capacity to couple arithmetic places, credible truncation of depth, path to coefficient one, and fit with the existing logarithmic/Frobenius architecture. Ties are ordered by stable ID; distinctions of a few points have no statistical significance. Literature checks are selective, not exhaustive; no novelty claim.

| Catalogue | Coverage |
| --- | --- |
| [A](CP-010-catalogue-A.md) | Kummer, capacity, intersections, arithmetic Frobenius, cyclotomic |
| [B](CP-010-catalogue-B.md) | Auxiliary functions, differential specialization, modular, p-adic Hodge, analytic |
| [C](CP-010-catalogue-C.md) | Additive, logarithmic, approximation, Nevanlinna, equidistribution |
| [D](CP-010-catalogue-D.md) | Moduli, energy, discriminants, log stacks, Hodge |
| [E](CP-010-catalogue-E.md) | Absolute cohomology, polynomial identities, descent, limiting methods, independent probes |

## Shortlist and decision

The top route S001 wins because the different and eigenspace saturation can be calculated exactly, its coefficient tends to one as a fixed auxiliary prime grows, and the remaining comparison can be stated as a concrete slope problem. It is not selected because the desired upper bound is already known. S021 is a second, genuinely different route: algebraicity criteria for a nonalgebraic formal leaf with an independently controlled dual tangent. S061 and S401 fit the architecture but require a new global object. The attempted proof isolates a concrete obstruction to S001 and a general negative-line obstruction relevant to S021.

Priority bands: 85–100: 29; 75–84: 223; 65–74: 224; 0–64: 24. Validated by reading all five committed catalogues: 500 rows, 500 unique IDs and titles; each has a score and nonempty obstacle.

## Global ranking (all 500)

| Rank | ID | Score | Route |
| ---: | --- | ---: | --- |
| 1 | [S001](CP-010-catalogue-A.md) | 92 | Kummer–Fermat lift, integral character saturation and dual slope |
| 2 | [S021](CP-010-catalogue-A.md) | 90 | Construct arithmetic dual formal leaf with positive capacitary tangent, then force algebraicity |
| 3 | [S061](CP-010-catalogue-A.md) | 89 | Global Frobenius graph with divided-power transfer across all primes |
| 4 | [S401](CP-010-catalogue-E.md) | 89 | Construct absolute Weil cohomology with a positive pairing between cotangent defects and reduced modifications |
| 5 | [S041](CP-010-catalogue-A.md) | 88 | Construct logarithmic arithmetic BMY via a Frobenius-corrected rank-two cotangent object |
| 6 | [S141](CP-010-catalogue-B.md) | 88 | Construct logarithmic semistable comparison on the Frey curve's Tate periods and global Hodge bundle |
| 7 | [S081](CP-010-catalogue-A.md) | 87 | Global Habiro-like completion with support-weighted norm and actual integral gluing |
| 8 | [S101](CP-010-catalogue-B.md) | 87 | Construct nonzero sections of a conductor-twisted inverse cotangent via a graded slope argument |
| 9 | [S161](CP-010-catalogue-B.md) | 87 | Use absolute shtuka realization to impose global compatibility on de Rham and étale jet periods |
| 10 | [S301](CP-010-catalogue-D.md) | 87 | Use universal stable log curves to construct a global Frobenius graph relative to psi |
| 11 | [S002](CP-010-catalogue-A.md) | 86 | Prime-degree Fermat covers with canonical-height discriminant comparison |
| 12 | [S022](CP-010-catalogue-A.md) | 86 | Borel–Dwork nonrationality of a canonical power series valued in inverse cotangent powers |
| 13 | [S062](CP-010-catalogue-A.md) | 86 | Witt-vector ghost identities for additive triple with conductor-normalized slopes |
| 14 | [S121](CP-010-catalogue-B.md) | 86 | Construct a mixed-characteristic logarithmic differential replacing dlog(a/b) |
| 15 | [S241](CP-010-catalogue-C.md) | 86 | Seek a variable-S truncated Subspace Theorem with uniform sharp height threshold |
| 16 | [S261](CP-010-catalogue-C.md) | 86 | Construct arithmetic Second Main Theorem with level-one truncation from an absolute holomorphic curve |
| 17 | [S321](CP-010-catalogue-D.md) | 86 | Construct a conductor-dependent but canonically functorial adelic metric from arithmetic Frobenius |
| 18 | [S361](CP-010-catalogue-D.md) | 86 | Construct an arithmetic logarithmic tangent object whose conductor twist is globally semistable |
| 19 | [S381](CP-010-catalogue-D.md) | 86 | Use Gauss–Manin connection with arithmetic Frobenius and an Archimedean Hodge norm inequality |
| 20 | [S402](CP-010-catalogue-E.md) | 86 | Use trace and duality on a global shtuka to pair every logarithmic modification with a single Frobenius layer |
| 21 | [S082](CP-010-catalogue-A.md) | 85 | Prismatic logarithmic comparison of divided jets and reduced conductor |
| 22 | [S102](CP-010-catalogue-B.md) | 85 | Use Bost slope inequalities for jet evaluations with p-curvature savings |
| 23 | [S142](CP-010-catalogue-B.md) | 85 | Use modular parametrization and quantitative bound for congruence ideals in terms of level |
| 24 | [S181](CP-010-catalogue-B.md) | 85 | Seek a trace formula detecting global log-depth excess via a positive absolute-shtuka pairing |
| 25 | [S281](CP-010-catalogue-C.md) | 85 | Apply arithmetic equidistribution to normalized counterexample sequences on a conductor-twisted moduli space |
| 26 | [S302](CP-010-catalogue-D.md) | 85 | Exploit Kapranov blowups and boundary decomposition of psi on Mbar_0,n |
| 27 | [S341](CP-010-catalogue-D.md) | 85 | Combine bounded root discriminant of Kummer towers with a global height-sensitive obstruction to splitting |
| 28 | [S421](CP-010-catalogue-E.md) | 85 | Find an integer-valued polynomial auxiliary identity dividing out depth at every bad prime while retaining small archimedean degree |
| 29 | [S441](CP-010-catalogue-E.md) | 85 | Design a quality-amplifying map on abc counterexamples with conductor overhead sublinear in height |
| 30 | [S023](CP-010-catalogue-A.md) | 84 | Bost–Chambert-Loir multi-branch capacity and algebraization of logarithmic germs |
| 31 | [S042](CP-010-catalogue-A.md) | 84 | Parabolic Arakelov Chern classes with weights tending to one at bad primes |
| 32 | [S063](CP-010-catalogue-A.md) | 84 | Use iterated arithmetic p-derivatives and eliminate via a global jet resultant |
| 33 | [S162](CP-010-catalogue-B.md) | 84 | Nonabelian Chabauty with varying reduced bad support and height-sensitive evaluation |
| 34 | [S221](CP-010-catalogue-C.md) | 84 | Develop a sharp archimedean/p-adic simultaneous logarithmic-form bound weighted by reduced support |
| 35 | [S242](CP-010-catalogue-C.md) | 84 | Use Schmidt–Schlickewei weighted approximation on conductor-twisted coordinates |
| 36 | [S262](CP-010-catalogue-C.md) | 84 | Use logarithmic derivative lemma on q-deformations of the triple |
| 37 | [S303](CP-010-catalogue-D.md) | 84 | Use forgetting maps to reduce pointed genus-zero positivity to sharp cross-ratio control |
| 38 | [S322](CP-010-catalogue-D.md) | 84 | Use intersection positivity between Frobenius correspondences and logarithmic diagonal |
| 39 | [S362](CP-010-catalogue-D.md) | 84 | Use root stack of stable boundary with normalized log different and metric descent |
| 40 | [S382](CP-010-catalogue-D.md) | 84 | Use p-curvature algebraicity of a carefully chosen nonalgebraic dual cotangent leaf |
| 41 | [S403](CP-010-catalogue-E.md) | 84 | Construct a Harder–Narasimhan theory for absolute shtukas with slope bounds from reduced legs |
| 42 | [S461](CP-010-catalogue-E.md) | 84 | Analyze a hypothetical sequence h/r→1+ε with rescaled valuations as an absolute logarithmic degeneration |
| 43 | [S481](CP-010-catalogue-E.md) | 84 | Prove a no-go theorem for fixed algebraic dual jet sections with uniformly truncated local poles, then seek arithmetic nonalgebraic alternatives |
| 44 | [S003](CP-010-catalogue-A.md) | 83 | Abelian Kummer tower with normalized different and inverse-limit trace |
| 45 | [S064](CP-010-catalogue-A.md) | 83 | Construct an absolute Kodaira–Spencer class measuring additive incompatibility of lifts |
| 46 | [S083](CP-010-catalogue-A.md) | 83 | Cyclotomic q-deformation of the additive equation and normalized specialization |
| 47 | [S103](CP-010-catalogue-B.md) | 83 | Build a Siegel-lemma auxiliary form with zeros on compatible Frobenius orbits |
| 48 | [S122](CP-010-catalogue-B.md) | 83 | Use an arithmetic connection whose residue measures support and whose curvature detects addition |
| 49 | [S143](CP-010-catalogue-B.md) | 83 | Compare Faltings height with Artin conductor via adjoint motives |
| 50 | [S163](CP-010-catalogue-B.md) | 83 | Use prismatic comparison to identify a conductor-twisted positive pairing on unipotent local systems |
| 51 | [S282](CP-010-catalogue-C.md) | 83 | Construct an arithmetic dynamical system whose canonical height is cotangent degree and whose ramification tracks conductor |
| 52 | [S304](CP-010-catalogue-D.md) | 83 | Represent psi as a pullback via a canonical map with bounded branch locus |
| 53 | [S323](CP-010-catalogue-D.md) | 83 | Compare adelic capacities through arithmetic energy inequality on Kummer orbits |
| 54 | [S342](CP-010-catalogue-D.md) | 83 | Use relative different versus integral order discriminant as a saturation defect to be bounded by global reciprocity |
| 55 | [S383](CP-010-catalogue-D.md) | 83 | Construct a logarithmic variation of mixed Hodge structure with regulator measuring height excess |
| 56 | [S404](CP-010-catalogue-E.md) | 83 | Use geometric Langlands-style semistability of a global arithmetic Hecke correspondence |
| 57 | [S422](CP-010-catalogue-E.md) | 83 | Develop a multivariate resultant of additive and multiplicative jet constraints with squarefree content |
| 58 | [S442](CP-010-catalogue-E.md) | 83 | Prove an extremal triple has a canonical descent reducing height while retaining quality |
| 59 | [S482](CP-010-catalogue-E.md) | 83 | Derive exact character-order saturation index for Kummer lifts and target a height-sensitive invariant beyond trace |
| 60 | [S024](CP-010-catalogue-A.md) | 82 | Use p-curvature vanishing to enlarge finite domains of a dual foliation |
| 61 | [S043](CP-010-catalogue-A.md) | 82 | Arithmetic Miyaoka generic semipositivity for logarithmic cotangent on a fibred arithmetic surface |
| 62 | [S065](CP-010-catalogue-A.md) | 82 | Logarithmic p-derivation on a conductor-twisted lattice of sections |
| 63 | [S104](CP-010-catalogue-B.md) | 82 | Use Bombieri–Vaaler Siegel lemma on integral pole-band comparison |
| 64 | [S123](CP-010-catalogue-B.md) | 82 | Lift abc to a polynomial identity by a functor respecting additive and multiplicative structure |
| 65 | [S144](CP-010-catalogue-B.md) | 82 | Use arithmetic geometry of X_0(N) and optimal quotient degrees |
| 66 | [S182](CP-010-catalogue-B.md) | 82 | Use explicit formula for Frey or adjoint L-functions plus period-height relation |
| 67 | [S201](CP-010-catalogue-C.md) | 82 | Prove a sharp exceptional-set theorem for sums of three numbers with small radicals via a structural decomposition |
| 68 | [S243](CP-010-catalogue-C.md) | 82 | Construct an auxiliary flag using repeated Frobenius jets to convert full to truncated counting |
| 69 | [S263](CP-010-catalogue-C.md) | 82 | Arithmetic Ahlfors–Schwarz lemma with global negative curvature of log tangent |
| 70 | [S305](CP-010-catalogue-D.md) | 82 | Use tautological relations psi, kappa and boundary classes to isolate a reduced term |
| 71 | [S324](CP-010-catalogue-D.md) | 82 | Use Rumely capacity under morphisms with exact ramification accounting |
| 72 | [S343](CP-010-catalogue-D.md) | 82 | Exploit unramified extensions of Kummer fields and discriminant lower bounds in towers |
| 73 | [S363](CP-010-catalogue-D.md) | 82 | Compare divisorial log structures with saturated monoids in Frobenius towers |
| 74 | [S384](CP-010-catalogue-D.md) | 82 | Use hypergeometric Picard–Fuchs equations on the Fermat or Legendre family |
| 75 | [S405](CP-010-catalogue-E.md) | 82 | Construct cohomological Lefschetz formula for a Frobenius-modified logarithmic jet complex |
| 76 | [S423](CP-010-catalogue-E.md) | 82 | Use integral polynomial interpolation with adaptive degree depending on support rather than maximum integer |
| 77 | [S443](CP-010-catalogue-E.md) | 82 | Use Kummer lifts and an auxiliary rational correspondence to lower field degree again |
| 78 | [S462](CP-010-catalogue-E.md) | 82 | Construct an ultraproduct of arithmetic jet categories with normalized height and conductor functionals |
| 79 | [S483](CP-010-catalogue-E.md) | 82 | Prove uniform comparison of all geometric cotangent metrics on stable four-pointed models with exact finite descent |
| 80 | [S004](CP-010-catalogue-A.md) | 81 | Cyclic root extraction of one cross-ratio followed by a second independent cover |
| 81 | [S025](CP-010-catalogue-A.md) | 81 | Pólya rationality criterion on the arithmetic cross-ratio formal suspension |
| 82 | [S044](CP-010-catalogue-A.md) | 81 | Use discriminant inequality for stable log jet bundles with controlled vertical defects |
| 83 | [S066](CP-010-catalogue-A.md) | 81 | Compare p-typical and big Witt coordinates of a+b=c |
| 84 | [S084](CP-010-catalogue-A.md) | 81 | Use integral cyclotomic overlaps as a complex with Euler characteristic cancellation |
| 85 | [S105](CP-010-catalogue-B.md) | 81 | Construct multigraded Padé approximants to logarithmic periods |
| 86 | [S124](CP-010-catalogue-B.md) | 81 | Use deformations of a+b=c with prescribed local derivatives and small analytic degree |
| 87 | [S145](CP-010-catalogue-B.md) | 81 | Use modularity lifting to propagate a local depth obstruction to an auxiliary prime |
| 88 | [S164](CP-010-catalogue-B.md) | 81 | Use Selmer varieties of the thrice-punctured projective line and integral polylogarithms |
| 89 | [S183](CP-010-catalogue-B.md) | 81 | Use Dedekind zeta explicit formula to constrain discriminants of all Kummer lifts |
| 90 | [S222](CP-010-catalogue-C.md) | 81 | Exploit the exact cancellation log(a/c) and log(b/c) through a two-scale estimate |
| 91 | [S244](CP-010-catalogue-C.md) | 81 | Use Roth approximation to roots of unity on Kummer covers with varying degree |
| 92 | [S264](CP-010-catalogue-C.md) | 81 | Translate McQuillan tautological inequality for foliations to absolute jets |
| 93 | [S283](CP-010-catalogue-C.md) | 81 | Use energy minimization for Galois orbit measures of Kummer lifts with controlled different |
| 94 | [S306](CP-010-catalogue-D.md) | 81 | Construct a uniform Belyi map in families with conductor-efficient descent |
| 95 | [S325](CP-010-catalogue-D.md) | 81 | Prove an adelic logarithmic potential inequality with support weights |
| 96 | [S344](CP-010-catalogue-D.md) | 81 | Use discriminant bounds for fields generated by auxiliary moduli coordinates with many conjugates |
| 97 | [S364](CP-010-catalogue-D.md) | 81 | Use Kummer log étale descent to build a single global cotangent comparison map |
| 98 | [S385](CP-010-catalogue-D.md) | 81 | Apply Arakelov inequality for variations of Hodge structure to a global arithmetic period map |
| 99 | [S406](CP-010-catalogue-E.md) | 81 | Use an arithmetic Tannakian category and tensor norms to control determinant of cotangent realization |
| 100 | [S424](CP-010-catalogue-E.md) | 81 | Construct integer-valued polynomials on multiplicative S-unit groups using factorial bases |
| 101 | [S444](CP-010-catalogue-E.md) | 81 | Use Belyi self-maps with ramification concentrated over three points to amplify canonical degree |
| 102 | [S463](CP-010-catalogue-E.md) | 81 | Use a compactness argument for normalized adelic Frobenius defect measures |
| 103 | [S484](CP-010-catalogue-E.md) | 81 | Establish a sharp conductor-discriminant transport identity in tame towers and optimize wild overhead |
| 104 | [S005](CP-010-catalogue-A.md) | 80 | Root covers of a general log curve via roots of boundary functions |
| 105 | [S026](CP-010-catalogue-A.md) | 80 | Adelic lemniscates from logarithmic pole-band functions and dual capacities |
| 106 | [S045](CP-010-catalogue-A.md) | 80 | Arithmetic adjunction on a moving marked section combined with a nef absolute canonical class |
| 107 | [S067](CP-010-catalogue-A.md) | 80 | Frobenius descent across the log-different tower with a global horizontal norm |
| 108 | [S085](CP-010-catalogue-A.md) | 80 | Construct q-de Rham logarithmic cotangent with residue at q=1 |
| 109 | [S106](CP-010-catalogue-B.md) | 80 | Use Hermite–Padé on a collection of cyclotomic deformations of a+b=c |
| 110 | [S146](CP-010-catalogue-B.md) | 80 | Apply Ribet level lowering with exponents divisible by a suitable prime |
| 111 | [S165](CP-010-catalogue-B.md) | 80 | Construct global Bloch–Kato Selmer constraint on Tate periods of the Frey curve |
| 112 | [S184](CP-010-catalogue-B.md) | 80 | Try prime ideal theorem for fields generated by high-depth abc data |
| 113 | [S202](CP-010-catalogue-C.md) | 80 | Use sum-product growth of S-units with explicit dependence on weighted support |
| 114 | [S223](CP-010-catalogue-C.md) | 80 | Use lattice reduction on log prime bases after choosing the best local place |
| 115 | [S245](CP-010-catalogue-C.md) | 80 | Apply quantitative Subspace Theorem to normalized high-power factors with small coefficients |
| 116 | [S265](CP-010-catalogue-C.md) | 80 | Construct a Nevanlinna characteristic using normalized Frobenius orbit averages |
| 117 | [S284](CP-010-catalogue-C.md) | 80 | Use equidistribution in a growing tower of Fermat covers and compare archimedean singular values |
| 118 | [S307](CP-010-catalogue-D.md) | 80 | Use log cotangent exact sequence of universal curve plus arithmetic base connection |
| 119 | [S326](CP-010-catalogue-D.md) | 80 | Use arithmetic intersection of section with metrized diagonal after conductor saturation |
| 120 | [S345](CP-010-catalogue-D.md) | 80 | Construct fields with ramification controlled by support but degree growing with excess height |
| 121 | [S365](CP-010-catalogue-D.md) | 80 | Develop a logarithmic version of arithmetic cotangent complex over an absolute base |
| 122 | [S386](CP-010-catalogue-D.md) | 80 | Use monodromy and nilpotent orbit estimates near stable degenerations |
| 123 | [S407](CP-010-catalogue-E.md) | 80 | Relate weight-monodromy for the arithmetic curve to a conductor-sensitive positive form |
| 124 | [S425](CP-010-catalogue-E.md) | 80 | Use exact arithmetic Taylor identity for a+b=c and bound normalized coefficients across all primes |
| 125 | [S445](CP-010-catalogue-E.md) | 80 | Construct new triples from factorization identities with coprime factors shared by original triple |
| 126 | [S464](CP-010-catalogue-E.md) | 80 | Prove tightness of a conductor-normalized distribution of prime valuations via global compatibility |
| 127 | [S485](CP-010-catalogue-E.md) | 80 | Compute Frobenius divided-jet defects at arbitrary thickness and compare global invariant candidates |
| 128 | [S006](CP-010-catalogue-A.md) | 79 | Kummer covers with exponents chosen to divide observed node thicknesses |
| 129 | [S027](CP-010-catalogue-A.md) | 79 | Construct Berkovich annuli with capacity insensitive to node thickness |
| 130 | [S046](CP-010-catalogue-A.md) | 79 | Logarithmic Bogomolov inequality on root stacks of arithmetic surfaces |
| 131 | [S068](CP-010-catalogue-A.md) | 79 | Use a δ-ring enveloping algebra of the marked moduli coordinate |
| 132 | [S086](CP-010-catalogue-A.md) | 79 | Study norm maps along q→q^p as operators on a globally metrized Tate object |
| 133 | [S107](CP-010-catalogue-B.md) | 79 | Auxiliary polynomial with multiplicity conditions at all Galois conjugates of lifted point |
| 134 | [S125](CP-010-catalogue-B.md) | 79 | Arithmetic analogue of Mason–Stothers Wronskian with cross-prime derivative |
| 135 | [S147](CP-010-catalogue-B.md) | 79 | Exploit modular forms of bounded weight with local Steinberg representations |
| 136 | [S166](CP-010-catalogue-B.md) | 79 | Use p-adic étale paths and Frobenius-invariant crystalline paths at all good primes |
| 137 | [S185](CP-010-catalogue-B.md) | 79 | Use character sums to bound additive coincidences of powerful numbers |
| 138 | [S203](CP-010-catalogue-C.md) | 79 | Use multiplicative energy of powerful integers in short intervals and classify high-energy patterns |
| 139 | [S224](CP-010-catalogue-C.md) | 79 | Refine Baker bounds for homogeneous S-unit equations using balanced support partitions |
| 140 | [S246](CP-010-catalogue-C.md) | 79 | Use effective moving-target Subspace Theorem on marked moduli |
| 141 | [S266](CP-010-catalogue-C.md) | 79 | Use hyperbolic uniformization of P^1 minus three points with adelic Schwarz–Pick |
| 142 | [S285](CP-010-catalogue-C.md) | 79 | Exploit equidistribution of roots of unity approximating local boundary data |
| 143 | [S308](CP-010-catalogue-D.md) | 79 | Apply effective boundedness of stable pointed curves and moduli arithmetic charts |
| 144 | [S327](CP-010-catalogue-D.md) | 79 | Exploit global reciprocity for local Green functions of an arithmetic divisor |
| 145 | [S346](CP-010-catalogue-D.md) | 79 | Apply class field theory to conductor-constrained characters of arbitrary order |
| 146 | [S366](CP-010-catalogue-D.md) | 79 | Use log blowups of node ideals to redistribute valuation depth into exceptional strata |
| 147 | [S387](CP-010-catalogue-D.md) | 79 | Exploit period relations from CM Fermat motives in saturated character spaces |
| 148 | [S408](CP-010-catalogue-E.md) | 79 | Build an absolute derived duality pairing on logarithmic jets with local different corrections |
| 149 | [S426](CP-010-catalogue-E.md) | 79 | Find polynomial syzygies among cyclotomic deformations of different additive decompositions |
| 150 | [S446](CP-010-catalogue-E.md) | 79 | Exploit symmetry under the six cross-ratio transformations to optimize local height losses |
| 151 | [S465](CP-010-catalogue-E.md) | 79 | Develop a tropical limiting triangle with an archimedean place carrying all residual height |
| 152 | [S486](CP-010-catalogue-E.md) | 79 | Develop a certified search for global q-jet identities with nonzero determinant and bounded coefficients |
| 153 | [S007](CP-010-catalogue-A.md) | 78 | Galois character eigensheaves of the Fermat canonical system |
| 154 | [S028](CP-010-catalogue-A.md) | 78 | Arithmetic Green kernel of a formal leaf with branch points distributed globally |
| 155 | [S047](CP-010-catalogue-A.md) | 78 | Slope inequality for arithmetic Hodge bundle plus boundary support via semistable reduction |
| 156 | [S069](CP-010-catalogue-A.md) | 78 | Construct cross-prime commutator of Frobenius lifts and bound its defect |
| 157 | [S087](CP-010-catalogue-A.md) | 78 | Cyclotomic resultant pairing on the integral layer lattice |
| 158 | [S108](CP-010-catalogue-B.md) | 78 | Use arithmetic Bézout and multiplicity estimates for a Frobenius foliation |
| 159 | [S126](CP-010-catalogue-B.md) | 78 | Compare q-derivative of q-integer identity with logarithmic derivative on Spec Z |
| 160 | [S148](CP-010-catalogue-B.md) | 78 | Use congruences of modular forms modulo increasingly large powers |
| 161 | [S167](CP-010-catalogue-B.md) | 78 | Try nonabelian reciprocity law on integral log jets |
| 162 | [S186](CP-010-catalogue-B.md) | 78 | Use analytic conductor of varying Galois representations as complexity measure |
| 163 | [S204](CP-010-catalogue-C.md) | 78 | Construct an additive-combinatorial inverse theorem for small radical relative to logarithmic size |
| 164 | [S225](CP-010-catalogue-C.md) | 78 | Use p-adic linear forms at every prime dividing a,b,c and sum savings |
| 165 | [S247](CP-010-catalogue-C.md) | 78 | Employ Ru–Vojta birational Nevanlinna constants on boundary strata |
| 166 | [S267](CP-010-catalogue-C.md) | 78 | Study universal covering maps with arithmetic monodromy and integral formal periods |
| 167 | [S286](CP-010-catalogue-C.md) | 78 | Apply dynamical Green functions for power maps to three boundary points simultaneously |
| 168 | [S309](CP-010-catalogue-D.md) | 78 | Use log canonical models of compactified moduli and positivity of their cotangent |
| 169 | [S328](CP-010-catalogue-D.md) | 78 | Use metrized line comparison via the arithmetic Hodge index and Faltings pairing |
| 170 | [S347](CP-010-catalogue-D.md) | 78 | Use ray class regulators to control the unit ratios arising from a+b=c |
| 171 | [S367](CP-010-catalogue-D.md) | 78 | Use log stacks with parabolic weights tending to zero at ramification layers |
| 172 | [S388](CP-010-catalogue-D.md) | 78 | Use arithmetic Gauss–Manin connection to define Frobenius differential operators on jets |
| 173 | [S409](CP-010-catalogue-E.md) | 78 | Use determinant of global cohomology with Euler characteristic given by reduced support |
| 174 | [S427](CP-010-catalogue-E.md) | 78 | Use Gröbner elimination on Frobenius consistency constraints with effective arithmetic Nullstellensatz |
| 175 | [S447](CP-010-catalogue-E.md) | 78 | Use repeated specialization of polynomial identities to force a contradiction for a fixed prime support |
| 176 | [S466](CP-010-catalogue-E.md) | 78 | Use asymptotic convexity of normalized logarithmic height versus reduced conductor in a graded algebra |
| 177 | [S487](CP-010-catalogue-E.md) | 78 | Test necessary coefficient signs via arithmetic degree and dualization on explicit Fermat covers |
| 178 | [S029](CP-010-catalogue-A.md) | 77 | Use Fekete–Szegő capacity to manufacture algebraic auxiliary points |
| 179 | [S048](CP-010-catalogue-A.md) | 77 | Zariski decomposition of the logarithmic canonical class with reduced vertical negative part |
| 180 | [S070](CP-010-catalogue-A.md) | 77 | Arithmetic differential character of the additive relation à la Buium |
| 181 | [S088](CP-010-catalogue-A.md) | 77 | Prismatic Nygaard filtration and Frobenius slopes in a log tower |
| 182 | [S109](CP-010-catalogue-B.md) | 77 | Build linear forms in normalized jet evaluations and use Liouville |
| 183 | [S127](CP-010-catalogue-B.md) | 77 | Use logarithmic Kodaira–Spencer for a family over an arithmetic surface with varying parameter |
| 184 | [S149](CP-010-catalogue-B.md) | 77 | Compare modular discriminant Δ with reduced cusp divisor through Petersson metrics |
| 185 | [S168](CP-010-catalogue-B.md) | 77 | Exploit Kummer classes in H^1(G_K,Z_p(1)) with a+b=c |
| 186 | [S187](CP-010-catalogue-B.md) | 77 | Exploit Rankin–Selberg periods of congruent modular forms at small primes |
| 187 | [S205](CP-010-catalogue-C.md) | 77 | Split each integer into squarefree and high-power components and use multiple exponents |
| 188 | [S226](CP-010-catalogue-C.md) | 77 | Use logarithmic forms with variable degree Kummer roots to reduce exponents |
| 189 | [S248](CP-010-catalogue-C.md) | 77 | Apply simultaneous approximation at many primes with weights proportional to log p |
| 190 | [S268](CP-010-catalogue-C.md) | 77 | Apply complex logarithmic derivative estimates to an interpolating entire function through arithmetic points |
| 191 | [S287](CP-010-catalogue-C.md) | 77 | Use arithmetic dynamical Belyi correspondence to amplify height without increasing conductor |
| 192 | [S310](CP-010-catalogue-D.md) | 77 | Construct auxiliary stable marked curves with smaller psi but same conductor and compare |
| 193 | [S329](CP-010-catalogue-D.md) | 77 | Build a global resistance network whose energy equals cotangent degree |
| 194 | [S348](CP-010-catalogue-D.md) | 77 | Exploit the global product of local Hilbert symbols for the Steinberg relation |
| 195 | [S368](CP-010-catalogue-D.md) | 77 | Construct tame orbifold different via stacky Riemann–Hurwitz |
| 196 | [S389](CP-010-catalogue-D.md) | 77 | Apply André G-function theory to a nonrational series parametrized by arithmetic moduli |
| 197 | [S410](CP-010-catalogue-E.md) | 77 | Construct an arithmetic shtuka with a global horizontal section forced by a vanishing theorem |
| 198 | [S428](CP-010-catalogue-E.md) | 77 | Construct polynomial discriminants whose squarefree part equals boundary support and compare their roots |
| 199 | [S448](CP-010-catalogue-E.md) | 77 | Seek an induction on number of distinct primes by deleting one large valuation via local descent |
| 200 | [S467](CP-010-catalogue-E.md) | 77 | Apply model-theoretic compactness to S-unit solutions with bounded weighted support |
| 201 | [S488](CP-010-catalogue-E.md) | 77 | Prove absence of a local-only inequality by constructing arbitrary-thickness arcs in every boundary stratum |
| 202 | [S008](CP-010-catalogue-A.md) | 76 | Character sums bounding saturated evaluation determinants |
| 203 | [S009](CP-010-catalogue-A.md) | 76 | Kummer descent with norm-compatible finite-place dual frames |
| 204 | [S030](CP-010-catalogue-A.md) | 76 | Nonarchimedean analytic continuation across all Frobenius translates |
| 205 | [S049](CP-010-catalogue-A.md) | 76 | Arakelov Hodge index applied to a section and an intrinsically normalized Frobenius graph |
| 206 | [S071](CP-010-catalogue-A.md) | 76 | Use Hasse–Schmidt arithmetic derivatives at all primes |
| 207 | [S089](CP-010-catalogue-A.md) | 76 | Use q-binomial divided powers and integral interpolation for additive relation |
| 208 | [S110](CP-010-catalogue-B.md) | 76 | Use Dyson's lemma for multivariate auxiliary forms at local collision loci |
| 209 | [S128](CP-010-catalogue-B.md) | 76 | Seek a characteristic-zero differential field extension with controlled arithmetic specialization |
| 210 | [S150](CP-010-catalogue-B.md) | 76 | Use modular degree versus Néron differential and Manin constant |
| 211 | [S169](CP-010-catalogue-B.md) | 76 | Use syntomic regulator and Beilinson–Deligne pairing of the Steinberg relation |
| 212 | [S188](CP-010-catalogue-B.md) | 76 | Use large sieve for Frobenius classes of Kummer fields to select separating primes |
| 213 | [S206](CP-010-catalogue-C.md) | 76 | Sieve all three prime supports simultaneously after imposing congruences modulo prime powers |
| 214 | [S227](CP-010-catalogue-C.md) | 76 | Use lower bounds for linear forms in periods of the Frey curve |
| 215 | [S249](CP-010-catalogue-C.md) | 76 | Use twisted heights and parametric geometry of numbers for S-unit exponents |
| 216 | [S269](CP-010-catalogue-C.md) | 76 | Use orbifold hyperbolic metrics on Fermat root covers |
| 217 | [S288](CP-010-catalogue-C.md) | 76 | Study unlikely intersections of three power-map orbits on x+y=1 |
| 218 | [S311](CP-010-catalogue-D.md) | 76 | Use stacky automorphism groups to impose constraints on marked cotangent frames |
| 219 | [S330](CP-010-catalogue-D.md) | 76 | Use orthogonal projection of vertical divisors in admissible Arakelov metrics |
| 220 | [S349](CP-010-catalogue-D.md) | 76 | Study embedding problems whose solvability fails for high-depth triples |
| 221 | [S369](CP-010-catalogue-D.md) | 76 | Apply descent of local principal-part comparison after finite stable reduction |
| 222 | [S390](CP-010-catalogue-D.md) | 76 | Use globally bounded diagonals of rational functions as canonical dual formal series |
| 223 | [S411](CP-010-catalogue-E.md) | 76 | Use arithmetic motivic extensions with height regulator and conductor-limited Ext groups |
| 224 | [S429](CP-010-catalogue-E.md) | 76 | Use integer polynomial Mahler measure with small support and nonvanishing at a/c |
| 225 | [S449](CP-010-catalogue-E.md) | 76 | Separate quality excess into dominant-depth and many-moderate-depth regimes |
| 226 | [S468](CP-010-catalogue-E.md) | 76 | Construct nonstandard arithmetic function field from a sequence of high-quality triples |
| 227 | [S489](CP-010-catalogue-E.md) | 76 | Compare possible cotangent normalizations on stable moduli and reject unbounded metric differences |
| 228 | [S010](CP-010-catalogue-A.md) | 75 | Cyclotomic base change to exploit tame ramification away from degree primes |
| 229 | [S031](CP-010-catalogue-A.md) | 75 | Adelic transfinite diameter of a logarithmic jet evaluation set |
| 230 | [S050](CP-010-catalogue-A.md) | 75 | Arithmetic Noether formula with local graph invariants and analytic torsion |
| 231 | [S072](CP-010-catalogue-A.md) | 75 | Frobenius orbit Wronskian on finite jets with conductor-twisted denominators |
| 232 | [S090](CP-010-catalogue-A.md) | 75 | Build a global q-Wronskian using a,b,c orbit points |
| 233 | [S111](CP-010-catalogue-B.md) | 75 | Apply interpolation determinants in high powers of the tautological cotangent |
| 234 | [S129](CP-010-catalogue-B.md) | 75 | Deform via p-adic analytic families then apply local function-field abc |
| 235 | [S151](CP-010-catalogue-B.md) | 75 | Use isogeny volcanoes to lower the minimal discriminant of a Frey curve |
| 236 | [S170](CP-010-catalogue-B.md) | 75 | Use relative p-adic Hodge–Tate weights of cotangent and Frobenius slopes |
| 237 | [S189](CP-010-catalogue-B.md) | 75 | Combine effective Chebotarev with moduli reconstruction from reductions |
| 238 | [S207](CP-010-catalogue-C.md) | 75 | Apply larger sieve to reductions of hypothetical high-quality triples across primes |
| 239 | [S228](CP-010-catalogue-C.md) | 75 | Employ Matveev-type bounds with special multiplicatively independent prime basis |
| 240 | [S250](CP-010-catalogue-C.md) | 75 | Use a degree-one inequality for a rational point on a high-degree Fermat curve |
| 241 | [S270](CP-010-catalogue-C.md) | 75 | Compare Wronskian defect relation with arithmetic local Frobenius defects |
| 242 | [S289](CP-010-catalogue-C.md) | 75 | Use dynamical primitive divisor theorems to force new primes in iterated transforms of counterexamples |
| 243 | [S312](CP-010-catalogue-D.md) | 75 | Apply stable reduction to identify intrinsic psi under finite extension |
| 244 | [S331](CP-010-catalogue-D.md) | 75 | Apply arithmetic Okounkov bodies to conductor-normalized jet spaces |
| 245 | [S350](CP-010-catalogue-D.md) | 75 | Apply Odlyzko-type bounds to Kummer and division fields in an optimized sequence |
| 246 | [S370](CP-010-catalogue-D.md) | 75 | Compare normalization and saturation of cyclotomic root-stack gluing |
| 247 | [S391](CP-010-catalogue-D.md) | 75 | Use Galochkin-type denominator estimates for logarithmic differential equations |
| 248 | [S412](CP-010-catalogue-E.md) | 75 | Apply an absolute analog of Weil's proof over finite fields to a log diagonal |
| 249 | [S430](CP-010-catalogue-E.md) | 75 | Develop a resultant identity for a generalized Frey hyperelliptic curve with optimized exponent |
| 250 | [S450](CP-010-catalogue-E.md) | 75 | Use a weak exponent abc bound to bootstrap via height-amplifying covers |
| 251 | [S469](CP-010-catalogue-E.md) | 75 | Use o-minimal counting on an archimedean log-parametrization of S-unit equations |
| 252 | [S490](CP-010-catalogue-E.md) | 75 | Construct exact adversarial families for every proposed reduced-depth local norm |
| 253 | [S011](CP-010-catalogue-A.md) | 74 | Ramification budget for several simultaneous boundary roots |
| 254 | [S032](CP-010-catalogue-A.md) | 74 | Arithmetic Schwarz lemma for a metrized formal group with conductor-twisted tangent |
| 255 | [S051](CP-010-catalogue-A.md) | 74 | Moriwaki positivity of arithmetic discriminants for adapted vector bundles |
| 256 | [S073](CP-010-catalogue-A.md) | 74 | Use p-adic Taylor expansion of moduli maps and Frobenius trace to kill high depth |
| 257 | [S091](CP-010-catalogue-A.md) | 74 | Habiro evaluation at roots of unity and at 1 via uniqueness |
| 258 | [S112](CP-010-catalogue-B.md) | 74 | Seek a successive-minima gap for the conductor-twisted dual jet lattice |
| 259 | [S130](CP-010-catalogue-B.md) | 74 | Use Wronskian of cyclotomic unit factors after quotienting torsion |
| 260 | [S152](CP-010-catalogue-B.md) | 74 | Use isogeny estimates to control simultaneous Tate parameters |
| 261 | [S171](CP-010-catalogue-B.md) | 74 | Study ramification filtration of unipotent fundamental group at degenerate primes |
| 262 | [S190](CP-010-catalogue-B.md) | 74 | Use distribution of smooth numbers and shifted smooth numbers with individual exceptional control |
| 263 | [S208](CP-010-catalogue-C.md) | 74 | Produce many related triples from a counterexample and exploit density estimates |
| 264 | [S229](CP-010-catalogue-C.md) | 74 | Apply refined two-log estimates when one summand has few prime factors |
| 265 | [S251](CP-010-catalogue-C.md) | 74 | Use Faltings–Wüstholz product theorem on auxiliary jet maps |
| 266 | [S271](CP-010-catalogue-C.md) | 74 | Develop a mixed-characteristic analogue of Ahlfors covering surfaces |
| 267 | [S290](CP-010-catalogue-C.md) | 74 | Use entropy of invariant measures under global Frobenius correspondences |
| 268 | [S313](CP-010-catalogue-D.md) | 74 | Exploit universal curve's relative dualizing line and determinant of cohomology |
| 269 | [S332](CP-010-catalogue-D.md) | 74 | Use admissible Green functions on graph refinements induced by ramified descent |
| 270 | [S351](CP-010-catalogue-D.md) | 74 | Use discriminant of Galois orbit points under several independent embeddings |
| 271 | [S371](CP-010-catalogue-D.md) | 74 | Use derived log cotangent complex and determinant functor in a tower |
| 272 | [S392](CP-010-catalogue-D.md) | 74 | Try differential Galois theory to force nonalgebraicity of a dual suspension |
| 273 | [S413](CP-010-catalogue-E.md) | 74 | Seek a global categorical norm as a spectral radius of Frobenius on inverse cotangent |
| 274 | [S431](CP-010-catalogue-E.md) | 74 | Use p-adic Newton polygons of auxiliary polynomial whose coefficients encode all three summands |
| 275 | [S451](CP-010-catalogue-E.md) | 74 | Prove sharp abc for triples with at most k high-power factors and reduce the general case |
| 276 | [S470](CP-010-catalogue-E.md) | 74 | Apply Pila–Wilkie to a uniform definable family indexed by prime sets |
| 277 | [S491](CP-010-catalogue-E.md) | 74 | Find the weakest uniform discriminant-height bound on fixed Fermat curves that would yield a prescribed abc exponent |
| 278 | [S012](CP-010-catalogue-A.md) | 73 | Optimize ramification exponents using prime degrees in a short interval |
| 279 | [S033](CP-010-catalogue-A.md) | 73 | Bost algebraization on a product of marked curves with diagonal germ |
| 280 | [S052](CP-010-catalogue-A.md) | 73 | Arithmetic volume differentiability for conductor-twisted psi along boundary |
| 281 | [S074](CP-010-catalogue-A.md) | 73 | Study simultaneous congruences of Fermat quotients at good primes |
| 282 | [S092](CP-010-catalogue-A.md) | 73 | Compare q-cyclotomic units at different prime powers through regulators |
| 283 | [S113](CP-010-catalogue-B.md) | 73 | Use exterior-power slope filtration to discard a small exceptional jet subspace |
| 284 | [S131](CP-010-catalogue-B.md) | 73 | Apply function-field Vojta to universal marked moduli over a curve carrying arithmetic data |
| 285 | [S153](CP-010-catalogue-B.md) | 73 | Study rational torsion points of modular representations after Kummer lifting |
| 286 | [S172](CP-010-catalogue-B.md) | 73 | Use anabelian reconstruction of marked moduli from Galois representations |
| 287 | [S191](CP-010-catalogue-B.md) | 73 | Try circle method on a+b=c with variable powerful parts |
| 288 | [S209](CP-010-catalogue-C.md) | 73 | Apply Balog–Szemerédi–Gowers to a family of near-extremal S-unit triples |
| 289 | [S230](CP-010-catalogue-C.md) | 73 | Use interpolation determinants for simultaneous archimedean and p-adic logs |
| 290 | [S252](CP-010-catalogue-C.md) | 73 | Develop p-adic Roth bound at the prime of maximal valuation and sum residual bounds |
| 291 | [S272](CP-010-catalogue-C.md) | 73 | Use complex Schwarz lemma on stable moduli and compatible finite-place discs |
| 292 | [S291](CP-010-catalogue-C.md) | 73 | Construct an adelic Markov operator with conductor-weighted Dirichlet form |
| 293 | [S314](CP-010-catalogue-D.md) | 73 | Seek effective comparison of psi and Hodge height on a log compactification |
| 294 | [S333](CP-010-catalogue-D.md) | 73 | Compare local nonarchimedean canonical measures to archimedean equilibrium measures |
| 295 | [S352](CP-010-catalogue-D.md) | 73 | Exploit tame inertia of the Frey curve's torsion fields after level lowering |
| 296 | [S372](CP-010-catalogue-D.md) | 73 | Exploit stacky heights with inertia correction at each bad prime |
| 297 | [S393](CP-010-catalogue-D.md) | 73 | Use variations of Hodge metrics on relative cotangent and Griffiths curvature |
| 298 | [S414](CP-010-catalogue-E.md) | 73 | Exploit monoidal functoriality and trace identities to constrain local layer rescalings |
| 299 | [S432](CP-010-catalogue-E.md) | 73 | Seek exact identities between gcds of divided-power binomial coefficients and radical of triple |
| 300 | [S452](CP-010-catalogue-E.md) | 73 | Establish an asymptotic gap for quality of triples with a fixed summand then uniformize |
| 301 | [S471](CP-010-catalogue-E.md) | 73 | Use ultrametric compactness of normalized local models and archimedean stable compactification |
| 302 | [S492](CP-010-catalogue-E.md) | 73 | Develop symbolic character pairing tests for nontrivial Kummer relations and split étale algebras |
| 303 | [S013](CP-010-catalogue-A.md) | 72 | Replace Fermat covers by generalized superelliptic curves |
| 304 | [S034](CP-010-catalogue-A.md) | 72 | Siciak extremal functions on an arithmetic compactification of jet space |
| 305 | [S053](CP-010-catalogue-A.md) | 72 | Arithmetic Hilbert–Samuel with logarithmic singular metrics and moving sections |
| 306 | [S075](CP-010-catalogue-A.md) | 72 | Lift stable moduli to formal δ-schemes and use arithmetic tangent obstruction |
| 307 | [S093](CP-010-catalogue-A.md) | 72 | Use q-Mahler measure and sparse cyclotomic factorization |
| 308 | [S114](CP-010-catalogue-B.md) | 72 | Apply arithmetic Hilbert function estimates to sparse Frobenius monomial systems |
| 309 | [S132](CP-010-catalogue-B.md) | 72 | Use formal arcs at boundary to derive a global differential inequality on moduli |
| 310 | [S154](CP-010-catalogue-B.md) | 72 | Use Frey elliptic curve in general position at auxiliary primes |
| 311 | [S173](CP-010-catalogue-B.md) | 72 | Try a global p-adic Simpson correspondence for integral jet objects |
| 312 | [S192](CP-010-catalogue-B.md) | 72 | Use multiplicative convolution of weights penalizing radical while rewarding size |
| 313 | [S210](CP-010-catalogue-C.md) | 72 | Use additive energy bounds in multiplicative subgroups modulo many primes |
| 314 | [S231](CP-010-catalogue-C.md) | 72 | Develop a regulator bound for the subgroup generated by a/c and b/c |
| 315 | [S253](CP-010-catalogue-C.md) | 72 | Use integral points on complements of hyperplane arrangements with subspace rigidity |
| 316 | [S273](CP-010-catalogue-C.md) | 72 | Use Nevanlinna jet differentials vanishing on boundary in high dimension |
| 317 | [S292](CP-010-catalogue-C.md) | 72 | Use equidistribution of Hecke orbits on modular curves in a limiting high-quality family |
| 318 | [S315](CP-010-catalogue-D.md) | 72 | Use log Torelli and arithmetic estimates for Jacobians with marked sections |
| 319 | [S334](CP-010-catalogue-D.md) | 72 | Use adelic Monge–Ampère energy and variational positivity for moving marks |
| 320 | [S353](CP-010-catalogue-D.md) | 72 | Use Minkowski bound on generators of a Kummer field and rewrite lifted points in small generators |
| 321 | [S373](CP-010-catalogue-D.md) | 72 | Construct global root construction along all primes dividing conductor |
| 322 | [S394](CP-010-catalogue-D.md) | 72 | Use regular singular connection on log moduli with residues bounded by support |
| 323 | [S415](CP-010-catalogue-E.md) | 72 | Use exact sequences in a global modification category and an Euler-characteristic inequality |
| 324 | [S433](CP-010-catalogue-E.md) | 72 | Construct rational approximants from continued fraction of a/c constrained by abc support |
| 325 | [S453](CP-010-catalogue-E.md) | 72 | Use primitive divisor results for a sequence constructed from a counterexample |
| 326 | [S472](CP-010-catalogue-E.md) | 72 | Use a variational principle for extremal normalized height sequences |
| 327 | [S493](CP-010-catalogue-E.md) | 72 | Compute exact degree and boundary class of psi under forgetting maps for all genus-zero markings |
| 328 | [S014](CP-010-catalogue-A.md) | 71 | Nonabelian covers with inertia cyclic of large order |
| 329 | [S035](CP-010-catalogue-A.md) | 71 | Cartan-type estimates for an auxiliary function with all local analytic radii |
| 330 | [S054](CP-010-catalogue-A.md) | 71 | Semipositive Deligne pairings with boundary correction on a universal curve |
| 331 | [S076](CP-010-catalogue-A.md) | 71 | Higher arithmetic jet schemes of G_m with additive relation as closed subscheme |
| 332 | [S094](CP-010-catalogue-A.md) | 71 | Analyze derivative at q=1 of a cyclotomic Mason identity |
| 333 | [S115](CP-010-catalogue-B.md) | 71 | Use extrapolation along compatible finite-place analytic discs |
| 334 | [S133](CP-010-catalogue-B.md) | 71 | Compare logarithmic jet integrals with arithmetic differential characters via specialization |
| 335 | [S155](CP-010-catalogue-B.md) | 71 | Use modular symbol periods and integral homology lattices |
| 336 | [S174](CP-010-catalogue-B.md) | 71 | Use de Rham path torsor periods and mixed Tate motivic relations |
| 337 | [S193](CP-010-catalogue-B.md) | 71 | Use Rankin trick to count triples with large quality |
| 338 | [S211](CP-010-catalogue-C.md) | 71 | Compare weighted radical counts with entropy of prime exponent vectors |
| 339 | [S232](CP-010-catalogue-C.md) | 71 | Use explicit S-unit reduction via de Weger lattice techniques with symbolic prime sets |
| 340 | [S254](CP-010-catalogue-C.md) | 71 | Exploit GCD bounds from Subspace Theorem for multiplicatively independent S-units |
| 341 | [S274](CP-010-catalogue-C.md) | 71 | Try an arithmetic Nochka weight construction to optimize coefficient one |
| 342 | [S293](CP-010-catalogue-C.md) | 71 | Apply Yuan-type variational principle to a family of metrics approaching truncated counting |
| 343 | [S316](CP-010-catalogue-D.md) | 71 | Use bounded gonality maps on arbitrary fixed genus pointed curves |
| 344 | [S335](CP-010-catalogue-D.md) | 71 | Use arithmetic capacities of complements of sections in a family |
| 345 | [S354](CP-010-catalogue-D.md) | 71 | Use class number bounds and capitulation of ideals of abc factors |
| 346 | [S374](CP-010-catalogue-D.md) | 71 | Use log smoothness over a base with reduced arithmetic divisors as a form of curvature |
| 347 | [S395](CP-010-catalogue-D.md) | 71 | Apply transcendence of periods to rule out exact large-height cancellations |
| 348 | [S416](CP-010-catalogue-E.md) | 71 | Apply a motivic conductor formula to the determinant of relative log cohomology |
| 349 | [S434](CP-010-catalogue-E.md) | 71 | Use integral closure of monomial subalgebras to discard redundant powers before computing determinant |
| 350 | [S454](CP-010-catalogue-E.md) | 71 | Apply gcd descent using Euclidean algorithm and control radical of remainders |
| 351 | [S473](CP-010-catalogue-E.md) | 71 | Explore entropy of limiting valuation measures under a+b=c with global additive structure |
| 352 | [S494](CP-010-catalogue-E.md) | 71 | Formalize the normalized tame different and wild overhead lemmas in Lean |
| 353 | [S015](CP-010-catalogue-A.md) | 70 | Fermat Jacobian isotypic decomposition and height bounds via CM |
| 354 | [S036](CP-010-catalogue-A.md) | 70 | Use reciprocal capacity of complements rather than embedded disc radius |
| 355 | [S055](CP-010-catalogue-A.md) | 70 | Arakelov Hodge index on finite log covers followed by normalized trace |
| 356 | [S077](CP-010-catalogue-A.md) | 70 | Use Frobenius-invariant periods of logarithmic connections to define global norm |
| 357 | [S095](CP-010-catalogue-A.md) | 70 | Prismatic descent of finite gluing complexes across ramification |
| 358 | [S116](CP-010-catalogue-B.md) | 70 | Build a rational function with many prescribed zeros and bounded poles via Riemann–Roch |
| 359 | [S134](CP-010-catalogue-B.md) | 70 | Try a family of number fields specializing algebraic function fields with discriminant budgets |
| 360 | [S156](CP-010-catalogue-B.md) | 70 | Apply effective Shafarevich for elliptic curves then optimize level dependence |
| 361 | [S175](CP-010-catalogue-B.md) | 70 | Exploit local p-adic logarithm linear dependence forced by a global Selmer condition |
| 362 | [S194](CP-010-catalogue-B.md) | 70 | Estimate gcd of shifted products via prime distribution in arithmetic progressions |
| 363 | [S212](CP-010-catalogue-C.md) | 70 | Use combinatorial Nullstellensatz on exponent-vector residue classes |
| 364 | [S213](CP-010-catalogue-C.md) | 70 | Apply determinant method to points with constrained smoothness and radical |
| 365 | [S233](CP-010-catalogue-C.md) | 70 | Combine bounds on greatest prime factor and total number of prime factors |
| 366 | [S255](CP-010-catalogue-C.md) | 70 | Use distribution of gcds of b^n−1 and c^m−1 as a local depth amplifier |
| 367 | [S275](CP-010-catalogue-C.md) | 70 | Use harmonic maps into Bruhat–Tits buildings and archimedean symmetric spaces |
| 368 | [S294](CP-010-catalogue-C.md) | 70 | Use quantitative equidistribution to rule out rare simultaneous local concentrations |
| 369 | [S317](CP-010-catalogue-D.md) | 70 | Develop a combinatorial metric on stable dual graphs compatible with psi |
| 370 | [S336](CP-010-catalogue-D.md) | 70 | Use small sections of a fixed ample arithmetic line to separate conductor strata |
| 371 | [S355](CP-010-catalogue-D.md) | 70 | Analyze ramification groups in a tower designed from repeated additive relations |
| 372 | [S375](CP-010-catalogue-D.md) | 70 | Study perfectoid towers of marked curves with tilting and cotangent descent |
| 373 | [S396](CP-010-catalogue-D.md) | 70 | Use arithmetic nilpotent orbit comparison between different p-adic degenerations |
| 374 | [S417](CP-010-catalogue-E.md) | 70 | Build a global cohomological complex of arithmetic principal parts with boundary differential |
| 375 | [S435](CP-010-catalogue-E.md) | 70 | Explore modular reduction of integer-valued polynomials at all primes simultaneously |
| 376 | [S455](CP-010-catalogue-E.md) | 70 | Use Frey isogenies to find a lower-height representative with same conductor and derive original height comparison |
| 377 | [S474](CP-010-catalogue-E.md) | 70 | Use an arithmetic analog of Gromov compactness for Frobenius-modified curves |
| 378 | [S495](CP-010-catalogue-E.md) | 70 | Certify a finite exceptional range after a hypothetical effective asymptotic estimate |
| 379 | [S016](CP-010-catalogue-A.md) | 69 | Unramified cover of a fixed high-genus Kummer curve to amplify genus |
| 380 | [S037](CP-010-catalogue-A.md) | 69 | Bertrandias rationality with positive density rather than all primes |
| 381 | [S056](CP-010-catalogue-A.md) | 69 | Mumford good metrics on log tangent with explicit boundary current |
| 382 | [S078](CP-010-catalogue-A.md) | 69 | Combine p-curvature on residue fields with integral principal-part stabilization |
| 383 | [S096](CP-010-catalogue-A.md) | 69 | Use prismatic syntomic regulator with reduced support and archimedean realization |
| 384 | [S117](CP-010-catalogue-B.md) | 69 | Try a quantitative zero lemma for noncommuting Frobenius words |
| 385 | [S135](CP-010-catalogue-B.md) | 69 | Use arithmetic analogue of logarithmic Gauss–Manin curvature identity |
| 386 | [S157](CP-010-catalogue-B.md) | 69 | Use modular polynomial relations under Hecke correspondences to amplify height |
| 387 | [S176](CP-010-catalogue-B.md) | 69 | Use p-adic period growth of Tate curves after cyclotomic twists |
| 388 | [S195](CP-010-catalogue-B.md) | 69 | Use Linnik-type bounds for primitive primes in high powers |
| 389 | [S214](CP-010-catalogue-C.md) | 69 | Use geometry of numbers on logarithms of S-units and additive hypersurface curvature |
| 390 | [S234](CP-010-catalogue-C.md) | 69 | Use lower bounds for p-adic logarithms of cyclotomic units in Kummer towers |
| 391 | [S256](CP-010-catalogue-C.md) | 69 | Apply moving hypersurface approximation to high Veronese embeddings |
| 392 | [S276](CP-010-catalogue-C.md) | 69 | Exploit hyperbolic area of marked curves uniform in moduli |
| 393 | [S295](CP-010-catalogue-C.md) | 69 | Compare canonical dynamical heights along several maps with disjoint bad loci |
| 394 | [S318](CP-010-catalogue-D.md) | 69 | Use tropical compactification and piecewise-linear height optimization |
| 395 | [S337](CP-010-catalogue-D.md) | 69 | Try a global arithmetic maximum principle for functions of node thickness |
| 396 | [S356](CP-010-catalogue-D.md) | 69 | Use local conductor-discriminant formula for the character family of a Kummer cover |
| 397 | [S376](CP-010-catalogue-D.md) | 69 | Use pro-étale descent of a finite-rank normalized lattice |
| 398 | [S397](CP-010-catalogue-D.md) | 69 | Exploit Néron–Tate metric on Jacobian through Abel–Jacobi map of mark |
| 399 | [S418](CP-010-catalogue-E.md) | 69 | Try a categorification of the product formula into a positive norm identity |
| 400 | [S436](CP-010-catalogue-E.md) | 69 | Use arithmetic Nullstellensatz certificates for forbidden prime-power patterns |
| 401 | [S456](CP-010-catalogue-E.md) | 69 | Exploit binomial factorization of c^m−a^m and inherited b |
| 402 | [S475](CP-010-catalogue-E.md) | 69 | Use nonstandard algebraic geometry to derive a geometric function-field counterexample |
| 403 | [S496](CP-010-catalogue-E.md) | 69 | Compare all candidate inequalities against known high-quality abc triples using exact integer arithmetic |
| 404 | [S017](CP-010-catalogue-A.md) | 68 | Kummer torsors on Néron models with integral trace pairing |
| 405 | [S038](CP-010-catalogue-A.md) | 68 | Archimedean entire continuation after a global uniformizing lift |
| 406 | [S057](CP-010-catalogue-A.md) | 68 | Arakelov self-intersection via graph resistance on stable reduction |
| 407 | [S097](CP-010-catalogue-A.md) | 68 | q-difference equation for normalized pole functions and capacity estimate |
| 408 | [S118](CP-010-catalogue-B.md) | 68 | Use Cauchy interpolation and integer-valued polynomial bases to save factorials |
| 409 | [S136](CP-010-catalogue-B.md) | 68 | Use Mason in all residue characteristics with Frobenius exceptions removed |
| 410 | [S158](CP-010-catalogue-B.md) | 68 | Try canonical height of the Frey rational 2-torsion section |
| 411 | [S177](CP-010-catalogue-B.md) | 68 | Compare arithmetic fundamental group of root stacks with inertia truncated |
| 412 | [S196](CP-010-catalogue-B.md) | 68 | Seek a universal prime factor of c sufficiently large using analytic primes in short intervals |
| 413 | [S215](CP-010-catalogue-C.md) | 68 | Use hypergraph removal for multiplicative supports of a+b=c |
| 414 | [S235](CP-010-catalogue-C.md) | 68 | Apply an effective irrationality measure to logarithm ratios of integers |
| 415 | [S257](CP-010-catalogue-C.md) | 68 | Try effective Roth on one fixed algebraic curve with general-position marked point |
| 416 | [S277](CP-010-catalogue-C.md) | 68 | Apply analytic torsion anomaly formula to the hyperbolic/canonical metric change |
| 417 | [S296](CP-010-catalogue-C.md) | 68 | Use symbolic dynamics of valuations under subtraction and multiplication |
| 418 | [S319](CP-010-catalogue-D.md) | 68 | Use rigidity of maps to moduli from arithmetic curves with specified reduction |
| 419 | [S338](CP-010-catalogue-D.md) | 68 | Estimate Arakelov norms of Deligne pairings under root extraction |
| 420 | [S357](CP-010-catalogue-D.md) | 68 | Apply discriminant bounds for number fields of fixed degree and finite bad support |
| 421 | [S377](CP-010-catalogue-D.md) | 68 | Use arithmetic stack intersection with wild stabilizers to count bad places once |
| 422 | [S398](CP-010-catalogue-D.md) | 68 | Use Hodge filtration and Frobenius slope matching at each good prime |
| 423 | [S419](CP-010-catalogue-E.md) | 68 | Construct a comparison through the Fargues–Fontaine curve at every prime and glue |
| 424 | [S437](CP-010-catalogue-E.md) | 68 | Exploit polynomial identities from elliptic division polynomials and primitive factors |
| 425 | [S457](CP-010-catalogue-E.md) | 68 | Prove no counterexample of minimal radical can have certain local exponent patterns |
| 426 | [S476](CP-010-catalogue-E.md) | 68 | Construct a finite-dimensional limiting slope polygon for growing jet rank |
| 427 | [S497](CP-010-catalogue-E.md) | 68 | Use interval arithmetic to audit archimedean norms on degenerating stable families |
| 428 | [S018](CP-010-catalogue-A.md) | 67 | Use gonality of Fermat covers to force nontrivial orbit relations |
| 429 | [S058](CP-010-catalogue-A.md) | 67 | Arithmetic canonical class via dualizing complex of a hypothetical absolute base |
| 430 | [S079](CP-010-catalogue-A.md) | 67 | Arithmetic differential of the product radical using squarefree support |
| 431 | [S098](CP-010-catalogue-A.md) | 67 | Apply cyclotomic polynomial height bounds to auxiliary q-functions |
| 432 | [S137](CP-010-catalogue-B.md) | 67 | Obtain degree bound from a tropical function-field abc on a skeleton |
| 433 | [S178](CP-010-catalogue-B.md) | 67 | Use crystalline cohomology of a family with bounded Frobenius trace |
| 434 | [S197](CP-010-catalogue-B.md) | 67 | Use spectral gap in arithmetic groups acting on congruence quotients |
| 435 | [S216](CP-010-catalogue-C.md) | 67 | Analyze prime-factor graphs of coprime triples with extremal quality |
| 436 | [S236](CP-010-catalogue-C.md) | 67 | Use complex logarithm branches to impose an extra independent relation |
| 437 | [S258](CP-010-catalogue-C.md) | 67 | Use a local exceptional-subspace classification specialized to P^1 minus three points |
| 438 | [S278](CP-010-catalogue-C.md) | 67 | Use complex normal families to extract a limiting degenerate curve from counterexamples |
| 439 | [S297](CP-010-catalogue-C.md) | 67 | Use dynamical Mahler measure on the q-integer relation |
| 440 | [S339](CP-010-catalogue-D.md) | 67 | Use log poles in singular hermitian metrics to offset finite vertical contributions |
| 441 | [S358](CP-010-catalogue-D.md) | 67 | Use global norm residue symbols and higher reciprocity on a triple |
| 442 | [S378](CP-010-catalogue-D.md) | 67 | Construct toroidal model with all contact orders one via alterations |
| 443 | [S399](CP-010-catalogue-D.md) | 67 | Use Deligne canonical extension of connection across stable boundary |
| 444 | [S438](CP-010-catalogue-E.md) | 67 | Apply irreducibility criteria to a polynomial constructed from a high-quality triple |
| 445 | [S458](CP-010-catalogue-E.md) | 67 | Use special exponent cases proved by generalized Fermat methods as a covering of exponent vectors |
| 446 | [S477](CP-010-catalogue-E.md) | 67 | Use logical transfer from all sufficiently large finite fields with uniform estimates |
| 447 | [S498](CP-010-catalogue-E.md) | 67 | Construct quantitative counterexamples to replacing field discriminant by discriminant of a monomial order |
| 448 | [S039](CP-010-catalogue-A.md) | 66 | Optimize adelic condenser capacity between two distinguished markings |
| 449 | [S059](CP-010-catalogue-A.md) | 66 | Use stable reduction and arithmetic Riemann–Roch on finite jet truncations |
| 450 | [S119](CP-010-catalogue-B.md) | 66 | Optimize choice of jet rank asymptotically in h and r |
| 451 | [S138](CP-010-catalogue-B.md) | 66 | Use formal differentiation with respect to a transcendental lift of p |
| 452 | [S159](CP-010-catalogue-B.md) | 66 | Use comparison of minimal and stable discriminant after semistable extension |
| 453 | [S198](CP-010-catalogue-B.md) | 66 | Apply effective GRH-Chebotarev conditionally as a small-prime selector |
| 454 | [S217](CP-010-catalogue-C.md) | 66 | Use entropy compression of prime power factorizations to exclude all high-quality triples |
| 455 | [S237](CP-010-catalogue-C.md) | 66 | Exploit continued fractions for pairs of S-units with two fixed primes |
| 456 | [S298](CP-010-catalogue-C.md) | 66 | Try thermodynamic formalism on adelic prime-factor patterns |
| 457 | [S359](CP-010-catalogue-D.md) | 66 | Combine cyclotomic class field towers with integral trace normalization |
| 458 | [S379](CP-010-catalogue-D.md) | 66 | Use logarithmic principalization to separate boundary branches uniformly |
| 459 | [S439](CP-010-catalogue-E.md) | 66 | Construct determinant with prime support in its squarefree content using Smith normal form |
| 460 | [S459](CP-010-catalogue-E.md) | 66 | Establish uniform estimates for high-quality triples in a bounded archimedean ratio region |
| 461 | [S478](CP-010-catalogue-E.md) | 66 | Try compactness of bounded-degree fields with bounded root discriminant then control S |
| 462 | [S499](CP-010-catalogue-E.md) | 66 | Derive reproducible linear programming feasibility tests for proposed slope inequalities |
| 463 | [S099](CP-010-catalogue-A.md) | 65 | Use q-deformation of function-field abc and count only primitive factors |
| 464 | [S139](CP-010-catalogue-B.md) | 65 | Construct universal arithmetic derivation on a q-ring with evaluation q=1 |
| 465 | [S179](CP-010-catalogue-B.md) | 65 | Use p-adic uniformization of general pointed curves |
| 466 | [S218](CP-010-catalogue-C.md) | 65 | Use inverse sieve to identify algebraic parametrizations of high-quality triples |
| 467 | [S238](CP-010-catalogue-C.md) | 65 | Use logarithmic forms in a product of all primes of S as a single generator |
| 468 | [S259](CP-010-catalogue-C.md) | 65 | Use nonquantitative S-unit finiteness followed by numerical maximization |
| 469 | [S279](CP-010-catalogue-C.md) | 65 | Compare tropical Nevanlinna counting functions at all finite places |
| 470 | [S299](CP-010-catalogue-C.md) | 65 | Use Northcott plus equidistribution of almost minimal-height algebraic numbers |
| 471 | [S320](CP-010-catalogue-D.md) | 65 | Use ampleness of psi or its tensor powers as upper height control |
| 472 | [S420](CP-010-catalogue-E.md) | 65 | Use positivity of local Artin factors to bound psi |
| 473 | [S440](CP-010-catalogue-E.md) | 65 | Use universal integer identities preserved by specialization from a finite algebraic family |
| 474 | [S460](CP-010-catalogue-E.md) | 65 | Use computational records of maximal abc quality to conjecture a stronger descent inequality |
| 475 | [S479](CP-010-catalogue-E.md) | 65 | Use effective Noetherianity of algebraic families to bound exceptional degeneration types |
| 476 | [S500](CP-010-catalogue-E.md) | 65 | Run exact prime-exponent and finite-level cyclotomic checks to reject unsupported global identities |
| 477 | [S019](CP-010-catalogue-A.md) | 64 | Fermat–Catalan reduction when multiplicities share a large common divisor |
| 478 | [S199](CP-010-catalogue-B.md) | 64 | Use zeta zero statistics to predict extreme abc quality |
| 479 | [S219](CP-010-catalogue-C.md) | 64 | Try an extremal optimization over feasible exponent distributions |
| 480 | [S239](CP-010-catalogue-C.md) | 64 | Apply sharp Baker estimates to fixed S then pass to varying S by compactness |
| 481 | [S300](CP-010-catalogue-C.md) | 64 | Use equidistribution of rational reductions modulo many primes |
| 482 | [S340](CP-010-catalogue-D.md) | 64 | Compare arbitrary adelic norms by a uniform determinant inequality |
| 483 | [S380](CP-010-catalogue-D.md) | 64 | Replace full boundary by its reduced pullback inside a divisor equality |
| 484 | [S400](CP-010-catalogue-D.md) | 64 | Assume Grothendieck–Katz p-curvature alone gives the target |
| 485 | [S480](CP-010-catalogue-E.md) | 64 | Attempt proof by compactness of the stable moduli stack alone |
| 486 | [S040](CP-010-catalogue-A.md) | 63 | Use elementary coefficient product formula on a radius product greater than one |
| 487 | [S060](CP-010-catalogue-A.md) | 63 | Apply ordinary arithmetic nefness of psi directly |
| 488 | [S120](CP-010-catalogue-B.md) | 63 | Use Minkowski on arbitrary adelic lattices without extra structure |
| 489 | [S160](CP-010-catalogue-B.md) | 63 | Invoke modularity alone as proof of Szpiro |
| 490 | [S220](CP-010-catalogue-C.md) | 63 | Use probabilistic independence of prime factors as a first moment estimate |
| 491 | [S240](CP-010-catalogue-C.md) | 63 | Use known exponential S-unit height bounds as a bootstrap |
| 492 | [S260](CP-010-catalogue-C.md) | 63 | Apply the ordinary Subspace Theorem directly with a fixed set S |
| 493 | [S280](CP-010-catalogue-C.md) | 63 | Transfer a function-field second main theorem verbatim to number fields |
| 494 | [S360](CP-010-catalogue-D.md) | 63 | Infer height bound from root discriminant of the ambient field alone |
| 495 | [S080](CP-010-catalogue-A.md) | 61 | Iterate δ_p until a prime power is stripped to a unit |
| 496 | [S140](CP-010-catalogue-B.md) | 61 | Treat the ordinary derivative of integers as a nonzero arithmetic derivation |
| 497 | [S180](CP-010-catalogue-B.md) | 61 | Deduce abc solely from good reduction of crystalline representations outside S |
| 498 | [S020](CP-010-catalogue-A.md) | 60 | Try Hermite finiteness on Kummer fields and effective rational-point search |
| 499 | [S100](CP-010-catalogue-A.md) | 60 | Collapse all cyclotomic layers at p by quotienting the index lattice |
| 500 | [S200](CP-010-catalogue-B.md) | 60 | Infer abc directly from ERH |
