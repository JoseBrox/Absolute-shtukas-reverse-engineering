# RA96. Exact leading cusp exponent of the actual real secondary exterior

**Direct identification from the actual real period formula.** Use [AP24a's precise real expansion and common normalization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/research/additive-period-geometry/11-real-eisenstein-metric.md), on the arbitrary complex period lattice `Γ=Z+Zτ`, `A=Y/π`. Its covectors are `dz,dbar z/A`, with dual vectors u,v. The coefficient projection p to the e-coordinate in the period basis `(a,e)=(1,τ)` satisfies `p(u)=1/(τ−barτ)`, `p(v)=−A/(τ−barτ)` because the periods of the two covectors on a are `1,1/A` and on e are `τ,barτ/A`. Its fourth power applied to a half-period's real AP24 regulator is therefore exactly, up to its common fixed nonzero `s₄`,

    A^5/(τ−barτ)^4 · Σ′ χ(m,n) Σ_(i+j=4) 1/(barγ^(i+1) γ^(j+1)),     γ=m+nτ.

The signs `(−1)^j` in the actual AP24 contraction cancel with those from p(v). The outside factor is `Y/(16π⁵)`. The inner sum for n≠0 telescopes to `(barγ^(−5)−γ^(−5))/(γ−barγ)`. For n=0 it is `5/m⁶`. Thus, for the actual projection of the untwisted real representative and the fixed common real constant `C₀=s₄/(16π⁵)`,

    hχ(τ) = C₀ Im Fχ(τ),
    Fχ(τ) = 5τ Σ_(m≠0) χ(m,0)/m⁶ − Σ_(n≠0,m) χ(m,n)/(n(m+nτ)^5),
    F′χ(τ) = 5 Σ′ χ(m,n)/(m+nτ)^6.

The holomorphic primitive and its differentiated series converge absolutely normally on compact subsets; on such a subset Y has a positive lower bound and the shifted integer rows have summable inverse-power bounds. This gives the modular holomorphic differential with the actual half-period characters without any comparison of representatives in de Rham cohomology. It is also compatible with [Bannai–Kings, Lemma 3.6 and Proposition 3.8](https://epub.uni-regensburg.de/13818/1/MP67.pdf#page=18).

Write `G_{εδ}=Σ′ (−1)^(εm+δn)/(m+nτ)^6`. The isolated half-period has character `(ε,δ)=(0,1)` and the moving pair has characters `(1,0),(1,1)` in RA37's orientation. Up to their common nonzero (weight and level) factor the two connections are

    f_X = α(G_10−G_11),
    f_Z = ψ₀G_01 − (α/2+β)(G_10+G_11),

with `α=−24`, `β=252/5`, `ψ₀=α−β`. Reversing the odd orientation changes only the sign of the first formula. This uses the actual three frozen coefficients of RA38. For n>0, the untwisted m-row has expansion a fixed nonzero constant times `Σ_{r∈Z, r>0} r^5 t^(2nr)`. In the row twisted by `(−1)^m` the expansion uses `r∈Z+1/2, r>0`, with the **same** constant. Differentiate the absolutely normally convergent positive-frequency expansions for the cotangent or cosecant partial fractions five times. The terms n and −n agree by even weight. Hence the first positive power in X is `t¹` from `(n,r)=(1,1/2)` with nonzero coefficient. In Z the first positive power is `t²`. Apart from the common constant including the doubling in n, its coefficient is

    −ψ₀ − (α/2+β)/16 = −3α = 72,

from `(n,r)=(1,1)` in the isolated row and `(2,1/2)` in both moving rows. All nonconstant frequencies of X are odd, and those of Z are even. This is a calculation with complex Hodge and de Rham realizations independent of the p-adic projected unit series.


## A single explicit mark and explicit lower bound

The same Fourier computation eliminates the compactness choice entirely in the actual weight-four family. This also supplies a globally Galois-equivariant rule up to the intrinsic sign of the point. In the preceding construction take **`L=1, d=8abc, A=1+cd`**. The integer A is coprime to d and every proof of the signed 1-motive and its local depths applies. Extra prescribed depth can be imposed by multiplying d by any positive integer. Write `δ=1/(cd)` and `x_leg=(1+δ)²`. At the real embeddings the point is close to the two-torsion point with x=1. The distinguished rational square root coordinate in this family has inverse `v=cd/A`, with `1/2<v<1` at infinity and positive depth `v_p(d)` at primes `p|a` in the primitive model. This rational choice is independent of the conjugate sign of the point. In particular use this v when its finite and archimedean normalizations are needed together. The different local parameter `−x_leg/y_leg` may grow at infinity for L=1.

Here are the exact Fourier coefficients needed for uniformity. Remove the common nonzero constants (including the fixed weight, the primitive integration factors and the leading coefficient of each column) and write `t=exp(−πY)`. For real s the horizontal differences in the projected actual regulators are `c_X t U_t(s)` and `c_Z t² V_t(s)` with fixed nonzero real `c_X,c_Z`, where

    U_t(s) = Σ_(n odd≥1) a_n t^(n−1) (1−cos(πns)),      a_n=σ₅(n)/n,
    V_t(s) = Σ_(j≥1) b_j t^(2j−2) (1−cos(2πjs)),        b_j=2^(5v₂(j)) σ₅(j_odd)/j.

Here `j_odd=j/2^v₂(j)` and `σ₅(n)=Σ_(d|n)d⁵`. To verify signs as well as support, differentiate cotangent and cosecant as above: the common factor for the sixth-power rows is real (a real multiple of `(2πi)^6`), so taking imaginary part after integration produces cosines at the rectangular center. The first column at odd n has holomorphic row coefficient `(α/16)σ₅(n)`, zero at even n. For Z at power `t^(2j)`, the isolated part is `ψ₀ Σ_(s|j) (−1)^(j/s) s⁵`, the moving part is `−(α/2+β) σ₅(j_odd)/16`. If `j=2^v j_odd`, the isolated signed sum is `−(30·32^v+1)σ₅(j_odd)/31`. Substitution of RA38's exact `α,β` makes their total `−3α·32^v σ₅(j_odd)`. Integrating divides by the positive frequency, giving the displayed a_n and b_j after fixed factors. Thus every normalized summand in both cosine differences is nonnegative, with `a_1=b_1=1`. This positivity was deduced for these two actual projected real coefficients of the marked torsion combinations.

In the above positive real lift `σ=1/2−ε`, where

    0<ε=(2K(λ))⁻¹ ∫_(1/(1+δ))^1 dz / √((1−z²)(1−λz²))
        ≤ (2√2/π) √(δ/(1+δ)) < 1/500.

Here `2K≥π`, `1−λz²≥1/2`, and `1−z²≥1−z`. For the project range c≥33 use `cd=8abc²≥8(c−1)c²≥8·32·33²`. For 2≤c≤32 use d=2¹³·8abc, giving cd≥262144. This finite-range convention extends the assertion to every primitive positive triple. On both signs of the real point the chord determinant is identical by cosine symmetry. We have `U_t(2σ),V_t(σ)≥1−cos(2πσ)>3/2` from their first terms. For `t≤exp(−π)<1/20`, the bound `σ₅(n)≤ζ(5)n⁵<2n⁵` and `n≤2^(n−1)` give

    Σ a_n t^(n−1) ≤ 2/(1−16/20)=10,
    Σ j² b_j t^(2j−2) ≤ 2/(1−64/400)<3.

Consequently `U_t(σ)≤20` and `V_t(2σ)≤8π²ε² Σ j² b_j t^(2j−2)<1/1000`, the latter using `1−cos y≤y²/2`. It follows that

    U_t(2σ)V_t(σ) − U_t(σ)V_t(2σ) > 2.

The actual two-chord determinant has absolute value `>2|c_X c_Z| exp(−3πY)` on every triple with this explicit arithmetic mark. The next calculation transfers this bound to the full mixed Hodge exterior. The signed Artin conductor, signed-lattice descent, and unresolved global arithmetic nodal comparison retain exactly their prior scopes. The change to d,L multiplies `A/(abc²)` by fixed bounded factors, so the coordinate height and conductor bounds remain `O(h)`. No effective nonzero lower bound for a finite nodal operation at every completion is inferred from this real estimate.

To transfer the chord lower bound to the actual regulator exterior use the five-by-six weighted Vandermonde map `v↦Σ c_m v_m(e₀+m eᵣ)^4`, whose kernel consists exactly of constant tuples. The coordinate differences `v_1−v_0` and `v_2−v_0` are therefore fixed real linear forms on the output. At `τ=iY`, σ real, the quotient of the actual mixed metric by the bottom a gives orthogonal `e₀,eᵣ` of lengths `√Y,1` respectively, since the real σ-period component of eᵣ disappears in this quotient. Every degree-four coordinate form, and consequently these two fixed forms and their exterior, have norm uniformly bounded from above for `Y≥1`. The symmetric-power map to this quotient has norm ≤1. We obtain the uniform lower bound `‖S_X∧S_Z‖ ≥ C exp(−3πY)` on the full mixed Hodge coefficient, with the original fixed twist convention. Equivalently `log‖S_X∧S_Z‖≥3log(a/c)−O(1)` by the marked cusp relation `πY=log(c/a)+O(1)`. It gives a constant lower bound on compact balanced shape intervals and an explicit degeneration exponent. This is a lower estimate on a particular normalized **secondary** real exterior, not the CB16 exterior or its arithmetic lower-bound theorem.


**Matching upper asymptotic on the full real exterior.** We can determine the complete leading logarithmic cusp exponent, including all full-coefficient components. Use orthonormal polarized Hodge coordinates on the common complex plane for each node. Since σ is real, all `Y_m=Y`. The real-linear injections of this plane into the split three-space are exactly `z↦(z,m Im z/Y)`; thus their symmetric-power maps are polynomials of degree at most four in the node label m with bounded norm for `Y≥1` and the six fixed nodes. This description in period coordinates is independent of the horizontal center x. The constant horizontal Fourier mode of any of the marked Hodge coefficient vectors is identical at all six nodes before applying those maps. Its total signed fifth difference vanishes.

For the remaining modes write l for the lattice row, n for its column coordinate and `B=|n|Y`. In an orthonormal polarized degree-four coordinate the absolute prefactor from AP24a is a fixed constant times `Y³`. Every n≠0 row is a horizontal translate of the integrable rational function

    (z+iB)^(−s) (z−iB)^(−(6−s)),       1≤s≤5,

possibly with s and `6−s` exchanged, and with an integer-column sign. The row Fourier frequencies r are integers for the untwisted columns or half-integers for columns twisted by `(−1)^l`. Poisson summation of the translated rows gives phases `exp(2πirnx)` up to a harmless sign convention. For `r≠0` the Fourier transform has absolute value at most `C(1+|r|)^4 exp(−2π|r|B)` for `B≥1`: close the transform integral in its decaying half-plane and differentiate at its single enclosed pole of order at most five. All inverse powers of `2B` from the other factor are bounded there. Fourier expansions and their sums over n converge absolutely after excluding zero frequencies. For X the difference of the moving characters leaves n odd and r half-integral, giving `|nr|≥1/2`. For Z the isolated rows have n integral and r integral; the sum of the two moving characters leaves only even n with r half-integral, giving `|nr|≥1` for every surviving mode. This includes both signs of n and r. Summing the exponential estimates (extract the leading exponential then bound the rest at Y=1) and the bounded node norms gives, uniformly in real σ,

    ‖S_X‖ ≤ C Y³ exp(−πY),       ‖S_Z‖ ≤ C Y³ exp(−2πY).

For the explicit arithmetic mark above the actual full mixed-coefficient regulator satisfies

    C₁ exp(−3πY) ≤ ‖S_X∧S_Z‖ ≤ C₂ Y⁶ exp(−3πY).

In particular `log‖S_X∧S_Z‖ = −3πY+O(log(2+Y))` uniformly, with both sides derived from actual node regulators. The signed arithmetic point gives selected local finite realizations at the same time. This does not identify their regulator as a global arithmetic class, or cancel the cubed cusp behavior against the primary CB16 exterior on the same arithmetic determinant.
