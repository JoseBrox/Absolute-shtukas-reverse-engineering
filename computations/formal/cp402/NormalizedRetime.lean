import Mathlib.LinearAlgebra.Isomorphisms
import Mathlib.LinearAlgebra.Prod
import Mathlib.Tactic.Abel

/-!
# CP402 normalized fixed-word retiming: additive algebra

Verifies the residual coordinate identities and the quotient by the
intersection of the two kernels. In the application, the eligible
old long total has already been expressed as w • L, and the inputs
are the actual short, old left-long and independent right-long total
classes. This does not formalize eligibility, physical phase caps,
the transported atlas, or the monic exponent calculations.
-/

namespace CP402NormalizedRetime

variable {R C D : Type*} [CommRing R]
  [AddCommGroup C] [Module R C] [AddCommGroup D] [Module R D]

def weight (w : R) : C →ₗ[R] C where
  toFun x := w • x
  map_add' x y := smul_add w x y
  map_smul' a x := by
    change w • (a • x) = a • (w • x)
    rw [smul_smul, smul_smul, mul_comm w a]

theorem coarse_pair (π : C →ₗ[R] D) (w : R) (L X r : C)
    (hX : π X = π (w • L)) (hr : π r = π (w • L)) :
    (π (L - r), π (w • X - r)) = (π (L - r), -(w • π (L - r))) := by
  apply Prod.ext
  · rfl
  · change π (w • X - r) = -(w • π (L - r))
    calc
      π (w • X - r) = w • π r - π r := by rw [map_sub, map_smul, hX, ← hr]
      _ = -(w • π (L - r)) := by rw [map_sub, smul_sub, neg_sub, hr, map_smul]

theorem alternate_coarse_anchor (π : C →ₗ[R] D) (w : R) (L X r : C)
    (hX : π X = π (w • L)) (hr : π r = π (w • L)) :
    π (L - w • X) = (1 + w) • π (L - r) := by
  have h := congrArg Prod.snd (coarse_pair π w L X r hX hr)
  change π (w • X - r) = -(w • π (L - r)) at h
  calc
    π (L - w • X) = π (L - r) - π (w • X - r) := by
      simp only [map_sub]
      abel
    _ = (1 + w) • π (L - r) := by
      rw [h, add_smul, one_smul, sub_neg_eq_add]

def receiver (π : C →ₗ[R] D) (w : R) : C →ₗ[R] (D × C) :=
  π.prod (-(weight w))

theorem receiver_apply (π : C →ₗ[R] D) (w : R) (Y : C) :
    receiver π w Y = (π Y, -(w • Y)) := rfl

theorem absolute_residual (π : C →ₗ[R] D) (w : R) (L X r : C)
    (hXr : π X = π r) (hr : r = w • L) :
    (π (L - r), w • X - r) = receiver π w (L - X) := by
  rw [receiver_apply]
  apply Prod.ext
  · change π (L - r) = π (L - X)
    simp only [map_sub, hXr]
  · change w • X - r = -(w • (L - X))
    rw [hr, smul_sub, neg_sub]

theorem realize_every_difference (w : R) (u : Rˣ) (hu : (u : R) = 1 - w)
    (Y : C) : ∃ L : C, L - w • L = Y := by
  refine ⟨((u⁻¹ : Rˣ) : R) • Y, ?_⟩
  calc
    _ = (1 - w) • (((u⁻¹ : Rˣ) : R) • Y) := by rw [sub_smul, one_smul]
    _ = Y := by simp [← hu, smul_smul]

theorem receiver_ker (π : C →ₗ[R] D) (w : R) :
    (receiver π w).ker = π.ker ⊓ (weight w : C →ₗ[R] C).ker := by
  ext Y
  simp only [Submodule.mem_inf, LinearMap.mem_ker, receiver_apply,
    Prod.mk_eq_zero, neg_eq_zero]
  rfl

noncomputable def quotientReceiverEquiv (π : C →ₗ[R] D) (w : R) :
    (C ⧸ (π.ker ⊓ (weight w : C →ₗ[R] C).ker)) ≃ₗ[R]
      LinearMap.range (receiver π w) :=
  (Submodule.quotEquivOfEq _ _ (receiver_ker π w).symm).trans
    (receiver π w).quotKerEquivRange

theorem conditional_range_iff (π : C →ₗ[R] D) (w : R) (z : C) :
    (0, z) ∈ (receiver π w).range ↔ ∃ Y ∈ π.ker, w • Y = z := by
  constructor
  · rintro ⟨Y, hY⟩
    rw [receiver_apply] at hY
    have h₁ : π Y = 0 := congrArg Prod.fst hY
    have h₂ := congrArg Prod.snd hY
    refine ⟨-Y, ?_, ?_⟩
    · simp [LinearMap.mem_ker, h₁]
    · simpa only [smul_neg] using h₂
  · rintro ⟨Y, hY, hz⟩
    refine ⟨-Y, ?_⟩
    simp [receiver_apply, LinearMap.mem_ker.mp hY, smul_neg, hz]

theorem no_linear_split_of_killing_scalar {E : Type*} [AddCommGroup E] [Module R E]
    (p : E →ₗ[R] D) (t : R) (x : E)
    (hD : ∀ d : D, t • d = 0)
    (hK : ∀ y : E, y ∈ p.ker → t • y = 0)
    (hx : t • x ≠ 0) :
    ¬ ∃ s : D →ₗ[R] E, ∀ d, p (s d) = d := by
  rintro ⟨s, hs⟩
  have hk : x - s (p x) ∈ p.ker := by
    simp [LinearMap.mem_ker, map_sub, hs]
  apply hx
  calc
    t • x = t • (x - s (p x)) + t • s (p x) := by rw [smul_sub]; abel
    _ = 0 := by
      rw [hK _ hk, ← map_smul, hD, map_zero, add_zero]

end CP402NormalizedRetime

#print axioms CP402NormalizedRetime.coarse_pair
#print axioms CP402NormalizedRetime.alternate_coarse_anchor
#print axioms CP402NormalizedRetime.absolute_residual
#print axioms CP402NormalizedRetime.realize_every_difference
#print axioms CP402NormalizedRetime.receiver_ker
#print axioms CP402NormalizedRetime.quotientReceiverEquiv
#print axioms CP402NormalizedRetime.conditional_range_iff
#print axioms CP402NormalizedRetime.no_linear_split_of_killing_scalar
