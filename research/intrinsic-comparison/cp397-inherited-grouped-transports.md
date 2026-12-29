# CP397: three inherited lower fields sharing one signed upper section

The [one-prime inherited comparison][one] extends to a **single** grouped lower list at \(7,11,19\), not three separate fits. Its lower fields are pairwise orthogonal in the original inherited real metric and use the exact same marked \((\kappa,c)\) receiver as the two signed upper fields. At each selected prime, one actual lower field has one digit of contact with the right-transported correct upper; the other two and the wrong upper do not. At held-out 23 the whole comparison is zero. In the stated common section class the sharp upper squared-inflation infimum for three equal lower fields is **\(393.03296093\ldots\)**, compared with \(196.57714237\ldots\) for one. The operation supplied on the right is still the explicit sign and prescribed period shift; we do not reconstruct general source MoveDigits.

## 1. The real price of tying the lower fields together

Use \(H\), the actual least-lift Gram, and \(w_0=M-1,w_1=4M+2\) for the variances, from [the upper-only construction][upper]. Keep an upper section \(S\) of Gram \(G=t\operatorname{diag}(1/w_0,1/w_1)\). Write \(A=w_0H_{00}\), \(C=w_1H_{11}\), and \(\lambda_-\le\lambda_+\) for the eigenvalues of \(\operatorname{diag}(\sqrt{w_0},\sqrt{w_1})H\operatorname{diag}(\sqrt{w_0},\sqrt{w_1})\). Treat one raw field as the pair of its physical \(\kappa,c\) columns, with the direct-sum inner product weighted by \(w_0,w_1\) (the sample metric differs by one common positive scalar). The two original upper signed fields have squared norm \(2t\).

For every lower field impose the same literal receiver and require both generic crosses with the original upper fields to vanish. These are identical affine constraints on every lower: the separate cross of each physical column with its own upper column must be zero. Their common least field \(L_\ast\) has squared norm
\[
 m(t)=t\left(\frac{A}{t-A}+\frac{C}{t-C}\right)
\]
by the explicit projection in [the one-prime proof][one]. Every lower field is \(L_\ast+R_i\) with \(R_i\) in the variation kernel, orthogonal to \(L_\ast\). Requiring \(k\) lower fields with Gram \(2t I_k\) therefore forces
\[
 \operatorname{Gram}(R)=2t I_k-m(t)\,\mathbf1\mathbf1^{\mathsf T}\succeq 0,
 \qquad
 t\ge t_k=\frac{(k+2)(A+C)+\sqrt{(k+2)^2(A+C)^2-16(k+1)AC}}{4}.
\]
This is not obtained by summing \(k\) unrelated lower bounds: the same compulsory least component appears in **every** lower. At the real endpoint the allowed residual Gram has rank \(k-1\). For \(k=3\) the scaled discriminant is \(8\pmod {11}\), a nonsquare, so the exact threshold parameter is irrational. An upper section as above has worst squared inflation \(t/\lambda_-\), giving the stated candidate infimum. More generally the same inequality implies \(t_k>k(A+C)/2\); fixed upper inflation cannot support arbitrarily many such equal, mutually orthogonal fields with the same literal receiver even if the kernel rank is increased. This is linear growth in squared metric inflation in this section class, not a linear lower bound on logarithmic height.

## 2. Simultaneous construction and exact price saturation

Let \(p_1,p_2,p_3=7,11,19\) (the argument works for \(k\) such contacts whenever enough untouched unit ports are available). Take \(t=w_0w_1\tau>t_k\) with \(\tau\in(\prod_i p_i^2)R\), where \(R\) is the original semilocal ring at \(2,7,11,19,23\). These parameters are dense in the real allowed ray; the weights are units at all the indicated odd primes and \(w_0\) is a unit at 2. Construct the exact upper Gram as in [the one-prime proof][one], with disjoint old unit pivots on the two upper columns. Reserve one separate witness port \(e_i\) for each lower and a further common block of empty ports for its exact Gram correction.

For each \(i\), choose a provisional lower pair of columns \(T_i^0=S+p_i k_i\) near the **same** real \(L_\ast\). Approximate in the actual rational kernel, with \(k_{i,\kappa}\) having a tiny semilocal unit on \(e_i\), and all other lower/upper coefficients zero on that private port. Keep the final patch block zero in the upper and provisional lower columns. Use the private upper pivots to impose \(\langle S_j,k_{i,j}\rangle=-G_{jj}/p_i\) separately, exactly and with arbitrarily small perturbations. The divisions are legal in \(R\). These provisional fields preserve the original receiver identically and have the desired generic crosses to the upper pair. Since \(t>t_k\) and \(\operatorname{Gram}(T^0)\) is as close as desired to \(m(t)\mathbf1\mathbf1^{\mathsf T}\), the residual \(D=2tI_k-\operatorname{Gram}(T^0)\) is positive definite.

For \(P=\operatorname{diag}(p_1,\ldots,p_k)\), the matrix \(N=P^{-1}DP^{-1}/w_0\) has all entries in \(R\): by using the exact separate cross conditions,
\[
  \langle T_i^0,T_j^0\rangle_w=-2t+p_ip_j\langle k_i,k_j\rangle_w.
\]
Conversely the diagonal equations of any such exact realization force \(t\in p_i^2 R\) for each prescribed order-one contact, by [the single-contact norm identity][one]. No separate cubic divisibility is necessary for the approximation argument.

Realize \(N\) as an exact Gram on \(5k-1\) unused unit raw axes over \(R\). For completeness, choose an \(R\)-unit \(a\) just below \(\sqrt{N_{11}}\) and split off the vector \((a,N_{21}/a,\ldots,N_{k1}/a)\). Its subtraction clears the first cross terms; the remaining lower-right block is positive definite by the Schur complement and continuity. The first positive diagonal residual is a sum of four \(R\)-squares (write a positive rational as \(u/v\) with unit denominator, use four integer squares for \(uv\), then divide by \(v^2\)). Induct on the lower block. Multiply column \(i\) of the resulting factor by \(p_i\), and add it on the **\(\kappa\)-column only** of lower field \(i\). This realizes exactly the missing weighted Gram \(D\). It does not change any original aggregate, hold, upper cross, or private witness. For three bands the upper construction, private witnesses and the shared Gram patch need at most 28 of the existing 44 unused unit raw ports: eleven for the upper section (two pivots, one cross repair and eight diagonal squares), three witnesses and fourteen shared Gram ports. Hence \(t_k/\lambda_-\) is the sharp semilocal infimum in this common-section class. There is no claim of an exact whole-integer minimum for the extended test.

## 3. Grouped raw cap and source checks

As raw specimen functions modulo constants, put \(Z_i=(L_i-S_+)/p_i\). The original \(\kappa,c\) evaluations split the two upper signs at every tested odd prime; witness evaluation at \(e_i\) on the \(\kappa\)-difference splits \(Z_i\) from all other fields. Thus \((S_+,S_-,Z_1,\ldots,Z_k)\) is primitive at those primes. The actual lower tuple is \(L_i=S_++p_iZ_i\). Modulo \(p^h\), a putative equality
\[
  aS_++bS_-=\sum_i x_i L_i
\]
forces \(b=0\) and \(a=\sum_i x_i\) by the two original receiver rows, and \(p_i x_i=0\) separately on each private witness. At \(p=p_j\), this leaves exactly \(x_j=a\) with \(p_j a=0\), making the contact one digit at **every** cap depth. All other lower directions are independent of the moving correct-upper plane there. At 23 all the \(p_i\) are units, giving zero grouped contact. These are actual grouped intersections, not a collection of pairwise marginals. Their generic versions are zero. No joint assertion about a Gaussian-base-changed dyadic cap is needed.

For the source use \(B=(20,21]\) on the two upper sheets and the lower identity bumps \(A_i=B/p_i\), with one common signed specimen as in [the earlier finite test][three]. The disjoint lower bumps are in the first window at each selected prime. Use the explicit sign permutation of the **right** specimen function and the supplied \(1/p_j\) band shift, so that the right conjugate line is \(S_+\) and the wrong line is \(S_-\). At \(p_j\), the adapted list \((L_1,\ldots,L_k,Z_j,S_-)\) is primitive and \(S_+=L_j-p_j Z_j\); ordinary symmetric powers with the same clock as [the one-prime test][one] give the identical rounded right lattice for the matched \(L_j\). The other lower occupancies remain independent in the trace and the wrong shifted line is transverse. With one real normalization the individual squared norms are \(\log(21/20)\), the grouped lower squared norm is \(k\log(21/20)\), and the corresponding tested paired values are exactly \(\log(21/20)\) and zero. At 23 all source bands are in one window and the disjoint test also gives zero. This uses one inherited raw metric throughout; it does not produce a common price over an unbounded family of primes or an independent prescribed lower-receiver identification.

The [exact replay][replay] checks the price discriminant and the grouped witness equations at all four primes through depth five. It does not assert Lean verification.

**Provenance.** The native-bridge and exchange-audit workers gave the common-minimum obstruction, the joint raw witness proof and the exact multi-column positive Gram correction on the original ports. The supplied source-period operation and the original signed specimen retain the attributions of the preceding tests.

[one]: cp397-inherited-positive-transported-pair.md
[upper]: cp397-inherited-signed-section-cost.md
[three]: cp397-three-prime-grouped-phase-cost.md
[replay]: ../../computations/support/cp397-inherited-grouped-transports.js
