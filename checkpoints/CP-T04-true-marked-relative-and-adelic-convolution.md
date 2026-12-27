# CP-T04 — True-coefficient marked relative nonvanishing, nonsplit marked returns and quantitative adelic convolution

**T-004 / F0.7b-M/T, F0.7a-R and G-Amp. Status: proved here on the specified arithmetic diagrams; independent review pending.** Start and initial publication-refresh main bc3ed8065ee2aae44a5e3664b91531a2868f2654 (CP092); starting T 2787cedfbd2d64084089090267d4ad3db98dcf5a. Claim [issue #39 comment 7695734836](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/39#issuecomment-7695734836). T-004 remains operative. No main edits, self-approval or merge. Standing major-breakthrough threshold respected: substantial scoped progress, not the completed general theory or major conjecture.

This round advances the **specified relative paths themselves** to the true larger coefficient, rather than trying to infer absolute H^1 injectivity. We also construct actual nonsplit restrictions retaining designated evaluations, an exact finite-dimensional asymptotic joint Hodge routing criterion with explicit field constants, and the actual higher-Tor defect of coherent Hodge multiplication under coarse evaluation. No external ATG/ACH general theorem or desired arithmetic inequality is a premise.

Direct inputs and credit:
- CP091-M and [CP092-M](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc3ed8065ee2aae44a5e3664b91531a2868f2654/research/intrinsic-comparison/multi-relative-absolute-obstruction.md), T03/T14, E34 [RA220–222](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c7d3def6f72ad8063e55ad51dcda2bdc1304550f/research/relative-addition-geometry/97-unit-loop-bocksteins-and-absolute-W-obstruction.md), CP087-O, AP194/203/206 and actual AP199 inverse-factor chart. Credit C/E/Main for the actual monic overlap and cotangent, genuine weight-one comparison, absolute and W tests; T14 for the shared-base precision cube. At refresh use C47 [AP215–217](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b9505383371326e6b693a1ace4cce00bb7022a52/research/additive-period-geometry/145-vertical-supported-inverse-overlap-and-high-residue.md) for the actual supported ambient and relative Chern class, not an asserted original raw log residue.
- [CP-T03](CP-T03-joint-nonsplit-derived-and-hodge-adelic.md) T12–13, actual AKS23/A268/A270 and T02/T9–10 for the nonsplit group relation, actual precision quotient, relative trace, cotangent and point metrics. We replace kernel invariance by a typed marked evaluation condition for the output return in T18; we do not assert that this condition implements the original higher gauge marks.
- [CP092-R](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc3ed8065ee2aae44a5e3664b91531a2868f2654/research/intrinsic-comparison/simultaneous-hodge-routing.md), H12/AHE54, H13/AHE56–57 and T03/T15–16 for the actual evaluated Hodge multiplication, route ideals, true shear, finite-scale capacity theorem. H10 [AHE45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/daba25ea55c9b3ddc53587cd8bd8f6e0e92a3e4a/research/arithmetic-hodge-extension/28-conductor-pair-deformation-and-weight-torsion.md) for the genuine full coherent specialization. We explicitly retain its torsion and its distinction from the free image.

## T17. The true-coefficient class is nonzero with its prescribed precision path

### T17.1. Actual cotangent comparison, including the square of phase maps

Use CP091-M/T14's actual inverse-factor chart, p=5, M=5^n, r^M=5, V^M=a=eps u^ell, Z=r^v V, U=1-Z, with the actual coefficient splitting roots in B and first D=B[V]/(V^M-a). All modules below are finite free over the root DVR where indicated, with the actual units; divisibilities are sharp by faithful flatness. Assume ell prime to5 and low contact 1<=v<=L_2, including actual v=1,2,5. For a strict pair use
$$
G>h\ge5,\quad k=G/h=5^s,\quad L_2=M/G,\quad L_1=M/h,
\quad L_2\ge5.
$$
Write K_g for the actual animated overlap D tensor^L_{C_g} D, and O_g=D[T]/(T^g-1) for its genuine ordinary intermediate root algebra, with O_g -> K_g. Use the actual strict arrow K_G->K_h and O_G->O_h (T maps to T). These are not the two independently marked original Frobenius/source maps. We retain W with W^M=1-Z as its own actual root cover, not the original high-coordinate W_hi.

At the diagonal relative to first D, AP203's cotangent E_g is in cohomological degrees -2,-1,0,
$$
Dq_R\xrightarrow{(Z^g,-g Z^{g-1})^t}Dq_T\oplus Dq_Z
\xrightarrow{(g,Z)}D\omega .
$$
The strict map has actual matrices
$$
q_R\mapsto kZ^{G-h}q_R',\quad q_T\mapsto kq_T',\quad
q_Z\mapsto q_Z',\quad\omega\mapsto\omega'.
\tag{T17.1}
$$
The phase cotangent of O_g over first D maps its conormal to q_T and log form to omega.

For the path calculation we need the square of these maps, not just individual cotangent objects up to an unspecified homotopy. Here is a strict presentation of the actual square. Put A_g^base=B[Y_g]/(Y_g^{M/g}-a), Y_g=V^g, C_g=A_g^base[Z]/(Z^g-r^{vg}Y_g). Over A_g^base use polynomial presentation in Z for C_g and in Z,V for D with relations Z-r^v V and V^g-Y_g. These are regular monic presentations; C_g->D preserves the variable Z. The precision map sends Y_G to Y_h^k and fixes Z,V, so the entire diagram of presentations commutes literally. On conormals the G equation factors as a difference of kth powers; after pullback to D its factor is k Z^{G-h}. For the normalized V equation the factor is k. In the two-variable presentation of D the relation Z-r^v V and its differential form give a contractible pair with coefficient one; eliminating it is natural under this precision change. The remaining transitivity map sends the C_g conormal to Z^g q_T and its form to Z dlog V. The natural cone of this strictly commuting square is E_g with (T17.1), and the natural map of the remaining D/A_g^base cotangent into that cone is the indicated inclusion. Ordinary O_g is the actual flat pushout over A_g^base, so its cotangent and its map to the derived pushout are those of this very same triangle. In particular the phase inclusion square is represented by these strict maps, not by freely choosing a homotopy between two chain maps. This uses the functorial regular-sequence conormal presentation of the cotangent complex (cf. [Stacks, 00S0, Lemma 10.134.2](https://stacks.math.columbia.edu/tag/00S0) for functorial presentation maps) and natural transitivity/base change in derived modules. One can also compare the two-variable presentations to the canonical polynomial presentations, sending the variables to the corresponding elements; these comparisons are natural on the displayed diagram. The cone argument is independent of a strict commutative DGA model of K_g.

In E_g quotient the subcomplex spanned by q_Z,omega, then shift [-1] as in the weight-one Hodge comparison. With orientations chosen consistently the result is
$$
P_g=[D\xrightarrow{Z^g}D]\quad\text{in degrees }-1,0 ,
$$
and P_G->P_h is (k Z^{G-h}, k). This is a genuine chain quotient of the actual cotangent diagram. The natural map from the ordinary intermediate root-phase cotangent followed by this quotient sends its conormal to the degree-zero basis of P_g. No generic splitting or loss of the precision path is used.

### T17.2. The relative cone has a new surviving coordinate

Write a_G=Z^G and b_h=Z^h (these symbols are not the unit radicand a). Since Gv<=M and h=G/k, we have b_h | k in D and a_G | L_2. The fiber of the map P_G->P_h has terms in degrees -1,0,1 with differentials
$$
D\xrightarrow{(a_G,k a_G/b_h)^t}D^2
\xrightarrow{(k,-b_h)}D .
\tag{T17.2}
$$
In degree zero write (x,t), and change coordinates to (x,z) with z=(k/b_h)x-t. This is an integral triangular isomorphism of the actual finite free complexes. It gives the direct-sum expression
$$
F_h^G\simeq U_G\oplus V_h,\qquad
U_G=[D\xrightarrow{a_G}D]_{-1,0},\quad
V_h=[D\xrightarrow{b_h}D]_{0,1}.
\tag{T17.3}
$$
This is a statement about the selected Hodge chain quotient, not a split of the full animated overlap, syntomic spectrum or its Ext terms.

Use the actual smaller torsion phase delta=[T^(4h)]_k on O_G. Its restriction to O_h is the identity with its actual identity trivialization. The canonical precision-relative lift is taken on O_G->O_h first and then mapped into the genuine overlap diagram. In the ordinary root-phase Hodge complexes, shifted [-1], both source and target have degrees 0,1; the source conormal coordinate is 4 by the actual relation (T^(4h))^k=(T^G)^4 (CP091-M/AP194). Thus its Hodge relative lift has representative (4,0) modulo k: the target has no degree -1 term, and the source conormal maps to k times the target conormal. The functorial square T17.1 carries this **particular** representative to the fiber (T17.2). In the split coordinates of T17.3 its two entries are 4 and 4k/b_h. This explains why forgetting the target path can lose the entire signal.

Take the canonical CP091-M sector lift
$$
\widetilde P_{j,k}
= C_j\sum_{m=1}^j\binom jm L_2^{m-1}
 b_{1,k}^{j-m}\widetilde\delta\,\delta^{m-1}\cup K_k(U),
\quad j=1,2,3,4,\quad C_j=\binom4j(2\ell)^{4-j},
$$
where tilde delta is the lift just described, and b_{1,k}=[V^(4M/k)/T_k^(2ell)]_k is the actual reduced bottom section. This is a genuine degree-one class in the precision fiber of weight j+1. Fiber of a map of coefficient algebras is a module over its source, so the products are well-defined. It is the same canonical lift as C47/AP216 after forgetting inverse-W path, not an arbitrary lift of an absolute class.

Under the natural multiplicative Hodge comparison to the diagonal over B select the actual exterior summand with j base factors from C_V=[q_V --M--> dlog V] and one relative factor. The base divided-power factor Q=Gamma_(j-1)(q_V)dlog V in shifted degree one has a direct summand after reduction at any coefficient dividing M, since the base differential vanishes there. Project to Q and to the relative quotient P_g above. By CP091-M M5, only the linear delta term contributes; the other terms are in different exterior summands. The selected degree-one coefficient on the source conormal is eta_j Z, where
$$
\eta_j=-C_j j(j-1)!4^j/(1-Z)
$$
is a unit up to the fixed product sign. The target-path entry is zero before the change of coordinates, since the relative phase lift came from the ordinary root-phase diagram. This statement concerns the map on the fiber of the chosen Hodge diagram; the argument for the target path is T17.1 and the ordinary-phase amplitude, not an assumption that all relative lifts have the same image.

Let c=5^N be any coefficient with k | c | M. Apply the genuine coefficient inclusion i_{k,c}, multiplication by c/k on representatives, to the actual fiber class. In V_h from T17.3, the selected image, in degree one after the base Q factor, is
$$
\boxed{(c/b_h)\eta_j Z\quad \bmod c\quad
       \text{in }\operatorname{Ann}_{D/c}(b_h).}
\tag{T17.4}
$$
Indeed in T17.2 the representative is ((c/k)eta_j Z,0); the integral change of coordinates supplies (k/b_h)(c/k)eta_j Z. The target complex V_h shifted by the base degree has no incoming term to its selected degree one, so this is not a boundary. Its exact r-depth is MN-(h-1)v, strictly less than MN; hv<=M/k and h>1. Thus it has exact additive order five in this detector. The conclusion holds at all actual v=1,2,5, including v=5 where the previous absolute dr detector lost its unit. In particular at c=L_1, even though the absolute relative-over-B top coordinate (L_2 eta_j Z) is a boundary in P_G, the canonical precision-relative class is nonzero.

**Theorem T17.** The actual canonical smaller-coefficient precision-relative class remains nonzero after every single inclusion k->c with k|c|M. For c=L_1 and one arm this is a genuine lift of the actual true larger-coefficient product with its prescribed precision null path: the coefficient-module identity i(x)y=i(x red_k(y)) on the fiber gives exactly the canonical larger sector expansion (with its actual phase L_2 multiplier). At an adjacent strict pair k=5 the order of the actual relative class, before and after inclusion, is exactly five, since it is annihilated by five and detected by T17.4. At general k we prove nonvanishing and order divisible by five, not exact order of the entire class.

Consequently **no lower-coefficient class in the genuine precision-relative H^0, of any kind or weight-one generation status, has Bockstein equal to this canonical relative smaller cup** for the triangle k->L_1->L_2 in weight j+1. This follows by the actual long exact sequence of the relative coefficient triangle, or directly from the selected V_h detector, whose shifted degree-zero term is zero. E34's relative loop correction matches the relative-over-B source Hodge image after forgetting the precision path; it cannot match the full canonical class with that path. This does not resolve E's absolute higher-weight Bockstein problem. In fact if the absolute larger product is zero, the nonzero relative class must be a nontrivial connecting class from the target K_h. The prescribed relative path may not be changed by fiat.

There is a useful additional conditional absolute test. For v prime to5 at one arm, use the actual absolute-over-Z_5 summand with Gamma_(j-1)(q_V)dr instead of Q, retaining the actual r^M relation and projecting the other first-factor conormals as in CP092-M. Its base differentials are again multiples of M. Replace eta_j Z in T17.4 by eta_j v r^(v-1)V. This gives another nonzero detector at c=L_1. If the true absolute H^1 product were zero, exactness for the precision fiber would supply x in H^0(S_{j+1,L_1}(K_h)) with connecting image the canonical relative class. In this selected Hodge summand the connecting map sends a target raw-conormal coordinate to (0,t) in T17.2 (up to orientation); the split coordinate is -t. Therefore x must have signed absolute q_R dr coefficient of exact depth
$$
MN_1-(h-1)v-1
\tag{T17.5}
$$
modulo L_1, and its V-form raw coordinate must have depth MN_1-(h-1)v. These coefficients are well-defined in the selected quotient modulo L_1; incoming base differentials vanish there. The exact weight-one negative-coordinate image at K_h is (L_1/Z^(h-1))D/L_1D by the same RA220.3 proof (the actual pi_1 norm loop and dlog at overlap h; that proof needs only low contact (h-1)v<M, not a further strict arrow). Thus the required x cannot belong to the analogous subgroup generated by negative weight-one times higher degree-one classes, nor the all-weight-one degree-zero product subgroup (CP092-M's argument). This is a new constraint **on a target correction** if the absolute true class vanishes, not a proof excluding arbitrary higher-weight classes on K_h. It complements rather than replaces the absolute/W lift question.

### T17.3. Several genuine arms, the inverse-W mark, and the actual high ambient

Use T14's actual multi-overlap K_{\bf G}=tensor^L_D K_{G_i}, each with strict G_i->h_i and G_i/h_i=k, 1<=v<=min_i M/G_i. The smaller class is T14.2, with a sector difference in the first arm, all other genuine phases delta_i, and the actual base Kummer unit U. Use the canonical ordinary phase lift for every arm as in T17.2. Tensor of the individual fibers is the total fiber of their external tensor cube, by exactness of derived module tensor in each variable. Cup product gives its actual map into the syntomic cube; this is T14.1's construction, now with specified ordinary paths. The actual cotangent splitting of the derived multi-overlap at the common diagonal is C_0 plus the direct sum of E_{G_i}. On the exterior summand with j base factors and one from each arm, followed by the natural quotient in T17.1, the Hodge cube total fiber is the tensor over D (with coefficient reduction) of the fibers F_{h_i}^{G_i}, times the chosen base factor. This is exactness of tensor on the actual diagrams, not a homology-only substitution. The image of the smaller canonical lift is eta_j Z times the product of the relative vectors (x=1,t=0) from each arm, with the additional factor 4^(r_0-1), where r_0 is the number of arms.

Choose i with h_i minimal. In the direct-sum expansion from T17.3 project to V_{h_i} on that arm and U_{G_j} on every other arm. There is an integral chain map
$$
U_a\otimes V_b\longrightarrow V_b
$$
if b|a, where U_a=[a] in -1,0 and V_b=[b] in 0,1, sending the tensor of the degree-zero top of U_a with the bottom of V_b to that bottom with coefficient one. Indeed in degree zero write (x,y) for the components top/bottom and raw/top. The map is x+(a/b)y, in degree one it is the identity, and in degree -1 zero. The two differential equations are a+(a/b)(-b)=0 and b(x+(a/b)y)=bx+ay, so it is a chain map with the actual signs. For every other arm b_{h_i}|a_{G_j} by the choice of minimal h_i. Compose these maps, using the tensor symmetry with its signs to order factors. This contracts the selected summand to V_{h_i}. No division by a nonintegral power of Z is involved.

Consequently the canonical **single inclusion** of the whole smaller multi-relative product at any k|c|M has in this shifted detector the coefficient
$$
(c/Z^{h_i})\,4^{r_0-1}\eta_j Z\bmod c.
\tag{T17.6}
$$
The same strict depth argument proves nonzero for arbitrary finite r_0. This is not the true product with a separate larger-coefficient inclusion on every arm. For common pair the latter equals the single inclusion of L_2^(r_0-1) times the smaller product, also for the canonical cube lifts, by natural coefficient-module multiplication on the actual total fibers. It vanishes when (r_0-1)N_2>=s; our detector already loses it after the first extra factor L_2. This retains T14.5's exact obstruction and does not manufacture geometric amplification of the true product. The adjacent case of T17.6 has exact order five as above. Under actual fixed-output geometric refinement, the inherited relative quotient map sends the normalized conormals to the new ones, while the actual unit is 1-z^Q with form -Q z^Q/(1-z^Q)dlog V'. The inherited detector T17.6 is killed by that Q factor (its target ann(Z^{h_i}) has order at most five at the inherited low depth). The recomputed cup for 1-z is a different class. No free refinement amplification.

For the genuine inverse W-root cover D_W, take the base Kummer class in the fiber of its restriction, with actual root W^(M/k). Combine its lift with the canonical precision-phase cube by the external tensor of the two kinds of arrow diagrams, as in C47/AP216. This supplies a nonzero class in the **total fiber with all precision paths and the inverse-W path**, after the same single inclusion. Indeed forgetting the W path gives the already detected class T17.6. For one arm the inclusion at L_1 uses the true phase inclusion and compatible Kummer root W^h (its reduction is W^(M/k)), so this is the true coefficient lift in C47's actual square, not an unrelated prescribed W homotopy. All higher Tor and coherence in that fiber remain.

On the actual one-arm AP199 inverse row ell=1, v=d=1,2,5, use the actual high ambient and C47/AP216's relative first Chern class c_H of (O(1), X_0-H X_1 on the complement of the full original high equation). H is the actual section of AP214 with H^M=c_hi, and the factorization of F_hi makes the trivialization genuine. The natural pullback and product of c_H with the preceding total-fiber class gives exactly the coefficient-inclusive supported vertical class on the base-changed original ambient of C47. **It is nonzero at L_1**, and in fact under the single inclusions k|c|M. We need not assume a syntomic PBF or trace theorem on arbitrary animated support to prove this.

Here is a direct detector proof. Forget support and work on the two ordinary polynomial affine charts of the projective line over each animated vertex, with their Laurent intersection. Pull the natural multiplicative Hodge comparison on these charts to their actual common diagonal over D. The cotangent over B then splits as the base diagonal cotangent tensored with the chart polynomial ring plus its free relative differential, by the actual polynomial smooth base change. The splitting is compatible with the Laurent transition and all maps of vertices. Select the wedge summand with one projective-line form, as well as the base summand of T17.2. The forget-support image of c_H is c1(O(1)); its Hodge image on the cover is the usual dlog transition, dx/x up to the fixed sign. This follows directly by applying the weight-one dlog comparison to the line bundle's actual transition unit (the relative Chern construction is BL Variant 8.4.17). The ordinary projective-line Cech complex for Omega^1 over D has H^0=0 and H^1 freely generated by dx/x: on the Laurent intersection all monomials in dx except x^(-1)dx are in the sum of the two affine differential modules. Projecting that free Cech coordinate gives a natural map back to the base Hodge detector, shifted by degree two (the one-form shift [-1] plus Cech degree one). The calculation works over D/c as well, with no division by M. Cup with c_H followed by these actual maps gives the original base detector T17.4. This proves supported nonvanishing with both coherent paths, not merely nonvanishing of an absolute S specialization. It uses affine animated Hodge comparison/Zariski descent as in CP091-M and C47, and explicit ordinary Hodge integration, not an unverified animated proper syntomic pushforward.

If the actual distinct high W_hi root is adjoined by the common monic base change of C47, the same nonvanishing persists on this inverse row. At the common diagonal H=r^{d(2M-1)}u^2 V^{-1} by AP214's actual formula; put D_hi=D[W_hi]/(W_hi^M-(1-H)). It is finite faithfully flat. In the relative-over-B cotangent of this first factor retain the new normalized high-root conormal q_hi; its derivative is M dlog W_hi-dlog(1-H). Modulo c|M the only new coefficient into the V-form is -H/(1-H), up to sign, of depth d(2M-1). This is divisible by b_h=Z^h. Project the base exterior summand to j-1 q_V factors and one factor from the two-term q_hi -> dlog V block (other base summands and the high W form are separate modulo c). Tensor that block with the selected V_h detector. After the appropriate shift it is exactly the U_a tensor V_b contraction just proved, with a=-H/(1-H) and b=b_h. The contraction sends the top base form times the bottom V_h coordinate to the same coordinate, so T17.4 remains nonzero over D_hi. The two-term presentation is the actual monic high W equation, independent of the inverse W relation. Forget the inverse-W direction to detect, retaining its path via the full total fiber as before. This argument claims no equality of the two W paths and no nonvanishing after arbitrary other base changes.

The supported class is vertical: after inverting five the actual strict overlap maps are equivalences at the diagonal, so the precision fiber is zero there. Preserve the separate primary AP199/IR40 trace and its actual determinant-norm paths, and the actual original high and inverse root relations. C46 excludes the stipulated generic-compatible ordinary second-projection extension and its integrated partial trace vanishes. C47 excludes the specified primitive ordinary full high Cartier residue return at the smaller coefficient. Our Hodge detector is not a primitive monic residue return at L_1 or a descent to the original B. In particular no claim that the full original log source has a map realizing this vertical class, or that its two independent Frobenius/source/endpoint marks are the precision and inverse-W marks, follows. This is genuine progress at the true coefficient on the actual supported base-changed diagram, not a solution of the original marked degree gate.

## T18. Nonsplit precision restrictions with specified marked evaluations, beyond kernel invariance

Use T12's four-site tensor of the three actual AT-1 Tate channels and actual two-top common-bottom quotient Q_M. At the actual precision map M->L, g=M/L, the input pullbacks preserve every actual specified compatible input point by functorial evaluation. T12.6 is the genuine tensor identity with these three input maps:
$$
\mathscr T_M(\pi_1^*f_1,\pi_2^*f_2,\pi_3^*f_3)
=g\,\pi_Q^*\mathscr T_L(f_1,f_2,f_3).
\tag{T18.1}
$$
Previously we required a kernel-invariant relative-linear output return; its optimal scalar for the whole tensor is g^3. Now require instead that the output return preserve **specified actual marked evaluations**, with their actual precision reductions. In general these are not invariant under the kernel; T9/T12 already warned that invariant returns cannot retain a chosen individual evaluation. We give an exact criterion and actual simultaneous maps on this different, precisely typed category.

### T18.1. Exact marked interpolation in the actual finite monic branch algebra

Work first over an integer DVR S containing the specified actual marked coordinate values and their lower reductions (no assumption that the entire group splits there). Let A_L,A_M be the actual Q_L,Q_M coordinate algebras after this base change. On each lower top component the ring is A=S[Y]/(Y^L-U_0) with unit U_0; the upper algebra is the product over actual upper top lifts b of the monic degree-g relative rings
$$
A[X_b]/(X_b^g-c_bY),\qquad c_b\in S^\times
$$
with the actual unit carries (T12.2/T9.1). On a lower component, an A-linear R:A_M->A_L is determined by the images r_{b,j}(Y) in A of the actual monomial basis on branch b, 0<=j<g. The condition R pi_Q^*=alpha id is precisely sum_b r_{b,0}=alpha.

Take finitely many actual upper marked sections defined over S. Within a lower top component denote their lower coordinate values y_i, upper branch labels b_i, and upper coordinate values x_i, with x_i^g=c_{b_i} y_i. Require
$$
\operatorname{ev}_{y_i}\circ R=\alpha\operatorname{ev}_{(b_i,x_i)}
\quad\text{on the entire upper coordinate algebra.}
\tag{T18.2}
$$
If two marks have the same lower point but distinct upper points, no nonzero alpha can satisfy this: evaluation characters differ over the generic field. Identical repeated marks may be collapsed. For distinct lower y_i, write q for their number on the component (q<=L). The actual necessary and sufficient coefficient conditions are
$$
r_{b,j}(y_i)=\alpha\,\mathbf1_{b=b_i}x_i^j .
\tag{T18.3}
$$
For each branch and j, form the unique polynomial of degree <q over the fraction field interpolating the unscaled right-hand data at these q points. Use any order of the points and its monic Newton basis. Then the exact scalar criterion over S is:
$$
v(\alpha)\ge
\max\left(0,\max_{b,j,l}-v(\text{Newton coefficient }l\text{ of the data})\right)
\tag{T18.4}
$$
on every marked component. Proof: any integral representative polynomial satisfying (T18.3) can be divided by the monic polynomial product_i(Y-y_i), giving integral remainder of degree <q. Uniqueness forces the required interpolant, and the monic Newton basis is an integral unimodular basis for polynomials of that degree. Conversely multiply the interpolants by alpha. Their branch sum at j=0 is the constant alpha by uniqueness, so the return satisfies R pi_Q^*=alpha id on the whole component, not only the marks. At unmarked components choose one actual upper top branch and constant r_{b,0}=alpha, other coefficients zero. This proves the exact criterion and constructs a genuine relative-linear map. It is independent of the enumeration used to compute it.

In particular for **two distinct lower values** in the same component, when g>1:
- If both upper marks are in the same branch, the least normalized scalar valuation is v(y_1-y_0)-v(x_1-x_0), or zero if negative. This follows from j=1 in T18.3, and all higher differences are divisible by x_1-x_0. If the marks are roots of the same relative degree-g monic relation the difference is nonnegative, by the factorization of x_1^g-x_0^g.
- If upper branches differ, the least valuation is v(y_1-y_0) by the j=0 indicator, and it suffices for all j. Distinct lower top components have independent returns and no additional cost. The case g=1 is the actual identity.

When M=p^n,L=p^l,g=p^t>1, normalize v(p)=1. In the same-branch case let zeta=x_1/x_0 have exact order p^a with a>t (distinct lower values), so y_1/y_0=zeta^g. Then the exact scalar depth is
$$
d_{\rm mark}=\frac{g-1}{\varphi(p^a)}<\frac1{p-1}.
\tag{T18.5}
$$
This uses the actual cyclotomic norm valuation of 1-zeta, since all coordinates are units. In the distinct-branch case if zeta_L=y_1/y_0 has order p^b, d_mark=1/phi(p^b). These are sharp **fractional** valuations on the actual marked coefficient DVR, not assertions about scalars in the original Z_p. Requiring a scalar from Z_p instead rounds up to its next integral exponent. On the actual root chart with equivariant marks and compatible graded coefficient extension the constructions are homogeneous: interpolate in Y/y_0 of grade zero, the coefficients for a branch monomial X_b^j have precisely its grade (mark evaluations have that grade), and the cyclotomic difference scalars have grade zero. In particular bottom marks require only a cyclotomic coefficient extension of grade zero, and this extension is explicitly charged below. The necessary depth bound applies after any splitting DVR realization; the formula constructs the upper on the actual coefficient algebra containing the marks, without making all other points rational.

For clarity, explicit integral two-mark formulas are available. In the same branch choose alpha=(zeta^g-1)/(zeta-1)=sum_{a'=0}^{g-1}zeta^{a'}. Use
$$
r_{b,j}(Y)=x_0^j\left[\alpha+
 \left(\sum_{a'=0}^{j-1}\zeta^{a'}\right)(Y/y_0-1)\right]
$$
on that branch, zero on others (empty sum for j=0). In the distinct-branch case put alpha=zeta_L-1 and use
$$
r_{b_0,j}=x_0^j(\zeta_L-Y/y_0),\qquad
r_{b_1,j}=x_1^j(Y/y_0-1),
$$
zero elsewhere. These use only the actual unit ratios and integral finite sums. For arbitrary nonconflicting marks the scalar L is always sufficient: use the actual interpolation polynomial
$$
e_i(Y)=L^{-1}\sum_{a'=0}^{L-1}(Y/y_i)^{a'}
$$
at each marked root. Over the generic field it is that primitive point idempotent on its component. Use r_{b,j}=L sum_{i:b_i=b} x_i^j e_i, and on one default branch add L(1-sum_i e_i) to r_{b,0}. All expressions are integral, even though the individual idempotents may not be, and agree with (T18.3).

By T18.1 the actual three input pullbacks and this output return give the tensor scalar beta=g alpha. Conversely with these fixed input pullbacks, if the relative-linear output gives beta times the actual lower tensor, surjectivity of the monomial tensor T12.5 implies R pi_Q^*=(beta/g)id, and beta/g is integral (the unit is primitive). With the specified same-scalar marked condition T18.2, T18.4 is therefore **necessary and sufficient** for the extra scalar beta/g. In particular for two compatible same-branch marks the optimal local scalar depth is v_p(g)+d_mark, much smaller than the earlier 3 v_p(g) of the different kernel-invariant category. The input marks are preserved by actual pullback evaluation, and the output marks by T18.2, not by an orbit-collapsed surrogate. These are actual individual group-scheme marks, not the two original higher syntomic marks.

This exact scalar depth amplifies linearly under m tensor copies if one requires **all Cartesian product marks** and keeps the product input pullbacks and relative-linear output. The tensor of the one-copy map attains it. For necessity in the same-branch case use on the repeated branch the relative basis monomial with exponent j=1 in every copy. A matching integral output coefficient polynomial in the m lower variables has its full alternating two-point finite difference divisible by (y_1-y_0)^m (successively apply the elementary polynomial divisibility in each variable). The prescribed data have mixed difference alpha_m (x_1-x_0)^m. Thus v(alpha_m)>=m d_mark. For distinct upper branches choose the branch tuple consisting entirely of the first marked branch and j=0 in every copy; the marked data are zero at all cube corners except one, so mixed difference is ±alpha_m, giving the asserted lower. This proof includes non-product output maps, without assuming independently optimized local retractions. For the tensor the common scalar has depth m v_p(g)+m d_mark. If marks with equal lower points and different lifts are imposed no nonzero scalar works even generically. If only a subset of Cartesian marks is prescribed, this particular sharp lower need not hold.

### T18.2. Actual simultaneous global maps and finite-real charge

Use T12.3's genuine global Kummer-unit example over a number field K containing the specified marked points (no demand for a full splitting field), and its prescribed intrinsic point-function Hilbert metric on geometric generic fibers. All local conditions above can be imposed on the same polynomial formulas globally; for general many marks the exact denominator ideals in T18.4 give the common ideal condition, with actual class costs if a minimal principal scalar is sought. The explicit two-mark scalars above are actual elements of O_K and attain the finite ideal bounds simultaneously at every prime: nonzero cyclotomic differences of p-power roots have prime support only over p, and their normalized depths are the indicated fractions. This is true over any such K by base change. The same branch ratio scalar is the quotient of two such differences, integral by its finite sum, and has exactly that ideal. No independent local choices are glued.

At each embedding, lower root values in a given component have equal modulus, and the upper roots on each fixed branch over that component also have equal modulus. Write a generic function on a degree-g fiber branch in its relative monomial coefficients. Fourier coefficient inversion over the actual geometric fiber shows that the norm of the row of R at a lower point y is
$$
\left(\frac1g\sum_{b,j}|r_{b,j}(y)|^2\,|x_b(y)|^{-2j}\right)^{1/2}.
$$
Indeed the distinct g roots differ by roots of unity, so the monomial columns are orthogonal with squared norms g|x_b(y)|^(2j); take the dual. Different lower fibers are disjoint, so the operator norm is the maximum row norm. At a marked point the row is alpha times one evaluation, of norm |sigma(alpha)|. For the same-branch affine return, the normalized coefficient is bounded by |sigma(alpha)|(1+4/|1-sigma(zeta_L)|), zeta_L=zeta^g; this follows by |zeta^j-1|<=2 and |y/y_0-1|<=2. In the distinct-branch case there are two rows of relative monomial coefficients, each bounded in the same units by 2|sigma(alpha)|/|1-sigma(zeta_L)|, giving factor 2 sqrt(2)/|1-sigma(zeta_L)|. On unmarked components use the default constant row. Thus both cases have extra factor at most 6/|1-sigma(zeta_L)| (enlarge to include all components). Its average log is <=log 6, because the normalized log norm of the nonzero cyclotomic difference is positive. For arbitrary marks the idempotent construction with scalar L has norm exactly L at every embedding with at least one mark: marked fibers give L evaluation, unmarked fibers give L times the degree-g average of one branch, of norm L/sqrt g. These are actual simultaneous maps and point metrics.

The three input dual pullback maps each have norm g as in T12.3. Thus for two marks the normalized log product norm of these actual maps is between
$$
3\log g+d_{\rm mark}\log p
\quad\text{and}\quad
3\log g+d_{\rm mark}\log p+\log6,
\tag{T18.6}
$$
where the lower bound holds for every relative-linear marked return in the fixed-input-pullback class by the required marked row, the finite ideal lower bound and the product formula. Scalar beta has exact finite normalized log norm log g+d_mark log p for the constructed maps. On m powers the finite exponent is exactly m times the one-copy exponent with all Cartesian marks, and the archimedean bounds per copy remain as above by tensoring. We do not claim a sharp archimedean optimum within the constant gap. With arbitrary marks the actual scalar beta=gL and product norm g^3 L are attained by the idempotent construction (upper, not generally finite optimal). These costs are not the true Hodge metric of T19–20.

For a concrete nonsplit example choose fixed t>=1, a>t, n>a and g=p^t,M=p^n, K=Q(sqrt(2),sqrt(3),zeta_(p^a)), U_1=(1+sqrt2)^2, U_2=(2+sqrt3)^2, U_3=U_1U_2, a_top=b_top=1, C_0=1 in T12.3. The actual two bottom marks are 1,zeta_(p^a) in the zero top component of Q_M and their lower reductions 1,zeta_(p^(a-t)); choose the compatible triple of input bottom points by placing each marked phase in the first channel, identity in the others. They satisfy the actual relation F_M and its precision quotient, and are not fake marks. K has degree <=4 phi(p^a) and contains the field generated by the marks; for odd p it cannot contain zeta_(p^n), since the cyclotomic further degree is a positive p-power and [K:Q(zeta_(p^a))] divides four. Hence the actual zero-top root group at M is nonsplit, even on this field. At the original local AT-1 root chart the same bottom marks and formulas exist over the actual finite free grade-zero cyclotomic coefficient extension of degree phi(p^a), preserving all original unit equations. We do not claim a free descent to the original local field of marks not defined there, nor that the global unit example globalizes the actual elliptic local nomes. For varying t,a or additional marks their actual fields, discriminants and ranks must be charged; here fixed p,t,a allow fixed K even as n grows. A field bound in a different regime is not inferred from (T18.6).

The marked return is linear over the lower algebra; it need not be an algebra homomorphism, and does not implement determinant norm on all units. Actual quotient root equations and their derived cotangent defect from T12/T13 are retained. The generic obstruction to preserving different lifts of the same lower point already shows that no norm or root-group identification of that kind can be inferred from a tensor equality. In particular T18 does not replace the required original W/norm paths or higher source/endpoint marks. The vertical marked paths in T17 are a different actual derived example.

## T19. Explicit entropy and field budgets for actual simultaneous Hodge routing

Use precisely CP092-R's actual evaluated Hodge multiplication over a fixed number field K of degree d, actual finite carry ideals a_t, reference monomial ratios R_t, actual shear y_sigma and reference cost C_ref of R1/R4. These maps are on the ordinary free evaluated Hodge lattices, not on the full native coherent tensor before invariants. Write V_f for the finite places with any nonzero carry, ell_v=log Nv/d, and for each route t of target degree i put
$$
a(t)=\log A_t=\sum_v\ell_v d_v(t),\quad b(t)=\log R_t,\quad w(t)=a(t)+b(t).
$$
All these quantities are nonnegative. Let R_tot be the total number of routes over all output degrees (fixed chart). Use the actual type multiplicity h_nu, allowed types U_I(X), ideal g(X), capacities B_I(X) and least threshold X_m of CP092-R R1/R4/R5. The proof of R6 is sound on its fixed-field domain: it needs both ideal membership and multiplicity capacities; independently optimal finite routes do not give a single global map. We strengthen it in two ways. The first removes the unquantified unit/class constants; the second reduces the asymptotic threshold to finite-dimensional optimizations over pure output types.

### T19.1. Explicit field and adjacency constants, no regulator needed

Let Delta=|disc K|, and define
$$
C_1=\sqrt d\,\Delta^{1/(2d)},\qquad C_2=d^{3/2}\sqrt\Delta,\qquad
E=\max_{i,t,t'\in R_i}
\left(\frac{N(\mathfrak a_t\cap\mathfrak a_{t'})}{N\mathfrak a_t}\right)^{1/d}
$$
with E>=1 (allow t=t'). These are actual field and chart constants; E is bounded by (N I_bad)^((r-1)/d) when r multiplication inputs have ceiling carries at the reduced bad ideal I_bad. In particular no growth of the field, conductor or degrees is declared free. We prove
$$
\boxed{
\log X_m-\frac{\log\Delta}{2d}\ \le\
\inf_{\mu^{\otimes m}J=1}{\cal C}_{ref}(J)\
\le\log X_m+\log(40 C_1 C_2 E)+R_{\rm tot}\log(m+1).
}
\tag{T19.1}
$$
If all local multiplication maps are integrally surjective, the integral upper in CP092-R R3 likewise holds with C_2 E times a fixed numerical factor (and the same polynomial count). The lower there remains exact. Passing to the original true Hodge metrics adds at most the actual 2km L_y error of R3/R6. T19.1 is not a uniform small-error theorem in growing degree/field; its explicit Delta dependence may be expensive.

**Elementary field rounding.** Embed a nonzero fractional ideal J in the usual Minkowski real space with each complex pair scaled by sqrt(2), so its Euclidean squared norm is the sum over all embeddings of squared absolute values and its covolume is sqrt(Delta) N J. Let A_J=(N J)^(1/d). Every nonzero x in J has |N x|>=NJ (principal ideal contained in J), so by AM-GM its Euclidean norm is >=sqrt(d) A_J. The unit ball contains the cube of side 2/sqrt d. Minkowski I gives a nonzero x in J with house <=C_1 A_J and |N x|^(1/d)<=Delta^(1/(2d)) A_J (use the closed ball at the threshold by discreteness). Minkowski II for the successive minima of that Euclidean ball gives lambda_d<=sqrt(d) sqrt(Delta) A_J using the lower bound for each of the first d-1 minima. Choose d independent ideal elements of those lengths; they need not be an integral basis of the whole ideal. Their centered parallelepiped rounds any compatible real vector to an ideal element within house <=(d/2)lambda_d<=C_2 A_J. This proves both coset rounding (subtract a nearby element of the modulus ideal) and approximation to arbitrary real vectors with the stated constants. We use only the classical two Minkowski theorems (statements checked, e.g. J. Verstraete, [Notes on geometry of numbers](https://mathweb.ucsd.edu/~jverstra/minkowski.pdf), pp.2–3, text and page images); the ideal covolume formula is the usual discriminant formula in this normalization. No unit-log covering radius or class representative norm is silently bounded.

**Necessity.** Let K_m be an integral map with mu^tensor m K_m=alpha id, alpha nonzero integral, and X its geometric-mean reference operator norm. For each column let z_nu count nonzero matching coefficients of type nu. CP092-R R7 by Holder gives z_nu <= min(h_nu,(X/(A_nu R_nu))^2) and every used type allowed at X. Thus alpha belongs to g(X). At every embedding, for each target I, Cauchy-Schwarz on the used slots gives
$$
|\sigma(\alpha)|\le \|K_m\|_{\mathrm{ref},\sigma}
                      \sum_\nu\sqrt{z_\nu}/R_\nu.
$$
Taking geometric means directly yields |N alpha|^(1/d)<=B_I(X), with **no unit balancing** (the sum on the right is fixed across embeddings). Hence R5 is satisfied at X itself: A_g(X)<=min_I B_I(X), so X_m<=X. For arbitrary rational J use a nonzero small-norm scalar alpha in its actual clearing ideal C(J), from Minkowski I above. Then K_m=alpha J is integral with X<=Delta^(1/(2d)) exp(C_ref(J)), proving the lower in T19.1.

**Sufficiency.** At X satisfying R5 choose a common nonzero alpha in g(X) of house <=C_1 A_g. Fix any target I and an allowed type of maximum capacity summand, with A=A_nu, R=R_nu, h=h_nu. Let T be the number of allowed types for I, <=(m+1)^R_tot. From R5 and the chosen largest summand,
$$
|\alpha|_\infty\le C_1 T X\sqrt h/R,\qquad
|\alpha|_\infty\le C_1 T X^2/(A R^2),\qquad AR\le X.
$$
We can distribute the bulk contribution without an inverse balanced ideal basis. Set z=|\alpha|_\infty/A, and s'=min(h,max(1,ceil z)). For l=1,...,s', round l alpha/s' to beta_l in the chosen type ideal using C_2 A, put beta_0=0. On s' distinct actual route slots take beta_l-beta_(l-1); their sum is beta=beta_s' with residual epsilon=alpha-beta of house <=C_2 A in g_I(X). At every embedding the bulk weighted column norm is <=R(|alpha|_infty/sqrt(s')+2 C_2 A sqrt(s')). Since sqrt(s')<=1+sqrt z, and the first term is at most |alpha|_infty/sqrt h + A+sqrt(A|alpha|_infty), this is bounded by
$$
(1+2C_2)R\big(A+|\alpha|_\infty/\sqrt h+\sqrt{A|\alpha|_\infty}\big)
\le 9 C_1 C_2 (T+1)X .
$$
The stated coarse constant follows by C_1,C_2,T>=1 and the two capacity bounds. All used slots are actual distinct routes; no added copies or exponentially many extra field elements.

Correct epsilon using CP092-R R2's connected graph of allowed types: moving a count toward the least-weight route of its output never raises total weight, so the graph is connected. Order with root of least R_nu and each later node adjacent to an earlier one. At backward step j choose the prescribed coset in a_j modulo a_j intersect the sum of previous ideals. The latter intersection index in a_j has norm root <=E because the sum contains the parent ideal, and adjacent route words differ by one route exchange. Round with C_2 to get coefficient weighted house <=C_2 E X. The final root coefficient has weighted house <=C_2 X+C_2 E(T-1)X (its R is least, and residual epsilon had house <=C_2 A of the bulk type). Sum bounds give correction column norm <=2 C_2 E T X. Adding to the bulk yields at most 40 C_1 C_2 E T X with the numerical slack in T19.1. All column coefficients stay in actual route ideals and sum to the same alpha. Matching columns have disjoint reference-orthogonal route supports, so the operator norm is the maximum column norm, not the sum over exponentially many targets. This constructs one global integral map K_m on the actual line bundles with mu^tensor m K_m=alpha id. For J=K_m/alpha the scalar norm and finite ideal clearing cancel by product formula as in R6. This proves the upper. When g_I=O_K at X=C_int^m, correct epsilon=1 alone using the same rounding, giving the corresponding explicit integral bound. QED.

### T19.2. A finite-dimensional variational formula for the exact rational asymptotic rate

For c>=c_0=max_i min_{t in R_i} w(t), let P_i(c) be the probability simplex on the routes of output degree i with average w<=c. For p in this simplex write bars for its averages, H(p)=-sum p_t log p_t (0 log0=0). Define
$$
\begin{aligned}
\lambda_v(c)&=\max_i\ \min_{p\in P_i(c)}\overline{d_v},\\
\Lambda(c)&=\sum_{v\in V_f}\ell_v\lambda_v(c),\\
F_i(c)&=\max_{p\in P_i(c)}
 \min\big(c+\tfrac12 H(p)-\bar b,\ 2c-\bar a-2\bar b\big).
\end{aligned}
$$
All optimizations here are on fixed finite alphabets, with compact feasible sets. Define
$$
\boxed{c_*=\inf\{c\ge c_0:\ \Lambda(c)\le\min_i F_i(c)\}.}
\tag{T19.2}
$$
This is the exact asymptotic rational **combined finite-real reference** cost per tensor copy for the actual evaluated Hodge multiplication. More precisely
$$
\log X_m=m c_*+O_{\rm chart}(\log(m+1)),\quad
\inf_J{\cal C}_{ref}(J)=m c_*+
 O\big(R_{\rm tot}\log(m+1)+O_{\rm chart}(\log(m+1))+\log(40C_1C_2E)\big)
\tag{T19.3}
$$
at fixed diagram. The constants for type rounding below depend on the actual finite route weights and number, not on an unbuilt asymptotic-spectrum axiom. Together with T19.1 this also describes the field dependence of the remaining global construction. The exact true-metric rate exists by subadditivity as in CP092-R, and differs by at most 2k_total L_y from c_*, where k_total is total symmetric degree. We do not assert equality with the reference rate at a nonorthogonal Hodge section.

Here is a proof avoiding exchange of continuum optimizations and tensor limits. For finite m put c_m=(log X_m)/m. In every repeated target i^m an allowed route type yields a distribution in P_i(c_m); hence c_m>=c_0. The v-exponent of the common ideal g(X_m), a maximum over columns of their minimum allowed v-exponents, is at least m lambda_v(c_m) by taking pure repeated target columns. Thus log A_g(X_m)>=m Lambda(c_m). For the repeated target i^m, the multiplicity of a type p is at most exp(m H(p)), so each capacity term is at most exp(m F_i(c_m)). There are at most (m+1)^R_tot terms. R5 therefore implies
$$
\Lambda(c_m)\le\min_i F_i(c_m)+R_{\rm tot}\log(m+1)/m .
$$
As c increases, Lambda is nonincreasing and each F_i rises at least by the increment (old distributions remain feasible and both arguments of the minimum increase by at least that increment). Increasing c_m by the displayed error gives a feasible c in T19.2. This proves the lower half of T19.3.

Conversely choose any c feasible in T19.2. For each output degree i and place v choose a minimizing probability vector for the v-exponent. For any target word I with m_i occurrences of i, round the m_i probabilities into integer counts summing to m_i (floor all but one, then assign residual). The errors in all log weights and ideal exponents over the fixed route alphabets are bounded independently of m. Combining these counts for all i gives an allowed type at budget exp(mc+O_chart(1)), with v-exponent <=sum_i m_i lambda_v(c)+O_chart(1)<=m lambda_v(c)+O_chart(1). Do this for each v; this is not a choice of separate return maps, only a supply of types proving that the sum of their ideals has the required valuation. The common ideal g(X) then has log norm root <=m Lambda(c)+O_chart(1).

For capacity, choose a maximizing probability vector for F_i(c) at every i. In each target I combine rounded counts from these same pure-degree vectors. The type weight is <=mc+O_chart(1). Its log multiplicity is sum_i m_i H(p_i)+O_chart(log(m+1)): the factorial bounds log n!=n log n-n+O(log(n+1)) from integral comparison and bounded count errors prove this uniformly, including zero counts. Its other log weights differ from their averages by O_chart(1). Both capacity arguments for this type, with budget exp(mc), have log at least m min_i F_i(c)-O_chart(log(m+1)), since the first and second expressions are each additive over the chosen groups of counts and each was at least F_i(c) on its optimizer. Enlarging X to exp(mc)(m+1)^C for a sufficiently large constant depending explicitly on finite count, weight and entropy-rounding errors makes every constructed type allowed and every column capacity at least A_g(X). Hence R5 holds. The feasible set in T19.2 is nonempty for large c; its left endpoint is included by compactness of the finitely many optimizing simplices along a decreasing sequence of feasible c. More explicitly take convergent subsequences for all the minima/maxima at the limiting c; nested feasibility and continuous objectives give the right-limit values equal to the extrema at c. Thus take c=c_* in this upper bound. This proves (T19.3) with the actual R6 or improved T19.1 global construction. The reduction to **pure output types** is the reason no high-dimensional limit over mixed target distributions is needed: the joint ideal maximum and capacity minimum are already tested on pure types, and the rounding construction makes their simultaneous sufficiency exact up to polynomial factors.

Example: all k_total inputs of degree one, using any allowed actual jump profile. At a bad place every route of output weight i has carry i-ceil(i theta_v); at good places zero. Denote its log ideal norm root by a_i, its ratio by R_i=sqrt(binomial(k_total,i)), and its number of routes by R_i^2. The a_i are increasing. Every route at fixed i has the same weights, so entropy max=log(R_i^2), Lambda=a_(k_total) and F_i(c)=min(c,2c-a_i-2log R_i). Hence
$$
\boxed{
c_*=\max_i\left(\frac{a_{k_{\rm total}}+a_i}{2}
                         +\frac12\log\binom{k_{\rm total}}i\right).
}
\tag{T19.4}
$$
This is a true rational simultaneous rate, not just the signed conductor determinant or the real norm of canonical polarization. Over Q there is an even sharper finite-m elementary bound. Write A_i=exp a_i actual integer carry factors and alpha=A_(k_total)^m. A target word has ideal product A_I and H_I=prod binomial(k_total,i) actual matching routes, with squared reference ratio H_I. A_I divides alpha. Distribute alpha/A_I among the H_I actual route positions in nonnegative integers differing by at most one. The squared reference column norm of the resulting integral map K_m is at most alpha^2+H_I A_I alpha, by the elementary sum-of-squares rounding formula. Thus the rational combined cost after division by alpha is <=m c_*+log(2)/2. Conversely for any rational map choose the positive integer generator alpha' of its clearing ideal. Since the pure largest-weight target requires alpha' divisible by A_(k_total)^m, and sum of squares of integers is at least their sum in absolute value, the pure weight-i column has squared norm >=(A_i binomial(k_total,i))^m alpha'. Therefore its combined cost is >=m c_*. The true Hodge norm remains charged by its actual shear. This all-one example is a direct exact asymptotic theorem on the actual arithmetic Hodge maps, and provides a useful finite-scale diagnostic of the general entropy formula. At no point do we infer an independent lower bound on critical Hodge size S or identify the specified chosen jumps with canonically forced ones.

## T20. Actual coherent specialization: exact higher-Tor convolution and its coarse defect

Here we retain the full AHE45 coherent specialization, not only its torsion-free Hodge image. This is a different native category from the evaluated free one used in T19. On a bad-place DVR A with uniformizer pi and the actual primitive quotient frame (w,f) of AHE41, the genuine conductor-pair family is
$$
\mathcal E=(\pi,T)w\oplus A[T]f.
$$
Use root order m_0>=2, R=A[z]/(z^{m_0}-pi) with grade deg z=1 mod m_0, and a chosen actual allowed jump j/m_0, 0<j<m_0, T->z^j. AHE45 proves that the derived specialization of each symmetric degree is concentrated in degree zero, with its essential torsion. We give its *algebra* and the exact derived convolution maps, rather than cancel a determinant.

Write e_0=pi w, e_1=T w in the family presentation, and after specialization set
$$
u=e_0-z^{m_0-j}e_1,\qquad v=e_1.
$$
The actual specialized symmetric algebra is
$$
\mathcal S=R[f,u,v]/(z^j u),
\qquad \deg(f)=\deg(u)=0,\quad\deg(v)=j\bmod m_0
\tag{T20.1}
$$
with the usual independent symmetric weight one for each variable. Indeed the sole degree-one relation T e_0-pi e_1 specializes to z^j u. The presentation of all symmetric degrees in AHE45 identifies this ordinary specialization with the degreewise derived specialization (injective free relation columns), so (T20.1) is the actual multiplication, not merely a module with matching dimensions. The free generic image sends u to zero and v to z^j w, so its quotient is the actual free native symmetric algebra on f,v. In symmetric weight K each monomial f^(K-i)u^s v^(i-s), 0<=s<=i<=K, is a free R line if s=0 and a copy of R/(z^j) if s>0, with grade (i-s)j. This monomial description is an explicit local splitting; no frame-independent global splitting of torsion is asserted. Counting monomials recovers AHE45's individual torsion lengths and their grade-zero carries.

**Exact derived convolution.** Take any finite collection of these actual homogeneous monomial summands from the individual coherent symmetric specializations, and tensor them derivatively over R. Let t be the number of torsion monomial factors and d_a their respective grades (including free factors in the grade list). For t=0 the result is one free line with sum grade. For t>=1, resolve the first t-1 torsion factors by their actual homogeneous free two-term resolution
$$
[R(\text{generator of grade }d_a+j)\xrightarrow{z^j}
  R(\text{generator of grade }d_a)] .
$$
Leave the last torsion factor discrete, which is valid because the others were resolved. Tensoring the resolutions with the last R/(z^j) kills every differential. Thus the entire chosen summand of the derived convolution has
$$
H^{-q}=\bigoplus_{\binom{t-1}q}
          (R/(z^j))(\text{generator of grade }\sum_a d_a+qj),
\quad 0\le q<t.
\tag{T20.2}
$$
It is zero in other degrees. The free factors just shift the grade. This computes actual derived tensor on the coherent specialization, not merely separately computed individual Tor modules; the displayed complexes give the maps below. The local graded invariants functor is exact degree projection, so each summand of (T20.2) contributes an A/pi in degree zero of the grading iff
$$
(-\sum_a d_a-qj\bmod m_0)<j.
\tag{T20.3}
$$
Otherwise it contributes zero. The representative residue is chosen in [0,m_0-1]. This is the exact cohomology length over A at each q, with full binomial multiplicities.

The natural comparison from the derived tensor over A of the individual **coarse coherent** invariants to the invariants of the native derived tensor is induced by the actual homogeneous maps R tensor_A (M_a)_0 -> M_a, using flat base change and exact degree projection. Put r_a=(-d_a mod m_0). For each free factor the coarse generator maps to z^{r_a} times its monomial. For each torsion factor with r_a>=j there is no coarse invariant summand (source zero); with r_a<j its coarse summand is A/pi, and the pullback map R/pi -> R/(z^j) sends generator to z^{r_a} times the monomial. On the two-term resolutions the degree-minus-one coefficient is z^{r_a+m_0-j}, since pi z^{r_a}=z^j z^{r_a+m_0-j}. These are actual homogeneous chain maps; no scalar division in the torsion module.

If all torsion factors have coarse invariants, resolve the first t-1 coarse torsion factors, leaving the last discrete, and use the above comparison maps on exactly the corresponding resolutions. After tensoring the last modules both differentials vanish. Hence in each degree -q on every one of the binom(t-1,q) summands the actual cohomology map from its A/pi to the native invariant summand is multiplication by
$$
z^{\,\sum_a r_a+q(m_0-j)}
\quad\text{in }R/(z^j)
\tag{T20.4}
$$
relative to the indicated monomial generator. It is an isomorphism onto the length-one native invariant precisely when the exponent is <j, and is zero otherwise. The exponent has the required complementary grade modulo m_0; when it is <j it is exactly the unique invariant residue. If any torsion factor has no coarse invariant, its corresponding coarse summand is absent, even when (T20.3) gives surviving native cohomology. For the all-free case the same calculation recovers CP086-G's ordinary floor carry. This proves the exact derived comparison, including kernels/cokernels and their graded multiplicities, on the full coherent specialization by summing over the actual monomial tuples.

**Wild and growing-rank consequence.** At the allowed half jump m_0=2,j=1 take the actual torsion monomial u of symmetric degree one on every one of t independent coherent input sites. Its grade is zero and its coarse invariant is A/pi. Formula T20.2–3 gives native coarse H^{-q} of length binom(t-1,q) for q even and zero for q odd. The derived tensor of the individual coarse invariants has binom(t-1,q) copies in every q. Formula T20.4 is zero for every q>=1, and identity for q=0. Thus the native coherent convolution has genuine arbitrarily high even Tor as t grows, **not recovered by the actual coarse tensor comparison**, even though each individual specialized symmetric degree has no negative cohomology. No bounded-amplitude replacement uniform in the number of sites that preserves this full convolution can have these cohomology groups. This does not assert that any fixed finite tensor is nonperfect, nor that the actual original supported overlap is this coherent Hodge deformation. Refinement of root order by a factor multiplies all the relevant exponents and grades, and preserves the membership conditions and normalized depths; no change of the genuine jump or free metric is implied.

### Actual coherent multiplication and the true free cost

On the full native chart the actual coherent multiplication from the derived tensor of symmetric degrees to their sum has a local degree-zero derived section. To see it, for each target monomial in (T20.1) distribute its exponents of f,u,v among the input degrees (any fixed monomial allocation). A free target monomial uses only free source monomials and has the usual primitive routing section. A torsion target uses t>=1 torsion factors and the matching route is the derived tensor of their shifted R/(z^j) modules. The product map is the canonical multiplication of these coefficient modules (with the monomial identifications); it is determined on H^0 since target is discrete and source is connective. It has a section by inserting the unit R->R/(z^j) in all but one torsion factor, in the derived category, with the matching grade shifts and free generators. Its product is the target identity. Different target monomials have disjoint matching route summands. Summing supplies the claimed local section on the coherent degree, retaining the full source higher Tor rather than asserting it vanishes. Taking degree zero of this full native convolution preserves that section. It need not be a global frame-independent or originally marked section.

On the other hand, for the tensor of the **individually evaluated coarse coherent** degrees, any scalar right inverse in the derived category induces one on H^0 and then on the torsion-free quotients. The latter are exactly the actual evaluated free multiplication diagram of AHE54/CP092-R: tensor of the individual free quotients is the free quotient of their ordinary tensor (locally split over the DVR; canonically after killing torsion), and the coherent multiplication descends to it. Its generic map uses the original true Hodge metric. Thus the free comparison retains all its finite and real lower costs from T19/T15 even if the source is enlarged to this coherent evaluated category; torsion determinant cancellation (AHE45.4) cannot give a cheaper free right inverse. The full **native** convolution before invariants has its different local integral section, with the exact graded higher-Tor discrepancy of T20.2–4. This distinction is intrinsic to the actual conductor-pair specialization, not an arbitrary correction of a signed degree. No canonical root jump or original marked support has been recovered from it.

## Verification, refresh and boundaries

[Exact ECMAScript checker](../computations/CP-T04/check.js), executed in isolated ECMAScript; reproduce with node computations/CP-T04/check.js. [Output](../computations/CP-T04/output.json). Counts: 259 low-contact relative cone depth/splitting identities, 2562 independent rank-two minor ideal membership/order tests (including actual absolute-loss/relative-survival comparison), 427 true coefficient depth tests, 812 multi-arm divisor checks, 37975 two-complex chain-map arithmetic checks; 65 exact cyclotomic polynomial marked interpolation identities, 60 mixed finite-difference product tests and 10 fractional depth checks; 205632 actual homogeneous Tor block invariant counts, 50749 coarse chain-map/image arithmetic tests, 209 half-jump growth cases; 31888 exact integer balanced Hodge columns, 160 all-one rate cases, 7872 bounded type rounding checks. These are exact finite arithmetic diagnostics for the displayed general proofs; the higher-weight syntomic spectra, marked Galois fields, Hodge periods and original supported arithmetic degree were not newly computed. The minor tests independently use the boundary column and the two modulus columns, not just the split coordinate formula. No Lean certificate or independent review of the new theorems.

Initial A56 17c2a51c01fa3f2ab8bf9f4400c3acf698f95136 (actual higher arithmetic nonabelian obstruction and unresolved direct pairing; not factored through T18), C46 f0fb16812127062be6dc3da25ae22654be44e1cb, E34 c7d3def6f72ad8063e55ad51dcda2bdc1304550f, H13 daba25ea55c9b3ddc53587cd8bd8f6e0e92a3e4a; S-Struct 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8, S-Dyn e0a9b916c838b321e10769211b99b2e700853399, S12 developing 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2. Refresh C47 b9505383371326e6b693a1ace4cce00bb7022a52 read, AP215–217: smaller-coefficient absolute ordinary detector, supported vertical class on actual base-changed high ambient, excluded ordinary high residue realization. Credit its actual ambient/line-trivialization construction and keep that obstruction. T17 is the independent full precision-relative **true coefficient** detector and its supported extension, not a claim that C47's ordinary trace identity can be inverted. C46 primary and partial traces remain distinct. E34/CP092-M absolute higher-weight Bockstein unresolved; T17 excludes all relative Bocksteins for the specified canonical precision path, not all absolute ones. H13's corrected Q3 threshold and field costs retained; T19 is a different actual comparison. Other specialist proof chains not independently re-certified.

**Final publication refresh (main unchanged):** A57 5dc49f8422cf16e1e2d95eb8a6581612a8528fb9 and E35 743feea3c34eb55eec91d5b2c67ae2a927c366fc, both checkpoints read. A57 proves actual finite fine obstruction vanishing and existence of a higher global lift, with an explicit first binary higher coordinate (A288–290); the remaining arithmetic coordinates/direct compact-support pairing and numeric readout are not computed. No inference to T18's marked linear return. E35 RA223–225 proves the integral cross-symbol has order five at v=1,2 and vanishes at v=5; the entire smaller first-bottom absolute cup has an integral lift and the larger absolute cup question is exactly a torsion-saturation question in its split diagonal integral group. Its all-class W-deck defect test strengthens the earlier product-subgroup exclusion. These results do not give the prescribed strict-precision/inverse-W total-fiber lift. T17 proves the specified finite relative class survives the larger inclusion and consequently any absolute cancellation must leave a target correction; this does not assert absolute nonvanishing, existence of a compatible integral relative lift, or a solution of E35's saturation/descent test. C47 and H13 unchanged. A57/E35 arguments are not independently recertified here, and are not premises of T17–20.

Primary comparison inputs: Bhatt–Lurie, [Absolute Prismatic Cohomology](https://arxiv.org/html/2201.06120v1), weight-one Theorems 7.5.6, 7.6.2, Construction 5.5.3, Remarks 5.5.7/8.4.16 and Variant 8.4.17, as verified and used in CP091-M/E34/C47 at their stated scopes. The new detector uses explicit actual cotangent complexes and ordinary projective-line Cech Hodge integration, not an external animated syntomic PBF extension. Classical geometry of numbers reference and cotangent presentation source checked as noted in T19.1/T17.1. No general external tensor comparison result imported.

Applicable atlas: AT-1 actual low inverse-factor chart and actual AT-1 three-channel relation on its finite group coefficients; AT-2 genuine wild cotangent/precision-relative path and coherent Hodge torsion; AT-5 wrong target, wrong norm, incompatible chosen individual marks and forgetting the relative path; AT-6 original full high support, actual inverse W path, true coefficient and genuine comparison cones, simultaneous finite-real scalar and actual Hodge costs. High residue obstruction AP217, high Cartier conormal AP214, inverse/wrapped costs and both original W paths remain binding. The actual original two independent source/endpoint/Frobenius maps and homotopies, descent to B, nonzero fully integrated higher marked comparison and independent degree still missing. No parent gate promotion or qualifying major completed breakthrough.

Next decisive objectives within the T charter:
1. F0.7b-M / derived F0.7a-R: use T17's genuine nonzero true-coefficient vertical supported square with C/E/D; determine whether the original two source/endpoint marked maps can be constructed on it without the excluded ordinary residue realization. If absolute true class vanishes, test the actual target higher-weight correction T17.5 with its W compatibility. Do not retry a Bockstein inside the already obstructed canonical precision fiber or infer absolute injectivity.
2. Nonsplit marked geometry: extend T18 from actual evaluation marks to genuine higher relation and norm-path marks, retaining actual field/grade and all cotangent costs; investigate the complete multiple-mark scalar/norm tradeoff. An evaluation-compatible linear return is not the norm or an algebra section.
3. Adelic F0.7b: use the explicit field costs and entropy formula T19 with genuine independently justified arithmetic coefficients and T20's actual derived coarse/native defect. Seek uniform useful geometry-dependent bounds in the true Hodge metric, not a forced arbitrary jump or a determinant cancellation. Develop coherent comparison with torsion and marked maps globally; the current local derived splitting is not such a global marked section.
4. G-Amp/F0.5c: combine a genuine surviving supported operation and the independent primary trace with an independent arithmetic lower norm/degree on that same object. T17's true-coefficient relative nonvanishing and T19's true-metric comparison do not yet supply that global degree theorem. Continue broad constructive theory independently of the remaining original weight-four gate.


## Integration audit for PR #40

Credit: the CP-T research contribution and the earlier named sources; reviewed at [the exact PR head](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/13f0107c7867357e07616d4e23a65e3d368a3204). The exact JavaScript diagnostics independently replayed and reproduced the committed JSON. The Tor/length counts are arithmetic checks on indices and exponents; they are not a computation of the full coherent chain maps or an independent formal proof. The native and coarse evaluated diagrams, and the scoped ATG/ACH interface, remain distinct.
