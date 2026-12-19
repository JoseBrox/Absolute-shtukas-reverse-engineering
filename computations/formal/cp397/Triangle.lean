import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CP397Triangle

variable {R : Type*} [CommRing R]

def residual (y0 y1 y2 : R) : R := y2 - 2*y1 + 4*y0

def Triangle (x0 x1 x2 y0 y1 y2 : R) : Prop :=
  2*x0+x1 = y0 ∧ 2*x1+x2 = y1 ∧ 2*x2+x0 = y2

theorem residual_of_triangle {x0 x1 x2 y0 y1 y2 : R}
    (h : Triangle x0 x1 x2 y0 y1 y2) : residual y0 y1 y2 = 9*x0 := by
  rcases h with ⟨h0,h1,h2⟩
  unfold residual
  linear_combination -4*h0 + 2*h1 - h2

theorem reconstruct (y0 y1 y2 t : R) (h : residual y0 y1 y2 = 9*t) :
    Triangle t (y0-2*t) (y1-2*y0+4*t) y0 y1 y2 := by
  refine ⟨?_, ?_, ?_⟩
  · ring
  · ring
  · unfold residual at h
    linear_combination -h

theorem ordinary_image (y0 y1 y2 : R) :
    (∃ x0 x1 x2 : R, Triangle x0 x1 x2 y0 y1 y2) ↔
      ∃ t : R, residual y0 y1 y2 = 9*t := by
  constructor
  · rintro ⟨x0,x1,x2,h⟩
    exact ⟨x0,residual_of_triangle h⟩
  · rintro ⟨t,h⟩
    exact ⟨t,y0-2*t,y1-2*y0+4*t,reconstruct y0 y1 y2 t h⟩

theorem ordinary_kernel (x0 x1 x2 : R) :
    Triangle x0 x1 x2 0 0 0 ↔
      9*x0=0 ∧ x1 = -2*x0 ∧ x2 = 4*x0 := by
  constructor
  · rintro ⟨h0,h1,h2⟩
    refine ⟨?_, ?_, ?_⟩
    · linear_combination 4*h0 - 2*h1 + h2
    · linear_combination h0
    · linear_combination h1 - 2*h0
  · rintro ⟨h0,h1,h2⟩
    refine ⟨?_, ?_, ?_⟩
    · linear_combination h1
    · linear_combination 2*h1+h2
    · linear_combination 2*h2+h0

theorem equal_tag_image (y0 y1 y2 : R) :
    (∃ z0 z1 z2 : R, Triangle (6*z0) (6*z1) (6*z2) y0 y1 y2) ↔
      (∃ b0 : R, y0=6*b0) ∧ (∃ b1 : R, y1=6*b1) ∧
        ∃ t : R, residual y0 y1 y2 = 54*t := by
  constructor
  · rintro ⟨z0,z1,z2,h0,h1,h2⟩
    refine ⟨⟨2*z0+z1,?_⟩,⟨2*z1+z2,?_⟩,⟨z0,?_⟩⟩
    · linear_combination -h0
    · linear_combination -h1
    · unfold residual
      linear_combination -4*h0 + 2*h1 - h2
  · rintro ⟨⟨b0,h0⟩,⟨b1,h1⟩,⟨t,h⟩⟩
    refine ⟨t,b0-2*t,b1-2*b0+4*t, ?_, ?_, ?_⟩
    · linear_combination -h0
    · linear_combination -h1
    · unfold residual at h
      linear_combination -h - 2*h1 + 4*h0

theorem uniform_integer_scale (m : ℤ) :
    (∀ y0 y1 y2 : ℤ, ∃ z0 z1 z2 : ℤ,
      Triangle (6*z0) (6*z1) (6*z2) (m*y0) (m*y1) (m*y2)) ↔
    (54 : ℤ) ∣ m := by
  constructor
  · intro h
    obtain ⟨t,ht⟩ := ((equal_tag_image (m*0) (m*0) (m*1)).mp (h 0 0 1)).2.2
    exact ⟨t, by simpa [residual] using ht⟩
  · rintro ⟨z,rfl⟩ y0 y1 y2
    apply (equal_tag_image _ _ _).mpr
    refine ⟨⟨9*z*y0,by ring⟩,⟨9*z*y1,by ring⟩,⟨z*residual y0 y1 y2,?_⟩⟩
    unfold residual
    ring

abbrev Mat := Matrix (Fin 3) (Fin 3) ℤ

def M : Mat := !![2,1,0; 0,2,1; 1,0,2]
def U : Mat := !![1,0,0; 0,1,0; 4,-2,1]
def Uinv : Mat := !![1,0,0; 0,1,0; -4,2,1]
def V : Mat := !![0,0,1; 1,0,-2; -2,1,4]
def Vinv : Mat := !![2,1,0; 0,2,1; 1,0,0]
def D : Mat := !![1,0,0; 0,1,0; 0,0,9]
def D6 : Mat := !![6,0,0; 0,6,0; 0,0,54]

theorem U_units : U * Uinv = 1 ∧ Uinv * U = 1 := by
  constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    decide +kernel

theorem V_units : V * Vinv = 1 ∧ Vinv * V = 1 := by
  constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    decide +kernel

theorem ordinary_diagonal : U * M * V = D := by
  ext i j
  fin_cases i <;> fin_cases j <;> decide +kernel

theorem equal_tag_diagonal : U * ((6 : ℤ) • M) * V = D6 := by
  ext i j
  fin_cases i <;> fin_cases j <;> decide +kernel

#print axioms residual_of_triangle
#print axioms reconstruct
#print axioms ordinary_image
#print axioms ordinary_kernel
#print axioms equal_tag_image
#print axioms uniform_integer_scale
#print axioms U_units
#print axioms V_units
#print axioms ordinary_diagonal
#print axioms equal_tag_diagonal

end CP397Triangle
