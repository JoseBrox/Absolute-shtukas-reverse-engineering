/-
The second conjunct of the statement in `ErdosSzemeredi.lean` follows from the first.

`ErdosSzemeredi.Statement` is `ThreeSets ∧ ManyTerms`. This file proves

    ThreeSets → ManyTerms

with the constant of the archive unchanged, and hence `Statement ↔ ThreeSets`. It also records
`ThreeSets` as a dichotomy (`dichotomy`) and as a bound for the intersection of a set of small
additive doubling with a set of small multiplicative doubling (`card_inter_lt`).

The file imports the reader's own copy of `ErdosSzemeredi.lean` from the archive
`statements_only.tar.gz` (SHA-256 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796).
That file is not redistributed here. Checked with Lean 4.34.1 and Mathlib
d13f23b723b8a846827a245b89c10fc7d3f11612; see `README.md` beside this file for the commands.
-/
import Mathlib
import ErdosSzemeredi

set_option autoImplicit false

namespace SumProductReduction

open Finset Module

open scoped Pointwise Classical

open ErdosSzemeredi ErdosSzemeredi.AbcStatement ErdosSzemeredi.Corollaries.SumProduct
  ErdosSzemeredi.Corollaries.SumProduct.ExplicitConstantsForm

/-! ### The iterated exponential -/

theorem tower_succ (k x : ℕ) : tower (k + 1) x = 2 ^ tower k x := rfl

theorem le_tower (k x : ℕ) : x ≤ tower k x := by
  induction k with
  | zero => exact le_rfl
  | succ k ih => exact ih.trans (Nat.lt_two_pow_self).le

theorem one_le_tower_succ (k x : ℕ) : 1 ≤ tower (k + 1) x := Nat.one_le_two_pow

theorem tower_add_one_le (k x : ℕ) : tower k x + 1 ≤ tower k (x + 1) := by
  induction k with
  | zero => exact le_rfl
  | succ k ih =>
    rw [tower_succ, tower_succ]
    calc 2 ^ tower k x + 1 ≤ 2 ^ tower k x + 2 ^ tower k x := by
          have := Nat.one_le_two_pow (n := tower k x); omega
      _ = 2 ^ (tower k x + 1) := by ring
      _ ≤ 2 ^ tower k (x + 1) := Nat.pow_le_pow_right (by norm_num) ih

theorem two_mul_tower_succ_le (k x : ℕ) : 2 * tower (k + 1) x ≤ tower (k + 1) (x + 1) := by
  rw [tower_succ, tower_succ]
  calc 2 * 2 ^ tower k x = 2 ^ (tower k x + 1) := by ring
    _ ≤ 2 ^ tower k (x + 1) := Nat.pow_le_pow_right (by norm_num) (tower_add_one_le k x)

/-- The step from the threshold of `ThreeSets` to the constant of `ManyTerms`. -/
theorem two_pow_mul_tower_le (h x : ℕ) (hx : h ≤ x) : 2 ^ h * tower 9 x ≤ tower 9 (x + 1) := by
  have h8 : tower 8 x + h ≤ tower 8 (x + 1) := by
    have h1 : h ≤ tower 8 x := hx.trans (le_tower 8 x)
    have h2 : 2 * tower 8 x ≤ tower 8 (x + 1) := two_mul_tower_succ_le 7 x
    omega
  calc 2 ^ h * tower 9 x = 2 ^ (tower 8 x + h) := by rw [tower_succ 8 x]; ring
    _ ≤ 2 ^ tower 8 (x + 1) := Nat.pow_le_pow_right (by norm_num) h8
    _ = tower 9 (x + 1) := (tower_succ 8 (x + 1)).symm

/-! ### Iterated sum sets and product sets -/

section Iterated

variable {F : Type} [Field F]

theorem sums_zero (A : Finset F) : sums 0 A = {0} := by
  ext x; simp [sums]

theorem prods_zero (A : Finset F) : prods 0 A = {1} := by
  ext x; simp [prods]

theorem sums_succ (k : ℕ) (A : Finset F) : sums (k + 1) A = A + sums k A := by
  ext x
  simp only [sums, Finset.mem_image, Fintype.mem_piFinset, Finset.mem_add]
  constructor
  · rintro ⟨f, hf, rfl⟩
    exact ⟨f 0, hf 0, ∑ i : Fin k, f i.succ, ⟨fun i => f i.succ, fun i => hf _, rfl⟩,
      (Fin.sum_univ_succ f).symm⟩
  · rintro ⟨a, ha, _, ⟨g, hg, rfl⟩, rfl⟩
    refine ⟨Fin.cons a g, fun i => ?_, by simp [Fin.sum_univ_succ]⟩
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa using ha
    · simpa using hg j

theorem prods_succ (k : ℕ) (A : Finset F) : prods (k + 1) A = A * prods k A := by
  ext x
  simp only [prods, Finset.mem_image, Fintype.mem_piFinset, Finset.mem_mul]
  constructor
  · rintro ⟨f, hf, rfl⟩
    exact ⟨f 0, hf 0, ∏ i : Fin k, f i.succ, ⟨fun i => f i.succ, fun i => hf _, rfl⟩,
      (Fin.prod_univ_succ f).symm⟩
  · rintro ⟨a, ha, _, ⟨g, hg, rfl⟩, rfl⟩
    refine ⟨Fin.cons a g, fun i => ?_, by simp [Fin.prod_univ_succ]⟩
    refine Fin.cases ?_ (fun j => ?_) i
    · simpa using ha
    · simpa using hg j

theorem sums_nonempty {A : Finset F} (hA : A.Nonempty) (k : ℕ) : (sums k A).Nonempty := by
  induction k with
  | zero => rw [sums_zero]; exact Finset.singleton_nonempty _
  | succ k ih => rw [sums_succ]; exact hA.add ih

theorem prods_nonempty {A : Finset F} (hA : A.Nonempty) (k : ℕ) : (prods k A).Nonempty := by
  induction k with
  | zero => rw [prods_zero]; exact Finset.singleton_nonempty _
  | succ k ih => rw [prods_succ]; exact hA.mul ih

theorem zero_notMem_prods {A : Finset F} (h0 : (0 : F) ∉ A) (k : ℕ) : (0 : F) ∉ prods k A := by
  induction k with
  | zero => rw [prods_zero]; simp
  | succ k ih =>
    rw [prods_succ, Finset.mem_mul]
    rintro ⟨a, ha, c, hc, hac⟩
    rcases mul_eq_zero.mp hac with rfl | rfl
    · exact h0 ha
    · exact ih hc

theorem card_sums_le (A : Finset F) (k : ℕ) : #(sums k A) ≤ #A ^ k := by
  induction k with
  | zero => rw [sums_zero]; simp
  | succ k ih =>
    rw [sums_succ, pow_succ']
    exact (Finset.card_add_le).trans (Nat.mul_le_mul_left _ ih)

theorem card_prods_le (A : Finset F) (k : ℕ) : #(prods k A) ≤ #A ^ k := by
  induction k with
  | zero => rw [prods_zero]; simp
  | succ k ih =>
    rw [prods_succ, pow_succ']
    exact (Finset.card_mul_le).trans (Nat.mul_le_mul_left _ ih)

theorem sums_mono {A A' : Finset F} (hsub : A' ⊆ A) (k : ℕ) : sums k A' ⊆ sums k A :=
  Finset.image_subset_image (Fintype.piFinset_subset _ _ fun _ => hsub)

theorem prods_mono {A A' : Finset F} (hsub : A' ⊆ A) (k : ℕ) : prods k A' ⊆ prods k A :=
  Finset.image_subset_image (Fintype.piFinset_subset _ _ fun _ => hsub)

/-- If `A` expands every set of at most `N` elements additively by the factor `#A * r`,
then its `k`-fold sum set has at least `(#A * r) ^ k` elements, as long as `#A ^ k ≤ N`. -/
theorem iterate_sum (A : Finset F) (N : ℕ) (r : ℝ) (hr : 0 ≤ r) (hA : A.Nonempty)
    (hexp : ∀ B : Finset F, B.Nonempty → #B ≤ N → (#A * #B : ℝ) * r < #(A + B)) :
    ∀ k : ℕ, #A ^ k ≤ N → ((#A : ℝ) * r) ^ k ≤ #(sums k A) := by
  intro k
  induction k with
  | zero => intro _; rw [sums_zero]; simp
  | succ k ih =>
    intro hk
    have hA1 : 1 ≤ #A := hA.card_pos
    have hk' : #A ^ k ≤ N := (Nat.pow_le_pow_right hA1 (Nat.le_succ k)).trans hk
    have h1 := ih hk'
    have h2 := hexp (sums k A) (sums_nonempty hA k) ((card_sums_le A k).trans hk')
    rw [sums_succ]
    have h3 : ((#A : ℝ) * r) ^ (k + 1) ≤ (#A * #(sums k A) : ℝ) * r := by
      have h0 : (0 : ℝ) ≤ (#A : ℝ) * r := mul_nonneg (Nat.cast_nonneg _) hr
      calc ((#A : ℝ) * r) ^ (k + 1) = ((#A : ℝ) * r) ^ k * ((#A : ℝ) * r) := pow_succ _ _
        _ ≤ (#(sums k A) : ℝ) * ((#A : ℝ) * r) := mul_le_mul_of_nonneg_right h1 h0
        _ = (#A * #(sums k A) : ℝ) * r := by ring
    exact h3.trans h2.le

/-- The multiplicative counterpart of `iterate_sum`. -/
theorem iterate_prod (A : Finset F) (N : ℕ) (r : ℝ) (hr : 0 ≤ r) (hA : A.Nonempty)
    (h0 : (0 : F) ∉ A)
    (hexp : ∀ C : Finset F, C.Nonempty → (0 : F) ∉ C → #C ≤ N → (#A * #C : ℝ) * r < #(A * C)) :
    ∀ k : ℕ, #A ^ k ≤ N → ((#A : ℝ) * r) ^ k ≤ #(prods k A) := by
  intro k
  induction k with
  | zero => intro _; rw [prods_zero]; simp
  | succ k ih =>
    intro hk
    have hA1 : 1 ≤ #A := hA.card_pos
    have hk' : #A ^ k ≤ N := (Nat.pow_le_pow_right hA1 (Nat.le_succ k)).trans hk
    have h1 := ih hk'
    have h2 := hexp (prods k A) (prods_nonempty hA k) (zero_notMem_prods h0 k)
      ((card_prods_le A k).trans hk')
    rw [prods_succ]
    have h3 : ((#A : ℝ) * r) ^ (k + 1) ≤ (#A * #(prods k A) : ℝ) * r := by
      have h0' : (0 : ℝ) ≤ (#A : ℝ) * r := mul_nonneg (Nat.cast_nonneg _) hr
      calc ((#A : ℝ) * r) ^ (k + 1) = ((#A : ℝ) * r) ^ k * ((#A : ℝ) * r) := pow_succ _ _
        _ ≤ (#(prods k A) : ℝ) * ((#A : ℝ) * r) := mul_le_mul_of_nonneg_right h1 h0'
        _ = (#A * #(prods k A) : ℝ) * r := by ring
    exact h3.trans h2.le

end Iterated

/-! ### The exponent count -/

/-- With `N ≤ a ^ h * T`, the loss `N ^ (-1 / (h ^ 2 * (n + 1)))` taken `h` times costs at most
`a ^ (1 / (n + 1))` and a factor `T`. -/
theorem key_real (a T N : ℝ) (h n : ℕ) (hh : 1 ≤ h) (ha : 1 ≤ a) (hT : 1 ≤ T) (hN1 : 1 ≤ N)
    (hN : N ≤ a ^ h * T) :
    a ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤
      T * (a * N ^ (-(1 / ((h : ℝ) ^ 2 * ((n : ℝ) + 1))))) ^ h := by
  have ha0 : 0 < a := lt_of_lt_of_le one_pos ha
  have hN0 : 0 < N := lt_of_lt_of_le one_pos hN1
  have hT0 : 0 < T := lt_of_lt_of_le one_pos hT
  have hh0 : (0 : ℝ) < h := by exact_mod_cast hh
  have hh1 : (1 : ℝ) ≤ h := by exact_mod_cast hh
  have hn0 : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  have hn1 : (1 : ℝ) ≤ (n : ℝ) + 1 := by linarith [(Nat.cast_nonneg n : (0 : ℝ) ≤ n)]
  set e : ℝ := 1 / ((h : ℝ) * ((n : ℝ) + 1)) with he
  have he0 : 0 ≤ e := by positivity
  have he1 : e ≤ 1 := by
    rw [he, div_le_one (by positivity)]
    nlinarith
  have hNe : 0 < N ^ e := Real.rpow_pos_of_pos hN0 e
  have h1 : (N ^ (-(1 / ((h : ℝ) ^ 2 * ((n : ℝ) + 1))))) ^ h = (N ^ e)⁻¹ := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul hN0.le, ← Real.rpow_neg hN0.le]
    congr 1
    rw [he]
    field_simp
  have h2 : N ^ e ≤ a ^ (1 / ((n : ℝ) + 1)) * T := by
    calc N ^ e ≤ (a ^ h * T) ^ e := Real.rpow_le_rpow hN0.le hN he0
      _ = (a ^ h) ^ e * T ^ e := Real.mul_rpow (by positivity) hT0.le
      _ = a ^ (1 / ((n : ℝ) + 1)) * T ^ e := by
        rw [← Real.rpow_natCast a h, ← Real.rpow_mul ha0.le]
        congr 2
        rw [he]
        field_simp
      _ ≤ a ^ (1 / ((n : ℝ) + 1)) * T := by
        have : T ^ e ≤ T := by
          calc T ^ e ≤ T ^ (1 : ℝ) := Real.rpow_le_rpow_of_exponent_le hT he1
            _ = T := Real.rpow_one T
        exact mul_le_mul_of_nonneg_left this (Real.rpow_nonneg ha0.le _)
  have hd : 0 < a ^ (1 / ((n : ℝ) + 1)) := Real.rpow_pos_of_pos ha0 _
  rw [mul_pow, h1, Real.rpow_sub ha0, Real.rpow_natCast, div_le_iff₀ hd]
  calc a ^ h = a ^ h * ((N ^ e)⁻¹ * N ^ e) := by rw [inv_mul_cancel₀ hNe.ne', mul_one]
    _ ≤ a ^ h * ((N ^ e)⁻¹ * (a ^ (1 / ((n : ℝ) + 1)) * T)) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      exact mul_le_mul_of_nonneg_left h2 (inv_nonneg.mpr hNe.le)
    _ = T * (a ^ h * (N ^ e)⁻¹) * a ^ (1 / ((n : ℝ) + 1)) := by ring

/-! ### The reduction -/

/-- `ThreeSets` as a dichotomy. At each scale `N` above the threshold, a set without zero either
expands every set of at most `N` elements additively, or expands every such set without zero
multiplicatively. -/
theorem dichotomy (hTS : ThreeSets) (d n : ℕ) (F : Type) [Field F] [NumberField F]
    (hF : finrank ℚ F ≤ d) (A : Finset F) (N : ℕ) (hA : A.Nonempty) (h0 : (0 : F) ∉ A)
    (hAN : #A ≤ N) (hN : tower 9 (10 ^ 9 * (n + 1) ^ 2 + d) ≤ N) :
    (∀ B : Finset F, B.Nonempty → #B ≤ N →
        (#A * #B : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) < #(A + B)) ∨
    (∀ C : Finset F, C.Nonempty → (0 : F) ∉ C → #C ≤ N →
        (#A * #C : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) < #(A * C)) := by
  by_cases hI : ∀ B : Finset F, B.Nonempty → #B ≤ N →
      (#A * #B : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) < #(A + B)
  · exact Or.inl hI
  · right
    obtain ⟨B, hB, hBN, hBbad⟩ : ∃ B : Finset F, B.Nonempty ∧ #B ≤ N ∧
        (#(A + B) : ℝ) ≤ (#A * #B : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) := by
      by_contra hcon
      exact hI fun B hB hBN => lt_of_not_ge fun hle => hcon ⟨B, hB, hBN, hle⟩
    intro C hC hC0 hCN
    rcases hTS d n F hF A B C N hA hB hC h0 hC0 hAN hBN hCN hN with h1 | h2
    · exact absurd h1 (not_lt.mpr hBbad)
    · exact h2

/-- Under `ThreeSets`, a set `P` with `#(P + P) ≤ K * #P` and a set `C` without zero with
`#(C * C) ≤ K * #C`, each with at most `N` elements, share fewer than `K * N ^ (1 / (n + 1))`
elements. With `P = C = A` this is the two-fold sum-product inequality. -/
theorem card_inter_lt (hTS : ThreeSets) (d n : ℕ) (F : Type) [Field F] [NumberField F]
    (hF : finrank ℚ F ≤ d) (P C : Finset F) (N : ℕ) (K : ℝ) (hC0 : (0 : F) ∉ C)
    (hPN : #P ≤ N) (hCN : #C ≤ N) (hN : tower 9 (10 ^ 9 * (n + 1) ^ 2 + d) ≤ N)
    (hne : (P ∩ C).Nonempty)
    (hP : (#(P + P) : ℝ) ≤ K * #P) (hC : (#(C * C) : ℝ) ≤ K * #C) :
    (#(P ∩ C) : ℝ) < K * (N : ℝ) ^ (1 / ((n : ℝ) + 1)) := by
  have hAP : P ∩ C ⊆ P := Finset.inter_subset_left
  have hAC : P ∩ C ⊆ C := Finset.inter_subset_right
  have hPne : P.Nonempty := hne.mono hAP
  have hCne : C.Nonempty := hne.mono hAC
  have hA0 : (0 : F) ∉ P ∩ C := fun h => hC0 (hAC h)
  have hAN : #(P ∩ C) ≤ N := (Finset.card_le_card hAP).trans hPN
  have hN0 : (0 : ℝ) < N := by
    have : 1 ≤ N := (one_le_tower_succ 8 _).trans hN
    exact_mod_cast this
  have hpow : (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) * (N : ℝ) ^ (1 / ((n : ℝ) + 1)) = 1 := by
    rw [← Real.rpow_add hN0]; simp
  have hNδ : 0 < (N : ℝ) ^ (1 / ((n : ℝ) + 1)) := Real.rpow_pos_of_pos hN0 _
  have fin : ∀ X : ℝ, 0 < X →
      (#(P ∩ C) * X : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) < K * X →
      (#(P ∩ C) : ℝ) < K * (N : ℝ) ^ (1 / ((n : ℝ) + 1)) := by
    intro X hX hlt
    have h1 : (#(P ∩ C) : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) < K := by
      refine lt_of_mul_lt_mul_right ?_ hX.le
      calc (#(P ∩ C) : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) * X
          = (#(P ∩ C) * X : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) := by ring
        _ < K * X := hlt
    calc (#(P ∩ C) : ℝ)
        = (#(P ∩ C) : ℝ) *
            ((N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) * (N : ℝ) ^ (1 / ((n : ℝ) + 1))) := by
          rw [hpow, mul_one]
      _ = (#(P ∩ C) : ℝ) * (N : ℝ) ^ (-(1 / ((n : ℝ) + 1))) *
            (N : ℝ) ^ (1 / ((n : ℝ) + 1)) := by ring
      _ < K * (N : ℝ) ^ (1 / ((n : ℝ) + 1)) := mul_lt_mul_of_pos_right h1 hNδ
  rcases hTS d n F hF (P ∩ C) P C N hne hPne hCne hA0 hC0 hAN hPN hCN hN with h1 | h2
  · have hle : (#(P ∩ C + P) : ℝ) ≤ K * #P :=
      le_trans (by exact_mod_cast Finset.card_le_card (Finset.add_subset_add_right hAP)) hP
    exact fin (#P) (by exact_mod_cast hPne.card_pos) (lt_of_lt_of_le h1 hle)
  · have hle : (#(P ∩ C * C) : ℝ) ≤ K * #C :=
      le_trans (by exact_mod_cast Finset.card_le_card (Finset.mul_subset_mul_right hAC)) hC
    exact fin (#C) (by exact_mod_cast hCne.card_pos) (lt_of_lt_of_le h2 hle)

/-- `ThreeSets` gives the `h`-fold inequality for sets without zero, with the threshold of
`ThreeSets` at the parameter `h ^ 2 * (n + 1) - 1` as the constant. -/
theorem core (hTS : ThreeSets) (h d n : ℕ) (hh : 1 ≤ h) (F : Type) [Field F] [NumberField F]
    (hF : finrank ℚ F ≤ d) (A : Finset F) (hA : A.Nonempty) (h0 : (0 : F) ∉ A) :
    (#A : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤
      (tower 9 (10 ^ 9 * h ^ 4 * (n + 1) ^ 2 + d) : ℕ) *
        max (#(sums h A) : ℝ) (#(prods h A) : ℝ) := by
  obtain ⟨m, hm⟩ : ∃ m : ℕ, m + 1 = h ^ 2 * (n + 1) :=
    ⟨h ^ 2 * (n + 1) - 1, Nat.sub_add_cancel (Nat.mul_pos (pow_pos hh 2) n.succ_pos)⟩
  have hmR : (m : ℝ) + 1 = (h : ℝ) ^ 2 * ((n : ℝ) + 1) := by exact_mod_cast hm
  set T : ℕ := tower 9 (10 ^ 9 * h ^ 4 * (n + 1) ^ 2 + d) with hTdef
  have hT1 : 1 ≤ T := one_le_tower_succ 8 _
  have hA1 : 1 ≤ #A := hA.card_pos
  have hAh : 1 ≤ #A ^ h := Nat.one_le_pow _ _ hA1
  set N : ℕ := max (#A ^ h) T with hNdef
  have hTN : tower 9 (10 ^ 9 * (m + 1) ^ 2 + d) ≤ N := by
    have : 10 ^ 9 * (m + 1) ^ 2 + d = 10 ^ 9 * h ^ 4 * (n + 1) ^ 2 + d := by rw [hm]; ring
    rw [this]
    exact le_max_right _ _
  have hAN : #A ≤ N :=
    (Nat.le_self_pow (Nat.pos_iff_ne_zero.mp hh) _).trans (le_max_left _ _)
  have hN1 : 1 ≤ N := hT1.trans (le_max_right _ _)
  have hNle : N ≤ #A ^ h * T :=
    max_le (Nat.le_mul_of_pos_right _ hT1) (Nat.le_mul_of_pos_left _ hAh)
  set r : ℝ := (N : ℝ) ^ (-(1 / ((m : ℝ) + 1))) with hrdef
  have hr0 : 0 ≤ r := Real.rpow_nonneg (Nat.cast_nonneg _) _
  -- the exponent count, in terms of `r`
  have hkey : (#A : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤ (T : ℝ) * ((#A : ℝ) * r) ^ h := by
    have := key_real (#A : ℝ) (T : ℝ) (N : ℝ) h n hh (by exact_mod_cast hA1)
      (by exact_mod_cast hT1) (by exact_mod_cast hN1) (by exact_mod_cast hNle)
    rw [hrdef, hmR]
    exact this
  have hT0 : (0 : ℝ) ≤ (T : ℝ) := Nat.cast_nonneg _
  rcases dichotomy hTS d m F hF A N hA h0 hAN hTN with hI | hII
  · have h1 := iterate_sum A N r hr0 hA hI h (le_max_left _ _)
    calc (#A : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤ (T : ℝ) * ((#A : ℝ) * r) ^ h := hkey
      _ ≤ (T : ℝ) * (#(sums h A) : ℝ) := mul_le_mul_of_nonneg_left h1 hT0
      _ ≤ (T : ℝ) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ) :=
        mul_le_mul_of_nonneg_left (le_max_left _ _) hT0
  · have h1 := iterate_prod A N r hr0 hA h0 hII h (le_max_left _ _)
    calc (#A : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤ (T : ℝ) * ((#A : ℝ) * r) ^ h := hkey
      _ ≤ (T : ℝ) * (#(prods h A) : ℝ) := mul_le_mul_of_nonneg_left h1 hT0
      _ ≤ (T : ℝ) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ) :=
        mul_le_mul_of_nonneg_left (le_max_right _ _) hT0

/-- **The second conjunct of `ErdosSzemeredi.Statement` follows from the first**, with the
constant of the archive. -/
theorem manyTerms_of_threeSets (hTS : ThreeSets) : ManyTerms := by
  intro h d n hh F _ _ hF A hA
  have hh1 : 1 ≤ h := by omega
  set X : ℕ := 10 ^ 9 * h ^ 4 * (n + 1) ^ 2 + d with hX
  have hhX : h ≤ X := by
    have h4 : h ≤ h ^ 4 := Nat.le_self_pow (by norm_num) h
    have h5 : h ^ 4 ≤ 10 ^ 9 * h ^ 4 * (n + 1) ^ 2 := by
      calc h ^ 4 = 1 * h ^ 4 * 1 := by ring
        _ ≤ 10 ^ 9 * h ^ 4 * (n + 1) ^ 2 :=
          Nat.mul_le_mul (Nat.mul_le_mul (by norm_num) le_rfl) (Nat.one_le_pow _ _ n.succ_pos)
    omega
  have hc : 2 ^ h * tower 9 X ≤ tower 9 (X + 1) := two_pow_mul_tower_le h X hhX
  have hcR : (2 : ℝ) ^ h * (tower 9 X : ℕ) ≤ (tower 9 (X + 1) : ℕ) := by exact_mod_cast hc
  have hs1 : (1 : ℝ) ≤ (#(sums h A) : ℝ) := by exact_mod_cast (sums_nonempty hA h).card_pos
  have hmax0 : (0 : ℝ) ≤ max (#(sums h A) : ℝ) (#(prods h A) : ℝ) :=
    le_max_of_le_left (Nat.cast_nonneg _)
  have hexp0 : (0 : ℝ) ≤ (h : ℝ) - 1 / ((n : ℝ) + 1) := by
    have h1 : 1 / ((n : ℝ) + 1) ≤ 1 := by
      rw [div_le_one (by positivity)]
      linarith [(Nat.cast_nonneg n : (0 : ℝ) ≤ n)]
    have h2 : (1 : ℝ) ≤ h := by exact_mod_cast hh1
    linarith
  have hexph : (h : ℝ) - 1 / ((n : ℝ) + 1) ≤ h := by
    have : (0 : ℝ) ≤ 1 / ((n : ℝ) + 1) := by positivity
    linarith
  show (#A : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤
    (tower 9 (X + 1) : ℕ) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ)
  by_cases hA' : (A.erase 0).Nonempty
  · -- remove zero, apply `core`, and pay a factor `2 ^ h`
    have hcore := core hTS h d n hh1 F hF (A.erase 0) hA' (Finset.notMem_erase 0 A)
    have hsub : A.erase 0 ⊆ A := Finset.erase_subset 0 A
    have hs : (#(sums h (A.erase 0)) : ℝ) ≤ #(sums h A) := by
      exact_mod_cast Finset.card_le_card (sums_mono hsub h)
    have hp : (#(prods h (A.erase 0)) : ℝ) ≤ #(prods h A) := by
      exact_mod_cast Finset.card_le_card (prods_mono hsub h)
    have hcard : (#A : ℝ) ≤ 2 * #(A.erase 0) := by
      have h1 : #A - 1 ≤ #(A.erase 0) := Finset.pred_card_le_card_erase
      have h2 : 1 ≤ #(A.erase 0) := hA'.card_pos
      have h3 : #A ≤ 2 * #(A.erase 0) := by omega
      exact_mod_cast h3
    have ha'0 : (0 : ℝ) ≤ (#(A.erase 0) : ℝ) := Nat.cast_nonneg _
    have hT0 : (0 : ℝ) ≤ ((tower 9 X : ℕ) : ℝ) := Nat.cast_nonneg _
    calc (#A : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1))
        ≤ (2 * (#(A.erase 0) : ℝ)) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) :=
          Real.rpow_le_rpow (Nat.cast_nonneg _) hcard hexp0
      _ = (2 : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) *
            (#(A.erase 0) : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) :=
          Real.mul_rpow (by norm_num) ha'0
      _ ≤ (2 : ℝ) ^ h * (#(A.erase 0) : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) := by
          apply mul_le_mul_of_nonneg_right _ (Real.rpow_nonneg ha'0 _)
          calc (2 : ℝ) ^ ((h : ℝ) - 1 / ((n : ℝ) + 1)) ≤ (2 : ℝ) ^ (h : ℝ) :=
                Real.rpow_le_rpow_of_exponent_le (by norm_num) hexph
            _ = (2 : ℝ) ^ h := Real.rpow_natCast 2 h
      _ ≤ (2 : ℝ) ^ h * ((tower 9 X : ℕ) *
            max (#(sums h (A.erase 0)) : ℝ) (#(prods h (A.erase 0)) : ℝ)) :=
          mul_le_mul_of_nonneg_left hcore (by positivity)
      _ ≤ (2 : ℝ) ^ h * ((tower 9 X : ℕ) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ)) := by
          apply mul_le_mul_of_nonneg_left _ (by positivity)
          exact mul_le_mul_of_nonneg_left (max_le_max hs hp) hT0
      _ = ((2 : ℝ) ^ h * (tower 9 X : ℕ)) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ) := by ring
      _ ≤ (tower 9 (X + 1) : ℕ) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ) :=
          mul_le_mul_of_nonneg_right hcR hmax0
  · -- `A = {0}`
    have hemp : A.erase 0 = ∅ := Finset.not_nonempty_iff_eq_empty.mp hA'
    have h1 : #A ≤ 1 := by
      have := Finset.pred_card_le_card_erase (s := A) (a := (0 : F))
      rw [hemp, Finset.card_empty] at this
      omega
    have hA1 : #A = 1 := le_antisymm h1 hA.card_pos
    have hc1 : (1 : ℝ) ≤ ((tower 9 (X + 1) : ℕ) : ℝ) := by
      exact_mod_cast one_le_tower_succ 8 (X + 1)
    rw [hA1, Nat.cast_one, Real.one_rpow]
    calc (1 : ℝ) = 1 * 1 := by ring
      _ ≤ (tower 9 (X + 1) : ℕ) * max (#(sums h A) : ℝ) (#(prods h A) : ℝ) :=
        mul_le_mul hc1 (le_max_of_le_left hs1) zero_le_one (by positivity)

/-- The whole statement of `ErdosSzemeredi.lean` is equivalent to its first conjunct. -/
theorem statement_iff_threeSets : ErdosSzemeredi.Statement ↔ ThreeSets :=
  ⟨fun hS => hS.1, fun hTS => ⟨hTS, manyTerms_of_threeSets hTS⟩⟩

/-- info: 'SumProductReduction.manyTerms_of_threeSets' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms manyTerms_of_threeSets

/-- info: 'SumProductReduction.statement_iff_threeSets' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms statement_iff_threeSets

/-- info: 'SumProductReduction.card_inter_lt' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in
#print axioms card_inter_lt

end SumProductReduction
