# Corrected graph borrowing: the scalar obstruction persists at two weights, but a lighter star escapes and has exact local signs

The [old reweighted-star computation](earlier-private-star-late-full-signs.md) must not be used with the former negative graph directions. This note uses only the **corrected, actual independent-scalar reader** of the shared graph sector. It first rechecks the scalar-family obstruction at \(t=73/4000\) and \(t=7/500\), and then constructs a new lighter star at \(t=1/1000\) with a different earlier scalar variance \(q=87/2000\), hence a new \(r_0=(4q-1)/3\). The new star realizes the singleton and old mixed-probe comparison pattern at that new \(r_0\), and fits all four local signs for one chosen coordinate split on each late edge. Its same-bit mixed reading also clears the universal reverse bound; we do not claim a split achieving the outgoing zeros themselves.

## 1. Correct graph substitution

Let \(X\) be the unit compensation-only old pair convolution, and express the two old graph split probes in their actual scalar grids as
\[
 C=aF+C_s,\qquad D=aF+D_s,\qquad
 a=d/\sqrt{\lambda},\qquad
 \chi=1-a^2,\qquad d=1/3.
\]
Here \(F\) is the positive graph direction, while \(C_s,D_s\) are independent-of-graph scalar scores, of variances \(\chi\) and mutual covariance \(-a^2\). Recall \(\langle X,C\rangle=\langle X,D\rangle=d\). Put
\[
 N=1+d^2/\chi,\qquad
 W_f=\frac{\sqrt{t\ell}}{N}(X-dD_s/\chi),\qquad
 W_g=\frac{\sqrt{t\ell}}{N}(X-dC_s/\chi).
\]
Only the independent scalar register is negated. Thus the original common marked splittings with an earlier singleton and the earlier probes apply to these directions: \(X\) is compensation-only and the other term is scalar. The two corrected readers are orthogonal to the *other* graph probe and to the older split graph parts. Their squared norms and actual pairings with any earlier singleton both equal
\[
 G_0=t\ell/N,\qquad
 \langle W_f,W_g\rangle=G_\times=(t\ell/N^2)(1-d^2a^2/\chi^2).
\]
In particular \(\langle W_f,\sqrt t U_i\rangle\) is not larger than its variance-budget limit from outside-pair convolution. There is no reversal of the graph half \(G\) proportional to \(F\).

Keep \(K_e,K_o,P_e,P_o\) from the earlier-private sections of the old star construction with \(t\) recomputed where necessary, including its primitive reflected-spare copies. Write \(A=G_0+K_e,\ A_\times=G_\times+K_e\). Every graph factor in the displayed borrower's protected mixed path splits with \(X,C_s,D_s\) separately, and the retained old private path proofs are unchanged. Later private correctors below are independent of all those earlier controls.

## 2. Restored scalar exclusion, including asymmetric amplitudes

The rank-convolution arguments are independent of the invalid former reader. In particular for any \(X,Z\) with positive covariance \(r\), in their pair grid \(rZ=X*(rZ-X)\); hence a unit split \(C'\) perpendicular to \(Z\) obeys \(\langle C',X\rangle\le\sqrt{1-r^2}\). The companion local reverse test gives the upper bound \(-\Gamma\) in the unnormalized half-convolution scale, with
\[
   H=(\sqrt{\ell-R_\rho}-\eta)/2,\qquad
   \Gamma=R_\rho-\sqrt{(\ell-R_\rho)(1-R_\rho)}.
\]
For the unmodified shared-score family put \(\alpha=(\eta-\beta K_o)/A,\ B=\beta^2K_o,\ J_0=\alpha^2A_\times-B-\eta,\ S=\alpha^2A+B+|J_0|\). Same-bit cross \(\eta+2B\) forces \(B\le H\); \(S\ge\eta^2/(A+K_o)\) and the strict lower bound
\[
        S-2B-\sqrt{(\ell-S)(1-S)}>-\Gamma
\]
then contradict the local test. The exact unnormalized lower bounds after conservative substitution are \(-0.117805\) at \(73/4000\) and \(-0.133357\) at \(7/500\).

More generally permit arbitrary extra scalar shared registers and two independent late private corrections, as in the final two-bias averaged proof of the earlier family note. For review, denote the mean extra even and odd variance budgets by \(e,h\) and the total extra odd cross covariance by \(s\). With both bias choices required, averaging the two disjoint and the two same-bit readings gives
\[
 e\ge|s-J_0|,\qquad h\ge|s|,\qquad s\le H-B .
\]
On each edge, for either bias choice, local half-to-merged pairing is bounded below by \(c_i-\sqrt{(\ell-S_i^\pm)(1-S_i^\mp)}\) in the unnormalized scale. Averaging and Cauchy give \(c-\sqrt{(\ell-S)(1-S)}\) for \(S=\alpha^2A+B+e+h,\ c=S-2(B+h)\). This lower bound rises with either variance budget, since the function \(S\mapsto\sqrt{(\ell-S)(1-S)}\) decreases at least at unit rate. Set \(e=|s-J_0|,\ h=|s|\); a direct split according to the order of \(s,0,J_0\) makes \(s_*=\min(J_0,H-B)\) the minimizer. Feasibility requires \(S\le\ell\) and thus \(|\beta|<8\). The exact interval checker certifies the lower bounds \(>-0.094\) at \(73/4000\) and \(>-0.167\) at \(7/500\), both above \(-\Gamma<-0.2025\). These tests even allow distinct \(\alpha_i^\sigma,\beta_i^\sigma\) on the two late edges and two groups: as in the earlier averaged argument, their principal means give \(\alpha,\beta\), and half-differences only add variance budgets and corresponding cross shifts bounded by those budgets (\(0<A_\times<A\)). No claim is made for all \(t\), different initial borrowed directions, or new common noncommuting registers.

## 3. A lighter concrete star with all local signs

Retune the old common scalar weight and graph variance to \(q=87/2000,\ t=1/1000\). This changes \(r_0=(4q-1)/3\), \(\ell=(1+r_0)/2\), \(\lambda=1-\ell\), and \(\eta=r_0+R_\rho\); it does not change the entropy-controlled \(R_\rho\) or desired local signs. The earlier split construction allows this retuning because its capacity is still strictly greater than \(R_\rho\), as checked. Take \(\beta=1697/500,\ h=939/20000\). Add the common odd scalar of variance \(h\) with opposite signs between the late edges. Add the even cross-edge cancelling scalar of variance
\[
 J=\alpha^2A_\times-B-\eta+h>0 .
\]
The late group-common squared norm is \(S=\alpha^2A+B+h+J\), the opposite-group common covariance on each single edge is \(c=S-2(B+h)\), the disjoint cross-edge value is \(\eta\), and the same-bit cross-edge value is \(\eta+2(B-h)\). All earlier singleton and earlier probe comparisons are still exactly the ones built from the borrowed even and odd directions, since the two new scalar registers are independent of the earlier factors. On the earlier same-bit spare used by the prescribed disjoint comparison, the potentially critical reflected-spare coefficient has sign determined by \(\alpha\ell_e-\beta\ell_o\). The checker verifies \(\alpha\ell_e-\beta\ell_o>0.00057\), so both groups have nonnegative coefficients on the same reflected color, as required for the actual singleton pair readings. The earlier own split reconstruction and both graph probe directions use exactly their prior primitive paths, with the retuned scalar weights.

Set \(L=\ell-S>0,\ V=1-S,\ T=r_0-c\). For a private local repair take the rank-three opposite-pair construction of the earlier CP181 draft, with \(V_a=327/500\) in place of \(V\), but **keep \(L\) unchanged**. Thus decreasing grades are
\[
 (u_1,u_2,u_3)=\left(\sqrt{3(V_a-L)/2}-\sqrt{L/2},\
              \sqrt{2L},\
              -\sqrt{3(V_a-L)/2}-\sqrt{L/2}\right).
\]
The fine flags are \(a\mid ab,\ d\mid bd\). For the high palette use \(a\mid ad,\ (a+b)\mid d(a+b)\) as merged flags. In the low palette use top lines \(a+d,a+\zeta_6d\) and plane normals \((1,1,-1),(1,1,-\zeta_6^{-1})\). The old primitive basis and unit checks apply verbatim. The within-group covariance is \(\mu=2L-V_a\); the across-group covariance can attain any \(T\) strictly between \(\mu\) and \(\nu=((u_1^2+2u_2u_3)/3-3V_a/2)/4\), by mixing and symmetrizing via independent tensor copies. Here \(\mu\approx-.4779508<T\approx-.2825957<\nu\approx-.2821561\).

On this private rank-three factor use the unit line reader \(B_3\) with high line \(b\), and an **actual shared score cone** for the additional tail direction \(T_3\): use scores in the \(b,d,a\) basis with tail vector \((0,\sqrt{3/2},-\sqrt{3/2})\). The admissible combination has positive coefficients \(w_B,w_T\) with \(w_T<\sqrt3\,w_B\), so its resulting flag is \(b\mid bd\). Each merged flag in either palette is actually opposite to this full flag: its top line is outside \(bd\) and its plane excludes \(b\), in each case with unit pivots. Accordingly the full split pairing on the merged group is
\[
       w_B\,m+w_T\,\tau,\qquad m=u_3/\sqrt2,\quad
       \tau=(u_2-u_1)/\sqrt6,
\]
whereas the mean fine pairing is \(w_B\sqrt{L}\), since the two fine flags have tail pairings of equal magnitude and opposite sign. Symmetrization within the fine group makes both those individual evaluations equal. This is linearity of the new split **within the specified score cone**, not linearity of arbitrary signed flag combinations. Exactly \(m^2+\tau^2=V_a\).

On a separate rank-four free lattice with basis \(p,q,r,s\), fill remaining variance \(V_b=V-V_a\) by the unit half flags
\[
 U_1=pq,\quad U_2=rs,\quad Y_1=pr,\quad Y_2=qs .
\]
Each within-group pair is complementary, and every fine/merged covariance is zero (the top planes meet in one coordinate line). The reader \(B_4=\langle p+q,r+s\rangle\), with half grades, splits jointly with each fine plane, meeting it in one primitive line, and is opposite to each merged flag by unit pivot. It therefore reads \((0,-\sqrt{V_b})\) on the two groups. Altogether the rebuilt private variances are \(V\), their within-group covariance is \(2L-V\), and the four opposite-group private covariances are \(T\). Independent copies on each late edge preserve all known outside comparisons with the singleton flags.

On the shared group-common scores let \(e_*=(S+c)/2,\ o_*=(S-c)/2\) be squared even and odd norms; in these two directions and the three private score directions above, the fine and merged evaluation vectors are respectively
\[
 v_f=(\sqrt{e_*},\sqrt{o_*},\sqrt L,0,0),\qquad
 v_m=(\sqrt{e_*},-\sqrt{o_*},m,\tau,-\sqrt{V_b}).
\]
They have squared norms \(\ell,1\) and dot product \(g=c+\sqrt L\,m\). Thus the split vector
\[
        x v_f+y v_m,\qquad
        x=\rho(1+g)/(\ell-g^2),\qquad
        y=-\rho(\ell+g)/(\ell-g^2),
\]
has the required pairings \(+\rho,-\rho\) and cost \(R_\rho(\ell+1+2g)/(\ell-g^2)<0.996\). The checker verifies \(y<0\) and the rank-three score-cone inequalities for \(w_B=x\sqrt L+ym,\ w_T=y\tau\); the rank-four coefficient \(-y\sqrt{V_b}\) is positive. Fill the remaining variance independently. The shared graph part of this candidate is a **positive** multiple of the corrected \(W_i\) because \(x+y=\rho(1-\ell)/(\ell-g^2)>0\). Both singleton group readers use the same actual reflected color on each old spare. A negative coefficient in their split combination is a legitimate score on its explicitly given opposite old spare; the two colors have an actual joint grid. This sign use only evaluates pairings against the new singleton readers and old split probes that share that grid, not against three distinct old colors or an earlier singleton. Thus it does not repeat the invalid old singleton reflection. No graph half grade is reversed.

The same-bit outgoing necessary constraint is now strict in the right direction:
\[
      \eta+2(B-h) =0.1451527373\ldots<\sqrt{\ell-R_\rho}
            =0.1452365722\ldots .
\]
The actual outgoing zero tests for the new own split are still not furnished by this condition. The corresponding old-compatible probes remain unchanged. In particular replacing the earlier \(q\) is part of the new theorem; its conclusion does not reinstate the old scalar overlap at either original weight of §2. The second opposite-bias local split, arbitrary comparability, extensions to other sites, and arithmetic price are not claimed.

[Exact interval checker](../../computations/check_repaired_graph_borrower_families.py).
