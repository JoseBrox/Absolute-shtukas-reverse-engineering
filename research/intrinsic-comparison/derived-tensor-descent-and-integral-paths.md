# CP093-N/P — Sharp native derived tensor descent and integral obstruction of the prescribed precision paths

F0.7b-M/T, F0.7a-R, F0.5c-C/E/D, G-Amp. 14 December 2026; Main D-012, baseline bc3ed8065ee2aae44a5e3664b91531a2868f2654. New proofs here on explicitly specified native categories, independent review pending. No absolute-base identification, independent degree inequality, or external ATG/ACH general comparison theorem assumed.

## N1. A natural sharp quantitative monoidal comparison, including the whole derived category of perfect root coefficients

Let A be a DVR, uniformizer pi, and R=A[z]/(z^m-pi), m>=1, graded by Z/m with z in grade one. This is the actual AKS18–19/CP086-G finite root coefficient (not a product of geometric points). The finite root stack is [Spec R / mu_m]; graded modules, including in residue characteristic dividing m, are its quasi-coherent modules. Degree zero is the exact invariants functor C. Work with any finite collection X_1,...,X_s of bounded perfect complexes of graded R-modules, s>=1, with degree-zero graded differentials and maps. All tensor products in the statement are derived. In particular this includes the actual T20 coherent Hodge symmetric specializations, torsion, and H14 finite perfect coherent presentations, not only their generic free images.

There is the natural multiplication/balancing comparison

    e: tensor_A C(X_i) -> C(tensor_R X_i).

Set N_s(m)=floor(s(m-1)/m)=s-ceil(s/m). For **every integer N>=N_s(m)** there is a natural map

    b_N: C(tensor_R X_i) -> tensor_A C(X_i)

such that both composites are exactly pi^N times the identity, in the derived category and on the chosen termwise projective complexes. It is equivariant for permutations of factors, natural in all genuine graded arrows, compatible with arbitrary finite marked diagrams of these complexes, and coherent under iteration with additive clearing budgets. No assumption of splitting mu_m, semisimplicity, flatness of cohomology, or bounded Tor uniformly in s.

Proof. Choose bounded graded projective resolutions (the root DVR has homogeneous free presentations). Their graded pieces are finite projective A-modules, so termwise degree-zero projection and tensor compute the stated functors. For a homogeneous elementary tensor x=x_1 tensor ... tensor x_s of total grade zero, write d_i=grade(x_i), r_i=(-d_i mod m) in [0,m-1], and q=sum r_i/m. Then q is an integer in [0,N_s(m)]. Define

    b_N(x)=pi^(N-q) tensor_i (z^r_i x_i).                    (N1)

This has genuine grade-zero entries and no division by a nonunit. Verify R-balancing on a generator z, moving it between any two slots. Before inserting z the sum of grades is -1 modulo m. For the unmodified residuals r_i, inserting z in slot i changes its residual to r_i-1+m*1_(r_i=0); multiplication on that slot gives z^r_i x_i times pi^1_(r_i=0). The change in q is exactly the same extra integer, independent of the slot except for that cancelled contribution. The resulting total power of pi is N-(sum r_i-1)/m in both expressions. For scalar A the balancing is immediate. Thus (N1) descends to the native tensor, rather than only defining a rule on split-point arrays. It is compatible with additive decompositions into homogeneous terms, cohomological differentials (which preserve the grades) and the Koszul symmetry. On a coarse tensor all r_i=0, so b_N e=pi^N. In the native tensor all z powers can be moved to one slot, their product is pi^q, so e b_N=pi^N. These identities are literal chain identities on any chosen graded projective resolutions; naturality descends to derived functors. In particular cone(e) is killed by pi^N as an object, not just on its cohomology: with cone convention Cone(e)^i=Y^i+X^(i+1), the off-diagonal homotopy (y,x)->(0,b_N y) has dH+Hd=pi^N id.

Sharpness: choose s graded free rank-one lines with residuals in [0,m-1] summing to m N_s(m); such residuals exist by allocating the integer among s capacities m-1. Their total grade is zero and e is multiplication by pi^N_s(m) between two free A-lines. No smaller scalar exponent can yield a two-sided inverse or kill this cone. Thus the exact uniform cost is s-ceil(s/m), independent of ranks, torsion lengths, amplitudes and residue characteristic. For s=1 or m=1 the bound is zero. At fixed m the worst-case rate per site is 1-1/m. This is a universal root-chart statement, not an optimal constant for each fixed marked arithmetic object.

Coherence: for any partition into blocks, first apply (N1) to the block tensors with an allowed outer budget N_o and then to each block with its allowed N_b. For a homogeneous elementary tensor let r_B be the residual of the block grade, and insert z^r_B in one site of that block. That site's new residual r_i' satisfies r_B+r_i'=r_i+m*epsilon_i. The sum of the new residuals in that block is sum_(i in B)r_i-r_B+m*epsilon_i. The extra pi^epsilon_i cancels the identical subtraction in the budget. The composite is precisely the direct formula (N1) with total budget N_o+sum N_b. This also proves this total is at least N_s(m) (or use sharpness on free lines). Permutations preserve the residual sum and introduce only the usual cohomological symmetry signs. For two different grouping budgets the maps agree after scaling to their common budget. This is actual quantitative monoidal coherence, not an unscaled strong-monoidal assertion for the coarse functor.

A genuine root refinement m->em has z=z'^e and grades of original homogeneous generators multiplied by e. R' is graded free over R with basis 1,z',...,z'^(e-1). Degree zero of a pullback is the original degree zero: in this basis only the exponent zero can have grade zero. The same holds for the whole native derived tensor under flat base change. On pulled-back tensors use the inherited budget N>=N_s(m); formula (N1) on the original tensors has residuals multiplied by e, quotient q unchanged and the same output. These tensors generate the identified degree-zero pullback. If using the larger universal bound N_s(em), the only change on this pulled-back subcategory is the explicit extra scalar. No claim that all new refined objects have the smaller bound.

Naturality is an actual chain-level identity for graded arrows. Consequently it also compares finite diagrams and their total fibers, with the same budget for a fixed number of tensor factors (apply termwise to the diagram or exact totalization). It does not say that an original syntomic cup or Frobenius homotopy has such a graded-linear realization. For that the actual diagram must first be realized.

## N2. Global ideal-valued comparison and the adelic cost

Apply N1 to the actual finite root stacks over a number ring O_K, on finitely many reduced Cartier prime supports, with orders m_v, and to perfect coefficients with genuine global descent (such as the AKS19 category when its hypotheses hold). Let C denote the global coarse pushforward; on these root charts it is grade projection, hence exact, and outside support it is the identity. Let

    I_s = product_v p_v^(s-ceil(s/m_v)).

There is a global ideal-valued natural map

    I_s tensor C(tensor_root X_i) -> tensor_(O_K) C(X_i)

whose composites with e are the maps induced by the inclusion I_s -> O_K. Indeed the local formula is b_N. Changing a local generator pi to u*pi changes z after a faithfully flat root-unit chart extension to w*z with w^m=u. Each term in N1 is multiplied by u^(N-q) w^(sum r_i)=u^N. Thus it transforms exactly as the generator pi^N of the ideal, and descends along the actual root-stack transition; equality can be checked after this flat cover, no permanent arithmetic field extension or wild trace division is needed. The maps glue on the open complement where the ideal is the unit ideal, with the canonical rational identification of the generic tensors (strong grading when z is invertible). This is an ideal-valued global comparison of diagrams, not independent choices of local rational inverse matrices.

On the common generic vector spaces e is the usual canonical tensor identification; whenever finite-free generic metrics on the native tensor and the coarse tensor are induced from the same given Archimedean factors, its rational inverse is isometric. The finite clearing norm cost is bounded by

    (1/[K:Q]) sum_v (s-ceil(s/m_v)) log N(p_v).

The bound is sharp as a uniform **local** root coefficient theorem by N1. On a fixed descended object the actual clearing ideal can be smaller; we do not assert simultaneous sharpness for every globally constrained set of grades or an independent arithmetic lower bound. If a single scalar instead of the ideal is required, the principalization/size cost is an additional arithmetic problem; do not silently make the ideal principal. Distinct Hodge norms or shear must also be charged separately. This establishes a coherent finite-real tensor comparison in this actual root-stack domain (including derived objects), not the external multipartite restriction order or a complete native asymptotic spectrum.

## N3. Exact unequal-jump derived convolution, including the actual coarse map

On the same R chart, allow different actual coherent Hodge jumps j_a/m, 0<j_a<m, possibly from different factors; pass to a common root refinement when the denominators differ. By T20.1 on its actual monic presentations, each homogeneous monomial summand is free R(d_a) or torsion R/(z^j_a)(d_a), with the indicated generator grade d_a. Keep a tuple of these summands; let T be its torsion factors and t=|T|. For t>0 choose l in T with j_l=min_(a in T) j_a = j_*. Resolve every other torsion factor by its homogeneous two-term free resolution; leave l discrete. Since j_a>=j_* all differentials vanish after tensoring. Hence the actual native derived tensor has for each subset J of T\{l} a summand

    H^(-|J|): R/(z^j_*)(grade sum d_a + sum_(a in J) j_a).

The native invariants of this summand have A-length one iff the least residue of -(sum d_a+sum_J j_a) modulo m is <j_*; otherwise zero. Keep the actual subset labels (not only binomial multiplicities).

Write r_a=(-d_a mod m). Individually coarse torsion has A-length one iff r_a<j_a. If some torsion factor has no coarse invariant, the corresponding entire coarse tensor source is zero. Otherwise resolve the same factors on the coarse side by [A --pi--> A], leave l discrete, and use the actual pullback comparison on those resolutions: coefficients z^r_a on the generator and z^(r_a+m-j_a) on the relation. This is a chain map since pi z^r_a=z^j_a z^(r_a+m-j_a). Free factors contribute z^r_a. The source and target differentials in these explicit tensor models vanish; their invariant degree -|J| map is multiplication by

    z^(sum r_a + sum_(a in J)(m-j_a)) mod z^j_* .           (N3)

It is the isomorphism of length-one residue modules exactly when this exponent is <j_* (and then has the correct residual grade); otherwise the map is zero. This also determines the cone of this comparison as an actual complex of A-modules for this chosen tuple: each matching summand is the cone of identity, zero, or a zero-to-residue map, with both sides killed by pi, not a length estimate concealing an extension. In the all-free case the exact index is floor(sum r_a/m), as in CP086-G. Thus the refined local sharp bound for the actual monomial diagram can be read blockwise, and the general natural inverse N1 is independent of the choice of these local splittings. Equal jumps recover T20.2–4; unequal jumps need not have the same multiplicities or missed Tor degrees. This is full derived tensor of the specialized symmetric modules, not derived specialization of an underived ordinary tensor (AHE61's different construction). No assertion of a global functorial splitting into monomials, and no free cancellation of Tor.

## P1. A nonzero integral Bockstein of the actual canonical precision-relative class

Use T17.1–3 on the actual low-contact inverse-factor chart M=5^n, r^M=5, Z=r^v V, U=1-Z, 1<=v<=L2, G>h>=5, k=G/h, L_i as in CP091-M, Gv<=M. Denote the actual syntomic precision fiber F_w=fib(S_w(K_G)->S_w(K_h)), and its finite coefficients by derived reduction. Use Bhatt–Lurie, [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), Remark 8.4.16 and Construction 5.5.3/Remark 5.5.7, the natural integral Hodge comparison and its coefficient reductions. Remark 8.4.16 was rechecked in the primary HTML; all actual strict presentations and multiplicative class normalizations are those of CP091-M and T17, with their stated assumptions. Natural maps of these complexes commute with integral coefficient boundaries. No arbitrary Hodge class is assumed to be syntomic.

For each bottom sector j=1,2,3,4 let tilde P_(j,k) be T17's genuine canonical precision-relative lift from the ordinary root-phase path. In the actual diagonal Hodge comparison select the base factor

    C_j=[D P --M--> D Q] in degrees 0,1

(up to fixed signs; P=Gamma_j(q_V), Q=Gamma_(j-1)(q_V)dlog V) tensored with the relative fiber quotient F_h^G of T17.2. Integrally this quotient splits into U_G=[Z^G] in degrees -1,0 and V_h=[b] in degrees 0,1, b=Z^h, using z=(k/b)x-t. This is valid integrally since b|k; indeed hv<=M/k and k is a 5-power. Project to C_j tensor V_h (a chain map before reduction). Here b|M as well. If c is a power of five with k|c|M, let x_c be the genuine single coefficient inclusion of tilde P_(j,k) into H^1(F_(j+1) tensor^L Z/c).

T17's strict phase square gives the representative in this selected summand

    (c/b) eta_j Z (Q tensor v_0) mod c,                    (P1)

with no P tensor v_1 term. The absence of that term matters: in the one-arm exterior summand only the linear phase term contributes. The actual base torsion factors times the first-factor Kummer form have base degree one, so only Q occurs; the ordinary phase lift has representative (4,0) before the integral triangular coordinate change, which produces its specified V_h bottom coordinate, not an arbitrary target homotopy. The coefficient eta_j=-C_j j(j-1)! 4^j/(1-Z) is a unit up to the orientation sign. The base differential M is zero modulo c, not integrally. This is stronger data than merely knowing the Q-coordinate is nonzero modulo c.

Compute the integral boundary beta_c of x_c in H^2(F_(j+1)) via its natural image in H^2(C_j tensor V_h)=D/(M,b)=D/(b). Lift (P1) to the identical integral chain. Its differential is plus/minus c eta_j Z (Q tensor v_1). Divide this actual differential by c in the finite free integral complex to compute the coefficient connecting map. Therefore

    Hodge(beta_c x_c) = +/- eta_j Z mod Z^h.               (P2)

It is nonzero and of exact scalar order five, since h>=5, h v<=M/k, and D is finite free over the root DVR. In particular x_c has **no integral lift in the genuine precision-relative cohomology**, for every allowed c including true L1. The integral beta is unchanged by single inclusions k->c, by the natural map of multiplication triangles (left integral copy identity), and is killed by k. At adjacent k=5 it has exact order five in the actual syntomic group, not just the detector. For other k only the detector order is asserted. The same proof after T17.6's integral contraction gives the multi-arm assertion for the actual single-inclusion canonical cup, with its extra unit 4^(number of arms-1) and the least h. It does NOT give nonvanishing for repeated true coefficient inclusions (retain T14/T17's vanishing cutoff).

Forgetting the inverse-W path sends the actual two-path class to x_c; hence the specified two-path class has no integral lift either. For the base-changed high projective ambient before adjoining the distinct W_hi, multiply by C47's actual relative Chern class. Forget support and project the ordinary projective-line Hodge Cech coordinate dx/x as in T17.3. This is an integral chain comparison of the actual diagrams, since the free Cech coordinate is an integral projection and the base cotangent splits on the polynomial charts. Its coefficient boundary maps to (P2), shifted by degree two. Thus the same obstruction holds for the supported relative class on that ambient. We do not extend this integral assertion through the high W_hi base change here; T17's finite-coefficient nonvanishing there stands at its reviewed scope.

## P2. Consequences for E35 and the precise integral target obstruction

This is consistent with E35/RA223–224: on the first-bottom absolute class the integral boundary vanishes (cross-symbol order divides five, multiplied by h). P1 shows that **no integral lift of that absolute class can be endowed with the specified precision path and reduce to the prescribed relative class**. In the integral precision triangle, beta_c(x_c) for the first-bottom sector lies in the image of the connecting map from H^1(S_2(K_h)), since its image in H^2(S_2(K_G)) is zero by RA224 and coefficient naturality. It is not zero there. This is a genuine distinction between an absolute lift and a path-compatible lift, not a contradiction in the two proofs.

For any sector, if the absolute larger class at c=L1 vanishes, finite exactness supplies t in H^0(S_(j+1)(K_h) tensor^L Z/c) whose connecting image is x_c. Apply integral coefficient boundaries and the precision connecting map (commuting up to the fixed sign): beta_c(t) lies in H^1(S_(j+1)(K_h))[c], and its precision boundary equals +/- beta_c(x_c). The selected target Hodge quotient C_j tensor P_h has H^1=D/(M,b)=D/b; its connecting image to H^2(C_j tensor V_h) is +/- the same residue (the map from the target top coordinate enters the cone target coordinate with sign, and all other coordinates are lower degree). Consequently a necessary condition is a **genuine integral c-torsion class on the target with Hodge coordinate +/-eta_j Z mod b**. This is a full-weight torsion-image test, not just a constraint on negative weight-one products. T17.5's absolute dr condition when 5 does not divide v and E35's inverse-W constraint remain additional simultaneous requirements. For the first sector, an integral target preimage without the c-torsion requirement already exists by RA224; whether its coset modulo the image from the source contains such c-torsion is open. Do not equate this necessary Hodge image with a sufficient actual syntomic class.

This isolates an independent concrete target for the original marked bridge: compute the torsion image in H^1 on the actual target K_h (and the E35 source saturation), retaining the actual two paths and distinct primary trace. A proof that the required torsion image is absent would give absolute larger-cup nonvanishing; its presence alone would not construct the full original marked map.

## Reproducibility and boundaries

Original exact arithmetic diagnostic [CP-093 checker](../../computations/CP-093/check.js) with [output](../../computations/CP-093/output.json), run as standalone JavaScript in the V8 tool isolate. Reproduce with node computations/CP-093/check.js. Native residue enumeration: 5,635 total-grade tuples, 5,628 balancing identities, 21,364 two-block scalar identities, 35 sharp maxima, and 150,846 mixed-jump residue checks, including zero and unequal jump cases as in the actual formula. These finite checks support, not replace, N1–3's chain proofs. P1–2 are the direct integral chain and coefficient-triangle proofs; not computed with a syntomic package. The same script independently checks A57's finite fine calculation on its pinned inputs; see checkpoint.

Direct dependencies: [CP086-G](graded-lattice-chains.md), [CP092-R](simultaneous-hodge-routing.md), [CP091-M](low-contact-syntomic-transgression.md), [CP092-M](multi-relative-absolute-obstruction.md), T04/T17–20 at 56a40e7d2a7cdd0fa1b05982a791f29061b3e2c0, E35/RA223–225 at 743feea3c34eb55eec91d5b2c67ae2a927c366fc, C47/AP215–217 at b9505383371326e6b693a1ace4cce00bb7022a52, H14/AHE61 at dedf6905298977657652795bdc0dfd0bd0dfc3ef. For N1 the elementary grade/root-stack equivalence is already attributed to Borne–Vistoli and Talpo–Vistoli in CP086-G; no priority claim for it. No central gate, general arithmetic tensor comparison, or independent uniform arithmetic positivity is established.
