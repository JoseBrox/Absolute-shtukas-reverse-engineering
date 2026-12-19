import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.SplitIfs

/-! Algebraic half-shear and rational clipping identities in CP-378.
The assumptions about Fontaine evaluation, canonical lifts and valuations
are not formalized by these lemmas. -/
namespace CP378Check

theorem halfShearDenominator {K : Type*} [Field K] (ζ U : K)
    (hζ : ζ + ζ^2 = -1) :
    (ζ - ζ^2) * (1 + U) = 2 * (ζ - ζ^2 * U) + (1 - U) := by
  linear_combination (U - 1) * hζ

theorem halfShearQuotient {K : Type*} [Field K] (ζ U : K)
    (hζ : ζ + ζ^2 = -1) (hd : ζ - ζ^2 * U ≠ 0)
    (h2 : (2 : K) ≠ 0) (he : (ζ - ζ^2) * (1 + U) ≠ 0) :
    let s := (1 - U) / (ζ - ζ^2 * U)
    s / (1 + s / 2) = 2 * (1 - U) / ((ζ - ζ^2) * (1 + U)) := by
  dsimp only
  have H (a d e : K) (hd' : d ≠ 0) (he' : e ≠ 0) (hev : e = 2*d+a) :
      (a/d)/(1+(a/d)/2) = 2*a/e := by
    have hc : 1+(a/d)/2 = e/(2*d) := by
      rw [hev]
      field_simp [hd', h2]
    rw [hc]
    field_simp [hd', h2, he']
  exact H _ _ _ hd he (halfShearDenominator ζ U hζ)

theorem kummerCross {K : Type*} [Field K] (r U v : K)
    (hU : U^3 * (1 - r) = 1 + r) (hu : U + 1 ≠ 0)
    (hv : v * (U + 1) = U - 1) :
    r * (1 + 3 * v^2) = v * (3 + v^2) := by
  apply mul_left_cancel₀ (pow_ne_zero 3 hu)
  calc
    (U + 1)^3 * (r * (1 + 3 * v^2)) =
        r * ((U + 1)^3 + 3 * (U + 1) * (v * (U + 1))^2) := by ring
    _ = r * ((U + 1)^3 + 3 * (U + 1) * (U - 1)^2) := by rw [hv]
    _ = 4 * (r * (U^3 + 1)) := by ring
    _ = 4 * (U^3 - 1) := by linear_combination -4 * hU
    _ = (U - 1) * (3 * (U + 1)^2 + (U - 1)^2) := by ring
    _ = (v * (U + 1)) * (3 * (U + 1)^2 + (v * (U + 1))^2) := by rw [hv]
    _ = (U + 1)^3 * (v * (3 + v^2)) := by ring

theorem kummerQuotient {K : Type*} [Field K] (r U : K)
    (hU : U^3 * (1 - r) = 1 + r) (hu : U + 1 ≠ 0)
    (hden : 1 + 3 * ((U - 1) / (U + 1))^2 ≠ 0) :
    r = ((U - 1) / (U + 1)) * (3 + ((U - 1) / (U + 1))^2)
      / (1 + 3 * ((U - 1) / (U + 1))^2) := by
  apply (eq_div_iff hden).2
  exact kummerCross r U _ hU hu (div_mul_cancel₀ _ hu)

theorem evenPolynomial {K : Type*} [Field K] (r v E : K)
    (hE : E = v^2) (h : r * (1 + 3 * v^2) = v * (3 + v^2)) :
    E * (3 + E)^2 - r^2 * (1 + 3 * E)^2 = 0 := by
  subst E
  have hh := congrArg (fun x : K => x^2) h
  linear_combination -(hh)

theorem derivativeCoefficient {K : Type*} [CommRing K] (a E : K) :
    E * (3 + E)^2 - a * (1 + 3 * E)^2 =
      -a + (9 - 6 * a) * E + (6 - 9 * a) * E^2 + E^3 := by ring

theorem cumulativeClip (a b : ℚ) :
    (min 0 a + (if 0 ≤ a then min 0 b else min a (b - a))) =
      min 0 (min (2 * a) b) := by
  simp only [min_def]
  split_ifs <;> linarith

theorem thirdBranchUnitOne (r u : ℚ) (_hr : 0 ≤ r) (hu : 1 ≤ u) :
    min 0 (min (2 * (r - 1)) (r + u - 2)) = min 0 (2 * r - 2) := by
  simp only [min_def]
  split_ifs <;> linarith

theorem thirdBranchOtherUnit (r : ℚ) (hr : 0 ≤ r) :
    min 0 (min (2 * (r - 1)) (r - 2)) = min 0 (r - 2) := by
  simp only [min_def]
  split_ifs <;> linarith

theorem thirdBranchOrderOne (r : ℚ) (hr : 0 ≤ r) :
    min 0 (min (2 * (r + 1 - 1)) (r + 1 - 2)) = min 0 (r - 1) := by
  simp only [min_def]
  split_ifs <;> linarith

theorem thirdBranchOrderAtLeastTwo (r t u : ℚ)
    (hr : 0 ≤ r) (ht : 2 ≤ t) (hu : 2 ≤ u) :
    min 0 (min (2 * (r + t - 1)) (r + u - 2)) = 0 := by
  simp only [min_def]
  split_ifs <;> linarith

theorem ramifiedMargin (r : ℚ) : min 0 (2 * r - 2) < r - 1 / 2 := by
  simp only [min_def]
  split_ifs <;> linarith

theorem mirroredGap (r : ℚ) (hr : 0 ≤ r) :
    min 0 (2 * r - 2) - min 0 (r - 2) = max 0 (min r (2 - r)) := by
  simp only [min_def, max_def]
  split_ifs <;> linarith

#print axioms halfShearQuotient
#print axioms kummerQuotient
#print axioms evenPolynomial
#print axioms derivativeCoefficient
#print axioms cumulativeClip
#print axioms thirdBranchUnitOne
#print axioms thirdBranchOtherUnit
#print axioms thirdBranchOrderOne
#print axioms thirdBranchOrderAtLeastTwo
#print axioms ramifiedMargin
#print axioms mirroredGap

end CP378Check
