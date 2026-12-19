import Lean.Elab.Tactic.Omega

/-! The finite monic exponent-model claims of CP-378 and CP-379.
This checks the numerical semigroup and its visible tails, not the
identification of their modules with the arithmetic coefficient orders. -/
namespace ShiftedApery379

def Semigroup (p n : Nat) : Prop := ∃ i j : Nat, n = p*i + 7*j

def Overflow (p n : Nat) : Prop :=
  (∃ i j : Nat, n = 4*p + p*i + 7*j) ∧
  ¬ (∃ i j : Nat, n = 5*p + p*i + 7*j)

theorem overflow2 (n : Nat) : Overflow 2 n ↔ n = 8 ∨ n = 15 := by
  constructor
  · rintro ⟨⟨a,b,rfl⟩,h⟩
    have ha : a = 0 := by
      by_cases hh : a = 0
      · exact hh
      · exact False.elim (h ⟨a-1,b,by omega⟩)
    subst a
    have hb : b < 2 := by
      by_cases hh : b < 2
      · exact hh
      · exact False.elim (h ⟨6,b-2,by omega⟩)
    omega
  · intro hn
    refine ⟨?_,?_⟩
    · rcases hn with rfl | rfl
      · exact ⟨0,0,by decide⟩
      · exact ⟨0,1,by decide⟩
    · rintro ⟨a,b,h⟩
      omega

theorem overflow3 (n : Nat) : Overflow 3 n ↔ n = 12 ∨ n = 19 ∨ n = 26 := by
  constructor
  · rintro ⟨⟨a,b,rfl⟩,h⟩
    have ha : a = 0 := by
      by_cases hh : a = 0
      · exact hh
      · exact False.elim (h ⟨a-1,b,by omega⟩)
    subst a
    have hb : b < 3 := by
      by_cases hh : b < 3
      · exact hh
      · exact False.elim (h ⟨6,b-3,by omega⟩)
    omega
  · intro hn
    refine ⟨?_,?_⟩
    · rcases hn with rfl | rfl | rfl
      · exact ⟨0,0,by decide⟩
      · exact ⟨0,1,by decide⟩
      · exact ⟨0,2,by decide⟩
    · rintro ⟨a,b,h⟩
      omega

theorem semigroup2 (n : Nat) : Semigroup 2 n ↔ n=0 ∨ n=2 ∨ n=4 ∨ n≥6 := by
  constructor
  · rintro ⟨a,b,h⟩
    by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> omega
  · rintro (rfl | rfl | rfl | h)
    · exact ⟨0,0,by decide⟩
    · exact ⟨1,0,by decide⟩
    · exact ⟨2,0,by decide⟩
    · by_cases e : n % 2 = 0
      · exact ⟨n/2,0,by omega⟩
      · exact ⟨(n-7)/2,1,by omega⟩

theorem semigroup3 (n : Nat) :
    Semigroup 3 n ↔ n=0 ∨ n=3 ∨ n=6 ∨ n=7 ∨ n=9 ∨ n=10 ∨ n≥12 := by
  constructor
  · rintro ⟨a,b,h⟩
    by_cases ha : a = 0 <;> by_cases hb : b = 0 <;> omega
  · rintro (rfl | rfl | rfl | rfl | rfl | rfl | h)
    · exact ⟨0,0,by decide⟩
    · exact ⟨1,0,by decide⟩
    · exact ⟨2,0,by decide⟩
    · exact ⟨0,1,by decide⟩
    · exact ⟨3,0,by decide⟩
    · exact ⟨1,1,by decide⟩
    · by_cases e : n % 3 = 0
      · exact ⟨n/3,0,by omega⟩
      · by_cases f : n % 3 = 1
        · exact ⟨(n-7)/3,1,by omega⟩
        · exact ⟨(n-14)/3,2,by omega⟩

-- The finite conductor test in the monic exponent model: every subsequent
-- visible monomial belongs to the embedded order.
def Tail (p h n : Nat) : Prop := ∀ m : Nat, n≤m → m<7*h → Semigroup p m

theorem tail2 (h n : Nat) (hh : h ≥ 1) : Tail 2 h n ↔ n≥6 := by
  constructor
  · intro H
    by_cases hn : n ≥ 6
    · exact hn
    · have e := (semigroup2 5).mp (H 5 (by omega) (by omega))
      omega
  · intro hn m hm _
    exact (semigroup2 m).mpr (Or.inr (Or.inr (Or.inr (by omega))))

theorem tail3_depth1 (n : Nat) : Tail 3 1 n ↔ n≥6 := by
  constructor
  · intro H
    by_cases hn : n ≥ 6
    · exact hn
    · have e := (semigroup3 5).mp (H 5 (by omega) (by decide))
      omega
  · intro hn m hm hlt
    have he : m = 6 := by omega
    subst m
    exact ⟨2,0,by decide⟩

theorem tail3_later (h n : Nat) (hh : h ≥ 2) : Tail 3 h n ↔ n≥12 := by
  constructor
  · intro H
    by_cases hn : n ≥ 12
    · exact hn
    · have e := (semigroup3 11).mp (H 11 (by omega) (by omega))
      omega
  · intro hn m hm _
    exact ⟨(m-7*(m%3))/3,m%3,by omega⟩

end ShiftedApery379
#print axioms ShiftedApery379.overflow2
#print axioms ShiftedApery379.overflow3
#print axioms ShiftedApery379.tail2
#print axioms ShiftedApery379.tail3_depth1
#print axioms ShiftedApery379.tail3_later
