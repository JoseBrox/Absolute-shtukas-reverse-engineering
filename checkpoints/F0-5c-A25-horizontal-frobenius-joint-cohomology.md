# CP-A25 — Horizontal Frobenius interpolation, full theta residue, and exact joint cohomology

**Mailbox A-010 acknowledged.** Main CP-054 at 7b304d7d7fed0671f0418ff01c530cb2851b605c, starting A head 0165a111eb497fc58d74cbfd8ce71a058500d21f (CP-A24). Read AGENTS, workflow, master plan, status, live mailboxes, CP-054, C15 at 91ba3cb2682f7eb4b85ac77c3a5ed0f67e527527, E06 at 094d4fe42c695e013f0e7a3a7a24f3bdfcc06b57, and C16 at 86988a33f00271318a8f39a2f0905c68f9685e35 (AP67–70). C15/AP63 already has a modern monodromy proof of the rational comparison; GT28 has the Dwork route. A130 gives a separate, shorter horizontal-Frobenius proof using one extra symmetric degree instead of two. It is not a priority claim for the formula. Main/D owns the independent lower bound. No main/mailbox modification, merger or branch promotion.

## A130. Single-circle interpolation by horizontal relative Frobenius

**Theorem (on the stated modern comparison inputs).** For every finite extension K of Q_p, every w_0 in K with 0<|w_0|<1 and every k>=0, the actual intrinsic Hodge-adapted parameters of the multiplicative moment P_k(w_0) of A126 satisfy
\[
 U_{k,j}(w_0)=(-1)^{j+1}(k)_j\operatorname{Li}_{j+1}(w_0),\qquad 0\le j\le k .
 \tag{130.1}
\]
Here (k)_j=k(k-1)...(k-j+1), with (k)_0=1. In particular these are restrictions, over every finite extension, of a single rigid analytic vector over Q_p on the closed depth-one circle. This proves the A127 interpolation lemma and rational vertical coordinate comparison of AP47 without using the historical relative Tsuji ring, the Dwork section or the tail estimate.

**1. Actual coefficient systems and pointwise semistability.** Let K_0 be the maximal unramified subfield of K, let k_K be its residue field, and set
\[
 R_0=W(k_K)\langle z,z^{-1}\rangle,\quad R=\mathcal O_K\langle z,z^{-1}\rangle,\quad w=w_0z.
\]
Use the smooth small affine formal torus Spf(R) with unramified model R_0 and Frobenius z -> z^p (Witt Frobenius on the coefficients). The actual finite-root norm and coefficient moments of AP34/AP53, A126 define integral local systems E_n extending the trivial representation by V_n=Sym^n L_w(1), with L_w the rank-two Kummer extension. The ordinary symmetric coefficient convention and normalization of the top generator are important.

At every classical point over a finite field F/K, the Kummer representation is semistable; its pure symmetric twist has slopes -(j+1), 0<=j<=n. We recall why **all** the actual extensions in use are semistable, rather than assuming it from a differential equation. In a semistable extension the unique Frobenius-fixed lift of the trivial top exists because 1-phi is invertible on the pure coefficient (iterate phi over the residue degree to check this). In that lift N is an element of the pure slope -1 eigenspace with N=p phi N, a one-dimensional Q_p space. Any such N and any filtration lift of the top are allowed. The filtration is prescribed by a vector modulo Fil^0(V_n)=0, hence contributes (n+1)[F:Q_p] parameters. These strict extensions of weakly admissible filtered (phi,N)-modules are weakly admissible: for an invariant subobject, use its intersection with the pure subobject and image in the quotient, the induced filtration on the image being contained in the quotient filtration, and add the two weak-admissibility inequalities. There are no end-preserving gauge automorphisms, since the pure has no phi-fixed vector. By the semistable equivalence this gives a subspace of H^1(F,V_n) of dimension (n+1)[F:Q_p]+1. Local Euler characteristic and Tate duality give exactly that dimension for the full H^1: H^0(V_n)=0 and H^0(V_n^*(1)) has dimension one. For the latter, the positive-valuation Kummer extension has nonzero unipotent shear on the cyclotomic kernel; its symmetric power coinvariant is the top line, and the final twist is canceled by dualizing and twisting by 1. This is the AP22/AP63 negative-weight argument. The shear is nonzero because restriction of the Kummer class of w to the cyclotomic kernel cannot vanish: inflation from the cyclotomic quotient with its nontrivial Tate character has zero rational H^1 (a central element with character not 1 acts invertibly on the coefficient). The Kummer class is nonzero by valuation. Thus every pointwise extension is semistable, including at 2. In our extension N of the fixed lift is zero: its projection to the first Tate quotient is the valuation of 1-w, which is zero, and this projection is injective on the slope -1 part. This also makes the fixed lift independent of changes of the logarithm branch in the semistable comparison (the change is an exponential of N).

**2. Relative comparison, not proper cohomology.** Apply Guo–Yang, *Pointwise criteria of p-adic local systems*, arXiv:2409.19742v1, Thm 1.1 and §7.2, Convention 3.11, Thms 4.12(ii–iii), 4.17(ii), 4.21(ii). These give full-rank relative D_st,R0 on this small torus, with horizontal Frobenius and its natural comparison after scalar extension to K with D_dR, compatible with the indicated coefficient morphisms. Work throughout with rational coefficients. The map z=1 from the unramified model is Frobenius-equivariant. Thm 5.5(ii) and the semistable analogue of its proof's diagram (35) compare pullback of D_st,R0 with the classical D_st at this point, compatibly with de Rham comparison. The injections are isomorphisms here by full rank. Only the section over the same K is used; there is no ramified specialization argument and no claim that Frobenius acts on K itself. For the de Rham bundle, filtration, and strict point specialization use Liu–Zhu, *Rigidity and a Riemann–Hilbert correspondence for p-adic local systems*, arXiv:1602.06282, Thm 3.9(ii–v). Exactness and the Fil^0 lift for these sequences can also be checked by the ranks and strict classical point comparisons. None of these applications requires properness of this torus. This uses the actual local systems of AP53 and the actual A126 connection, not a formal differential system substituted for those local systems.

**3. The global horizontal top space.** In the A126 Hodge-adapted frame b_j=a^{n-j}b^j times the final invariant Tate vector, write D=z d/dz, Jb_j=(n-j)b_{j+1}, Jb_n=0. The calculation of a=e_0-(log([w-flat]/w)/tau)e_1 and b=e_1/tau in relative O B_dR works on the torus, with nabla a=b dlog w and nabla b=0. The unique Fil^0 top f has
\[
 \nabla_D f=-\frac{w}{1-w}b_0.
\]
Indeed Griffiths transversality forces its derivative into the pure Fil^{-1} line b_0, and the first-grade projected extension is the actual Kummer class of 1-w. This is A126, using its same normalization. Define the analytic vector
\[
 Q_n(w)=\sum_{j=0}^n(-1)^{j+1}(n)_j\operatorname{Li}_{j+1}(w)b_j .
\]
The series converge on this entire affinoid since |w_0|<1 (polynomial growth of the reciprocal p-adic integer denominators is dominated by geometric decay). Termwise differentiation gives (D+J)Q_n= -w/(1-w)b_0. Thus v=f-Q_n is a genuine horizontal global lift of 1.

A horizontal pure vector on the torus has a convergent Laurent expansion with coefficients A_m in K^{n+1}, satisfying (mI+J)A_m=0. For every integer m != 0 the matrix is invertible in K, while ker J=K b_n. Hence the only horizontal pure sections are K b_n. It follows that the space of horizontal sections of the de Rham extension is a two-dimensional K-vector space with exact top sequence
\[
 0\longrightarrow Kb_n\longrightarrow H_{\rm dR}\longrightarrow K\longrightarrow0.
 \tag{130.2}
\]
No horizontal basis of the entire de Rham bundle on the torus is asserted.

Let H_0 be the global horizontal-section space of the relative semistable module over R_0[1/p]. Taking the kernel of its K_0-linear connection commutes with the finite flat scalar extension K_0 -> K: tensoring with a finite field extension is exact and the completed base changes of the affinoid and differential module here are ordinary finite scalar extensions. The natural comparison therefore identifies H_0 tensor K with H_dR, including the quotient map. Faithful flatness gives an exact sequence over K_0 with one-dimensional pure kernel and surjective top. This pure horizontal line is the image of the constant Tate subobject Q_p(n+1); after extension to K its image is precisely K b_n. Thus phi acts on it as p^{-(n+1)} times Witt Frobenius, and on the top as Witt Frobenius. Relative horizontality makes H_0 stable under phi. Take any horizontal lift h of 1. The error phi(h)-h lies in the pure line. On that line phi-1 is invertible as a Q_p-linear map, because phi^f=p^{-(n+1)f} where f=[K_0:Q_p]. Subtract the unique pure horizontal correction to get a horizontal lift h* with phi(h*)=h*. This operation is over K_0, even when K is ramified.

After extending scalars to K and comparing, h* and v have the same top and are horizontal, hence differ by a constant multiple of b_n. At z=1 the Frobenius-compatible point comparison of step 2 identifies h* with the unique classical Frobenius-fixed top lift. Consequently
\[
 U_n(w_0)=Q_n(w_0)+C_{K,w_0}b_n.
 \tag{130.3}
\]
The constant may at this point depend on K,w_0. No gluing of independently defined absolute fixed splittings, or analyticity assumption on those splittings, has been used.

**4. Eliminate the last constant by the actual moment contraction.** Take n=k+1. The normalized rational symmetric contraction defined using the augmentation of L_w sends
\[
 b_j^{(n)}\longmapsto \frac{n-j}{n} b_j^{(k)}\quad(j\le k),\qquad b_n^{(n)}\longmapsto0 .
\]
It sends the nth power of every augmentation-one vector to its kth power. Multiplying the map by n makes it integral; at every finite level it commutes with the actual coefficient moment sum and transfer. Therefore over Q_p it sends the extension class P_n to P_k, induces the identity on the extension top, and preserves both the unique Fil^0 lift and the unique Frobenius-fixed lift. Applying it to (130.3) kills the entire unknown term. Since (n)_j(n-j)/n=(k)_j, the result is (130.1). This works for arbitrary K,w_0, so evaluation of the same analytic vector at every point of the depth-one circle proves A127. In particular this is stronger than the interpolation only on Q_p-rational points, and does not require applying small-disc parallel transport to a whole annulus. When k=0 use n=1. The argument does not assert an integral contraction at primes dividing k+1: the rational division is explicit.

**Audit status.** Guo–Yang v1 PDF printed pp.2,30–31,38–40,42,44–45,48–49 and Liu–Zhu pp.24–25 were inspected, including page images, for the precise hypotheses and maps. The key differences from AP63 are taking horizontal sections before descending to K_0 and using phi on that two-dimensional space rather than reconstructing coefficients from N, and the single extra symmetric degree. This closes the rational period-coordinate gate on the stated modern comparison inputs, subject to independent review of their application. It does NOT identify the historical ring, prove integral original-model comparison, or provide a quantitative global degree lower bound. The source remains a comparison preprint; no independent expert endorsement or kernel verification is claimed.

## A131. Exact full logarithm theta residue and the integral split boundary filtration

Use A125 over the smooth good-field elliptic scheme E/B and fix smoothing 5 prime to p (or replace 5 by an auxiliary prime-to-p integer and its corresponding theta divisor). Let D=E[5], M=p^N. At every section/geometric point P of D there is a unique Q_{P,M} in D with [M]Q_{P,M}=P; the inverse of [M] on D exists integrally and commutes with base change. The finite 1-motive coefficient G_P[M] has the canonical augmentation-one section v_{P,M}=(1,Q_{P,M}). It has order M by the relation (M,P)=(0,0), and gives a splitting
\[
 G_P[M]=E[M]\oplus(\mathbf Z/M)v_{P,M}.
\]
It is compatible with reduction at consecutive levels (the distinguished root at pM maps to the one at M). Hence the ordinary symmetric coefficient at D has an actual integral splitting by number of bottom factors, at every p!=5, with integral augmentation and bottom-degree projections and no factorial division. No splitting on the entire family is asserted.

In characteristic zero the full raw trace moment on E-D has residue at P
\[
 \operatorname{res}_P P_k(\Theta)=m_P v_{P,M}^{\,k},
 \quad m_O=24,\quad m_P=-1\ (P\ne O).
 \tag{131.1}
\]
This follows from compatibility of residue with finite etale corestriction, the actual divisor 25(O)-E[5] of theta, and the unique preimage of P in D. All other preimages contribute zero. Geometric residue identifies the Tate factor in the usual way; before geometric base change use the natural residue/corestriction formula. In particular the augmentation is exactly m_P at finite level, not just its valuation. This residue has the displayed canonical integral coefficient representative even when m_O vanishes modulo small M. The inverse-limit augmentation is nonzero at every point. The residue is concentrated in degree zero for the split boundary filtration, so its positive-bottom projection is zero for k>0. This explains why the projected A115/A116 cancellation cannot be substituted for an extension of the full class.

The corresponding scalar cup residue on the semiabelian fibers of A125 is the cup of the k distinguished Poincare torsors multiplied by m_P (with the residue convention in which the first Kummer factor is theta). After pullback by [5] on each E^vee, the rigidified [5]^*L_P and [5]^*L_{Q_{P,M}} are canonically trivial; the torsor of roots becomes the Mth root of the tautological G_m coordinate. Thus the residue is the genuine integral torus-cup boundary, not a postulated arbitrary representative. The pullback has prime-to-p degree, and these statements concern the good-field boundary, not a descent to the original bad model.

On the smooth good-field pair there is a precise next trace problem. Let Y be the A125 semiabelian product now over E, Y_M its pullback by [M], and D_M^theta the inverse image of the *source* theta-support E[5] under Y_M -> E (division coordinate). It maps isomorphically to D_Y, since [M] is an isomorphism on E[5]. The full source log Kummer class of theta can be multiplied by the ordinary integral Poincare classes on the corresponding log pair, with the residue just calculated. The smooth horizontal Gysin/localization triangles of the type used in AP68 exhibit a possible cofiber construction: combine the ordinary finite proper trace with trace on D_M^theta, prove compatibility of Gysin maps at the level of complexes with the required homotopy, and obtain the corresponding log transfer. Generic compatibility and compatibility with restriction to the unit open would then have to be checked. The source theta-support is NOT the full inverse image of the target theta-support; in particular this is not supplied by an automatic finite log-etale trace. Commutativity only on cohomology groups would not establish a canonical cofiber map. A125 supplies the ordinary trace on the smooth theta-unit locus, and AP68 supplies local refined-chart lifts of the weighted cancellation at its scope. Neither supplies the requisite integral log trace or its filtered projection across the original nonnormal marked model. The relative degree-one eigenspace projector in A125 also has explicit denominator 12; the split projection at D does not remove that global integral issue. A131 therefore proves the full finite generic residue, an integral split boundary coefficient and a necessary trace interface, not the full family extension or original-model descent.

## A132. Exact finite cohomology solver with torsion and joint divisibility

Let T be the actual integral coefficient lattice, V=T[1/p], L the image of H^1(G,T) in H^1(G,V). Suppose V^G=0 and p^C kills (V/T)^G (A119). An explicit C for the full symmetric twist over Q_p is sum_{j=1}^{k+1} v_p(chi^j-1) for an actual infinite-order cyclotomic value chi in the Galois image: the corresponding triangular g-1 has nonzero determinant of that valuation, and its adjugate bounds denominators of any invariant coset. At exceptional primes C need not be zero. If x in H^1(G,T) has cocycle c, then
\[
 \bar x\in p^N L \iff
 \exists v\in T/p^{N+C}T:
 (g-1)v\equiv p^C c(g)\pmod {p^{N+C}T}
 \quad\text{for all }g .
 \tag{132.1}
\]
Proof: the long exact sequence for V/T identifies the kernel of H^1(T)->H^1(V) with (V/T)^G via its connecting map. If the class is divisible modulo this kernel, its mod-p^N cocycle is a sum of a torsion cocycle and an ordinary coboundary. Represent the torsion cocycle as (g-1)v_0/p^C with v_0 mod p^C invariant; absorb the ordinary coboundary into v_0 by adding a multiple of p^C. Conversely the congruence implies that v mod p^C is invariant. The integral torsion cocycle of a lift v/p^C has the same reduction as c, so the exact cohomology sequence of multiplication by p^N on T gives the desired divisibility. It suffices to test a generating set of a finite quotient splitting the action modulo p^{N+C} and the cocycle modulo p^N; the congruences extend by the cocycle identity. In the zero-top-valuation sublattice of L the same test applies because this sublattice is saturated.

For A129/CB39 write s=ord H for the saturated kernel vector H/p^s, with the actual Z and H (not raw unnormalized classes). After clearing all rational denominators in common, assume s>=0 and H,Z integral. The joint test b_p^{quot}>=B for B>0 is a **single linear congruence system** in v and lambda:
\[
 (g-1)v+p^C\lambda H(g)\equiv p^{C+s}Z(g)
       \pmod {p^{B+s+C}T}.
 \tag{132.2}
\]
This follows from (132.1) at N=B+s and A129. Any solution lambda may be reduced modulo p^B, because H is divisible by p^s in L. Thus no enumeration over p^B candidate lambda is necessary. Recover the original orders by undoing the common scaling. This tests the exterior order s+b_p^{quot}; it is not separate divisibility of X and Z.

[Exact solver](../computations/check_joint_finite_cohomology.js), commit 17e4f257875f348cda47accec2cda96645e77e14, implements both congruences by valuation-pivot elimination over Z/p^m: a pivot of minimal valuation divides every remaining entry; scale by its unit inverse and use row and column additions to clear its column and row. Iteration terminates and preserves the solution set by invertible transformations. On a diagonal obstruction d not dividing the transformed RHS, multiplying the corresponding left transformation row by p^m/d gives an explicit left certificate annihilating the original matrix but not its RHS. A successful answer supplies the unknown vector in the original coordinates. The code also implements the finite group corestriction by left cosets tH: if gt=t'h, sum t'c_H(h). This handles the actual finite coefficient action, without the large-prime restriction-injectivity shortcut. The finite group and cocycles must be certified inputs. For strict integral extension morphisms use ordinary coboundary elimination rather than the torsion-discarding test (132.1).

**Executed tests.** Exact BigInt ECMAScript execution: 900 matrix systems independently checked against brute enumeration and certificates, 492 one-coordinate torsion congruence models, 810 two-coordinate joint systems, 85 cyclic transfer cases; total 2,287 assertions of cases passed. These include dyadic and odd moduli, but are synthetic arithmetic tests, not actual deep CB39 classes. Some toy actions are only congruence models, not genuine local Galois actions. The script is directly rerunnable with Node; the executed runtime was the ECMAScript tool, not a separately installed Node executable.

**General splitting-field prototype.** [Sage driver](../computations/local_splitting_data.py), commit 1de4e0a414f1d07568a6c47fd2eabdf9c69a4e31, is implemented but NOT executed, since Sage and PARI/GP are unavailable in the present runtime (the earlier package-mirror installation route failed DNS). For rational q and finitely many actual rational moment parameters w, put n=p^N, m=p^{N+C}. Take a global normal splitting field of the squarefree product of
\[
 \Phi_m(X),\quad X^m-q,\quad X^n-w,\quad (1-X^n)^n-w
\]
for the prescribed w. This contains the coefficient roots, all root-scheme points z, and all roots beta_z with beta_z^n=1-z. It permits arbitrary ramification, including unramified residue extensions and wild dyadic cases. Choose a prime P above p; the subgroup of global automorphisms preserving P is the Galois group of its completed field over Q_p. This finite quotient really splits the required data. The driver checks splitting, normality and decomposition-group cardinality e(P)f(P), constructs the exact finite triangular symmetric action from the root ratios, and verifies all cocycle identities. For a moment with marked G-equivariant untwisted coefficient vector v_z it computes the trace cocycle
\[
 c(g)=\sum_{z^n=w} v_{gz}\,\log_{\zeta_n}\bigl(g\beta_z/\beta_{gz}\bigr).
\]
Here log denotes the finite discrete exponent in mu_n, NOT the p-adic logarithm. The identity follows by composing ratios for gh and changing the root index, and is the ordinary induced Kummer cocycle followed by trace. Changing beta_z alters it by a coboundary. The raw P_k(q) driver uses the actual symmetric power of the root vector e_0+j e_1. Other marked and cyclotomic coefficients must be supplied by the caller and checked for equivariance. JSON export uses exact decimal strings; the JS solver accepts these through BigInt conversion at its input boundary.

The Sage API for exact splitting fields and primes above a rational prime was checked against its reference documentation (see below); the code is an **unexecuted prototype**, not a verified arithmetic result. Global normal splitting fields may be impractically large, and abort_degree is a deliberate resource limit rather than a mathematical assumption. There is still no actual end-to-end certified deep/exceptional joint order, no automatic truncation/normalization of the full CB39 combinations or general nonrational base-field driver, and no new bound on their inverse mass. A128's previously executed actual special power tests remain separate evidence.

## A133. Marked mixed-coefficient coupling: exact compatibility obstruction and index

Use C16/AP70 as the common arithmetic target, not a replacement by separate local channels. It gives the actual simultaneous integral two-top extension with marked connecting classes D_k eta and D_k x_K. Its underlying quotient carries the actual CB38–41 kernel and the extra saturated correction measured in AP70. E06/RA41 already excludes the naive full pure linear quotient. The following finite obstruction is needed when transporting the genuine higher coefficient realization to that mixed target.

Let source and target marked extensions of finite free trivial top modules U_s,U_t by T_s,T_t be represented by c_s,c_t, valued in Hom(U_s,T_s) and Hom(U_t,T_t). Prescribe the actual equivariant pure map F:T_s->T_t (with its source-ideal modification, not a rationally rescaled identification), and top-label map B:U_s->U_t. The obstruction to a map of extensions inducing F,B is exactly
\[
 \Delta=F_*[c_s]-B^*[c_t]\in
 H^1(G,\operatorname{Hom}(U_s,T_t)).
 \tag{133.1}
\]
Indeed choose module splittings; the equivariance equation for the unknown off-diagonal map is the ordinary coboundary equation for this difference. Conversely a solution defines a map, and all differences of solutions are invariant Hom(U_s,T_t). For free trivial tops the group in (133.1) identifies with Hom(U_s,H^1(G,T_t)). The largest allowed source top sublattice is ker Delta, with quotient im Delta. If the rational obstruction is nonzero this sublattice has lower rank, so no finite-index carrying fixes the comparison. If it is rationally zero, im Delta is a finite p-group, and the exact carrying index is its cardinality. In the absence of pure rational invariants, the rational extension map, if it exists, is unique. This is a genuine strict-integral obstruction, not the torsion-discarded test used for L; it can be computed by ordinary finite coboundary elimination once the requisite actual cocycles are supplied. It adds a top carrying cost and does not cancel the determinant cost of the prescribed pure map. Retaining both columns of the connecting map also retains the marked kernel; projecting only one top or comparing just class-space dimensions would lose that information.

A125/A131 identify the actual full logarithm coefficient and its boundary, and A130 identifies the rational vertical periods. But the missing global integral filtered map across the original model and its comparison with AP70's two marked connecting classes are still needed to evaluate (133.1) on the real diagram. This checkpoint does not identify their underlying nonabelian root markings by a scalar, nor set Delta=0. All the nonselected boundary rows, AP36/A90 pure Frobenius source-ideal cost, AP69 local inverse allowances and AP70 extra mixed saturation remain charged. D retains the independent lower bound for the same mixed target with its real metric. A mixed extension alone does not prove arithmetic positivity.

## Ordered continuation (F0.5c-D / A-010)

1. Independently audit A130 against the cited modern comparison maps; carry the rational coordinate theorem into AP47-dependent local computations without confusing it with integral comparison. Coordinate C and D on the now-available rational formulas and remaining cyclotomic mass.
2. Construct the actual log transfer through the smooth horizontal Gysin interface of A131; prove compatibility with the integral filtered projection and descend on the original marked bad model, retaining the nonzero augmentation and the normalized/unshifted versus Frobenius-pullback distinction.
3. Execute and audit the Sage splitting prototype; connect the actual normalized CB39 moving, even and cyclotomic finite cocycles to A132, including exceptional torsion, and compute certified deeper odd and dyadic exterior orders. Control resource blow-up via local towers or smaller certified quotients. Accumulate the true residual inverse/cyclotomic mass, not a formal power-series surrogate.
4. Evaluate (133.1) on the AP70 marked mixed object with the genuine higher integral realization and the prescribed pure Frobenius map. Prove a finite/real comparison on that object, with all costs, and coordinate D's independent lower bound. No promotion or AP4/GP claim until this gate closes.

**Status:** rational single-circle comparison proved on modern theorem inputs, review pending; full theta residue and split integral boundary proved at stated scope; finite cohomology core executed, splitting prototype unexecuted; higher original-model transfer, actual joint exterior arithmetic and global arithmetic positivity remain open.

## Sources and reproducibility

- Guo–Yang, [arXiv:2409.19742v1](https://arxiv.org/abs/2409.19742), exact theorem applications in A130; Liu–Zhu, [arXiv:1602.06282](https://arxiv.org/abs/1602.06282), Thm 3.9. The source PDFs and page images were examined; the historical ring is not used.
- A125–129, AP22/AP34/AP53, CP-054/GT28, C15/AP63 and C16/AP67–70 (pins above), E06/RA41–43, CB38–41. For smooth horizontal Gysin see AP68's pinned BLMP comparison and its precise scope; no new general log transfer theorem invoked here.
- Sage [splitting field documentation](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/number_field/splitting_field.html) and [number field documentation](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/number_field/number_field.html). Reproduce synthetic exact tests with node computations/check_joint_finite_cohomology.js. Intended smoke test for the unexecuted prototype: sage -python computations/local_splitting_data.py. No claim of successful execution for the latter.
