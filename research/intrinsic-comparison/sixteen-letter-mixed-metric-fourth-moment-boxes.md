# Finite mixed-weight boxes from full fourth moments

**Result (outstanding, scoped).** The native paired-witness repair has condition ratio below \(97/100\) on each of three finite boxes with independently varying principal Gram ratios. The largest common-sibling box permits \(0<r\le1/5\), \(0<s\le1/20\), and both sibling ratios as large as their principal ratio. For example all four ratios can be \(1/20\), outside both old directional strips and the previous \(10^{-5}\) mixed patch. The maps, determinant and marked rows are unchanged.

Use the [exceptional forward-led configuration](sixteen-letter-forward-led-finite-near-ties.md#two-strips-in-the-exceptional-case). Write the normalized Gram ratios as \(\pi=(\pi_-,r,1)\) and \(\chi=(1,s,\chi_+)\). Each row lists \(R,S,\alpha_P,\alpha_X\); the asserted region is \(0<r\le R\), \(0<s\le S\), \(0<\pi_-\le\alpha_Pr\), \(0<\chi_+\le\alpha_Xs\).

| \(R\) | \(S\) | \(\alpha_P\) | \(\alpha_X\) |
| ---: | ---: | ---: | ---: |
| \(1/5\) | \(1/20\) | \(1\) | \(1\) |
| \(1/5\) | \(1/10\) | \(1/4\) | \(1\) |
| \(1/3\) | \(1/20\) | \(1/4\) | \(1\) |

## Use all repaired inverse blocks

Let \(H,T\) be the raw second and fourth moments of the original inverse compressed to output modes \(X^-,X^0\) and input modes \(P^+,P^0\), retaining all four blocks. Let \(T'\) be the raw fourth moment of the **whole** repaired inverse at the largest allowed siblings \((\alpha_Pr,\alpha_Xs)\). In each case the normalized second moment is the raw second moment divided by \(d=250\), and the normalized fourth moment is the raw fourth moment divided by \(d^2\). For Gram vectors \(\xi,\nu\), these raw moments are
\[
  H=\sum_{i,j}\xi_i\nu_j h_{ij},\qquad
  T=\sum_{i,k,j,l}\xi_i\xi_k\nu_j\nu_l\,t_{ikjl}.
\]
Use \(\xi=(1,s,0),\nu=(0,r,1)\) for the old compression, and \(\xi'=(1,s,\alpha_Xs),\nu'=(\alpha_Pr,r,1)\) for the repaired full moments. The fourth-moment sum includes the original signed cross terms.

For a positive semidefinite Gram matrix \(G\), \(\operatorname{tr}(G^2)/\operatorname{tr}(G)\le\|G\|\le\sqrt{\operatorname{tr}(G^2)}\) if its trace is nonzero. The original full inverse squared norm is therefore at least \(T/(dH)\). The repaired full inverse squared norm is at most \(\sqrt{T'}/d\), including at smaller siblings by diagonal contractions. From the [forward envelope](sixteen-letter-exceptional-metric-correlation-bridge.md), the squared ratio of forward norms is bounded by
\[
 f(r,s)=(3029/2500)^2+(187/100)r+(184/100)s+(36/100)rs .
\]
Here the maxima of the two discarded-weight groups are \(r,s\), because the sibling coefficients do not exceed one. It suffices to show
\[
 U(r,s)=f(r,s)^2H(r,s)^2T'(r,s)-(97/100)^4 T(r,s)^2<0.
\]
At the upper corner of the second box, the weaker repaired Hilbert--Schmidt estimate gives \(fHH'/T>1\), where \(H'\) is the fully repaired second moment. This is a failure of that sufficient estimate, not evidence that the repair deteriorates. The fourth-moment correlations remove that loss.

## Exact box certificate

All ten coefficients of \(U\) of total degree below four are negative. Subtract them to leave \(V\). The substitutions \((r,s)=(Rt,Stu)\) and \((Rtu,St)\) for \(0\le t,u\le1\) cover the normalized rectangle. In each substitution \(V\) is divisible by \(t^4\) as a polynomial, with quotient of bidegree at most \((8,6)\). Use the full \(u\) interval in the first triangle and eight equal closed subintervals in the second. After rescaling each subinterval to \([0,1]\), a monomial coefficient \(c_{jk}\) contributes to Bernstein coefficient \((i,\ell)\) by
\[
  c_{jk}\frac{\binom{i}{j}}{\binom{8}{j}}
         \frac{\binom{\ell}{k}}{\binom{6}{k}}
\]
for \(j\le i,k\le\ell\). All 1,701 coefficients across the three boxes are strictly negative by the exact certificate. The Bernstein basis is nonnegative and sums to one. The sign conclusion is uniform on each whole box; the axes used in polynomial checks are not degenerate metrics in the theorem.

These bounds are for the fixed, originally marked comparison only. They are neither an optimal region nor a comparison for all independent weights.

## Replay

Run the [checker](sixteen-letter-mixed-metric-fourth-moment-boxes.js) with the six immutable inputs in the order given below. It evaluates exact inverse moments in both orientations, the low-degree and Bernstein signs, and the hostile Hilbert--Schmidt control:

1. [`sixteen-letter-eight-donor-actual-root-conditioning.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-actual-root-conditioning.js)
2. [`sixteen-letter-eight-donor-complementary-transpose.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-complementary-transpose.js)
3. [`sixteen-letter-eight-donor-integral-isomorphism.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-integral-isomorphism.js)
4. [`sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js)
5. [`sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js)
6. [`sixteen-letter-eight-donor-complementary-transpose.json`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-complementary-transpose.json)
