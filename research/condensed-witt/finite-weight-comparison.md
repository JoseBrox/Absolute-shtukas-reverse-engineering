# Condensed realization and the first Witt carry

This is a finite-weight comparison for the literal [CP103-W tower](../../manuscript/65-witt-frobenius.md#cp103-w-one-integral-object-and-two-modifications). It keeps the original polynomial lattice and both maps. It does not construct an intrinsic absolute-shtuka base or recover the real metric.

## The condensed objects and the marked maps

Use condensed modules on the site of profinite sets, with jointly surjective finite covers, as in [Scholze's lectures, §2](https://arxiv.org/abs/2605.03658). Globally give \(R=\mathbb Z[q,q^{-1}]\) and the finite free modules \(\Gamma(L)_d\otimes R\) the discrete topology. In the local comparison use the compact \(p\)-adic topology on \(\Gamma(L)_d\otimes\mathbb Z_p\). Here \(\Gamma(L)\) is the original tensor product of symmetric-function rings, one for each basis label of \(L\). For either topology the condensed module sends a profinite test space \(S\) to its continuous maps into the module.

Use the weight-graded family, with multiplication, coproduct, distinguished curves and Adams maps in their original degrees. A finite list of weights need not be a Hopf quotient. All structure maps are given by the same integral polynomials. A finite tensor product of weight pieces is finite free over the base, so the usual finite-free matrix construction of the structural maps also works over the condensed base. On the local side, completing those finite free pieces is the same as base change to \(\mathbb Z_p\); no infinite direct sum is identified with a completed product.

The comparison is the original polynomial map applied pointwise, before rationalization. At parameter \(q\), the maps go from the \(\psi_n\)-pullback with parameter \(q^n\) to parameter \(q\) in the coordinate-algebra convention. On a distinguished curve \(H\), the first uses \(H([n]_q t)\); the second uses \(\prod_{a<n}H(q^at)\). The identity \([mn]_q=[m]_q[n]_{q^m}\) proves the first cocycle. Enumerating exponents \(a+mb\) proves the second. At \(q=1\) these give the weight dilation and \(H^n\), respectively. At a primitive \(n\)-th root \(\zeta\), the product on one alphabet letter is \((1-x^nt^n)^{-1}\); multiplicativity on alphabets and symmetric-polynomial injectivity recover \(A_n\) by reindexing at \(t^n\). This uses the forward map and distinguishes the two modifications. No inverse at the cyclotomic divisor is asserted.

Evaluation on the one-point space reflects equality of the original integral maps. More strongly, for an injective map \(T\) of the local finite free lattices with finite cokernel \(C\), the exact sequence remains exact on **every** profinite test space. The image is open, its inverse map from the image to the source is continuous, and a map into the finite discrete \(C\) lifts by a choice of one representative per coset. Thus the condensed cokernel is exactly the finite group \(C\) with its discrete topology. This statement does not require solidification.

## Fixed points and the exponent

Let \(p\) be prime and let \(q\in\mathbb Z_p^\times\) have order \(e\mid p-1\). On one label write \(G_e(t)=\prod_{a<e}H(q^at)\). The second modification acts on the ghost \(P_i\) by \(p\) if \(e\mid i\) and by \(1\) otherwise. Its inverse over \(\mathbb Q_p\) sends
\[
H(t)\longmapsto H(t)G_e(t)^{-(p-1)/(pe)}.
\]
Indeed the logarithm of \(G_e\) is \(e\) times the part of \(\log H\) supported on multiples of \(e\). Also \(G_e-1\) starts in weight \(e\) by invariance under \(t\mapsto qt\). The coefficient of \((G_e-1)^j\) in the inverse has valuation \(-j-v_p(j!)\), since every factor of the falling numerator has valuation \(-1\). For a weight-\(D\) monomial, allocate \(m_i=\lfloor d_i/e\rfloor\) to each generator of weight \(d_i\). Then \(\sum m_i\le m=\lfloor D/e\rfloor\) and \(\sum v_p(m_i!)\le v_p(m!)\) by the multinomial identity. This bounds the inverse denominator on the full weight lattice, also for several labels. It is attained: specialize one label to \(H=(1-t)^{-1}\). Then \(G_e=(1-t^e)^{-1}\), and the last binomial term contributing to weight \(D\) has strictly smaller valuation than all earlier terms. This remains true when \(e\) does not divide \(D\), because the remaining coefficient of \(H\) is \(1\). Thus the cokernel exponent is \(p^{m+v_p(m!)}\) for any nonempty label set. At \(e=p-1\) these are the Minkowski exponents; no finite-subgroup action is used. The observation and provisional credit are recorded in the [handoff](../../mailbox/boltzmann-condensed-witt-handoff.md).

The determinant is different: in the rational ghost monomial basis its valuation is the sum, over all labeled weight-\(D\) monomials, of the number of factors with degrees divisible by \(e\), counting repetitions. This also follows from the native triangular matrix.

## Full Smith factors before and at the first carry

Use the integral \(p\)-typical coordinates \(Y_{k,j}=A_kX_{p^j}\) of CP103-W, with \(p\nmid k\) and weight \(kp^j\). Since \(e\mid p-1\), all the ghosts in the sector \(k\) are multiplied by \(p\) if \(e\mid k\), and otherwise fixed. Rational ghost equality, followed by torsion freeness, identifies the actual integral map: it is multiplication by \(p\) in the active \(p\)-typical sectors and the identity in the others.

If \(D<pe\), no active generator with \(j>0\) occurs. Each original weight-\(D\) monomial in the integral \(Y\) basis is multiplied by \(p^a\), where \(a\) is its number of active factors. This gives every elementary divisor, for any finite number of labels.

At \(D=pe\) the only additional active generator, in each label, is \(y_1=Y_{e,1}\). Set \(y_0=Y_{e,0}\). The first two ghost equations give
\[
B_p(y_0)=p y_0,\qquad
B_p(y_1)=p y_1+(1-p^{p-1})y_0^p .
\]
Consequently each label contributes the two-dimensional block on \(y_0^p,y_1\) with a unit off-diagonal entry and determinant \(p^{p+1}\). Its Smith factors are \(1,p^{p+1}\). Every other monomial remains diagonal as above. The blocks are independent even with multiple labels, since \(y_1\) by itself uses the whole weight. In the first modification, the map in weight \(D\) is \(p^D\) times the identity when \(e=1\), and the identity when \(e>1\), since then \([p]_q=1\).

For example, at \(p=2,D=2\) one label gives Smith factors \((1,8)\) for the second modification, but \((4,4)\) for the first. Both become invertible over \(\mathbb Q_2\). At \(p=3,e=2,D=6\) the exponents in the full one-label Smith list are \(0,0,0,0,0,1,1,1,2,2,4\), whereas the first map is the identity. The [exact replay](check-native-smith.js) builds the native \(h\)-monomial matrices directly and uses modular prime-power elimination at precision high enough that no nonzero invariant factor is truncated. It checks 72 cases, and checks determinant and exponent separately.

## Ordinary and derived reductions are not interchangeable

For an injective marked map \(T:M\to M\) with finite cokernel \(C\), its ordinary reduction modulo \(p^h\) has kernel \(C[p^h]\) and cokernel \(C/p^hC\). In the derived tensor of \(C\) with \(\mathbb Z_p/p^h\), these are the homology in degrees \(-1\) and \(0\) of the two-term reduced lattice presentation. The same computation works for condensed modules over \(\underline{\mathbb Z_p}\) using the finite free presentation. For the second weight-two map at \(p=2\), the reduced kernel and cokernel have length \(\min(3,h)\); for the first they have length \(2\min(2,h)\). The two maps are both isomorphisms after rationalization, so an unmarked rational comparison loses this distinction. Even the determinant and exponent need not give the intermediate factors in a larger lattice.

The next questions are the full Smith profiles beyond the first carry, sheaf descent for varying (not just fixed) parameters, and a genuinely intrinsic construction of the markings and metric. Transporting the literal original data to condensed modules is not such a reconstruction.
