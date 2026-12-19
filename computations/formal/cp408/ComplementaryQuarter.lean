import Mathlib.Algebra.Group.Subgroup.Lattice
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

/-!
# CP408 handed-quarter algebra and lower-cap correction

The additive statements identify the drift images of two raw output
words when a common invisible product term can cancel a visible
edit. The last arithmetic definitions verify the seven-slot
coefficient cutoffs of the supplied witness. They do not formalize
the physical placement of a quarter, the monic ring embedding, or
the observed input eligibility.
-/

namespace CP408Quarter

section WordIdentities
variable {R : Type*} [CommRing R]

theorem fixed_word_raw_changes (a b S T sigma tau : R) :
    a * ((S + sigma) - b) - a * (S - b) = a * sigma ∧
    b * ((T + tau) - a) - b * (T - a) = b * tau := by
  constructor <;> ring

/-- Adding the same hidden coefficient to the second observed word
and its total keeps the opposite quarter unchanged. -/
theorem hidden_word_total_cancellation (a b S T h : R) :
    a * ((S + h) - (b + h)) = a * (S - b) ∧
    (b + h) * (T - a) - b * (T - a) = h * (T - a) := by
  constructor <;> ring

end WordIdentities

section AdditiveIntersection
variable {A : Type*} [AddCommGroup A]

/-- At the shared phase the two physical raw differences are x-k and
y-k; keeping a given raw quarter seals precisely that difference. -/
def Drift (E D J : AddSubgroup A) (keepE keepB : Bool) (out : A) : Prop :=
  ∃ x ∈ E, ∃ y ∈ D, ∃ k ∈ J,
    (keepE = true → x - k = 0) ∧ (keepB = true → y - k = 0) ∧
      (x - k) + (y - k) = out

theorem tag_sum (h2 : ∀ k : A, k + k = 0) (x y k : A) :
    (x - k) + (y - k) = x + y := by
  calc
    (x - k) + (y - k) = x + y - (k + k) := by abel
    _ = x + y := by rw [h2, sub_zero]

theorem none_kept (E D J : AddSubgroup A) (h2 : ∀ k : A, k + k = 0) (q : A) :
    Drift E D J false false q ↔ q ∈ E ⊔ D := by
  constructor
  · rintro ⟨x,hx,y,hy,k,_,_,_,hq⟩
    exact AddSubgroup.mem_sup.2 ⟨x,hx,y,hy,(tag_sum h2 x y k).symm.trans hq⟩
  · intro h
    obtain ⟨x,hx,y,hy,hxy⟩ := AddSubgroup.mem_sup.1 h
    exact ⟨x,hx,y,hy,0,J.zero_mem,by simp,by simp,by simpa using hxy⟩

theorem e_kept (E D J : AddSubgroup A) (h2 : ∀ k : A, k + k = 0) (q : A) :
    Drift E D J true false q ↔ q ∈ (E ⊓ J) ⊔ D := by
  constructor
  · rintro ⟨x,hx,y,hy,k,hk,he,_,hq⟩
    have hxk : x = k := sub_eq_zero.mp (he rfl)
    exact AddSubgroup.mem_sup.2
      ⟨x,⟨hx,hxk ▸ hk⟩,y,hy,(tag_sum h2 x y k).symm.trans hq⟩
  · intro h
    obtain ⟨x,⟨hx,hxJ⟩,y,hy,hxy⟩ := AddSubgroup.mem_sup.1 h
    exact ⟨x,hx,y,hy,x,hxJ,by simp,by simp,(tag_sum h2 x y x).trans hxy⟩

theorem b_kept (E D J : AddSubgroup A) (h2 : ∀ k : A, k + k = 0) (q : A) :
    Drift E D J false true q ↔ q ∈ E ⊔ (D ⊓ J) := by
  constructor
  · rintro ⟨x,hx,y,hy,k,hk,_,hb,hq⟩
    have hyk : y = k := sub_eq_zero.mp (hb rfl)
    exact AddSubgroup.mem_sup.2
      ⟨x,hx,y,⟨hy,hyk ▸ hk⟩,(tag_sum h2 x y k).symm.trans hq⟩
  · intro h
    obtain ⟨x,hx,y,⟨hy,hyJ⟩,hxy⟩ := AddSubgroup.mem_sup.1 h
    exact ⟨x,hx,y,hy,y,hyJ,by simp,by simp,(tag_sum h2 x y y).trans hxy⟩

theorem both_kept (E D J : AddSubgroup A) (q : A) :
    Drift E D J true true q ↔ q = 0 := by
  constructor
  · rintro ⟨x,_,y,_,k,_,he,hb,hq⟩
    rw [he rfl, hb rfl, zero_add] at hq
    exact hq.symm
  · rintro rfl
    exact ⟨0,E.zero_mem,0,D.zero_mem,0,J.zero_mem,by simp,by simp,by simp⟩

end AdditiveIntersection

section MonicArithmetic

/-- In a monic slot U^j with coefficient c, this is its coefficient
image at the inherited physical cap. The model uses a tick of 7
per factor of 2. -/
def coefficientAt (j c N : Nat) : Nat :=
  c % 2 ^ ((N + 6 - j) / 7)

theorem hidden_word_at_15_not_16 :
    coefficientAt 1 (6^2) 15 = 0 ∧ coefficientAt 1 (6^2) 16 = 4 := by
  decide

theorem word_times_hidden_first_at_24 :
    coefficientAt 2 (6 * 6^2) 23 = 0 ∧ coefficientAt 2 (6 * 6^2) 24 = 8 := by
  decide

theorem upper_singleton_seal : 16 + 8 = 24 ∧ 15 + 8 = 23 ∧ 15 + 14 ≥ 24 := by
  decide

end MonicArithmetic
end CP408Quarter

#print axioms CP408Quarter.fixed_word_raw_changes
#print axioms CP408Quarter.hidden_word_total_cancellation
#print axioms CP408Quarter.tag_sum
#print axioms CP408Quarter.none_kept
#print axioms CP408Quarter.e_kept
#print axioms CP408Quarter.b_kept
#print axioms CP408Quarter.both_kept
#print axioms CP408Quarter.hidden_word_at_15_not_16
#print axioms CP408Quarter.word_times_hidden_first_at_24
#print axioms CP408Quarter.upper_singleton_seal
