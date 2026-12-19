import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.Tactic.Abel

/-! Additive joint receiver identity from CP-379. Take A=P₄, B=P₅,
i the inclusion, and u multiplication by U in the declared application. -/
namespace CP379
variable {A B : Type*} [AddCommGroup A] [AddCommGroup B]

def joint (u : A →+ B) (i : B →+ A) : A × B →+ A × B where
  toFun p := (p.1 + i p.2, u p.1 + p.2)
  map_zero' := by simp
  map_add' x y := by
    apply Prod.ext
    · change (x.1 + y.1) + i (x.2+y.2) = (x.1+i x.2)+(y.1+i y.2)
      rw [map_add]
      abel
    · change u (x.1+y.1) + (x.2+y.2) = (u x.1+x.2)+(u y.1+y.2)
      rw [map_add]
      abel

def correction (u : A →+ B) (i : B →+ A) : B →+ B :=
  AddMonoidHom.id B - u.comp i

theorem range_iff (u : A →+ B) (i : B →+ A) (p : A × B) :
    p ∈ (joint u i).range ↔ p.2 - u p.1 ∈ (correction u i).range := by
  constructor
  · rintro ⟨⟨x,z⟩,rfl⟩
    refine ⟨z,?_⟩
    change z - u (i z) = u x + z - u (x+i z)
    rw [map_add]
    abel
  · rintro ⟨z,hz⟩
    refine ⟨(p.1-i z,z),?_⟩
    apply Prod.ext
    · change p.1-i z+i z=p.1
      abel
    · change u (p.1-i z)+z=p.2
      change z-u (i z)=p.2-u p.1 at hz
      rw [map_sub]
      calc
        u p.1-u (i z)+z = u p.1+(z-u (i z)) := by abel
        _ = p.2 := by rw [hz]; abel

def receiverEquiv (u : A →+ B) (i : B →+ A) :
    (joint u i).range ≃+ A × (correction u i).range where
  toFun p := (p.val.1, ⟨p.val.2-u p.val.1,(range_iff u i p.val).1 p.property⟩)
  invFun v := ⟨(v.1,u v.1+v.2.val),(range_iff u i (v.1,u v.1+v.2.val)).2 (by
    simp only [add_sub_cancel_left]
    exact v.2.property)⟩
  left_inv p := by
    apply Subtype.ext
    apply Prod.ext
    · rfl
    · change u p.val.1 + (p.val.2-u p.val.1) = p.val.2
      abel
  right_inv v := by
    apply Prod.ext
    · rfl
    · apply Subtype.ext
      change u v.1 + v.2.val - u v.1 = v.2.val
      abel
  map_add' p q := by
    apply Prod.ext
    · rfl
    · apply Subtype.ext
      change (p.val.2+q.val.2)-u (p.val.1+q.val.1) =
        (p.val.2-u p.val.1)+(q.val.2-u q.val.1)
      rw [map_add]
      abel

theorem coincide (u : A →+ B) (i : B →+ A) (x : A) (z : B) :
    (x,u x) = (i z,z) ↔ x=i z ∧ correction u i z=0 := by
  rw [Prod.mk.injEq]
  constructor
  · rintro ⟨hx,hu⟩
    refine ⟨hx,?_⟩
    change z-u (i z)=0
    rw [← hx,hu,sub_self]
  · rintro ⟨hx,hz⟩
    refine ⟨hx,?_⟩
    change z-u (i z)=0 at hz
    rw [hx]
    exact (sub_eq_zero.mp hz).symm

end CP379

#print axioms CP379.receiverEquiv
#print axioms CP379.coincide
