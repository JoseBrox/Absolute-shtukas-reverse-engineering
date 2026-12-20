# Exact section-marking compatibility for the actual p=3 two-isogeny tuple

**Result.** On the fixed mixed-target triple at $3$, the simultaneous cokernel is flat exactly when the section comparison preserves inversion. A first nonzero change from odd to even of valuation $m$ creates a local $R/(w^m)$ summand, first detectable modulo $w^{m+1}$. On the specified framed models, the divided differentials select inverse section comparisons; this uses data that need not be recoverable from truncated differentials.

Fix the integral triple on E:y²=x³−x over R=Z₃[w], w⁴+6w²−3=0, with quotient by H, q:E→E′, and the actual v=[−1]q̂:E′→E. Both vq and qv are [−3], on their respective curves. Write L=O_E(4[O]), L′=O_E′(4[O′]), V=H⁰(L), V′=H⁰(L′). Residue identification is the actual relative Frobenius target identification, not a chosen similarity of projective rows. See the [mixed-target triple](elliptic-three-mixed-target-triple.md) for the integral evaluator and local notation.

## 1. Three notions of compatibility

**Degree-one section markings.** A marked forward linear map β:V→V′ carries the specified residue identity and matches each projective evaluation line of a two-torsion section T′=q(T) to that for T on the dual (the direction is β∨). They are actual named finite étale two-torsion schemes. The four evaluation lines form a projective frame in the even dual hyperplanes U and U′. Any three form a free basis there after choices of line representatives, and the unique dependence on the four has unit coefficients. Thus there is a *unique even projectivity* P(U′)→P(U) transporting the q-induced bijection; it is intrinsically indexed by the torsion scheme, no ordering needed. Every construction here commutes with base change: direct summands, unit relations, and the matching equations survive.

Use the involution [-1] to split parity canonically, since 2 is a unit. Relative to even plus odd on the dual, every projective matched lift is represented by

    β∨ = [ A b ; 0 c ],

where A represents the canonical even projectivity, b lies in the even output module and is zero modulo w, and c is an odd-line isomorphism with the specified reduction. After fixing A as one linear representative this is uniquely parameterized by b∈(wR)^3 and a unit relative odd scaling in 1+wR. There is also one common scalar if literal linear maps rather than projectivities are required. The actual return correspondence on two-torsion lines is inverse since vq=[−3] acts as the identity on E[2]. But this only proves the return even block is inverse projectively. If γ:V′→V has dual block [B d;0 e], the true marking cocycle (γβ projectively identity) is exactly

    A B = λ I,   c e = λ,   A d+b e = 0

for one common unit λ. Literal equality sets λ=1. Hence the return must be the full inverse, not just match the four lines. None of these degree-one marks is a graded ring isomorphism intertwining the curves: that would give a generic geometric isomorphism E≅E′ via Proj, whereas a degree-three self-isogeny of the Gaussian-CM characteristic-zero E cannot exist. The separate p=5 CM benchmark is actually on one curve; there the identity is the natural degree-one comparison and the auxiliary foreign curve β is not needed.

**Actual pullback line frames.** These act between degrees 1 and 3, not on the degree-one β target. Put D_q=wx−1, and D_v=w′X−1 with w′=−w³/(4+w²). To see w′ use any actual nonzero 3-torsion point with x=−1/w; it is not in H. In the normalized Vélu intermediate model its x-coordinate is −3/w, giving X=−(4+w²)/w³ in the accepted good target. Thus its q-image generates the two nonzero geometric points of ker(v). This gives div(D_q)=ker(q)−3[O], div(D_v)=ker(v)−3[O′], with no vertical part because both have residue −1 at the generic point of the respective special component. Put u=3/(w w′)=−(4+w²)(13+2w²)∈R×. In the actual normalized models, the invariant differential pullbacks have coefficients dq=−w and dv=3/w: this follows from X=(x_V−ρ)/w², Y=−y_V/w³, the normalized Vélu equality of invariant differentials, and dv·dq=−3. Let ψ₃,ψ′₃ be the two division polynomials of degree four normalized by leading coefficient 3. Divisors of the two composites and the leading Laurent coefficients at O,O′ give exact rational-function identities

    ψ₃ = D_q³ · (u D_v)∘q,
    ψ′₃ = (u D_v)³ · D_q∘v.

Indeed the left-to-right leading coefficient ratios before including u are 3/(w w′) and 3(dv)²/(w(w′)³)=u³. Equality of divisors fixes each identity up to that constant. The forward and backward graded multiplication frames D_q^(4n),(u D_v)^(4n) therefore satisfy both exact [−3] cocycles. The first is also replayed symbolically in the actual quartic integral coefficient ring. These maps and identities commute with base change as frame maps of actual line bundles; identities need not be re-established by dividing a potentially nilpotent base parameter. If the two already-normalized [−3] framings are held fixed and the two 4O frames are rescaled by a_q,a_v, both composite equalities hold exactly iff a_q³ a_v=a_v³ a_q=1. Equivalently a_v=a_q⁻³, a_q⁸=1. R has only ±1 eighth roots, and with fixed residual trivialization only 1 remains. In an arbitrary base change the residual root choice is the finite étale μ₈ condition, not an arbitrary scalar choice.

**A canonical marking on the specified framed tuple.** Parity and the unique even projectivity leave one relative projective odd unit unspecified. The exact given uniformizer w and oriented good models provide canonical unit tangent transports

    T_q=(dq)_O/(−w):T_O E → T_O′ E′,
    T_v=(dv)_O′/(3/w):T_O′ E′ → T_O E.

They are inverse. Fix the projective β∨ to induce T_q⁻¹ on the tangent line to the embedded curve at O′, via the actual 4O embeddings. This uniquely fixes the relative odd scale: the even choice fixes the origin evaluation line, and varying the odd scale varies this tangent coefficient by exactly that unit factor. This is equivalent to normalizing the leading x² and y/x² coordinates in the explicit good models. The common scalar of β can also be fixed canonically: require its induced evaluation-fibre map L|_O→L′|_O′ to equal T_q^(⊗4) under the canonical O(4O)|_O≅(T_O E)^(⊗4). The return built this way is the exact inverse using T_v. Thus the given arithmetically framed tuple *does* select a coherent marking without an ordered torsion frame. This assertion includes the divided tangent normalization, not merely the marked points or unframed elliptic schemes. Intrinsically before choosing a generator one has a unit comparison with a copy of the principal ramification ideal, not its trivialization.

The divided transports are constructed over R and their base changes are the ones to carry. They are not determined from the reduced differential equation on a ring where w is a zerodivisor. At R/(w^h), h≥2, any unit lift differing from T_q by Ann(w) satisfies the same forward differential equality; its inverse satisfies the same return equality since 3/w∈w³R. With fixed residue there are exactly three such solutions at that cap, not one, unless the original divided map is carried. On the residue field itself the declaration of the original residue comparison already fixes the scale. This is a distinction between functorial base change of a constructed map and reconstruction from truncated data.

## 2. Flatness criterion on this model

The arithmetic triple sheaf for id,q,[−3] is R-flat if and only if b=0, i.e. β preserves parity. Sufficiency is the exact local diagonal proof already pinned: diag(1,t,th) at the four rational sections, diag(1,1,t) at the twelve remaining geometric 4-torsion points. The proof only needs b=0 and the stated residue, not the normalized odd scale from §1.

For necessity take nonzero b and m=min v_w(b)≥1 in any integral even basis after fixing the representative A. Compare with the parity marking β₀ with the same A,c. At a rational T use actual local affine chart ordered by the unit even first coordinate, odd t, the even quadratic-jet coordinate, and its square. Explicitly at finite T these come from (1,y,x−x(T),(x−x(T))²); at O they are obtained by dividing the four columns by x² and using (1,y/x²,1/x,1/x²). For its corresponding target use the common unit column under β₀. Let B₀(t) be the normalized q row; its odd coordinate is h=q*t′, where t′ is the target's normalized odd parameter. The change to B is

    B−B₀=h z(t),  z(t)=(b_loc−b_unit B₀(t))/(1+b_unit h).

Here b_loc is the transported shear vector in the chart and b_unit its component in the unit column; the formula includes the odd effect of normalization. In particular z(0) is even and is the projection of b modulo the evaluation vector of T, and the whole difference of normalized divided rows from the baseline is in w^m. Use the actual differences (B−A)/t, (C−B)/h; denote their odd pivots by b₁,c₁, as in the previous triple proof, and eliminate the former from the latter. At t=0 neither odd coordinate changes, because z(0) is even. The exact residual row value is

    J(0) = −(1+(c₁/b₁)(h/t)(0)) z(0);

the multiplier is ≡1 mod w since h mod w=t³. For all t, J−J₀ has coefficients divisible by w^m because all division/projection operations here use the displayed factors and unit pivots.

The quadratic-jet component J₂ has a simple zero modulo w, so it has a unique small root r_T∈w^mR and is a unit times t−r_T. For the last component, J₀,₃ has zero constant term and zero *linear* coefficient modulo w: the source's last coordinate begins at t⁴, and in the residue its two divided differences begin respectively at t³ and t⁹, while the odd elimination multiplier is a unit power series. It follows that J₀,₃(r_T)∈w^(m+1)R. Also (J−J₀)₃(r_T)−(J−J₀)₃(0)∈w^(m+1)R since r_T∈w^m. Consequently J₃(r_T) has valuation exactly m whenever the leading b direction is not in the tangent vector plane of the even evaluation conic at T. In the original coordinates (1,x,x²), the tangent planes at x=0,∞,1 are, respectively,

    b₂=0,   b₀=0,   b₀+b₁+b₂=0  (in residue F₃).

They intersect only at zero, so at least one of these three actual sections detects the nonzero leading shear.

At such T one has (J)=(t−r_T,w^m). The entire local matrix coker is R[[t]]/(t)⊕R[[t]]/(hJ), with the first split differential unit already removed. Multiplication by h identifies an injected R[[t]]/(J)≅R/(w^m) in the second summand, with quotient R[[t]]/(h)≅R³; hence the exact local R-module is R⁴⊕R/(w^m). The short exact sequence splits as modules over R because its quotient is free. This proves nonflatness and the exact first detector order without making claims about the valuations at other rational tubes.

**Finite ambiguity and first cap.** Over A=R/(w^h), the projective four-point matches with the specified residue have 3^[4(h−1)] elements: one relative odd unit and three shear coefficients. Returning inversely spends no additional freedom. Exactly 3^(h−1) have flat triple, namely the zero-shear ones. An additional common unit with the specified reduction gives a factor 3^(h−1) if counting literal linear lifts. To see the flatness count, lift a chosen marking over A to R in this same block form. If the shear vanishes mod w^h, its triple is a base change of a parity marking. If its leading valuation m<h, the detected module becomes A⁴⊕A/(w^m) by the displayed split presentation, so is not flat. In particular the first cap revealing any specified nonzero integral shear of valuation m is h=m+1; at all previous caps the full matrix agrees with the parity marking. This is distinct from the unavoidable pairwise-versus-joint obstruction even for coherent flat markings, whose witness (0,0,h_q) has first residual geometric depth four (here h_q denotes the pulled-back local parameter, not the arithmetic cap). No claim of general absolute or functorial descent beyond this fixed tuple.

[Exact supplementary replay](../../computations/elliptic-three-marking-cocycle.js). It rechecks the good-model relation, the actual reciprocal of the other isogeny kernel, the first exact frame cocycle, and the intersection of the three named geometric tangent planes. The reverse frame equality follows from the actual divisor and polar-coefficient calculation; the relative flatness criterion and cap statement use the exact local argument above.
The [ramified descent test](elliptic-three-ramified-descent.md) distinguishes this base-change compatibility from descent to the original base.

Identifying the coefficient columns without transporting the even projective frame gives an [exact torsion counterexample](elliptic-three-bare-coordinate-torsion.md). It preserves the residue dimension, but is outside the already matched class of the flatness criterion.
