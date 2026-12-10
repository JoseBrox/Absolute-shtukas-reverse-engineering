# CP069 — Reduced-support Milnor–Wood as a geometric benchmark (MW1–3)

This note selectively integrates the mathematical applications K6 and K7 of [Jonathan McCaffrey's PR #16](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/16), reviewed head [c06a6fd](https://github.com/mccaffrey-jonathan/Absolute-shtukas-reverse-engineering/tree/c06a6fd3198c96478decf0125c7729a87947c9e2). Closed administratively, not merged. The application to section bounds is credited to McCaffrey, not the underlying classical Milnor–Wood theory. The independent covering argument, stable multi-marked extension and arithmetic circle obstruction were supplied by Support and audited by Main; the collision extension below is a further Main deduction. No priority claim in the geometric literature.

## MW1. A reduced singular-support bound

Let X→B be a generically smooth stable n-pointed complex curve family, n≥1, with disjoint sections in the smooth locus, 2g−2+n>0, B a smooth projective connected complex curve of genus q. Let S be the singular support of cardinal s. Allow semistable resolutions of stable local nodal equations xy=t^e. For each marked section σ_i, when 2q−2+s>0,

\[
 |\sigma_i^2|=|\deg\psi_i|\le 2q-2+s .
\]

Proof: remove disks around the n sections in the smooth fibres, and fix normal framings over disks of the base. The section normal Euler class gives the mapping-class framing relation

\[
 \prod_i t_{\delta_i}^{m_i}
 =\prod_{j=1}^s d_j\prod_{l=1}^q[a_l,b_l],
 \qquad |m_i|=|\sigma_i^2|.
\]

Here d_j are local multitwists. This is the section/framing relation in the Lefschetz fibration argument (see Baykur–Korkmaz–Monden [arXiv:1110.1224](https://arxiv.org/abs/1110.1224) and the pinned PR discussion). For stable families all vanishing loops are essential and nonperipheral on the punctured fibre. A peripheral loop would cut off a disk containing at most one mark, an unstable tail. Parallel twists from xy=t^e and resolution of the A_(e−1) chain merely increase the local twist exponent. Simultaneous nodes give commuting twists.

Use the homogeneous fractional Dehn twist coefficient at the distinguished boundary δ_i, normalized to τ_i(t_δi)=1. Its defect is at most 1; τ_i on other boundary twists and on disjoint interior twists is zero. These are the boundary action and translation number results of Ito–Kawamuro, [arXiv:1208.1559](https://arxiv.org/abs/1208.1559), §4.3 Theorem 4.16 and Corollary 4.17 (checked in the PDF). Additivity of a homogeneous quasimorphism on commuting elements follows by applying its bounded defect to powers and dividing by the power. Thus τ_i(d_j)=0 regardless of contact multiplicities. Conjugation invariance and antisymmetry give |τ_i([a,b])|≤1. Applying the defect to the displayed relation yields |m_i|≤2q+s−1.

Pass to a connected degree-two unramified cover of the surface with the s framing disks removed (of B itself if s=0). Such a cover exists when 2q−2+s>0. The relative Euler number doubles; lifted boundary twists are conjugate to powers of the old multitwists and still have zero translation. For the new q',s', 2q'−2+s'=2(2q−2+s). Hence 2|m_i|≤2(2q−2+s)+1. Integrality removes the last 1. This gives an independent route to K7 without identifying different versions of relative bounded Euler theory.

The same proof gives |m_i|≤max(0,2q−2+s) on nonhyperbolic bases: for q=0,s=0,1 use the relation directly; for the annulus and closed torus take covers of arbitrarily large degree, each with Euler characteristic zero. In the annulus case boundary twists remain powers of the given local multitwists. For closed smooth families of fibre genus at least two, a nonidentity orientation-preserving periodic automorphism of order r fixing the distinguished point and centralized by pointed monodromy yields the improved K6 bound |m|≤(2q−2)/r for q≥1: its lift fixing the marked universal-cover point is a finite-order hyperbolic rotation. It acts freely on the circle at infinity. Quotienting the circle bundle multiplies its Euler class by r; apply Wood's inequality to the quotient. Identity automorphisms, inessential cycles created by arbitrary blowups at the section, and unstable peripheral degenerations cannot be used in these bounds.

For fixed-point sections of a family the above is a bound on the actual geometric cotangent line. It is not a degree calculation for any arithmetic coefficient. We do not promote the PR's separate strict-versus-weak Szpiro bound or asserted sharpness construction beyond its verified hypotheses.

## MW2. Log multisections, including collisions

Start with the same stable family and a horizontal integral curve D distinct from all marked sections. Let B' be its normalization, e=deg(B'→B), and q'=g(B'). Form the pullback family and resolve local singularities xy=u^r minimally. Relative dualizing formation commutes with the flat base change and the A_(r−1) resolution is crepant. The tautological section lifts by properness and meets the smooth locus of the resolved fibration: its derivative composed with the fibration derivative is the identity. Its relative cotangent degree before resolving marking collisions is ω_(X/B)·D.

Separate this new section from each old section by successive blowups of intersection points. If two sections have intersection multiplicity m over a base point, m ordinary blowups separate them. At each blowup the relative canonical divisor increases by the exceptional divisor, whose intersection with the new section is 1. No new base point is introduced in the singular support beyond the collision point. The resulting inserted tails containing both marks and intermediate bridges have essential, nonperipheral vanishing loops on the (n+1)-punctured fibre. Thus the proof of MW1 applies to the resulting semistable family, or to its stabilization (contracting unmarked two-node bridges changes no section cotangent degree). Let S' be the reduced union of the inverse image of S and all collision points on B'. Then

\[
 (\omega_{X/B}+\sum_i\sigma_i)\cdot D
 \le \max(0,2q'-2+|S'|).
\]

All intersection multiplicities are retained on the left. Only the distinct collision/singular points are counted on the right. With no marks on the original genus ≥2 family this recovers the unmarked multisection argument of Support, with |S'|≤es. In particular for positive Euler defect, the actual line Ω^1_(B')(log S')⊗ψ_new^(-1) has independently nonnegative geometric degree. This gives a precise function-field benchmark for the arithmetic rank-one cotangent target; it neither provides the real metric nor transfers the non-strict supported mixed-characteristic coefficient.

## MW3. No ordinary Weil-group replacement

A compact subgroup of Homeo^+(S^1) preserves the nonatomic full-support probability measure obtained by averaging Lebesgue measure. Its distribution-function conjugacy makes the image rotations. A continuous image of a profinite group is compact profinite, so this rotation subgroup is finite cyclic. Its real Euler class is zero (integral torsion may remain). For a continuous action of a local Weil group, the finite cyclic inertia image is normal. Rotation-number invariance under orientation-preserving conjugacy forces the entire image to centralize it. The quotient is generated by Frobenius, hence the image is abelian.

More generally a continuous homogeneous real quasimorphism on a compact-by-abelian group is a homomorphism. It vanishes on the compact normal subgroup K by boundedness and homogeneity; for k∈K, (gk)^n=g^n k_n with k_n∈K. Dividing the bounded-defect identity by n proves constancy on cosets. The descended quasimorphism is additive since the quotient is abelian. This applies to local Weil groups, and to their finite-adelic restricted product with compact inertia product and abelian quotient. Consequently an ordinary continuous Weil-group translation-number construction cannot furnish the nontrivial bounded obstruction of MW1. This does not exclude noncompact enriched groupoids with genuinely relative arithmetic structure.

## Verdict

K6 and K7 and the stable extensions are substantial to outstanding as function-field benchmarks, not a foundational arithmetic breakthrough. The archive namespace clues are useful calibration only; the slopes and the classical theorems do not originate in the PR. The new geometric nonnegative line and zero-peripheral-charge mechanism clarify the required arithmetic construction. FL19's genuine local/global complex must retain its primitive residual, both marks, both Frobenius endpoints, and actual metric. Neither replacing monodromy by a circle action nor assigning this geometric degree to its arithmetic determinant without a comparison works. Independent expert review and novelty search remain appropriate.
