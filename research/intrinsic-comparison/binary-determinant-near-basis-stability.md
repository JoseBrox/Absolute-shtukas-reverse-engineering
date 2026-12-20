# The binary determinant bound near a basis

A consequence of the [binary determinant inequality](direct-prime-determinant.md), independently checked. Near a feasible basis, a single-exchange entropy problem gives the entire first-order term, with a sharp quadratic bound on the remainder. This is a bound on the determinant budget, not a converse about actual prime losses or a result about the ordered construction.

Let \(B\) have full row rank \(r\); fix a nonsingular \(r\)-column submatrix \(B_{I_0}\) and write \(D_0=|\det B_{I_0}|\), \(C=B_{I_0}^{-1}B_{I_0^c}\), \(q=\operatorname{rank}C\). Let \(a\) be any feasible basis marginal (in AP‑002.2, any prescribed subgradient), with outside total
\[
 t=\sum_{j\notin I_0}a_j=\sum_{i\in I_0}(1-a_i).
\]
For \(t>0\) define unit-mass deficit and insertion marginals \(\delta_i=(1-a_i)/t\), \(\alpha_j=a_j/t\). A single exchange \(I_0-i+j\) is feasible iff \(C_{ij}\ne0\); its determinant ratio is \(|C_{ij}|\). Define
\[
 G_*(\delta,\alpha)=\max_F\left\{\operatorname{Ent}(F)+\sum_{ij}F_{ij}\log|C_{ij}|^2\right\},
\]
over nonnegative flows of unit mass with row/column marginals \(\delta,\alpha\), supported on \(C_{ij}\ne0\). Write \(h_2(t)=-t\log t-(1-t)\log(1-t)\), with \(0\log0=0\).

**Sharp result.** If \(0<t\le1\), then \(q\ge1\) and
\[
 h_2(t)+t G_* \ \le\ 2(\mathcal K_B(a)-\log D_0)\
 \le\ q h_2(t/q)-t\log q+t G_* .
\tag{*}
\]
If \(t=0\), \(\mathcal K_B(a)=\log D_0\). The upper bound also holds for \(1<t\le q\), without the lower bound. Thus for small \(t\), the entire first-order expression \(h_2(t)+tG_*\) has a nonnegative remainder bounded by
\[
 qh_2(t/q)-t\log q-h_2(t)
 =\tfrac12(1-1/q)t^2+O(t^3).
\]
This remainder has the dimension-free upper bound \(t+(1-t)\log(1-t)\). There is **no numerical condition on \(B\)** for this remainder; controlling \(G_*\) itself is essential if coefficients vary. In particular at fixed \(B\) the leading correction to \(\mathcal K_B(a)\) is \(\frac12 t\log(1/t)\), uniformly over feasible directions. In the doubled budget the coefficient of \(t\) is \(1+G_*\).

## Proof of feasibility and lower bound

For each other basis \(I\) its exchange from \(I_0\) deletes \(D=I_0\setminus I\) and inserts \(J=I\setminus I_0\), with determinant ratio \(|\det C_{D,J}|\). This follows by left multiplying by \(B_{I_0}^{-1}\), expanding the unchanged unit columns and using absolute values. A nonzero exchange minor has a term with all entries nonzero in its permutation determinant. Choose such a matching of \(D\) to \(J\). Starting from any law on bases with marginal \(a\), accumulate the expected incidence of these matchings; each deletion and insertion is counted once, so after dividing by \(t\) it gives a feasible flow. Conversely, for any such flow \(F\), the law having base mass \(1-t\) and mass \(t F_{ij}\) on each single exchange has exactly marginal \(a\) when \(t\le1\). Its entropy is \(h_2(t)+t\operatorname{Ent}(F)\) and its doubled log determinant relative to base is \(t\sum F_{ij}\log|C_{ij}|^2\). This proves the lower bound by AP‑002.2's exact determinant variational formula. If \(t=0\) the sole basis law is concentrated on \(I_0\). If \(t>0\), also \(t\le q\) since any nonzero exchange minor uses at most \(q\) exchanged columns.

## Trace-normalized dual certificate and sharp upper bound

Finite Gibbs duality, including boundary marginal laws, gives
\[
 G_*=\inf_{x_i,y_j>0}\left[
 \log\sum_{ij}|C_{ij}|^2x_i y_j-\sum_i\delta_i\log x_i-\sum_j\alpha_j\log y_j
 \right].
\]
This follows from the same compact-simplex concave dual argument of AP‑002.2. The trace factor \(\sum |C_{ij}|^2x_i y_j\) is positive and can be normalized to 1 by scaling all \(x_i\); because \(\sum\delta_i=1\), the objective is unchanged. No finite optimal dual weights are asserted at boundary marginals.

In the original determinant infimum choose \(d_i=1/x_i\) for \(i\in I_0\), \(d_j=\rho y_j\) outside; \(\rho>0\). Put \(M=\operatorname{diag}(\sqrt{x})C\operatorname{diag}(\sqrt y)\). Factoring out \(B_{I_0}\) and the original basis diagonal gives the upper bound
\[
 2(\mathcal K_B(a)-\log D_0)
 \le\log\det(I_r+\rho MM^t)-t\log\rho
     -t\Big(\sum_i\delta_i\log x_i+\sum_j\alpha_j\log y_j\Big).
\]
Here \(\operatorname{tr}(MM^t)=1\) by normalization and \(MM^t\) has exactly \(q\) positive eigenvalues. Jensen gives \(\log\det(I+\rho MM^t)\le q\log(1+\rho/q)\). Taking the independent infima over normalized \(x,y\) and \(\rho\) gives \(tG_*+qh_2(t/q)-t\log q\) (optimum \(\rho=t/(1-t/q)\) for \(t<q\), extended by a limit at \(t=q\)). Directly using \(\log\det(I+\rho MM^t)\le\rho\) with \(\rho=t\) gives the dimension-free upper expression \(tG_*+t(1-\log t)\). Both bounds also cover arbitrary zero support rows/columns by the exact dual, rather than mistakenly assuming all marginal components are interior.

## Sharp controls and coefficient caveat

For \(B=[I_q,I_q]\), take \(I_0\) to be the original copy and uniform outside masses \(t/q\). The feasible exchange flow is uniform on the \(q\) diagonal alternatives and \(G_*=\log q\). Independent per-direction swap bits achieve the maximum basis-law entropy \(q h_2(t/q)\), by subadditivity with equality for the product. All minors of bases are unimodular. Hence the upper bound in (*) is exactly achieved for every \(0\le t\le1\) and every \(q\), and its second-order gap from the single-exchange expression is sharp. For \(q=2\), the gap on the doubled charge is \(2h_2(t/2)-h_2(t)-t\log2=t^2/4+O(t^3)\); the actual charge gap has half that leading coefficient. In particular a universal \(o(t^2)\) claim for that first-order expression would be false. For \(q=1\) both bounds coincide exactly.

For an explicit numerical control solely from outside masses, \(\operatorname{Ent}(F)\le\operatorname{Ent}(\delta)+\operatorname{Ent}(\alpha)\) and
\[
 t\sum_{ij}F_{ij}\log|C_{ij}|
  \le \sum_{j\notin I_0} a_j\log\|C_{:j}\|_2 .
\]
There is the analogous row-deficit bound using \(\sum_i(1-a_i)\log\|C_{i:}\|_2\); take the better. Omit a zero row or column with its necessarily zero mass. A still simpler bound is \(t\log L\) for \(L\ge\max_{ij}|C_{ij}|\), coupled with entropy at most \(\log(r(k-r))\) for a matrix with \(k\) total columns. Raw multi-exchange minors also obey \(\log(D_I/D_0)\le\sum_{j\in I\setminus I_0}\log\|C_{:j}\|_2\) by Hadamard on the normalized submatrix, so no accumulated \(r\)-factor is necessary. For an integer matrix, all nonzero single-exchange ratios are at least \(1/D_0\), whence the elementary lower bound \(\mathcal K_B(a)\ge(1-t)\log D_0+\frac12h_2(t)\).

Without weighted normalized column/entry control there is no uniform modulus tending to zero even with a unimodular base and only two columns: \(B=(1,M)\) with marginal \((1-t,t)\) forces the two-outcome law and gives \(\mathcal K_B(a)=t\log M+\frac12h_2(t)\) exactly. Taking \(M=\lceil e^{1/t}\rceil\) leaves a positive limiting charge. This concerns the **determinant upper budget**, not a lower bound for actual AP‑002.2 prime losses. In the actual AP application the binary loss sum is bounded by the displayed budget for each prescribed near-basis subgradient, and no ordered step conclusion is used.
