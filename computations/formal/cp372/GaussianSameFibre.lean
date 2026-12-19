import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace GaussianSameFibre

theorem primitiveMinor (R : Type*) [CommRing R] (u : R) :
    u * (2 * u + 1) - (2 * u - 1) * (u + 1) = 1 := by
  ring

theorem kernelCrossProduct (R : Type*) [CommRing R] (u : R) :
    ((u + 1) * (-2 * u) - u * 0, u * 1 - u * (-2 * u),
      u * 0 - (u + 1) * 1) =
    ((-2 * u) * (u + 1), u * (2 * u + 1), -(u + 1)) := by
  have h₀ : (u + 1) * (-2 * u) - u * 0 = (-2 * u) * (u + 1) := by ring
  have h₁ : u * 1 - u * (-2 * u) = u * (2 * u + 1) := by ring
  have h₂ : u * 0 - (u + 1) * 1 = -(u + 1) := by ring
  rw [h₀, h₁, h₂]

theorem kernelReconstruction (R : Type*) [CommRing R] (u x y z : R)
    (h : (-2 * u) * (u + 1) * x + u * (2 * u + 1) * y - (u + 1) * z = 0) :
    let t := 2 * u * x + z - (2 * u - 1) * y
    let s := x - u * t
    x = u * t + s ∧ y = (u + 1) * t ∧ z = u * t - 2 * u * s := by
  dsimp only
  constructor
  · ring
  constructor
  · linear_combination h
  · linear_combination (2 * u - 1) * h

theorem archDominanceIdentity (u : ℂ) :
    Complex.normSq (2 * (u + 1)) - Complex.normSq (2 * u + 1) =
      4 * u.re + 3 := by
  simp [Complex.normSq_apply, Complex.mul_re, Complex.mul_im,
    Complex.add_re, Complex.add_im]
  ring

theorem archWedgeIdentity (u : ℂ) :
    Complex.normSq (2 * u + 1)^2 - 16 * Complex.normSq u * Complex.normSq (u + 1) =
      8 * (u * (u + 1)).re + 1 := by
  simp [Complex.normSq_apply, Complex.mul_re, Complex.mul_im,
    Complex.add_re, Complex.add_im]
  ring

theorem archWedgeSign (m n : ℤ) (hm : 1 ≤ m) (hn : 1 ≤ n) :
    0 ≤ 8 * (m*m + m - n*n) + 1 ↔ n ≤ m := by
  constructor
  · intro h
    by_contra hmn
    have hg : m + 1 ≤ n := by omega
    have hp : 0 ≤ (n - (m + 1)) * (n + m + 1) :=
      mul_nonneg (by omega) (by omega)
    nlinarith
  · intro hmn
    have hp : 0 ≤ (m-n) * (m+n) := mul_nonneg (by omega) (by omega)
    nlinarith

theorem archMaximum (u : ℂ) (hm : 0 ≤ u.re) (hn : 1 ≤ Complex.normSq u) :
    max (Complex.normSq (2*u+1))
      (max (Complex.normSq (u*(2*u+1)))
        (max (Complex.normSq (-(u+1))) (Complex.normSq (-2*u*(u+1))))) =
      4 * Complex.normSq u * Complex.normSq (u+1) := by
  have hTwo : Complex.normSq (2 : ℂ) = 4 := by
    norm_num [Complex.normSq_apply]
  have hprod : Complex.normSq (2*(u+1)) = 4 * Complex.normSq (u+1) := by
    rw [Complex.normSq_mul, hTwo]
  have hnegTwo : Complex.normSq (-2 : ℂ) = 4 := by
    rw [Complex.normSq_neg, hTwo]
  have h₁ : Complex.normSq (2*u+1) ≤ 4 * Complex.normSq (u+1) := by
    have H := archDominanceIdentity u
    rw [hprod] at H
    linarith
  have h₂ : Complex.normSq u * Complex.normSq (2*u+1)
      ≤ 4 * Complex.normSq u * Complex.normSq (u+1) := by
    calc
      _ ≤ Complex.normSq u * (4 * Complex.normSq (u+1)) :=
        mul_le_mul_of_nonneg_left h₁ (Complex.normSq_nonneg _)
      _ = _ := by ring
  have h₃ : Complex.normSq (2*u+1) ≤ Complex.normSq u * Complex.normSq (2*u+1) := by
    calc
      _ = 1 * Complex.normSq (2*u+1) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right hn (Complex.normSq_nonneg _)
  have h₄ : Complex.normSq (u+1) ≤ 4 * Complex.normSq u * Complex.normSq (u+1) := by
    calc
      _ = 1 * Complex.normSq (u+1) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right (by linarith) (Complex.normSq_nonneg _)
  rw [Complex.normSq_neg, Complex.normSq_mul u, Complex.normSq_mul (-2*u),
      Complex.normSq_mul (-2), hnegTwo]
  rw [max_eq_right h₄, max_eq_right h₂, max_eq_right (h₃.trans h₂)]

theorem squareGuardWedge (m n : ℤ) (hm : 1 ≤ m) (hn : 1 ≤ n) :
    let u : ℂ := (m : ℂ) + (n : ℂ) * Complex.I
    16 * Complex.normSq u * Complex.normSq (u+1) ≤ Complex.normSq (2*u+1)^2 ↔ n ≤ m := by
  dsimp only
  rw [← sub_nonneg, archWedgeIdentity]
  have hRe : (((m : ℂ) + (n : ℂ) * Complex.I) *
      ((m : ℂ) + (n : ℂ) * Complex.I + 1)).re = ((m*m + m - n*n : ℤ) : ℝ) := by
    push_cast
    simp [Complex.mul_re, Complex.mul_im, Complex.add_re, Complex.add_im]
    ring
  rw [hRe]
  exact_mod_cast archWedgeSign m n hm hn

#print axioms primitiveMinor
#print axioms kernelReconstruction
#print axioms archMaximum
#print axioms squareGuardWedge
end GaussianSameFibre
