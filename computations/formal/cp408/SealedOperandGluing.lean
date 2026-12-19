/-
CP408 sealed operand contributions: exact gluing and sharp witness degree.
Lean 4.34.0-rc2 with pinned Mathlib.
This verifies the additive gluing logic after projection to one drift lane.
It does not formalize the physical chart, masks, powers of U, or product provenance.
-/
import Mathlib.Algebra.Group.Subgroup.Lattice
import Mathlib.Data.Finset.Card
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.FinCases

namespace CP408

/-- A request may seal either of the two product contributions, or read
their common required sum. A seal requires that contribution to be zero. -/
structure Request where
  sealLeft : Bool
  sealRight : Bool
  readSum : Bool

variable {A : Type*} [AddMonoid A]
variable {ι : Type*}

def Holds (r : Request) (target x y : A) : Prop :=
  (r.sealLeft = true → x = 0) ∧
  (r.sealRight = true → y = 0) ∧
  (r.readSum = true → x + y = target)

def LiftOn (r : ι → Request) (target : A) (s : Finset ι) : Prop :=
  ∃ x y : A, ∀ i ∈ s, Holds (r i) target x y

/-- A common lift fails only when one stage seals each operand and some
stage requests a nonzero sum. These stages need not be distinct. -/
theorem liftOn_iff (r : ι → Request) (target : A) (s : Finset ι) :
    LiftOn r target s ↔
      ((∃ i ∈ s, (r i).sealLeft = true) →
       (∃ i ∈ s, (r i).sealRight = true) →
       (∃ i ∈ s, (r i).readSum = true) → target = 0) := by
  constructor
  · rintro ⟨x, y, h⟩ ⟨i, hi, hL⟩ ⟨j, hj, hR⟩ ⟨k, hk, hS⟩
    have hx : x = 0 := (h i hi).1 hL
    have hy : y = 0 := (h j hj).2.1 hR
    simpa [hx, hy] using ((h k hk).2.2 hS).symm
  · intro h
    classical
    by_cases hL : ∃ i ∈ s, (r i).sealLeft = true
    · by_cases hR : ∃ i ∈ s, (r i).sealRight = true
      · refine ⟨0, 0, ?_⟩
        intro i hi
        exact ⟨fun _ => rfl, fun _ => rfl, fun hs => by
          simp [h hL hR ⟨i, hi, hs⟩]⟩
      · refine ⟨0, target, ?_⟩
        intro i hi
        exact ⟨fun _ => rfl, fun hs => (hR ⟨i, hi, hs⟩).elim, fun _ => zero_add _⟩
    · refine ⟨target, 0, ?_⟩
      intro i hi
      exact ⟨fun hs => (hL ⟨i, hi, hs⟩).elim, fun _ => rfl, fun _ => add_zero _⟩

private theorem failingSeals {r : ι → Request} {target : A} {s : Finset ι}
    (h : ¬ LiftOn r target s) :
    (∃ i ∈ s, (r i).sealLeft = true) ∧
    (∃ i ∈ s, (r i).sealRight = true) ∧
    (∃ i ∈ s, (r i).readSum = true) ∧ target ≠ 0 := by
  classical
  simpa only [not_imp] using (mt (liftOn_iff r target s).2 h)

/-- Three requests always witness a failure. The later finite example
shows that two do not suffice in general. -/
theorem obstruction_has_three_witnesses
    {r : ι → Request} {target : A} {s : Finset ι}
    (h : ¬ LiftOn r target s) :
    ∃ t : Finset ι, t ⊆ s ∧ t.card ≤ 3 ∧ ¬ LiftOn r target t := by
  classical
  obtain ⟨⟨i, hi, hL⟩, ⟨j, hj, hR⟩, ⟨k, hk, hS⟩, hne⟩ := failingSeals h
  refine ⟨{i, j, k}, Finset.insert_subset_iff.mpr
    ⟨hi, Finset.insert_subset_iff.mpr ⟨hj, Finset.singleton_subset_iff.mpr hk⟩⟩,
    Finset.card_le_three, ?_⟩
  intro hlift
  apply hne
  exact (liftOn_iff r target {i, j, k}).1 hlift
    ⟨i, by simp, hL⟩ ⟨j, by simp, hR⟩ ⟨k, by simp, hS⟩

/-- If every request reads the same sum, the two stages which seal the
two operands already witness failure. -/
theorem obstruction_has_two_when_each_reads
    {r : ι → Request} {target : A} {s : Finset ι}
    (hr : ∀ i ∈ s, (r i).readSum = true) (h : ¬ LiftOn r target s) :
    ∃ t : Finset ι, t ⊆ s ∧ t.card ≤ 2 ∧ ¬ LiftOn r target t := by
  classical
  obtain ⟨⟨i, hi, hL⟩, ⟨j, hj, hR⟩, _, hne⟩ := failingSeals h
  refine ⟨{i, j}, Finset.insert_subset_iff.mpr
    ⟨hi, Finset.singleton_subset_iff.mpr hj⟩, Finset.card_le_two, ?_⟩
  intro hlift
  apply hne
  exact (liftOn_iff r target {i, j}).1 hlift
    ⟨i, by simp, hL⟩ ⟨j, by simp, hR⟩ ⟨i, by simp, hr i hi⟩

/-- The first request seals only the left operand, the second seals only
the right, and the third only asks to retain the target sum. -/
def hostile (i : Fin 3) : Request :=
  if i = 0 then ⟨true, false, false⟩
  else if i = 1 then ⟨false, true, false⟩
  else ⟨false, false, true⟩

private theorem hostile_left (i : Fin 3) : (hostile i).sealLeft = true ↔ i = 0 := by
  fin_cases i <;> decide

private theorem hostile_right (i : Fin 3) : (hostile i).sealRight = true ↔ i = 1 := by
  fin_cases i <;> decide

private theorem hostile_sum (i : Fin 3) : (hostile i).readSum = true ↔ i = 2 := by
  fin_cases i <;> decide

theorem sharp_witness_degree (target : A) (hnt : target ≠ 0) :
    ¬ LiftOn hostile target Finset.univ ∧
      ∀ s : Finset (Fin 3), s.card ≤ 2 → LiftOn hostile target s := by
  constructor
  · intro hlift
    exact hnt ((liftOn_iff hostile target Finset.univ).1 hlift
      ⟨0, Finset.mem_univ _, by decide⟩
      ⟨1, Finset.mem_univ _, by decide⟩
      ⟨2, Finset.mem_univ _, by decide⟩)
  · intro s hs
    apply (liftOn_iff hostile target s).2
    rintro ⟨i, hi, hL⟩ ⟨j, hj, hR⟩ ⟨k, hk, hS⟩
    rw [(hostile_left i).1 hL] at hi
    rw [(hostile_right j).1 hR] at hj
    rw [(hostile_sum k).1 hS] at hk
    have hsub : (Finset.univ : Finset (Fin 3)) ⊆ s := by
      intro x _
      fin_cases x
      · exact hi
      · exact hj
      · exact hk
    have hc : 3 ≤ s.card := by simpa using Finset.card_le_card hsub
    exact (by omega : False).elim

/-- Concrete nonzero target in one finite residue component. -/
theorem zmod2_hostile :
    ¬ LiftOn hostile (1 : ZMod 2) Finset.univ ∧
      ∀ s : Finset (Fin 3), s.card ≤ 2 → LiftOn hostile (1 : ZMod 2) s :=
  sharp_witness_degree 1 (by decide)

/-- The three pairs are witnessed by (0,0), (0,1), and (1,0). -/
theorem zmod2_pair_witnesses :
    (Holds (hostile 0) (1 : ZMod 2) 0 0 ∧ Holds (hostile 1) (1 : ZMod 2) 0 0) ∧
    (Holds (hostile 0) (1 : ZMod 2) 0 1 ∧ Holds (hostile 2) (1 : ZMod 2) 0 1) ∧
    (Holds (hostile 1) (1 : ZMod 2) 1 0 ∧ Holds (hostile 2) (1 : ZMod 2) 1 0) := by
  simp [Holds, hostile]

section Restricted

variable {G : Type*} [AddCommGroup G]

/-- Retain the original allowed subgroup, intersected with the zero
constraint from each stage which seals this operand. -/
def available (H : AddSubgroup G) (bit : ι → Bool) (s : Finset ι) :
    AddSubgroup G where
  carrier := {x | x ∈ H ∧ ∀ i ∈ s, bit i = true → x = 0}
  zero_mem' := ⟨H.zero_mem, fun _ _ _ => rfl⟩
  add_mem' := by
    rintro x y ⟨hx, hx0⟩ ⟨hy, hy0⟩
    refine ⟨H.add_mem hx hy, ?_⟩
    intro i hi hb
    simp [hx0 i hi hb, hy0 i hi hb]
  neg_mem' := by
    rintro x ⟨hx, hx0⟩
    refine ⟨H.neg_mem hx, ?_⟩
    intro i hi hb
    simp [hx0 i hi hb]

theorem mem_available (x : G) (H : AddSubgroup G) (bit : ι → Bool) (s : Finset ι) :
    x ∈ available H bit s ↔ x ∈ H ∧ ∀ i ∈ s, bit i = true → x = 0 :=
  Iff.rfl

theorem available_eq_bot (H : AddSubgroup G) (bit : ι → Bool) (s : Finset ι)
    (h : ∃ i ∈ s, bit i = true) : available H bit s = ⊥ := by
  obtain ⟨i, hi, hb⟩ := h
  ext x
  rw [mem_available, AddSubgroup.mem_bot]
  constructor
  · intro hx
    exact hx.2 i hi hb
  · rintro rfl
    exact ⟨H.zero_mem, fun _ _ _ => rfl⟩

theorem available_eq_self (H : AddSubgroup G) (bit : ι → Bool) (s : Finset ι)
    (h : ¬ ∃ i ∈ s, bit i = true) : available H bit s = H := by
  ext x
  rw [mem_available]
  constructor
  · exact And.left
  · intro hx
    exact ⟨hx, fun i hi hb => (h ⟨i, hi, hb⟩).elim⟩

/-- In a restricted residue component, take the intersections of the
two permitted contributions separately. A read of their sum tests
membership in the sum of those two intersections. -/
theorem restricted_liftOn_iff (r : ι → Request) (target : G) (s : Finset ι)
    (P Q : AddSubgroup G) :
    (∃ x ∈ P, ∃ y ∈ Q, ∀ i ∈ s, Holds (r i) target x y) ↔
      ((∃ i ∈ s, (r i).readSum = true) →
        target ∈ available P (fun i => (r i).sealLeft) s ⊔
                 available Q (fun i => (r i).sealRight) s) := by
  constructor
  · rintro ⟨x, hx, y, hy, hl⟩ ⟨i, hi, hr⟩
    exact AddSubgroup.mem_sup.2 ⟨x, ⟨hx, fun j hj => (hl j hj).1⟩,
      y, ⟨hy, fun j hj => (hl j hj).2.1⟩, (hl i hi).2.2 hr⟩
  · intro h
    classical
    by_cases hr : ∃ i ∈ s, (r i).readSum = true
    · obtain ⟨x, hx, y, hy, hxy⟩ := AddSubgroup.mem_sup.1 (h hr)
      rw [mem_available] at hx hy
      exact ⟨x, hx.1, y, hy.1, fun i hi =>
        ⟨hx.2 i hi, hy.2 i hi, fun _ => hxy⟩⟩
    · exact ⟨0, P.zero_mem, 0, Q.zero_mem, fun i hi =>
        ⟨fun _ => rfl, fun _ => rfl, fun hi' => (hr ⟨i, hi, hi'⟩).elim⟩⟩

end Restricted

end CP408

#print axioms CP408.liftOn_iff
#print axioms CP408.obstruction_has_three_witnesses
#print axioms CP408.obstruction_has_two_when_each_reads
#print axioms CP408.sharp_witness_degree
#print axioms CP408.zmod2_hostile
#print axioms CP408.zmod2_pair_witnesses
#print axioms CP408.available_eq_bot
#print axioms CP408.available_eq_self
#print axioms CP408.restricted_liftOn_iff
