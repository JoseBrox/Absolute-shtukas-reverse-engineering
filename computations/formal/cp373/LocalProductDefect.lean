import Mathlib.RingTheory.Ideal.Operations
import Mathlib.Tactic.Ring

namespace MarkedProductPasting

variable {R : Type*} [CommRing R]

def pairProductSum (x B x' B' : R) : R :=
  x * x' + (B - x) * (B' - x')

def splitDefect (u a b s t a' b' s' t' : R) : R :=
  pairProductSum (u^4*a) (u^7*s) (u^4*a') (u^7*s') -
    pairProductSum (u^5*b) (u^7*t) (u^5*b') (u^7*t')

def chartDefect (u a b c a' b' c' : R) : R :=
  splitDefect u a b c c a' b' c' c'

def closureIdeal (u : R) : Ideal R :=
  Ideal.span ({2*u^8, u^11} : Set R)

def spanOfChartDefects (u : R) : Ideal R :=
  Ideal.span { z : R | ∃ a b c a' b' c', z = chartDefect u a b c a' b' c' }

/-- Both inputs may have separate short and long totals in the declared total ideal. -/
theorem splitDefect_formula (u a b s t a' b' s' t' : R) :
    splitDefect u a b s t a' b' s' t' =
      (2*u^8) * (a*a' - u^2*b*b') +
        u^11 * (u*(t*b' + t'*b) - (s*a' + s'*a) + u^3*(s*s' - t*t')) := by
  unfold splitDefect pairProductSum
  ring

theorem shortTotal_formula (u a c a' c' : R) :
    pairProductSum (u^4*a) (u^7*c) (u^4*a') (u^7*c') =
      u^7 * (2*u*a*a' - u^4*(c*a' + c'*a) + u^7*c*c') := by
  unfold pairProductSum
  ring

theorem longTotal_formula (u b c b' c' : R) :
    pairProductSum (u^5*b) (u^7*c) (u^5*b') (u^7*c') =
      u^7 * (2*u^3*b*b' - u^5*(c*b' + c'*b) + u^7*c*c') := by
  unfold pairProductSum
  ring

theorem splitDefect_mem (u a b s t a' b' s' t' : R) :
    splitDefect u a b s t a' b' s' t' ∈ closureIdeal u := by
  rw [splitDefect_formula]
  have h₁ : 2*u^8 ∈ closureIdeal u := Ideal.subset_span (by simp)
  have h₂ : u^11 ∈ closureIdeal u := Ideal.subset_span (by simp)
  exact (closureIdeal u).add_mem ((closureIdeal u).mul_mem_right _ h₁)
    ((closureIdeal u).mul_mem_right _ h₂)

theorem fixedFactor_formula (u a' b' c' : R) :
    chartDefect u 1 0 0 a' b' c' = (2*u^8)*a' - u^11*c' := by
  unfold chartDefect splitDefect pairProductSum
  ring

theorem exactClosureIdeal (u : R) : spanOfChartDefects u = closureIdeal u := by
  apply le_antisymm
  · apply Ideal.span_le.mpr
    rintro z ⟨a, b, c, a', b', c', rfl⟩
    exact splitDefect_mem u a b c c a' b' c' c'
  · apply Ideal.span_le.mpr
    intro z hz
    rcases (show z = 2*u^8 ∨ z = u^11 from by simpa using hz) with rfl | rfl
    · apply Ideal.subset_span
      exact ⟨1, 0, 0, 1, 0, 0, by rw [fixedFactor_formula]; ring⟩
    · apply Ideal.subset_span
      exact ⟨1, 0, 0, 0, 0, -1, by rw [fixedFactor_formula]; ring⟩

theorem fixedFactor_image (u z : R) :
    z ∈ closureIdeal u ↔ ∃ x B, z = chartDefect u 1 0 0 x 0 B := by
  constructor
  · intro hz
    obtain ⟨x, y, h⟩ := Ideal.mem_span_pair.mp hz
    refine ⟨x, -y, ?_⟩
    rw [fixedFactor_formula, ← h]
    ring
  · rintro ⟨x, B, rfl⟩
    exact splitDefect_mem u 1 0 0 0 x 0 B B

#print axioms fixedFactor_image
#print axioms splitDefect_formula
#print axioms shortTotal_formula
#print axioms longTotal_formula
#print axioms splitDefect_mem
#print axioms fixedFactor_formula
#print axioms exactClosureIdeal

end MarkedProductPasting

