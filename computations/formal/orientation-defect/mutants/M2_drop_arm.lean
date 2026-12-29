import Mathlib
/-! Mutant 2 (must fail): the middle arm `f₁ y` is removed, leaving the two-arm row
`(x, x+y)` and its reset `(x, -(x+y))` in `ℤ²`; the parity statement is kept. -/
namespace OrientationDefectMutant
open Submodule
def Lplus : Submodule ℤ (Fin 2 → ℤ) := span ℤ {![1, 1], ![0, 1]}
def Lminus : Submodule ℤ (Fin 2 → ℤ) := span ℤ {![1, -1], ![0, -1]}
theorem mem_sup_iff (v : Fin 2 → ℤ) :
    v ∈ Lplus ⊔ Lminus ↔ (2 : ℤ) ∣ v 1 - v 0 := by
  constructor
  · intro hv
    obtain ⟨a, ha, b, hb, rfl⟩ := mem_sup.mp hv
    obtain ⟨c, d, rfl⟩ := mem_span_pair.mp ha
    obtain ⟨e, f, rfl⟩ := mem_span_pair.mp hb
    exact ⟨-(e + f), by simp; ring⟩
  · rintro ⟨k, hk⟩
    refine mem_sup.mpr ⟨v - ![0, k], ?_, ![0, k], ?_, sub_add_cancel v _⟩
    · refine mem_span_pair.mpr ⟨v 0, v 1 - k - v 0, ?_⟩
      funext i; fin_cases i <;> simp <;> linarith
    · exact mem_span_pair.mpr ⟨0, -k, by funext i; fin_cases i <;> simp⟩
end OrientationDefectMutant
