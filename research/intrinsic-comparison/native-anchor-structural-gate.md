# A finite gate from the actual balanced projections and site marks

This ties prime-tail control to genuine structural maps already present in the balanced sixteen-letter work, rather than adding arbitrary links to a comparison diagram. It concerns a native lift of those actual maps in a common unshifted split-word root ambient with exact no-carry crossed frame comparisons. The full mixed alphabet realization and native lifts of the project’s unrelated supported maps are still open.

## 1. Three existing balanced tests force equal site grades

In the \(L=2\) binary specialization of the cyclotomic balanced bit atlas, the zero-center fiber of pair \(ij\) has its two actual coordinate lines \(L_i,L_j\), and the top parity line \(H_{ij}\) is the line of \(b_i+b_j\), where \(b_i,b_j\) are the invariant one-particle coordinate vectors. The two coordinate block projections of this line are actual projections of the type already proved to have unit Smith on the integral atlas. With all spectators in the low state, these are the precise one-particle tests below. The statement first uses the rank-sixteen word factor, or common literally tracked coefficient-register copies of it; abstractly reassigning coefficient blocks with the same unmarked grade multiplicities is not an allowed replacement.

At \(R_N=\mathbf Z_p[z]/(z^N-p)\), if the ambient coordinate residues are \(R_i,R_j\), put \(r=\min(R_i,R_j)\) and write \(b_i=z^{R_i}e_i\), \(b_j=z^{R_j}e_j\) in the actual homogeneous frames. The native saturated parity generator is \(z^{R_i-r}e_i+z^{R_j-r}e_j\). Therefore the two genuine coordinate restrictions
\[
                  H_{ij}\longrightarrow L_i,\quad
                  H_{ij}\longrightarrow L_j
\]
have respectively the single root Smith entries \(z^{R_i-r}\), \(z^{R_j-r}\). Both are still units on the **invariant degree-zero lattice**, regardless of the residues. The distinction matters: to take their split/unit result as a native gate one must retain the actual root-lattice projections, or all their marked grades in the common normalization, not merely their separate degree-zero readouts. Equivalently, if one asks for the two anchored ambient projections onto the parity line along the two coordinate complements, the \(i\)-anchored projection has off-diagonal entry \(z^{R_j-R_i}\). Both are actual integral native projections if and only if \(R_i=R_j\). These are not new adjustable word links.

With \(R(b)=a+\sum_i t_i b_i\), one has \(R_i=a+t_i\). Unit Smith for the two genuine restrictions (or existence of both exact anchored complements) on the three edges of **any spanning tree** forces all four slopes equal. Then the transitive-site persistence theorem gives bounded-price tightness and convergence. It is not necessary to demand all \(2^{16}\) word maps or a whole auxiliary LS diagram. The ordinary unit projections in the current balanced construction do not by themselves prove their native lift with the required unit factors.

There is an alternative small certificate from the existing site relabeling structure (CP113-X §3 in its indicated scope, and the actual site symmetries of the balanced atlas). Suppose a transitive set of site relabelings acts by genuine graded automorphisms on the common four named **bit marks**, even if it is not diagonal or monomial on a displayed word basis. Take the four anchored bit-half marks \(F_i\), for example fixing the \(i\)-th bit to zero. Their common intersection \(C=\bigcap_i F_i\) is the all-zero word line; \(C_i=\bigcap_{j\ne i}F_j\) is the span of it and of the \(i\)-th one-particle word. The actual primitive quotients \(C_i/C\) carry exactly those latter native grades. Relabeling permutes the four quotients, so their residues in \([0,N-1]\) are equal. This again equalizes the slopes. It requires genuine maps on these marked objects and their intersections, not every physical bit flip on every coordinate. In CP113-X bit flips can act only on transverse labels, and its coefficient tensor basis is not automatically the same as the literal bit-word basis used here. An actual native realization must establish the marked action it invokes.

## 2. A positive budget gate when projection charges are nonzero

Keep the spanning tree of actual projections and set
\[
             \tau_{n,p}=\frac{\log p}{N}\sum_{ij\ {\rm in\ tree}}|t_i-t_j|.
\]
This is their summed local root comparison price with one unit per line; common fixed rank normalization factors may be applied afterwards. Indeed an \(R_N/(z^a)\) factor for these \(0\le a<N\) contributes \(a\) to base depth one and nothing deeper. In particular \(\tau\) is a directly computable measured defect of the structural maps, not a proxy based on unrelated marginal cuts.

For any fixed finite family of actual marked controls with bounded summed prices in this unshifted affine-grade chamber, **tightness of \(\tau\)** implies tightness (and weighted convergence) of their all-prime/depth arrays. Here is the full estimate. Work away from the finite ordinary support of the controls. At any fixed prime and grade-state the actual charge is killed by \(p\) by the one-layer lattice sandwich with the neutral ordinary state. Its normalized length is bounded by a fixed dimension constant \(B\). There are at most fifteen internal states. By the affine-gap theorem the robust state contributions are uniformly tight already. At a stage with nonconstant slopes, a fragile state has width \(1/N\), and \(\sum_{\rm tree}|t_i-t_j|\ge1\). Thus the total fragile contribution at that prime is bounded by \(15 B\tau_{n,p}\).

It remains to treat stages at which the slopes at a particular prime are all equal. Compare such an old stage to any later one, writing \(t'_i=m t+u_i\) and \(\overline u=\frac14\sum_i u_i\), so \(|\overline u|\le(m-1)/4\). For any old strict word gap \(\Delta=t(|b|-|c|)>0\) one has \(|\,|b|-|c|\,|\le\Delta\). Therefore
\[
 \frac{\Delta'}{mN}
       \ge \frac34\,\frac{\Delta}{N}
                  -\frac{\sum_i|t'_i-\overline t'|}{mN},
 \qquad
 \sum_i|t'_i-\overline t'|\le4\sum_{\rm tree}|t'_i-t'_j| .
\]
The last bound follows by a tree path bound for every pair of vertices. Apply the same inequality to the minimum gap of each active state. At most four internal states are present at an equal-slope stage. Thus its price at a prime is at most \(4/3\) times the sum of its later total price and \(16B\tau_{\rm later,p}\). For a finite prime list choose individual near-maximal equal-slope past stages and compare to one common later stage; bounded totals and bounded total anchor price then show the supremum contributions of all equal-slope stages are summable over primes. Combined with the robust and nonsymmetric-fragile edges of the argument, this proves the claimed tightness. At retained fixed primes finite grade-state templates give the depth cutoff, and residual fractions converge by literal inheritance, giving the weighted \(\ell^1\) conclusion.

**When a bound already suffices.** If the site subgroup has no singleton orbit, each difference \(t_i-t_j\) is a gap between singleton words with orbit-switch ratio \(q\le1/2\), so its normalized price persists by at least one half under every later refinement. Hence uniform boundedness of the *summed* anchor price already implies its uniform prime tightness. This includes the \(2+2\) case. By contrast the rank-sixteen singleton escape has \(|t_{\rm fixed}-t_{\rm other}|=1\) throughout each activated local tower. Its actual anchored projection prices are bounded along the global construction but themselves escape, just like its primitive price. Thus “actual integral projections with bounded cost” is strictly weaker than the native unit-Smith gate, and the no-singleton assumption in this intermediate result matters.

**Checks.** Companion `native_anchor_structural_gate.py` enumerates actual ramified multiplication Smith forms of these coordinate projections, and checks tree detection and the equal-slope estimate on exact affine offsets. The arithmetic result is the finite gate above; it neither assumes nor proves that the project’s yet unconstructed full mixed geometry satisfies it.

[Exact checker](../../computations/native_anchor_structural_gate.py). Prior context: [actual pair frames and inherited self-tensors](../../checkpoints/CP-215-nonsymmetric-native-escape-and-self-tensor.md).
