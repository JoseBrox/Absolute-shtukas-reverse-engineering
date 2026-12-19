import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Tauto

/-! Arithmetic lemmas for the normalized CP409 covering argument.
Lattice existence and its successive-minimum bounds are not formalized. -/
namespace CP409Covering

theorem cube_half_cancel (s : ℝ) (hs : 0 < s) (h : s^3 = 2) :
    s - 1/s^2 = s/2 ∧ 2*s*(s-1/s^2)^2 = 1 := by
  have hsq : s^2 ≠ 0 := by positivity
  have hi : 1/s^2 = s/2 := (div_eq_iff hsq).2 (by nlinarith)
  rw [hi]
  constructor
  · ring
  · calc
      2*s*(s-s/2)^2 = s^3/2 := by ring
      _ = 1 := by rw [h]; norm_num

theorem strict_cancel_product (s x y z : ℝ) (hs : 0 < s) (h : s^3 = 2)
    (hy : 0 ≤ y) (hz : 0 ≤ z)
    (hx' : x < s-1/s^2) (hy' : y < s-1/s^2) (hz' : z < 2*s) :
    x*y*z < 1 := by
  have haux := cube_half_cancel s hs h
  have hd : 0 < s-1/s^2 := by rw [haux.1]; positivity
  calc
    x*y*z ≤ (s-1/s^2)*(s-1/s^2)*z :=
      mul_le_mul_of_nonneg_right (mul_le_mul hx'.le hy'.le hy hd.le) hz
    _ < (s-1/s^2)*(s-1/s^2)*(2*s) :=
      mul_lt_mul_of_pos_left hz' (mul_pos hd hd)
    _ = 2*s*(s-1/s^2)^2 := by ring
    _ = 1 := haux.2

theorem cube_root_lower_rational (s b : ℝ) (hs : 0 < s) (h : s^3 = 2) (hb : s ≤ b) :
    (1259/1000 : ℝ) ≤ b := by
  have hr : (1259/1000 : ℝ)^3 < 2 := by norm_num
  have hr' : (1259/1000 : ℝ) < s := by
    by_contra! hle
    have hc : s^3 ≤ (1259/1000 : ℝ)^3 := pow_le_pow_left₀ hs.le hle _
    linarith
  exact hr'.le.trans hb

theorem sum_cubed_lt_480 (a b d : ℝ)
    (ha : 1 ≤ a) (hab : a ≤ b) (hbd : b ≤ d)
    (hprod : a*b*d ≤ 7) (hb : (1259/1000 : ℝ) ≤ b) :
    (a+b+d)^3 < 480 := by
  let r : ℝ := 1259/1000
  have hr0 : 0 < r := by norm_num [r]
  have hb0 : 0 < b := lt_of_lt_of_le zero_lt_one (ha.trans hab)
  have hd1 : 1 ≤ d := ha.trans (hab.trans hbd)
  have hsum : a+d ≤ 1+a*d := by
    have hmul := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hd1)
    nlinarith
  have had : a*d ≤ 7/b := (le_div_iff₀ hb0).2 (by nlinarith only [hprod])
  have hbd0 : b*d ≤ 7 := calc
    b*d ≤ a*(b*d) := by
      have hh := mul_le_mul_of_nonneg_right ha (show 0 ≤ b*d by positivity)
      simpa using hh
    _ ≤ 7 := by nlinarith only [hprod]
  have hbb : b*b ≤ 7 := (mul_le_mul_of_nonneg_left hbd hb0.le).trans hbd0
  have hrb : r*b ≤ 7 := (mul_le_mul_of_nonneg_right hb hb0.le).trans hbb
  have hmono : b + 7/b ≤ r + 7/r := by
    have hp : (b-r)*(r*b-7) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hb) (sub_nonpos.mpr hrb)
    apply (le_of_mul_le_mul_right ?_ (mul_pos hr0 hb0))
    have hrinv : 7/r*r = 7 := (div_mul_cancel₀ _ hr0.ne')
    have hbinv : 7/b*b = 7 := (div_mul_cancel₀ _ hb0.ne')
    calc
      (b+7/b)*(r*b) = b*(r*b)+7*r := by
        calc
          _ = b*(r*b)+(7/b*b)*r := by ring
          _ = _ := by rw [hbinv]
      _ ≤ r*(r*b)+7*b := by nlinarith only [hp]
      _ = (r+7/r)*(r*b) := by
        calc
          _ = r*(r*b)+(7/r*r)*b := by rw [hrinv]
          _ = _ := by ring
  have hall : a+b+d ≤ 1+r+7/r := by linarith [hsum, had, hmono]
  calc
    (a+b+d)^3 ≤ (1+r+7/r)^3 :=
      pow_le_pow_left₀ (by linarith [ha, hb0, hd1]) hall _
    _ < 480 := by norm_num [r]

theorem coordinate_large (s x y z : ℝ) (hs : 0 < s) (h : s^3 = 2)
    (hy : |y| < s) (hz : |z| < s) (hn : 1 ≤ |x| * |y| * |z|) :
    s/2 < |x| := by
  by_contra! hsmall
  have hyz : |y| * |z| < s*s := calc
    |y| * |z| ≤ s*|z| := mul_le_mul_of_nonneg_right hy.le (abs_nonneg z)
    _ < s*s := mul_lt_mul_of_pos_left hz hs
  have hh : |x| * |y| * |z| < 1 := calc
    |x| * |y| * |z| = |x| * (|y| * |z|) := by ring
    _ ≤ (s/2)*(|y| * |z|) := mul_le_mul_of_nonneg_right hsmall (by positivity)
    _ < (s/2)*(s*s) := mul_lt_mul_of_pos_left hyz (by positivity)
    _ = 1 := by nlinarith
  exact (not_lt_of_ge hn) hh

theorem same_sign_gap (s x y : ℝ) (_hs : 0 < s)
    (hx : s/2 < |x|) (hx' : |x| < s) (hy : s/2 < |y|) (hy' : |y| < s)
    (hxy : 0 ≤ x*y) : |x-y| < s/2 := by
  apply abs_lt.mpr
  by_cases hn : 0 ≤ x
  · rw [abs_of_nonneg hn] at hx hx'
    have hyn : 0 ≤ y := nonneg_of_mul_nonneg_right hxy (by linarith)
    rw [abs_of_nonneg hyn] at hy hy'
    constructor <;> linarith
  · have hn' : x < 0 := lt_of_not_ge hn
    have hyn : y ≤ 0 := nonpos_of_mul_nonneg_right hxy hn'
    rw [abs_of_nonpos hn'.le] at hx hx'
    rw [abs_of_nonpos hyn] at hy hy'
    constructor <;> linarith

theorem all_signs_cancel (s : ℝ) (u v : Fin 3 → ℝ) (hs : 0 < s) (h : s^3 = 2)
    (us : ∀ i, |u i| < s) (vs : ∀ i, |v i| < s)
    (un : 1 ≤ |u 0| * |u 1| * |u 2|) (vn : 1 ≤ |v 0| * |v 1| * |v 2|) :
    ∃ e : ℝ, (e = 1 ∨ e = -1) ∧ |u 0-e*v 0| * |u 1-e*v 1| * |u 2-e*v 2| < 1 := by
  have big (w : Fin 3 → ℝ) (ws : ∀ i, |w i| < s)
      (wn : 1 ≤ |w 0| * |w 1| * |w 2|) : ∀ i, s/2 < |w i| := by
    intro i
    have hi : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases hi with rfl | rfl | rfl
    · exact coordinate_large s _ _ _ hs h (ws 1) (ws 2) wn
    · exact coordinate_large s _ _ _ hs h (ws 0) (ws 2) (by nlinarith only [wn])
    · exact coordinate_large s _ _ _ hs h (ws 0) (ws 1) (by nlinarith only [wn])
  have hg (e : ℝ) (he : e = 1 ∨ e = -1) (i : Fin 3) : |u i - e*v i| < 2*s := by
    have he' : |e*v i| = |v i| := by
      rcases he with rfl | rfl <;> simp
    have ht := abs_sub_le (u i) 0 (e*v i)
    simp only [sub_zero, zero_sub, abs_neg, he'] at ht
    linarith [us i, vs i]
  have hc (e : ℝ) (he : e = 1 ∨ e = -1) (i : Fin 3)
      (hh : 0 ≤ u i*(e*v i)) : |u i-e*v i| < s-1/s^2 := by
    rw [(cube_half_cancel s hs h).1]
    have he' : |e*v i| = |v i| := by
      rcases he with rfl | rfl <;> simp
    exact same_sign_gap s _ _ hs (big u us un i) (us i)
      (by rw [he']; exact big v vs vn i) (by rw [he']; exact vs i) hh
  have hpair (e : ℝ) (he : e = 1 ∨ e = -1)
      (j k l : Fin 3) (hj : 0 ≤ u j*(e*v j)) (hk : 0 ≤ u k*(e*v k)) :
       |u j-e*v j| * |u k-e*v k| * |u l-e*v l| < 1 :=
    strict_cancel_product s _ _ _ hs h (abs_nonneg _) (abs_nonneg _)
      (hc e he j hj) (hc e he k hk) (hg e he l)
  have hchoose (a b c : Prop) [Decidable a] [Decidable b] [Decidable c] :
      (a ∧ b) ∨ (a ∧ c) ∨ (b ∧ c) ∨ (¬a ∧ ¬b) ∨ (¬a ∧ ¬c) ∨ (¬b ∧ ¬c) := by
    tauto
  have hp (i : Fin 3) (hi : 0 ≤ u i*v i) : 0 ≤ u i*((1:ℝ)*v i) := by simpa
  have hn (i : Fin 3) (hi : ¬0 ≤ u i*v i) : 0 ≤ u i*((-1:ℝ)*v i) := by
    simpa using neg_nonneg.mpr (le_of_not_ge hi)
  rcases hchoose (0 ≤ u 0*v 0) (0 ≤ u 1*v 1) (0 ≤ u 2*v 2) with H|H|H|H|H|H
  · exact ⟨1, Or.inl rfl, hpair 1 (Or.inl rfl) 0 1 2 (hp 0 H.1) (hp 1 H.2)⟩
  · exact ⟨1, Or.inl rfl, by nlinarith only [hpair 1 (Or.inl rfl) 0 2 1 (hp 0 H.1) (hp 2 H.2)]⟩
  · exact ⟨1, Or.inl rfl, by nlinarith only [hpair 1 (Or.inl rfl) 1 2 0 (hp 1 H.1) (hp 2 H.2)]⟩
  · exact ⟨-1, Or.inr rfl, hpair (-1) (Or.inr rfl) 0 1 2 (hn 0 H.1) (hn 1 H.2)⟩
  · exact ⟨-1, Or.inr rfl, by nlinarith only [hpair (-1) (Or.inr rfl) 0 2 1 (hn 0 H.1) (hn 2 H.2)]⟩
  · exact ⟨-1, Or.inr rfl, by nlinarith only [hpair (-1) (Or.inr rfl) 1 2 0 (hn 1 H.1) (hn 2 H.2)]⟩

end CP409Covering

#print axioms CP409Covering.cube_half_cancel
#print axioms CP409Covering.strict_cancel_product
#print axioms CP409Covering.cube_root_lower_rational
#print axioms CP409Covering.sum_cubed_lt_480
#print axioms CP409Covering.coordinate_large
#print axioms CP409Covering.same_sign_gap
#print axioms CP409Covering.all_signs_cancel
