# Finite readouts for original forward grid variation

**AP27BL.** The actual forward projection admits an exact retained-tail cancellation test on separated grade blocks. The total unweighted grid rank also admits an explicit finite signed readout bracket, with aggregate error bounded by the number of cells divided by the dilation. This is a verification method for the original rank. The unknown signed value is not evaluated, and no unweighted rate is proved.

Use the [original ordinary and generic table](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), its [actual radial stages](triangular-stages-of-the-original-cross-zero-projection.md), and the [separated rank-completion comparison](orthant-measure-and-separated-return-rank.md). The [companion retained-prefix test](retained-prefix-cancellation-on-original-grade-blocks.md) applies to the actual reverse orientation.

## 1. One actual retained-tail cancellation, with its sign and absolute sort

Use the original zero carrier of AP20d/14d and the forward \(E_{21}\to E_{23}\to E_{13}\) order \(M=DU\), taking the harmless overall identity sign. Let \(K_b\) project to \(B_3(b)\) along \(A_1(b)\), and \(L_b\) project to the same actual prefix along \(A_2(b)\). The actual broad tail block \(M_{TT}:A_2(b)\to A_1(b)\) is \((1-K_b)|_{A_2(b)}\), with exact inverse \((1-L_b)|_{A_1(b)}\) at every ordinary depth and generically. For any actual original source grade \(I\) and receiver grade \(J\), the retained tail through the root cut \(b\) is
\[
 R_b=Q_J(1-L_b)|_{E_{21,I}}
       =M_{JT}M_{TT}^{-1}M_{TI}.
\]
This follows because \(1-L_b\) kills the true common prefix containing \(K_b x\). It is a composition of actual maps, not a product of the three ranks.

For \(J=[l,l+h)\), \(I=[a,a+h)\) with \(a=l+3h\), set
\[
 F=Q_J(L_{a+h}-L_a)|_{E_{21,I}}=D_{JI}U_{II}.
\]
The rightmost factor is the true ordinary diagonal quotient isomorphism through the common \(A_2\) tail. Since \(L_a\) kills the source grade, for \(b\ge a+h\)
\[
 M_{JI}=F+R_b+Q_J(L_b-L_{a+h})|_{E_{21,I}}.                            \tag{1}
\]
The collar factors through the actual primitive intermediate \(E_{23,[a+h,b)}\), of rank \(\epsilon=\Phi(b)-\Phi(a+h)\). These statements hold separately over \(\mathbb Q\) and at original ordinary depth one at three. The [fixed-scaled-gap point profile](original-gaussian-projection-profile-and-rank-variation.md#3-a-nonzero-profile-at-every-fixed-scaled-gap-for-generic-rank-and-p3) on the real negative \(S_3\) same-side stage, with \(T=h^{-1}\), \(T\delta=5/2\), gives \(r_\star(F)\ge c_\star h\) on each fixed compact positive radial interval \(K\), uniformly for these coarse pairs and small \(h\). This invocation is for \(F\), not for \(M_{JI}\).

In the chosen fixed sort set
\[
 \Xi_b=r_\star\big(F(\ker(F+R_b))\big)
                   -r_\star\big(R_b|_{\ker F}\big).
\]
The joint image of \(x\mapsto(Fx,R_bx)\) first projects to \(F\) with kernel \(R_b(\ker F)\); its addition kernel is the signed anti-diagonal \((u,-u)\) of the actual same-input image. Thus \(r_\star(F+R_b)=r_\star(F)-\Xi_b\), exactly. The kernels in the ordinary version are taken at that prescribed sort on the reduced original maps; no generic kernel is reduced to get them. Now (1) gives
\[
 r_\star(M_{JI})\ \ge\ [\,c_\star h-\Xi_b-\epsilon\,]_+ .             \tag{2}
\]
With \(b=a+h+\kappa h\), \(0<\kappa<c_\star/(4\phi(0))\), a true small block \(r_\star(M_{JI})<c_\star h/4\) forces \(\Xi_b>c_\star h/2\), beyond the discarded genuine collar. Off-diagonal ranks of separate legs, and the BI nonzero completion, do not imply this signed cancellation inequality or its negation.

As in the [separated multiscale comparison](orthant-measure-and-separated-return-rank.md#2-a-separated-multiscale-obstruction-for-both-rank-completions), coarse \(h=4^k\theta\) boxes lie in pairwise disjoint radial difference belts \([2h,4h]\); within a positive \(K\) of length bounded below there are order \(1/h\) aligned full pairs at each sufficiently small height. Every coarse rank is bounded by the sum of ranks of its true fine subblocks. This makes (2) a multiscale conditional test on the *literal* unweighted forward sum in \(-K\times K\). It has no unconditional rate until the signed \(\Xi_b\) on the retained true kernel is controlled.

## 2. A single fixed-signed readout for the whole unweighted sum

Let \(\mathscr G_\theta\) be the interior equal fine grid squares of any compact genuine lower-separated forward score rectangle \(I_{\rm big}\times J_{\rm big}\), with the old original source \(S_1\) score negative and the old receiver \(S_1\) positive. Let \(V_{\star,\theta}=\sum_{g\in\mathscr G_\theta}\rho_\star(g)\) be the unweighted actual projected rank sum, \(\star=\mathbb Q\) or original ordinary \(3\) depth one. For a fine square with signed score bands \([a,a+\theta]\), \([b,b+\theta]\), use the original source \(E=U_1(a)\cap U_2(-a-\theta)\) and denominator \(K=U_1(b+\theta)+U_3(-b)\). Define
\[
 \begin{gathered}
  t=(a,-a-\theta,b+\theta,-b),\qquad \omega=\Phi(b+\theta)-\Phi(b),\\
  B=\begin{pmatrix}1&-1&0&0\\1&0&1&1\end{pmatrix},\qquad
  \mathcal C=\begin{pmatrix}I_4&I_4&0\\ B&0&I_2\end{pmatrix}.
 \end{gathered}
\]
At signed readout \(L\) give its first four columns the labels \(L(S_1,S_2,S_1,S_3)\) with shifts \(-Lt\); the next four are zero names with shift zero, the last two are zero names with shift \(-1\). Use one common signed upstream construction and readout origin, and define \(H(t)=\sum_{j=1}^4[\phi(t_j)-t_j(1-\Phi(t_j))]\). Put
\[
 \mathcal U_{\star,L,\theta}
      =\sum_{g\in\mathscr G_\theta}(\omega_g-L H(t_g))+
        \mathcal F_\star\!\left(\bigoplus_{g\in\mathscr G_\theta}\mathcal C_g\right),
 \qquad \mathcal F_3=f_3,\quad\mathcal F_{\mathbb Q}=J .
\]
The notational direct sum is of coefficient rows and columns **with their original names** in the same score table; the block-sum volume identity is from [AP007.4b](prime-volumes-on-the-full-word-space.md#2-limits-and-matrix-operations) and does not say these copies of the paths are statistically independent. In each sort
\[
      0\le \mathcal U_{\star,L,\theta}-V_{\star,\theta}
        \le \frac{2\phi(0)}{L}\#\mathscr G_\theta.                     \tag{3}
\]

For \(3\), apply the [fixed signed readout bracket](finite-readouts-for-the-original-moving-upper-to-paid-rank.md#2-compare-the-two-dilations-before-taking-the-limit) square by square. Its derivation only uses the two own literal opposite frames and the nested same-path clips, hence is valid for this AV geometry even when the receiver's \(U=-b\) is negative. The finite source error and actual denominator error are each \(\le\phi(0)/L\), the mixed top error may not vanish, and the normalized geometric denominator rank is exactly \(1-\omega\). Then use exact block additivity. One is not replacing the actual ordinary image by its generic counterpart.

For the generic formula, use the signed geometric rank integral of the very same fixed matrix. At height \(z>0\) the upper identity block sees just the four separate original name ranks, resulting after integration in \(LH(t)\). At \(z<-1\) the floor fills everything and cancels the origin reference. At \(-1<z<0\), the four upper outputs are full; the lower kernel is the \(B\) image on the four ordinary geometric upper cuts at \(t+z/L\) in their own paths. The first row of \(B\) fills because the source cuts are opposite with overlap: their two thresholds sum to \(-\theta+2z/L<0\). Its vertical kernel is exactly \(E_z+K_z\), the indicated shifted intersection plus sum. Thus the remaining integrand (after subtracting the full two-row reference) is \(r(E_z+K_z)-1\). As \(z\le0\) these shifted names expand monotonically, and the top join changes by at most the sum of the four true one-path band ranks, at most \(4\phi(0)|z|/L\). Integration proves (3) with \(J\). This step computes genuine generic signed ranks, not an arithmetic comparison at three.

For any fixed rectangle \(\#\mathscr G_\theta=O(\theta^{-2})\). Thus taking \(L\theta^{3/2}\to\infty\) makes the readout error \(o(\theta^{-1/2})\). For example \(L=\theta^{-2}\) makes the error bounded. This is an exact one-query verification gate for a claimed \(o(\theta^{-1/2})\) upper or \(\Omega(\theta^{-1/2})\) lower in either sort, **provided the corresponding signed value is actually evaluated or bounded**. It supplies no such rate for that signed value, no convergence rate for word, hub, raise or harmonic normalization, and no primitivity assertion at an intermediate grade.

The single query in §2 can be large: for \(N=\#\mathscr G_\theta\) it uses \(6N\) rows and \(10N\) named columns at the one common dilation, with the original per-physical-row volume normalization (no division by \(N\) of the grid sum). The block sum formula is only exact aggregation of the separate values; this is not a computational speedup or a finite-word algorithm. For the grid comparison one subtracts \(L\sum_g H(t_g)\) and retains the exact \(\sum_g\omega_g\); neither scalar correction estimates the unknown mixed signed value.
