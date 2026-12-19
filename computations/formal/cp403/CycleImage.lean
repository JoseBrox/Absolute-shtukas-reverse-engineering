import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Ideal.Span
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CP403

/-- Eliminate three head variables from an oriented four-cycle over any
commutative ring. No inversion or cancellation is required. -/
theorem oriented_cycle_image {R : Type*} [CommRing R]
    (d₀ d₁ d₂ d₃ y₀ y₁ y₂ y₃ : R) :
    (∃ x₀ x₁ x₂ x₃ : R,
      d₀ * x₀ + x₁ = y₀ ∧ d₁ * x₁ + x₂ = y₁ ∧
        d₂ * x₂ + x₃ = y₂ ∧ d₃ * x₃ + x₀ = y₃) ↔
    ∃ x₀ : R, (1 - d₀ * d₁ * d₂ * d₃) * x₀ =
      y₃ - d₃ * y₂ + d₃ * d₂ * y₁ - d₃ * d₂ * d₁ * y₀ := by
  constructor
  · rintro ⟨x₀, x₁, x₂, x₃, h₀, h₁, h₂, h₃⟩
    refine ⟨x₀, ?_⟩
    rw [← h₃, ← h₂, ← h₁, ← h₀]
    ring
  · rintro ⟨x₀, h⟩
    let x₁ := y₀ - d₀ * x₀
    let x₂ := y₁ - d₁ * x₁
    let x₃ := y₂ - d₂ * x₂
    refine ⟨x₀, x₁, x₂, x₃, ?_, ?_, ?_, ?_⟩
    · dsimp [x₁]
      ring
    · dsimp only [x₂]
      ring
    · dsimp only [x₃]
      ring
    · dsimp [x₃, x₂, x₁]
      linear_combination h

theorem oriented_cycle_image_ideal {R : Type*} [CommRing R]
    (d₀ d₁ d₂ d₃ y₀ y₁ y₂ y₃ : R) :
    (∃ x₀ x₁ x₂ x₃ : R,
      d₀ * x₀ + x₁ = y₀ ∧ d₁ * x₁ + x₂ = y₁ ∧
        d₂ * x₂ + x₃ = y₂ ∧ d₃ * x₃ + x₀ = y₃) ↔
    y₃ - d₃ * y₂ + d₃ * d₂ * y₁ - d₃ * d₂ * d₁ * y₀ ∈
      Ideal.span ({1 - d₀ * d₁ * d₂ * d₃} : Set R) := by
  rw [oriented_cycle_image, Ideal.mem_span_singleton]
  constructor
  · rintro ⟨x, h⟩
    exact ⟨x, h.symm⟩
  · rintro ⟨x, h⟩
    exact ⟨x, h.symm⟩

/-- Weights (2,2,2,1) on the tails and unit weights on the heads. -/
theorem seven_cycle_charge {R : Type*} [CommRing R] (y₀ y₁ y₂ y₃ : R) :
    (∃ x₀ x₁ x₂ x₃ : R,
      2 * x₀ + x₁ = y₀ ∧ 2 * x₁ + x₂ = y₁ ∧
        2 * x₂ + x₃ = y₂ ∧ x₃ + x₀ = y₃) ↔
    ∃ t : R, 7 * t = y₃ - y₂ + 2 * y₁ - 4 * y₀ := by
  have h := oriented_cycle_image (R := R) 2 2 2 1 y₀ y₁ y₂ y₃
  simp only [one_mul, mul_one] at h
  rw [h]
  constructor
  · rintro ⟨x, hx⟩
    refine ⟨-x, ?_⟩
    linear_combination hx
  · rintro ⟨x, hx⟩
    refine ⟨-x, ?_⟩
    linear_combination hx

theorem named_seven_witness_fails_mod_seven :
    ¬ (∃ x₀ x₁ x₂ x₃ : ZMod 7,
      2 * x₀ + x₁ = 0 ∧ 2 * x₁ + x₂ = 0 ∧
        2 * x₂ + x₃ = 0 ∧ x₃ + x₀ = 1) := by
  rw [seven_cycle_charge]
  rintro ⟨t, h⟩
  have h₇ : (7 : ZMod 7) = 0 := by decide
  simp [h₇] at h
  exact (by decide : (0 : ZMod 7) ≠ 1) h

theorem named_seven_witness_lifts_over_rationals :
    ∃ x₀ x₁ x₂ x₃ : ℚ,
      2 * x₀ + x₁ = 0 ∧ 2 * x₁ + x₂ = 0 ∧
        2 * x₂ + x₃ = 0 ∧ x₃ + x₀ = 1 := by
  rw [seven_cycle_charge]
  exact ⟨1 / 7, by norm_num⟩

end CP403

#print axioms CP403.oriented_cycle_image
#print axioms CP403.oriented_cycle_image_ideal
#print axioms CP403.seven_cycle_charge
#print axioms CP403.named_seven_witness_fails_mod_seven
#print axioms CP403.named_seven_witness_lifts_over_rationals
