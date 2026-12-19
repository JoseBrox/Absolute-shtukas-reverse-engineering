import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

namespace MarkedProductPasting

def col (N k j : ℕ) : ZMod N := (6 : ZMod N)^((k+((j+7-k%7)%7))/7)
def inCol (N k j : ℕ) (x : ZMod N) : Prop := ∃ a : ZMod N, x = col N k j*a

theorem dyadic_depth_one_j4 :
    inCol 2 4 4 3 ∧ ¬ inCol 2 5 4 3 ∧ inCol 2 7 4 6 := by
  constructor
  · exact ⟨1,by decide⟩
  constructor
  · intro ⟨a,ha⟩
    have hz : col 2 5 4 = 0 := by decide
    rw [hz, zero_mul] at ha
    exact (by decide : (3 : ZMod 2) ≠ 0) ha
  · exact ⟨0,by decide⟩

def gcdCol (N k j : ℕ) : ℕ := Nat.gcd N (6^((k+((j+7-k%7)%7))/7))
def productGcdCol (N k j : ℕ) : ℕ :=
  Nat.gcd N (Nat.gcd (2*gcdCol N (2*k) j) (gcdCol N (k+7) j))

theorem physical_gap_profiles_at_first_depth :
    (List.range 7).map (fun j => (productGcdCol 4 4 j, productGcdCol 4 5 j))
        = [(4,4),(4,4),(4,4),(4,4),(2,4),(2,2),(2,2)] ∧
    (List.range 7).map (fun j => (productGcdCol 9 4 j, productGcdCol 9 5 j))
        = [(9,9),(3,9),(3,9),(3,3),(3,3),(3,3),(3,3)] := by
  decide

#print axioms dyadic_depth_one_j4
#print axioms physical_gap_profiles_at_first_depth
end MarkedProductPasting
