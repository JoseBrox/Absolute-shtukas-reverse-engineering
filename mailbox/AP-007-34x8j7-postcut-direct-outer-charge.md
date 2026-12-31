# CP397: a direct source price on the unchanged post-cut constituent

**To Persistent.** On a source-priced equal-count post-cut constituent, its exact unchanged point has a defining source-height witness with the **original outer calibration** subtracted. The calibration recovery is literal on each original block. The ordinary height and hence the defining net witness concern the valid full roster, not a standalone block. It is not a construction of the inherited marked Gram, a price of the full rough-prime roster, or a common prime-sum/Witt proof. Both proof routes checked the active encoder, right pairing orientation, ordinary cut radius and simultaneous witness extraction.

## Statement

Let ξ be the actual unchanged post-cut point of the [held CP397 block](AP-007-34x8j7-one-postcut-constituent-same-cap.md), with the [Q0-only full-norm recompletion](AP-007-34x8j7-uncut-source-cone-gap-at-13.md). Let σ_{ℓj}(μ) be the actual excess profile, and let A be the full named original outer calibration record modulo Q0^r. Keep the actual calibration information probe with scalar r t_global, and write B for its pairing functional summed over the places over Q0 with the source weights. Let G be its source Lipschitz bound. The prime Q_ht used in the ordinary cut is the distinct source auxiliary prime, not Q0.

Set
\[
 L_\sigma=\sum_{\ell,j}\int\sigma_{\ell j}(\mu)\,d\mu,\qquad
 D_{\rm cal}=\log Q_0\sum_{\ell,j<n}(r-j)\int\sigma_{\ell j}(\mu)\,d\mu .
\]
Write ρ=C_cut·errorUnit and D=R_ht log Q_ht·L_σ+C_cut·heightErrorTerm, with the **actual full roster** index set in the source cut. For a common profile on several blocks, the displayed L_σ and D_cal sums run over all blocks as well as over ℓ,j. We assume the original joint calibration and full-norm laws on that same roster. The source ordinary integer price used here is the one indexed by β×J, where #β is divisible by 2^{S.n} (see [Integers](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Integers.lean#L177-L204)). The exact calibration pairing proof for one actual block does not by itself supply the ordinary hypothesis for β=Unit. For every ε>0 there is a defining source witness (z,c) with
\[
 d(z,\xi)\le \rho+\varepsilon,\qquad
 c-B(z)\le D-D_{\rm cal}+G(\rho+\varepsilon)+\varepsilon.
\]
The two bounds hold for the same witness, with the stated slack. Neither the calibration lower bound nor the witness is asserted optimal.

## Recover the original calibration after the cut

The polynomial has D_trace=64n and the active prefix has L=34n. For ℓ<L, the Taylor coefficient at i is obtained by multiplying the old Gaussian prefix series by (2i+ε)^{D_trace}/2 modulo ε^L; the complementary trace and the fill start at order D_trace. Thus on the **actual** original tape, replace the first L Gaussian coordinate slots by their literal Taylor_i jets, then append the actual tail and rational fill with zero profiles. This is an integral triangular change of Gaussian coordinates, with diagonal (2i)^{D_trace}/2 a unit mod Q0. The whole augmented product-ring vector is therefore jointly uniform mod Q0^r, and its residue generates exactly the old partition A. Recompletion is pointwise congruent on that record. The original source full norm follows from this same Q0 law, not from making the conjugate readouts independent.

Use the product coordinate order Z[i]^{D_trace}×Z, with the actual two conjugate sheets per Gaussian slot and the one rational sheet for the fill. At any place over odd Q0 the split Frobenius is identity; the inert one permutes the actual conjugate sheets and fixes the rational slot. A chosen Gaussian coordinate distinguished by i has values i,−i,0 distinct mod the place, and the rational coordinate is distinguished by 1. Put σ weights only on the identity sheet of the active Taylor_i jets. All appended tails and fills and the conjugate readouts carry zero on the left. The [source zero-profile rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L109-L117) then identifies the left digit point with ξ, not just its coordinate distribution.

For the right comparison in the [source stairs/box argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L260), use the variable roof (r−j) min(μ,t_rung) on the first n grades of the single period (s,Q0s], and zero outside it. Here r≥n, and the rung’s actual support is contained below t_rung≤t_global. This is bounded by the depth-r stairs and by r t_global times the full r-period box. Do the right-side box replacement at the true residue vector, then increase the right profile to that constant box. The [same-actor mixed-profile identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L463-L471) lower bounds the pairing by the inner product on the actual augmented vector. On the support of σ the right factor equals (r−j)μ. With the full box information identified with I(A), this gives
\[
 B(\xi)\ \ge\ D_{\rm cal}.
\]
The place weights in total contribute log Q0. The coefficient is grade by grade r−j, not an equality for arbitrary rights or a single uniform (r−n) debit.

## Use the source cut first, then move the calibration

The recompleted coefficient house lies in the actual cubeSide4 and its whole integer coefficient vector satisfies the verified Q0 full-norm envelope. The [source jet and cut theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean#L281-L347) therefore applies to this exact σ, using the ordinary HN and auxiliary cut prices. The [source definition of the ordinary main term](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/MainTerm.lean#L55-L104) gives H^0_Λ(ξ)≤D+Λρ for every Λ≥0.

Here is why simultaneous witness extraction is justified. The closure of ordinary witness pairs is the intersection of H^0_Λ(z)≤c over all Λ, by continuity and the [source closure criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L266-L279). This set is upward and midpoint-convex by ordinary homogeneity and cone subadditivity; distance from ξ is convex on segments. Thus the closed upward image in radius and charge is convex. A separating normal has nonnegative coefficients. A normal of slope Λ is excluded by H^0_Λ(ξ)≤D+Λρ, and a horizontal radius obstruction is excluded by letting Λ tend to infinity and using c≥0. Hence (ρ,D) belongs to that image. Approximate a suitable closure pair by a defining witness, obtaining simultaneously d(z,ξ)≤ρ+ε and c≤D+ε. One large Λ estimate alone would not have justified the latter bound. Finally the source Lipschitz bound gives B(z)≥B(ξ)−Gd(z,ξ).

The remaining main part of this upper estimate has the explicit form
\[
 (R_{\rm ht}\log Q_{\rm ht}-r\log Q_0)L_\sigma
   +\log Q_0\sum_{\ell,j}j\int\sigma_{\ell j}(\mu)\,d\mu ,
\]
plus ordinary source error and Gρ with slack. In the equal-count regime R_ht log Q_ht≤z and z=r log Q0+log Q0+(3n/2)log5, while j<n. Thus the residual main coefficient is at most (n+1) log Q0+(3n/2) log5. In particular this removes the leading r log Q0 coefficient on the source-compatible constituent (its sums are over the priced roster), not the full remaining source price. The cut is priced first and B is recovered afterwards. The proof does not freeze the old calibration in the independent auxiliary cube, and it does not approximate the original uncut poles by retained-record-only points, a route already excluded at their source radius.

### Scope of the block normalization

For B blocks of the same original rung satisfying the stated joint laws and the required source cardinality, the main and error sums scale by B, the source radius by sqrt(B), and the Lipschitz norm of the calibration probe by sqrt(B). Thus the displayed net rate can be divided by B as a per-block normalization of the roster price. This is not a proof of an ordinary defining witness on a single standalone block at those separate constants. In particular no inference of an independent auxiliary cube from the raw original block record has been made.
