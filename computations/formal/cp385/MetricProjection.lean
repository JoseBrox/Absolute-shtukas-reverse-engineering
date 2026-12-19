import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace CP385MaskAlgebra
noncomputable section

def c (w4 w5 : ℝ) : ℝ := 3 * (w4 + w5)

theorem seam_square (C t bs bt : ℝ) :
    C * ((t - bs)^2 + (t - bt)^2) =
      2*C*(t - (bs + bt)/2)^2 + (C/2)*(bs-bt)^2 := by ring

theorem signed_excess (C g h : ℝ) :
    C*((g+h)^2+(g-h)^2) = 2*C*(g^2+h^2) := by ring

theorem physical_d_preserved (B ud g : ℝ) :
    (B+3*g/2)/2 + (ud-3*g/4) = B/2+ud := by ring

def fullCost (w4 w5 b d4 d5 e4 e5 f4 f5 : ℝ) : ℝ :=
  c w4 w5*b^2/2 +
    2*(w4*(d4^2+e4^2+f4^2)+w5*(d5^2+e5^2+f5^2))

theorem full_square (w4 w5 b d4 d5 e4 e5 f4 f5 g h : ℝ)
    (hd : w4*d4+w5*d5 = c w4 w5*(b/2-g))
    (he : w4*(e4+f4)+w5*(e5+f5) = -(c w4 w5)*h) :
    fullCost w4 w5 b d4 d5 e4 e5 f4 f5 =
      3*c w4 w5*g^2/2 + 3*c w4 w5*h^2 +
      fullCost w4 w5 (b-3*g/2) (d4+3*g/4) (d5+3*g/4)
        (e4+3*h/2) (e5+3*h/2) (f4+3*h/2) (f5+3*h/2) := by
  unfold fullCost c at *
  linear_combination (-3*g)*hd + (-6*h)*he

theorem full_attains (w4 w5 g h : ℝ) :
    w4*(-3*g/4)+w5*(-3*g/4) = c w4 w5*((3*g/2)/2-g) ∧
    w4*(-3*h/2 + -3*h/2)+w5*(-3*h/2 + -3*h/2) = -(c w4 w5)*h := by
  constructor <;> unfold c <;> ring

theorem full_lower (w4 w5 b d4 d5 e4 e5 f4 f5 g h : ℝ)
    (hw4 : 0 < w4) (hw5 : 0 < w5)
    (hd : w4*d4+w5*d5 = c w4 w5*(b/2-g))
    (he : w4*(e4+f4)+w5*(e5+f5) = -(c w4 w5)*h) :
    3*c w4 w5*g^2/2 + 3*c w4 w5*h^2 ≤
      fullCost w4 w5 b d4 d5 e4 e5 f4 f5 := by
  rw [full_square _ _ _ _ _ _ _ _ _ _ _ hd he]
  apply le_add_of_nonneg_right
  unfold fullCost c
  positivity

def visibleCost (w4 w5 b d4 d5 e4 e5 f4 f5 : ℝ) : ℝ :=
  (w4+w5)*b^2+w4*d4^2+w5*d5^2 +
    2*(w4*(e4^2+f4^2)+w5*(e5^2+f5^2))

theorem visible_square (w4 w5 b d4 d5 e4 e5 f4 f5 g h : ℝ)
    (hd : w4*d4+w5*d5 = 2*(w4+w5)*b-c w4 w5*g)
    (he : w4*(e4+f4)+w5*(e5+f5) = -(c w4 w5)*h) :
    visibleCost w4 w5 b d4 d5 e4 e5 f4 f5 =
      3*c w4 w5*g^2/5 + 3*c w4 w5*h^2 +
      visibleCost w4 w5 (b-6*g/5) (d4+3*g/5) (d5+3*g/5)
        (e4+3*h/2) (e5+3*h/2) (f4+3*h/2) (f5+3*h/2) := by
  unfold visibleCost c at *
  linear_combination (-6*g/5)*hd + (-6*h)*he

theorem visible_attains (w4 w5 g h : ℝ) :
    w4*(-3*g/5)+w5*(-3*g/5) = 2*(w4+w5)*(6*g/5)-c w4 w5*g ∧
    w4*(-3*h/2 + -3*h/2)+w5*(-3*h/2 + -3*h/2) = -(c w4 w5)*h := by
  constructor <;> unfold c <;> ring

theorem visible_lower (w4 w5 b d4 d5 e4 e5 f4 f5 g h : ℝ)
    (hw4 : 0 < w4) (hw5 : 0 < w5)
    (hd : w4*d4+w5*d5 = 2*(w4+w5)*b-c w4 w5*g)
    (he : w4*(e4+f4)+w5*(e5+f5) = -(c w4 w5)*h) :
    3*c w4 w5*g^2/5 + 3*c w4 w5*h^2 ≤
      visibleCost w4 w5 b d4 d5 e4 e5 f4 f5 := by
  rw [visible_square _ _ _ _ _ _ _ _ _ _ _ hd he]
  apply le_add_of_nonneg_right
  unfold visibleCost c
  positivity

def planeNorm (C a b : ℝ) : ℝ := C*(a^2+b^2+2*a*b/3)

def projectionSum (C a b : ℝ) : ℝ := C*((a+b/3)^2+(b+a/3)^2)

theorem projection_high (C a b : ℝ) :
    4*planeNorm C a b/3 - projectionSum C a b = 2*C*(a-b)^2/9 := by
  unfold planeNorm projectionSum
  ring

theorem projection_low (C a b : ℝ) :
    projectionSum C a b - 2*planeNorm C a b/3 = 4*C*(a+b)^2/9 := by
  unfold planeNorm projectionSum
  ring

theorem projection_interval (C a b : ℝ) (hC : 0 ≤ C) :
    2*planeNorm C a b/3 ≤ projectionSum C a b ∧
    projectionSum C a b ≤ 4*planeNorm C a b/3 := by
  constructor
  · have hh : 0 ≤ 4*C*(a+b)^2/9 := by positivity
    rw [← projection_low] at hh
    linarith only [hh]
  · have hh : 0 ≤ 2*C*(a-b)^2/9 := by positivity
    rw [← projection_high] at hh
    linarith only [hh]

#print axioms projection_interval
#print axioms seam_square
#print axioms signed_excess
#print axioms physical_d_preserved
#print axioms full_square
#print axioms full_attains
#print axioms full_lower
#print axioms visible_square
#print axioms visible_attains
#print axioms visible_lower
end
end CP385MaskAlgebra
