import Mathlib.Algebra.Polynomial.Div
import Mathlib.RingTheory.Ideal.Quotient.Operations
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

namespace MarkedPastingNonsplit

theorem noLinearSection {T M N : Type*} [Semiring T]
    [AddCommMonoid M] [Module T M] [AddCommMonoid N] [Module T N]
    (q : M → N) (u : T) (v : N) (hv : u • v = 0)
    (hLift : ∀ w : M, q w = v → u • w ≠ 0) :
    ¬ ∃ s : N →ₗ[T] M, Function.RightInverse s q := by
  rintro ⟨s, hs⟩
  apply hLift (s v) (hs v)
  calc
    u • s v = s (u • v) := (s.map_smul u v).symm
    _ = 0 := by rw [hv, map_zero]

open Polynomial

noncomputable section

variable (K : Type*) [CommRing K]

def shiftIdeal (n : ℕ) : Ideal (Polynomial K) :=
  Ideal.span { (X : Polynomial K) ^ n }

abbrev Trunc (n : ℕ) := Polynomial K ⧸ shiftIdeal K n

theorem shiftIdeal_le {a b : ℕ} (hab : a ≤ b) :
    shiftIdeal K b ≤ shiftIdeal K a := by
  rw [shiftIdeal, shiftIdeal, Ideal.span_singleton_le_span_singleton]
  exact pow_dvd_pow _ hab

def truncate {a b : ℕ} (hab : a ≤ b) :
    Trunc K b →ₗ[Polynomial K] Trunc K a :=
  (Ideal.Quotient.factorₐ (Polynomial K) (shiftIdeal_le K hab)).toLinearMap

theorem truncate_mk {a b : ℕ} (hab : a ≤ b) (f : Polynomial K) :
    truncate K hab (Ideal.Quotient.mk (shiftIdeal K b) f) =
      Ideal.Quotient.mk (shiftIdeal K a) f := rfl

/-- The actual coefficient of a truncated monic polynomial in its chosen Fin lane. -/
def lane {n : ℕ} (i : Fin n) (f : Trunc K n) : K :=
  (Quotient.out f).coeff i.val

theorem lane_mk {n : ℕ} (i : Fin n) (f : Polynomial K) :
    lane K i (Ideal.Quotient.mk (shiftIdeal K n) f) = f.coeff i.val := by
  let g := Quotient.out (Ideal.Quotient.mk (shiftIdeal K n) f)
  have heq : Ideal.Quotient.mk (shiftIdeal K n) g =
      Ideal.Quotient.mk (shiftIdeal K n) f := Ideal.Quotient.mk_out _
  have hm := (Ideal.Quotient.mk_eq_mk_iff_sub_mem g f).mp heq
  have hd : (X : Polynomial K)^n ∣ g - f := Ideal.mem_span_singleton.mp hm
  have hzero := (X_pow_dvd_iff.mp hd) i.val i.isLt
  have hcoeff : g.coeff i.val - f.coeff i.val = 0 := by
    simpa only [coeff_sub] using hzero
  exact sub_eq_zero.mp hcoeff

theorem lane_ext {n : ℕ} {u v : Trunc K n}
    (h : ∀ i : Fin n, lane K i u = lane K i v) : u = v := by
  obtain ⟨f, rfl⟩ := Ideal.Quotient.mk_surjective u
  obtain ⟨g, rfl⟩ := Ideal.Quotient.mk_surjective v
  apply (Ideal.Quotient.mk_eq_mk_iff_sub_mem f g).mpr
  apply Ideal.mem_span_singleton.mpr
  apply X_pow_dvd_iff.mpr
  intro i hi
  rw [coeff_sub, sub_eq_zero]
  simpa only [lane_mk] using h ⟨i, hi⟩

theorem lane_shift {a n : ℕ} (ha : a < n) (f : Trunc K n) :
    lane K ⟨a, ha⟩ ((X : Polynomial K)^a • f) =
      lane K ⟨0, Nat.zero_lt_of_lt ha⟩ f := by
  obtain ⟨g, rfl⟩ := Ideal.Quotient.mk_surjective f
  change lane K ⟨a, ha⟩
      (Ideal.Quotient.mk (shiftIdeal K n) (X^a * g)) =
    lane K ⟨0, Nat.zero_lt_of_lt ha⟩ (Ideal.Quotient.mk (shiftIdeal K n) g)
  rw [lane_mk, lane_mk]
  simpa only [zero_add] using (coeff_X_pow_mul g a 0)

/-- Quotient of one truncated nilpotent shift of length b to a shorter positive length a. -/
theorem truncated_nonsplit [Nontrivial K] {a b : ℕ} (ha : 0 < a) (hab : a < b) :
    ¬ ∃ s : Trunc K a →ₗ[Polynomial K] Trunc K b,
      Function.RightInverse s (truncate K hab.le) := by
  apply noLinearSection (truncate K hab.le) ((X : Polynomial K)^a) (1 : Trunc K a)
  · change Ideal.Quotient.mk (shiftIdeal K a) (X^a) * 1 = 0
    rw [mul_one, Ideal.Quotient.eq_zero_iff_mem]
    exact Ideal.subset_span (by simp)
  · intro w hw hzero
    obtain ⟨f, rfl⟩ := Ideal.Quotient.mk_surjective w
    have hc : f.coeff 0 = 1 := by
      have hw' : Ideal.Quotient.mk (shiftIdeal K a) f =
          Ideal.Quotient.mk (shiftIdeal K a) 1 := by
        simpa only [truncate_mk, map_one] using hw
      have h := congrArg (lane K (⟨0, ha⟩ : Fin a)) hw'
      simpa only [lane_mk, coeff_one_zero] using h
    have h := congrArg (lane K (⟨a, hab⟩ : Fin b)) hzero
    rw [lane_shift, lane_mk, hc] at h
    have hn : lane K (⟨a, hab⟩ : Fin b) (0 : Trunc K b) = 0 := by
      rw [← (Ideal.Quotient.mk (shiftIdeal K b)).map_zero, lane_mk, coeff_zero]
    exact one_ne_zero (h.trans hn)

theorem p2_length5_to4_nonsplit :
    ¬ ∃ s : Trunc (ZMod 2) 4 →ₗ[Polynomial (ZMod 2)] Trunc (ZMod 2) 5,
      Function.RightInverse s (truncate (ZMod 2) (by decide : 4 ≤ 5)) :=
  truncated_nonsplit (ZMod 2) (by decide) (by decide)

theorem p3_length3_to1_nonsplit :
    ¬ ∃ s : Trunc (ZMod 3) 1 →ₗ[Polynomial (ZMod 3)] Trunc (ZMod 3) 3,
      Function.RightInverse s (truncate (ZMod 3) (by decide : 1 ≤ 3)) :=
  truncated_nonsplit (ZMod 3) (by decide) (by decide)

#print axioms noLinearSection
#print axioms lane_mk
#print axioms lane_ext
#print axioms lane_shift
#print axioms truncated_nonsplit
#print axioms p2_length5_to4_nonsplit
#print axioms p3_length3_to1_nonsplit

end

end MarkedPastingNonsplit

