import Std

/- Scoped integer arithmetic used in the thick-block proof.
   This file does not formalize polynomial division or local algebra. -/
namespace ThickFace

theorem gapBudget (r e N i : Nat) (h : r ≤ N-i) (hr : r=e*(r/e)) :
    e*(r/e) ≤ N-i := by omega

theorem firstBlockPrecision (p r i : Nat) (hp : 3 ≤ p) (hi : i < r) :
    r ≤ r*p-r-i := by
  have h := Nat.mul_le_mul_left r hp
  rw [Nat.mul_comm r 3] at h
  omega

theorem dyadicHighTerm (L d k extra : Nat)
    (hd : 4*d≤L) (hk : k=L-d) (he : L≤2*extra) :
    2*L ≤ 2*k+extra := by omega

theorem dyadicMiddleTerm (L d a : Nat) (h : d≤a) :
    2*L-a ≤ L+(L-d) := by omega

theorem capTruncation (L b t : Nat) :
    min L (t-b) = 0 ↔ L=0 ∨ t≤b := by omega

end ThickFace
#print axioms ThickFace.gapBudget
#print axioms ThickFace.firstBlockPrecision
#print axioms ThickFace.dyadicHighTerm
#print axioms ThickFace.dyadicMiddleTerm
#print axioms ThickFace.capTruncation
