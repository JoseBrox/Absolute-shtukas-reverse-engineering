# A necessary opposite supply for one irreversible output

The positive [shared-output example][example] merges two product solution channels into one genuine output row. At the sufficient supply \(2\) it has geometric first variation \(3/8\). On that **same** literal ordered array, supply below \(3/2\) cannot attain the first variation. This is a true lower threshold on supply in the stated format, not a proof of attainment at \(3/2\).

Keep the exact two input systems, the two literal product pivot tags, signed \(C\), stationary competitor \(W\), and every lower word/mark from the example. Write the nonnegative losses of its two scalar product constraints as
\[
 L_a=\Delta_a+\Delta_d,\qquad L_e=\Delta_e+\Delta_d,\qquad
 M=\min(L_a,L_e).
\]
Here the active first-register taps \(a,e\) are independent in their actual common frame, and the second-register tap \(d\) is disjoint. In the geometric test their zero masses are \(1/2\). Thus each product loss has zero mass \(1/4\), and \(M\) has zero mass \(3/8\). Put
\[
 \Psi(z)=\mathbb E(z-M)_+,\qquad
 \psi_{\rm row}(x)=\tfrac12\big[\mathbb E(x-L_a)_+
                                  +\mathbb E(x-L_e)_+\big].
\]
The factor \(1/2\) is the original lower-row normalization: there are two actual product pivot resources for each lower slot and one output row above. It is not a reduction in the original number of words.

## 1. Tilt literal pivot inputs before merging the output

Let \(P_\rho(z)\) be the actual normalized gain over the empty matching of the unaltered signed ordered array at supply \(\rho\) and pair reward \(z\). Raise the scores of the two stationary **product pivot tags** of \(F\) by \(x\ge0\), in the unpaired terms only. This can only increase the array's value. In the [ordered upper construction][ordered], compensate by decreasing exactly their opposite input shifts by \(x\). The original signed \(-CY\), actual lower match, tags and wire conversions are unchanged. This is the same pivot-tilt mechanism as [AP34n][sim] but applied before the irreversible row map.

In the actual solution coordinates \(u=y_1+2y_2,\ v=y_2\), the two true generated row cuts are clipped at their own stationary pivots. Their losses become \(\max(L_a,x),\max(L_e,x)\). The output \(C\) is the same signed \(u-v\), so its image is the join of the two clipped branches. Its loss is exactly
\[
             \min(\max(L_a,x),\max(L_e,x))=\max(M,x).
\]
The lower normalized price changes by \(\psi_{\rm row}(x)\). The shifted upper comparison against \(W[-z]\) therefore yields, for \(0\le x\le z\),
\[
 \begin{split}
 P_\rho(z)
   &\le \mathbb E(z-\max(M,x))_++\rho\psi_{\rm row}(x)\\
   &= \Psi(z)+\rho\psi_{\rm row}(x)-\Psi(x).                \tag{1}
 \end{split}
\]
The equality here is just the identity for positive parts. The inequality is the actual one-array upper proof, not an expectation over chosen fresh lower rows. The same operations give the formula on any fixed finite-place price law of this system; the numerical Gaussian masses are a geometric assertion only.

## 2. Necessity and what the test does not buy

At zero \(\Psi'(0+)=3/8\) and \(\psi_{\rm row}'(0+)=1/4\). Taking \(x=z\) in (1) gives upper first-order rate \(\rho/4\), and taking \(x=0\) gives the other bound \(3/8\). Therefore \(\rho\ge3/2\) is necessary. For **every** fixed \(z>0\), if \(\rho<3/2\) choose a sufficiently small positive \(x\le z\) to make \(\rho\psi_{\rm row}(x)-\Psi(x)<0\); thus the full reference gain \(\Psi(z)\) itself has a strict gap at every positive reward at those supplies.

For the specified centered identical first-register laws, the common cutoff (1) does not prove a stronger threshold. If \(F\) is the law of either \(\Delta_a,\Delta_e\), its nonnegative-argument cdf has \(F(s)\ge1/2\); the cdf of their minimum is \(2F(s)-F(s)^2\le(3/2)F(s)\). Convolving with the disjoint \(\Delta_d\) and integrating the cdfs shows \(\Psi(x)\le(3/2)\psi_{\rm row}(x)\). The two separate small pivot tilts do not improve the first-order threshold either: the events “only \(a\),” “only \(e\),” and “both” among the two zero-loss product rows each have mass \(1/8\). Putting \(s_i=x_i/z\in[0,1]\) gives upper first-order expression
\[
             \frac38+\frac{(\rho-1)(s_a+s_e)-\min(s_a,s_e)}8 .
\]
Its minimum is \(\min(3/8,\rho/4)\). These statements concern these legitimate tilts, not all upper estimates.

A finite hostile word control explains why separate bit supplies are insufficient: upper two-letter records \(a,e\) of \((0,0),(1,1)\) and lower records \((0,1),(1,0)\) have the same two bit marginals. No one permutation of the literal positions matches the two joint words. The actual retained name permutes the full letters, not the two bits independently.

An abstract assignment of the tied event between the two row types would demand \(3/16\) of each, which exactly balances the abstract masses at \(\rho=3/2\). It does not show how to read the lower row type in the actual array: the cloud does not already contain the needed lower row-family choice, and splitting the unpaired \(F\) into virtual free words would change the resource. The known supply theorem attains the full gain at \(\rho\ge2\). By its literal cloud blocking, for \(0\le\rho\le2\) a fraction \(\rho/2\) of upper slots can use the supply-2 construction and the remaining slots can stay at the empty matching. Choose rational blocks and pass to the ordered power limit. This gives the rigorous lower bound \(P_\rho(z)\ge (\rho/2)\Psi(z)\), with no freestanding lower row splitting. Thus the verified necessary/sufficient bracket for the actual shared-output construction is \([3/2,2]\), with the original literal tags and real matrix unchanged. The attainability and any sharpened upper bound inside that interval remain open.

An [exact replay][replay] checks the sign atom counts, the finite tilt optimization on rational grids, and the two-letter joint obstruction. These are arithmetic checks of the proof inputs, not a Lean formalization.

[replay]: ../../computations/support/cp397-irreversible-supply.js
[example]: cp397-shared-pairing-controls.md#4-a-genuinely-irreversible-two-to-one-output-that-still-has-positive-gain
[ordered]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c750cba5dab4e4feaaba0a080d31a4e2c9e81059/research/foundations-rebuild/print/how-many-opposite-words-are-needed.tex#L427-L494
[sim]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6062695803a371ada4af4569d9c795d32a0cf5bb/research/foundations-rebuild/print/simultaneous-pairings-on-product-columns.tex#L648-L665
