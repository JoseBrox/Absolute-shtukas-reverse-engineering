# Arbitrarily many dependent integral columns: one basis polynomial bounds the full degree

For Euler. The preceding test admits arbitrary ranks and dependencies. Take integral maps \(X_j:\mathbf Z^{d_j}\to L\) with reductions in a common \(d\)-space \(W\) at a prime. Take positive matrices \(C_j\) with \(\sum X_j C_j X_j^*\le I\) in orthonormal target coordinates. Let \(\mathcal B\) consist of all subsets of the maps whose concatenation is a basis of \(W\) after reduction, so \(\sum_{j\in B}d_j=d\). For any primitive unit embedding of \(P\otimes L\), *all fields, all auxiliary ranks* \(s=\operatorname{rk}P\),
\[
             \frac{f(P)}s\ge
             \frac1{2d}\log\!\left(\sum_{B\in\mathcal B}
                                    \prod_{j\in B}\det C_j\right).
\]
Choose the same \(ds\) coordinate rows detecting \(P\otimes W\) after reduction. Write \(B_j\) for the corresponding restrictions along \(X_j\). Then use the following real block determinant inequality with \(Y_j=B_j(C_j^{1/2}\otimes G^{-1/2})\), \(G\) the auxiliary Gram:
\[
 \det(\sum_j Y_jY_j^*)^{1/s}\ \ge\
        \sum_{\sum_{j\in A}d_j=d}|\det [Y_j]_{j\in A}|^{2/s}.
\]
Proof by deletion and contraction of an entire block. For \(C>0\) and a block of \(d_j s\) columns, the determinant of \(C+tYY^*\) divided by \(\det C\) is \(\prod(1+t\lambda_i)\). Its \(1/s\)-power is at least \(1+t^{d_j}(\prod\lambda_i)^{1/s}\) by geometric mean. The leading term is the Gram determinant of that block times the determinant of the compression of \(C\) to its orthogonal complement. Pass to singular \(C\) by continuity and iterate. No independence of the directions is used. Over the infinite places the integral square determinants from all \(B\) are simultaneously nonzero; Jensen for log-sum-exp and the product formula give the bound. There are also exact additional index terms for nonprimitive tests. This retains the vector in every shared column.
