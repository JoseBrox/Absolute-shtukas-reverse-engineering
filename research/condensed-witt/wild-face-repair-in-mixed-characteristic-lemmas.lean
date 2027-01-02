import Std

/- Scoped index and length facts in the branch-pivot argument.
   This does not formalize the cyclotomic filters or module theorem. -/
namespace IntegralFace

theorem shortGap (i j P K : Nat) (hk : K=i+P)
    (hij : i<j) (hj : j<K) : 0<K-j ∧ K-j<P := by omega

theorem sameBlockCross (i i' P C : Nat)
    (hi : C-P≤i) (hi' : i<i') (hc : i'<C) :
    C≤i+P ∧ i+P-i'<P := by omega

theorem laterBlockZero (p C P i j : Nat)
    (hp : 2≤p) (hc : 2*P≤C) (hi : i<C)
    (hj : p*C-P≤j) : i+P<j := by
  have h := Nat.mul_le_mul_right C hp
  omega

theorem lengthSqueeze (full reduced remaining target : Nat)
    (h : full=reduced+remaining) (hu : full≤target)
    (hl : target≤reduced) : remaining=0 ∧ full=target := by omega

theorem capTruncation (d h b t : Nat) :
    min (min h d) (t-b) = min h (min d (t-b)) := by omega

end IntegralFace
#print axioms IntegralFace.shortGap
#print axioms IntegralFace.sameBlockCross
#print axioms IntegralFace.laterBlockZero
#print axioms IntegralFace.lengthSqueeze
#print axioms IntegralFace.capTruncation
