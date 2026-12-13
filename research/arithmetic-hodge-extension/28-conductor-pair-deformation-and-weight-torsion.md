# AHE45 — The conductor-pair deformation: exact torsion, weight ambiguity and the actual jet chart

CP-H10 / H-008 / F0.7b / BN-07. Main CP-087 at e05592a7a6fb3b4920572abd3effc5baac9a22b9, in particular its H09 weight clarification, CP086-G and CP087-P/O at their proved scopes. H input AHE1–2 (accepted rational semistable domain), AHE6/30/34–35, AHE12, AHE17/29 and AHE41–44. New elementary statements proved here; independent review pending. No target arithmetic inequality, conditional Vojta or external tensor comparison used.

## 1. A canonical coherent deformation of the actual pair

Let E/K be semistable on the Hodge-lattice hypotheses of AHE41. Write L for its dualizing de Rham lattice, U for its actual truncated ordinary sublattice, W for the minimal Hodge line, B for the common Hodge quotient, and I for the reduced multiplicative conductor ideal. Thus U intersects W in IW, both quotients are B, and L/U=W/IW. At a bad-place DVR A with uniformizer pi choose a local primitive lift f of b in B; then L=A w+A f and U=A pi w+A f. A change of local admissible lift changes f by a multiple of pi w.

There is a canonical A[T]-module, functorial in the actual inclusion U⊂L:
\[
 {\cal E}=U[T]+T L[T]\ \subset L[T].
\]
Globally the same definition is made over O_K[T], and good places have the constant module L[T]. Equivalently it is the kernel of L[T]→(L/U)[T]/(T). We use the word deformation only for this explicitly specified coherent family, not a claim that it is flat as a module over A[T]. Locally
\[
 {\cal E}=(\pi,T)w\oplus A[T]f.
\]
It is constant L away from T=0. At T=0 its torsion-free quotient is U and its kernel over U is canonically L/U, via T times a class of L. In particular even this specialization must distinguish the coherent module from its image lattice.

The ordinary symmetric algebra of this actual module embeds into Sym(L)[T]. In degree k it has the local direct sum
\[
 \operatorname{Sym}^k{\cal E}=\bigoplus_{i=0}^k(\pi,T)^i w^i f^{k-i}.
 \tag{45.1}
\]
Indeed the module (pi,T) has presentation with generators pi,T and relation T e_0-pi e_1. The i-th symmetric degree has generators E_l=pi^(i-l)T^l (0≤l≤i), relations T E_l-pi E_(l+1), 0≤l<i. They generate all relations on those monomials: in a relation first reduce modulo pi to see that the last coefficient is divisible by pi, eliminate it using the last adjacent relation, then cancel pi and induct. The relation columns are independent by their triangular first i rows. Thus the ideal is of linear type here, with exactly the displayed length-one free presentation in each degree. This argument also verifies (45.1) after local frame changes. We make no assertion that arbitrary ordinary tensor products of nonfree ideal modules embed in their ambient tensor powers, or that passing to torsion-free images is a strong derived tensor functor.

## 2. Every root jump occurs, with indispensable torsion

Fix m≥2 and 0≤j≤m and the genuine root chart R_m=A[z]/(z^m-pi). Give z degree one mod m, and T degree j. Specialize T→z^j, retaining the group-scheme grading (including wild m). In the i-th summand of (45.1) the relation columns become
\[
 z^j(E_l-z^{m-j}E_{l+1}).
\]
They remain injective as a map between free modules because R_m is a DVR. Hence derived specialization of the displayed symmetric degree is concentrated in degree zero, but **not necessarily free**. Set U_l=E_l-z^(m-j)E_(l+1), l<i. Together with E_i these form a homogeneous triangular basis of determinant 1 before imposing relations. We obtain the exact local decomposition
\[
 \big(\operatorname{Sym}^k{\cal E}\big)\otimes^{\mathbf L}_{A[T]} R_m
 \simeq \bigoplus_{i=0}^k
 \left(R_m E_i\ \oplus\ \bigoplus_{l=0}^{i-1}(R_m/z^jR_m)U_l\right)
 \tag{45.2}
\]
as graded modules in degree zero; the summands in a local primitive frame have degrees i j and l j respectively. The free image in Sym^k L⊗R_m is z^(ij)w^i f^(k-i), and all U_l map to zero. This is exactly the free native symmetric power with jump theta=j/m from Main's CP-087 clarification (for 0<j<m), not a new preferred root weight. Formula (45.2) computes the canonical torsion kernel; the choice of its displayed splitting is local. At j=0 all torsion disappears and the image is L's symmetric power. At j=m the torsion-free coarse image is Sym^k U, not Sym^k of an arbitrary intermediate jump.

For l<i the degree-zero part of the torsion block consists of monomials z^a U_l with 0≤a<j and a+l j=0 mod m. Put r_l=(-l j mod m) in [0,m-1]. Its A-length is 1 iff r_l<j, otherwise 0; this statement also includes j=0,m. But
\[
 {\boldsymbol 1}_{r_l<j}
 =\lceil(l+1)j/m\rceil-\lceil l j/m\rceil.
\]
Hence the total degree-zero torsion length in summand i is ceil(i theta). The corresponding free image has precisely that index in the ordinary ambient lattice. Before taking invariants its total z-length is i j, also exactly the free image index in the ambient root lattice. These are exact lengths, not an estimate obtained from signed determinant alone. The inclusion of the free image, and its finite conductor cost, still matter for actual sections.

There are genuine transitions between these specializations at fixed m. For j<J≤m send the generator from U to itself and the generator T l of the deformation (l in L) at parameter J to z^(J-j) times the generator T l at parameter j. This respects the defining relation z^J u=T u, is graded, and induces the symmetric-degree map
\[
 E_l^{(J)}\mapsto z^{l(J-j)}E_l^{(j)},\qquad
 U_l^{(J)}\mapsto z^{l(J-j)}U_l^{(j)}.
 \tag{45.3}
\]
These formulas commute with the adjacent relation presentations; they compose and are independent of the chosen primitive frame. On free images the map is inclusion. On the first torsion block l=0 it is the nonzero reduction R_m/(z^J)→R_m/(z^j) if j>0. In particular this degree-zero class survives. Under a root refinement m→hm, j→hj, the construction is flat pullback of these presentations, keeping the normalized lengths and fractional jump. It is not a transition of the monic overlap orders of CP087-O; no claim about their essential Ext class is made from (45.3).

## 3. Exact determinant correction with the true metric

Let h=h_F and nbar the normalized log norm of the reduced conductor, as in AHE41. At each bad v choose a rational jump theta_v=j_v/m_v; write c_{i,v}=ceil(i theta_v). Glue the torsion-free degree-zero images with common generic Sym^k V, actual Hermitian symmetric quotient metric, and the local coherent specializations with their torsion. This is ordinary adelic lattice/coherent-module gluing on the stated finite local data. Equivalently work locally on the chosen root charts. The torsion has no archimedean norm; its determinant contribution is its positive length times log Nv, normalized by field degree. From (45.2),
\[
 \begin{split}
 \widehat{\deg}(\text{free coarse image})&=\widehat{\deg}\operatorname{Sym}^k L
 -[K:\mathbf Q]^{-1}\sum_{v\ {\rm bad}}\sum_i c_{i,v}\log Nv,\\
 \widehat{\deg}(\text{full coarse specialization})&=\widehat{\deg}\operatorname{Sym}^k L.
 \end{split}
 \tag{45.4}
\]
The right side is the actual AHE41 binomial metric expression, not a newly chosen metric. For native corrected root degree the free contribution is instead reduced by sum_i i theta_v, exactly as CP-087; the torsion determinant contribution on the root chart is its z-length divided by m_v times log Nv, i.e. sum_i i theta_v. One can verify the latter also by the graded length-one resolutions of R_m/(z^j) in (45.2) and the root determinant formula of CP086-G. Thus the full corrected degree has exactly the same weight-independent cancellation. The equality is about the full coherent specialization with its torsion; it gives no inequality for the actual torsion-free lattice on which splitting size is measured. In particular varying the jump in the free category to change determinant degree and then claiming that the discarded correction has zero cost is invalid.

## 4. Actual differential and phase tests

The preceding construction has a geometric calibration on AHE12's genuine arithmetic Atiyah chart. Restrict to an odd multiplicative place of the high-dyadic rational Frey model, where the residual cusp contact after the prescribed blowups is one. Locally let y be the reduced cusp coordinate (so y(P')=pi times a unit). Write J_log and J_ord for the logarithmic and ordinary relative first-jet extensions of the actual squared-Hodge line after the common line twist that gives quotient O. Their left lines are the log cotangent and y times it, respectively. In a local ordinary jet splitting, with log cotangent generator l and a quotient lift f, the actual coherent subsheaf
\[
 {\cal J}_{\rm ord}+\pi{\cal J}_{\log}\subset{\cal J}_{\log}
\]
is (pi,y)l plus the free quotient lift. Its pullback at the arithmetic point has the torsion-free image of the actual ordinary jet, and the length-one torsion calculation just proved. In AHE12's identification of the evaluated jet torsor with the actual Hodge torsor this corresponds to the normalized pair Hom(B,U)⊂Hom(B,L). This is a calculation on the actual reduced geometric chart, not a universal integral Gauss–Manin formula on arbitrary wild charts.

If a proposed fractional weight is obtained by identifying the **same** reduced cusp parameter with z^j times a unit on a root chart with z^m=pi, the section contact forces j=m, not an interior fractional weight. Indeed its valuation is one and v(z)=1/m. Thus this obvious identification cannot canonically produce the order-two jump. At two the actual retained raw depths 2 or 3 of AHE12 and the raw-to-minimal Hodge correction must still be paid; we do not apply the odd-prime contact formula to that chart. At low dyadic primes of AHE34 there is good reduction after the actual charged stable change.

A complementary evaluated differential test is available on AHE17/AKS37's pure Tate chart, at p>=5, with actual lattice (pi w,beta), and the two independent relative operations of AHE29. The log smoothing matrix N sends w to beta and beta to zero (the coefficient of dlog q); at fixed moduli the reduced splitting-torsor tangent sends beta to pi times a unit times w and w to zero (the unit from -1/(12 c4), in the indicated local frame). On the homogeneous native basis (z^j w,beta) these two off-diagonal entries have root valuations j and m-j, respectively, in z-units. They preserve the genuine grading for every j. Their compositions are pi times the indicated two coordinate projections, up to the actual unit. The normalized root valuations add to one; in particular at least one is ≥1/2. Neither the actual relative differential nor the splitting-torsor action supplies an equality of these two valuations. Equal valuations would select theta=1/2, but imposing that equality is an additional condition, not a consequence of this geometry. The calculation uses the actual pure relative directions; it does not identify their actions with the original two Frobenius endpoint arrows or the supported cup homotopies.

For p-primary root order m, the extra character of the chosen Hodge line is itself detected by CP087-P: the map mu_m→mu_m with character j has conormal coefficient j modulo m on the identity cotangent. Distinct choices at a common root level are distinguished. This detects the **additional chosen action**; there is no constructed map from the original marked higher phase to that character. In particular the pure pair and the ordinary arrows preserving U,L do not determine the character. The deformation and exact corrections provide a weight-independent alternative to optimizing the free determinant, not a full canonicity theorem for an absolute arithmetic base.

## Scope

All formulas are elementary on the actual AHE41 pair, with the specified geometric test on AHE12. No comparison to an external arithmetic-tensor theory is asserted. CP087-P/O remain their actual distinct phase/monic-derived constructions: the deformation does not compute the original essential Ext witness or any higher marked nullhomotopies. AHE45 resolves the determinant ambiguity only for this explicitly constructed full coherent specialization, not for every possible realization. It does not supply independent uniform lower Hodge size. See AHE46–47 for actual weight-independent comparisons and their limitations. Exact tests in computations/CP-H10/check.py.
