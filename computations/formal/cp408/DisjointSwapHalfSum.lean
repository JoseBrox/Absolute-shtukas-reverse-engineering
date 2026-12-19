import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

/-! The exact integral half-sum contradiction in CP408. The model
and the dimension/saturation assertions are established separately. -/

namespace CP408DisjointSwap

theorem halfSum_obstruction {P : Type*} [AddCommGroup P]
    (word₁ word₂ : P →+ ℤ) (a q : P →+ P) (x z h : P)
    (diag : ∀ y, q y = y → (word₁ y : ZMod 2) = word₂ y)
    (invariant : q h = h)
    (w₁a : word₁ (a z) = word₁ z) (w₂a : word₂ (a z) = word₂ z)
    (w₁q : word₁ (q x) = word₁ x) (w₂q : word₂ (q x) = word₂ x)
    (hx : (word₁ x : ZMod 2) ≠ word₂ x)
    (half : a z - z - (q x + x) = h + h) : False := by
  have H₁ := congrArg word₁ half
  have H₂ := congrArg word₂ half
  simp only [map_sub, map_add, w₁a, w₁q, w₂a, w₂q] at H₁ H₂
  have h₁ : word₁ x = -word₁ h := by omega
  have h₂ : word₂ x = -word₂ h := by omega
  apply hx
  simpa only [h₁, h₂, Int.cast_neg] using congrArg Neg.neg (diag h invariant)

#print axioms halfSum_obstruction

end CP408DisjointSwap
