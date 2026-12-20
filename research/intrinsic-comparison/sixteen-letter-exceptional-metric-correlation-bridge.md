# Dual-Gram correlations bridge the exceptional metric gap

**Result (outstanding, scoped).** The two directional strips in the exceptional forward-led case now have continuous finite coverage through \(r=1/2\). The repaired-to-original condition ratio is less than \(7/8\) on their inner range \(0<r\le1/64\), and less than \(199/200\) for \(0<r\le1/4\). A new mixed patch has ratio less than \(97/100\) when the two independent principal suppressions \(r,s\) lie in \(0<r,s\le10^{-5}\), even when \(r=s\). These are estimates for the actual fixed native map, not all independent weights.

Use the [exceptional forward-led configuration](sixteen-letter-forward-led-finite-near-ties.md#two-strips-in-the-exceptional-case), retained source \((-,0)\) and target \((0,+)\). As there write \(\pi_i=P_i/P_+\) and \(\chi_j=X_-/X_j\) for the **Gram** weight ratios. The directional cases are
\[
\begin{array}{ll}
P:&\pi_0=r,\quad\pi_-\le r/100,\quad\chi_0,\chi_+\le r/10^4,\\
X:&\chi_0=r,\quad\chi_+\le r/100,\quad\pi_-,\pi_0\le r/10^4.
\end{array}
\]
The mixed patch instead takes \(r=\pi_0,\ s=\chi_0\) independently, with \(\pi_-\le r/100,\ \chi_+\le s/100\). It covers, for example, \(r=s=10^{-5}\), which neither prior directional strip nor the tiny central cap covers.

## Directional bridge using moments of a whole star

For a compressed inverse matrix \(M\), the actual weighted dual-Gram receipts give \(H=\operatorname{tr}(M^*M)\) and \(T=\operatorname{tr}((M^*M)^2)\). The old squared operator norm is at least \(T/H\) and the repaired squared operator norm is at most \(\sqrt{T_1}\) on the same star. For the \(P\) strip take \(X^-\to(P^+,P^0)\); for \(X\) take the same-range adjoint star \((X^-,X^0)\to P^+\). One must retain their cross-block trace products, not estimate both legs independently.

At positive \(r\), the squared-ratio bound for the repaired star against the old full operator is \(c_P=5019/10000\) or \(c_X=5108/10000\): each coefficient of \(c^2 T^2-H^2T_1\) is strictly positive in the actual rational moments. All source and adjoint moment tables agree, with common raw denominator 250. Normalize the inverse weight of \(X^-\to P^+\) to one. The omitted extensions add squared norm at most their weighted Hilbert–Schmidt totals. For \(r\le1/N\) the terms of degrees one and two are bounded by \(E r\); the replay compares \(\delta T\) against \(ErH\) coefficientwise. The allowable \(\delta\) is \(2/10000\) in the \(P\) cases, \(4/10000\) for \(X,N=64\), and \(7/10000\) for \(X,N=4\). This uses the upper normalizations on the sibling weights. Orthogonal source and target decompositions allow the squared block norm upper bounds to be added with the full star taken as one block.

The published forward bounds in this configuration give the squared forward ratio below
\[
 (3029/2500)^2+1.87\,\epsilon_P+1.84\,\epsilon_X+0.36\,\epsilon_P\epsilon_X .
\]
Evaluating with the appropriate directional caps \(1/N\) and \(1/(10^4N)\) proves the stated inner \(7/8\) and intermediate \(199/200\) bounds. The old outer strips start at \(3\cdot10^{-34}\) and end at \(1/2\), so there is no remaining directional gap. The coefficient checks at \(r=0\) are polynomial checks only; every claimed metric stays positive.

## Mixed patch using the three-block inverse hook

Keep inverse rows \((X^-,X^0)\), columns \((P^+,P^0)\), and omit the single \(D=X^0\to P^0\) corner. This is the hook used to compute old \(H,T\) and repaired \(T_1\) from the four-block trace products with every term touching \(D\) removed. For \(r,s>0\), its exact old lower bound is \(L=T/H\). The repaired hook squared norm is below \(0.61L\). To check this with positive coefficients, in \(H^2T_1\) replace \(r^3s\) and \(rs^3\) by their upper forms from \(2rs\le(13/2)r^2+(2/13)s^2\), multiplied respectively by \(r^2\) and \(s^2\). The resulting polynomial is strictly dominated by \(0.61^2T^2\) on its nonzero terms.

For \(u=10^{-5}\) the old and repaired squared Hilbert–Schmidt bounds on \(D\) are below \(0.011^2L\) and \(0.008^2L\). The exact coefficient test uses \(rs\le u(r+s)/2,\ r^2s\le ur^2,\ rs^2\le us^2\). The other omitted slabs together cost less than \(0.0003L\) in squared norm, using the same cubic replacements and the preceding quadratic inequality. Thus the original full norm is at least \((1-0.011)\sqrt L\); the repaired two-by-two compression has norm below \((0.782+0.008)\sqrt L\), before adding the other slabs in squared norm. The resulting inverse squared ratio is below \(624400/978121\). Multiplying by the preceding forward bound at \((u,u)\) gives the asserted \(97/100\) condition ratio. No extension to larger mixed ratios is implied.

## Reproduce the exact comparison

Run `node sixteen-letter-exceptional-metric-correlation-bridge.js` with these six [pinned source files](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison), in order:

1. [`sixteen-letter-eight-donor-actual-root-conditioning.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-actual-root-conditioning.js)
2. [`sixteen-letter-eight-donor-complementary-transpose.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-complementary-transpose.js)
3. [`sixteen-letter-eight-donor-integral-isomorphism.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-integral-isomorphism.js)
4. [`sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js)
5. [`sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js)
6. [`sixteen-letter-eight-donor-complementary-transpose.json`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-complementary-transpose.json)

The [checker](sixteen-letter-exceptional-metric-correlation-bridge.js) verifies every input blob before computing the two exact moment orientations, directional and mixed inequalities, and forward spill constants.
