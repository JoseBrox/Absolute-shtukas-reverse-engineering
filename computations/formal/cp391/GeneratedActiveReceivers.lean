import Mathlib.Tactic

namespace GeneratedActiveReceivers

section Chapters
variable {R : Type*} [CommRing R]

def productTotal (x y b c : R) : R := x*y + (b-x)*(c-y)

theorem product_total (x y b c : R) :
    productTotal x y b c = 2*x*y - b*y - c*x + b*c := by
  unfold productTotal
  ring

theorem product_retiming_defect (r x y b c : R) :
    r * productTotal x y b c -
        productTotal (r*x) (r*y) (r*b) (r*c) =
      r*(1-r)*productTotal x y b c := by
  unfold productTotal
  ring

theorem dyadic_assembled (x y : R) :
    (x+y)^2 - x^2 - y^2 = 2*(x*y) := by ring

theorem triadic_assembled (x y : R) :
    (x+y)^3 - x^3 - y^3 = 3*(x^2*y+x*y^2) := by ring

theorem dyadic_digit_product_ghost (x u y v : R) :
    (x*y)^2 + 2*(x^2*v+y^2*u+2*u*v)
      = (x^2+2*u)*(y^2+2*v) := by ring

theorem triadic_digit_product_ghost (x u y v : R) :
    (x*y)^3 + 3*(x^3*v+y^3*u+3*u*v)
      = (x^3+3*u)*(y^3+3*v) := by ring

def sourceMark (a b c : R) : R × R × R :=
  (-(b+c), -(a+c), -(a+b))

theorem source_mark_image (x y z : R) :
    (∃ a b c, sourceMark a b c = (x,y,z)) ↔ ∃ k, x+y+z=2*k := by
  constructor
  · rintro ⟨a,b,c,h⟩
    have hx : -(b+c) = x := congrArg Prod.fst h
    have hy : -(a+c) = y := congrArg (fun q => q.2.1) h
    have hz : -(a+b) = z := congrArg (fun q => q.2.2) h
    refine ⟨-(a+b+c), ?_⟩
    rw [← hx, ← hy, ← hz]
    ring
  · rintro ⟨k,h⟩
    refine ⟨x-k,y-k,z-k,?_⟩
    apply Prod.ext
    · change -((y-k)+(z-k)) = x
      linear_combination -h
    · apply Prod.ext
      · change -((x-k)+(z-k)) = y
        linear_combination -h
      · change -((x-k)+(y-k)) = z
        linear_combination -h

theorem source_mark_kernel (a b c : R) :
    sourceMark a b c = (0,0,0) ↔ a=b ∧ b=c ∧ 2*a=0 := by
  constructor
  · intro h
    have h1 : -(b+c) = 0 := congrArg Prod.fst h
    have h2 : -(a+c) = 0 := congrArg (fun q => q.2.1) h
    have h3 : -(a+b) = 0 := congrArg (fun q => q.2.2) h
    refine ⟨?_,?_,?_⟩
    · linear_combination h1 - h2
    · linear_combination h2 - h3
    · linear_combination h1 - h2 - h3
  · rintro ⟨h1,h2,h3⟩
    have hb : b = a := h1.symm
    have hc : c = a := h2.symm.trans hb
    subst b
    subst c
    apply Prod.ext
    · change -(a+a) = 0
      linear_combination -h3
    · apply Prod.ext <;> change -(a+a) = 0 <;> linear_combination -h3

theorem source_mark_isometry_squares (a b c : R) :
    (a+b+c)^2+a^2+b^2+c^2 = (b+c)^2+(a+c)^2+(a+b)^2 := by ring

theorem two_arm_parity_span (x y : R) :
    (∃ a b, x=a+b ∧ y=(-a)+b) ↔ ∃ k, x+y=2*k := by
  constructor
  · rintro ⟨a,b,rfl,rfl⟩
    exact ⟨b,by ring⟩
  · rintro ⟨k,h⟩
    exact ⟨x-k,k,by ring,by linear_combination h⟩

theorem diagonal_detecting_hom_injective
    {S : Type*} [CommRing S] (f : R × R →+* S)
    (test : ∀ q, f q = 0 → q.1=q.2) : Function.Injective f := by
  intro a b hab
  have hd : f (a-b) = 0 := by rw [map_sub, hab, sub_self]
  have hdiag := test (a-b) hd
  have hm : f ((a-b)*(1,0)) = 0 := by rw [map_mul, hd, zero_mul]
  have hx : a.1-b.1=0 := by simpa using test ((a-b)*(1,0)) hm
  exact Prod.ext (sub_eq_zero.mp hx) (sub_eq_zero.mp (hdiag.symm.trans hx))

end Chapters

theorem compensation_complete_square (x a b c : ℚ) :
    x^2+(a+x)^2+(b+x)^2+(c+x)^2 =
      a^2+b^2+c^2-(a+b+c)^2/4+4*(x+(a+b+c)/4)^2 := by ring

#print axioms product_total
#print axioms product_retiming_defect
#print axioms dyadic_assembled
#print axioms triadic_assembled
#print axioms dyadic_digit_product_ghost
#print axioms triadic_digit_product_ghost
#print axioms source_mark_image
#print axioms source_mark_kernel
#print axioms source_mark_isometry_squares
#print axioms two_arm_parity_span
#print axioms diagonal_detecting_hom_injective
#print axioms compensation_complete_square
end GeneratedActiveReceivers
