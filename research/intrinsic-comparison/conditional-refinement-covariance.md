# Covariance bounds under conditional refinement

**Independent downstream consequence.** Use only the all-powers product metric, nested squared entropy differences, finite-law dependence, (5), (6), and the already established finite-alphabet extraction estimate of [AP-006.1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d76ef3192c25dd83bd8bad417481da89f4ee51aa/research/intrinsic-comparison/information-and-the-quarter-pairing.md). No convolution, jointly distributed scores, or integral structure is needed. All quantities below refer to actual refinements of the named readings.

## Two refinements

For finite variables X,A,Y,B on the same probability space, write X⁺=(X,A), Y⁺=(Y,B). Then
\[
 |c(X^+,Y^+)-c(X,Y^+)-c(X^+,Y)+c(X,Y)|
 \le \sqrt{ I(A;Y,B\mid X)\, I(B;X,A\mid Y)}.
\]
Use n independent copies. A' is a deterministic function of A^n of entropy nH(A|X,Y,B)+o(n), asymptotically uniform and independent (in total variation) of the entire conditioning triple. Similarly B' is a deterministic function of B^n with entropy nH(B|X,Y,A)+o(n), asymptotically independent of its conditioning triple. These two choices do not have to be statistically independent as random functions in the existence argument. Crucially, after choosing them, A' is asymptotically private from (X^n,Y^n,B') by pushforward; B' is asymptotically private from (X^n,Y^n). Combining the two estimates shows that the joint law of (X^n,Y^n,A',B') is o(1) from the product of the original (X^n,Y^n) law and two independent uniforms. This assertion also covers a zero rate by taking the extracted reading constant.

Put X'=(X^n,A'), Y'=(Y^n,B'). Because all log alphabets are O(n), replacing a finite joint pair law by any o(1)-close one changes its pairing by o(n), by common coupling, error-indicator conditional entropy estimates, and (5). Thus c(X',Y')=nc(X,Y)+o(n), c(X', (Y^+)^n)=nc(X,Y^+)+o(n), and c((X^+)^n,Y')=nc(X^+,Y)+o(n). The last two assertions use each original one-sided extraction estimate, not the weaker joint privacy of the extracted outputs alone. Exact nesting gives
\[
\begin{aligned}
 d((X^+)^n,X')^2
 &= nH(X,A)-[nH(X)+nH(A\mid X,Y,B)+o(n)] \\
 &= nI(A;Y,B\mid X)+o(n),\\
 d((Y^+)^n,Y')^2&=nI(B;X,A\mid Y)+o(n).
\end{aligned}
\]
Apply four-point (6) to these two pairs, divide by n, and pass to the limit. No independence of underlying carriers or output coordinates is assumed beyond the independent powers and the replacement comparisons.

## One refinement and the sharp constant

Taking X constant in the two-refinement form and relabeling its added variable gives
\[
  |c(X,(Y,Z))-c(X,Y)|\le \sqrt{I(X;Y,Z)I(X;Z\mid Y)}.
\]
Equivalently run privacy on X versus (Y,Z) and Z versus (X,Y) directly. For a Markov chain X–Z–Y, (4) specializes it to
\[
 |c(X,Z)-c(X,Y)|\le
 \sqrt{I(X;Z)\,[I(X;Z)-I(X;Y)]}.
\]
Actual convolution supplies the nonnegative sign under the cited additional hypothesis; this proof establishes the absolute bound without it.

If either conditional information in the two-refinement theorem vanishes, the mixed difference is exactly zero. In the one-refinement case this includes ordinary conditional independence X ⟂ Z | Y and no extra identifications. The constant 1 is sharp under these abstract hypotheses: take any finite X,Y, allowed correlated, and a nonconstant S independent of the pair, with A=B=S. The two mixed cases pair to c(X,Y) by independence and the product rule, while c((X,S),(Y,S))=c(X,Y)+H(S); each conditional information is H(S). The Markov one-refinement version also attains its constant for Z=X and Y independent of X, with H(X)>0. These examples do not assert sharpness as conditional information tends to zero with a fixed nonzero baseline mutual information or general equality classification.

## Original quarter, unchanged target

For the actual quarter U and literal bits i,k, the same-object nested pairing c(U,(i,k))=s while c(U,i)=m, and I(U;k|i)=h/2. Hence m≥s−sqrt(sh/2). This is a separate necessary constraint; it is weaker on this quarter than the copying lower bound, so it does not further lower the allowed upper endpoint or imply closure. Numerically the modulus lower endpoint is approximately .12087109, versus .12203903 for one copying step and .21576155 for the upper endpoint (nats).

For an exact finite refinement of the numerical interval, after the first copy of the bit conditional on U, the two bits are fair with sign correlation 1/3. Conditionally copying a fair bit of a fair binary symmetric pair through the other squares its sign correlation: if the common bit has sign S, the conditionally independent output signs both have conditional expectation rho S, so the new product expectation is rho². At the second copy the error probability is therefore 4/9, and the exact lower endpoint improves by (h−H_bin(4/9))/8. In fact (2), iterated with nonnegative remainder, yields the convergent exact interval
\[
 \frac{s-h/2}{2}
 +\sum_{j\ge1}2^{-j-1}\Big[h-H_{\rm bin}\Big(\frac{1-3^{-2^{j-1}}}{2}\Big)\Big]
 \ \le m\le s-h/2.
\]
The lower endpoint is approximately .12281699. Positivity, convergence, and the strict improvement over the first copying step do not rely on decimals. Neither the modulus nor these refined endpoints supply a common integral system, conditional covariance for signed cuts, or the value of m.


The [exact rational replay](../../computations/quarter-information-interval.js) encloses the conditional-copy lower endpoint in $[0.122816994208,0.122816994209]$ and the upper endpoint in $[0.215761554338,0.215761554339]$.
