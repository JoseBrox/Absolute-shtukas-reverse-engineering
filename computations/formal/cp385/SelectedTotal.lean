import Mathlib.Tactic.Ring

/-! CP385: the monic Bézout identity, cancellation-free recovery, and
    the coherent selected-total equalizer. Physical coefficient-ideal and
    atlas identifications are not formalized here. -/
namespace CP385

variable {R : Type*} [CommRing R]

/-- The selected-total Bézout coefficient is integral in the actual old monic order. -/
theorem monic_bezout (w : R) (hw : w ^ 7 = 6) :
    (1 + w ^ 2 + w ^ 4 + w ^ 6) * (3 * (1 + w ^ 2)) +
      2 * (-1 - 3 * (w ^ 2 + w ^ 4 + w ^ 6) - 9 * w) = 1 := by
  have h8 : w ^ 8 = 6 * w := by
    calc
      w ^ 8 = w ^ 7 * w := by ring
      _ = 6 * w := by rw [hw]
  calc
    _ = 1 + 3 * (w ^ 8 - 6 * w) := by ring
    _ = 1 := by rw [h8]; ring

/-- If the supplied first-and-sum errors satisfy the primitive relation,
    the profile half is recovered without division by 2 or by d. -/
theorem recover_selected (a b d H s : R) (hab : a * d + 2 * b = 1)
    (h : 2 * H = d * s) :
    d * (a * H + b * s) = H ∧ 2 * (a * H + b * s) = s := by
  constructor
  · calc
      d * (a * H + b * s) = a * d * H + b * (d * s) := by ring
      _ = a * d * H + b * (2 * H) := by rw [← h]
      _ = (a * d + 2 * b) * H := by ring
      _ = H := by rw [hab, one_mul]
  · calc
      2 * (a * H + b * s) = a * (2 * H) + 2 * b * s := by ring
      _ = a * (d * s) + 2 * b * s := by rw [h]
      _ = (a * d + 2 * b) * s := by ring
      _ = s := by rw [hab, one_mul]

/-- In first-and-sum coordinates the coherent selected equalizer is
    r=0 and the half is annihilated by 2 (not necessarily zero). -/
theorem coherent_equalizer (r z : R) :
    (r = 0 ∧ 2 * z - r = 0) ↔ (r = 0 ∧ 2 * z = 0) := by
  constructor
  · rintro ⟨rfl, h⟩
    exact ⟨rfl, by simpa using h⟩
  · rintro ⟨rfl, h⟩
    exact ⟨rfl, by simpa using h⟩

end CP385

#print axioms CP385.monic_bezout
#print axioms CP385.recover_selected
#print axioms CP385.coherent_equalizer
