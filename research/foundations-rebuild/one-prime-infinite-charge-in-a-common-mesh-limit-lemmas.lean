import Std

/- Elementary integer identities only, not a formalization of the
measured two-frame example or the native W comparison. -/

namespace DelayedMesh

theorem backwardRecurrence (x : Nat → Int) (m : Nat)
    (h : ∀ i : Nat, i < m → x i = 2 * x (i+1)) :
    ∀ k : Nat, k ≤ m → x (m-k) = (2 : Int)^k * x m := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    intro hk
    have hk0 : k ≤ m := by omega
    have hlt : m - (k+1) < m := by omega
    have hi : m - (k+1) + 1 = m-k := by omega
    calc
      x (m-(k+1)) = 2 * x (m-(k+1)+1) := h _ hlt
      _ = 2 * x (m-k) := by rw [hi]
      _ = 2 * ((2 : Int)^k * x m) := by rw [ih hk0]
      _ = (2 : Int)^(k+1) * x m := by
        rw [Int.pow_succ]
        ac_rfl

def weightedBidiagonal (x : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => weightedBidiagonal x n +
      (2 : Int)^n * (2*x (n+1)-x n)

theorem weightedBidiagonal_eq (x : Nat → Int) :
    ∀ n : Nat, weightedBidiagonal x n = (2 : Int)^n * x n - x 0 := by
  intro n
  induction n with
  | zero => simp [weightedBidiagonal]
  | succ n ih =>
    rw [weightedBidiagonal, ih, Int.mul_sub, Int.pow_succ]
    rw [← Int.mul_assoc]
    omega

theorem suffixCongruence (x : Nat → Int) (n : Nat) (hx : x 0 = 0) :
    (2 : Int)^n ∣ weightedBidiagonal x n := by
  rw [weightedBidiagonal_eq, hx, Int.sub_zero]
  exact ⟨x n, rfl⟩

end DelayedMesh

#print axioms DelayedMesh.backwardRecurrence
#print axioms DelayedMesh.weightedBidiagonal_eq
#print axioms DelayedMesh.suffixCongruence
