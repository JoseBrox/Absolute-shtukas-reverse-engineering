import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination

/-! The CP-379 \(U-1\) equalizer in the actual seven-slot coefficient
basis, and the scalar annihilation identity. This does not formalize the
placed chart loop or its reciprocal maps. -/
namespace MonicReturnKernel

variable {R : Type*} [CommRing R]

def shift (a : Fin 7 → R) (i : Fin 7) : R :=
  match i with
  | ⟨0, _⟩ => 6 * a 6
  | ⟨j + 1, h⟩ => a ⟨j, by omega⟩

theorem fixed_shift (a : Fin 7 → R) :
    shift a = a ↔ (∀ i, a i = a 0) ∧ 5 * a 0 = 0 := by
  constructor
  · intro h
    have e1 : a 1 = a 0 := by simpa [shift] using (congrFun h (1 : Fin 7)).symm
    have e2 : a 2 = a 0 := by simpa [shift, e1] using (congrFun h (2 : Fin 7)).symm
    have e3 : a 3 = a 0 := by simpa [shift, e2] using (congrFun h (3 : Fin 7)).symm
    have e4 : a 4 = a 0 := by simpa [shift, e3] using (congrFun h (4 : Fin 7)).symm
    have e5 : a 5 = a 0 := by simpa [shift, e4] using (congrFun h (5 : Fin 7)).symm
    have e6 : a 6 = a 0 := by simpa [shift, e5] using (congrFun h (6 : Fin 7)).symm
    have e0 : 6 * a 0 = a 0 := by simpa [shift, e6] using congrFun h (0 : Fin 7)
    refine ⟨?_, ?_⟩
    · intro i
      fin_cases i <;> first | rfl | exact e1 | exact e2 | exact e3 | exact e4 | exact e5 | exact e6
    · linear_combination e0
  · rintro ⟨ha,h5⟩
    funext i
    fin_cases i
    · change 6 * a 6 = a 0
      rw [ha 6]
      linear_combination h5
    all_goals
      change a _ = a _
      exact (ha _).trans (ha _).symm

theorem scalar_annihilation (u x : R) (hu : u^7=6) (hx : (u-1)*x=0) :
    5*x=0 := by
  linear_combination
    (1+u+u^2+u^3+u^4+u^5+u^6)*hx-x*hu

#print axioms fixed_shift
#print axioms scalar_annihilation
end MonicReturnKernel
