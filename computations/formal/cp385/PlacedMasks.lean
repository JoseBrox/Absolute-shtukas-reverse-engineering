import Mathlib.Data.List.Nodup

namespace CP385Certificate
set_option maxHeartbeats 1400000
set_option maxRecDepth 10000

def names : List Nat := [3,5,6,9,10,12]
def sites : List Nat := List.range 4
def framePerms : List (List Nat) :=
  (sites.flatMap fun i => sites.flatMap fun j =>
    sites.flatMap fun k => sites.map fun l => [i,j,k,l]).filter fun xs => decide xs.Nodup
def bit (w i : Nat) : Nat := w / 2^(3-i) % 2
def act (p : List Nat) (w : Nat) : Nat :=
  (sites.map fun i => bit w i * 2^(3-p[i]!)).sum
def frame (p : List Nat) : List Nat := [5,6,9,10].map (act p)
def chartSlots : List (List Nat) := framePerms.map frame
def mask (i : Nat) := names.filter (fun v => bit v i == 1)
def common := (mask 0).filter (mask 3).contains
def joined := names.filter (fun v => (mask 0).contains v || (mask 3).contains v)
theorem maskWords :
    (mask 0, mask 3, common, joined) = ([9,10,12], [3,5,9], [9], [3,5,9,10,12]) := by decide
theorem carriedWords :
    (names.map (act [0,1,3,2]), (mask 0).map (act [0,1,3,2]),
      (mask 3).map (act [0,1,3,2])) =
    ([3,6,5,10,9,12], [10,9,12], [3,6,10]) := by decide
theorem oldPivots :
    ((frame [0,1,2,3])[1]!, (frame [0,2,1,3])[1]!,
     (frame [0,1,3,2])[0]!, (frame [0,2,3,1])[0]!) = (6,6,6,6) := by decide
def pairKey (v : Nat) := min v (15-v)
def orderedCount (a b : Nat) : Nat :=
  (chartSlots.filter (fun l => pairKey l[1]! == a && pairKey l[0]! == b)).length
theorem chartCopies :
    chartSlots.length = 24 ∧
    ([3,5,6].all (fun a =>
      [3,5,6].all (fun b => orderedCount a b == (if a == b then 0 else 4)))) = true := by decide
theorem typedCopies : (names.all (fun w =>
    (chartSlots.filter (fun l => l[1]! == w || l[2]! == w)).length == 8 &&
    (chartSlots.filter (fun l => l[0]! == w || l[3]! == w)).length == 8)) = true := by decide

def dist6 (h : Int) : Nat := min (h % 6).toNat ((-h) % 6).toNat
def profile (xs : List Int) : List Nat :=
  (List.range 6).map (fun r => (xs.map (fun x => (dist6 ((r : Int)-x))^2)).sum)
theorem residueTables :
    (profile [0,3,-3], profile [6,0,0], profile [0,6,-6], profile [3,3,3]) =
      ([18,9,6,9,6,9], [0,3,12,27,12,3], [0,3,12,27,12,3], [27,12,3,0,3,12]) := by decide

#print axioms maskWords
#print axioms carriedWords
#print axioms oldPivots
#print axioms chartCopies
#print axioms typedCopies
#print axioms residueTables
end CP385Certificate
