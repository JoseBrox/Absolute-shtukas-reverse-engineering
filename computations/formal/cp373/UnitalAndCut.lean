import Mathlib.RingTheory.Ideal.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace MarkedProductPasting
variable {R : Type*} [CommRing R]

theorem unital_class (u a x : R) (hu : u ^ 7 = (6 : R))
    (hx : x = u ^ 4 * a) :
    (∃ b c : R, (2 : R) * x = u ^ 7 * b + (2 : R) * u ^ 5 * c) ↔
      (∃ b c : R, x = u ^ 5 * b + (3 : R) * u ^ 4 * c) := by
  constructor
  · rintro ⟨b, c, hc⟩
    refine ⟨-(u ^ 2 * b) - (2 : R) * c, a, ?_⟩
    linear_combination 3 * hx - hc
  · rintro ⟨b, c, hc⟩
    refine ⟨u ^ 4 * c, b, ?_⟩
    linear_combination 2 * hc - (u ^ 4 * c) * hu

theorem two_bit_mask_condition (I7 J4 J5 : Ideal R) (hle : J5 ≤ J4)
    (a b c d : R) (hdI : d ∈ I7) (h1 : a - d ∈ J4) (h2 : b - c ∈ J4) :
    (∃ z : R, z ∈ I7 ∧ a - z ∈ J4 ∧ c - z ∈ J4 ∧
        b - z ∈ J5 ∧ d - z ∈ J5) ↔ b - d ∈ J5 := by
  constructor
  · rintro ⟨z, _, _, _, hb, hd⟩
    convert J5.sub_mem hb hd using 1; ring
  · intro hbd
    refine ⟨d, hdI, h1, ?_, hbd, ?_⟩
    · have hJ : b - d ∈ J4 := hle hbd
      convert J4.sub_mem hJ h2 using 1; ring
    · simpa only [sub_self] using J5.zero_mem

#print axioms unital_class
#print axioms two_bit_mask_condition
end MarkedProductPasting
