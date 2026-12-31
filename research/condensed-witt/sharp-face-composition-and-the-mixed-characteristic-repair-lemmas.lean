import Std

/- Scoped integer arithmetic supporting the six-row repair and clipping
   argument, not a formalization of the interpolation/composition theorem. -/
namespace FaceComposition

theorem sixRowBoundaryImage (a b : Int) :
    (∃ x y z w : Int,
       a = 2*x + 6*y + 4*z ∧ b = 3*y + 6*z + 10*w) ↔
         2 ∣ a := by
  constructor
  · rintro ⟨x,y,z,w,ha,hb⟩
    exact ⟨x+3*y+2*z, by omega⟩
  · rintro ⟨v,hv⟩
    refine ⟨v+9*b,-3*b,0,b,?_⟩
    constructor <;> omega

theorem clippedColength (c r : Nat) :
    c - min c r = c-r := by omega

theorem faceCount (a b s t r : Nat)
    (ha : a ≤ s) (hb : b ≤ t) (hr : 1+s+t ≤ r) :
    1+a+b ≤ r := by omega

-- At the specified cap, the functional used in the six-row witness
-- annihilates every integral combination of the three generator columns.
theorem capAnnihilator (a b c : Int) :
    4 ∣ (a+2*b) + a + (a+2*b+2*c) + (a+2*c) := by
  refine ⟨a+b+c, ?_⟩
  omega

end FaceComposition
#print axioms FaceComposition.sixRowBoundaryImage
#print axioms FaceComposition.clippedColength
#print axioms FaceComposition.faceCount
#print axioms FaceComposition.capAnnihilator
