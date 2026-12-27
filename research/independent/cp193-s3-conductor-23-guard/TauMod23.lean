/-
Ramanujan's congruence for tau modulo 23, in full: Delta = eta(z) eta(23 z) modulo 23.
Written with AI assistance (Claude, Anthropic). Lean v4.34.0-rc2, Mathlib 85e3a25e. CC BY 4.0.

Everything is stated with truncated products, so that no infinite product is needed:
`P N = prod_{k=1}^{N} (1 - X^k)`. For `N ≥ n` the coefficient of `X^n` in `P N ^ 24` is `tau (n+1)` and the
coefficient of `X^n` in `P N * (P N)(X^23)` is `a (n+1)`, where `sum a(n) q^n = q prod (1-q^n)(1-q^(23 n))`
(`coeff_stable_pow`, `coeff_stable_eta` below prove that these coefficients do not depend on `N ≥ n`).
-/
import Mathlib

open Polynomial

namespace TauMod23

/-- `P N = ∏_{k=1}^{N} (1 - X^k)` over a commutative ring. -/
noncomputable def P (R : Type*) [CommRing R] (N : ℕ) : R[X] := ∏ k ∈ Finset.Icc 1 N, (1 - X ^ k)

/-- Truncated `Delta / q`: `(P N)^24`. -/
noncomputable def deltaT (R : Type*) [CommRing R] (N : ℕ) : R[X] := P R N ^ 24

/-- Truncated `eta(z) eta(23 z) / q`: `P N * (P N)(X^23)`. -/
noncomputable def etaT (R : Type*) [CommRing R] (N : ℕ) : R[X] := P R N * expand R 23 (P R N)

/-- Over `ZMod 23` the two truncated products are equal as polynomials, for every `N`. -/
theorem deltaT_eq_etaT_zmod (N : ℕ) : deltaT (ZMod 23) N = etaT (ZMod 23) N := by
  have : Fact (Nat.Prime 23) := ⟨by norm_num⟩
  have h : P (ZMod 23) N ^ 23 = expand (ZMod 23) 23 (P (ZMod 23) N) := (ZMod.expand_card _).symm
  unfold deltaT etaT
  rw [show (24 : ℕ) = 1 + 23 from rfl, pow_add, pow_one, h]

lemma map_P (N : ℕ) : (P ℤ N).map (Int.castRingHom (ZMod 23)) = P (ZMod 23) N := by
  simp [P, Polynomial.map_prod]

/-- **Ramanujan's congruence modulo 23 (Wilton's form), truncated statement.** For every `N` and `n`, the
coefficient of `X^n` in `∏_{k≤N}(1-X^k)^24` and in `∏_{k≤N}(1-X^k)(1-X^(23k))` are congruent modulo 23. -/
theorem tau_congr_eta_mod23 (N n : ℕ) : (23 : ℤ) ∣ (deltaT ℤ N).coeff n - (etaT ℤ N).coeff n := by
  have h := congrArg (fun p => p.coeff n) (deltaT_eq_etaT_zmod N)
  have hd : (deltaT ℤ N).map (Int.castRingHom (ZMod 23)) = deltaT (ZMod 23) N := by
    simp [deltaT, map_P]
  have he : (etaT ℤ N).map (Int.castRingHom (ZMod 23)) = etaT (ZMod 23) N := by
    simp [etaT, map_P, Polynomial.map_expand]
  have h2 : ((deltaT ℤ N).coeff n : ZMod 23) = ((etaT ℤ N).coeff n : ZMod 23) := by
    have := h
    simp only [← hd, ← he, Polynomial.coeff_map] at this
    simpa using this
  have h3 : (((deltaT ℤ N).coeff n - (etaT ℤ N).coeff n : ℤ) : ZMod 23) = 0 := by
    push_cast; rw [h2]; ring
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 23).mp h3

/-! ## The truncation does not matter: coefficients of degree `n` are the same for every `N ≥ n` -/

lemma X_pow_dvd_P_sub (R : Type*) [CommRing R] (N M : ℕ) (h : N ≤ M) :
    (X : R[X]) ^ (N + 1) ∣ P R M - P R N := by
  induction M, h using Nat.le_induction with
  | base => simp
  | succ M hM ih =>
    have hs : P R (M + 1) = P R M * (1 - X ^ (M + 1)) := by
      unfold P; rw [Finset.prod_Icc_succ_top (by omega)]
    have : P R (M + 1) - P R N = (P R M - P R N) - X ^ (N + 1) * (X ^ (M - N) * P R M) := by
      rw [hs, ← mul_assoc, ← pow_add, show N + 1 + (M - N) = M + 1 by omega]; ring
    rw [this]
    exact dvd_sub ih (Dvd.intro _ rfl)

lemma coeff_eq_of_X_pow_dvd_sub {R : Type*} [CommRing R] {f g : R[X]} {m n : ℕ}
    (h : (X : R[X]) ^ m ∣ f - g) (hn : n < m) : f.coeff n = g.coeff n := by
  obtain ⟨c, hc⟩ := h
  have : (f - g).coeff n = 0 := by rw [hc, coeff_X_pow_mul']; exact if_neg (by omega)
  rw [coeff_sub] at this
  exact sub_eq_zero.mp this

/-- For `n ≤ N ≤ M`, `deltaT N` and `deltaT M` have the same coefficient of `X^n`. -/
theorem coeff_stable_pow (R : Type*) [CommRing R] {n N M : ℕ} (hn : n ≤ N) (h : N ≤ M) :
    (deltaT R M).coeff n = (deltaT R N).coeff n := by
  refine coeff_eq_of_X_pow_dvd_sub (m := N + 1) ?_ (by omega)
  exact (X_pow_dvd_P_sub R N M h).trans (sub_dvd_pow_sub_pow _ _ 24)

/-- For `n ≤ N ≤ M`, `etaT N` and `etaT M` have the same coefficient of `X^n`. -/
theorem coeff_stable_eta (R : Type*) [CommRing R] {n N M : ℕ} (hn : n ≤ N) (h : N ≤ M) :
    (etaT R M).coeff n = (etaT R N).coeff n := by
  refine coeff_eq_of_X_pow_dvd_sub (m := N + 1) ?_ (by omega)
  have h1 := X_pow_dvd_P_sub R N M h
  have h2 : (X : R[X]) ^ (N + 1) ∣ expand R 23 (P R M) - expand R 23 (P R N) := by
    obtain ⟨c, hc⟩ := h1
    rw [← map_sub, hc, map_mul, map_pow, expand_X, ← pow_mul]
    exact Dvd.dvd.mul_right (pow_dvd_pow _ (by omega)) _
  have h3 : etaT R M - etaT R N = (P R M - P R N) * expand R 23 (P R M)
      + P R N * (expand R 23 (P R M) - expand R 23 (P R N)) := by
    unfold etaT; ring
  rw [h3]
  exact dvd_add (h1.mul_right _) (h2.mul_left _)

/-! ## Statement with named sequences

`tau n` and `a23 n` are *defined here* by the products (they are not linked to Mathlib's discriminant form):
`sum tau(n) q^n = q prod (1 - q^k)^24` and `sum a23(n) q^n = q prod (1 - q^k)(1 - q^(23 k))`. The truncation at
`N = n` is harmless by `tau_eq` and `a23_eq`. -/

/-- Ramanujan's `tau(n)` for `n ≥ 1`, as the coefficient of `X^(n-1)` in `∏_{k ≤ n} (1 - X^k)^24`; `tau 0 = 0`. -/
noncomputable def tau (n : ℕ) : ℤ := if n = 0 then 0 else (deltaT ℤ n).coeff (n - 1)

/-- Coefficient `a(n)` of `q ∏ (1 - q^k)(1 - q^(23 k))` for `n ≥ 1`; `a23 0 = 0`. -/
noncomputable def a23 (n : ℕ) : ℤ := if n = 0 then 0 else (etaT ℤ n).coeff (n - 1)

theorem tau_eq {n N : ℕ} (hn : 0 < n) (h : n ≤ N) : tau n = (deltaT ℤ N).coeff (n - 1) := by
  unfold tau; rw [if_neg (by omega)]
  exact (coeff_stable_pow ℤ (by omega) h).symm

theorem a23_eq {n N : ℕ} (hn : 0 < n) (h : n ≤ N) : a23 n = (etaT ℤ N).coeff (n - 1) := by
  unfold a23; rw [if_neg (by omega)]
  exact (coeff_stable_eta ℤ (by omega) h).symm

/-- **tau(n) ≡ a(n) (mod 23) for every n.** -/
theorem tau_congr_a23 (n : ℕ) : (23 : ℤ) ∣ tau n - a23 n := by
  unfold tau a23
  split_ifs
  · simp
  · exact tau_congr_eta_mod23 n (n - 1)

/-- Anchor: `tau 1 = 1` and `a23 1 = 1` (the definitions are not degenerate). -/
theorem tau_one : tau 1 = 1 := by
  rw [tau_eq (N := 1) (by norm_num) le_rfl]
  simp [deltaT, P, Polynomial.coeff_zero_eq_eval_zero]

theorem a23_one : a23 1 = 1 := by
  rw [a23_eq (N := 1) (by norm_num) le_rfl]
  simp [etaT, P, Polynomial.coeff_zero_eq_eval_zero]

end TauMod23

#print axioms TauMod23.deltaT_eq_etaT_zmod
#print axioms TauMod23.tau_congr_eta_mod23
#print axioms TauMod23.coeff_stable_pow
#print axioms TauMod23.coeff_stable_eta
#print axioms TauMod23.tau_congr_a23
#print axioms TauMod23.tau_one
#print axioms TauMod23.a23_one
