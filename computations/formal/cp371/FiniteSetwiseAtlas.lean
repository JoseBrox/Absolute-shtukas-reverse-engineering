import Mathlib.Data.List.Permutation
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
namespace CP371Finite
abbrev State := List Nat

def base : State := [0, 1, 2, 3]
def states : List State := base.permutations'
theorem states_exact (p : State) : p ∈ states ↔ p.Perm base := List.mem_permutations'
theorem states_count : states.length = 24 := by decide +kernel
theorem states_distinct : states.Nodup := by decide +kernel

def site (p : State) (i : Nat) : Nat := (p[i]?).getD 0
def compose (a p : State) : State := p.map (site a)
def matching (p : State) : Nat :=
  (if site p 0 == 0 then site p 1
   else if site p 1 == 0 then site p 0
   else if site p 2 == 0 then site p 3
   else site p 2) - 1
def next (j : Nat) : Nat := (j + 1) % 3
def pair (j : Nat) : Nat × Nat :=
  if j == 0 then (6, 9) else if j == 1 then (3, 12) else (5, 10)
def inPair (j w : Nat) : Bool := w == (pair j).1 || w == (pair j).2
def mapWord (p : State) (w : Nat) : Nat :=
  base.foldl (fun acc i =>
    if w.testBit (3-i) then acc + 2^(3-site p i) else acc) 0
def rootWords : List Nat := [5, 6, 9, 10]
def slots (p : State) (j : Nat) : List Nat :=
  base.filter (fun i => inPair j (mapWord p (site rootWords i)))
def depth (p : State) (j : Nat) : Nat :=
  if inPair j (mapWord p 5) then 5 else 4

structure Arrow where
  src : State
  dst : State
  move : State
  pairId : Nat
  weight : Nat
  reverse : Bool
  deriving DecidableEq

def allowed (p a : State) : Option Arrow :=
  let q := compose a p
  let j := matching p
  let (u,v) := pair j
  let x := mapWord a u
  let y := mapWord a v
  let keep := x == u && y == v
  let flip := x == v && y == u
  if matching q == next j && (keep || flip) then
    some ⟨p,q,a,j,depth p j,flip⟩
  else none
def arrows : List Arrow :=
  states.flatMap (fun p => states.filterMap (allowed p))
theorem arrows_count : arrows.length = 96 := by decide +kernel
theorem reversing_count : (arrows.filter Arrow.reverse).length = 48 := by decide +kernel
theorem preserving_count : (arrows.filter (fun e => !e.reverse)).length = 48 := by decide +kernel

def right (j m : Nat) : List State :=
  states.filter (fun p => matching p == next j && depth p j == m)
def left (j m : Nat) : List State :=
  states.filter (fun p => matching p == j && depth p j == m)
def portEdges (j m : Nat) : List (State × State) :=
  (arrows.filter (fun e => e.pairId == j && e.weight == m)).map (fun e => (e.src,e.dst))
def portIsK44 (j m : Nat) : Bool :=
  let S := left j m
  let T := right j m
  let E := portEdges j m
  let allPairs := S.flatMap (fun s => T.map (fun t => (s,t)))
  S.length == 4 && T.length == 4 && E.length == 16 &&
    allPairs.all (fun e => E.count e == 1)
theorem six_ports_K44 :
    ([0,1,2] : List Nat).all (fun j => ([4,5] : List Nat).all (portIsK44 j)) = true := by
  decide +kernel

def incidentPairIds (p : State) (m : Nat) : List Nat :=
  let j := matching p
  [j, (j+2)%3].filter (fun k => depth p k == m)
theorem one_pair_per_state_and_depth :
    states.all (fun p =>
      ([4,5] : List Nat).all (fun m => (incidentPairIds p m).length == 1)) = true := by
  decide +kernel

def slotLaw (e : Arrow) : Bool :=
  let j := e.pairId
  let m := e.weight
  let S := slots e.src j
  let T := slots e.dst j
  let first := (S[0]?).getD 0
  let changed := !(mapWord e.src (site rootWords first) == mapWord e.dst (site rootWords first))
  S == T && S == (if m == 4 then [1,2] else [0,3]) && changed == e.reverse
theorem slot_laws : arrows.all slotLaw = true := by decide +kernel

def pointwiseMove (j b : Nat) : State :=
  if j == 0 then (if b == 0 then [0,2,1,3] else [3,1,2,0])
  else if j == 1 then (if b == 0 then [0,1,3,2] else [1,0,2,3])
  else (if b == 0 then [0,3,2,1] else [2,1,0,3])
def follow (p : State) : List Nat → Option State
  | [] => some p
  | b :: rest =>
    match allowed p (pointwiseMove (matching p) b) with
    | none => none
    | some e => if e.reverse then none else follow e.dst rest
def routes : List (List Nat) :=
  [[], [0], [1], [0,0], [0,1], [1,0], [1,1],
   [0,0,0], [0,0,1], [0,1,0], [0,1,1],
   [0,0,0,0], [0,0,0,1], [0,0,1,0], [0,0,1,1],
   [0,0,0,0,0], [0,0,0,0,1], [0,0,0,1,0], [0,0,0,1,1],
   [0,0,0,0,0,1], [0,0,0,0,1,0], [0,0,0,0,1,1],
   [0,0,0,0,0,1,0], [0,0,0,0,0,1,1]]
theorem pointwise_reach_certificate :
    states.all (fun p => (routes.filterMap (follow base)).contains p) = true := by decide +kernel
end CP371Finite

#print axioms CP371Finite.states_exact
#print axioms CP371Finite.states_count
#print axioms CP371Finite.states_distinct
#print axioms CP371Finite.arrows_count
#print axioms CP371Finite.reversing_count
#print axioms CP371Finite.preserving_count
#print axioms CP371Finite.six_ports_K44
#print axioms CP371Finite.one_pair_per_state_and_depth
#print axioms CP371Finite.slot_laws
#print axioms CP371Finite.pointwise_reach_certificate
