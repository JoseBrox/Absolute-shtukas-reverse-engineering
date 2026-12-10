# CP069 — Exact wild fields and a different-controlled coarse descent (FL20–21)

Depends on CP068 FL16–18, the good-field supported constructions of AP125–126, AP132, AP138–139 and FL17. This note distinguishes three levels: ordinary crystalline realizability of the actual pure/marked coefficient; descent of B-linear evaluated complexes; the still missing exact intrinsic supported log-prismatic descent before good-field extension.

## FL20. Minimal wild ramification for the actual Legendre coefficient

Let K=Q_2, λ=2^d u with u a 2-adic unit, d=1,2,3 (normalize the small cusp by a Legendre permutation, which may twist the elliptic curve). Write E:y²=x(x−1)(x−λ). Its j-invariant has v_2(j)=8−2d>0, so E is potentially good. The projective 3-division field has ramification index

\[
 e_{\rm proj}=4\quad(d=1),\qquad 12\quad(d=2,3).
\]

The full 3-division field has index 8 and 24, respectively. These are ramification indices, not claims about the unramified degree.

Proof. The monic 3-division polynomial is

\[
 f(X)=X^4-\frac{4(1+\lambda)}3X^3+2\lambda X^2-\frac{\lambda^2}3.
\]
Its four roots correspond to the four lines in E[3]. For monic quartic coefficients a,b,c,d_0, the pair-partition cubic resolvent is z³−bz²+(ac−4d_0)z+4bd_0−a²d_0−c². Substitution z=v+2λ/3 gives exactly

\[
 v^3+\frac{\Delta}{27},\qquad \Delta=16\lambda^2(1-\lambda)^2.
\]

Over the maximal unramified field, μ_3 is present and all units have cube roots (residue field algebraically closed, derivative 3 invertible). Thus the action of inertia on the three pair partitions is trivial if 3 divides 4+2d, and has order 3 otherwise. The determinant of the 3-torsion representation is unramified, so the projective inertia image is contained in PSL_2(F_3)=A_4, with kernel V_4 on these partitions.

For completeness the denominator-four obstruction of FL18 is intrinsic to the projective field: over a field containing 2^(d/2), set X=2^(d/2)(1+T). After dividing by 2^(2d), the leading coefficient is a unit and all lower coefficients have valuation 2−d/2. The Newton polygon gives v_2(T)=(4−d)/8. At d=2 the expression X/2−1 has valuation 1/4; at d=1,3 the expression X²/2^d−1 has valuation (4−d)/4. These latter expressions already belong to the root field. Hence the projective inertia order is divisible by 4. In depth one it lies in V_4 and equals V_4; in depths two and three it also has an order-three quotient and equals A_4. Each lift in SL_2(F_3) of a nonidentity involution of A_4 has order four, with square −I. Therefore the full inertia contains the centre and is exactly Q_8 or SL_2(F_3), respectively.

Now let L_proj be the projective 3-division field, L the full 3-division field. Over L the potentially good curve has good reduction: the inertia action on T_3E is finite and lies in 1+3M_2(Z_3), which is torsion-free (the convergent matrix logarithm, or the binomial valuation argument). Apply Néron–Ogg–Shafarevich. Over L_proj inertia acts on E[3] by a scalar sign. This quadratic inertia character is conjugation invariant and extends to the local absolute Galois group, by choosing a lift of Frobenius and its procyclic splitting. Twisting by it gives good reduction by the same argument. The pure even symmetric powers of the 2-adic representation are unchanged by this twist.

Conversely, if a positive symmetric power of the pure 2-adic representation becomes crystalline over K', the finite potentially crystalline inertia type has scalar image, as in FL18 (a finite-order two-dimensional matrix acting trivially on a symmetric power must be scalar). The determinant type is trivial and the scalar is a sign. After a quadratic twist the type is trivial, hence the original twisted elliptic representation is crystalline, and the good-reduction criterion applies (Coleman–Iovita, as in AP132/FL18). This forces trivial projective 3-division inertia over K'. For odd symmetric powers the scalar sign must itself be trivial. Likewise the full symmetric power of the marked rank-three coefficient, with its elliptic graded part and Tate/augmentation lines, contains a subquotient with one elliptic factor; its crystalline realization requires the full good-reduction inertia type. Crystalline representations are closed under subquotients and Tate twists. Thus the minimal possible ramification index for the pure even symmetric power is exactly e_proj, and for odd powers or the full marked positive symmetric power it is the full 3-division ramification index. The displayed fields attain these indices (for the full marked coefficient use its actual good-model construction, including the torsion section, not an arbitrary extension). This does not say every field having that index suffices. Unit-j and multiplicative cases are outside this calculation.

In particular no tame correction suffices, and killing projective inertia alone does not descend the full marked object. This sharpens the divisibility bounds in CP068; no numerical guess from a conductor table is needed.

## FL21. The genuine ramified Čech nerve and a coarse approximation with bounded different

Let A be a complete characteristic-zero DVR and B its finite Galois DVR extension, group G, with different D⊂B. Write

\[
 R_n=B^{\otimes_A(n+1)},\qquad
 \widetilde R_n=\prod_{G^n}B,
 \quad b_0\otimes\cdots\otimes b_n\mapsto (b_0 g_1(b_1)\cdots g_n(b_n)).
\]

The map is injective by generic splitting and A-flatness. The normalization is the indicated product and the conductor of R_n in that product is exactly

\[
 \prod_{G^n}D^n.
\]

Indeed the maximal unramified subextension splits into its finite étale factors over B. On each component use a uniformizer π with monogenic totally ramified polynomial f_π. The tensor coordinates are the roots of the appropriate conjugate f_π. The idempotent supported at one tuple is a product of the Lagrange polynomials
\[
 \prod_{j=1}^n\frac{\prod_{\tau\ne g_j}(T_j-\tau\pi)}
 {f_\pi'(g_j\pi)}
\]
(with the conjugate polynomial on its unramified component). Representatives of degree below the polynomial degree in each coordinate are unique. The numerator is monic in each coordinate, so multiplying by a scalar a makes all coefficients integral exactly when a lies in the product of the derivative ideals. Each derivative ideal is D. A conductor element is tested separately on the coordinate idempotents, giving the assertion. This proof includes nontrivial unramified degree. In the wildly ramified case the conductor shrinks strictly with n: a single fixed scalar cannot identify the normalized action nerve with the ramified Čech nerve in all degrees.

### Exact descent test for evaluated bundles

For a finite free semilinear B-module M, choose a B-basis and write its action matrices A_g. The semilinear datum is effective fpqc descent exactly when the matrix tuple lies entrywise in the image R_1⊂∏_G B, with the convention that the matrices identify the two pullbacks. Necessity follows by pullback. Conversely the tuple gives an R_1-linear map; its determinant is a unit by integral surjectivity of Spec(∏B)→Spec R_1. The cocycle relation holds over R_2 because it holds on its normalization and R_2 embeds in that normalization. Faithfully flat descent of modules gives a finite projective A-module. This is a finite exact interpolation test, independent of basis; checking just diagonal congruences or a semilinear action is not the test. For a finite diagram of bundles, filtration steps that are bundles, and marked maps, apply this criterion to all the objects. Equivariant morphisms then descend by full faithfulness. This retains both evaluated Frobenius endpoints and marked maps, rather than only their ranks or generic Euler classes. It does not assert that a raw prism or syntomic gauge is a finite free B-module.

### A different-bounded derived replacement, without assuming effective descent

For any complex M of semilinear B-modules, form the A-complex N=M_(hG) of derived coinvariants over A[G]. There is a natural map

\[
 \beta:B\otimes_A^{\mathbf L}N\longrightarrow M
\]

in D(B), given by the trace norm on coinvariants. Every element of D annihilates its cone in D(B).

Proof: choose a semifree resolution P over the skew group ring B#G. Its terms restrict to free A[G]-modules, since a free skew group module is induced on restriction. Thus P_G computes N; termwise the norm P_G→P^G is an isomorphism. The B-linear map B⊗P^G→P is injective by generic Galois descent and torsion-freeness (also directly for free skew group modules). For an A-basis b_i of B and its trace-dual basis b_i^∨ in D^(-1), the separability relation is Σ_i b_i g(b_i^∨)=δ_(g,1). Hence for d∈D and x∈P,

\[
 d x=\sum_i b_i\sum_g g(b_i^\vee d x)\in B P^G .
\]

The quotient complex is termwise killed by D. This proves the claimed annihilation, without multiplying by a new different for every cochain degree. It works for complexes with unbounded length via semifree resolutions; natural maps of diagrams can be computed with functorial resolutions. The bound is sharp as a uniform module statement: the semilinear permutation module ∏_G B has invariants B and the comparison image is R_1, with exact conductor D. The construction uses the actual wild field, not a fictional tame quotient. The output is a coarse derived approximation, not an exact fpqc descent or a proof that N is perfect.

On a coherent countable tower of such diagrams, take the inverse limit of the coarse complexes. Tensor by B commutes with the inverse limit since B is finite free over A. The Milnor sequence for the limit of the comparison cones shows that each cohomology group is killed by D² (an extension of two groups killed by D, for each fixed d and hence by the ideal square). With a compatible strict quotient model one can retain D itself; this requires the compatible model, not just individual nullhomotopies. This yields a bounded cohomological descent error rather than an error growing with n. In our good 3-division fields, δ/e≤1+v_2(e) for the normalized different exponent, with strict inequality in the bound δ≤e−1+e v_2(e). Thus 2^4 suffices on single comparison cones and 2^8 in the general tower cohomology estimate. These are safe bounds, not asserted optimal for the particular gauge. Tensor and determinant norms still require rank and actual lattice control.

For invariant marked sections the trace construction may introduce the group-order factor: the natural construction retains the mark morphisms as maps of coarse complexes, not as automatically primitive scalar sections. Likewise it retains both evaluated Frobenius maps when they are maps of the genuine semilinear diagram. This charge must not be hidden.

### Application to the supported comparison, and exact remaining gap

In the stabilized Cartier chart the relation I_D=I_T^24 is an identity of ideals, including the empty support where both ideals are units. In the weighted blowup of AP126, with local parameter s on the auxiliary projective line, the power map on the auxiliary line induces the map from Bl_(I_T,s) to Bl_(I_D,s_target), because the pullback of (I_T^24,s^24) is invertible on the source. Locally one of the original generators generates the invertible ideal and its 24th power generates the pulled-back ideal. By the universal property this construction is coordinate-independent and G-equivariant. In particular there is no need to choose a non-equivariant local equation to compare the two Cartier multiplicities. This does not by itself give an equivariant homotopy between the orientation arrows. If the Gysin, projective-bundle and proper-base-change identities used in AP126 are established in the equivariant supported category with the same nullhomotopies, their proof applies to this weighted map. FL17 would then yield an equivariant coherent lagged tower, to which the derived approximation applies wherever its evaluated complexes carry the B-linear action.

We have not proved this equivariant upgrade for the entire actual higher supported prismatic diagram, nor that the exact interpolation condition holds for its bundles and both endpoints, nor compared the resulting coarse approximation to the original intrinsic non-strict log-prismatic complex. The exact conductor calculation explains why termwise Galois normalization of its nerve cannot be that proof. This is substantial progress on the wild descent obstruction and a constructive coarse approximation for the evaluated category, not completion of the intrinsic wild descent gate.
