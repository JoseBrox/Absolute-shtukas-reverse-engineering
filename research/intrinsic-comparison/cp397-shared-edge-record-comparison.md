# CP397: a shared record keeps the old edges in a placed comparison

The original four cycle readings can be kept together on **one** additional tensor leg, without changing the physical Frobenius norm. This gives a two-sided estimate for the cost of extracting the full packet or either of its old hidden fibres, with the same sample of the December 14 place functional. The original seventh-place digit comes from the same labelled row of the full packet for both cuts. This is not a two-sided comparison between the original conditional metric and the matrix we obtain by contraction.

## One raw packet and one norm-preserving record

Use the expanded five-hold version of the [actual CP397 source][holds]. Write \(Y=M X\) in cyclic order for the four original observations, where
\[
 M=\begin{pmatrix}2&1&0&0\\0&2&1&0\\0&0&2&1\\1&0&0&1\end{pmatrix},\qquad
 a=Y_{12},\quad g=Y_{01}+4Y_{30}.
\]
On the zero-hold slice the four pinned tags are \(P=(0,a/85,-2a/85,-a/51)\). Distribute \(X_i-P_i\) equally over the other five actual tags at site \(i\), and set the four original free coordinates to \(17g(93,110,111,117)/46759\); other free coordinates vanish. This defines the actual inherited least full-\(X\) section on the expanded zero-hold source. All coefficients are integral at 2 and 7. Its four columns \(\Gamma\) carry the \(X\)-basis on an input leg at a point \(u\); place the original 168 coordinates by the [four physical incidence factors][placement]. The minimal common integral multiplier is
\[
 m=1275\cdot46759=59617725,\qquad
 \|\Gamma\|_{\mathrm F}^2
  =3+6(20/7225+3/2601)+15317/46759
  =13319008/3974515.
\]
The terms are the site-tag metric with original weights \((4,4,4,3)\), including the held pins, and the free-axis metric. In particular \(\|m\Gamma\|_{\mathrm F}^2=11910734343252000\). No other least metric is substituted.

Let \(v\) be the new record point. Adjoin the [shared label][record] \(D_{\{\text{four sites}\}\cup\{v\}}(5)\) with labels \(0,01,12,23,30\) (use \(03\) in a sorted code representation of \(30\)). At each endpoint of an edge \(ij\), keep the original basis vector if it is an outgoing source or an incoming port from the other endpoint; at its other sites keep only vacuum. The label \(0\) instead keeps every state except an incoming port from an adjacent site. These are diagonal integral selectors, not contractions of the physical coordinates. Each nonzero physical term has exactly one accepted label: a tied cycle term takes its own edge, and a source singleton or free opposite port takes \(0\). Killed coordinates are zero. The record \(\Gamma_{\rm rec}\) of \(m\Gamma\) keeps each physical coefficient exactly once. Folding \(v\) recovers \(m\Gamma\), and \(\|\Gamma_{\rm rec}\|_{\mathrm F}=\|m\Gamma\|_{\mathrm F}\). The [exact replay][checker] checks all 168 available coordinates and all 179 nonzero input/physical terms. For every applicable \(\Pi\),
\[
 0\le \Pi(\Gamma_{\rm rec})-\Pi(m\Gamma)
       \le W(\{\text{four sites},v\})\log 5.
\]
This follows from creating the integral shared label and then restricting, and from the integral fold in the other direction. The [cost-of-record estimate][record] also bounds the summed expected absolute local deviation of this increment by \(2\lambda h_\infty(m\Gamma)\). On the unit square with central record point, the mean-width parameter of the record support is \(2\).

## The same named terminal factor on both cuts

After recording, sum the physical basis vectors at every site and kill label \(0\) at \(v\). The result is the two-leg tensor \(Q=mM\) at \(u,v\), with its four literal labels, not an independently chosen array. Put
\[
 \rho=4Y_{01}-2Y_{12}+Y_{23}-Y_{30}=7X_0,\qquad d=\|u-v\|>0.
\]
On the old \(A=(Y_{12},Y_{23})\)-kernel, parametrized by \(X=(k,l,-2l,4l)\), the new displayed pair of hidden readings is \((Y_{01},\rho)=(2k+l,7k)\). On the old \(C=(Y_{01},Y_{30})\)-kernel, parametrized by \(X=(k,-2k,l,-k)\), it is \((Y_{12},\rho)=(-4k+l,7k)\). At fixed short readings the two changes from the literal old hidden pairs have determinant \(-1\) and \(1\), respectively. They are change-of-display maps, not saturations. The primitive output direction \(\rho\) and its factor seven agree across the cuts on the same packet. The old hostile witnesses with \(\rho=7\) have hidden \(Y_{30}=-7\) on \(A\), and hidden \(Y_{23}=7\) on \(C\). In particular the other named read has not been used to refit a direction. The integer \(m\) is a unit at 2 and 7 and can be divided out in either protected localization.

The two hidden matrices \(Q_A,Q_C\) are integral restrictions of \(Q\): restrict the input to the displayed kernel columns and the output to the named pair of row functionals. With \(m\) removed, integer row and column operations with integer inverses give the Smith arrays \((1,1,1,7)\) for \(Q\) and \((1,7)\) for either hidden matrix. For the full array replace the last row by \(\rho\) and pivot on three \(1\)'s; for the hidden matrices use the unit in the second column of the top row. Thus on the **same** realization \(P_\lambda\) used for \(\Gamma_{\rm rec}\), the [two-point evaluation][smith] gives losses \(L_p(F)=H(F)-P_\lambda(F)\) equal to zero at 2, and
\[
 L_7(Q)=d\log\frac{4}{3+7^{-\lambda/d}},\qquad
 L_7(Q_A)=L_7(Q_C)=d\log\frac{2}{1+7^{-\lambda/d}} .
\]
No supremum over independently chosen place functionals is needed. The named finite cap cardinalities at \(7^h\), \(h\ge1\), are \(7^{4h-1}\) and \(7^{2h-1}\), with full images at 2. These dimensions do not identify the hidden coordinate without the labelled formula for \(\rho\).

## A joint estimate, and its limit

For \(F\in\{Q,Q_A,Q_C\}\) define the extraction cost \(k_\Pi(F)=\Pi(\Gamma_{\rm rec})-\Pi(F)\), nonnegative by the displayed integral restrictions. The differences of these costs obey the exact identity
\[
 k_{P_\lambda}(F)-k_H(F)=L_p(F)-L_p(\Gamma_{\rm rec}).
\]
Since both losses are nonnegative and the largest terminal loss is the common hidden loss, the source theorem gives
\[
 \sum_{p\in\{2,7\}}\mathbb E_{\lambda,p}
   \max_{F\in\{Q,Q_A,Q_C\}}|k_{P_\lambda}(F)-k_H(F)|
 \le \lambda h_\infty(m\Gamma)
       +d\log\frac{2}{1+7^{-\lambda/d}} .
\]
The common physical height is paid **once**, not for each output. The two hidden extraction discrepancies are exactly equal on every such realization. Each exceeds the full discrepancy at 7 by \(d\log((3+z)/(2(1+z)))\), where \(z=7^{-\lambda/d}\), and agrees with it at every other prime. At primes dividing \(m\), its scalar shift is identical in all three terminal losses. The inequality is for the finite-versus-geometric extraction costs on the recorded source. It is not monotonicity of the loss under contraction, nor an identification of the Frobenius norm of the terminal matrix with the old short metric. This packet uses the expanded hold section; it does not assert that the same primal section satisfies the additional strict tag-only fifth hold, or that scalar values alone can decode residues. The labels retained in the record and the literal contraction are precisely the extra data.

There is an exact check against substituting the dual reading vectors for the four primal columns. On the common zero-hold source (both choices of fifth hold), let \(E\) be the actual least full-\(X\) Gram and \(R_j\) the native Riesz vectors of the four rows \(Y_j\). Recording these physical columns instead gives the terminal matrix \(S=M E^{-1}M^{\mathsf T}\), not \(M\). On that source \(E=G_{\rm pin}+289gg^\mathsf T/46759+qq^\mathsf T/86190\), with \(g=(6,1,0,4)^\mathsf T\), \(q=(-153,-18,21,-36)^\mathsf T\). The first term is the held pin energy including the least split of each residual over five tags. The matrices \(S\bmod2,S\bmod7\) have ranks three and two, and \(v_2(\det S)=1,v_7(\det S)=2\). Both actual short projections of \(S\) are onto at 2 and 7 (the checker verifies unit minors). Hence at 7 both true fixed-short hidden images of this dual packet are \(7R^2\) rather than the old image with full marginals and one coupled digit. At 2, its full named image has the extra condition \(Y_{12}+Y_{23}+Y_{30}=0\pmod2\). An integral unit change in the four column names cannot repair those different images. Thus there are valid primal records and valid real dual reading directions, but blindly identifying the two loses the native digits.

## A paid completion that combines the two packets

Keeping the four exact dual columns need not force their smaller image. In the actual common zero-hold source take the additional integral vector \(V_0\) with source coefficients \(\texttt{0321}:1,\ \texttt{3021}:17,\ \texttt{3210}:-17\) and original free entries \((z_1,z_2)=(-6,6)\), all others zero. All ten hold rows vanish, \(X(V_0)=e_0\), \(Y(V_0)=(2,0,0,1)\), and \(\|V_0\|_{\mathrm F}^2=1810\). Let \(s=24939917473425\), the common denominator of the four physical Riesz columns (in particular a unit at 2 and 7). Apply the same five-label record to the five actual columns \(s(R_1,R_2,R_3,R_4,V_0)\). The terminal matrix is \(s[S\mid M e_0]\). At each protected prime the lattice inclusion \(M^{-1}S\) has exactly one elementary factor \(p\); the extra column generates its missing class. Equivalently, \(M^{-1}[S\mid M e_0]\) has an explicit local unit maximal minor at each prime, verified by the checker. Thus the augmented terminal matrix has exactly the original full named image and both fixed-short images at 2 and 7. One added direction is necessary if the four exact references are to stay in the packet. Its real cost is explicit: the new source squared Frobenius norm is \(s^2(\operatorname{tr}S+1810)\), unchanged by recording.

For any integral common-hold input \(T\), append \(T\) as one more input column; this does not change the protected terminal images. A single integral input-site covector, using entries \(1,\pm t\) on the \(T\) column and the \(j\)-th reference column, reads the actual tensor \(T\pm ts R_j\) after folding the label. This gives
\[
 \|T+tsR_j\|^2-\|T-tsR_j\|^2=4ts\,Y_j(T).
\]
Taking \(t=2^h7^k\) makes both queries congruent to \(T\) in the entire original raw ambient caps at \(2^h,7^k\), not merely after the short projection. Each nonzero query can be used in the simultaneous comparison on the same realization; the numerical digit in this formula is read from the calibrated Frobenius query, not inferred from \(H-P_\lambda\). This combines the exact marked receiver and the charged real queries in one fixed physical packet, without asserting a general transfer or identifying the source loss with that of its terminal matrix.

[placement]: cp397-site-local-shared-index-obstruction.md
[holds]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/23ca4cb0f08438560fa3fe8de5e3748e52ddf770/research/intrinsic-comparison/cp397-common-observers-on-original-tensor-powers.md
[record]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L279-L338
[smith]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L254-L267
[checker]: ../../computations/support/cp397-shared-edge-record-comparison.js
