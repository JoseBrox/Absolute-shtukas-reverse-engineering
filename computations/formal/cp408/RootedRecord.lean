import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Fin

/-! Algebra of the CP408 rooted record. The geometric pins and group
classification are not proved here. -/
namespace CP408RootRecord
open scoped BigOperators
variable {R S T D E : Type*}

def firstEndpoint (pos : S → ℕ) (s t : S) : S :=
  if pos s < pos t then s else t

theorem firstEndpoint_carry (e : S ≃ T) (pos : S → ℕ) (s t : S) :
    firstEndpoint (pos ∘ e.symm) (e s) (e t) = e (firstEndpoint pos s t) := by
  by_cases h : pos s < pos t <;> simp [firstEndpoint, h]

variable [Fintype D] [Ring R]

def highCorrection (pos : D → S → ℕ) (c : D → R) (s t : S) : R :=
  ∑ d, if pos d s < pos d t then c d + c d else 0

theorem highCorrection_twice (pos : D → S → ℕ) (c : D → R) (s t : S) :
    ∃ z : R, highCorrection pos c s t = z + z := by
  refine ⟨∑ d, if pos d s < pos d t then c d else 0, ?_⟩
  rw [← Finset.sum_add_distrib]
  unfold highCorrection
  apply Finset.sum_congr rfl
  intro d hd
  by_cases h : pos d s < pos d t <;> simp [h]

theorem highCorrection_pair (pos : D → S → ℕ) (c : D → R)
    (hinj : ∀ d, Function.Injective (pos d)) {s t : S} (hst : s ≠ t) :
    highCorrection pos c s t + highCorrection pos c t s = (∑ d, c d) + (∑ d, c d) := by
  unfold highCorrection
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro d hd
  rcases lt_or_gt_of_ne (show pos d s ≠ pos d t from fun h => hst (hinj d h)) with h | h
  · simp [h, Nat.not_lt_of_ge h.le]
  · simp [h, Nat.not_lt_of_ge h.le]

def wordRead (X : S → R) (H L : S → S → R) (s t : S) : R :=
  X s + X t + H s t + L s t + H t s + L t s

theorem rootedCorrection_preserves_word (pos : D → S → ℕ) (c : D → R)
    (X : S → R) (H L : S → S → R)
    (hinj : ∀ d, Function.Injective (pos d)) {s t : S} (hst : s ≠ t) :
    wordRead (fun i => X i - ∑ d, c d)
      (fun i j => H i j + highCorrection pos c i j) L s t = wordRead X H L s t := by
  calc
    _ = wordRead X H L s t +
        (highCorrection pos c s t + highCorrection pos c t s -
          ((∑ d, c d) + ∑ d, c d)) := by
      simp only [wordRead, sub_eq_add_neg, neg_add_rev]
      ac_rfl
    _ = _ := by rw [highCorrection_pair pos c hinj hst]; simp

theorem highCorrection_carry [Fintype E] (e : S ≃ T) (tau : D ≃ E)
    (pos : D → S → ℕ) (c : D → R) (s t : S) :
    highCorrection (fun d i => pos (tau.symm d) (e.symm i)) (c ∘ tau.symm) (e s) (e t)
      = highCorrection pos c s t := by
  simp only [highCorrection, Function.comp_apply, Equiv.symm_apply_apply]
  exact Equiv.sum_comp tau.symm (fun d => if pos d s < pos d t then c d + c d else 0)

def namedPos (d : Fin 2) (s : Fin 4) : ℕ :=
  if s = 3 then 0 else (if d = 0 then s.val else (Equiv.swap (0 : Fin 4) 1 s).val) + 1

def namedSource (d : Fin 2) : ℤ := if d = 0 then 1 else -1

theorem namedRawDisplacement : (∑ d, namedSource d) = 0 ∧
    highCorrection namedPos namedSource 0 1 = 2 ∧
    highCorrection namedPos namedSource 1 0 = -2 := by
  decide

theorem frozenEndpoint_not_carried :
    let e := Equiv.swap (0 : Fin 4) 1
    firstEndpoint Fin.val (e 0) (e 1) ≠ e (firstEndpoint Fin.val 0 1) := by
  decide

#print axioms firstEndpoint_carry
#print axioms highCorrection_twice
#print axioms highCorrection_pair
#print axioms rootedCorrection_preserves_word
#print axioms highCorrection_carry
#print axioms namedRawDisplacement
#print axioms frozenEndpoint_not_carried
end CP408RootRecord
