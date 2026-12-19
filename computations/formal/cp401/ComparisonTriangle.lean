/-
CP401 signed comparison triangle on an actual relative fiber.
Lean 4.34.0-rc2 with pinned Mathlib.
This is the additive/monic-cap calculation, not the physical slot-placement proof.
-/
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Tactic.Abel

namespace CP401

variable {A : Type*} [AddCommGroup A]

/-- Short total and the two independently marked incident long references. -/
structure Potentials (A : Type*) where
  short : A
  left : A
  right : A

def leftTag (q : Potentials A) : A := q.left - q.short
def longTag (q : Potentials A) : A := q.left - q.right
def rightTag (q : Potentials A) : A := q.right - q.short

theorem signed_sum (q : Potentials A) :
    leftTag q - longTag q - rightTag q = 0 := by
  dsimp [leftTag, longTag, rightTag]
  abel

theorem triple_image (d e r : A) :
    (∃ q : Potentials A, leftTag q = d ∧ longTag q = e ∧ rightTag q = r) ↔
       d-e-r = 0 := by
  constructor
  · rintro ⟨q,hd,he,hr⟩
    rw [← hd,← he,← hr]
    exact signed_sum q
  · intro h
    refine ⟨⟨0,d,r⟩,by simp [leftTag],?_,by simp [rightTag]⟩
    dsimp [longTag]
    apply sub_eq_zero.mp
    calc
      d-r-e = d-e-r := by abel
      _ = 0 := h

/-- Each pair of comparison observations has an actual representative. -/
def Pairwise (d e r : A) : Prop :=
  (∃ q : Potentials A, leftTag q = d ∧ longTag q = e) ∧
  (∃ q : Potentials A, leftTag q = d ∧ rightTag q = r) ∧
  (∃ q : Potentials A, longTag q = e ∧ rightTag q = r)

theorem each_pair_lifts (d e r : A) : Pairwise d e r := by
  refine ⟨⟨⟨0,d,d-e⟩,?_,?_⟩, ⟨⟨0,d,r⟩,?_,?_⟩,
          ⟨⟨0,e+r,r⟩,?_,?_⟩⟩
  · simp [leftTag]
  · dsimp [longTag]
    abel
  · simp [leftTag]
  · simp [rightTag]
  · dsimp [longTag]
    abel
  · simp [rightTag]

theorem obstruction (t : A) (ht : t ≠ 0) :
    Pairwise 0 0 t ∧
      ¬ (∃ q : Potentials A, leftTag q = 0 ∧ longTag q = 0 ∧ rightTag q = t) := by
  refine ⟨each_pair_lifts 0 0 t,?_⟩
  intro h
  have hh : -t = 0 := by simpa using (triple_image (0 : A) 0 t).1 h
  exact ht (neg_eq_zero.mp hh)

theorem exists_obstruction [Nontrivial A] :
    ∃ t : A, Pairwise 0 0 t ∧
      ¬ (∃ q : Potentials A, leftTag q = 0 ∧ longTag q = 0 ∧ rightTag q = t) := by
  obtain ⟨t,ht⟩ := exists_ne (0 : A)
  exact ⟨t,obstruction t ht⟩

/-- Under old F, the two long references themselves agree. -/
def SameReferencePairwise (d e r : A) : Prop :=
  (∃ q : Potentials A, q.left=q.right ∧ leftTag q=d ∧ longTag q=e) ∧
  (∃ q : Potentials A, q.left=q.right ∧ leftTag q=d ∧ rightTag q=r) ∧
  (∃ q : Potentials A, q.left=q.right ∧ longTag q=e ∧ rightTag q=r)

theorem same_reference_pairwise_glues (d e r : A)
    (h : SameReferencePairwise d e r) :
    ∃ q : Potentials A, q.left=q.right ∧ leftTag q=d ∧ longTag q=e ∧ rightTag q=r := by
  obtain ⟨⟨q₁,h₁,_,he⟩,⟨q₂,h₂,hd,hr⟩,_⟩ := h
  have he0 : e=0 := by rw [← he]; simp [longTag,h₁]
  have hdr : d=r := by rw [← hd,← hr]; simp [leftTag,rightTag,h₂]
  refine ⟨⟨0,d,d⟩,rfl,?_,?_,?_⟩
  · simp [leftTag]
  · simp [longTag,he0]
  · simp [rightTag,hdr]

def AtCap (F : ℕ → AddSubgroup A) (N : ℕ) (u v : A) : Prop :=
  u-v ∈ F N

/-- Three independent observation caps leave precisely the signed relation
in the lowest of the three. Construction adjusts only a lowest-cap lift. -/
theorem clipped_image {F : ℕ → AddSubgroup A} (ant : Antitone F)
    (a b c : ℕ) (d e r : A) :
    (∃ q : Potentials A,
      AtCap F a (leftTag q) d ∧
      AtCap F b (longTag q) e ∧ AtCap F c (rightTag q) r) ↔
       d-e-r ∈ F (min a (min b c)) := by
  unfold AtCap
  constructor
  · rintro ⟨q,hd,he,hr⟩
    let m := min a (min b c)
    have hda : leftTag q-d ∈ F m := ant (min_le_left _ _) hd
    have heb : longTag q-e ∈ F m := ant (le_trans (min_le_right _ _) (min_le_left _ _)) he
    have hrc : rightTag q-r ∈ F m := ant (le_trans (min_le_right _ _) (min_le_right _ _)) hr
    have h := (F m).add_mem ((F m).add_mem ((F m).neg_mem hda) heb) hrc
    have calc_id :
        -(leftTag q-d) + (longTag q-e) + (rightTag q-r) =
          d-e-r - (leftTag q-longTag q-rightTag q) := by abel
    simpa only [calc_id,signed_sum,sub_zero] using h
  · intro h
    by_cases ha : a ≤ min b c
    · have h' : d-e-r ∈ F a := by simpa only [min_eq_left ha] using h
      refine ⟨⟨0,e+r,r⟩,?_,?_,?_⟩
      · have hh : e+r-0-d = -(d-e-r) := by abel
        rw [leftTag]
        change e+r-0-d ∈ F a
        rw [hh]
        exact (F a).neg_mem h'
      · have hh : e+r-r-e = 0 := by abel
        change e+r-r-e ∈ F b
        rw [hh]
        exact (F b).zero_mem
      · simp [rightTag]
    · have hmin : min b c ≤ a := le_of_lt (lt_of_not_ge ha)
      rw [min_eq_right hmin] at h
      rcases le_total b c with hb | hc
      · have h' : d-e-r ∈ F b := by simpa only [min_eq_left hb] using h
        refine ⟨⟨0,d,r⟩,by simp [leftTag],?_,by simp [rightTag]⟩
        have hh : d-r-e = d-e-r := by abel
        change d-r-e ∈ F b
        simpa only [hh] using h'
      · have h' : d-e-r ∈ F c := by simpa only [min_eq_right hc] using h
        refine ⟨⟨0,d,d-e⟩,by simp [leftTag],?_,?_⟩
        · have hh : d-(d-e)-e=0 := by abel
          change d-(d-e)-e ∈ F b
          rw [hh]
          exact (F b).zero_mem
        · simpa only [rightTag,sub_zero] using h'

/-- A nonzero phase class is already enough for the actual finite witness
when all three retained comparison lanes have the same cap. -/
theorem capped_obstruction {F : ℕ → AddSubgroup A} (ant : Antitone F)
    (N : ℕ) (t : A) (ht : t ∉ F N) :
    Pairwise 0 0 t ∧
      ¬ (∃ q : Potentials A, AtCap F N (leftTag q) 0 ∧
        AtCap F N (longTag q) 0 ∧ AtCap F N (rightTag q) t) := by
  refine ⟨each_pair_lifts 0 0 t,?_⟩
  intro h
  have hn : -t ∈ F N := by
    simpa using (clipped_image ant N N N (0 : A) 0 t).1 h
  exact ht (by simpa using (F N).neg_mem hn)

end CP401

#print axioms CP401.signed_sum
#print axioms CP401.triple_image
#print axioms CP401.each_pair_lifts
#print axioms CP401.obstruction
#print axioms CP401.same_reference_pairwise_glues
#print axioms CP401.clipped_image
#print axioms CP401.capped_obstruction
