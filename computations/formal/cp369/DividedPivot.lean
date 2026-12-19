import Mathlib.Algebra.Algebra.Rat
import Mathlib.Tactic.Algebra.Basic

namespace DividedPivot

section Ring
variable {R : Type*} [CommRing R]

def cubic (a b c q : R) : R := a*q + b*q^2 + c*q^3

theorem cubic_comp (q a b c d e f : R) (h : q^4 = 0) :
    cubic d e f (cubic a b c q) =
      cubic (d*a) (d*b+e*a^2) (d*c+2*e*a*b+f*a^3) q := by
  calc
    _ = cubic (d*a) (d*b+e*a^2) (d*c+2*e*a*b+f*a^3) q +
        q^4 * ((e*(b^2+2*a*c)+3*f*a^2*b)
          + q*(2*e*b*c+3*f*(a^2*c+a*b^2))
          + q^2*(e*c^2+f*(6*a*b*c+b^3))
          + q^3*f*(3*a*c^2+3*b^2*c)
          + q^4*(3*f*b*c^2) + q^5*f*c^3) := by
        unfold cubic
        ring
    _ = _ := by rw [h, zero_mul, add_zero]

theorem cubic_nilpotent (q a b c : R) (h : q^4 = 0) : (cubic a b c q)^4 = 0 := by
  rw [show cubic a b c q = q*(a+b*q+c*q^2) by unfold cubic; ring, mul_pow, h, zero_mul]

def psi (z : R) : R := cubic 5 3 1 z

def psiWeighted (a z : R) : R := cubic 5 (3*a) (a^2) z

theorem psi_scaling (a z : R) : psi (a*z) = a * psiWeighted a z := by
  unfold psi psiWeighted cubic
  ring

end Ring

section Rat
variable {R : Type*} [CommRing R] [Algebra ℚ R]

local notation "C" => algebraMap ℚ R

def phi (q : R) : R := cubic (C (1/5)) (C (-3/125)) (C (13/3125)) q

theorem psi_phi (q : R) (h : q^4 = 0) : psi (phi q) = q := by
  unfold psi phi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  unfold cubic
  algebra with ℚ

theorem phi_psi (z : R) (h : z^4 = 0) : phi (psi z) = z := by
  unfold psi phi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  unfold cubic
  algebra with ℚ

theorem antidiagonal (q : R) (h : q^4 = 0) :
    psi (-phi q) = -q + (6 / 25 : ℚ) • q^2 - (36 / 625 : ℚ) • q^3 := by
  have hn : -phi q = cubic (C (-1/5)) (C (3/125)) (C (-13/3125)) q := by
    unfold phi cubic
    algebra with ℚ
  rw [hn]
  unfold psi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  unfold cubic
  algebra with ℚ

theorem oldPairDiscard (q : R) (h : q^4 = 0) :
    psi (phi q + phi (-q)) = (-6 / 25 : ℚ) • q^2 := by
  have hn : phi q + phi (-q) = cubic 0 (C (-6/125)) 0 q := by
    unfold phi cubic
    algebra with ℚ
  rw [hn]
  unfold psi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  unfold cubic
  algebra with ℚ

def phiWeighted (a q : R) : R :=
  cubic (C (1/5)) (C (-3/125)*a) (C (13/3125)*a^2) q

theorem phi_scaling (a q : R) : phi (a*q) = a * phiWeighted a q := by
  unfold phi phiWeighted cubic
  ring

end Rat
end DividedPivot

#print axioms DividedPivot.psi_phi
#print axioms DividedPivot.phi_psi
#print axioms DividedPivot.antidiagonal
#print axioms DividedPivot.oldPairDiscard
#print axioms DividedPivot.phi_scaling
#print axioms DividedPivot.psi_scaling
