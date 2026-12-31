import Std

/- Scoped integer facts in the tame diagonal proof and the wild control.
   They do not formalize the cyclotomic valuation or order theorem. -/
namespace CompositeFace

theorem blockInterval (e I u P : Nat) (_he : 0 < e) (hu : u < e) :
    (e*I+u < e*P ∧ e*P ≤ e*I+u+e) ↔ P=I+1 := by
  constructor
  · intro h
    have hlo : ¬ P ≤ I := by
      intro hp
      have hm := Nat.mul_le_mul_left e hp
      omega
    have hhi : ¬ I+2 ≤ P := by
      intro hp
      have hm := Nat.mul_le_mul_left e hp
      rw [Nat.mul_add, Nat.mul_comm e 2] at hm
      omega
    omega
  · intro hp
    rw [hp,Nat.mul_add,Nat.mul_one]
    omega

theorem mixedProductCap (a b t : Int)
    (ha : t ∣ a) (hb : t ∣ b) : t*t ∣ a*b := by
  obtain ⟨x,hx⟩ := ha
  obtain ⟨y,hy⟩ := hb
  refine ⟨x*y,?_⟩
  rw [hx,hy]
  ac_rfl

theorem wildLinearRelation (a b c : Int) :
    (∃ k : Int, 2 ∣ a-k ∧ 2 ∣ b-k ∧ 2 ∣ c-k) ↔
      (2 ∣ a-b ∧ 2 ∣ a-c) := by
  constructor
  · rintro ⟨k, ⟨x,hx⟩, ⟨y,hy⟩, ⟨z,hz⟩⟩
    constructor
    · exact ⟨x-y, by omega⟩
    · exact ⟨x-z, by omega⟩
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩
    refine ⟨a, ?_, ?_, ?_⟩
    · exact ⟨0, by omega⟩
    · exact ⟨-x, by omega⟩
    · exact ⟨-y, by omega⟩

end CompositeFace
#print axioms CompositeFace.blockInterval
#print axioms CompositeFace.mixedProductCap
#print axioms CompositeFace.wildLinearRelation
