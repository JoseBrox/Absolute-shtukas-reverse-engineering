import Mathlib.Algebra.DualNumber
import Mathlib.LinearAlgebra.Prod
import Mathlib.LinearAlgebra.Isomorphisms
import Mathlib.Tactic.Abel

/-!
# CP401 highest two-layer cycle witness: abstract residue module

This verifies the signed comparison relation on a two-coordinate residue
module, its equivariance for the head-to-tip shift, the finite clipped
error, and the injectivity forced by a fixed scalar-compatible refinement.
The actual phase-38/41 marks, the prime-local identifications, and the
placement of raw arrows are the inputs of the written CP401 proof, not
conclusions of this certificate.
-/

namespace CP401HighestChain

variable {A : Type*} [CommRing A]

abbrev Chain (A : Type*) := A × A
abbrev Requests (A : Type*) := Chain A × Chain A × Chain A

def tip (a : A) : Chain A := (0, a)

def shift : Chain A →ₗ[A] Chain A :=
  (0 : Chain A →ₗ[A] A).prod (LinearMap.fst A A A)

@[simp] theorem shift_apply (x : Chain A) : shift x = tip x.1 := rfl

theorem shift_twice (x : Chain A) : shift (shift x) = 0 := by
  simp [tip]

def compare (X l r : Chain A) : Requests A := (l - X, l - r, r - X)
def defect (v : Requests A) : Chain A := v.1 - v.2.1 - v.2.2
def shiftRequests (v : Requests A) : Requests A :=
  (shift v.1, shift v.2.1, shift v.2.2)

theorem shift_defect (v : Requests A) : defect (shiftRequests v) = shift (defect v) := by
  simp only [defect, shiftRequests, map_sub]

private theorem defect_zero_of_compare (X l r : Chain A) : defect (compare X l r) = 0 := by
  apply Prod.ext
  · change l.1 - X.1 - (l.1 - r.1) - (r.1 - X.1) = 0
    abel
  · change l.2 - X.2 - (l.2 - r.2) - (r.2 - X.2) = 0
    abel

/-- At cap reading the head only, the three values (0,0,tip a) carry no
visible cycle error. At the full two-coordinate read the error is the tip. -/
theorem clipped_tip_error (a : A) :
    defect (0, 0, tip a) = tip (-a) ∧ (defect (0, 0, tip a)).1 = 0 := by
  simp [defect, tip]

theorem nonzero_tip_no_joint (a : A) (ha : a ≠ 0) :
    ¬ ∃ X l r : Chain A, compare X l r = (0, 0, tip a) := by
  rintro ⟨X,l,r,h⟩
  have hz : defect (0, 0, tip a) = 0 := h ▸ defect_zero_of_compare X l r
  have hs : -a = 0 := congrArg Prod.snd ((clipped_tip_error a).1.symm.trans hz)
  exact ha (neg_eq_zero.mp hs)

/-- All three pairs in the one-tip failure have actual module lifts with
no head contribution, so the error is invisible in all pair checks. -/
theorem tip_pairs_lift (a : A) :
    compare (0 : Chain A) 0 0 = (0,0,0) ∧
    compare (0 : Chain A) 0 (tip a) = (0,-tip a,tip a) ∧
    compare (0 : Chain A) (tip a) (tip a) = (tip a,0,tip a) := by
  simp [compare]

variable {E : Type*} [AddCommGroup E] [Module A E]

/-- A fixed linear map compatible with the head-to-tip shift cannot keep
the tip faithfully and lose a nonzero head. No field hypothesis on A. -/
theorem standalone_injective (f : Chain A →ₗ[A] E) (W : E →ₗ[A] E)
    (commute : ∀ x, f (shift x) = W (f x))
    (tipInjective : Function.Injective (fun a : A => f (tip a))) :
    Function.Injective f := by
  intro x y heq
  have hxy : x.1 = y.1 := tipInjective (by
    change f (tip x.1) = f (tip y.1)
    rw [← shift_apply x, ← shift_apply y, commute, commute, heq])
  have hd : x - y = tip (x.2 - y.2) := by
    apply Prod.ext
    · change x.1 - y.1 = 0
      rw [hxy, sub_self]
    · rfl
  have hh : f (tip (x.2 - y.2)) = f (tip 0) := by
    rw [← hd, map_sub, heq, sub_self]
    change 0 = f 0
    rw [map_zero]
  have hy : x.2 = y.2 := sub_eq_zero.mp (tipInjective hh)
  exact Prod.ext hxy hy

noncomputable def standaloneRangeEquiv (f : Chain A →ₗ[A] E) (W : E →ₗ[A] E)
    (commute : ∀ x, f (shift x) = W (f x))
    (tipInjective : Function.Injective (fun a : A => f (tip a))) :
    Chain A ≃ₗ[A] LinearMap.range f :=
  LinearEquiv.ofInjective f (standalone_injective f W commute tipInjective)

/-- The same hidden cycle witness uses a nonzero square-zero coefficient
over dual numbers over any nontrivial commutative coefficient ring. -/
theorem nilpotent_tip_counterexample (F : Type*) [CommRing F] [Nontrivial F] :
    let a : DualNumber F := DualNumber.eps
    a * a = 0 ∧
      (defect (0, 0, tip a)).1 = 0 ∧
      ¬ ∃ X l r : Chain (DualNumber F), compare X l r = (0, 0, tip a) := by
  dsimp only
  refine ⟨DualNumber.eps_mul_eps, (clipped_tip_error DualNumber.eps).2, ?_⟩
  apply nonzero_tip_no_joint
  intro h
  have ht := congrArg (fun z : DualNumber F => z.snd) h
  exact one_ne_zero ht

end CP401HighestChain

#print axioms CP401HighestChain.shift_defect
#print axioms CP401HighestChain.clipped_tip_error
#print axioms CP401HighestChain.tip_pairs_lift
#print axioms CP401HighestChain.standalone_injective
#print axioms CP401HighestChain.standaloneRangeEquiv
#print axioms CP401HighestChain.nilpotent_tip_counterexample
