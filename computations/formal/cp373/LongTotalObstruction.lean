import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FinCases

namespace MarkedProductPasting
variable {A : Type*} [AddCommGroup A]

def Local (K : AddSubgroup A) (s l : Fin 3 → A) : Prop :=
  ∀ i j, i ≠ j → s i - l j ∈ K

def Global (J K : AddSubgroup A) (s l : Fin 3 → A) : Prop :=
  ∃ b, (∀ i, s i - b ∈ K) ∧ (∀ i, l i - b ∈ J)

theorem rebase {K : AddSubgroup A} {s l : Fin 3 → A} (h : Local K s l) :
    (∀ i, s i - l 0 ∈ K) ∧ (∀ i, l i - l 0 ∈ K) := by
  have h10 : l 1 - l 0 ∈ K := by
    convert K.sub_mem (h 2 0 (by decide)) (h 2 1 (by decide)) using 1; abel
  have h20 : l 2 - l 0 ∈ K := by
    convert K.sub_mem (h 1 0 (by decide)) (h 1 2 (by decide)) using 1; abel
  constructor
  · intro i
    fin_cases i
    · change s (0 : Fin 3) - l 0 ∈ K
      convert K.add_mem (h 0 1 (by decide)) h10 using 1; abel
    · exact h 1 0 (by decide)
    · exact h 2 0 (by decide)
  · intro i
    fin_cases i
    · change l (0 : Fin 3) - l 0 ∈ K
      rw [sub_self]
      exact K.zero_mem
    · exact h10
    · exact h20

theorem global_iff_long {J K : AddSubgroup A} {s l : Fin 3 → A} (h : Local K s l) :
    Global J K s l ↔ (l 1 - l 0 ∈ J ∧ l 2 - l 0 ∈ J) := by
  constructor
  · rintro ⟨b, _, hl⟩
    constructor
    · convert J.sub_mem (hl 1) (hl 0) using 1; abel
    · convert J.sub_mem (hl 2) (hl 0) using 1; abel
  · rintro ⟨h1,h2⟩
    refine ⟨l 0, (rebase h).1, ?_⟩
    intro i
    fin_cases i
    · change l (0 : Fin 3) - l 0 ∈ J
      rw [sub_self]
      exact J.zero_mem
    · exact h1
    · exact h2

def LocalSubgroup (K : AddSubgroup A) : AddSubgroup ((Fin 3 → A) × (Fin 3 → A)) where
  carrier := {z | Local K z.1 z.2}
  zero_mem' := by
    intro i j _
    change (0 : A) - 0 ∈ K
    simpa only [sub_zero] using K.zero_mem
  add_mem' := by
    intro x y hx hy i j hij
    change (x.1 i + y.1 i) - (x.2 j + y.2 j) ∈ K
    convert K.add_mem (hx i j hij) (hy i j hij) using 1; abel
  neg_mem' := by
    intro x hx i j hij
    change (-x.1 i) - (-x.2 j) ∈ K
    convert K.neg_mem (hx i j hij) using 1; abel

abbrev Data (K : AddSubgroup A) := ↥(LocalSubgroup K)
abbrev Q (J K : AddSubgroup A) := K ⧸ J.comap K.subtype

def obstruction (J K : AddSubgroup A) (z : Data K) : Q J K × Q J K :=
  (QuotientAddGroup.mk ⟨z.val.2 1 - z.val.2 0, (rebase z.property).2 1⟩,
   QuotientAddGroup.mk ⟨z.val.2 2 - z.val.2 0, (rebase z.property).2 2⟩)

theorem obstruction_eq_zero_iff (J K : AddSubgroup A) (z : Data K) :
    obstruction J K z = (0,0) ↔ Global J K z.val.1 z.val.2 := by
  rw [global_iff_long z.property]
  change ((QuotientAddGroup.mk _ : Q J K), (QuotientAddGroup.mk _ : Q J K)) = (0,0) ↔ _
  rw [Prod.mk.injEq, QuotientAddGroup.eq_zero_iff, QuotientAddGroup.eq_zero_iff]
  rfl

theorem obstruction_surjective (J K : AddSubgroup A) :
    Function.Surjective (obstruction J K) := by
  rintro ⟨q1,q2⟩
  obtain ⟨a,ha⟩ := QuotientAddGroup.mk_surjective q1
  obtain ⟨b,hb⟩ := QuotientAddGroup.mk_surjective q2
  let l : Fin 3 → A := fun i => if i = 1 then a.val else if i = 2 then b.val else 0
  have hl : ∀ i, l i ∈ K := by
    intro i
    unfold l
    split
    · exact a.property
    · split
      · exact b.property
      · exact K.zero_mem
  have hloc : Local K (fun _ => 0) l := by
    intro i j _
    simpa only [zero_sub] using K.neg_mem (hl j)
  let z : Data K := ⟨(fun _ => 0,l), hloc⟩
  refine ⟨z, Prod.ext ?_ ?_⟩
  · change (QuotientAddGroup.mk _ : Q J K) = q1
    rw [← ha]
    apply congrArg QuotientAddGroup.mk
    apply Subtype.ext
    simp [z,l]
  · change (QuotientAddGroup.mk _ : Q J K) = q2
    rw [← hb]
    apply congrArg QuotientAddGroup.mk
    apply Subtype.ext
    simp [z,l]

def coordinate (K : AddSubgroup A) (i : Fin 3) : Data K →+ K where
  toFun z := ⟨z.val.2 i - z.val.2 0, (rebase z.property).2 i⟩
  map_zero' := by
    apply Subtype.ext
    change (0 : A) - 0 = 0
    exact sub_self _
  map_add' x y := by
    apply Subtype.ext
    change (x.val.2 i+y.val.2 i) - (x.val.2 0+y.val.2 0) =
      (x.val.2 i - x.val.2 0) + (y.val.2 i - y.val.2 0)
    abel

def obstructionHom (J K : AddSubgroup A) : Data K →+ Q J K × Q J K :=
  ((QuotientAddGroup.mk' (J.comap K.subtype)).comp (coordinate K 1)).prod
    ((QuotientAddGroup.mk' (J.comap K.subtype)).comp (coordinate K 2))

theorem obstructionHom_ker_iff (J K : AddSubgroup A) (z : Data K) :
    z ∈ (obstructionHom J K).ker ↔ Global J K z.val.1 z.val.2 :=
  obstruction_eq_zero_iff J K z

theorem obstructionHom_surjective (J K : AddSubgroup A) :
    Function.Surjective (obstructionHom J K) := obstruction_surjective J K

noncomputable def obstructionQuotientEquiv (J K : AddSubgroup A) :
    Data K ⧸ (obstructionHom J K).ker ≃+ Q J K × Q J K :=
  QuotientAddGroup.quotientKerEquivOfSurjective (obstructionHom J K)
    (obstructionHom_surjective J K)

#print axioms obstructionHom_ker_iff
#print axioms obstructionHom_surjective
#print axioms obstructionQuotientEquiv
end MarkedProductPasting
