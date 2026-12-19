import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.Choose

import Mathlib.Data.Int.GCD
import Mathlib.Data.Int.Cast.Lemmas
import Mathlib.Data.Nat.Cast.Basic
namespace MarkedProductShift
abbrev Lane (R : Type*) := Fin 7 → R

def prev (i : Fin 7) : Fin 7 := ⟨(i.val+6)%7, Nat.mod_lt _ (by decide)⟩
def seam (i : Fin 7) : Nat := if i.val = 0 then 1 else 0

def moveU {R : Type*} [CommRing R] (v : Lane R) (i : Fin 7) : R :=
  (6 : R)^(seam i) * v (prev i)

def movePow {R : Type*} [CommRing R] : Nat → Lane R → Lane R
| 0, v => v
| n + 1, v => moveU (movePow n v)

def count : Nat → Fin 7 → Nat
| 0, _ => 0
| n + 1, i => seam i + count n (prev i)

def back : Nat → Fin 7 → Fin 7
| 0, i => i
| n + 1, i => back n (prev i)

def wrap (n : Nat) (i : Fin 7) : Nat := (n+6-i.val)/7
def dest (n : Nat) (i : Fin 7) : Fin 7 := ⟨(i.val+n)%7, Nat.mod_lt _ (by decide)⟩

theorem shift {R : Type*} [CommRing R] (n) (v : Lane R) (i : Fin 7) :
    movePow n v i = (6 : R)^(count n i) * v (back n i) := by
  induction n generalizing i with
  | zero => simp [movePow, count, back]
  | succ n ih => simp [movePow, moveU, count, back, ih, pow_add, mul_assoc]

abbrev Rows (n : Nat) : Prop := n = 8 ∨ n = 10 ∨ n = 11 ∨ n = 12
def Formula (n : Nat) := ∀ j : Fin 7, count n j = wrap n j ∧ dest n (back n j) = j
instance (n : Nat) : Decidable (Formula n) :=
  inferInstanceAs (Decidable (∀ j : Fin 7, count n j = wrap n j ∧ dest n (back n j) = j))

theorem verified_rows {n} (hn : Rows n) : Formula n := by
  rcases hn with rfl | rfl | rfl | rfl <;> decide

theorem exact_range {R : Type*} [CommRing R] {n} (hn : Rows n) (x : Lane R) :
    (∃ v : Lane R, movePow n v = x) ↔
      ∀ i, ∃ t : R, x i = (6 : R)^(wrap n i) * t := by
  constructor
  · rintro ⟨v, rfl⟩ i
    refine ⟨v (back n i), ?_⟩
    rw [shift, (verified_rows hn i).1]
  · intro h
    choose v hv using h
    refine ⟨fun i => v (dest n i), funext fun i => ?_⟩
    rw [shift, (verified_rows hn i).1, (verified_rows hn i).2, ← hv]

end MarkedProductShift
#print axioms MarkedProductShift.exact_range

namespace MarkedProductShift

theorem scalar_span_gcd {R : Type*} [CommRing R] (a b : Nat) (x : R) :
    (∃ u v : R, x = (a : R)*u + (b : R)*v) ↔
      ∃ z : R, x = (Nat.gcd a b : R)*z := by
  constructor
  · rintro ⟨u,v,huv⟩
    obtain ⟨c,hc⟩ := Nat.gcd_dvd_left a b
    obtain ⟨d,hd⟩ := Nat.gcd_dvd_right a b
    have hc' : (a : R) = (Nat.gcd a b : R) * (c : R) := by
      simpa only [Nat.cast_mul] using congrArg (Nat.cast : Nat → R) hc
    have hd' : (b : R) = (Nat.gcd a b : R) * (d : R) := by
      simpa only [Nat.cast_mul] using congrArg (Nat.cast : Nat → R) hd
    refine ⟨(c : R)*u + (d : R)*v, ?_⟩
    rw [huv, hc', hd', mul_add, mul_assoc, mul_assoc]
  · rintro ⟨z,hz⟩
    have hb : (Nat.gcd a b : R) =
        (a : R) * (Nat.gcdA a b : R) + (b : R) * (Nat.gcdB a b : R) := by
      simpa only [Int.cast_natCast, Int.cast_add, Int.cast_mul] using
        congrArg (Int.cast : Int → R) (Nat.gcd_eq_gcd_ab a b)
    refine ⟨(Nat.gcdA a b : R)*z, (Nat.gcdB a b : R)*z, ?_⟩
    rw [hz, hb, add_mul, mul_assoc, mul_assoc]

def scalarMask (k : Nat) (i : Fin 7) :=
  Nat.gcd (2 * 6 ^ wrap (2*k) i) (6 ^ wrap (7+k) i)

theorem product_ideal_mask {R : Type*} [CommRing R] {k : Nat}
    (hk : k = 4 ∨ k = 5) (x : Lane R) :
    (∃ a b : Lane R, x = fun i => 2 * movePow (2*k) a i + movePow (7+k) b i) ↔
    ∀ i, ∃ t : R, x i = (scalarMask k i : R)*t := by
  have ha : Rows (2*k) := by rcases hk with rfl | rfl <;> decide
  have hb : Rows (7+k) := by rcases hk with rfl | rfl <;> decide
  constructor
  · rintro ⟨a,b,rfl⟩ i
    apply (scalar_span_gcd _ _ _).mp
    refine ⟨a (back (2*k) i), b (back (7+k) i), ?_⟩
    dsimp only
    rw [shift, shift, (verified_rows ha i).1, (verified_rows hb i).1]
    simp only [Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pow, mul_assoc]
  · intro h
    have hs (i : Fin 7) := (scalar_span_gcd _ _ _).mpr (h i)
    choose v w hvw using hs
    let va : Lane R := fun i => (6 : R)^(wrap (2*k) i) * v i
    let wb : Lane R := fun i => (6 : R)^(wrap (7+k) i) * w i
    obtain ⟨a, aeq⟩ := (exact_range ha va).mpr (fun i => ⟨v i, rfl⟩)
    obtain ⟨b, beq⟩ := (exact_range hb wb).mpr (fun i => ⟨w i, rfl⟩)
    refine ⟨a,b,funext fun i => ?_⟩
    rw [aeq, beq, hvw i]
    simp only [va, wb, Nat.cast_mul, Nat.cast_ofNat, Nat.cast_pow, mul_assoc]

end MarkedProductShift
#print axioms MarkedProductShift.product_ideal_mask
