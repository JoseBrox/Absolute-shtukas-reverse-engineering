# Exact least-real orders on the original six-word AP26p orbit

On one literal orbit of six already-admitted words of the AP26p joint source, the two unchanged complete marks \(a,a'\) have an exact common least-real denominator. In the lexicographic physical spectator order that denominator is \(7{,}800{,}450\); the other possible table orders are checked below. Their two marked classes generate exactly \((\mathbb Z/D)^2\) in the image of the kernel pairing, not merely a group whose order divides a Gram determinant. This concerns the pre-masked six-word source; the optimizer does not extend by zero to the all-word source.

## 1. The actual words, marks, and metric

Take the old [joint AP26p tests][ap], the [balance equations][bal] and the actual \(d=2\) [unit-entry maps][unit]. Use the good output mask with \(C=\mathbb Z\langle w_2,w_3\rangle\) on the six nondesignated shared sites \(5,\ldots,10\). As in the original pre-mask metric comparison, restrict each labelled input first to the actual **preimage** of \(C\) at those sites. Use the fixed [CP105 finite product form][cp] and the original labelled Hilbert [direct sum][prices]. All four scores, primitive output maps, and actual common high factors are retained.

In the actual joint list take the full site-permutation orbit of its old witness: both rare names \(-\), all four designated names \(0\), and a single \(+\) with five \(0\)'s over the six free sites. Each of the six placements is an originally admitted word: the shared shift is \(1\), the common rare shift is \(-1\), and both designated equalities hold. This is a restriction by literal names, not an enlargement or a reweighting of the roster. Call its direct-sum source \(E\), synthesis \(\Phi\), and true integral image \(I_{\rm orb}\).

Keep the [previously fixed complete targets \(a,a'\)][marks]. Their first rare coordinate is \(x\), second rare is \(w_2\), and all six free coordinates are \(w_2\). The four designated coordinates are respectively all \(w_2\) or all \(y_{\rm loc}\). On the fixed rare minus and designated zero factors, the native maps \(P,Q\) are injective. The actual primitive exterior preimages are given by \(P(1,0,-1,0)=x\), \(P(1,1,-1,1)=w_2\), \(Q(1,0,0,0)=w_2\), and \(Q(0,0,-1,0)=y_{\rm loc}\), tensored with the old high-line generators. In particular these two exterior preimage tensors have a unit coefficient and disjoint coordinate support, owing to the two distinct designated \(Q\)-preimages. Both complete outputs are ordinary primitive marks even in a single one of the six word blocks.

On the free factors use the genuine \(C\)-preimage bases, with columns in order \(w_2,w_3\):
\[
 D_0=((1,0,0,0),(1,0,-1,-1)),\qquad
 D_+=((0,1,0,0),(-1,1,0,0)).
\]
They are checked by multiplying by the actual maps \(Q,P+Q\), respectively. The fixed spectator tensor Gram is
\(G=\frac13\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)^{\otimes2}\)
in lexicographic order, and the two free-slot Grams are \(H_i=D_i^tG D_i\). Common positive factors from the original first-plane and high-line lengths multiply the whole source Gram uniformly, and do not affect the minimum. The exterior factors are identical in all six word blocks. Because their synthesis is injective, the least-real lift of either target is the tensor of its actual exterior preimage and the same free-slot least-real lift: after identifying the exterior output by its inverse, the whole map is the identity on the common exterior factor tensored with the free-slot addition. Its orthogonal least section tensors with that identity. In particular this argument never projects out an exterior mark.

## 2. A seven-coordinate normal system with exact denominators

In each word block the free synthesis in its true \(C\)-preimage basis is the identity to \(C^{\otimes6}\). Put \(K_i=H_i^{-1}\), \(A=K_+H_0\), and let \(A_j\) act in free position \(j\). The covariance of the full six-word sum, in literal free output coordinates, is
\[
  \sum_{j=1}^6 K_0^{\otimes(j-1)}\otimes K_+\otimes K_0^{\otimes(6-j)}
             =\Big(\sum_j A_j\Big) K_0^{\otimes6}.
\]
Thus if \(z=(\sum_j A_j)^{-1}w_2^{\otimes6}\), the actual free least lift in word \(j\) has coefficients \(A_j z\). All these inverses exist because the sum of the actual positive covariances is positive definite.

The physical permutations of the six free sites preserve the word orbit, its original norms, and \(w_2^{\otimes6}\). Therefore \(z\) is symmetric. Write \(z_k\) for its coefficient per literal free tensor coordinate with \(k\) copies of \(w_3\) (no division by orbit size). If \(A=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\), the normal solve is exactly
\[
  ((6-k)a+kd)z_k+(6-k)b\,z_{k+1}+kc\,z_{k-1}=\mathbf1_{k=0}
             \qquad(0\le k\le6).
\]
In one word block, with plus site distinguished and \(j\) copies of \(w_3\) on the other five sites, the coefficients are \(az_j+bz_{j+1}\) and \(cz_j+dz_{j+1}\), for the two choices at the plus site. All six blocks agree after the literal permutation.

In lexicographic physical spectator order \(A=\left(\begin{smallmatrix}3/2&0\\-1/3&5/6\end{smallmatrix}\right)\). The coefficient denominators have least common multiple
\[
   D=7{,}800{,}450=2\cdot3\cdot5^2\cdot7\cdot17\cdot19\cdot23.
\]
For example, the two coefficient rows for a distinguished plus block, multiplied by \(D\) in order \(j=0,\ldots,5\), are
\[
  (1300075,\ 52003,\ 4522,\ 646,\ 136,\ 40),\qquad
  (-260015,\ -9044,\ -646,\ -68,\ -8,\ 0).
\]
They have no common cancellation with \(D\). If the fixed primitive spectator table is read in another uniform site-word order, the covariance Gram has just three possibilities corresponding to the opposite-corner pairings. A second gives the same \(A\) and \(D\); the third gives \(A=\left(\begin{smallmatrix}0&-6/5\\4/3&64/15\end{smallmatrix}\right)\) and \(D=33{,}660{,}672=2^8\cdot3\cdot41\cdot1069\). The exact replay checks all three by also solving the unreduced 64-coordinate covariance on the free output. These are table-order controls for the same inherited metric prescription, not an arbitrary replacement of that metric.

## 3. What the marked class detects, and what cannot transfer

Let \(K=\ker(\Phi:E\to I_{\rm orb})\), an ordinary primitive kernel, and clear the single rational Gram by a uniform positive factor to obtain an integral pairing \(G_E\). For any \(u\in I_{\rm orb}\), pair a true integral lift \(s\) with \(K\). The class of this functional in \(K^*/G_E(K,-)\) is independent of \(s\). Its order is the least positive \(m\) with \(mL_{\mathbb R}(u)\in E\): the real minimum is \(s-q\), with \(q\in K_{\mathbb Q}\) the \(G_E\)-orthogonal projection of \(s\) to \(K\), and \(m q\in E\) is equivalent to \(m q\in K\) by primitivity. Uniformly clearing the Gram does not change this order.

The computed free denominator is therefore the exact order of each old mark, not a bound from the size of the full group. More precisely, the two primitive exterior preimages have disjoint support, so on the marked plane \(\mathbb Z a\oplus\mathbb Z a'\) the optimal lifts are integral precisely on \(D\mathbb Z a\oplus D\mathbb Z a'\). Their classes in the **image** of actual output marks generate exactly \((\mathbb Z/D)^2\). In the lex case this includes an exact \(5^2\)-primary order on each of the two unchanged marks, well beyond an obstruction inferred only from the orders of site swaps. Each original mark still has its ordinary integral lift at every prime.

The restriction does not silently compute the full-source minimum. For either mark, the omitted true joint word with free labels \((+,+,-,0,0,0)\), and the same rare and designated labels, emits the identical complete output by an actual integral lift \(s'\) in the pre-masked source. Its label sum is \(1\), as required. If \(v\) is the computed orbit minimum extended by zero to the larger source, \(D(v-s')\) is in its **ordinary integral kernel**. The old orthogonal direct sum gives \(\langle v,D(v-s')\rangle=D\|v\|^2>0\). Thus the orbit minimum is not least over all original words, for either unchanged mark. Nothing here determines the full-source denominator or extends this exact order to the full-source-then-output order of restriction.

[ap]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d165163b926d71d52b264b34f3d85b016fd62f73/research/foundations-rebuild/four-site-original-overlap-raw-frame.md#L5-L28
[bal]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d165163b926d71d52b264b34f3d85b016fd62f73/research/foundations-rebuild/rare-class-raw-loss-in-two-score-windows.md#L5-L32
[unit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d165163b926d71d52b264b34f3d85b016fd62f73/research/foundations-rebuild/uniform-multi-cut-relation-loss.md#L60-L81
[cp]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d165163b926d71d52b264b34f3d85b016fd62f73/research/intrinsic-comparison/four-letter-filtrations.md#L18-L53
[prices]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d165163b926d71d52b264b34f3d85b016fd62f73/research/foundations-rebuild/exact-index-for-a-two-level-original-price.md#L56-L70
[marks]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d165163b926d71d52b264b34f3d85b016fd62f73/research/foundations-rebuild/least-real-lifts-and-ordinary-marks-on-the-four-site-restrictions.md#L7-L45

[Standalone exact checker](../../computations/support/exact-least-real-orders-on-the-ap26p-six-word-orbit.py) · [Expected output](../../computations/support/exact-least-real-orders-on-the-ap26p-six-word-orbit-output.txt). Independent replay recovers the normal system on all three permitted table Gram layouts and checks the marked orders and the omitted admitted word. The full-source denominator remains open.
