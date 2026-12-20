# Copy growth and the comparison with zero height

**Exact scoped consequence of AP-006.5; not an obstruction to the released existence theorem.** The proposed comparison here must retain the actual copied graph rows below, use a single positive covariance on their common ambient in each stage, and match the released zero heights in their probability units after division by the declared internal scale \(L\). Rank-linear centering and switching between \(h,f\) or \(\deg=-f\) do not affect the decisive four-term gap. Sources: [AP-006.5 metric degree, especially (12)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3fa912c96eaa1bea89401d38374423dc90a2bb26/research/intrinsic-comparison/metric-degree-and-the-ordered-comparison.md#5-empty-rows-and-change-of-metric), [released internal data and graph axioms](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26720-L26744), and [zero tests and local excess just before the maximal height](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26398-L26445).

## Actual copied graphs with bounded entries and positive rank fraction

For \(k\ge0\), take \(r=2^k\) whole bare-unit copies in each of two blocks and the literal tensor matrix
\[
 A_k=\begin{pmatrix}1&1\\1&-1\end{pmatrix}^{\otimes k},\qquad
 A_k^*A_k=2^k I_r .
\]
This is an actual scalar integer matrix in the physical copy basis, with the rows indexed by the words of the copied two-point index. It does not need a tensor functor on arbitrary marked subquotients. Set \(S_\pm=\{(x,\pm A_kx)\}\) on \(M^{2r}\). Each graph basis \(C_\pm=(I,\ \pm A_k)^t\) is the first block of a literal lower unimodular shear; the graphs are primitive, have generic rank fraction \(1/2\), and have zero generic meet and full sum. When \(k=k_j\) varies the copies are still whole copies of the unit: the bare-register parameter \(m=O(L)\) is a different parameter and the unit is the zeroth tensor power. **Admission is an additional hypothesis here.** The actual [released graph-construction proof, lines 31178–31186](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L31178-L31186), invokes fixed copy counts and a dimension factor whose logarithm is \(o(L_0)\). The broader formulation about internal finite data is not itself a proof that this exponential-copy family is realized. If a proposed further comparison admits these actual varying copied graphs with the released max-entry height bound, both coefficient bounds are \(b(\pm A_k)=0\), since every entry has absolute value one. Their source heights must then both be zero (and so are the zero/full tests), rather than merely small on a vanishing-rank component.

The source dimension condition has a sharp role on this test: for the actual lower graph shear (and its inverse) the operator norm is \((\sqrt{2^k+4}+2^{k/2})/2\), by orthogonally reducing its block \(A_k\) to \(2^{k/2}I\). Its logarithm is \((k/2)\log2+O(1)\). Hence the max-entry-to-operator estimate in the cited proof cannot supply a negligible remainder if \(k/L\) stays positive. The obstruction below locates this correspondence condition and is not a counterexample to the published construction on its established range.
## Four-term inequality for every common covariance

Let \(P=G^{-1}\) and \(C=(C_+\ C_-)=\left(\begin{smallmatrix}I&I\\A_k&-A_k\end{smallmatrix}\right)\), an invertible rational scalar matrix on the \(2r\) rows. By the exact primitive induced metric, the two log covolumes are \(L(C_\pm^*PC_\pm)\); the full log covolume is \(L(P)\) and the empty one zero. For any positive \(G\), also over the real reduced group algebra, the trace Schur formula and monotonicity on the Schur complement give
\[
\begin{aligned}
 f(S_+;G)+f(S_-;G)-f(0;G)-f(M^{2r};G)
 &\ge L(C^*PC)-L(P)\\
 &=L(C^*C)=\log|\det C|\\
 &=r(1+k/2)\log2 .
\end{aligned}
\]
The trace is unnormalized in the \(2r\) rows. The last equality uses \(\det C=\det(-2A_k)\) and \(A_k^*A_k=2^kI\). Replacing \(f\) by \(h=f+L(G)\) does not change the gap (two terms on each side), and changing the common function by any rank-linear term cancels because the four ranks are \(r,r,0,2r\). The metric can vary arbitrarily with stage, as long as it is shared by the four marks.

Dividing by total rank \(2r\) and internal scale \(L\) gives the necessary lower bound
\[
         \frac{(1/2+k/4)\log 2}{L}.
\]
Thus a correspondence on these four same-ambient marks sending its normalized values to the four zero source heights must have \(k=o(L)\). If \(k/L\to\alpha>0\), no common metric or rank-linear centering makes the correspondence exact: the real discrepancy is at least \(\alpha\log2/4\). This differs from the original fixed two-row diagonal obstruction, because the fixed coefficient size is still zero but the tensor copy growth leaves a positive discrepancy after division by \(L\).

For this family, \(k=o(L)\) also suffices to make the individual real receipts negligible under the ordinary unit covariance: each graph has \(f(S_\pm;I)=\tfrac r2\log(1+2^k)\) and zero/full have \(f=0\). A subexponentially perturbed common covariance can also be handled by the scalar squeezing bounds. This suffices only for this finite pattern and normalization test, not for the released specialization, tensor functor, or application.

## Independent arithmetic corroboration (not needed for the real obstruction)

Elementary row/column elimination gives \(C\sim\operatorname{diag}(I_r,2A_k)\). The original two-by-two matrix has Smith \((1,2)\); tensoring its integral unimodular row and column transformations gives \(A_k\) Smith exponents \(j=0,\ldots,k\) at 2 with multiplicity \(\binom{k}{j}\) and all factors units at odd primes. Thus the raw common \(\mathbf Z/2^n\) meet has length
\[
   \sum_{j=0}^k\binom{k}{j}\min(n,j+1),
\]
and its stable generic meet is zero. Its normalized charge per ambient rank and \(L\) equals
\(\frac{\log2}{2L}\,\mathbb E[\min(n,1+J)]\) with \(J\sim\operatorname{Bin}(k,\tfrac12)\). For \(n\log2/L\to H>0\), \(k/L\to\alpha>0\), it tends to \(\tfrac12\min(H,\alpha\log2/2)\), since \(\mathbb E|J-k/2|\le\sqrt{k}/2\). The uncapped charge equals the real lower bound above and vanishes on \(k=o(L)\). This arithmetic clause is only corroboration for the literal ordinary windows; it does not identify those windows with the released specialization.

[Private exact finite check] ultra62-ap006-5-hadamard-copy-growth-independent-check.js verifies the raw two-graph determinants, tensor Smith operations, and exact Schur gap for non-diagonal scalar covariances.
[Exact finite Smith and metric replay](../../computations/metric-height-copy-growth.js).

The [scaled arithmetic construction](elliptic-arithmetic-system-and-moving-primes.md) has zero height on fixed ordinary diagonals; variable copied graphs must still satisfy the separate size and comparison hypotheses discussed here.

The [exact scaled height](exact-scaled-hadamard-height.md) shows that the relaxation over rank-equivalent representatives does not erase the positive copy-growth result outside the released range.
