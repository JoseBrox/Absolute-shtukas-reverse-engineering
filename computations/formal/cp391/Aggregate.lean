import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring
import Mathlib.Data.Fin.VecNotation
namespace CP391Aggregate

theorem scale_ideal {R : Type*} [CommRing R] (m : R) :
    ((∃ a : R, m = 6*a) ∧ (∃ b : R, m = 4*b)) ↔ ∃ z : R, m = 12*z := by
  constructor
  · rintro ⟨⟨a, ha⟩, ⟨b, hb⟩⟩
    refine ⟨2*a-b, ?_⟩
    linear_combination 4*ha - 3*hb
  · rintro ⟨z, rfl⟩
    exact ⟨⟨2*z, by ring⟩, ⟨3*z, by ring⟩⟩

abbrev SRecord (R : Type*) := Fin 4 → R
abbrev ARecord (R : Type*) := Fin 3 → Fin 4 → R

def Src {R : Type*} [Zero R] (M : Fin 3) (a : ARecord R) (α : SRecord R) : Prop :=
  a M = α ∧ ∀ N, N ≠ M → a N = 0

def Comp {R : Type*} (M : Fin 3) (a : ARecord R) (α : SRecord R) : Prop := a M = α

theorem mixed_hostile {R : Type*} [AddZeroClass R]
    (M N : Fin 3) (hMN : M ≠ N) (ell : ARecord R) (hN : ell N ≠ 0) :
    ∃ a : ARecord R, ∃ α : SRecord R,
      Src M a α ∧ Comp N (fun i => a i + ell i) α ∧ ¬ Comp N a α := by
  let a : ARecord R := fun i => if i = M then ell N else 0
  have ha : a N = 0 := by simp [a, Ne.symm hMN]
  refine ⟨a, ell N, ?_, ?_, ?_⟩
  · exact ⟨by simp [a], fun i hi => by simp [a, hi]⟩
  · simp [Comp, ha]
  · simpa [Comp, ha, eq_comm] using hN

theorem exact_true_mixed_zero {R : Type*} [Zero R]
    (M N : Fin 3) (hne : M ≠ N) (a : ARecord R) (α : SRecord R)
    (hs : Src M a α) (hc : Comp N a α) : α = 0 := by
  change a N = α at hc
  exact hc.symm.trans (hs.2 N (Ne.symm hne))

abbrev EdgeRecord (R : Type*) := Fin 6 → R

def Tree {R : Type*} [Zero R] (q : EdgeRecord R) : Prop :=
  q 3 = 0 ∧ q 4 = 0 ∧ q 5 = 0

def block (i : Fin 3) (b : Fin 2) : Fin 6 :=
  ![![0,5], ![1,4], ![2,3]] i b

theorem tree_blocks {R : Type*} [Zero R] (q : EdgeRecord R) :
    (∀ i : Fin 3, ∃ l : EdgeRecord R, Tree l ∧ ∀ b : Fin 2, l (block i b) = q (block i b))
      ↔ Tree q := by
  constructor
  · intro h
    obtain ⟨l0, hl0, he0⟩ := h 0
    obtain ⟨l1, hl1, he1⟩ := h 1
    obtain ⟨l2, hl2, he2⟩ := h 2
    have e0 := he0 (1 : Fin 2)
    have e1 := he1 (1 : Fin 2)
    have e2 := he2 (1 : Fin 2)
    change l0 5 = q 5 at e0
    change l1 4 = q 4 at e1
    change l2 3 = q 3 at e2
    exact ⟨e2.symm.trans hl2.1, e1.symm.trans hl1.2.1, e0.symm.trans hl0.2.2⟩
  · intro h i
    exact ⟨q,h,fun _ => rfl⟩

def Inc {R : Type*} [Ring R] (q : EdgeRecord R) : Fin 4 → R :=
  ![q 0 + q 1 + q 2, -q 0 + q 3 + q 4, -q 1 - q 3 + q 5, -q 2 - q 4 - q 5]

theorem tree_cycle_separation {R : Type*} [Ring R] (q : EdgeRecord R)
    (ht : Tree q) (hc : Inc q = 0) : q = 0 := by
  have h0 : q 0 = 0 := by
    have h := congrFun hc (1 : Fin 4)
    change -q 0 + q 3 + q 4 = 0 at h
    rw [ht.1, ht.2.1, add_zero, add_zero] at h
    exact neg_eq_zero.mp h
  have h1 : q 1 = 0 := by
    have h := congrFun hc (2 : Fin 4)
    change -q 1 - q 3 + q 5 = 0 at h
    rw [ht.1, ht.2.2, sub_zero, add_zero] at h
    exact neg_eq_zero.mp h
  have h2 : q 2 = 0 := by
    have h := congrFun hc (3 : Fin 4)
    change -q 2 - q 4 - q 5 = 0 at h
    rw [ht.2.1, ht.2.2, sub_zero, sub_zero] at h
    exact neg_eq_zero.mp h
  funext i
  fin_cases i
  · exact h0
  · exact h1
  · exact h2
  · exact ht.1
  · exact ht.2.1
  · exact ht.2.2

#print axioms scale_ideal
#print axioms mixed_hostile
#print axioms exact_true_mixed_zero
#print axioms tree_blocks
#print axioms tree_cycle_separation
end CP391Aggregate
