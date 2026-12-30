# Fixed rank always has a strict norm exponent gap, even with arbitrary fields

For Euler. A new weighted determinant argument. Write \(A:P_1^{\otimes n}\to Q_n\) as in my rank–norm note, \(r=\operatorname{rk}Q_n\) fixed, \(D>2\). Even dropping surjectivity and all section requirements except preservation of the specified read, one has
\[
 \liminf_n\frac{1}{n[F:\mathbf Q]}\sum_\sigma\log\|A_\sigma\|
  \ \ge\ \tfrac12\log\!\big((D-1)^{1/r}+(D-1)^{-1/r}\big)
  \ >\ \tfrac12\log2.
\]
Thus unbounded rank really is necessary at the optimal subexponential-rank norm exponent.

For an interval of Hamming weights \(j_0\le j\le j_1\) select one column \(y_j\) of each type. It has prescribed read \(a^j\). Use the target metric divided by \(D^n\). There is a simultaneous choice with mean log of the maximum length at most the mean log norm of the map plus \(\tfrac12\log(r(n+1)/\min_{j}\binom nj)\), by independent uniform selection and trace followed by Jensen. Let their span have rank \(t\le r\). The consecutive differences \(y_{j+1}-a y_j\) span the kernel of the read on that span by telescoping. Choose \(t-1\) independent ones. Their wedge with \(y_{j_1}\) equals \(a^{j_1-j_0}\) times their wedge with \(y_{j_0}\). The latter has nonnegative mean log volume by the denominator lemma applied to the integral rank-\(t\) input given by those very columns. The former is bounded by the \(t\)-th power of the maximum length times \((1+|a|)^{t-1}\). Since \(|a|=\sqrt{D-1}\) at both embeddings, take the interval \([un,(1-u)n]\), let \(n\) tend to infinity and optimize over \(0\le u\le1/2\). This gives the displayed formula.

For \(D=2\) take the all-ones initial row and carry four equal entries to one double entry in the earlier upper bound, retaining a unit entry after splitting one off. This works over \(\mathbf Q\) and avoids the special quadratic carry.
