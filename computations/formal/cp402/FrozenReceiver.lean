/-
CP402: unequal true/frozen literal comparison receivers.
Lean 4.34.0-rc2 with the pinned Mathlib.
No normalized weight conversion is modeled here.
-/
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Tactic.Abel

namespace CP402

variable {A : Type*} [AddCommGroup A]

/-- Difference of two valid true comparison records is zero. -/
def trueKernel (F : ℕ → AddSubgroup A) (a b c : ℕ) (u v : A) : Prop :=
  u ∈ F a ∧ u - v ∈ F b ∧ v ∈ F c

/-- Difference of two synchronized literal frozen-left records is zero. -/
def frozenKernel (F : ℕ → AddSubgroup A) (b c : ℕ) (v : A) : Prop :=
  v ∈ F b ∧ v ∈ F c

theorem mem_max {F : ℕ → AddSubgroup A} (hF : Antitone F) (a b : ℕ) (u : A) :
    u ∈ F (max a b) ↔ u ∈ F a ∧ u ∈ F b := by
  constructor
  · intro hu
    exact ⟨hF (le_max_left a b) hu, hF (le_max_right a b) hu⟩
  · rintro ⟨ha,hb⟩
    rcases le_total a b with h | h
    · simpa only [max_eq_right h] using hb
    · simpa only [max_eq_left h] using ha

theorem joint_kernel {F : ℕ → AddSubgroup A} (hF : Antitone F)
    (a b c : ℕ) (u v : A) :
    trueKernel F a b c u v ∧ frozenKernel F b c v ↔
      u ∈ F (max a b) ∧ v ∈ F (max b c) := by
  rw [mem_max hF, mem_max hF]
  constructor
  · rintro ⟨⟨ha,hd,hc⟩,hb,_⟩
    have hu := (F b).add_mem hd hb
    rw [sub_add_cancel] at hu
    exact ⟨⟨ha,hu⟩,⟨hb,hc⟩⟩
  · rintro ⟨⟨ha,hu⟩,⟨hb,hc⟩⟩
    exact ⟨⟨ha,(F b).sub_mem hu hb,hc⟩,hb,hc⟩

/-- Exact possible right-column differences after keeping the true read.
Each listed element actually has a compatible first-column lift. -/
theorem reverse_kernel {F : ℕ → AddSubgroup A} (hF : Antitone F)
    (a b c : ℕ) (v : A) :
    (∃ u : A, trueKernel F a b c u v) ↔ v ∈ F (max c (min a b)) := by
  rw [mem_max hF]
  constructor
  · rintro ⟨u,ha,hb,hc⟩
    refine ⟨hc, ?_⟩
    have hu := hF (min_le_left a b) ha
    have huv := hF (min_le_right a b) hb
    have hh := (F (min a b)).sub_mem hu huv
    have h : u - (u - v) = v := by abel
    simpa only [h] using hh
  · rintro ⟨hc,hm⟩
    rcases le_total a b with h | h
    · refine ⟨v,?_,?_,hc⟩
      · simpa only [min_eq_left h] using hm
      · simp
    · refine ⟨0,(F a).zero_mem,?_,hc⟩
      have hb : v ∈ F b := by simpa only [min_eq_right h] using hm
      simpa using (F b).neg_mem hb

theorem diagonal_true {F : ℕ → AddSubgroup A} (hF : Antitone F)
    (a b c : ℕ) (u : A) :
    trueKernel F a b c u u ↔ u ∈ F (max a c) := by
  rw [mem_max hF]
  simp [trueKernel]

theorem diagonal_frozen {F : ℕ → AddSubgroup A} (hF : Antitone F)
    (b c : ℕ) (u : A) :
    frozenKernel F b c u ↔ u ∈ F (max b c) := by
  rw [mem_max hF]
  rfl

/-- Observations in the three actual clock quotients. -/
def trueRead (F : ℕ → AddSubgroup A) (a b c : ℕ) (x y : A) :
    (A ⧸ F a) × (A ⧸ F b) × (A ⧸ F c) :=
  ⟨QuotientAddGroup.mk x, QuotientAddGroup.mk (x-y), QuotientAddGroup.mk y⟩

def frozenRead (F : ℕ → AddSubgroup A) (a b c : ℕ) (y : A) :
    (A ⧸ F a) × (A ⧸ F b) × (A ⧸ F c) :=
  ⟨0, QuotientAddGroup.mk (-y), QuotientAddGroup.mk y⟩

/-- The two columns of the exact joint receiver. -/
def highRead (F : ℕ → AddSubgroup A) (a b c : ℕ) (x y : A) :
    (A ⧸ F (max a b)) × (A ⧸ F (max b c)) :=
  ⟨QuotientAddGroup.mk x, QuotientAddGroup.mk y⟩

lemma mk_eq_mk {N : AddSubgroup A} (x y : A) :
    (QuotientAddGroup.mk x : A ⧸ N) = QuotientAddGroup.mk y ↔ x-y ∈ N := by
  rw [QuotientAddGroup.eq]
  constructor
  · intro h
    have hh := N.neg_mem h
    have he : -(-x+y) = x-y := by abel
    simpa only [he] using hh
  · intro h
    have hh := N.neg_mem h
    have he : -(x-y) = -x+y := by abel
    simpa only [he] using hh

theorem true_eq_iff (F : ℕ → AddSubgroup A) (a b c : ℕ) (x y x' y' : A) :
    trueRead F a b c x y = trueRead F a b c x' y' ↔
      trueKernel F a b c (x-x') (y-y') := by
  have he : (x-y)-(x'-y') = (x-x')-(y-y') := by abel
  simp only [trueRead, Prod.mk.injEq, mk_eq_mk, trueKernel, he]

theorem frozen_eq_iff (F : ℕ → AddSubgroup A) (a b c : ℕ) (y y' : A) :
    frozenRead F a b c y = frozenRead F a b c y' ↔ frozenKernel F b c (y-y') := by
  simp [frozenRead, mk_eq_mk, frozenKernel]

/-- The right column can vary in a true-read fiber exactly by its known
max-min cutoff. Both first-column choices are actual representatives. -/
theorem right_fiber {F : ℕ → AddSubgroup A} (hF : Antitone F)
    (a b c : ℕ) (y y' : A) :
    (∃ x x' : A, trueRead F a b c x y = trueRead F a b c x' y') ↔
      (QuotientAddGroup.mk y : A ⧸ F (max c (min a b))) = QuotientAddGroup.mk y' := by
  simp only [true_eq_iff, mk_eq_mk]
  constructor
  · rintro ⟨x,x',hx⟩
    exact (reverse_kernel hF a b c (y-y')).1 ⟨x-x',hx⟩
  · intro h
    obtain ⟨u,hu⟩ := (reverse_kernel hF a b c (y-y')).2 h
    exact ⟨u,0,by simpa using hu⟩

/-- The actual joint image identifies precisely the same representatives
as the two max-cap columns, without splitting any physical tails. -/
theorem joint_eq_iff_high_eq {F : ℕ → AddSubgroup A} (hF : Antitone F)
    (a b c : ℕ) (x y x' y' : A) :
    (trueRead F a b c x y, frozenRead F a b c y) =
      (trueRead F a b c x' y', frozenRead F a b c y') ↔
      highRead F a b c x y = highRead F a b c x' y' := by
  simp only [Prod.mk.injEq, true_eq_iff, frozen_eq_iff, highRead, mk_eq_mk]
  exact joint_kernel hF a b c (x-x') (y-y')

/-- All two-column output values are realized independently. -/
theorem high_surjective (F : ℕ → AddSubgroup A) (a b c : ℕ) :
    Function.Surjective (fun z : A × A => highRead F a b c z.1 z.2) := by
  rintro ⟨u,v⟩
  obtain ⟨x,hx⟩ := QuotientAddGroup.mk'_surjective (F (max a b)) u
  obtain ⟨y,hy⟩ := QuotientAddGroup.mk'_surjective (F (max b c)) v
  exact ⟨(x,y),Prod.ext hx hy⟩

end CP402

#print axioms CP402.joint_kernel
#print axioms CP402.reverse_kernel
#print axioms CP402.diagonal_true
#print axioms CP402.diagonal_frozen
#print axioms CP402.right_fiber
#print axioms CP402.joint_eq_iff_high_eq
#print axioms CP402.high_surjective
