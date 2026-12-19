import Mathlib

namespace CP381Mixed

abbrev Coord := Fin 2 × Fin 4
abbrev Probe := Fin 3 × Fin 3 × Fin 5 × Fin 5

def side (i j k : ℕ) : ℤ := (if i = k then 1 else 0) - (if j = k then 1 else 0)
def good (p : Probe) : Prop := p.1 < p.2.1 ∧ p.2.2.1 < p.2.2.2
instance (p : Probe) : Decidable (good p) := by unfold good; infer_instance

def coeff (p : Probe) (a : Coord) : ℤ :=
  if good p then
    side p.1.val p.2.1.val a.1.val * side p.2.2.1.val p.2.2.2.val a.2.val
  else 0

def gram (a b : Coord) : ℤ :=
  ((if a.1 = b.1 then 3 else 0) - 1) * ((if a.2 = b.2 then 5 else 0) - 1)

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
theorem gram_cert : ∀ a b : Coord, (∑ p : Probe, coeff p a * coeff p b) = gram a b := by
  decide +kernel

def axis : Coord := (0, 0)
def isolator (a : Coord) : Probe :=
  (⟨a.1.val, by omega⟩, 2, ⟨a.2.val, by omega⟩, 4)

set_option maxHeartbeats 0 in
theorem isolator_cert : ∀ a : Coord, a ≠ axis →
    coeff (isolator a) axis = 0 ∧ ∀ b : Coord, coeff (isolator a) b = if a = b then 1 else 0 := by
  decide +kernel

def read (v : Coord → ℤ) (p : Probe) : ℤ := ∑ b : Coord, coeff p b * v b

theorem unused_rigidity (v : Coord → ℤ)
    (h : ∀ p : Probe, coeff p axis = 0 → read v p = 0) :
    ∀ a : Coord, a ≠ axis → v a = 0 := by
  intro a ha
  have hc := isolator_cert a ha
  have hv := h (isolator a) hc.1
  unfold read at hv
  simp_rw [hc.2, ite_mul, one_mul, zero_mul] at hv
  simpa [eq_comm] using hv

#print axioms gram_cert
#print axioms unused_rigidity
end CP381Mixed
