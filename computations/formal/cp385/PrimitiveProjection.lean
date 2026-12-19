import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CP385PrimitiveProjection

theorem primitiveResidual {A : Type*} [CommRing A] (D E P J B : A)
    (raw : E + P = 2 * J * B) :
    (D + E - 3 * J * B) + (D + P - 3 * J * B) = 2 * (D - 2 * J * B) := by
  calc
    _ = 2 * D + (E + P) - 6 * J * B := by ring
    _ = _ := by rw [raw]; ring

theorem projector {K : Type*} [Field K] (D P J : K)
    (hJ : J ≠ 0) (h2 : (2 : K) ≠ 0) :
    let B' := D / (2 * J)
    let a := (D - 2 * P) / (4 * J)
    D = 2 * J * B' ∧ P + 2 * J * a = J * B' := by
  have h4 : (4 : K) ≠ 0 := by
    have hh := mul_ne_zero h2 h2
    simpa only [show (2 : K) * 2 = 4 by ring] using hh
  dsimp only
  constructor <;> (field_simp [hJ, h2, h4] <;> ring)

theorem projectionInverseNumerator {A : Type*} [CommRing A] (u : A)
    (hU : u ^ 7 = 6) :
    (1+u^2) * ((1-u^2+u^4-u^6)*(1+6*u)+36) = 37 := by
  calc
    _ = (1-u*u^7)*(1+6*u)+36*(1+u^2) := by ring
    _ = _ := by rw [hU]; ring

theorem excessVsDistance (g c : ℚ) :
    (3/2*g^2+3*c^2)/3 ≤ g^2+c^2 ∧
      g^2+c^2 ≤ (2/3)*(3/2*g^2+3*c^2) := by
  constructor <;> nlinarith [sq_nonneg g, sq_nonneg c]

#print axioms primitiveResidual
#print axioms projector
#print axioms projectionInverseNumerator
#print axioms excessVsDistance
end CP385PrimitiveProjection
