import Std

/- Integer lemmas for the block intervals and active cap decision.
   This is not a formalization of the local algebra theorem. -/
namespace WildFace

theorem shortGapOrCross (i k c r : Nat)
    (_hi : i < c) (hc : c ≤ i+r) (hk : i < k) :
    k < c ∧ k-i < r ∨ c ≤ k := by omega

theorem selectedLowerRow (i j k r : Nat)
    (hk : k=i+r) (h : i<j) (hj : j<k) :
    0 < k-j ∧ k-j < r := by omega

theorem capPositive (h b : Nat) : 0 < h-b ↔ b<h := by omega

theorem blockThreshold (r P Q i : Nat)
    (_hr : 0<r) (hPQ : Q+1≤P)
    (hi : r*P-r≤i) (hi' : i<r*P) :
    r*Q≤i ∧ i<r*P := by
  have h := Nat.mul_le_mul_left r hPQ
  rw [Nat.mul_add, Nat.mul_one] at h
  omega

end WildFace
#print axioms WildFace.shortGapOrCross
#print axioms WildFace.selectedLowerRow
#print axioms WildFace.capPositive
#print axioms WildFace.blockThreshold
