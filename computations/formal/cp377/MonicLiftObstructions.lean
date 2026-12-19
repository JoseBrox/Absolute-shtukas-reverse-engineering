import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! CP-377: the exceptional residual equations, over any commutative
ring with the named square characteristic. These lemmas verify neither
the actual monic freeness nor the conductor and marked-slot arguments. -/
namespace MonicLiftObstructions

variable {R : Type*} [CommRing R]

lemma nil_shear_seventh (x y : R) (hy : y^2 = 0) :
    (x+y)^7 = x^7 + 7*x^6*y := by
  linear_combination
    (21*x^5+35*x^4*y+35*x^3*y^2+21*x^2*y^3+7*x*y^4+y^5)*hy

theorem dyadic_defect (u a : R) (hu : u^7=6) (h4 : (4:R)=0) :
    (u^2+2*a)^7 = 0 := by
  have hn : (2*a)^2=0 := by linear_combination a^2*h4
  have h14 : u^14=0 := by
    calc
      u^14=(u^7)^2 := by ring
      _=0 := by rw [hu]; linear_combination 9*h4
  have h12 : 2*u^12=0 := by linear_combination 2*u^5*hu+3*u^5*h4
  rw [nil_shear_seventh _ _ hn]
  linear_combination h14+7*a*h12

theorem triadic_defect (u a : R) (hu : u^7=6) (h9 : (9:R)=0) :
    (u^3+3*a)^7 = 0 := by
  have hn : (3*a)^2=0 := by linear_combination a^2*h9
  have h21 : u^21=0 := by
    calc
      u^21=(u^7)^3 := by ring
      _=0 := by rw [hu]; linear_combination 24*h9
  have h18 : 3*u^18=0 := by linear_combination 3*u^11*hu+2*u^11*h9
  rw [nil_shear_seventh _ _ hn]
  linear_combination h21+7*a*h18

theorem cyclotomic_triadic (a : R) (h9 : (9:R)=0) :
    (3*a)^2 + 3*(3*a)+3=3 := by
  linear_combination (a^2+a)*h9

theorem cyclotomic_quintic (a : R) (h25 : (25:R)=0) :
    (5*a)^4+5*(5*a)^3+10*(5*a)^2+10*(5*a)+5=5 := by
  linear_combination (25*a^4+25*a^3+10*a^2+2*a)*h25

theorem septic_defect (a : R) (h49 : (49:R)=0) :
    (7*a-1)^7-6=-7 := by
  have hn : (7*a)^2=0 := by linear_combination a^2*h49
  calc
    (7*a-1)^7-6 = ((-1:R)+7*a)^7-6 := by ring
    _ = (-1:R)^7+7*(-1:R)^6*(7*a)-6 := by rw [nil_shear_seventh _ _ hn]
    _ = -7 := by linear_combination a*h49

#print axioms dyadic_defect
#print axioms triadic_defect
#print axioms cyclotomic_triadic
#print axioms cyclotomic_quintic
#print axioms septic_defect
end MonicLiftObstructions
