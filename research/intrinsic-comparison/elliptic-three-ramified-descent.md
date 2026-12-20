# Divided tangent descent on the actual ramified p=3 cover

**Result.** The target and the marked evaluator do not descend to $\mathbb Z_3$ on this cover, already on the first nontrivial overlap. The bare pullback line and the product of the differential ideals do descend.

Keep the verified source E:y²=x³−x over S=Z₃, the complete DVR R=S[w] with w⁴+6w²−3=0, the actual H⊂E_R, q:E_R→E′ and v=[−1]q̂:E′→E_R, and the normalized β from the [section-marking classification](elliptic-three-marking-compatibility.md). This proof distinguishes three different things: descent of the actual marked elliptic diagram; descent of a tangent map with its embedded divisibility ideal; and descent of an abstract line isomorphism after forgetting geometry and ideals.

## 1. Sufficient descent data, with exact cocycle

Write B=R⊗_S R and C=R⊗_S R⊗_S R; p₁,p₂ are the two basis pullbacks. Let M,N be the two actual tangent lines (or any two line modules with already specified descent isos θ_M:p₁*M→p₂*M and θ_N likewise, satisfying the cocycle on C). If the marked elliptic arrows themselves are required to descend, these line isos must be induced by the marked geometric comparisons intertwining q and v, not chosen independently.

For a differential d:M→N and actual embedded principal ideal I=(g)⊂R, assume d uniquely factors as d̃:M→N⊗I followed by the inclusion. A precise sufficient condition for the *ideal-twisted* divided maps to descend is:
- ordinary differential intertwining θ_N(p₁*d)=(p₂*d)θ_M;
- equality p₁*I=p₂*I as embedded ideals of B, with their inherited descent over C.

Here g is a nonzerodivisor, and both its pullbacks remain so by flatness. The two descended-arrow candidates become equal after the injective ideal inclusion, hence are equal before it. This is precisely an effective line-module/morphism descent problem, by [Stacks, Proposition 35.5.2](https://stacks.math.columbia.edu/tag/023T), rather than pointwise reconstruction from truncated differentials.

For an *untwisted* divided map T=d/g, set p₂*g=a·p₁*g. The ratio a is a B-unit (uniquely by cancellation), satisfies the triple-overlap unit cocycle, and the exact transformation is θ_N(p₁*T)=a(p₂*T)θ_M. Thus one needs the trivialization of the descended ideal (a chosen compatible generator) to use the unchanged tangent-line descents on both sides; alternatively retain precisely this line twist. With both forward and return ideals, their generators here obey g_q g_v=−3, so any comparison units would satisfy a_q a_v=1. Matching the *product* is not sufficient to descend the two individual twists. A concrete equivalent sufficient datum for the normalized markings is: marked geometric cocycle for the two curves and q,v; compatible embedded divisibility ideals and their normalized generators; preservation of the four evaluation lines under those comparisons and their origin fibres. Uniqueness of the normalized even projectivity, tangent scale, and origin-fibre scalar from the previous proof then transports β and its inverse. This last assertion is conditional; we now test the data on the actual cover.

## 2. First obstruction in the actual ramified overlap

Use the presentation B=R[u]/(u⁴+6u²−3), with w,u the two pullbacks of the arithmetic uniformizer. It is local with maximal ideal 𝔪=(w,u). Its first two caps are B/𝔪=F₃ and B/𝔪²=F₃[w,u]/(w,u)². Indeed 3 lies in 𝔪⁴, and the defining relations have no linear part in w,u. Both reductions modulo 𝔪 give the original relative F kernel, but the next cap is genuinely different.

For the fixed named source E_B, the two q-kernels on the same formal elliptic chart are cut out by t(t²−b(w)) and t(t²−b(u)), with b(z)=z/(1−z²); the second affine coordinate is respectively wt or ut. The coefficient difference is

    b(u)−b(w)=(u−w)(1+uw)/((1−u²)(1−w²)).

The factor besides u−w is a unit. The branch kernels are unequal already modulo 𝔪²: the actual monic quotient in t has basis 1,t,t², so asking one monic equation to vanish in the other's quotient would force (u−w)t=0, which is false on that free basis. In particular there can be no named-source isomorphism of targets intertwining the two q maps, since such an isomorphism would equalize their kernels. This obstruction is arithmetic depth two on the actual overlap, not geometric t-depth four of the previous triple witness. The same calculation works on R⊗_{Z₃[w²]}R=R[u]/(u²−w²), where w,u also remain independent modulo 𝔪².

Even forgetting q does not fix the elliptic target. In the actual normalized target model Y²=X³+a₂X²+a₄X+a₆, a₂=w, a₄=−1, a₆=−w modulo w², hence a₂ equals w versus u on the two B/𝔪² pullbacks. In any pointed isomorphism between such Weierstrass models, parity gives x=λ²X+r and y=λ³Y: even pole-order-two sections are ⟨1,X⟩, odd pole-order-three sections have generator Y, and comparing highest terms gives λ²,λ³. In characteristic 3 the transformed quadratic coefficient is λ⁻²(a₂+3r)=λ⁻²a₂. A residue unit λ is ±1 over F₃, so it leaves an element of 𝔪/𝔪² unchanged. Thus w and u cannot be identified and the actual target elliptic scheme itself fails to descend, independently of the fixed-source test. Even after an unramified coefficient extension, a nonzero residue scalar cannot identify the independent classes w,u on this overlap.

## 3. Divided tangent arrows, β, and what can still be forgotten/descent-trivial

In the named invariant differential/tangent frames, dq=−w and dv=3/w, as verified for the actual good target and dual isogeny. Their embedded factor ideals are (w),(w³). Pulled to B, (w)≠(u) and (w³)≠(u³): mod w, B becomes F₃[u]/u⁴, where u and u³ are nonzero. Neither individual ideal can come from an S-ideal because any nonzero base ideal has w-valuation divisible by 4, while these have values 1 and 3. Even treating the two embedded lines as a block does not help: its two Smith exponents would have to be multiples of 4. Their product (3), and the composite derivative −3, do descend. If completely forgetting the targets and the embedded ideals, the framed divided maps dq/(−w)=1 and dv/(3/w)=1 are just identity maps of abstract free lines and are base changes of identities over S. This does not descend the arithmetic geometric circuit. Nor does checking only the normalization of B: there u/w is a unit on each branch, but no such B-unit exists because u does not lie in (w).

The canonical linear section marking from the previous proof also has an exact non-scalar first discrepancy in its literal normalized coefficient frames:

    β(1)=1+wX,   β(x)=X+w,   β(x²)=X²+wX,   β(y)=Y   (mod w²).

Indeed the actual q formula has X(x)=x³+w(2x⁴−x²−1) modulo w². Its affine two-torsion x-values on the target are thus −w,1,−1. Together with O, the frame equations uniquely give the three displayed even outputs when the leading coefficient of β(x²) at O is fixed to 1; odd output is Y by the divided tangent normalization in these frames. Consequently the two raw normalized projective markings differ by (u−w) times a specified non-scalar first-order matrix, and even modulo possible common scalar they do not agree in this literal display. A bare isomorphism between unmarked free modules can be trivialized by unrelated bases; that is not geometric or embedded-marking descent.

## 4. Normal branches and an independent generic sign obstruction

Let K=Frac(R), K₀=Q₃(w²). The actual normal closure of K is K(i), where i²=−1 is unramified. Indeed √3=(w²+3)/2 is in K, and the remaining two roots of the quartic are ±z with z=i√3/w, z²=−w²−6; adjoining one recovers i. Over K the split factorization gives products K,K,K(i), so the normalization of B is R×R×R[i]. This explains why each normalized branch can separately match fractional ideal valuations while B itself cannot.

For a generic target invariant, the exact quartic coefficient replay gives

    j(E′)=143266752+22165248 w²,

which lies in K₀ but not Q₃, and is neither 0 nor 1728. The two j-values differ on B by 22165248(u²−w²), first detectable in 𝔪⁶ rather than 𝔪/𝔪². Containment in 𝔪⁶ follows from v₃(22165248)=1. Noncontainment in 𝔪⁷ follows after sending u↦z in R[i]: z²−w²=−2(w²+3) has w-valuation 2, so the resulting difference has valuation exactly 6. The quadratic-coefficient test above is stronger at low caps and does not rely on j.

Even on the signed generic branch over K(i)/K₀(i), the involution σ:w↦−w fixes i. The target a₂,a₆ are odd in w and a₄ even. Its only pointed geometric isomorphisms to its σ-conjugate are ±φ, φ(X,Y)=(−X,iY), since generic automorphisms of a pointed elliptic curve with j≠0,1728 are ±1. For either sign, σ(φ)φ=[−1], not the identity. Both choices thus fail the degree-two descent cocycle, even though the j-invariant is fixed, and on the 4O marking the surviving sign is identity on the even part and minus on the odd part, not a scalar. Before adjoining i neither of those pointed isomorphisms is defined over K. This branch calculation is supplementary to the actual ramified double-overlap obstruction; no branch argument can replace the latter.

[Exact coefficient, j-invariant, and marking replay](../../computations/elliptic-three-ramified-descent.js). No general obstruction to other correspondences is claimed.
Keeping the parameter instead of selecting a kernel gives a [universal subgroup family and a combined evaluator over the original base](elliptic-three-subgroup-parameter.md).
