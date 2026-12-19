import Mathlib.Tactic

namespace MonicSelectedDepth

theorem dyadic_transition (h : ℕ) (x : ℤ)
    (hx : (2 : ℤ)^(h+1) ∣ 2*x) : (2 : ℤ)^h ∣ x := by
  obtain ⟨k, hk⟩ := hx
  refine ⟨k, ?_⟩
  rw [pow_succ] at hk
  nlinarith only [hk]

section Auxiliary
variable {R : Type*} [CommRing R]

def dividedDifference (c w : R) : R :=
  c^6 - c^5*w + c^4*w^2 - c^3*w^3 + c^2*w^4 - c*w^5 + w^6

def quotientResidual (c w : R) : R :=
  c^2*(c^2-1) - c*(c^2-1)*w + c^4*w^2 - c^3*w^3 + c^2*w^4 - c*w^5 + w^6

theorem monic_factor (c w : R) (hw : w^7 = c) :
    (1+w^2) * dividedDifference c w = (c^2+1) * quotientResidual c w := by
  unfold dividedDifference quotientResidual
  linear_combination (w-c) * hw

theorem factor_witness_at_branch (c : R) : dividedDifference c (-c) = 7*c^6 := by
  unfold dividedDifference
  ring

theorem residual_unit_at_branch (c : R) :
    quotientResidual c (-c) + 1 = (c^2+1)*(5*c^4-3*c^2+1) := by
  unfold quotientResidual
  ring

end Auxiliary

#print axioms dyadic_transition
#print axioms monic_factor
#print axioms factor_witness_at_branch
#print axioms residual_unit_at_branch
end MonicSelectedDepth
