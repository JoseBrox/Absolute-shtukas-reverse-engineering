import Std

/- Scoped arithmetic lemmas, not a formalization of the DVR or Laurent
   evaluation theorem. -/
namespace FaceOrders

def staircaseDefect (k : Nat) : Nat → Nat
  | 0 => 0
  | c+1 => staircaseDefect k c + (c-k)

theorem doubledStaircaseDefect (k : Nat) : ∀ c : Nat,
    2 * staircaseDefect k c = (c-k)*(c-k-1) := by
  intro c
  induction c with
  | zero => simp [staircaseDefect]
  | succ c ih =>
    rw [staircaseDefect, Nat.mul_add, ih]
    by_cases hc : c < k
    · have h0 : c-k=0 := by omega
      have h1 : c+1-k=0 := by omega
      simp [h0, h1]
    · have hstep : c+1-k=(c-k)+1 := by omega
      rw [hstep, Nat.add_sub_cancel]
      by_cases hz : c-k=0
      · simp [hz]
      · have hp : c-k=(c-k-1)+1 := by omega
        calc
          (c-k)*(c-k-1) + 2*(c-k)
              = (c-k)*((c-k-1)+2) := by
                  rw [Nat.mul_add, Nat.mul_comm 2 (c-k)]
          _ = ((c-k)+1)*(c-k) := by
                  have hh : (c-k-1)+2=(c-k)+1 := by omega
                  rw [hh, Nat.mul_comm]

theorem clippedExponentStep (j r : Nat) :
    min j (r+1) - min j r = if r < j then 1 else 0 := by
  by_cases h : r < j
  · simp [h]; omega
  · simp [h]; omega

-- If the tighter congruence and the broader congruence have one
-- common representative, the entire tighter coset is in the broader.
theorem nestedCoset (a b x y z w : Int)
    (hab : a ∣ b) (hx : a ∣ w-x) (hy : b ∣ w-y)
    (hz : b ∣ z-y) : a ∣ z-x := by
  obtain ⟨c,hc⟩ := hab
  obtain ⟨d,hd⟩ := hx
  obtain ⟨e,he⟩ := hy
  obtain ⟨f,hf⟩ := hz
  refine ⟨c*f-c*e+d, ?_⟩
  calc
    z-x = (z-y)-(w-y)+(w-x) := by omega
    _ = b*f-b*e+a*d := by rw [hf, he, hd]
    _ = a*(c*f-c*e+d) := by
      rw [hc, Int.mul_add, Int.mul_sub, Int.mul_assoc, Int.mul_assoc]

end FaceOrders
#print axioms FaceOrders.doubledStaircaseDefect
#print axioms FaceOrders.clippedExponentStep
#print axioms FaceOrders.nestedCoset
