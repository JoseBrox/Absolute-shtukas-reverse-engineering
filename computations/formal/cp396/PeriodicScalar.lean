import Mathlib.Algebra.Module.Submodule.Ker
import Mathlib.LinearAlgebra.Span.Defs
import Mathlib.Tactic.Abel

/-!
# CP396 coordinate implications

Checks the displayed residue-coordinate kernel and scalar-tag relation,
the stated obstruction to a commuting retraction, the elementary
paired-read and overlap criteria, and the clipped phase arithmetic.
The identification of the monic orders, the tensor presentation,
and the lattice construction are inputs from the written proof.
-/

namespace PeriodicScalarRepair396

/-- Coefficient coordinates in the already identified induced module
    (T/U²)a ⊕ (T/U⁴)b, over the residue coefficient ring. -/
@[ext] structure Induced (R : Type*) where
  a0 : R
  a1 : R
  b0 : R
  b1 : R
  b2 : R
  b3 : R

section Coordinates
variable {R : Type*} [AddCommGroup R]

def sat (x : Induced R) : R × R := (x.a0, x.a1 + x.b0)
def delta (c0 c1 c2 c3 : R) : Induced R := ⟨0, -c0, c0, c1, c2, c3⟩
def emb (a b wb : R) : Induced R := ⟨a, 0, b, 0, wb, 0⟩
def U (x : Induced R) : Induced R := ⟨0, x.a0, 0, x.b0, x.b1, x.b2⟩

theorem induced_kernel_iff (x : Induced R) :
    sat x = (0, 0) ↔ ∃ c0 c1 c2 c3, x = delta c0 c1 c2 c3 := by
  constructor
  · intro h
    have ha0 : x.a0 = 0 := congrArg Prod.fst h
    have hsum : x.a1 + x.b0 = 0 := congrArg Prod.snd h
    refine ⟨x.b0, x.b1, x.b2, x.b3, ?_⟩
    ext <;> simp only [delta]
    · exact ha0
    · exact eq_neg_of_add_eq_zero_left hsum
  · rintro ⟨c0, c1, c2, c3, rfl⟩
    simp [sat, delta]

theorem embedded_kernel_only_tip (a b wb : R) :
    sat (emb a b wb) = (0, 0) ↔ a = 0 ∧ b = 0 := by
  simp [sat, emb]

theorem sat_respects_displayed_U (x : Induced R) :
    sat (U x) = (0, (sat x).1) := by
  simp [sat, U]

theorem twice_delta_is_old_tip (c : R) :
    U (U (delta c 0 0 0)) = emb 0 0 c := rfl
end Coordinates

section Maps
variable {R M K S B C : Type*} [Semiring R]
  [AddCommGroup M] [Module R M] [AddCommGroup K] [Module R K]
  [AddCommGroup S] [Module R S] [AddCommGroup B] [Module R B]
  [AddCommGroup C] [Module R C]

theorem no_commuting_retraction
    (p : M →ₗ[R] S) (s : K →ₗ[R] S) (r : M →ₗ[R] K)
    (w : R) (d tip : M) (oldTip : K)
    (hp : p d = 0) (hcomp : ∀ m, s (r m) = p m)
    (hker : ∀ k, s k = 0 → w • k = 0)
    (hshift : w • d = tip) (hr : r tip = oldTip) (hne : oldTip ≠ 0) :
    False := by
  have hd : s (r d) = 0 := (hcomp d).trans hp
  have hz : w • r d = 0 := hker (r d) hd
  apply hne
  calc
    oldTip = r tip := hr.symm
    _ = r (w • d) := congrArg r hshift.symm
    _ = w • r d := map_smul r w d
    _ = 0 := hz

theorem paired_equality_iff (f : M →ₗ[R] B) (g : M →ₗ[R] C) (x y : M) :
    (f x = f y ∧ g x = g y) ↔ x - y ∈ f.ker ⊓ g.ker := by
  simp [LinearMap.mem_ker, map_sub, sub_eq_zero]

theorem two_patch_lift_iff (f : M →ₗ[R] B) (g : M →ₗ[R] C) (x y : M) :
    (∃ z, f z = f x ∧ g z = g y) ↔ x - y ∈ f.ker ⊔ g.ker := by
  constructor
  · rintro ⟨z, hf, hg⟩
    refine Submodule.mem_sup.2 ⟨x-z, ?_, z-y, ?_, ?_⟩
    · simpa [LinearMap.mem_ker, map_sub, sub_eq_zero] using hf.symm
    · simpa [LinearMap.mem_ker, map_sub, sub_eq_zero] using hg
    · abel
  · intro h
    obtain ⟨u, hu, v, hv, heq⟩ := Submodule.mem_sup.1 h
    have hfu : f u = 0 := LinearMap.mem_ker.1 hu
    have hgv : g v = 0 := LinearMap.mem_ker.1 hv
    have hx : x = (u+v)+y := by
      calc
        x = (x-y)+y := by abel
        _ = (u+v)+y := by rw [heq]
    have hz : x-u = y+v := by rw [hx]; abel
    refine ⟨x-u, ?_, ?_⟩
    · simp [map_sub, hfu]
    · simp [hz, hgv]

theorem literal_period_inclusion_kills (theta : M →ₗ[R] K)
    (h : ∀ a : K, (2 : R) • a = 0) (x : M) :
    theta ((2 : R) • x) = 0 := by
  rw [map_smul]
  exact h (theta x)
end Maps

def clip (N a d : Nat) : Nat := min d (N-a)
def coherent (N : Nat) : Nat := clip N 22 2 + clip N 23 3

theorem common_phase_translate (N a d k : Nat) :
    clip (N+k) (a+k) d = clip N a d := by simp only [clip, Nat.add_sub_add_right]

theorem checked_profile :
    ([22,23,24,25,26,27,28,29].map coherent) = [0,1,3,4,5,5,5,5] := by decide

#print axioms induced_kernel_iff
#print axioms embedded_kernel_only_tip
#print axioms sat_respects_displayed_U
#print axioms twice_delta_is_old_tip
#print axioms no_commuting_retraction
#print axioms paired_equality_iff
#print axioms two_patch_lift_iff
#print axioms literal_period_inclusion_kills
#print axioms common_phase_translate
#print axioms checked_profile

end PeriodicScalarRepair396
