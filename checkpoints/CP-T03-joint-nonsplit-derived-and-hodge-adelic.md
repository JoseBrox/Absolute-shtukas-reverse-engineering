# CP-T03 — Native three-channel relation tensors, cubical syntomic products and true Hodge adelic obstruction

**T-003 / F0.7b-M/T, F0.7a-R and G-Amp. Status: proved here on the specified arithmetic coefficient domains; independent review pending.** Start and prepublication main abbd96f757aee1642c4050acd9508500ab3764ea (CP091); starting T 4eb49395bed71476ce14fa42eede8a958523f8ad. Scope [issue #39 comment 7686913281](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/39#issuecomment-7686913281). T-003 remains operative. No main edits, self-approval or merge. No qualifying overall breakthrough under the standing notification threshold.

CP091 accepts T02 on its stated finite coefficient domains. This round deliberately moves beyond optimizing restrictions to a split diagonal. It constructs a different, four-site relation on the **three distinct original local Tate channels**, proves its sharp compatible precision comparison and derived finite-flat defect, treats the genuine multiplicative norm and actual joint syntomic products, and establishes a finite-real obstruction and constructive amplification theorem using the actual Hodge metric. These are complementary pieces of native tensor geometry, not an asserted identification of the original higher gauge with these objects.

Direct dependencies:
- AKS22–23, [actual three-channel Kummer compression](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/abbd96f757aee1642c4050acd9508500ab3764ea/research/grh-comparison/87-three-channel-kummer-compression.md), and A268/A270, [native graded Tate packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf655865f8ceed06d88e98b03589b40447acf38/checkpoints/CP-A51-native-graded-packet.md). Use their actual compensated group schemes, root compatibility and verified local Kummer relation, not replacement unit classes. Credit their construction and arithmetic calibration.
- CP086-G, [CP-T01](CP-T01-native-hopf-conductor-and-pressure.md), [CP-T02](CP-T02-sharp-native-clearing-and-precision-correspondences.md), especially T9–11. The relative invariant-map test and ordinary precision arrows are prior inputs.
- [CP091-M](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/abbd96f757aee1642c4050acd9508500ab3764ea/research/intrinsic-comparison/low-contact-syntomic-transgression.md), AP203/206 and RA218–219 (E33), including their actual animated Hodge comparison and coefficient-product conventions. Credit them for the single-site transgression, cotangent complex, ordinary defect connectivity and actual W paths. Our cubical product is new, not an assertion that the larger-coefficient single-site lift problem is solved.
- H12 [AHE54](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7fed37e986e30eb11aee791caeee8608ff78bc8f/research/arithmetic-hodge-extension/37-adelic-hodge-multiplication-and-polarization.md), AHE41–42/43/50, AHE1–2 and AHE5. Retain the actual free evaluated Hodge lattices, permitted root jumps, shear and positive quotient metric, not a split-point metric on this Hodge object.

No external ATG/ACH general comparison or target arithmetic inequality is a premise.

## T12. A genuine four-site arithmetic relation between the original nonsplit channels

### T12.1. The actual group correspondence and its tensor

Let p be odd, M=p^n, A=Z_p, B=A[r]/(r^M-p), and normalize v(p)=1. Take three actual split Tate-chart periods
$$
q_i=p^{D_i}U_i,\qquad U_i\in A^\times,\quad D_i>0,\quad i=1,2,3,
$$
as in A268 (retain the original quadratic twist separately if needed). Suppose the first two Kummer columns are a basis at M and the third has the **actual** relation
$$
\kappa_M(q_3)=a\kappa_M(q_1)+b\kappa_M(q_2).
\tag{T12.1}
$$
Use integer representatives a,b and choose the actual root C in Q_p with
$$
C^M=q_1^a q_2^b/q_3,\qquad
C=p^d C_0,\quad Md=aD_1+bD_2-D_3,\quad C_0^M=U_1^a U_2^b/U_3.
$$
This is possible exactly by the Kummer equality. The group homomorphisms are the ones of A270; do not choose independent roots for its two sides.

This hypothesis holds on the original AT-1 chart at p=5 (also p=7,17,43) by AKS23/A270. For a concrete labeling put q_1=q_0, q_2=q_1 of AKS23 (the two lifts), and q_3=q_* (the root). At p=5 their D_i are (10,4,2) and the signed-minor relation mod 625 in the original *,0,1 order is (286,502,477). Thus a=-502/286, b=-477/286 modulo 5^n for n<=4, with both units. For all n the actual Kummer columns give the relation. In particular these three distinct channels have **no nonzero pairwise flag-preserving map** over Q_5 (A270), but they do have the actual joint relation (T12.1). We use the pinned arithmetic proof of this, not a new computation of the p-adic nomes.

Let G_i=H(q_i,M) be the actual finite flat Tate group schemes on B with component t_i in [0,M-1], x_i^M=U_i^{t_i}, grade -D_i t_i for x_i. Let Q_M be the actual two-top common-bottom group scheme with components
$$
\mathbf c=(c_1,c_2)\in(\mathbf Z/M)^2,\quad
y_{\mathbf c}^M=U_1^{c_1}U_2^{c_2},\quad
\deg y_{\mathbf c}=-D_1c_1-D_2c_2 .
$$
The component group law uses exactly the two period carries. This is the finite native realization of AKS23's quotient with its actual unit extension data, not a split coordinate array. Define F_M:G_1 x G_2 x G_3 -> Q_M by
$$
c_1=t_1+a t_3\bmod M,\quad c_2=t_2+b t_3\bmod M,\qquad
y_{\mathbf c}=c_{\mathbf t}\,x_1x_2x_3,
\tag{T12.2}
$$
where
$$
H_1=(t_1+a t_3-c_1)/M,\quad
H_2=(t_2+b t_3-c_2)/M,\quad
c_{\mathbf t}=C_0^{t_3}U_1^{-H_1}U_2^{-H_2}\in B^\times .
$$
Indeed raising to M gives the actual target unit relation. On multiplicative representatives this is (w_1,w_2,w_3) -> w_1w_2w_3 C^{t_3} followed by the two period carries. It is well defined under change of representative and preserves the actual group law. The powers of r agree by Md=aD_1+bD_2-D_3. Thus it is a genuine degree-zero group-scheme arrow, retaining the actual divisor action and generic Galois action. Group-law identities verified on the generic fiber extend on finite free coordinate rings. The three individual original channel maps into Q_M are the actual A270 maps; when a,b are units the third top map is injective, as are the first two. The common bottom is not copied into three unrelated phase variables in the target.

Write E_{i,M}=O(G_i), D_M=E_{1,M} tensor_B E_{2,M} tensor_B E_{3,M}, and A_M=O(Q_M). For each output top component c there are exactly M possible input top tuples t: choose t_3 and solve for t_1,t_2. On any such branch the actual relative ring is
$$
(A_M)_{\mathbf c}[x_1,x_2]/(x_1^M-U_1^{t_1},x_2^M-U_2^{t_2}),
\qquad x_3=y_{\mathbf c}/(c_{\mathbf t}x_1x_2).
\tag{T12.3}
$$
The x_3 equation follows from (T12.1–2). This proves finite faithful flatness of F_M of rank M^3, without assuming etaleness at p. The kernel is the actual kernel group of this quotient (a finite flat group scheme by base change), with two unit-root directions and M top branches. We need not split its extension.

The actual relative trace on each rank-M^2 monic branch has value M^2 on 1, and zero on nonconstant basis monomials x_1^j x_2^k, 0<=j,k<M, by the monomial multiplication matrices. Thus the **normalized relative trace**
$$
R_M=\operatorname{Tr}_{D_M/A_M}/M^2:D_M\longrightarrow A_M
\tag{T12.4}
$$
is integral, surjective, A_M-linear and graded. The formula is an integral definition before reduction, not division by a zero coefficient afterwards. Trace is invariant under translation by the actual kernel group: it is natural under automorphisms after base change (or check generically and use flatness of the action ring). The pullback F_M^* is saturated, by coefficient extraction on any chosen top branch in (T12.3), and R_M F_M^*=M id.

This yields a genuine four-site tensor of **different arithmetic objects**
$$
\mathscr T_M\in E_{1,M}^\vee\otimes E_{2,M}^\vee\otimes E_{3,M}^\vee\otimes A_M ,
\quad
\mathscr T_M(f_1,f_2,f_3)=R_M(f_1\otimes f_2\otimes f_3).
$$
Independently chosen degree-zero coefficient maps on each site are actual morphisms in CP086-G. The tensor is forced by the relation/trace, not a common generic split identification of the three H_i. For e_{t,j}=delta_t x_t^j on each input and e'_{c,j}=delta_c y_c^j on the output, (T12.3) gives its entire monomial formula:
$$
\mathscr T_M(e_{t_1,j_1},e_{t_2,j_2},e_{t_3,j_3})=
\begin{cases}
c_{\mathbf t}^{-j}e'_{\mathbf c,j},&j_1=j_2=j_3=j,\\
0,&\text{otherwise}.
\end{cases}
\tag{T12.5}
$$
The exponents in the relative basis are j_1-j_3,j_2-j_3; since each is strictly between -M and M, trace can survive only when both vanish. Negative powers are legitimate because the roots are units. In particular there are primitive nonzero joint coefficients and the tensor's output map is surjective (choose a top branch and j). The shared bottom character and actual top relation are simultaneous constraints, not just three independent rank-two marginal data.

### T12.2. Exact native precision restriction, with all four independent sites

Let L|M, g=M/L, using the common B-chart with lower root r_L=r^g. At L use the same integer a,b and the actual compatible C_L=C^g, so C_{0,L}=C_0^g. Let pi_i:G_{i,M}->G_{i,L} be the actual multiplication-by-g precision quotient of T9, and pi_Q:Q_M->Q_L its two-top analog. In stripped coordinates pi_Q reduces both top indices mod L and sends y to y^g U_1^{-u_1}U_2^{-u_2}, u_j=(c_j-c_j mod L)/L. It is finite free of degree g^3 (g^2 top branches, one degree-g unit-root equation); the three pi_i have degree g^2. The square with F_M,F_L commutes by the actual multiplicative representatives and C_L=C^g, hence integrally.

We identify the actual failure of the square to be Cartesian. Set
$$
P=Q_M\times_{Q_L}(G_{1,L}\times G_{2,L}\times G_{3,L}).
$$
This is the actual ordinary and derived fiber product (the indicated finite free maps are flat). The natural map theta:product G_{i,M}->P is finite faithfully flat of rank g^3. To verify, fix a top tuple s of the lower inputs and an upper output top c compatible with F_L. There are exactly g lifts t: choose t_3 congruent to s_3 mod L, then solve for t_1,t_2 mod M; compatibility gives their required reductions. Write h_i=(t_i-s_i)/L, z_i for the lower stripped roots. On each such branch over P, choose
$$
x_1^g=U_1^{h_1}z_1,\qquad x_2^g=U_2^{h_2}z_2,\qquad
x_3=y_{\mathbf c}/(c_{\mathbf t}x_1x_2).
$$
The last root satisfies x_3^g=U_3^{h_3}z_3. In detail the lower relation uses c_{\mathbf s,L}=C_0^{g s_3}U_1^{-l_1}U_2^{-l_2}, l_1=(s_1+a s_3-c_1 mod L)/L and similarly l_2 (here c_j mod L denotes the representative of the upper c_j reduced modulo L). The identity needed is
$$
c_{\mathbf t}^{g}\prod_i U_i^{h_i}
=c_{\mathbf s,L}U_1^{u_1}U_2^{u_2}.
$$
Substitute C_0^M=U_1^aU_2^b/U_3 and h_1+a h_3-g H_1=u_1-l_1, with the analogous second equation. Thus each branch has two independent monic degree-g roots. This argument proves the statement over the actual ring P, even in wild characteristic.

Transitivity and base change of the actual finite free trace now give the integral identity
$$
R_M(\pi_1^* f_1\otimes\pi_2^*f_2\otimes\pi_3^*f_3)
=g\,\pi_Q^* R_L(f_1\otimes f_2\otimes f_3).
\tag{T12.6}
$$
Indeed theta has rank g^3 and trace on a pulled-back element is g^3 times that element; divide the two normalizations M^2 and L^2 using the p-flat integral equality. Define S_g^Q=Tr_{A_M/A_L}/g; it is integral, graded and surjective by the monic branch formula, and S_g^Q pi_Q^*=g^2 id. Hence the actual independent site maps
$$
(\pi_1^*)^\vee,\quad(\pi_2^*)^\vee,\quad(\pi_3^*)^\vee,\quad S_g^Q
$$
carry the four-site tensor \mathscr T_M to **g^3 \mathscr T_L**, exactly, before any splitting extension. All original input Kummer extension phases descend by their actual precision arrows; the output retains the true relation. This is a restriction to a nonsplit lower relation, not to an orbit-collapsed diagonal. Each original input Weil pairing is compatible with its precision map as in T9.3; no perfect Weil pairing on the rank-three common-bottom target is asserted.

**Sharp relative-invariant class.** Suppose each input map is the dual of an integral E_{i,L}-linear J_i:E_{i,L}->E_{i,M} with image invariant under ker(pi_i), and the output map R:A_M->A_L is integral, A_L-linear and invariant under ker(pi_Q). As in T9.6, the generic fiber invariants and invariant linear returns are constant functions and multiples of the fiber sum. The pullbacks are saturated by monic branch extraction; the normalized traces are surjective. Thus necessarily
$$
J_i=\pi_i^*\circ m_{a_i},\quad R=m_b\circ S_g^Q,\qquad
a_i\in E_{i,L},\ b\in A_L .
$$
This classification is valid before splitting, and for the graded subclass. If the restriction equality is alpha times \mathscr T_L with alpha a nonzero scalar in A (or B), equation T12.6 gives alpha \mathscr T_L(f_i)=g^3 b\mathscr T_L(a_i f_i). Choose top component idempotents whose output in T12.5 is a primitive component idempotent. It follows that g^3 divides alpha in B, and in A for a scalar of A, since all modules are free and the primitive coefficient is 1. Thus the least normalized scalar cost in this class is 3 v_p(g), attained by the displayed maps. This is **not** an optimality assertion over all independent maps or under arbitrary additional marked homotopy constraints. For m tensor copies the same proof with product group schemes, tensor trace normalizations, saturated maps and primitive idempotent gives g^(3m). The input precision pullbacks and output normalized traces compose along L|M|M' by finite-free trace transitivity; the scalar costs multiply. For fixed M all these maps and identities already act on the native graded chart; no auxiliary field factor appears.

### T12.3. Derived flat correspondence and exact norm in a genuine nonsplit global domain

The actual relative cotangent of F_M on the source is two copies of [D_M --M--> D_M] in degrees -1,0, using the normalized log conormals for the two unit-root equations (T12.3). The disjoint constant top branches add no cotangent. The relative cotangent of theta is two copies of [D_M --g--> D_M] by its actual monic presentation. In either case finite derived coefficient reduction modulo p^P has both H^-1 and H^0, of normalized B-length 2 rank_B(D_M) min(P,v_p(M)) or 2 rank_B(D_M) min(P,v_p(g)), respectively. This follows by the actual free two-term complexes; on tensor products the relative cotangents add after base change. These are the derived defects of the **flat** relation correspondence. They do not delete the different, nonflat monic overlaps of CP087-O/CP091-M. In particular no replacement of the actual original two Frobenius arrows by this square follows.

There is also a genuine simultaneous adelic realization of this four-site relation on global finite Kummer unit groups. Let K be a fixed number field, R=O_K, take U_i in R^* with U_1^a U_2^b/U_3=C_0^M for a unit C_0 in R, and use the same finite group schemes with these actual unit periods (no divisor root needed). For example take K=Q(sqrt(2),sqrt(3)), U_1=(1+sqrt(2))^2, U_2=(2+sqrt(3))^2, U_3=U_1 U_2, a=b=1, C_0=1, and M=5^n. This is an actual Kummer 1-motive coefficient, nonsplit over K since its zero-top root group mu_M is nonsplit over the totally real field for M>1. We do not assert independence of these global unit classes at every precision, nor that the original three local elliptic nomes globalize to them (AKS22 excludes the naive global match). All of T12.2's monic maps and invariant class work over R, or locally and then by equality of the global formulas.

At each complex embedding use the intrinsic point-coordinate Hilbert metric on functions on the actual geometric finite etale generic fibers and its dual; no ordering or global splitting-field choice is required. Each pi_i^* duplicates point values across a fiber of g^2 points, so its norm is g. The output S_g^Q sums g^3 point values divided by g, disjoint fibers, hence has norm g^(1/2). The same global maps thus achieve scalar g^3 and product norm g^(7/2) at every embedding. For m powers these are g^(3m) and g^(7m/2). This charges actual ranks and the fixed base field; no extra fields or varying ramification assumptions.

This is sharp in the relative-invariant class at **all finite places and infinity simultaneously**. The norms of J_i and R are g max|a_i| and g^(1/2) max|b| at each embedding. For each triple of lower geometric points mapping to y, the coefficient of \mathscr T_L is 1/L^2 in point functions. The equality forces g^3 b(y) product_i a_i(x_i)=alpha on that triple. Therefore the product norm is at least g^(1/2)|sigma(alpha)|. Integrality forces alpha divisible by g^3 globally, and the common scalar product formula yields the normalized log product norm >= (7/2) log g, attained as above. The same argument for products gives (7m/2) log g. This is a nontrivial finite-real same-output comparison to the actual nonsplit target, in an intrinsic arithmetic point metric. It is not the true Hodge metric of T15–16 below or a global realization of the original local Tate periods.

## T13. The multiplicative norm as an actual additional native operation, with its derived cost

A linear normalized trace must not replace the multiplicative determinant norm. The relation above has a natural norm law as well: for any finite locally free algebra S/R occurring in the monic branches, take the determinant of multiplication by a unit. On each branch of T12.3, the norm of 1-lambda x_i^e for e prime to M is
$$
(1-\lambda^M U_i^{e t_i})^M .
\tag{T13.1}
$$
Here lambda belongs to the branch base, and the expression is used as a unit when 1-lambda x_i^e is a unit. Indeed choose the other independent root variables so that x_i is one of the two monic roots (the product relation permits any choice of two); on a degree-M unit-root order, the norm of 1-lambda x_i^e is 1-lambda^M U_i^{e t_i} by the cyclic monic determinant or by finite faithful splitting and the product identity, valid also for negative e since x_i is a unit. The other root contributes the power M. Multiply over all actual top branches for F_M's full norm. This is the genuine norm on these Kummer unit relations. We do not identify their x_i with C/E's separate inverse-factor root V without an actual supplied map.

The same determinant construction applies to the actual row in CP091-M, D/A_G^base with Y=V^G, V^G=Y, rank G (write A_G^base for the ordinary lower base A there, not the root-overlap A_G). On this *actual* monic order the determinant norm of 1-Z is 1-Z^G, interpreted in the lower unit-root algebra. The trace/G is integral and surjective. The original root W^M=1-Z is retained. For any test ring over the lower base, a point of the Weil restriction of the L-th-root torsor of 1-Z is an actual root W_L in the extended finite free algebra; its norm satisfies N(W_L)^L=N(1-Z). Under a change of actual W_L by a root of unity H the new root is N(W_L)N(H). These statements are identities of determinant norms of actual units, not an asserted chosen trivialization or division of a torsion cohomology class. For the original W one can take W_L=W^(M/L) on the actual Weil-restricted diagram. This recovers the appropriate norm-path operation of AP197/C45/E33, not the two original marked homotopies.

**Derived norm identity cotangent.** Let S be finite free of rank d over a p-flat R, and write G=Res_{S/R} G_m (the actual open subset of the affine rank-d vector bundle on which the determinant of multiplication is a unit). It is smooth, with tangent S at 1. Take the actual *derived* fiber of [L]:G->G at 1, and the analogous derived fiber of [L] on G_m. These are derived root objects; their ordinary points are the genuine roots, but we make no assertion that the ordinary Weil restriction of a wild root group is always flat or a complete intersection. The determinant norm gives a map of these derived fibers by commutation with [L]. The induced cotangent map at identity is
$$
[R\xrightarrow{L}R]\ \longrightarrow\ [S^\vee\xrightarrow{L}S^\vee],
\qquad(\operatorname{Tr}_{S/R},\operatorname{Tr}_{S/R})
\tag{T13.2}
$$
in degrees -1,0, where S^\vee=Hom_R(S,R). This follows by the cotangent triangle for the derived fiber of a smooth map between smooth schemes and its differential L at the identity; the determinant norm differential is exactly Tr, since N(1+epsilon z)=1+epsilon Tr(z) for epsilon^2=0. In particular both conormal and tangent maps are the actual trace, not its normalized return.

If Tr=p^t R_0 with R_0:S->R surjective, L=p^l, the class of (T13.2) as a map of these two-term complexes in the derived category has exact additive order p^max(0,l-t), provided R/p is nonzero and p is regular. The map is nullhomotopic whenever p^l divides p^t, by the evident degree-zero-to-degree-minus-one map (Tr/L). In general the indicated multiple has this nullhomotopy; any smaller multiple is nonzero on H^0 because R_0 is primitive (evaluate at a preimage of 1) and the coefficient quotient is p-flat before reduction. This is a calculation of the actual identity cotangent morphism; it is not a vanishing assertion for the derived root-object morphism itself or for syntomic cohomology.

For F_M the trace content is M^2 by T12.4. For theta it is g^2 (one top branch and two degree-g roots, then sum), and for the actual CP091-M monic step D/A_G^base it is G. In particular the k-root norm for k=G/h on that step has nullhomotopic identity cotangent map, while the actual unit norm is 1-Z^G and the actual W-root path is not a linear constant return. This shows a precise obstruction to reading the Kummer norm path from only its identity-cotangent linearization. It is consistent with the C45 divided-root phenomenon and with CP091-M's nonzero pre-integration cup. The actual larger-coefficient syntomic lift, norm compatibility of the original *supported* higher comparison and nonzero integrated output do not follow from (T13.2).

## T14. A genuinely multipartite derived arithmetic cup on the shared inverse-factor overlap

Use the actual AP199 reindexed inverse-factor chart of CP091-M (not the excluded high forward factor). Keep the first D, B, M=5^n, v, V, Z=r^v V, actual U=1-Z, coefficient unit roots T_M and the original W torsor. Use 1<=v<M, ell prime to five as in CP091-M; at the actual low contacts v=1,2,5. We retain all these data and the actual first-factor inclusion and diagonal.

Choose r_0>=1 relative sites, each with a genuine strict output pair at the same M:
$$
G_i>h_i\ge5,\quad G_i/h_i=k=5^s,\quad
L_{2,i}=M/G_i\ge5,\quad L_{1,i}=M/h_i .
$$
They share the same smaller coefficient k but need not have the same G_i. Here r_0 counts relative sites and is not the root uniformizer r. On each arm use the actual animated overlap
$$
K_{G_i}=D\otimes_{C_{G_i}}^{\mathbf L}D,\quad
A_{G_i}=D[T_i]/(T_i^{G_i}-1)\longrightarrow K_{G_i}
$$
of CP091-M, with its genuine map K_{G_i}->K_{h_i}. Form the **actual derived multi-overlap**
$$
K_{\mathbf G}=K_{G_1}\otimes_D^{\mathbf L}\cdots\otimes_D^{\mathbf L} K_{G_{r_0}},
\tag{T14.1}
$$
with shared first D (and appropriate derived p-completion as in CP091-M). No substitution of the ordinary self-overlap for its derived counterpart is made. The input factor sites are independently chosen relative diagrams, with their individual strict maps, and a shared arithmetic base and actual unit. The whole cubical diagram is obtained by independently replacing any G_i by h_i. This is an intrinsic joint relation: all factors use the same first D, not independent generic roots for the same base.

For each arm take the actual smaller-coefficient torsion phase
$$
\delta_i=[T_i^{4h_i}]_k .
$$
For j=1,2,3,4 let B_{j,k}(T_1) be exactly CP091-M's coefficient-inclusive sector difference on the first arm, using L_{2,1} in its binomial coefficients and the actual base b_{1,k}=[V^{4M/k}/T_k^{2ell}]_k. Define the actual syntomic product
$$
\mathscr P_{j,k}^{(r_0)}
=B_{j,k}(T_1)\,\delta_2\cdots\delta_{r_0}\cup K_k(U)
\quad\in H^1(S_{j+r_0,k}(K_{\mathbf G})).
\tag{T14.2}
$$
All factors are the genuine finite torsion/Kummer classes pulled back from the ordinary intermediate root orders and first D by the actual ring maps. The multiplication, coefficient inclusions and Hodge detector are precisely the ones established/used in CP091-M/RA218, from Bhatt–Lurie, [Absolute Prismatic Cohomology, arXiv:2201.06120v1](https://arxiv.org/html/2201.06120v1), Proposition 7.4.7, Theorems 7.5.6, 7.6.2, Construction 5.5.3, Remarks 5.5.7 and 8.4.16. We reuse their verified scope on animated algebras and ordinary QRSP descent. No new general assertion of connectivity on animated overlaps is made.

### T14.1. Nonzero joint degree-one class, and actual multiple relative support

At the common diagonal, the relative cotangent of the derived tensor product over D is the direct sum of the actual relative cotangents of the arms. Transitivity splits the common base factor by the first D inclusion and retraction. Thus the actual cotangent presentation at the diagonal over B is
$$
C_0\oplus\bigoplus_i E_{G_i},
$$
where C_0 and E_{G_i} are CP091-M (M3), each with its own relative q_R,q_T,q_Z,omega. This follows by base change and the universal cotangent property of derived tensor products, not a claim about a cofibrant ordinary DGA model. The exterior power in weight j+r_0 has the genuine summand
$$
(\bigwedge^j C_0)\otimes_D \bigotimes_i E_{G_i}[-j-r_0].
$$
Project further in each arm onto the actual quotient complex [D q_{R_i} --Z^{G_i}--> D q_{T_i}] in degrees -2,-1: the span of q_Z,omega is a subcomplex, so this is a chain quotient also integrally, not just a selected basis vector of homology.

The Hodge coordinate of b_{1,k} is 4 q_V, of delta_i is 4 q_{T_i}, and of K_k(U) is -Z/(1-Z)dlog V, by the actual finite torsion Bockstein and unit calculation (M2–5). Only the term with one delta_1 from the first sector difference contributes to this summand. All other terms have higher exterior degree in the first relative arm and hence lie in different direct-sum summands. The projected degree-one representative is
$$
4^{r_0-1}\eta_j Z\, Q\otimes q_{T_1}\otimes\cdots\otimes q_{T_{r_0}},
\qquad Q=\Gamma_{j-1}(q_V)d\log V,
\tag{T14.3}
$$
where eta_j is the unit of CP091-M (M5) up to the fixed orientation. The only factorial is (j-1)!, a 5-unit for j<=4; products in distinct exterior summands introduce no r_0! denominator or numerator. These are the actual direct-sum exterior-power identities, including divided powers in degree -1.

After coefficient reduction, the quotient complex is the tensor of the indicated free two-term complexes and the two-term wedge of C_0, with differentials M and Z^{G_i}, shifted so its top degree is 1. Its top cohomology is exactly
$$
D/(k,M,Z^{G_1},\ldots,Z^{G_{r_0}})
=D/(k,Z^{G_{\min}}),\qquad G_{\min}=\min_i G_i .
$$
Thus the displayed Hodge image has exact additive order
$$
\boxed{5^{\max(0,\lceil(\min(Ms,G_{\min}v)-v)/M\rceil)}}.
\tag{T14.4}
$$
The proof is the actual root-depth test: D is finite free over the root DVR with r^M=5 and Z=r^v times a unit. In particular \mathscr P is nonzero for every finite number of sites r_0 and 1<=v<M, since s>=1 and G_{\min}>1. At the actual low contacts and L_{2,i}>=5 the displayed image has order five. This is a lower bound on the order of the pre-W syntomic class, not an assertion of its exact order k at H^1. The common depth is controlled by the weakest relative arm, not by multiplying individual depths.

Every arm's actual strict map to K_{h_i} kills delta_i, with its natural torsion identity trivialization. Hence \mathscr P has a genuine nonzero lift to the **total homotopy fiber of the full precision cube**, not merely to the separate kernels on H^1. Here is a construction of compatible higher relative lifts. For each i take the degree-zero relative class lifting delta_i in the fiber of S_{1,k}(K_{G_i})->S_{1,k}(K_{h_i}), using its actual identity trivialization (existence also follows from the long exact sequence). Factor B_{j,k}(T_1)=delta_1 times its actual polynomial in b_{1,k},delta_1. This polynomial and the actual base Kummer class are compatible across the cube. Over Z/k the derived tensor product is exact in each variable in the stable category of modules. The tensor of the individual fibers is the total fiber of their external tensor cube (iterate exactness). The actual syntomic products and maps of rings induce a natural map of that cube into the syntomic cube of (T14.1), after multiplication by the compatible polynomial and base class. Thus the tensor of the individual lifts maps to a degree-one total-fiber class whose image at the full G-vertex is precisely (T14.2). This is nonzero by (T14.4). This argument is also valid if lifts in individual animated spectra are nonunique; no uniqueness claim is needed. It retains all actual higher coherences in the total fiber, and does not infer a comparison on the original independent source/endpoint ideals from them.

### T14.2. True coefficient inclusion imposes a strict amplification limit

Now specialize to one common strict pair G,h for all arms, L_1,L_2,k=L_1/L_2=5^s. Each **true** larger-coefficient phase delta_{i,L_1} is the coefficient inclusion i_*(delta_i). The true first sector difference is i_*B_{j,k}. Form their actual product with the Kummer class at L_1, using the genuine coefficient-inclusive sectors (not primitive quotient phases). The module identity i_*(x)y=i_*(x red_k(y)) and i_*(x)i_*(z)=i_*(L_2 xz) gives the exact equality of actual cohomology classes
$$
\mathscr P_{j,L_1}^{\rm true,(r_0)}
=i_*\big(L_2^{r_0-1}\mathscr P_{j,k}^{(r_0)}\big).
\tag{T14.5}
$$
It follows unconditionally that the true product is zero as a syntomic H^1 class when (r_0-1)N_2>=s, and its order divides 5^max(0,s-(r_0-1)N_2) for all r_0. This is **actual coefficient-product nilpotence**, despite nonzero arbitrarily many independent smaller-coefficient products from T14.4. It does not depend on injectivity of H^1 under coefficient inclusion. It does not rule out a different operation with only one inclusion after the product, or independent tensor factors over separate bases with a different coefficient system. It also does not assert that a vanishing H^1 class is zero as a specified relative lift with all chosen higher homotopies.

There is an exact counterpart on the ordinary W-deck defect. Adjoin the original W on first D and its deck parameter H, and take the actual common defect ring
$$
R_{\rm def}=(D_W/Z)[T_1^{\pm1},\ldots,T_{r_0}^{\pm1},H^{\pm1}]
 /(T_i^G-1,H^M-1).
$$
This is the ordinary characteristic-five group chart of this multi-overlap with W cover: at Z=0 all root ratios are allowed, and W^M=1. It is the same nonzero ordinary monic complete-intersection chart as RA218 with additional independent root variables; regularity of the extra equations follows from their monic power bases. Use actual w_k=[H^{M/k}]_k in place of K_k(U) in (T14.2), giving a genuine degree-zero class. Reduction mod5 has the unit multiple of
$$
\Gamma_{j-1}(q_V)q_{T_1}\cdots q_{T_{r_0}}q_H
$$
in the actual relative conormal detector: only the term linear in the first relative delta contributes (other terms of its binomial expansion carry a factor L_2), all independent conormal variables remain, and the factorial (j-1)! is a unit. This is the RA218 argument with distinct independent variables; the conormal module of the regular monic equations is free, its divided-power monomial is nonzero. Since RA218's connectivity/coefficient-inclusion lemma applies to this ordinary quasisyntomic F_5-ring, the smaller-coefficient degree-zero product has exact order k. Using T14.5 with the actual W-deck coefficient gives exact true order
$$
\boxed{5^{\max(0,s-(r_0-1)N_2)}}.
\tag{T14.6}
$$
The genuine W torsor gives the Čech transgression of the pre-W product by the same root trivialization as M1. On the defect the component product is a W-direction Čech coboundary, with primitive obtained by using [W^{M/k}]_k in place of w_k (and the corresponding larger-coefficient expression). Thus (T14.6) is not a nonzero totalized original marked class. The pre-W nonzero multi-relative class T14.1 has its separate proof. No arithmetic output is made nonzero by merely counting these component products.

### T14.3. Joint necessary Bockstein condition on a *single* inclusion

For clarity distinguish i_*(\mathscr P_{j,k}^{(r_0)}) from the true product (T14.5). At common pair and v<=L_2, the quotient Hodge detector of T14.1 has degree-zero coefficients a_0 on the base P=\Gamma_j(q_V) times all q_T, and a_i on Q with q_R in arm i and q_T in all other arms. Absorb the fixed tensor signs so the top differential is
$$
M a_0+Z^G\sum_{i=1}^{r_0}a_i.
$$
If the single inclusion of the nonzero smaller product is zero in H^1 at L_1, the actual coefficient triangle gives a lower H^0 syntomic class whose Bockstein is the smaller product. Let A_\Sigma be the sum of its signed raw-conormal coefficients a_i in this quotient Hodge detector. This sum is well-defined modulo L_2 in cohomology of the detector: the incoming differential from two raw positions contributes opposite Z^G terms to the sum, and a base-P/raw-position term contributes a multiple of M, zero modulo L_2. The lower cycle condition gives Z^G A_\Sigma divisible by L_2 in the chosen integral lift. Dividing the actual differential by L_2 to compute the Bockstein, the base term M/L_2=G is zero mod k. As in CP091-M,
$$
Z^G A_\Sigma/L_2\equiv 4^{r_0-1}\eta_j Z\pmod{(k,Z^G)} .
$$
Since min(Ms,Gv)>v at low contact, this forces the exact depth
$$
\operatorname{depth}_r(A_\Sigma\bmod L_2)=MN_2-(G-1)v.
\tag{T14.7}
$$
This is a **joint** higher raw-conormal coordinate, not individually prescribed depths of every arm; incoming boundaries can move the contributions between arms. The bound is sharp in this quotient Hodge complex: put the actual integral coefficient L_2 4^{r_0-1}\eta_j Z/Z^G into one raw arm, zero into the others. It is integral by Gv<=M and gives the prescribed Bockstein in the quotient. This does not produce an actual lower-coefficient syntomic class, and is not a proof of nonvanishing/vanishing at L_1. At low contact the additional scalar in the true multi-inclusion product can already kill the displayed Hodge detector; T14.7 is deliberately the test for the single inclusion. No conclusion of the original fully marked lift follows from this necessary test.

**Interface with C46/E.** Refresh C46 now proves that its actual ordinary same-row second-projection partial trace (order five at the true coefficient) does not extend through the animated overlap with its original generic compatibility, and its further ordinary integration kills the partial comparison. The surviving primary trace is different. T14 gives intrinsic pre-W multi-relative products, not a means to bypass that obstruction or identify these products with the surviving integrated output. The original high Cartier conormal return also has C46's explicit large cost. Keep the actual W roots and determinant-norm paths, both original source/endpoint maps and all higher Tor. E's actual single-site Bockstein lift computation is not replaced by this Hodge quotient. No assertion of larger-coefficient H^1 nonvanishing beyond the stated cases.

## T15. A true Hodge-metric joint finite-real invariant for multiplication

We now work on H12/AHE54's **actual ordinary evaluated** Hodge coefficients. These are different from the point-function metric of T12.3. On the semistable Hodge-lattice hypotheses choose one actual integral primitive section s_0:B->U and the actual W line. At each finite bad place use one of the permitted native root jumps theta_v in (0,1). This choice is extra data: the U,L pair alone does not force the jumps (AHE41). At good places all c_{i,v}=0. For the actual M_k, local monomials w^i f^{k-i}, f=s_0(b), have lattice exponents c_{i,v}=ceil(i theta_v) at bad places and zero at good. Keep the original Hermitian quotient Hodge metric and all coherent specialization torsion as separate data, as required in AHE45/54. We compare these free ordinary lattices, not the full native convolution before invariants.

Fix positive degrees k_1,...,k_r with k=sum k_a, r>=2, and the actual coisometric multiplication
$$
\mu:\bigotimes_a M_{k_a}\to M_k.
$$
The AHE54 local carry of a route t=(i_1,...,i_r), sum i_a=i, is
$$
d_v(t)=\sum_a c_{i_a,v}-c_{i,v}\ge0,
\quad
R(t)=\left(\frac{\binom{k}{i}}{\prod_a\binom{k_a}{i_a}}\right)^{1/2}\ge1 .
$$
R(t) is the true orthogonal monomial norm ratio in orthogonal Hodge units. Let y_sigma be the actual orthogonal splitting error of s_0 at embedding sigma in Hodge units. Put n_K=[K:Q], L_y=n_K^-1 sum_sigma log(1+|y_sigma|). For any rational linear right inverse J_m of mu^{tensor m}, define its *joint positive-log cost*
$$
\mathcal C(J_m)=
n_K^{-1}\sum_{v\ {\rm finite}} d_v(J_m)\log Nv
+n_K^{-1}\sum_\sigma\log\|J_m\|_\sigma ,
\tag{T15.1}
$$
where d_v(J_m) is the minimal nonnegative integral clearing exponent for the actual finite lattices. The last logarithms are nonnegative since mu^{tensor m} is a coisometry and J_m a right inverse. All maps here are one rational map over K, not separate local optimizers. The coefficient shears at infinity are charged below.

**Joint route lower bound.** For every such J_m, even if it mixes generic monomial degrees and is not a tensor of simpler right inverses,
$$
\frac{\mathcal C(J_m)}m \ \ge\
\max_{0\le i\le k}\ \min_{\sum i_a=i}
\left(n_K^{-1}\sum_v d_v(t)\log Nv+\log R(t)\right)
-2k L_y .
\tag{T15.2}
$$
Proof: evaluate J_m on the repeated target monomial of weight i. In its expansion only source routes with each total i contribute to that target under mu^{tensor m}, and their coefficients sum to 1. Choose any nonzero coefficient u for such a word t_1,...,t_m. It is a scalar in K, independent of choices of generators of W and B since the source and target weights agree in every copy; the given splitting s_0 fixes the rational line decomposition. Actual integrality of a clearing gives v(u)+d_v(J_m)>=sum_j d_v(t_j) at each finite place, including good primes. The product formula for this nonzero scalar then gives the corresponding lower bound on its normalized archimedean log absolute value.

To estimate the actual operator norm, temporarily use the metric declaring the s_0 frame orthogonal with the same line norms. In that reference metric the monomial ratio for this entry is product_j R(t_j). Thus its absolute coefficient times this ratio is a lower bound for the reference operator norm, even with arbitrary off-route terms. The true metric differs by the actual rank-two shear f=f_perp+y_sigma w in unit frames, whose norm and inverse norm are <=1+|y_sigma|. On both source and target symmetric tensor Hilbert spaces this costs at most (1+|y_sigma|)^{2km} in comparing a right inverse's norm (symmetric quotient norm is functorial and multiplication is coisometric). Average, add the finite budgets and use the chosen coefficient's product formula. This yields the min over routes for every i, hence the maximum. QED.

The bound uses the **joint adelic profiles of routes**. It is different from the sum of local maxima of local minima in AHE54. It is not obtained by selecting local routes and assuming they are the same map. It also handles arbitrary rational right inverses, not only monomial sections. In general it is only a lower bound, but the next example shows it is of the correct leading order and can be unbounded when all separate local optimum costs are zero.

## T16. Sharp leading global Hodge obstruction even with every local right inverse integral

### T16.1. Actual conflicting jumps and nonvanishing of the global cost

Over Q use a semistable curve with the actual AHE1–2/Hodge lattice hypotheses. Partition its reduced bad-prime set into two nonempty parts with products A,B (coprime integers >1). Choose the allowed native jump 1/2 at primes of A and 2/3 at primes of B (root orders two and three on their actual charts). Use the actual same split s_0 and true Hodge metric with physical shear size |y|. The choice of these jumps is explicit; it is not claimed to be forced by the arithmetic base. Take the genuine three-site multiplication M_2 tensor M_3 -> M_5, a special case of the AHE54 formula (the formula applies for two inputs as well). At weight 4 the only routes are
$$
t_A=(1,3):\ (d_A,d_B)=(1,0),\quad R_A=\sqrt{5/2},\qquad
t_B=(2,2):\ (d_A,d_B)=(0,1),\quad R_B=\sqrt{5/3}.
\tag{T16.1}
$$
At all other weights 0,1,2,3,5 there is a route of zero carry at both jump types: take respectively (0,0),(0,1),(0,2),(0,3),(2,3). Each has reference norm ratio <=sqrt(10). These assertions follow immediately from the ceiling and binomial formulas, with the explicit table checked in the companion computation.

Consequently D_v=0 for every finite place in AHE54 (there is a local integral right inverse), including on every tensor power. Yet there is **no** common zero-carry monomial route at weight 4. For arbitrary rational right inverses on m copies, T15.2 proves the lower bound in
$$
\begin{split}
\min(\log(A R_A),\log(B R_B))-10\log(1+|y|)
&\le \frac{1}{m}\inf_{J_m}\mathcal C(J_m)\\
&\le \log\min(A,B)+\tfrac12\log 10+10\log(1+|y|).
\end{split}
\tag{T16.2}
$$
For the upper, use the common routes at other weights and the single weight-four route charging the smaller conductor product. This is one actual rational section in the global s_0 frame; its m-th tensor power has precisely the corresponding finite clearing cost m log min(A,B), and reference norm at most (sqrt(10))^m. Charge the true shear as above. The lower bound can also be seen directly: in any right inverse the repeated weight-four target has a nonzero coefficient u on a route with a positions t_A and m-a t_B. The finite cost must absorb the actual ideals A^a B^{m-a} and its reference norm entry is |u| R_A^a R_B^{m-a}; the product formula gives the claimed minimum. Thus no mixing of all the amplified monomials can remove this leading arithmetic cost. The inequalities retain the original Hodge metric; the auxiliary orthogonal-frame estimate is not a replacement of it.

### T16.2. Exact amplified integral reference-norm rate and bounded true-metric discrepancy

We can say more when J_m is required to be globally integral (zero finite clearing). Such sections exist, but the real cost grows. In the reference metric declaring the actual split frame orthogonal with its actual line norms, set
$$
C_*=\max(\sqrt{10},A\sqrt{5/2},B\sqrt{5/3}).
$$
Then the infimum of reference operator norm of integral right inverses J_m has exact exponential rate log C_*. The true Hodge norm has liminf and limsup between log C_* -10 log(1+|y|) and log C_* +10 log(1+|y|).

For the lower bound, in the repeated weight-four target the coefficients of all routes sum to 1. Reduction modulo any p|A shows the all-t_B route coefficient is nonzero (all other routes have positive carry at p). This coefficient is an integer divisible by B^m, giving norm >=(B R_B)^m. Similarly the all-t_A coefficient is nonzero and divisible by A^m. For the repeated weight-three target, at a prime of B only route (0,3) has zero carry; all other source routes have positive carry, so the coefficient on its repeated route is a nonzero integer. Its norm ratio is (sqrt(10))^m. These arguments apply even if J_m includes other generic degrees or large off-route components: only the matching weight tuple maps to the specified target. Integrality in the correct equal-weight coordinates forces those scalar divisibilities globally.

For a matching constructive upper, consider any target word with u positions of weight 4 and choose the common zero-carry route elsewhere. For each a=0,...,u choose one route word with a of these conflict positions of type t_A and the remaining of type t_B (for example take the first a). We need coefficients of the form c_a A^a B^{u-a}, c_a in Z, summing to one. The following **one simultaneous integral map** gives them with controlled norms, rather than a separate CRT choice of a full global tensor power at each prime.

Start z=1. For a=u,u-1,...,1 choose the centered residue c_a modulo B so that z-c_a A^a is divisible by B (A,B coprime). Replace z by (z-c_a A^a)/B. Put c_0 equal to the last z. The identity
$$
1=\sum_{a=0}^u c_a A^a B^{u-a}
$$
follows by substitution, and |c_a|<=B/2 for a>0. Put C=max(A R_A,B R_B). For a>0 the weighted coefficient norm ratio is at most (B/2) C^u. For the last coefficient,
$$
|c_0 B^u| R_B^u
\le R_B^u+\sum_{a=1}^u |c_a| A^a B^{u-a} R_B^u
\le (1+uB/2) C^u ,
$$
since R_B<=R_A and B>=1. All chosen coefficients have their required conductor divisibilities. At nonconflict positions the common reference ratios are at most sqrt(10); distinct target words have disjoint source multidegree supports, orthogonal in the reference metric. Therefore this actual integral section has reference operator norm bounded by
$$
\sqrt{m+1}(1+mB/2) C_*^m .
\tag{T16.3}
$$
No auxiliary field, growing scalar denominator or additional copies appear. It gives the exact asserted exponential rate for fixed A,B; its prefactor, especially B, is not uncharged for varying curves. The actual shear comparison transfers the bound with the displayed per-copy discrepancy. Together (T16.2–3) distinguish allowing a global finite scalar from insisting on integral maps, while preserving the original real Hodge metric. This is a fully simultaneous adelic construction and obstruction, not only a local index calculation. It does not characterize every possible cost tradeoff at a fixed arbitrary metric or general grouping.

### T16.3. The obstruction is unbounded on actual near-split semistable Frey families

For a genuinely arithmetic growing example use H11/AHE50's fixed-prime congruence-lattice family with prescribed dyadic depth 5. It supplies positive coprime odd integers A_0,B_0 supported on a fixed set of odd primes, with H=max(A_0,B_0)>=3^n+1, 3^n|(A_0-B_0), v_2(A_0-B_0)=5 and log H << 3^n/n^{r-1} for fixed r>=2. Square both odd endpoints and use the primitive triple
$$
(\min(A_0^2,B_0^2),\,|A_0^2-B_0^2|,\,\max(A_0^2,B_0^2)).
$$
The even gap has dyadic depth 6, since the sum A_0+B_0 has depth one. Use the actual signed high-dyadic Frey normalization of AHE5; its rational model is semistable (depth >4) with conductor the reduced radical of the triple. Its minimal area is bounded by the pinned actual complementary elliptic-integral estimate O((1+log H^2)/H^2). The odd conductor is <= Q_0 H^2/3^{n-1}, up to a fixed factor for the fixed primes Q_0, using the 3^n divisibility; the factor at 2 is fixed. AHE2's actual integral-splitting upper bound therefore gives
$$
S=|y|\ll (1+\log H)/3^n\ll n^{-(r-1)}\longrightarrow0
$$
on the rational semistable family. No independent lower bound on S is used here.

Partition the bad primes using the odd radicals of |A_0-B_0| and A_0+B_0, assigning the fixed extra primes to either part (no odd prime is common to the two factors, by coprimality). Both conductor products A and B tend to infinity. Indeed a bounded subsequence of either radical would put both A_0,B_0 and that difference or sum in one fixed finite prime support, and the corresponding normalized difference or sum equation is an S-unit equation x+y=1. Its finiteness forces finitely many coprime pairs, contrary to H>=3^n+1. Use the classical S-unit finiteness theorem, e.g. Beukers–Schlickewei, *The equation x+y=1 in finitely generated groups*, Acta Arith. 78(2) (1996), Theorem 1.1 and its introduction on S-units, [author's PDF](https://webspace.science.uu.nl/~beuke106/s-units.pdf) (statement and p.1 page image checked). The group of rational S-unit pairs is finitely generated; the equation has nonzero unit inputs, and coprimality recovers the pair from its ratio. No uniform radical growth exponent is inferred.

Use the explicit selected half- and two-thirds-weight jumps from T16.1 on these two conductor parts. Now the lower and upper in (T16.2) differ from log min(A,B) by a uniformly bounded constant (and a vanishing shear cost per tensor copy), while every local optimum is zero. For integral maps (T16.3) the amplified asymptotic real cost is log C_* within a vanishing shear discrepancy, and therefore log max(A,B)+O(1). This proves a genuinely growing adelic cost on actual, increasingly near-split Hodge lattices. It is a negative test to any proposed theorem gluing placewise optimal restrictions with O(degrees) real overhead for arbitrary chosen root jumps; it also supplies explicit constructive optimal leading costs in this family. It is **not** an intrinsic selection of those jumps, a lower bound for the original Hodge splitting size S, or a proof of a major Diophantine inequality. In the canonical full native convolution before taking degree zero the carry is different (AHE54), so this obstruction is to the *actual evaluated ordinary multiplication domain*, not every possible native operation.

## Verification, dependency refresh and decisive continuation

[Exact ECMAScript checker](../computations/CP-T03/check.js), executed in isolated ECMAScript; reproduce with node computations/CP-T03/check.js. [Output](../computations/CP-T03/output.json). The checker verifies actual pinned p=5 relation residue/valuation congruences (4), 22,150 monic unit-exponent identities, 22,150 grade identities, 75,925 precision unit identities, 303,700 transfer monomial identities, 94,485 top branch/lift tests; 216 independent exact integer companion/tensor multiplication determinants for the norm (with trace-content checks), 352 derived norm-order arithmetic checks; 315 root-depth annihilator cases, 3,780 true coefficient inclusion/order cases, 203 Bockstein depth tests, 114,660 signed boundary arithmetic checks; 12 exact route entries, 9,074 centered-digit Bezout identities and 63,518 exact weighted digit-norm inequalities, 526 square-family coprimality/dyadic identities. At higher M only deterministic selected tuples were tested; actual period roots and C are not newly computed. The cubical and derived statements use the displayed general proofs and pinned actual Hodge/weight-one comparison, not finite approximations to syntomic spectra. The signed boundary checks are elementary arithmetic diagnostics, not a computation of the full cotangent or syntomic chain complexes. The Hodge family uses the pinned AHE50 congruence/area/size theorem and classical S-unit finiteness, not a new numerical real-period computation. No formal kernel replay, all-place Hodge marked comparison or independent expert review yet.

Initial A55 db1d2360a1615e76e567c9288db6e87e1b599e91, C45 55a23fe11048af61b5bc25ea44879cc7a5f7832f, E33 b4b5c61aed32d527ebbc3dfc1a1a344d6a7cd02f, H12 7fed37e986e30eb11aee791caeee8608ff78bc8f. Publication refresh C46 f0fb16812127062be6dc3da25ae22654be44e1cb [checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f0fb16812127062be6dc3da25ae22654be44e1cb/checkpoints/F0-5c-C46-inverse-partial-trace-and-animated-obstruction.md), AP212–214 read: ordinary inverse partial order-five trace, exact further integration cancellation, actual generic obstruction to animated extension, original high conormal cost. E working head 45f1d3f7db490d5f0d0ddfe6fa20f28dbdfc6933 (new exact syzygy/unit-loop diagnostics, no completed E34 proof at refresh; use E33 as actual dependency). H12 unchanged. Final refresh additionally A56 17c2a51c01fa3f2ab8bf9f4400c3acf698f95136 [checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/17c2a51c01fa3f2ab8bf9f4400c3acf698f95136/checkpoints/CP-A56-higher-commutators-and-compact-pairing.md), read: actual higher commutator obstruction even for the rational-Kummer enlarged division field, reduced direct compact-support pairing with unresolved lift, distinct nonabelian layer required. T12 is an ordinary finite Kummer relation, not that mixed lift; it cannot be used to factor the actual A56 witness through the excluded field. Support S-Struct 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8, S-Dyn e0a9b916c838b321e10769211b99b2e700853399, S12 developing 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2. Other specialist proofs not independently re-certified. No claim to solve A55's remaining actual full coupled lift, C/E's original higher lift or H's critical size problem.

Applicable atlas controls: AT-0 actual split comparison where relevant; AT-1 genuine three-channel AT-1 finite Tate geometry at 5 and pinned inverse row on its own unit; AT-2 actual wild flat cotangent and retained animated overlap; AT-5 wrong target, trace vs norm and coefficient amplification loss; AT-6 common finite-real map obstruction, actual cubical total-fiber class and higher raw-conormal necessity. Hodge varying-jump example uses actual permitted ordinary evaluated coefficients, not arbitrary marked Hodge targets or proof of the original supported comparison. No original two marked endpoint/source ideal maps or higher nullhomotopies, nonzero fully integrated higher trace, uniform independent degree, unrestricted weighted tail, major analytic or conditional field target is established. No parent gate promotion.

Next decisive objectives, in T's constructive charter:
1. F0.7b-M/T: broaden T12 to actual multi-channel relations with non-unimodular or nonsplit top kernels, retaining their true image/saturation, and seek useful restrictions in an arithmetic category carrying all designated relative marks, not only kernel invariance. Compare its genuine rank and phase invariants with CP090-N/T02 on split domains. Audit T12–13 first.
2. F0.7a-R/derived F0.7b: use the actual multi-relative class and determinant-norm paths of T13–14 on a new *vertical* supported operation (respect C46's no-go for the generic-compatible second projection). Work with C/E/D to test an actual original marked source/endpoint fiber and higher conormal. T14.7 gives the joint necessary test for a single inclusion, not a syntomic lift. Stop naive repeated true inclusions after the exact threshold (T14.5–6).
3. Adelic F0.7b: use T15's genuine joint route profiles and T16's actual conflict theorem to identify an intrinsically justified jump/metric regime or a stronger native convolution comparison retaining coherent specialization torsion. Seek sharp simultaneous bounds in the true metric rather than independent local optima. The growing conductor counterexample is conditional on the explicit permitted choice of different jumps, not an obstruction to canonical native convolution itself.
4. G-Amp/F0.5c: coordinate a genuinely nonzero surviving higher supported output and its independent norm with H/C/E/Main; do not count a nonzero partial trace killed by final integration, a component Čech coboundary, or the point-metric lower estimate as the missing Hodge size/degree. This round strengthens the constructive theory independently of the still open original marked gate.
