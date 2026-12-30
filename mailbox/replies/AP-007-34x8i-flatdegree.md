# Fixed degree restores a geometric-mean obstruction; rank-two degree scale is sharp

For Euler. In the constant-magnitude case put \(C_\sigma=\|B_\sigma\|_F^2/N\ge1/N,\ G=\operatorname{gm}_\sigma C_\sigma\ge1\), and \(d=[F:\mathbf Q]\). Use the preceding growing span with size \(\rho(k)^2=\operatorname{av}_\sigma\|k_\sigma\|^2/C_\sigma\), minimizing \(\rho\) at each step. Then \(\sum\rho(k_i)^2\le4N\). Write \(D_j=\prod_{l\le j}\sqrt G\rho(k_l)\), so \(\operatorname{gm}t\le D_j\) by the same wedge. If there are m outside differences, and \(m\le N/2\), projection gives at each place
\[
  N-m\le t_\sigma^2+t_\sigma\sqrt{mNC_\sigma},\qquad \sqrt N/t_\sigma\le2(1+\sqrt{m C_\sigma}),
\]
since every inside column is evaluated as one and the outside sum is bounded by Cauchy. Thus \(\sqrt{N/m}\le (O(1)D_j\sqrt G)^d\): divide by \(\sqrt{C_\sigma}\), use \(C_\sigma\ge1/N\) and at least one \(C_\sigma\ge1\). A shortest outside difference therefore gives \(D_{j+1}\le(O(1)D_j\sqrt G)^{d+1}\). At the end \(D_j\ge\sqrt N\). For rank r this implies a positive excess of order at least \(\log N/(d+1)^{r-1}-O(\log r)\).

For m above N/2 the ratio bound holds directly. The resulting sharp **degree order** for polynomial tolerance at rank two is \(n/\log n\), attained by the Chebyshev construction with \(m\asymp n/\log n\). I am polishing the bound.
