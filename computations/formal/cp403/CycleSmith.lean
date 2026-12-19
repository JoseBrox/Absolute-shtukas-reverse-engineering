import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Scalar matrix certificate for the oriented four-word cycle in CP-403.
The row and column transformations are written explicitly, including their inverses.
The physical label and grade checks are not part of this certificate.
-/
namespace CP403CycleSmith

variable {R : Type*} [CommRing R]

abbrev Mat (R : Type*) := Matrix (Fin 4) (Fin 4) R

def cycle (a b c d : R) : Mat R :=
  !![a,1,0,0; 0,b,1,0; 0,0,c,1; 1,0,0,d]

def left (b c d : R) : Mat R :=
  !![1,0,0,0; 0,1,0,0; 0,0,1,0; -b*c*d,c*d,-d,1]

def leftInv (b c d : R) : Mat R :=
  !![1,0,0,0; 0,1,0,0; 0,0,1,0; b*c*d,-c*d,d,1]

def right (a b c : R) : Mat R :=
  !![0,0,0,1; 1,0,0,-a; -b,1,0,a*b; b*c,-c,1,-a*b*c]

def rightInv (a b c : R) : Mat R :=
  !![a,1,0,0; 0,b,1,0; 0,0,c,1; 1,0,0,0]

def diagonal (q : R) : Mat R :=
  !![1,0,0,0; 0,1,0,0; 0,0,1,0; 0,0,0,q]

local macro "solveCycleEntries" : tactic =>
  `(tactic| (ext i j; fin_cases i <;> fin_cases j <;>
      simp [cycle, left, leftInv, right, rightInv, diagonal,
        Matrix.mul_apply, Matrix.one_apply, Fin.sum_univ_succ] <;> ring))

theorem left_units (b c d : R) :
    left b c d * leftInv b c d = 1 ∧ leftInv b c d * left b c d = 1 := by
  constructor <;> solveCycleEntries

theorem right_units (a b c : R) :
    right a b c * rightInv a b c = 1 ∧ rightInv a b c * right a b c = 1 := by
  constructor <;> solveCycleEntries

theorem general_diagonal (a b c d : R) :
    left b c d * cycle a b c d * right a b c = diagonal (1 - a*b*c*d) := by
  solveCycleEntries

theorem named_p7 :
    left (2 : ℤ) 2 1 * cycle 2 2 2 1 * right 2 2 2 = diagonal (-7) := by
  simpa using general_diagonal (2 : ℤ) 2 2 1

/-- Sign correction making the integral Smith diagonal positive. -/
def sign : Mat ℤ := !![1,0,0,0; 0,1,0,0; 0,0,1,0; 0,0,0,-1]

theorem sign_unit : sign * sign = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> decide +kernel

theorem named_p7_positive :
    (sign * left (2 : ℤ) 2 1) * cycle 2 2 2 1 * right 2 2 2 = diagonal 7 := by
  calc
    _ = sign * (left 2 2 1 * cycle 2 2 2 1 * right 2 2 2) := by
      simp only [Matrix.mul_assoc]
    _ = sign * diagonal (-7) := by rw [named_p7]
    _ = diagonal 7 := by
      ext i j
      fin_cases i <;> fin_cases j <;> decide +kernel

#print axioms left_units
#print axioms right_units
#print axioms general_diagonal
#print axioms sign_unit
#print axioms named_p7_positive

end CP403CycleSmith
