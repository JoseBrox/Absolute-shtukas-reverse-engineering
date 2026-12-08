# 11 — Relative path action and bounded wild descent

**Track:** F0.5c-A/C/D, issues #8 and #10. **Status:** exact path-law construction on the actual finite coefficient orders of the pinned tower; elementary semilinear descent bounds; crystalline-prismatic application on explicit theorem inputs. The original boundary regulator and the original-model geometric filtered realization are still not identified. No AP4. Expert review pending.

## GT17. A common infinite relative path group on the actual nonabelian tower

Use A11/A13 and GT11–13, and the actual symmetric lifts of [A14/A72 at 4bd05f2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4bd05f249d7652d9f7d76b97477bee5ccd6e147c/checkpoints/F0-5c-A14-symmetric-residue-repair.md). A14's stabilizer-averaged wild tangent map has rank one and zero matrix bracket; the construction here instead uses the **mean-free** rank-two constant tangent map of GT12. These two changed connections are not identified by a gauge.

Define the class-two path group
$$
\Gamma=\mathbb Z^2\times\tfrac12\mathbb Z,\qquad
(v,z)(v',z')=(v+v',z+z'+\tfrac12\det(v,v')).
$$
This is a group by bilinearity. The three distinguished paths have v=(1,0),(0,1),(-1,-1), z=0. Their product in this order is (0,1/2), and the first two have group commutator (0,1).

For auxiliary order n=ell^r, ell>=5, reduce the coordinates modulo n (2 is invertible). By A72 the actual deck group H_n has a symmetric Lie-ring section s_n of the quotient onto the two Kummer directions, with compatible tower reduction and S_3 action. Using the exponential/BCH coordinates of A72 therefore gives actual compatible surjections
$$
\pi_n:\Gamma\longrightarrow H_n,\qquad
(v,z)\longmapsto\exp(s_n(v)+zZ_{\rm Lie}).
$$
Here Z_Lie is the specified generator of the center in Lie coordinates. The central paths map to the actual central automorphisms, with the half-phase interpreted by 2^{-1} modulo n. In particular the coefficient system does not replace the nontrivial tower by a commuting fictitious one.

At every residue prime and finite evaluated q-Witt stage use the actual coefficient ring R_n of A50–56 (or its relabeled chart), with theta^n=1, beta=theta-1, and its actual deck action. These deck actions fix theta over the cyclotomic base. In the lower-unitriangular group write logarithmic coordinates (s,t,w) relative to U=E_21,V=E_32,W_2=E_31, so multiplication adds (s,t) and adds w+w'+(t s'-s t')/2. Integral coordinates (s,t,j=2w) have multiplication
$$
(s,t,j)*(s',t',j')=(s+s',t+t',j+j'+t s'-s t').
$$
There is a left-multiplication action by matrices on (x_0,x_1,x_2,x_3) representing (1,s',t',j') in homogeneous coordinates:
$$
M(s,t,j)(x_0,x_1,x_2,x_3)
=(x_0,x_1+s x_0,x_2+t x_0,x_3+j x_0+t x_1-s x_2).
$$
It is defined integrally even at residue prime 2. Give the coordinates weights (0,1,1,2). Define the semilinear action
$$
\mathcal P_n(a,b,z)=
M(\beta b,-\beta a,-2\beta^2z)\ \pi_n((a,b),z).
$$
The matrix arguments are integral since 2z is an integer; the deck action commutes with these matrices. The identity
$$
(-\beta a)(\beta b')-(\beta b)(-\beta a')
=-\beta^2\det((a,b),(a',b'))
$$
proves exactly the group law. Thus this is a genuine relative path action on the actual orders, and on stable central-character sectors after relabeling as needed. Its definition does not require the bad-chart parameter to be a unit.

Over 1/2 the corresponding ordinary three-coordinate logarithmic group representation is \(\exp(\beta bU-\beta aV-\beta^2z W_2)\). The three distinguished paths give the horizontal inverses of the GT12 reduced matrices with the symmetric lifts of A72. In particular
$$
[\widehat S,\widehat T]=(1-\beta^2W_2)Z,\qquad
\widehat S\widehat T\widehat I=(1-\tfrac12\beta^2W_2)Z^{1/2}.
$$
The commutator convention is ABA^{-1}B^{-1}; the order of the three legs is as displayed. The central path (0,n) has trivial coefficient action but nontrivial matrix logarithm -n beta^2 on a characteristic-zero noncollapsed component. This is a relative path/holonomy action, **not** a finite-group horizontal action. The deck quotient still remembers the original finite relative CGZ torsor with its nonzero boundary.

For the chart permutations R and I use respectively the direction transformations (a,b)->(b,a) and (a,b)->(-a,b-a), with z->-z in both. On the matrix coordinates they become (s,t,j)->(-t,-s,-j) and (s,t,j)->(s+t,-t,-j), exactly the graded covariance of A64. They are compatible with the equivariant deck section in A72. On collapsed ghosts beta=0 the new matrix part is trivial, as it must be; the original divided classical comparison and the recorded mean data remain separate.

## GT18. Raw tower and Frobenius compatibility of the constant action

For a compatible upper order N=ell n with root theta_N and theta_n=theta_N^ell, put L=[ell]_{theta_N}. Then beta_n=L beta_N. Pull the lower order into the common upper coefficient order by the given field inclusion and functorial q-Witt operations, and extend its constant matrices over that upper order. The upper deck actions restrict to the corresponding lower deck actions by A72. The graded matrix D_L=diag(1,L,L,L^2) intertwines the upper constant action with the extended lower one, because
$$
D_L M(s,t,j)=M(Ls,Lt,L^2j)D_L.
$$
This is an identity of matrices over the actual ring, not an inverse at a collapsed ghost. The same identity with L=[p]_theta describes the raised-argument Frobenius comparison beta->theta^p-1, with the actual coefficient Frobenius applied to the deck-covariant data. The statement is a raw comparison to the raised system (on which the same paths act by the induced deck action), not an identification of all original cyclotomic descent gauges. On the common surviving graded quotient the relevant auxiliary cyclotomic inverse costs are those of A57; no inverse is asserted on the kernel of L. The four-coordinate model needs no division by 2. For any fixed finite word its matrices in the constant frame are bounded at infinity independently of h, by |theta-1|<=2 under complex embeddings and the explicit polynomial formulas; the field deck action permutes the corresponding embeddings.

This gives a common integral **constant normal form** across the coefficient tower, charts and residue primes, extending the GT12 good-overlap mean-free relation. Wherever A56 and the GT11 gauges are admissible, its constant leg is precisely the reduced mean-free leg; original A56 functions, tagged subtracted means and original relative torsor are retained separately. The nonconstant transitions from those data to the constant frame on all bad and wild overlaps, and their simultaneous real norm estimates, remain unproved. In particular there is no assertion that the changed connection is the original Bloch regulator; the universal central matrix alone does not detect an elliptic regulator. The actual AP29 quotient of C07, with its odd divisor-sum series and its two remaining nonzero residue channels, is now the required explicit relative comparison interface. This is stronger than repeating a local commutator calculation, but not globalization of the original motivic boundary morphism.

## GT19. Effective integral semilinear descent, with the different as exact uniform budget

Let B/A be the rings of integers of finite Galois local fields L/K of characteristic zero, G=Gal(L/K), e the ramification index, and different D_B/A=pi_L^delta B. Let M be any finite free B-module with semilinear G-action. By rational Galois descent its invariant lattice N=M^G is full in the K-space of invariants. Indeed invariant vectors can be cleared by a power of pi_K, and a basis over K generates a full B-lattice. In particular B tensor_A N injects into M; its image is BN.

**Uniform descent lemma.**
$$
\mathfrak D_{B/A}M\ \subset BN\ \subset M.
$$
Choose a free A-basis e_i of B and the trace-dual basis e_i^* of the inverse different. The separability identity is sum_i e_i g(e_i^*)=1 if g=1 and 0 otherwise. It follows by inverting the embedding matrix (or the trace pairing identity). For d in the different and x in M, all d e_i^* belong to B, and
$$
d x=\sum_i e_i\left(\sum_{g\in G} g(d e_i^* x)\right).
$$
Each inner sum is integral and invariant; the identity follows from the separability identity with g(d). This proves the claimed inclusion. The same argument applies to the lattice cut out by intersection with any G-stable rational filtered subspace, without claiming exactness of invariants.

If 0->M_T->M_E->B^m->0 is equivariant exact with the indicated trivial semilinear quotient, taking invariants gives the exact kernel N_T in N_E and image containing Tr_{L/K}(B) A^m: lift each standard basis vector and average its multiples by elements of B. By trace duality Tr(B)=pi_K^{floor(delta/e)} A (containment in pi_K^i A iff pi_K^{-i}B lies in the inverse different). This bounds the quotient defect independently of m and of the module rank. It is not a bound for unrestricted integral Galois descent with zero defect.

## GT20. Application and obstruction at potentially good wild 2

Take the actual higher Eisenstein integral extensions in C07, in the positive Tate-weight conventions of AP27–28 and GT14–16. At potentially good residue 2, the finite good-reduction Galois field L=Q_2(E[3]) has degree dividing 48 by the criterion used in GT8. Over L the actual extensions after restriction are crystalline by AP22/GT16's dimension argument. On the explicit inputs of Čoupek–Gazaki–Marmora v3, Theorem A / 3.14 and Appendix A.8–A.9, the extension of crystalline lattices with trivial quotient corresponds to an exact sequence of crystalline prismatic F-crystals (rank-m quotient by coordinate pullbacks). Use the Bhatt–Scholze equivalence for crystalline representations and prismatic F-crystals, including its crystalline rational evaluation at W(k_L). For each of these crystalline F-crystals evaluate its underlying crystal at the crystalline prism W(k_L), take its full lattice H_L, and extend to B=O_L using the rational crystalline-to-de Rham comparison. This is the crystalline **evaluation lattice**, not the Frobenius-pullback BK endpoint. Exactness on the good model gives an exact sequence of evaluation lattices with quotient B^m. Galois conjugation is functorial in the field and the representation, so the resulting B-lattices in the rational de Rham spaces have the semilinear G-action.

Applying GT19 defines canonical invariant lattices over the original Q_2 in these specified rational de Rham realizations. Equip them with the saturated filtration by intersection with rational filtered subspaces. No model-dependent splitting is required. Since delta<=e-1+e v_2(e) for local fields and e divides 48, delta<5e. Hence
$$
2^5 M\subset B N\subset M,\qquad
2^4\mathbb Z_2^m\subset\operatorname{im}(N_E\to\mathbb Z_2^m).
$$
These are two-sided lattice control and an explicit top-quotient defect on an actual original-base invariant lattice, independent of weight, rank or contact depth. They give a bounded potentially crystalline descent construction; they do not prove exact unramified prismatic descent to the original bad model. Neither exactness on the good field nor taking invariants identifies these lattices with a chosen integral geometric logarithmic filtration on the original model.

**Normalization refinement from C07.** AP27–28 improve the endpoint transport bound to
$$
c(p,e,r)=\max(0,\max_{j\ge1}\{rj-\lfloor p^j/e\rfloor\}),
$$
and prove equality of full determinant fractional ideals on the *paired Frobenius-pullback endpoints*, not on the unshifted HK lattice. The latter must still be compared with its Frobenius image. The transported monodromy is N/p by N phi=p phi N. Preserve this distinction in GT14–16: one must not sum an uncharged raw Frobenius correction over all good primes or identify the determinant equality with the required stable Hodge determinant. The explicit pairing of GT20's original-base filtration with the geometric collision-direction division of AP29 is still an integral comparison gate.

There is also a genuine obstruction to ordinary crystalline descent on the original base. For a primitive Legendre triple with v_2(abc)=2 (for example 4+33=37), AP16 gives the fractional stable differential exponent 1/3 modulo integers at 2; any extension over which E has good reduction must have ramification index divisible by 3. (The formula for the square of the differential is v_2(c)+(8-2v_2(abc))/6.) Suppose the even-weight representation Sym^k H_cov(E)(1), k>=2, were crystalline over Q_2. On D_cris,L(H_cov(E)), inertia of Gal(L/Q_2) would then act trivially on the symmetric-power Tate twist. Its determinant is trivial on the descent inertia since the determinant of H_cov(E) is a cyclotomic Tate representation, itself crystalline; likewise the extra Tate twist has trivial descent inertia. A finite-order matrix of dimension two with trivial kth symmetric power must be scalar (diagonalize in characteristic zero and compare successive monomials), and determinant one forces that scalar to be ±1. The kernel I_0 of this action on inertia is normal, with [I:I_0]<=2. In the fixed field L^{I_0}, of ramification index [I:I_0] over Q_2, H_cov(E) is crystalline: L/L^{I_0} is totally ramified with unchanged unramified subfield, and the crystalline descent invariants have full dimension. By the Coleman–Iovita crystalline good-reduction criterion E would have good reduction over L^{I_0}, contradicting the divisibility by 3. Thus the original ordinary crystalline realization cannot generally exist even after passing to these even symmetric powers. One needs a genuinely potentially crystalline/logarithmic or derived original-model object, not simply a stronger proof of ordinary crystalline descent.

See [CP-046](../../checkpoints/CP-046-exterior-path-wild-descent.md). The path and descent calculations do not supply the missing independent lower bound of CB16 or a nonzero global comparison to AP4.

**Subsequent audit:** [GT21–22](13-filtered-wild-descent-audit.md) refine GT20 by the inertia determinant constraint e|24, giving base-extension defect killed by 2^4 and free-quotient defect by 2^3, and extend the comparison to all saturated filtration quotients, tensors, exteriors and duals. They also clarify the Frobenius-pullback distinction in the Bhatt–Scholze comparison; neither result identifies the original geometric filtered lattice.
