import Mathlib.Tactic.Ring

namespace RawCubicGuard
structure Jet (R : Type*) where
  b : R
  c : R
  d : R

theorem Jet.same {R : Type*} {u v : Jet R}
    (hb : u.b = v.b) (hc : u.c = v.c) (hd : u.d = v.d) : u = v := by
  cases u
  cases v
  simp_all

variable {R : Type*} [CommRing R]

def mulJet (u v : Jet R) : Jet R :=
  ⟨u.b+v.b, u.c+v.c+u.b*v.b, u.d+v.d+u.b*v.c+u.c*v.b⟩

def h (u : Jet R) : R := u.d-u.b*u.c+3*u.b^3
def A (u : Jet R) : R := u.b+u.b^2-2*u.c

theorem threeInverse (h4 : (4 : R) = 0) : (3 : R)*3 = 1 := by
  calc
    (3 : R)*3 = 1 + 4*2 := by ring
    _ = 1 := by simp [h4]

theorem h_add (h4 : (4 : R) = 0) (u v : Jet R) :
    h (mulJet u v) = h u + h v := by
  calc
    h (mulJet u v) = h u+h v+4*(2*(u.b^2*v.b+u.b*v.b^2)) := by
      unfold h mulJet
      ring
    _ = _ := by simp [h4]

theorem A_add (u v : Jet R) : A (mulJet u v) = A u + A v := by
  unfold A mulJet
  ring

structure Trunc (R : Type*) where
  a : R
  b : R
  c : R
  d : R

def tadd (p q : Trunc R) : Trunc R := ⟨p.a+q.a,p.b+q.b,p.c+q.c,p.d+q.d⟩
def tscale (x : R) (p : Trunc R) : Trunc R := ⟨x*p.a,x*p.b,x*p.c,x*p.d⟩
def tmul (p q : Trunc R) : Trunc R :=
  ⟨p.a*q.a, p.a*q.b+p.b*q.a, p.a*q.c+p.b*q.b+p.c*q.a,
    p.a*q.d+p.b*q.c+p.c*q.b+p.d*q.a⟩
def centered (a : R) : Trunc R := ⟨0,3*a^2,3*a,1⟩
theorem centeredExpansion (a : R) :
    let l : Trunc R := ⟨a,1,0,0⟩
    centered a = tadd (tmul (tmul l l) l) ⟨-a^3,0,0,0⟩ := by
  simp only [centered, tmul, tadd, Trunc.mk.injEq]
  constructor
  · ring
  · constructor
    · ring
    · constructor <;> ring

def substUnit (u : Jet R) (q : Trunc R) : Trunc R :=
  tadd ⟨1,0,0,0⟩
    (tadd (tscale u.b q) (tadd (tscale u.c (tmul q q)) (tscale u.d (tmul (tmul q q) q))))
def cube (u : Jet R) : Jet R :=
  let v := substUnit u ⟨0,3,1,1⟩
  ⟨v.b,v.c,v.d⟩
def cubeReduced (u : Jet R) : Jet R := ⟨-u.b,u.c+u.b,u.b-2*u.c-u.d⟩

theorem centered_reduces (h4 : (4 : R) = 0) :
    centered (3 : R) = ⟨0,3,1,1⟩ := by
  have hb : (3 : R)*3^2 = 3 := by
    calc
      (3 : R)*3^2 = 3+4*6 := by ring
      _ = 3 := by simp [h4]
  have hc : (3 : R)*3 = 1 := threeInverse h4
  simp [centered, hb, hc]

theorem cube_coefficients (u : Jet R) :
    cube u = ⟨3*u.b,u.b+9*u.c,u.b+6*u.c+27*u.d⟩ := by
  apply Jet.same <;> simp only [cube, substUnit, tadd, tscale, tmul] <;> ring

theorem cube_reduces (h4 : (4 : R) = 0) (u : Jet R) : cube u = cubeReduced u := by
  rw [cube_coefficients]
  apply Jet.same
  · change 3*u.b = -u.b
    calc
      3*u.b = -u.b+4*u.b := by ring
      _ = _ := by simp [h4]
  · change u.b+9*u.c = u.c+u.b
    calc
      u.b+9*u.c = u.c+u.b+4*(2*u.c) := by ring
      _ = _ := by simp [h4]
  · change u.b+6*u.c+27*u.d = u.b-2*u.c-u.d
    calc
      u.b+6*u.c+27*u.d = u.b-2*u.c-u.d+4*(2*u.c+7*u.d) := by ring
      _ = _ := by simp [h4]

theorem h_cube (h4 : (4 : R) = 0) (u : Jet R) : h (cube u) = A u - h u := by
  rw [cube_reduces h4]
  unfold h A cubeReduced
  ring

theorem A_cube (h4 : (4 : R) = 0) (u : Jet R) : A (cube u) = A u := by
  rw [cube_reduces h4]
  calc
    A (cubeReduced u) = A u - 4*u.b := by
      unfold A cubeReduced
      ring
    _ = _ := by simp [h4]

theorem cube_twice (h4 : (4 : R) = 0) (u : Jet R) : cube (cube u) = u := by
  simp only [cube_reduces h4]
  apply Jet.same
  · simp [cubeReduced]
  · simp [cubeReduced]
  · calc
      (cubeReduced (cubeReduced u)).d = u.d - 4*u.b := by
        unfold cubeReduced
        ring
      _ = _ := by simp [h4]

theorem guard_twice (h4 : (4 : R) = 0) (u : Jet R) :
    (h (cube (cube u)), A (cube (cube u))) = (h u, A u) := by
  rw [cube_twice h4]

end RawCubicGuard

#print axioms RawCubicGuard.h_add
#print axioms RawCubicGuard.A_add
#print axioms RawCubicGuard.centeredExpansion
#print axioms RawCubicGuard.centered_reduces
#print axioms RawCubicGuard.cube_coefficients
#print axioms RawCubicGuard.h_cube
#print axioms RawCubicGuard.A_cube
#print axioms RawCubicGuard.cube_twice
#print axioms RawCubicGuard.guard_twice
