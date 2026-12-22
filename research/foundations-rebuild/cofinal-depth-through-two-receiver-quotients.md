# Two literal receiver restrictions preserve the cofinal floor, not the intervening saturation

**AP-007.25w.** The determinant-\(14\) section of AP-007.25v survives two successive original receiver restrictions, with one controlled loss of section columns. The second restriction removes one determinant-\(14\) slot from the reference section. The comparison fails if the raw image after the first restriction is silently replaced by its primitive hull: that replacement erases both cofinal prime curves while preserving the final rational subspace, primitive target lattice and transported real metric.

## 1. The original columns and the two restrictions

Use the determinant-\(14\) template of [AP-007.25v, §3](cofinal-depth-from-an-almost-complete-section.md#3-genuine-two-endpoint-cuts-in-the-original-sixteen-letter-stock). It uses two native planes in each of \(N\) sixteen-letter slots, with high lines \(u_1=e_0,u_2=e_1,u_3=e_0+e_1\) on each plane. Their integral word charts and primitive graph projections are those of [the original plane words](../intrinsic-comparison/reflected-cuts.md) and [the three original graph marks](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). The scalar rows are \(e_2,e_3\) on arm \(1\), \(e_1,e_3\) on arm \(2\), and \(e_1-e_2,e_3-14e_2\) on arm \(3\), in the three-dimensional row lattice. The six right-high columns have Smith factors \(1^5,14\); allowing both original left words gives the rank-twelve section \(T_0\) with factors \(1^{10},14,14\). Write \(T_N=T_0^{\otimes N}\), \(D_N=12^N\), and \(W_N=T_N\mathbf{Z}^{D_N}\).

Let \(L_N\) be the actual original image for the separate right and left cuts
\[
           \sum_j Y_j^{\rm right}\ge NA-N^{3/4},\qquad
           \sum_j Y_j^{\rm left}\ge -N^{3/4},
\]
with right and left magnitudes \(A>B>0\). As in AP-007.25v, at most \(q_N\) literal columns of \(T_N\) are omitted, where
\[
 q_N/D_N\le \exp(-N^{1/2}/(2B^2)).
\]
Every actual retained column has at most \(s_N=\lfloor N^{3/4}/(2A)\rfloor\) low-right slots, so \(14^{s_N}L_N\subseteq W_N\).

In **the same first physical slot**, perform these two restrictions in order:
1. Quotient the left plane by its original line \(u_1=e_0\), using \(\ell_L=e_1^*\).
2. Then quotient the right plane by its original line \(u_3=e_0+e_1\), using \(\ell_R=e_0^*-e_1^*\).

Denote the corresponding raw maps by \(P_L,P_R\). The actual images throughout are
\[
             L_1=P_L L_N,\qquad L_2=P_R L_1 .
\]
This notation means applying the indicated maps to the very same accepted integer columns. No scores are deleted on the source, no upper witnesses are reconstructed, and no primitive hull is inserted between these two maps.

The first projected full section has six columns in its first slot: for each scalar row label choose an original left-basis letter mapping to a unit. In arm 1 take the low letter \(e_1\); in arms 2 and 3 take the original high letters. The images are exactly the six original right-high rows, so the first factor has the factors \(1^5,14\). On applying \(P_R\), arm 3 is killed, arm 1 takes right value \(1\), and arm 2 takes right value \(-1\). Choose, from the **same first-stage choices**, arm 1's \(e_2\) and arm 2's \(e_1,e_3\). Their images are a unit basis of the final three-dimensional coefficient factor. In particular these columns have actual original preimages, not just unimodular linear combinations of separately projected modules.

Let \(T_1,T_2\) be the two resulting square sections; their remaining \(N-1\) factors are \(T_0^{\otimes(N-1)}\). Write \(D_1=D_N/2\), \(D_2=D_N/4\), \(W_i=T_i\mathbf{Z}^{D_i}\), and \(V_i=\operatorname{sat}(L_i)\). Thus \(W_1=P_LW_N\), \(W_2=P_R W_1\). Each section index at either stage has one specified original preimage, and the second list of preimages is a subset of the first. The number \(q_i\) of omitted section columns is therefore at most \(q_N\), even if later restrictions would have made it possible to admit more columns by fresh solving.

## 2. The cofinal floor with the same witnesses and metric

Multiplying \(T_1^{-1}\) by \(14^N\) gives an integer matrix, while multiplying \(T_2^{-1}\) by \(14^{N-1}\) suffices. Apply the proof of the cofinal-section bound of AP-007.25v §1 directly: on the primitive span of the respective accepted section columns the conductor kills the discrepancy, and the omitted-row projection of the scaled inverse has at most \(q_i\) rows. Its images of the original projected columns have norms at most \((C')^N\) for one fixed \(C'\). The proof does not need the first factor to equal the other factors. Consequently, at stage \(i\), the modulus \(14^{N-i+1}\) captures the full logarithmic raw index up to \(Nq_i\log C'\), including unexpected primes in that error; in particular one may use the same \(14^N\) floor throughout the succession.

Also \(14^{s_N}L_i\subseteq W_i\) by applying the actual maps to \(14^{s_N}L_N\subseteq W_N\). Thus the rank-correct uniform profile estimate of AP-007.25v §2 applies at each stage. The comparison at \(2,7\) is with the respective chassis distribution \(\operatorname{Bin}(N,1/6)\) or \(\operatorname{Bin}(N-1,1/6)\) for its elementary divisors. At all depths \(h\) this gives
\[
       \frac{e_{p,h}(L_i)}{ND_i}
           =\min(h/N,1/6)+O(N^{-1/4})\qquad(p=2,7).
\]
Here \(e_{p,h}\) uses the rank of the actual primitive span \(V_i\). At each of the two primes, a sequence of depths captures the full normalized loss if and only if \((1/6-h/N)_+\to0\), by this uniform formula. Thus \(14^{\lfloor N/6\rfloor}\) is a common asymptotically sharp normalized choice for the unprojected and two projected lists; it is not claimed to annihilate their finite quotient groups. The precise difference between the two binomial models does not assert an exact one-slot difference for every clipped raw list.

Use the same original symmetric plane metric \(Q=\frac1{\sqrt3}\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) and its quotient metrics. Both named covectors \(\ell_L,\ell_R\) have squared dual norm \(c=2/\sqrt3\). The first slot metric therefore becomes \(Q/c\) after the left quotient and the scalar \(1/c^2=3/4\) after the right quotient, exactly as with the composite quotient. All other slots and the supplied row metric stay fixed. Comparing raw covolumes at different depths keeps these metrics fixed. No metric is fitted to the finite primes.

## 3. Hostile check: saturation between the restrictions erases the rate

Let
\[
                        J_2=P_R(V_1)
\]
be the image that would have been obtained by saturating **between** the two restrictions. It contains \(L_2\), and its primitive span is still \(V_2\), because \(V_1\) and \(L_1\) have the same rational span. The exact comparison for the second map is
\[
        J_2/L_2\simeq V_1/(L_1+\ker(P_R|_{V_1})).
\]
At prime \(p\) and depth \(h\) the lost charge on making this replacement is, on the \(p\)-lattices,
\[
 \begin{split}
 e_{p,h}(L_2)-e_{p,h}(J_2)
   &=\ell\!\left((J_2+p^hV_2)/(L_2+p^hV_2)\right)\\
   &=\ell\!\left(V_1/(L_1+\{v\in V_1:P_Rv\in p^hV_2\})\right).
 \end{split}
\]
The second identity follows by projecting an actual representative of \(V_1\); subtracting a lift from \(L_1\) is exactly the freedom to remove an element of \(L_2\). Thus the depth comparison uses the embedding in \(V_2\), not an abstract clipping of the group \(J_2/L_2\). The image \(J_2\) has negligible raw loss even at cofinal depths.

Indeed take the set of original \((N-1)\)-slot chassis words whose left score is at least \(-N^{3/4}+B\), and let \(F_{\rm tail}\) be their primitive span. If \(q_{\rm tail}\) are omitted, then \(q_{\rm tail}/12^{N-1}\le\exp(-c_0\sqrt N)\) for some \(c_0>0\) and all sufficiently large \(N\), by the same uniform sign count and exponential moment estimate. For every such tail word all six specified first-stage section lifts pass the original cuts: the first left score is no smaller than \(-B\), and the right words remain high. Thus \(V_1\) contains \(\mathbf{Z}^6\otimes F_{\rm tail}\). Its second image \(J_2\) contains the primitive subgroup
\[
                          M=\mathbf{Z}^3\otimes F_{\rm tail}
\]
as well as \(L_2\). The subgroup \(M\) is primitive because the tail span is primitive in the full tail lattice.

The map on \(V_2\) given by the identity on the first factor and the omitted-row projection of \(14^{N-1}(T_0^{\otimes(N-1)})^{-1}\) on the tail has kernel precisely \(M\). Its target has \(3q_{\rm tail}\) integral coordinates. Choosing independent images of the actual raw columns of \(L_2\), with norms bounded by \((C'')^N\), gives by the Gram determinant
\[
       \log[V_2:J_2]\ \le\ \log[V_2:M+L_2]
                      \ \le\ 3Nq_{\rm tail}\log C''=o(ND_2).
\]
Thus every capped prime loss of \(J_2\), divided by \(ND_2\), tends to zero **uniformly** in depth, whereas those of the literal \(L_2\) approach \(\min(h/N,1/6)\) at each of \(2,7\). The final primitive lattice and induced real quotient metric are exactly the same in these two calculations. This is a failure of preserving the raw cofinal profile under intermediate saturation, not of composing the original linear maps or their real metrics.

For small exact controls, at \(N=1,A=3,B=1/2\) both left words pass and only high right passes; the literal first stage has one digit at \(2\) and \(7\), and the second unit stage has none. For a separate fresh-cut control at \(N=2,A=3,B=2\), the actual last-stage factors are \(1^{26},14^4\), while freeing the deleted first left score gives \(1^{30},14^6\). In the actual image the first scalar rows \(e_1,e_3\) each see the full remaining \(T_0\) through arm 2. The first row \(e_2\) only comes through arm 1, which uses its low first left word, so the remaining left word must be high. The latter six-column block is primitive: \(u_i\otimes u_i\) have a unit minor on \(e_{00},e_{11},e_{01}\), and each arm's scalar pair is primitive. Releasing the deleted score gives the full \(T_0\) in all three first scalar rows instead. Direct enumeration of original word columns checked these finite cases, including exact first-slot determinants \(-14,-1\) and the raw/fresh ranks modulo \(2,5,7\).

The result concerns two actual named quotient maps on the fixed determinant-\(14\) finite word template. It neither supplies an integral section for arbitrary rebuilt lists nor asserts that raw cofinal data are invariant under a procedure which changes the raw intermediate lattice.
