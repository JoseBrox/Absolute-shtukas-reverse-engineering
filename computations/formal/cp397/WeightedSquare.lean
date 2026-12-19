/-
CP397 weighted-square certificate. Lean 4.34.0-rc2 with the pinned Mathlib.
Main declarations: target_image, anchored_image, target_kernel, literal_plus_image.
-/
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace CP397

@[ext] structure Four (R : Type*) where
  a : R
  b : R
  c : R
  d : R

variable {R : Type*} [CommRing R]

/-- Word order 01, 12, 23, 03. All four source sums are forgotten. -/
def wordSum (x : Four R) : Four R :=
  ⟨x.a + 2*x.b, x.b + 2*x.c, x.c + 2*x.d, x.d + 2*x.a⟩

def residue (y : Four R) : R := y.a - 2*y.b + 4*y.c - 8*y.d

def backSub (y : Four R) (t : R) : Four R :=
  ⟨t, y.b - 2*y.c + 4*y.d - 8*t, y.c - 2*y.d + 4*t, y.d - 2*t⟩

def zeroFour : Four R := ⟨0, 0, 0, 0⟩

def kernelVector (t : R) : Four R := ⟨t, -8*t, 4*t, -2*t⟩

theorem residue_wordSum (x : Four R) :
    residue (wordSum x) = -15*x.a := by
  dsimp [wordSum, residue]
  ring

theorem backSub_wordSum (x : Four R) :
    backSub (wordSum x) x.a = x := by
  ext <;> dsimp [backSub, wordSum] <;> ring

theorem wordSum_backSub (y : Four R) (t : R)
    (h : residue y + 15*t = 0) : wordSum (backSub y t) = y := by
  ext
  · dsimp [wordSum, backSub]
    dsimp [residue] at h
    linear_combination -h
  · dsimp [wordSum, backSub]
    ring
  · dsimp [wordSum, backSub]
    ring
  · dsimp [wordSum, backSub]
    ring

/-- Target-only projection: the divisibility test is existential in the ring,
not cancellation of 15, and so applies to nonreduced finite coefficient rings. -/
theorem target_image (y : Four R) :
    (∃ x : Four R, wordSum x = y) ↔ ∃ q : R, residue y = 15*q := by
  constructor
  · rintro ⟨x, rfl⟩
    refine ⟨-x.a, ?_⟩
    rw [residue_wordSum]
    ring
  · rintro ⟨q, hq⟩
    refine ⟨backSub y (-q), wordSum_backSub y (-q) ?_⟩
    rw [hq]
    ring

/-- Retaining the genuine singleton at site 0 gives the marked graph. -/
theorem anchored_image (y : Four R) (t : R) :
    (∃ x : Four R, wordSum x = y ∧ x.a = t) ↔ residue y + 15*t = 0 := by
  constructor
  · rintro ⟨x, rfl, rfl⟩
    rw [residue_wordSum]
    ring
  · intro h
    exact ⟨backSub y t, wordSum_backSub y t h, rfl⟩

/-- All modular ambiguity is the actual kernel direction times Ann(15). -/
theorem target_kernel (x : Four R) :
    wordSum x = zeroFour ↔ ∃ t : R, 15*t = 0 ∧ x = kernelVector t := by
  constructor
  · intro h
    refine ⟨x.a, ?_, ?_⟩
    · have h' := (anchored_image (zeroFour : Four R) x.a).1 ⟨x, h, rfl⟩
      simpa [residue, zeroFour] using h'
    · have h' := backSub_wordSum x
      rw [h] at h'
      have hz : backSub (zeroFour : Four R) x.a = kernelVector x.a := by
        ext <;> dsimp [backSub, zeroFour, kernelVector] <;> ring
      exact h'.symm.trans hz
  · rintro ⟨t, ht, rfl⟩
    have hz : backSub (zeroFour : Four R) t = kernelVector t := by
      ext <;> dsimp [backSub, zeroFour, kernelVector] <;> ring
    rw [← hz]
    exact wordSum_backSub zeroFour t (by simpa [residue, zeroFour] using ht)

/-- Literal B₀⁺ keeps the source 0 and the two cycle arms 01 and 03. -/
theorem literal_plus_image (t y01 y03 : R) :
    (∃ x : Four R, x.a = t ∧ (wordSum x).a = y01 ∧ (wordSum x).d = y03) ↔
      ∃ q : R, y01 - t = 2*q := by
  constructor
  · rintro ⟨x, rfl, hy, _⟩
    refine ⟨x.b, ?_⟩
    rw [← hy]
    dsimp [wordSum]
    ring
  · rintro ⟨q, hq⟩
    refine ⟨⟨t, q, 0, y03 - 2*t⟩, rfl, ?_, ?_⟩
    · dsimp [wordSum]
      linear_combination -hq
    · dsimp [wordSum]
      ring

end CP397

#print axioms CP397.target_image
#print axioms CP397.anchored_image
#print axioms CP397.target_kernel
#print axioms CP397.literal_plus_image
