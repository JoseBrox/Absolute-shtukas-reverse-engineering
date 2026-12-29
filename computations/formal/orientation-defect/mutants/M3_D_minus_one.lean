import Mathlib

/-!
# Orientation defect of sign resets: two formal checks

1. The three-arm circuit row with `r = 1`: the images of `A₊(x,y) = (x, y, x+y)` and
   `A₋(x,y) = (x, y, -(x+y))` in `ℤ³` sum to `{(u,v,w) : 2 ∣ w - u - v}`, of index 2.
2. For a coordinate sign reset `D = 1 - 2P` and a sublattice `L ⊆ ℤⁿ`:
   `P L ⊆ L → D L = L`; and if `L` is 2-saturated, `D L = L → P L ⊆ L`.
-/

namespace OrientationDefect

open Submodule

/-- Image of `A₊` (columns `e₁ + e₃`, `e₂ + e₃`). -/
def Lplus : Submodule ℤ (Fin 3 → ℤ) := span ℤ {![1, 0, 1], ![0, 1, 1]}

/-- Image of `A₋`: the third arm is reset by `-1`. -/
def Lminus : Submodule ℤ (Fin 3 → ℤ) := span ℤ {![-1, 0, -1], ![0, -1, -1]}

theorem mem_sup_iff (v : Fin 3 → ℤ) :
    v ∈ Lplus ⊔ Lminus ↔ (2 : ℤ) ∣ v 2 - v 0 - v 1 := by
  constructor
  · intro hv
    obtain ⟨a, ha, b, hb, rfl⟩ := mem_sup.mp hv
    obtain ⟨c, d, rfl⟩ := mem_span_pair.mp ha
    obtain ⟨e, f, rfl⟩ := mem_span_pair.mp hb
    exact ⟨-(e + f), by simp; ring⟩
  · rintro ⟨k, hk⟩
    refine mem_sup.mpr ⟨v - ![0, -k, k], ?_, ![0, -k, k], ?_, sub_add_cancel v _⟩
    · refine mem_span_pair.mpr ⟨v 0, v 1 + k, ?_⟩
      funext i; fin_cases i <;> simp <;> linarith
    · exact mem_span_pair.mpr ⟨0, -k, by funext i; fin_cases i <;> simp⟩

/-- The parity form whose kernel is the joint image. -/
def parity : (Fin 3 → ℤ) →+ ZMod 2 where
  toFun v := ((v 2 - v 0 - v 1 : ℤ) : ZMod 2)
  map_zero' := by simp
  map_add' v w := by simp only [Pi.add_apply]; push_cast; ring

theorem sup_eq_ker : (Lplus ⊔ Lminus).toAddSubgroup = parity.ker := by
  ext v
  rw [Submodule.mem_toAddSubgroup, mem_sup_iff, AddMonoidHom.mem_ker]
  change _ ↔ ((v 2 - v 0 - v 1 : ℤ) : ZMod 2) = 0
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd]; norm_num

/-- The joint image has index exactly 2 in `ℤ³`. -/
theorem index_sup : (Lplus ⊔ Lminus).toAddSubgroup.index = 2 := by
  rw [sup_eq_ker, AddSubgroup.index_ker]
  have hs : Function.Surjective parity := fun z => ⟨![0, 0, (z.val : ℤ)], by
    simp [parity]⟩
  rw [AddMonoidHom.range_eq_top.mpr hs, AddSubgroup.card_top, Nat.card_eq_fintype_card,
    ZMod.card]

/-- Each image alone is a proper part of the joint image (the defect is seen jointly). -/
theorem plus_ne_sup : Lplus ≠ Lplus ⊔ Lminus := by
  intro h
  have : ![1, 0, -1] ∈ Lplus := h ▸ mem_sup_right (subset_span (by simp))
  obtain ⟨c, d, hcd⟩ := mem_span_pair.mp this
  have h0 := congrFun hcd 0; have h1 := congrFun hcd 1; have h2 := congrFun hcd 2
  simp at h0 h1 h2; omega

section general

variable {n : ℕ} (N : Finset (Fin n))

/-- Coordinate projection onto `N`. -/
def P : (Fin n → ℤ) →ₗ[ℤ] (Fin n → ℤ) where
  toFun v i := if i ∈ N then v i else 0
  map_add' v w := by funext i; by_cases h : i ∈ N <;> simp [h]
  map_smul' c v := by funext i; by_cases h : i ∈ N <;> simp [h]

/-- The sign reset `D = 1 - 2P`. -/
def D : (Fin n → ℤ) →ₗ[ℤ] (Fin n → ℤ) := LinearMap.id - (2 : ℤ) • P N

theorem D_D (v : Fin n → ℤ) : D N (D N v) = v := by
  funext i; by_cases h : i ∈ N <;> simp [D, P, h]; ring

/-- Easy direction of the harmless-reset criterion: no saturation needed. -/
theorem map_D_eq_of_P_le (L : Submodule ℤ (Fin n → ℤ))
    (hP : ∀ v ∈ L, P N v ∈ L) : L.map (D N) = L := by
  have hD : ∀ v ∈ L, D N v ∈ L := fun v hv => by
    simpa [D] using L.sub_mem hv (L.smul_mem 2 (hP v hv))
  refine le_antisymm (map_le_iff_le_comap.mpr hD) fun v hv => ?_
  exact ⟨D N v, hD v hv, D_D N v⟩

/-- Converse, where saturation (here only at 2) is used. -/
theorem P_le_of_map_D_eq (L : Submodule ℤ (Fin n → ℤ))
    (hsat : ∀ v : Fin n → ℤ, (2 : ℤ) • v ∈ L → v ∈ L)
    (hDL : L.map (D N) = L) : ∀ v ∈ L, P N v ∈ L := by
  intro v hv
  have hDv : D N v ∈ L := hDL ▸ mem_map_of_mem hv
  apply hsat
  have : (2 : ℤ) • P N v = v - D N v := by simp [D]
  rw [this]; exact L.sub_mem hv hDv

end general

end OrientationDefect

#print axioms OrientationDefect.mem_sup_iff
#print axioms OrientationDefect.index_sup
#print axioms OrientationDefect.plus_ne_sup
#print axioms OrientationDefect.map_D_eq_of_P_le
#print axioms OrientationDefect.P_le_of_map_D_eq
