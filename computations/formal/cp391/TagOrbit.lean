import Lean
namespace CP391TagOrbit

abbrev Desc := List Nat
abbrev High := Desc × Nat

def sites := List.range 4
def tags : List Desc :=
  (sites.flatMap fun i => sites.flatMap fun j => sites.flatMap fun k => sites.map fun l => [i,j,k,l]).filter
    fun d => d.eraseDups.length == 4

def src (d : Desc) : Nat := d[0]!

def high : List High :=
  tags.flatMap fun d => (sites.filter (· != src d)).map fun n => (d,n)

def edge (s n : Nat) : Nat × Nat :=
  if s < n then (s,n) else (n,s)

def target (d : High) := edge (src d.1) d.2

def act (p d : Desc) : Desc := d.map fun k => p[k]!
def actHigh (p : Desc) (d : High) : High := (act p d.1,p[d.2]!)

def sourceCheck : Bool :=
  tags.length == 24 && sites.all fun s => (tags.filter fun d => src d == s).length == 6

def highCheck : Bool :=
  high.length == 72 && high.all fun q => (high.filter fun u => target u == target q).length == 12

def sourceActionCheck : Bool :=
  tags.all fun d =>
    let f := tags.filter fun p => p[src d]! == src d
    let o := f.map fun p => act p d
    f.length == 6 && o.eraseDups.length == 6 && o.all fun z => src z == src d && tags.contains z

def highActionCheck : Bool :=
  high.all fun d =>
    let f := tags.filter fun p => target (actHigh p d) == target d
    let o := f.map fun p => actHigh p d
    f.length == 4 && o.eraseDups.length == 4 && o.all fun z => target z == target d && high.contains z

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
theorem counts : sourceCheck = true ∧ highCheck = true := by decide +kernel

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
theorem orbit_sizes : sourceActionCheck = true ∧ highActionCheck = true := by decide +kernel

#print axioms counts
#print axioms orbit_sizes
end CP391TagOrbit
