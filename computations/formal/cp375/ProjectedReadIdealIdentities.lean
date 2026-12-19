import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The three principal-ideal identities in the CP-375 finite copy-read
comparison, in witness form. No integral-domain or cancellation hypothesis
is imposed. The physical atlas and graph connectivity are not formalized here. -/

namespace ProjectedReadIdealIdentities

variable {R : Type*} [CommRing R] (u : R) (hu : u^7 = 6)
include hu

theorem constant_domain (x : R) :
    ((∃ b : R, x = u^5 * b) ∧ (∃ a : R, 2*x = u^7*a)) ↔
      ∃ a b : R, x = u^7*a + 3*u^5*b := by
  constructor
  · rintro ⟨⟨b,hb⟩,⟨a,ha⟩⟩
    refine ⟨-a,b,?_⟩
    calc
      x = 3*x - 2*x := by ring
      _ = u^7*(-a) + 3*u^5*b := by rw [ha]; linear_combination 3*hb
  · rintro ⟨a,b,rfl⟩
    refine ⟨⟨u^2*a + 3*b, by ring⟩,⟨2*a + u^5*b,?_⟩⟩
    linear_combination -(u^5*b)*hu

theorem pointwise_domain (x : R) :
    ((∃ c : R, x = u^4*c) ∧ (∃ a b : R, 2*x = 2*u^8*a + u^11*b)) ↔
      ∃ a b : R, x = u^8*a + 3*u^4*b := by
  constructor
  · rintro ⟨⟨c,hc⟩,⟨a,b,hab⟩⟩
    refine ⟨a,c-u^4*a-2*b,?_⟩
    linear_combination 3*hc - hab - (u^4*b)*hu
  · rintro ⟨a,b,rfl⟩
    refine ⟨⟨u^4*a+3*b, by ring⟩,⟨a,b,?_⟩⟩
    linear_combination -(u^4*b)*hu

theorem weighted_control_domain (x : R) :
    ((∃ c : R, x = u^7*c) ∧ (∃ a b : R, x = u^8*a + 3*u^4*b)) ↔
      ∃ a b : R, x = u^8*a + 3*u^7*b := by
  constructor
  · rintro ⟨⟨c,hc⟩,⟨a,b,hab⟩⟩
    refine ⟨a-u^3*b,c-u*a,?_⟩
    linear_combination 3*hc - 2*hab + (u^4*b)*hu
  · rintro ⟨a,b,rfl⟩
    exact ⟨⟨u*a+3*b, by ring⟩,⟨a,u^3*b,by ring⟩⟩

#print axioms constant_domain
#print axioms pointwise_domain
#print axioms weighted_control_domain

end ProjectedReadIdealIdentities
