# The actual two-grade unit profile cannot be a product of the ordinary digits

On the original [five-label profile q](./native-or3-five-point-shift-contrast.md), let p denote the advancing residue characteristic, H=log 5, W₀=log(m/s), β=H−W₀, and note 2β>W₀. Write A for the first-grade prefix family and C for the first-grade family obtained by dropping the first grade of q. Their squared norms are W₀ and β. Let B mod p² have its literal ordinary representative L+pK, with low and high digits L,K independent uniform modulo p. Put F(B)=A(L)∔C(K), where ∔ is the actual cone sum. The two-grade spectral family v=v_q itself uses only B mod p², by the [spectral-step restriction and valuation rules](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/Defs.lean#L113-L153) and the [step-to-family evaluation](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Steps.lean#L176-L187). More explicitly, above level zero, the defining spectral threshold has empty grades i≥2. The reduction mod p² commutes with the first two digit maps. The defining subobject from p², pulled back by this balanced reduction, is included in the one from pⁿ and has exactly its valuation; faithfulness gives equality at every positive step. The equality proved here is **not** an equality between the actual unit shift and a product model. Rather, the pure-digit approximation has a uniform positive defect:
```
liminf d(v(B),F(B)) ≥ (2β−W₀)/(192√(2β)) > 0.
```
This concerns the original spectral points and their literal digit decomposition. It does not evaluate the covariance of the entangled profile, produce a smaller compensator, or price the original widened actor.

## The small literal shift has a carryless presentation, but not a split profile

For the actual external D uniform on 0,…,4, the ordinary shift B+D differs from B′=(L+D mod p)+pK only by p when L+D≥p. Both inputs are uniform, and the carry probability is exactly 2/p. The entropy continuity estimate gives d(v(B+D),v(B′))≤2√h₂(2/p) with natural-log binary entropy. Thus the original unit covariance can be evaluated on B′ with an error tending to zero. This removes one rare carry, not the interaction of q with the two digits. The obstruction below uses the different, true carry of adding two independent full uniforms, which has nonvanishing probability.

## A necessary carry absorption forced by approximate splitting

Write ε=d(v(B),F(B)); by equivariance the same error applies whenever the uniform p² word is substituted. For independent full uniform words U=L+pK and E=M+pJ, the [source selfabsorption identity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Order.lean#L17-L55) reads
```
v(U+E)∔v(E) = v(U)∔v(E).
```
The triangle inequality and nonexpansion for cone sums give error at most 4ε after replacing all four terms by F. Denote the ordinary low-digit carry by κ(l,m)=floor((l+m)/p), where l,m are representatives in [0,p−1]. The raw low pair (L+M mod p,M) is independent of the raw high pair (K+J+κ(L,M),J): for every low pair the two high masks are uniform and the change in them is bijective. Therefore the [exact independent-product rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Basic.lean#L330-L342) regroups the four terms. The low family selfabsorbs M. The high family selfabsorbs J because (K+κ,J) is a uniform independent pair. The common term C(J) can then be cancelled isometrically, since J is independent of the entire remaining record. Put W=A(L)∔A(M). We obtain
```
d(W∔C(K+κ(L,M)), W∔C(K)) ≤ 4ε.
```

The [equal-grade shear laws](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Characters.lean#L20-L28) make W invariant under invertible linear changes of (L,M), so this bound applies to the carry for any independent pair of linear forms. For fixed W, shift errors add under composition: substitute any earlier shifted K into the next test. It is still uniform independent of the low record, and the substitution fixes that record. Inverting a shift has the same error.

## Two digit taps expose the contradiction

The ordinary cocycle identity for carries, applied to L,tL,M, gives
```
κ(L,tL)=κ(tL,M)+κ(L,tL+M)−κ((1+t)L,M)    (1≤t, t+1<p).
```
The arguments on the right are independent linear pairs. Thus the collinear carry has error at most 12ε. Summing from t=1 through k−1 gives the shift b_k(L)=floor(kL/p), with error at most 12(k−1)ε. A(M) cancels isometrically once this shift involves L alone. The two taps
```
D₁=b₅(L),  D₂=b₂₅(L)−5b₅(L)
```
have defect at most 48ε each for w=A(L). For the second tap use D₂=b₅(5L mod p), and pull the first tap along multiplication by 5. This is a unit for advanced p, and leaves A(L) unchanged by the same equal-grade scalar law. For two independent high masks K₁,K₂, set X=C(K₁)∔C(K₂) and Y=C(K₁+D₁)∔C(K₂+D₂). Absorbing the taps successively gives d(X∔w,Y∔w)≤96ε: in either step the other high factor, possibly already shifted, is uniform independent of the whole record used in that step. Both X,Y have squared norm V=2β and are independent of L.

The tap pair is within total variation 25/(4p) of two independent uniform five-label taps, by counting the 25 equal subintervals of [0,1] on the grid L/p. With r=p mod 25, its exact total variation is r(25−r)/(25p). Couple it to the independent taps without using the high masks. Each difference is bounded by four and is nonzero with probability tending to zero, so its entropy tends to zero. The [source entropy continuity bound](./native-or3-unit-shift-coarse-compensator.md#an-entropy-continuity-bound-that-does-not-grow-with-the-ambient-group) transfers the covariance to the independent tap experiment. In that experiment exact independent products split the covariance, and each summand tends to zero by [first-grade fullness of the dropped profile on five labels](./native-or3-five-point-shift-contrast.md). Hence c=⟨X,Y⟩ tends to zero on the coupled literal tap test.

## Extract a uniform numerical lower bound

Let G=X∔Y, F_X=X∔w, F_Y=Y∔w, and δ=d(F_X,F_Y). Since X,Y are independent of w separately, both F_X and F_Y have squared norm V+W₀, with ⟨X,F_X⟩=⟨Y,F_Y⟩=V. Cauchy along the cone gives ⟨Y,F_X⟩≥V−δ√V, and superadditivity gives ⟨G,F_X⟩≥2V−δ√V. Thus
```
0 ≤ d(G,F_X)² ≤ W₀−V+2c+2δ√V.
```
Substitute δ≤96ε and let the carry stage advance. The strict positive gap uses (m/s)³<25 for m/s=3√10/4, equivalent to 2β>W₀. The inequality is insensitive to an ordinary linear high gauge K+αL: the graded shear law for C≤A removes αL from A(L)∔C(K+αL) on the independent pair. It does not exclude nonlinear or intrinsically entangled source decompositions.

## Uniform gap from every centered product on the same literal axes

Let X(L,K)=v(L+pK). The quantitative conclusion extends to **all** centered products Ã(L)∔C̃(K) in the actual stage, without assuming these families selfabsorb or have the specified grades. The price is an additional factor 1+√17 in the denominator of the preceding bound.

Use the additive high translation g(T)=pT with T uniform independent of (L,K), and write K′=K+T. The conditional projection of X onto (L,K′) is its projection onto L because K′ is independent of the whole (L,K). The [additive product identity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Lattice.lean#L231-L267) and its norm identity give this projection squared norm H−β=W₀: the restricted family is the literal ordinal drop C, as in the pinned high-slot calculation. The first prefix A(L) is on this projected record and pairs with X by W₀, its own squared norm. Projection inequality and Cauchy force the projection to equal A(L). The product identity therefore reads
```
X(L,K) ∔ X(L,K′) = (A(L) ∔ X(L,K′)) ∔ C(K′−K).
```
This is the additive identity for a genuine high translation, not for the nonadditive low representative shift.

Suppose d(X,Ã(L)∔C̃(K))=ε̃. Project onto L; independence and the conditional independent-sum rule give d(A,Ã)≤ε̃. Replacing the two X terms on the left costs at most 2ε̃. Replacing A and X on the right costs at most 2ε̃. Both sides can now be regrouped with the common independent 2Ã(L), and its cancellation leaves
```
d(C̃(K) ∔ C̃(K′), C̃(K′) ∔ C(K′−K)) ≤ 4ε̃.
```
Add C(K′) to both sides, nonexpansively. The source selfabsorption of C and its invariance under −1 give
```
C(K′−K) ∔ C(K′) = C(K) ∔ C(K′).
```
The regrouping on this side is justified because K′ is independent of K′−K; after replacing via selfabsorption, K′ is also independent of K. Both sides therefore have the common independent C̃(K′)∔C(K′), which cancels to give d(C̃,C)≤4ε̃. The exact product distance on the two ordinary digit axes is at most √17·ε̃ between the approximate and canonical products. By the triangle inequality the specified product defect is at most (1+√17)ε̃. This proves the claimed uniform obstruction even for families chosen separately at each advanced stage. It says nothing about a decomposition that changes the literal two axes or about the sign of the unit covariance.

No fixed raw-digit splitting, no actual unit-shift sign, and no direct charged prime/real inequality should be inferred beyond the explicit obstruction. The proof uses original source operations; it is not a Lean compilation.
