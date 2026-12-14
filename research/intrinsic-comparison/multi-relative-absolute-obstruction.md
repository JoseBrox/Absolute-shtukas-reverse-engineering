# CP092-M — Absolute obstruction to unit-loop corrections on the actual multiple precision fiber

**F0.5c-C/E/D and derived F0.7b.** Baseline main abbd96f757aee1642c4050acd9508500ab3764ea. Direct dependencies: [CP091-M](low-contact-syntomic-transgression.md), E34 [RA220–222](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c7d3def6f72ad8063e55ad51dcda2bdc1304550f/research/relative-addition-geometry/97-unit-loop-bocksteins-and-absolute-W-obstruction.md), T03 [T14](../../checkpoints/CP-T03-joint-nonsplit-derived-and-hodge-adelic.md), C46/AP212–214. Credit E for the genuine weight-one loop/Bockstein construction and the absolute and W tests, and T for the actual shared-base multi-overlap and total precision fiber. The purpose here is to apply those results together to the joint product, ruling out an entire class of proposed corrections without assuming that weight one generates higher syntomic cohomology. The true larger-coefficient cup and both original independent marked maps are not decided by this argument.

## M9. Restriction of the genuine weight-one negative classes to each arm

Use T14's actual shared first D and multi-overlap
$$
\mathcal K_{\bf G}=\bigotimes_D^{\mathbf L}\mathcal K_G
$$
with r_0>=1 relative sites (all at the same actual strict pair G>h, G/h=k=5^s, L_2=M/G, L_1=M/h), before W. Keep the actual AP199 reindexed inverse-factor V,Z,U=1-Z, not the original high forward coordinate. Assume 1<=v<=L_2, ell prime to 5, and v prime to 5, in particular the actual v=1,2 contacts. Retain all actual splitting roots at the marked value, with constant radicands over Z_5 as in RA222. Denote the actual absolute syntomic complexes of twist w and modulus c by S_(w,c), as in CP091-M and RA220.

At the common diagonal the genuine relative-to-Z_5 cotangent is the direct sum of the actual first-factor monic cotangents and one E_G for each arm. Each E_G is AP203's complex with q_R in degree -2, q_T,q_Z in degree -1, omega in degree 0, differential q_R->(Z^G,-G Z^(G-1)), (q_T,q_Z)->(G,Z). All other first-factor complexes have degrees -1,0. Thus the weight-one finite diagonal Hodge complex in cohomological degree -1 (after shift [-1]) consists only of the raw q_R coordinates of the arms; there are no degree -2 terms of the shifted complex. For any gamma in genuine H^(-1)(S_(1,L_2)(K_{\bf G})), its diagonal q_R coordinate on every arm is in
$$
 (L_2/Z^{G-1})D/L_2D.
\tag{M9}
$$

Indeed the actual diagonal augmentations of all other arms induce a retraction of animated algebras from K_{\bf G} to that one K_G. By functoriality of the Hodge map and cotangent splitting the coordinate is that of the restricted genuine weight-one class on the chosen single arm. RA220.3 gives exactly the stated containment. No assertion that pi_1 of the multi-derived tensor is a direct sum of the single-arm pi_1 groups is needed: new cross-arm Tor may be present, but the projected weight-one coordinates are controlled by the actual retractions. The ideal has r-depth MN2-(G-1)v.

## M10. Joint absolute necessary layer and exclusion of the loop-product subgroup

Use T14's actual smaller-coefficient product P_{j,k}^{(r_0)} in H^1 at weight w=j+r_0, j=1,2,3,4, with one phase from each arm and the actual base Kummer class of U. Its nonzero precision-relative lift is the total fiber class of the strict precision cube from T14.1. We first discuss the *single* inclusion of this product to L_1; the true multi-inclusion product equals the inclusion of L_2^(r_0-1) times it by T14.5 and must not be identified with the single inclusion.

On the absolute relative-to-Z_5 diagonal Hodge detector project to the summand with j-1 exterior factors from C_V, one from C_r and exactly one from each E_G, then quotient the span of q_Z,omega in every relative complex (an actual subcomplex, as in T14). Here C_V=[q_V --M--> dlog V] and C_r=[q_r --M r^(M-1)--> dr] are the genuine first-factor monic cotangents. In the corresponding shifted top degree-one coordinate use
$$
Q_r q_{T_1}\cdots q_{T_{r_0}},\qquad Q_r=\Gamma_{j-1}(q_V)dr.
$$
After coefficient reduction the only differential entering that coordinate is the sum of the Z^G raw-arm terms (the base differentials are divisible by M). The quotient of the top coordinate is D/(k,Z^G). By the actual unit Hodge form
$$
d\log U=-\frac{Z\,d\log V+v r^{v-1}V\,dr}{U}
$$
and T14.3, the image of the smaller product has coefficient
$$
\xi_r=4^{r_0-1}\eta_j v r^{v-1}V
$$
with unit leading coefficient and exact depth v-1. The factor 4^{r_0-1} is from the additional genuine smaller-coefficient torsion phases; no factorial of r_0 appears since they are distinct summands. As before eta_j is a unit up to the fixed product sign.

Suppose an actual lower-coefficient class x in H^0(S_(w,L_2)(K_{\bf G})) has coefficient Bockstein equal to P_{j,k}^{(r_0)}. Let a_i be its degree-zero coordinate with Q_r and q_R at site i, q_T at all others, using the signed convention making the coefficient of the top differential Z^G sum_i a_i. In the detector the signed sum A_\Sigma=sum a_i is well-defined on H^0 modulo L_2: boundaries from two raw positions contribute opposite Z^G terms, and boundaries from a base conormal position contribute multiples of M. This is the same actual tensor-of-two-term-complex cancellation as T14.7, with the C_r base direction. The lower cycle condition gives Z^G A_\Sigma divisible by L_2 in an integral lift. Computing the coefficient Bockstein in this finite free Hodge complex, base contributions divided by L_2 are multiples of G (in the r direction, G r^(M-1)), hence vanish mod k. Thus necessarily
$$
Z^G A_\Sigma/L_2\equiv \xi_r\pmod{(k,Z^G)},\qquad
\boxed{\operatorname{depth}_r(A_\Sigma\bmod L_2)=MN_2-(G-1)v-1.}
\tag{M10}
$$
This is a necessary joint absolute coordinate, not individually prescribed depths of every arm. It is sharp in this quotient Hodge detector: place the integral coefficient L_2 xi_r/Z^G in one arm. The numerator is integral since Gv<=M<=MN2, and the chosen coefficient has the indicated depth. This verifies a quotient-complex solution, not a genuine syntomic solution of the full equation.

Let L_w be the subgroup generated by all products gamma cup a, with gamma in H^(-1)(S_(1,L_2)(K_{\bf G})), a in H^1(S_(w-1,L_2)(K_{\bf G})). These are actual classes, with no hypothesis of lifting a from L_1 or integrally. By M9 the weight-one negative image is a linear combination of raw q_R coordinates all divisible by L_2/Z^(G-1). In the selected monomial with exactly one raw arm, every coefficient from any such product has that same ideal factor; summing and projecting cannot remove it. Therefore the signed sum of the raw coefficients of every x in L_w has depth at least MN2-(G-1)v modulo L_2. Its Bockstein top absolute dr coefficient is divisible by Z after dividing the differential by L_2. Reduction modulo Z of the top quotient kills it but not xi_r, which has depth v-1. This proves that **no member of L_w has the required Bockstein**, for every finite number of sites. The detected quotient residue has additive order five because Z is of depth v<=L_2<=M.

In fact the obstruction holds for the whole additive subgroup generated by products of arbitrary weight-one finite syntomic cohomology classes of total degree zero and weight w, together with L_w. If any factor has degree -1 the product is in L_w (the remaining factors have total degree 1). If any factor has degree <-1 its diagonal Hodge image is zero by the actual amplitude [-2,0] of the cotangent. Otherwise all factors in a nonnegative-degree total-zero product have degree zero. Their weight-one Hodge coordinates have degree -1 in the cotangent, hence no q_R; their product has zero selected raw coordinate. Its Bockstein contributes no top dr coefficient modulo k, by the base differential divisibility. This argument uses multiplicativity and the genuine diagonal projection; it does not assert generation of the full higher-weight group by such products or an exclusion of general indecomposable/negative higher-weight corrections.

## M11. Simultaneous W-path obstruction for these joint corrections

Adjoin the actual W^M=U over first D with its own full deck action, base-changing every arm. The actual smaller product is zero on this cover by the genuine k-root of U, exactly as in E34. In the degree-one selected two-coordinate detector with the other factors \Gamma_(j-1)(q_V) and all q_T, the only new relation connecting the V and r forms is the genuine W conormal differential. Modulo k the M dlog W term vanishes; its remaining two coefficients are proportional to (Z,v r^(v-1)V). The relative-arm raw boundaries give multiples of Z^G. As in RA222.4 the functional
$$
(A_V,A_r)\longmapsto v A_V-r A_r\quad\text{in }D_W/(k,Z^G)
$$
descends to the detector (the W relation is killed identically). Other base conormal derivatives vanish at this modulus, q_Z,omega are in the projected relative subcomplex, and terms with more than one W conormal cannot enter this particular exterior summand. Thus the construction is an actual chain quotient/detector of the indicated cohomology, not a functional on freely chosen pairs.

For any correction from the subgroup in M10 whose Bockstein matches the full smaller product's relative M5/T14.3 coefficient, A_V=4^{r_0-1}\eta_j Z in the quotient and A_r is divisible by Z. Since v is a 5-unit, the functional has depth exactly v (strictly below min(Ms,Gv)), hence is nonzero. The true smaller product is W-null, while this proposed correction is not. The faithful flat W-root extension preserves the strict depth inequality. This proves simultaneous failure on the genuine W-cover as well as the absolute layer, for that whole stated family of corrections on the joint overlap. The result also applies to the images of their precision-relative constructions after forgetting the relative paths. It does not identify those relative paths with the original independently marked source/endpoint fiber.

**Limit:** At v=5 the leading r-differential factor is divisible by 5; these thin-layer and W tests do not supply the stated obstruction there. The true multi-inclusion product is already zero at T14's threshold (r_0-1)N2>=s; our test is for the single inclusion after forming the smaller product. The actual full higher-weight H^0 image at L2 remains unknown, even for one arm. A successful correction must leave the excluded product subgroup and meet the absolute/W conditions as well as the relative M8 condition. C46's generic-compatible ordinary second-projection extension remains impossible; the vertical comparison and surviving primary trace must be retained separately in any original marked supported realization. No independent degree, central gate promotion or qualifying breakthrough alert.

Verification: the proof uses the actual arm retractions, RA220's genuine weight-one comparison, and actual derived wedge/cotangent and coefficient triangle of T14/CP091-M. The elementary depth and signed coefficient identities are tested by [the focused exact checker](../../computations/CP-092/check_vertical_arithmetic.js); not an independent computation of higher-weight syntomic spectra. Relevant primary source checked: Bhatt–Lurie, [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), Proposition 7.2.11, Theorem 7.5.6, Remark 8.4.16 (animated functorial dlog and weight-one comparison, and natural Hodge comparison). The actual input RA220.3 is used only at its audited low-contact scope. Independent review pending.
