import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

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

section Five
variable {R : Type*} [CommRing R]

def phi (r q : R) : R := cubic r (-3*r^3) (13*r^5) q

theorem psi_phi (r q : R) (hr : 5*r = 1) (h : q^4 = 0) : psi (phi r q) = q := by
  unfold psi phi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  have h₂ : 5*(-3*r^3)+3*r^2=0 := by
    linear_combination (-3*r^2)*hr
  have h₃ : 5*(13*r^5)+2*3*r*(-3*r^3)+1*r^3=0 := by
    linear_combination r^3*(13*r-1)*hr
  rw [hr, h₂, h₃]
  simp [cubic]

theorem phi_psi (r z : R) (hr : 5*r = 1) (h : z^4 = 0) : phi r (psi z) = z := by
  unfold psi phi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  have h₁ : r*5=1 := by rw [mul_comm, hr]
  have h₂ : r*3+(-3*r^3)*5^2=0 := by
    linear_combination (-3*r)*(5*r+1)*hr
  have h₃ : r*1+2*(-3*r^3)*5*3+(13*r^5)*5^3=0 := by
    linear_combination r*(5*r+1)*(65*r^2-1)*hr
  rw [h₁, h₂, h₃]
  simp [cubic]

theorem antidiagonal (r q : R) (hr : 5*r = 1) (h : q^4 = 0) :
    psi (-phi r q) = -q + 6*r^2*q^2 - 36*r^4*q^3 := by
  have hn : -phi r q = cubic (-r) (3*r^3) (-13*r^5) q := by
    unfold phi cubic
    ring
  rw [hn]
  unfold psi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  have h₁ : 5*(-r)=(-1 : R) := by
    linear_combination -hr
  have h₂ : 5*(3*r^3)+3*(-r)^2=6*r^2 := by
    linear_combination (3*r^2)*hr
  have h₃ : 5*(-13*r^5)+2*3*(-r)*(3*r^3)+1*(-r)^3= -36*r^4 := by
    linear_combination (-r^3)*(13*r-1)*hr
  rw [h₁, h₂, h₃]
  unfold cubic
  ring

theorem oldPairDiscard (r q : R) (hr : 5*r = 1) (h : q^4 = 0) :
    psi (phi r q + phi r (-q)) = -6*r^2*q^2 := by
  have hn : phi r q + phi r (-q) = cubic 0 (-6*r^3) 0 q := by
    unfold phi cubic
    ring
  rw [hn]
  unfold psi
  rw [cubic_comp _ _ _ _ _ _ _ h]
  have hc : 5*(-6*r^3) = -6*r^2 := by
    linear_combination (-6*r^2)*hr
  calc
    _ = (5 * (-6 * r^3)) * q^2 := by unfold cubic; ring
    _ = _ := by rw [hc]

def phiWeighted (r a q : R) : R := cubic r (-3*r^3*a) (13*r^5*a^2) q

theorem phi_scaling (r a q : R) : phi r (a*q) = a * phiWeighted r a q := by
  unfold phi phiWeighted cubic
  ring

end Five
end DividedPivot

#print axioms DividedPivot.psi_phi
#print axioms DividedPivot.phi_psi
#print axioms DividedPivot.antidiagonal
#print axioms DividedPivot.oldPairDiscard
#print axioms DividedPivot.phi_scaling
#print axioms DividedPivot.psi_scaling
