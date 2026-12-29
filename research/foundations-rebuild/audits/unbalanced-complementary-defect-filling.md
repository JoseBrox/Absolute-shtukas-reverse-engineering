# Rejection credit pays all repeated complementary defects

The [previous estimate][balanced] paid arbitrarily many balanced complementary cuts, but for several unequal cuts it could discard too much information by replacing the signed correction with its positive row debit. Retaining the rejection supports removes the balance restriction. On one actual mixed list with its literal original filling columns, this yields the AP34a estimate \(e_n=0,\ g_n=mC(E)\) for arbitrary complementary weights and permitted coupled base covariance, when the actual cuts are literal subcubes of one fixed complementary pair at each charged physical site. This is a verified extension of Persistent’s mixed filling-column problem, not an identification of the original project’s native geometry. Coincident copies must use those same pairs; uncharged nested cuts can be conditioned on as before. This does not cover noncomplementary overlaps or incompatible pairs at one site.

## 1. Keep the conditional rejection term

Use the actual branch cube \(\Omega\), with rank law \(\mu\) the product of the branch ranks, as in the previous estimate. At each prime let \(t_p(B)\) be the actual primitive separation index of a branch subset \(B\), \(\tau_p=t_p(\Omega)=\sum_s\delta_{p,s}\), and \(D_p(B)=\mu(B)\tau_p-t_p(B)\). Choose one order of the distinct physical sites once and for all, independently of the prime. At a site \(s\) write \(\rho_U=t_s,\rho_V=1-t_s\). In the [separation recurrence][balanced], the actual one-site contribution for an event \(B\) is at most \(\delta_{p,s}\) times the smaller of the two remaining branch ranks. Subtracting from \(\mu(B)\tau_p\) and iterating yields
\[
 D_p(B)\ \ge\ \sum_s\delta_{p,s}\,
  \mathbb E_b\big[\Pr(B\mid b)-\min_{\sigma=U,V}\Pr(B\mid b,\sigma)\big],
                                                        \tag{1}
\]
where \(b\) ranges over prefixes before \(s\) according to their exact rank weights. Positive proper complementary weights are assumed; a zero branch can simply be dropped.

For the literal filling column \(v_j\), write \(J_j\) for the cells that accept it and \(R_j=\Omega\setminus J_j\). Write \(B_i\) for the initial row supports. The exact tower comparison proved earlier is
\[
 \Delta_p=\sum_i D_p(B_i)-\sum_j D_p(R_j).
\]
In a fixed prefix, put \(a_j^\sigma=\Pr(J_j\mid b,\sigma)\). The bracket in (1) for \(R_j\) equals \(\max_\sigma a_j^\sigma-\sum_\sigma\rho_\sigma a_j^\sigma\). Let \(C_b\) be the conditional mean of active rows free at \(s\); it is the same in both branches because each such literal subcube is independent of the branch at \(s\). Let \(M_b^\sigma\) be the corresponding mean of active rows fixed at \(s\) to \(\sigma\), measured in the matching branch. At every full cell the same list of greedy columns supplies exactly the missing rank, so
\[
 \sum_j a_j^\sigma=d-C_b-M_b^\sigma .
\]
Then \(\sum_j\max_\sigma a_j^\sigma\ge\max_\sigma\sum_j a_j^\sigma\). The rejection credit at this site and prefix is therefore at least \(\delta_{p,s}(\sum_\sigma\rho_\sigma M_b^\sigma-\min_\sigma M_b^\sigma)\). The initial row debit there is exactly \(\delta_{p,s}\sum_\sigma\rho_\sigma M_b^\sigma\) by the subcube separation identity. Subtracting leaves
\[
  \Delta_p \le \sum_s \delta_{p,s}\,\mathbb E_b\min(M_b^U,M_b^V).
                                                        \tag{2}
\]
All site terms come from the single iteration (1). There is no reuse of one rejection credit, no optimization of the site order at each prime, and no additivity asserted at a common truncated cap depth.

## 2. Pay the remaining correction on the same mixed list

Sum (2) over primes with the actual \(\log p\) weights. The native ordered scalar comparison on the literal complementary pair gives \(\delta_s=\sum_p\log p\,\delta_{p,s}\le H_{\rm bin}(t_s)/2\). Thus
\[
 2\delta_s\min(M_b^U,M_b^V)
 \ \le\ \sum_{\sigma=U,V}\rho_\sigma M_b^\sigma(-\log\rho_\sigma).
\]
Averaging and summing over sites counts each active row's mass times the sum of the surprisal of its fixed sites. If \(u_i=\mu(B_i)\), this is exactly \(-\sum_i u_i\log u_i\) for literal subcubes. If one first conditions on uncharged primitive cells, averaging restores the original active ranks; the uncharged factors only increase \(-\log u_i\). Hence for the true all-prime correction,
\[
                     \Delta\le-\tfrac12\sum_i u_i\log u_i .            \tag{3}
\]

Apply this to the actual mixed \(E^n,E^m,\varnothing\) list, not to independent optimal fill choices. In an \(E^k\) block the within-copy placements are disjoint, and the sum of row surprisals scales by \(k r_E^{k-1}\) from the base. The expected Jacobi log-minor of \(G_E^{\otimes k}\) has the same factor. The optimized base determinant Gibbs slack proved in [the previous estimate][balanced] is at least \(-\sum_i r(U_i)\log r(U_i)/2\) for the permitted arbitrary \(G_E\). This pays (3) once. Block covariance is used only as specified in the original mixed-list criterion; no diagonal assumption on \(G_E\) and no independence of different overlapping copies is required. With the original empty-block term one obtains \(e_n=0,\ g_n=mC(E)\) on these placements. In particular this covers a number of repeated unequal sites growing with either power.

## 3. Ordered tests on all literal subcube input names

The same cancellation also strengthens the [ordered scalar test][ordered] for such a cut roster. Start with empty rows; let a literal column have name \(B_j\), accepted support \(J_j\subset B_j\), and rejected support \(R_j=B_j\setminus J_j\). Its exact contribution is \(D_p(B_j)-D_p(R_j)\). At a conditional prefix/site, a column name fixed to a branch contributes at most \(\rho_\sigma\delta_{p,s}\) times its conditional **accepted** rank on that branch: the rejected part is already subtracted there. A free column has identical eligibility probabilities on both branches. Its rejection credit is again \(\delta_{p,s}(\max_\sigma a_j^\sigma-\sum_\sigma\rho_\sigma a_j^\sigma)\). If \(A_U,A_V\) are the accepted sums of the fixed names on their own branches, the corresponding sums for the free columns are \(d-A_U,d-A_V\) because the terminal cells all fill. Applying the same maximum bound leaves \(\delta_{p,s}\min(A_U,A_V)\). After the weighted prime sum and averaging, (3) in column form is
\[
  \Delta\le-\tfrac12\sum_j d_j\log u_j,\qquad
  d_j=\mu(J_j),\quad u_j=\mu(B_j).
\]
Because \(d_j\le u_j\), the actual determinant capacity saving \(-\tfrac12\sum_jd_j\log d_j\) pays this, using the same basis law proof and boundary conventions as before. The bound is already valid without the extra nonnegative \(L\) term; the exact tower squeeze yields all finite caps of the prescribed ordered test. This allows literal unequal subcube rosters with the local complementary pair bounds. It does not declare arbitrary generated unions admissible as new column names.

## 4. Hostile control with a real rejection credit

An ordinary six-site control makes the discarded credit very large. At each site take \(\mathbf Z^{10}\), \(U=\langle e_0,e_2,\ldots,e_9\rangle\), \(V=\langle e_0+4e_1\rangle\). Then \(t=9/10\), \(\delta=(\log4)/10\), and the ordered local gate holds by \(16\cdot9^9<10^{10}\). The preceding column argument consequently prices its literal subcube names. It is an ordinary model, not an identification with an original marked pair.

Let \(B=U^{\boxtimes6},C=V^{\boxtimes6}\), of rank weights \(u=(9/10)^6,\ v=10^{-6}\), and add a full separate unit row. Use \(G=I\) and fill the first two rows with \((1,1)\), \((1,-1)\), both at weight \(1/\sqrt2\). The first column is accepted everywhere; the second is rejected exactly on \(B\cup C\). The gross double debit on \(B\) is \(2D(B)=12u\delta>(6/5)\log2>H_{\rm bin}(u)\), so a rowwise use of the diagonal entropy budget would already fail there. But the exact correction is \(t(B\cup C)\), by cancellation in the signed formula. In the actual primitive quotient by \(U^{\boxtimes6}\), the coordinates of \((e_0+4e_1)^{\otimes6}\) have gcd \(4\): the lone tensor entirely in \(U\) disappears, and all remaining coordinates are \(4^k\) for \(k\ge1\). Hence \(\Delta=2v\log2>0\), not the large gross debit. Its primitive union cap loss is \(v\min(h,2)\); that assertion does not identify a sum of same-depth step corrections.

A second ordinary check on 48 axes, with complementary weights \(2/3,3/4\) and coupled covariance \(G_{\rm first\ 3}=\tfrac12 I+\tfrac16{\bf1}{\bf1}^{\mathsf T}\), has initial debit \((67/144)\log2\), actual rejection credit \((7/144)\log2\), and net \((5/12)\log2\). A separate overlapping \(E,E^2,\varnothing\) check at unequal weights \(9/10,1/10\) gives actual total correction \(100\log5/10^4\) from a gross debit \((102038/5)\log5/10^4\). These checks concern the actual stabilized tower lengths, not invariance of intermediate primitive caps. The [exact control][replay] checks the six-site calculation and the signed small-case arithmetic. Neither verification is a new Lean formalization.

[balanced]: repeated-complementary-defect-filling.md
[ordered]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/716c197657db0a48b8c884b4950c34d154f5e5e7/research/intrinsic-comparison/geometry-from-prime-power-tests.md#2-coupling-different-primes
[replay]: ../../../computations/support/unbalanced-complementary-defect-filling.js
