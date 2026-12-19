# Integral half-shears with a commuting fourth head on the high tied square

On the original two tied tensor-square charts with normal masks \(7,6\), there are two explicit integral half-shears that give a common first-head retraction with both \(P_3\to X_1\) and \(P_5\to X_1\) integral isomorphisms. A changed fourth-head retraction commutes with it and retains the actual carried sublattices. The carrier has original rank \(128\), and each of the two first-head comparisons has rank \(63\). The fourth-head partner restriction is **not** asserted to be an isomorphism, and there is no assertion about the second head or adjoining lower charts.

## The exact integral shear span

Let \(p_1^m\) denote the literal first-head projection on normal \(m\). For each \(t=2,4,10,12\), take the genuine physical first-head shear \(1\mapsto1+t\) on the underlying comb and its tied-square lift, then take its block from the source head kernel to the receiving head image. Write that integral block as \(B_t\). Each block carries the relevant original marks. A linear combination \(F\) is the added first-head block, with change of coordinates \(1-F\).

For each of \(P_3,P_5\), remove the primitive parts supplied by the actual diagonal maps. The resulting comparison has deficiency size \(33\). Relative to the integral \(B_2\) comparison, the normalized three remaining operators are commuting involutions with common dimensions \(3,10,10,10\) for sign patterns \(+++,--+,-+-,+--\). These multiplicities are checked by the traces of all eight subset products. Since the literal \(B_2\) determinant is \(-1\), in the order \(2,4,10,12\) the two physical determinants at coefficient vector \((c,b,d,e)\) are both
\[
 -(c+b+d+e)^3(c-b-d+e)^{10}
 (c-b+d-e)^{10}(c+b-d-e)^{10}.
\]

The four raw integral columns have an exact minor of determinant of absolute value two and rank three modulo two. Their sum has every entry even. Consequently the lattice of integral matrices in their rational span has coefficient lattice
\[
 \mathbb Z^4+\mathbb Z(1,1,1,1)/2.
\]
The four displayed linear forms are integers on this lattice, so the two determinants are units exactly when all four forms are \(1\) or \(-1\). These are the eight signed single shears and the eight half-sign vectors \((\pm1,\pm1,\pm1,\pm1)/2\) with negative product of signs. This classification concerns this actual four-shear span, not all integral first-head maps.

## Two exact commuting companions

Take \(F=(-B_2+B_4+B_{10}+B_{12})/2\), or the analogous half-shear with the only minus sign at \(10\). The two original fourth-head diagonal maps admit native correction spaces of dimensions \(10\) and \(8\), constructed from all literal \(K_4\) inclusions on the two charts. In the exact primitive bases of the [independent replay](sixteen-letter-integral-half-shears-on-high-tied-square.py), the same four signed coefficients give corrected fourth-head diagonal maps \(M_7,M_6\) for both choices of \(F\). The integral corrections preserve the fourth-head image and identity on it and preserve the true carried marks.

The original uncorrected fourth-head maps fail to intertwine \(F\) (81 nonzero raw commutator entries and 192 failed carried pairings). After the four diagonal corrections, the actual equality \(M_6F=FM_7\) holds exactly. **No fourth-head off-diagonal block is needed.** The corrected fourth head is literally block diagonal on the two charts. The replay verifies both retractions, all actual first- and fourth-head carries, the commutation, and the two whole \(63\)-dimensional comparison determinants \(-1\) for each of the two half-shears. The fourth-head corrections alter entries on the actual \(P_5\) mark, so a fourth-head comparison with a prior frozen diagonal cannot be carried forward without a new proof.

This supplies a genuine changed companion outside the [whole-carrier two-natural-companion obstruction](sixteen-letter-natural-companions-full-atlas-obstruction.md), but only on the indicated high two-chart carrier. In particular it does not produce a commuting comparison for its lower neighbors or a common signed comparison on the original atlas. A [separate characteristic-two construction](sixteen-letter-tied-square-commuting-quartet-characteristic-two.md) extends the comparison to all four charts over \(\mathbb F_2\), without claiming an integral lift.

The four-shear classification and changed-diagonal construction are due to the signed construction worker. The signed reviewer independently reconstructed the raw saturation, literal comparison frames and diagonal kernels, and checked that both corrected cross terms are zero.
