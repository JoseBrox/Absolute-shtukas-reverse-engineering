import Mathlib.Data.List.Basic
set_option maxHeartbeats 0
set_option maxRecDepth 8192
namespace CP372MaskUnion

def sites := List.range 4
def perms : List (List Nat) :=
  sites.flatMap fun a => sites.flatMap fun b => sites.flatMap fun c =>
  sites.filterMap fun d =>
    if a != b && a != c && a != d && b != c && b != d && c != d
      then some [a,b,c,d] else none

def wordMove (p : List Nat) (w : Nat) : Nat :=
  sites.foldl (fun s i => if w.testBit (3-i) then s + 2^(3-p[i]!) else s) 0

def pairName (a b : Nat) : Nat :=
  if a + b != 15 then 3 else
    match min a b with
    | 3 => 0
    | 5 => 1
    | 6 => 2
    | _ => 3

def chartPortPair (p : List Nat) : Nat × Nat :=
  let w := [5,6,9,10].map (wordMove p)
  (pairName w[1]! w[2]!, pairName w[0]! w[3]!)
def typedSupport : List (Nat × Nat) := [(0,1),(0,2),(1,0),(1,2),(2,0),(2,1)]
theorem actual_chart_ports :
    perms.length = 24 ∧
    (perms.map chartPortPair).all (fun e => typedSupport.contains e) = true ∧
    typedSupport.all (fun e => ((perms.map chartPortPair).filter (· == e)).length == 4) = true := by
  decide

def pairWordIndices (p : Nat) : Nat × Nat :=
  if p == 0 then (0,5) else if p == 1 then (1,4) else (2,3)
def complete (m p : Nat) : Bool :=
  let q := pairWordIndices p
  m.testBit q.1 && m.testBit q.2
def vertices (m : Nat) : List Nat :=
  (List.range 6).filter fun v => complete m (v % 3)
def adjacent (u v : Nat) : Bool :=
  if u < 3 then
    if 3 ≤ v then typedSupport.contains (u,v-3) else false
  else if v < 3 then typedSupport.contains (v,u-3) else false
def reach (V : List Nat) (v : Nat) : List Nat :=
  (List.range 6).foldl
    (fun S _ => V.filter fun w => S.contains w || S.any (fun u => adjacent u w)) [v]
def components (m : Nat) : Nat :=
  let V := vertices m
  (V.filter fun v => (reach V v).all fun w => decide (v ≤ w)).length
def completeCount (m : Nat) : Nat := ((List.range 3).filter fun k => complete m k).length
def expected (c : Nat) : Nat := if c == 0 then 0 else if c == 3 then 1 else 2
def distribution : List Nat :=
  (List.range 4).map fun c => ((List.range 64).filter fun m => completeCount m == c).length
theorem all_64_mask_unions :
    (List.range 64).all (fun m => components m == expected (completeCount m)) = true ∧
    distribution = [27,27,9,1] := by
  decide
#print axioms actual_chart_ports
#print axioms all_64_mask_unions
#eval distribution
end CP372MaskUnion
