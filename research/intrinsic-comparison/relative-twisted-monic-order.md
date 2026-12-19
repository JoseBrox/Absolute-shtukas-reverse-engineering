# The relative twisted monic order at 2 and 3

Changing the source equation from \(U^7=6\) to \(V^7=6^p\) gives a genuine relative map \(V\mapsto U^p\) at \(p=2,3\). It preserves the literal atlas with *shifted* reciprocal weights in its actual embedded image. Saturating that image in the old target changes the long-residue comparison, even though each coordinate drop still commutes with the map.

## 1. Embedded order, conductor and finite images

Write \(O=\mathbb Z_p[\zeta_{15}]\), \(T=O[U]/(U^7-6)\), and \(S=O[V]/(V^7-6^p)\). Use the coefficient automorphism from [CP-377](monic-coefficient-frobenius-gate.md): at \(2\) it is the unramified lift and at \(3\) it retains \(\zeta_3\) and lifts Frobenius on the \(\zeta_5\) core. This is a relative map; at \(3\) it does not lift absolute Frobenius on the nonreduced full coefficient ring. Over just the unramified core it gives the corresponding absolute coefficient action. At \(3\) the core-only image in the full \(O\)-order has conductor zero: multiplication by \(\zeta_3-1\) sends a nonzero core vector into the independent monic \(\zeta_3-1\) lane, also at finite depth. In what follows use full \(O\); the conductor in the core-only target \(A[U]\) follows by the same monic computation.

In the map \(S\to T\), \(V^j\mapsto6^{w_j}U^{r_j}\), where \(pj=7w_j+r_j\), \(0\le j,r_j<7\). The permutation of residues shows injectivity and gives the actual embedded order \(B\). Ordered by **target \(U\)-slot**, its coefficient exponents are
\[
  (0,1,0,1,0,1,0)\text{ at }2,\qquad
  (0,2,1,0,2,1,0)\text{ at }3.
\]
Thus the integral index lengths are \(3,6\) per original \(p\)-coefficient lane. The conductor in \(T\) is \(I_6\) at \(2\), \(I_{12}\) at \(3\): the monic exponents present are the semigroup \(\langle p,7\rangle\), and multiplying by each \(U\)-basis element gives the first shift after all gaps. Equivalently its source ideals are \((V^3,6)\) and \((V^4,6V^2,6^2)\). At \(3\), in the normalization of CP-377, the full \(O\)-source has values \(6j+7k\), \(0\le j<7,0\le k<2\), distinct modulo \(14\); hence its normalization index is \(15\) over the unramified coefficient lane and its conductor there is \(w^{30}\), not \(I_{12}\). These follow by the same complete leading-slot subtraction in the semigroup \(\langle6,7\rangle\).

At depth \(h\) the source map has kernel \(\operatorname{Ann}(6^{w_j})\) in source slot \(V^j\), and the actual image has coefficient ideal \(p^{\min(w_j,h)}\) in target slot \(U^{r_j}\). Thus the finite kernel length is \(\sum_j\min(w_j,h)\). For a source ideal use both steps: the source \(I_k(V)\) already restricts its \(V^j\) coefficients to exponent \(p\max(0,\lceil(k-j)/7\rceil)\), and the map adds \(w_j\) before clamping at \(h\). Equivalently the embedded target is \(U^{pk}B_h\), not the saturated \(I_{pk}(U)\). At finite depth one the \(3\)-adic image has conductor \(I_6\), coming from its last live \(U^6\) slot, whereas the integral conductor's image \(I_{12}\) is zero. At \(3\) from depth two and at \(2\) at every depth the finite conductor is the indicated integral conductor image. To check this directly for target mask exponents \(b_r\), the conductor exponent in slot \(r\) is
\[
       \max\bigl(0,\ \max_{0\le j<7}\{b_{r+j\bmod7}-\lfloor(r+j)/7\rfloor\}\bigr).
\]
No finite cancellation of \(U\) is used.

On the unramified coefficient core \(A\), the changed order is also the two-fibre restriction of an ordinary Frobenius lift before imposing the monic constant: in \(A[t,U]/(U^7-t)\simeq A[U]\) use coefficient Frobenius, \(U\mapsto U^p\), \(t\mapsto t^p\). This carries the ideal \((t-6^p)\) into \((t-6)\), and produces the displayed relative map. Neither fixed fibre is asserted to be stable. At 2 this uses the full coefficient order; at 3 the map with ramified coefficients retained is not an absolute coefficient lift.

## 2. Shifted marks and the correction ideals

The short, long, and total weights shift from \(4,5,7\) to \(4p,5p,7p\). Literal bit drops and actual site permutations commute with the map. A source normalized reciprocal \([a]\) of \(V^k a\) maps to the shifted normalized reciprocal of \(U^{pk}\phi(a)\); the statement uses the scalar map on coefficient classes and their new annihilators in finite images. Applying the old weight-\(k\) target reciprocal instead gives the extra factor \(U^{(p-1)k}\), not the same mark. A full embedded literal section lifts by choosing one preimage in every retained word coordinate and one common total preimage, then filling complements. This proves an image-and-pasting statement, not uniqueness or equality of independently chosen finite preimages.

For the generated atlas the correction \(J_k(V)=2I_{2k}(V)+I_{k+7}(V)\) maps to
\((2U^{2pk}+U^{p(k+7)})B\), where the notation denotes the sum of the two principal \(B\)-ideals. Compare with the **shifted** saturated \(T\)-atlas, which keeps total \(I_{7p}\), not the old \(I_7\).
\[
\begin{array}{c|c|c|c|c}
p&\text{embedded short}&\text{embedded long}&\text{saturated short}&\text{saturated long}\\\hline
2&I_{22}&U^{24}(B+U^3B)&I_{22}&I_{24}\\
3&U^{24}B&U^{30}B&I_{24}&I_{30}
\end{array}
\]
At \(2\), \(B+UB=T\), but \(B+U^3B\) lacks the primitive \(U\)-slot (it has only \(6O\,U\) there). At \(3\) the differences of the two exponents in each correction belong to the source semigroup, so each embedded ideal is principal over \(B\). Taking the \(T\)-span therefore is a different operation. With the actual embedded \(B\)-ideals, generation commutes with the ring map. The original component/reference constructions for fixed masks still have coordinated lifts: choose one preimage for each required reference total and for each allowed difference in the image of its correction, and select one word preimage and fill its complement. This does not imply equality of chosen lifts and does not apply to the saturated corrections.

## 3. Exact long-mark comparison and the first missing read

Use the [CP-374](unsplit-long-residue-repair.md) scheme, but with shifted weights and the prescribed total \(U^{7p}\). At depth \(h\) the total is zero for \(h\le p\); otherwise put \(m=h-p\). Removing the marked total factor means passing to the actual scalar quotient modulo its annihilator; here the annihilator of \(6^p\) is \(p^{h-p}\). The native source coarse and absolute long marks are
\[
   S/(p^m,2V,V^4),\qquad S/(p^m,2V^3,V^5),
\]
mapping by \(V\mapsto U^p\) to the saturated target \(T/(p^m,U^a)\), \(T/(p^m,U^b)\), where \((a,b)=(8,10)\) at \(2\) and \((3,9)\) at \(3\). Between these is the quotient of the physically embedded total by its embedded correction, before mapping it to the saturated mark. The following entries are kernel/cokernel lengths **from the native source to the saturated target**, per original coefficient lane:
\[
\begin{array}{c|c|c|c|c}
p&m&\text{absolute long}&\text{coarse}&\text{correction tail}\\\hline
2&m\ge1&1/3&0/3&1/0\\
3&1&0/4&0/2&0/2\\
3&2&2/5&1/2&2/4\\
3&m\ge3&5/5&2/2&4/4
\end{array}
\]
At \(2,m=1\) the long kernel is the finite source class \(V^4\), already zero in the embedded image. At \(m\ge2\) the source-to-embedded long map is injective; the same kernel length now comes from saturation, on \(6V^2\) after removing the total. Thus the **embedded-to-saturated** kernel is zero in the first case, one lane in the second. At \(3\) both source marks inject into their embedded counterparts at every live depth. The elementary computation is to map each surviving \(V^j\)-slot to \(U^{pj}\) in the displayed quotients. For example at \(3\) the stable absolute long source has three slots modulo \(p^3\); the target sees separately \(2,1,1\) coefficient layers from those three slots, leaving the kernel and cokernel of length five.

The integral \(2\)-primary lost physical long class is \(6V^9\mapsto U^{25}\), unchanged as an embedded read but killed by saturating \(J'_5\). At \(3\), \(3V^8\mapsto3U^{24}\) is killed by that saturation, while \(U^{25}\) in the shifted target correction tail has no source read. These can be placed on the old long \(d\) at slot \(11\) along 0132 → 0231, scaling back with the corresponding shifted reciprocal. If instead retaining the **unshifted** target long quotient, the entire new total \(U^{7p}B\) is already in the old \(J_5\), and no absolute long correction survives that comparison.

Even the first omitted saturated *coarse* class \(U^{7p+1}\) forces full coefficient saturation if one requires it through an intermediate suborder \(B\subseteq C\subseteq T\) with the same marked total. Indeed \(1\) is a gap of \(\langle p,7\rangle\), and this class survives at depth \(h\ge p+1\). If it has a read, some \(z\in C\) satisfies \(U^{7p}(z-U)\in I_a'\), with \(a'=22\) or \(24\) respectively. Integrally cancel the regular total; in the finite order the exact colon ideal is \(I_{a'-7p}+\operatorname{Ann}(6^p)\). Since \(a'-7p\ge2\) and the annihilator is in \(pT\) at live depths, \(z\equiv U+\) higher terms modulo \(p\). The powers \(1,z,\ldots,z^6\) then have triangular coefficient matrix with diagonal one over the monic \((O/p)[U]/U^7\), also for nonreduced coefficients at \(3\). Its determinant is a unit, so \(C=T\) (or the full finite target). This is a constraint on repair by coefficient suborder with the old shifted total, not a prohibition on separate marked labels.

**Reproduction.** Run [check_relative_twisted_monic_order.py](../../computations/check_relative_twisted_monic_order.py). It checks both exact monic lattices and conductors, all depths \(1\) through \(9\), the native/embedded/saturated quotient comparisons, and the old long reciprocal witness at the genuinely shifted weights.


[Lean verifies the shifted exponent supports and conductor cutoffs](../../computations/formal/cp379/ShiftedApery.lean) for the numerical semigroup model used here.
