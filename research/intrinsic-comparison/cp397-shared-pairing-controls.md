# One shared occurrence does not inherit two pivot probabilities

AP-007.34n gives an exact first variation for **separate** registers whose active matches use one common set of upper positions. On an overlapping output it is tempting to reuse a single physical occurrence for two pivot references and multiply their individual probabilities of zero loss. This fails on an actual compatible-word geometric test. It is not a counterexample to AP-007.34n: the separate-register resource in that theorem is essential.

## 1. The fused-reference test

On one carrier take two literal reference observations \(O_1,O_2\), let \(W=O_1\vee O_2\), and retain one common constrained observation \(A\le O_1\wedge O_2\). The [two-chain volume rule][chains] uses heights \(0,\xi\) for the two reference chains and preserves actual shifted joins and meets in that two-chain lattice. It does not require a fictitious joint law for three arbitrary flags. Monotonicity then gives for \(z\ge0\)
\[
 \begin{split}
 v(W\vee A[z])-v(W)
  &\le v(W\vee (O_1\wedge O_2)[z])-v(W)\\
  &=\mathbb E(z-|\xi|)_+ .
 \end{split}
\]
The lower side is nonnegative, and if \(A=O_1\wedge O_2\) the displayed bound is exact. The right derivative of a gain of this form, when it exists, is at most \(\Pr(\xi=0)\); without needing existence this bounds its upper first-order rate. The reference join here is a **literal** preservation requirement on a method using one paired occurrence. It is not a bound for an arbitrary signed multirow assembly that keeps distinct resource occurrences.

## 2. Two honest pivots with positive separate supply, zero shared slope

Use the [actual Gaussian physical register][gaussian] with one positive word tap \(X\) and a stationary \(O\). In the geometric value the relative height \(X\) has centered normal law of variance \(\sigma^2>0\). Use one compatible physical frame and the genuine equation \(B=(1,1)\) on \(L=(O,X)\). Its solution observation is \(A=O\wedge X\). Taking the first or the second actual input as pivot gives reference \(O\) or \(X\); the losses are \((-X)_+\) and \(X_+\). Each has a zero atom of mass \(1/2\). The joint reference of the proposed shared occurrence is not an independent extra copy of either read: it is the literal \(W=O\vee X\) and its loss from \(A\) is \(|X|\). In this two-pivot case the fused gain equals the sum of the two separate gains minus (z), since ((z-|x|)_+=(z-x_+)_++(z-(-x)_+)_+-z). The shared gain is
\[
  \mathbb E(z-|X|)_+ =
   \frac{z^2}{\sigma\sqrt{2\pi}}+O(z^4)
   \ \le\ \frac{z^2}{\sigma\sqrt{2\pi}},
\]
so the first variation is zero, rather than \(1/4\). Neither reference was produced by pretending a bit complement gives the real height \(-X\).

This is also an actual ordered column volume test, not only an abstract lattice comparison. In [AP-007.34l][ordered] take the scalar equation system \(B=(1,1),R=(1,-1),J=(1,0), C=1\), with \(W\) carrying the two original competing words with their separate tags. The two outputs of \(W\) have coefficients \(1,1\), not a newly identified tag. The compatible complementary word uses the same physical XOR frame. Supply one suffices in the theorem for that scalar case, and the difference of the two systems is \(v(W\vee A)\) in its normalization. For the pair reward \(z\), use \(W[-z]\) in the unpaired slots of the unrewarded comparison; in a term with \(j\) upper slots and \(c\) paired positions, this and removing the \(c\) rewards subtract \(jz\) in total. Restoring \(z\) per slot gives the exact stated \(v(W\vee A[z])-v(W)\). No unrestricted mixed-real price inequality is needed for this computation.

On one fixed finite-place price law the same argument gives a useful exact test without assuming that law is Gaussian: let \(a=\Pr(\xi>0)\), \(b=\Pr(\xi<0)\), \(p_0=\Pr(\xi=0)\). The two separate zero-loss masses are \(a+p_0,b+p_0\); the shared derivative for the meet is \(p_0\), and the independent-product prediction exceeds it by exactly \(ab\). Strictness thus requires both signs in that **same** component. If one later averages, the excess is the average of \(ab\), not the product of the averaged positive and negative masses.

## 3. Two genuinely different product columns on one named output

The test need not use the same constrained object twice. Keep the shared first register and use a second original word register with stationary \(Z\) and two distinct actual frame readings \(Y_1,Y_2\). With the same equalizing equation in that register, take \(D_j=Z\wedge Y_j\). Then \(A_j=A\otimes D_j\) are different product columns, with references \(O\otimes Z\) and \(X\otimes Z\), respectively. Both separate product-column tests have slope \(1/4\) for centered nonzero Gaussian taps with ample supplies; the factors used in their individual loss law are disjoint registers. A shared occurrence retaining both references has any common constrained carrier below their meet, so §1 still applies. Tensoring both references by the same disjoint stationary factor leaves their relative height \(|X|\); the common first-order gain in that route is zero.

For a concrete output label, use actual coefficient directions \((1,1)\) and \((1,0)\) under the original Euclidean row norm. They are independent but have crossed Gram \(\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\), and the same literal short row \((1,0)\) is nonzero on both. The obstruction is to a method claiming one paying occurrence on that shared output can realize a product of the separate favorable masses while preserving the original references. It does not prove that the entire two-row array has zero gain; allocating distinct resources, or an integral signed construction with a different actual retained carrier, could escape it. Erasing the old word selector when passing to \(W\) would also be a different test, not a way to refute the comparison above.

The theorem under audit has separate registers and does not make the false inference tested here. A reversible common change of output basis, even with nonzero real crossed coefficients, does not remove this issue for an actual one-occurrence route.


## 4. A genuinely irreversible two-to-one output that still has positive gain

The previous obstruction leaves room for using two different actual product rows, without treating two pivots of the same row as new independent resources. Here is a restricted positive case on one compiled arithmetic tensor, not a simultaneous scarce-supply theorem.

Use the actual product input matrices
\[
 B_1=\begin{pmatrix}1&0&1&0\\2&1&2&1\end{pmatrix},\qquad B_2=(1,1)
\]
and the unimodular input frames
\[
 Q_1=\begin{pmatrix}1&0&-1&0\\0&1&0&-1\\1&-2&0&0\\0&1&0&0\end{pmatrix},
 \qquad Q_2=\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\]
Order the rows of \(P=Q_1\otimes Q_2\) so the two product solution rows \(J\) are last, the other six being \(R\). With \(B=B_1\otimes B_2\) and \(L_1=(O,O,X_a,X_e),\ L_2=(O,X_d)\), the actual identities are \(RB^{\mathsf T}=0\) and \(JB^{\mathsf T}=I_2\). Use the noninvertible output row \(C=(1,1)\) and one stationary competitor \(W\). The first two pivot columns have signed contributions \( (1,-2)\) and \((0,1)\) before applying \(C\); on the actual input row the signed combination gives \(CJ=(1,0,-1,0,0,0,0,0)\). Equivalently, on the four slots of the first factor the row \((1,-1,0,0)\) has squared norm \(5+1-4=2\). Thus the output really uses two solution channels and their cancellation in one row; it is not an invertible reparametrization of two separate outputs.

The [actual AP34k compiled comparison][compiled] applies with \(r=2,\ s=8,\ m=1,\ N=9\): the cloud conversion \(L\otimes F\mapsto B^{\mathsf T}Y\) and the two orientations of the retained \(Y\) on the literal labels are supplied by [AP34n’s word construction][sim]. For stationary \(W\), shift only its competitor score by \(-z\) and use the compiled array \(S_{W[-z]}\). With the known \(PL\) block present, the identity is
\[
   V(S_{W[-z]};F)-V(PL)+z
         =v(W[-z]\vee A')+z ,
\]
where \(A'\) is the merged constrained output. Taking the extra reward relative to the zero case gives the usual nonnegative gain over \(v(W)\). This is a numerical subtraction of the known-block volume, not removal of that block or reassignment of the \(z\) score to a different tensor.

Use independent fair physical bits \(a,e\) in the first register (for example \(e=c+ab\) on a uniform three-bit alphabet in the common full frame \((a,e,b)\)), and an independent fair physical tap \(d\) in the other register. With stationary pivots and nonzero centered Gaussian scores, the actual two first-register constrained branches have losses \(\Delta_a,\Delta_e\), and the shared second-register branch has loss \(\Delta_d\). The signed unit output is the join of the two literal product constraints; its loss is
\[
                  \Delta_d+\min(\Delta_a,\Delta_e).
\]
Thus the compiled scalar geometric reward response at every fixed \(z\) is
\(\mathbb E(z-\Delta_d-\min(\Delta_a,\Delta_e))_+\), with derivative
\(\tfrac12(1-(1-\tfrac12)^2)=3/8\).
As a held-out test replace only the second active first-register tap by the same \(a\) tap, keeping the marginal laws and all coefficient matrices. The derivative becomes \(1/4\). This verifies dependence on the actual overlap while the individual laws remain unchanged. At a fixed prime the compiled volume comparison is in the applicable price component; no assertion of the same numerical local Gaussian law is needed.

The real coefficient cost here can be computed on that **same** \(S\), not on separate outputs: the orthogonal cloud tags of its three blocks give a normalized squared Frobenius factor
\[
     D^2\big[(\|P\|_F^2+\|CJ\|_F^2+\|W\|_F^2)\|B\|_F^2
                         +\gamma\|C\|_F^2\big]
       =D^2(792+2\gamma).
\]
Here \(D\) is the word size in AP34k notation, \(\gamma\) the actual retained fraction of the word-pair support, and the factors are \(30,2,1,24,2\), respectively. In the retained \(CY\) term the lower solution-row labels remain distinct; its (2\gamma\) contribution is from \(\|C\|_{\mathrm F}^2\), not from canceling those lower tags. The cloud-tag orthogonality is that of the literal compiled tensor; it does not separate the two product contributions **within** the cancelling coefficient. The [exact coefficient replay][replay] checks these matrices and constants. In the corresponding ordered formulation without the known block, AP34l applies at rational supplies at least \(r/m=2\), not at the scarce supplies of AP34n. This case is therefore a same-array coupled gross real cost and positive irreversible geometric gain, not the sharp normalized coupled real comparison across arbitrary overlaps.

[compiled]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c750cba5dab4e4feaaba0a080d31a4a2c9e81059/research/foundations-rebuild/print/equations-on-copied-words.tex#L510-L584
[sim]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6062695803a371ada4af4569d9c795d32a0cf5bb/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L333-L447
[replay]: ../../computations/support/cp397-shared-pairing-controls.js

[chains]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c750cba5dab4e4feaaba0a080d31a4a2c9e81059/research/intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#L60-L78
[gaussian]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c750cba5dab4e4feaaba0a080d31a4a2c9e81059/research/foundations-rebuild/gaussian-physical-registers.md#L49-L76
[ordered]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c750cba5dab4e4feaaba0a080d31a4a2c9e81059/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L385-L414
