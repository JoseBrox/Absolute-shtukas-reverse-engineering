# All-weight Smith profiles at roots of order prime to the residue characteristic

This extends the [finite-weight comparison](finite-weight-comparison.md) from the first carry to every weight, at parameters \(q\in\mathbb Z_p^\times\) of order \(e\mid p-1\). The formula also allows a forward index \(n\) that does not fix \(q\). In that case the source is the original fiber at \(q^n\), in the given constant trivialization; the map must not be interpreted as iteration on the fiber at \(q\).

## The formula

Put \(r=v_p(n)\). Index the Smith list in weight \(D\) by tuples of partitions \(\boldsymbol\lambda=(\lambda_a)_a\), one partition for each label, of total size \(D\). In each partition let \(m_i(\lambda_a)\) be the multiplicity of the part \(i\). Use one **zero Smith entry** for a tuple containing a part \(i\) with \(e\nmid i\) and \(e\mid ni\). For any other tuple use the entry \(p^{b(\boldsymbol\lambda)}\), where
\[
 b(\boldsymbol\lambda)=
 \sum_a\sum_{\substack{e\mid i\\v_p(i)<r}}
 \Big((r-v_p(i))m_i(\lambda_a)+v_p(m_i(\lambda_a)!)\Big).
\]
Sort the powers of \(p\) by exponent and put the zero entries last. A partition indexes a multiplicity, not a proposed Smith basis vector.

In particular, for \(n=p\) there are no zero entries, and all powers are determined by the multiplicities of parts divisible by \(e\) but not by \(p\). This computes the entire finite cokernel, not only its exponent. For \(h\ge1\) every finite exponent \(b\) contributes \(\min(h,b)\) to the length of both the kernel and cokernel of the reduced lattice map; each zero entry contributes \(h\) to each. In the actual condensed comparison the split finite \(p\)-primary groups represent those same kernel and cokernel sheaves over all profinite test spaces. These are assertions about the objects in each weight and reduction, not a choice of compatible Smith bases for the tower.

## Integral sector reduction and the source theorem

Use the original \(p\)-typical coordinates \(Y_{k,j}\), \(p\nmid k\), of [CP103-W](../../manuscript/65-witt-frobenius.md#the-local-sectors-and-the-earlier-hasse-tests). Since \(q^p=q\), the multiplier \([n]_{q^{kp^j}}\) on their ghosts is constant in \(j\). It is \(n\) if \(e\mid k\), zero if \(e\nmid k\) but \(e\mid nk\), and a unit otherwise. In the last case the numerator and denominator of \((1-q^{nk})/(1-q^k)\) both have nonzero residue. The original matrix therefore preserves each coordinate sector: the preservation can be checked on rational ghosts because the sector polynomial ring is the intersection of its rational version with the original integral polynomial ring in the triangular \(Y\) basis. In a unit sector the generator map is triangular with unit coefficient on each \(Y_{k,j}\), so is invertible integrally. A zero sector kills every element of positive weight. No coordinate change with a nonunit determinant has been made.

The collection of the sectors \(e\mid k\) on one label is the full \(p\)-typical decomposition of another copy of \(\Lambda_{\mathbb Z_p}\), with weights multiplied by \(e\). Explicitly match \(Y_{k,j}\) in that copy with \(Y_{ek,j}\) of the original marked tower. This identifies the restricted map on this actual integral summand with multiplication of the Witt curve by the integer \(n\), since all its ghosts are multiplied by \(n\). The unit part \(n/p^r\) of that curve operation is integrally invertible, so only multiplication by \(p^r\) contributes to its Smith list.

To compute that list, the Schur basis is orthonormal for the Hall pairing, and the rational power-sum basis is orthogonal with squared norms \(z_\lambda\). The form \(\langle f,[p^r]g\rangle_{\rm Hall}\) therefore has diagonal values \(z_\lambda p^{r\ell(\lambda)}\) in the power-sum basis. Its matrix in the integral Schur basis, which is the matrix of the curve operation up to transpose, is the modified pairing of [Evseev, Theorem 3.15 and Remark 3.16](https://arxiv.org/pdf/1210.2679#page=14). The elementary divisors in degree \(w\) are the powers indexed by the partitions of \(w\), with exponents given by his formula (1.2). This uses the established theorem, not a new proof of it.

In weight \(D\), tensor the active list with the other sectors and take the direct sum over sector degrees. Unit sectors contribute one factor \(1\) per monomial and a zero-sector monomial contributes zero unless its weight is zero. In a Kronecker product the nonzero exponents add, as is seen by tensoring the integral Smith operations on the factors; a zero diagonal entry makes the product entry zero. Replacing the part \(i\) of an active partition by \(ei\) restores its original weight, without changing its \(p\)-valuation. This proves the claimed formula for multiple labels as well.

## Checks and boundaries

The [replay](check-all-weight-smith.js) constructs the actual \(h\)-monomial matrix and performs prime-power elimination, independently of the integer pairing theorem and the sector proof. It compares 144 profiles with \(n=p^r\) and 216 additional profiles with general \(n\) against the formula. Reduction precision is \(p^{48}\); in the finite set of tests the predicted nonzero exponents are below 48, and the exact algebraic zero sectors in the theorem distinguish zero from truncation. For \(p=2\), \(e=1\), \(D=2\), the theorem gives the factors \(1,8\) predicted by the direct carry calculation. When \(e>1\) and \(n=e\), the nonmultiples of \(e\) vanish, as expected from the original forward cyclotomic formula.

This identifies the pointwise elementary divisors of the original map. It does not construct an integral diagonalization in the parameter \(q\), impose functorial Smith bases on all marked maps, or recover the real metric. The reduction from the original Witt endomorphisms to the source theorem is the contribution here.
