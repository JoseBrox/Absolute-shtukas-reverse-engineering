# CP397: common orthogonal observers on actual tensor powers

Let \(S\) be the original CP397 raw source, with the original inherited metric, and keep the original two short pairs \(A=(a,b)=(Y_{12},Y_{23})\) and \(C=(c,d)=(Y_{01},Y_{30})\). On \(S^{\otimes L}\), keep the actual tensor observers \(A^{\otimes L},C^{\otimes L}\) and the actual tensor of the four original output rows. We give one common set of primitive integral measurements with actual inherited least sections at 2 and 7, preserving the two selected original crossed entries and both actual hidden tensor images. A dyadic structural obstruction gives a lower bound for any such set:
\[
 2^L+2\ \le k_{\min}(L)\ \le 9^L-4^L .
\]
At \(L=1\) the [stronger one-square argument][square] gives sharp five; the upper bound here gives five there and is not asserted sharp for \(L\ge2\). At \(L=2\) it first gives \(6\le k_{\min}(2)\le65\); the final compression below improves the upper bound to 63.

## Structural lower bound on the same physical tensor

Work over \(\mathbf Z_{(2)}\). On the independent original raw axes the metric is \(4I_T\oplus G_U\), where \(T\) has all tags from sites 0,1,2 and \(G_U=\operatorname{diag}(3I_6,I_{48})\) comprises site 3 and the original free axes. In the tensor source the top weight stratum is \(T_*=T^{\otimes L}\) with metric \(4^L I\); every lower stratum has weight valuation at most \(2L-2\). For any onto augmented observer \(M_*\) with dyadically integral inherited least section \(D\), its orthogonal projection \(E=D M_*\) has \(E_{\mathrm{lower},T_*}\equiv0\bmod2\). This follows entrywise from self-adjointness, by dividing \(4^L\) by the lower weight. As in the original square argument, over \(\mathbf F_2\) the symmetric idempotent on \(T_*\) has image \(\operatorname{row}(M_{*,T_*})\), which is nondegenerate. Moreover \(\ker D_{\mathrm{lower}}=\operatorname{im} M_{*,T_*}\) over \(\mathbf F_2\). These identities follow from \(M_*D=I\) and the zero lower-left block; they do not assume any cap saturation.

The only nonzero \(A^{\otimes L}\) row on the top stratum modulo two is that of \(a^{\otimes L}\), namely \(e_2^{\otimes L}\), where \(e_i\) is the original six-tag site indicator. If the fixed-extra short columns for \(a^{\otimes L},b^{\otimes L}\) retain the old odd cross \((-1/17)^L\), the first of those raw columns has nonzero reduction on the bottom odd-weight stratum: the other strata contribute zero to the pairing modulo two. For common extras \(B_*\), an input supported in \(T_*\) in \(\ker B_*\) can then have no nonzero \(A^{\otimes L}\) reading modulo two. Otherwise its image would be precisely the first fixed-extra target column, which is not killed by \(D_{\mathrm{lower}}\). Therefore \(e_2^{\otimes L}\in\operatorname{row}B_{*,T_*}\).

The \(2^L\) old short rows of \(C^{\otimes L}\) on \(T_*\) reduce to the distinct products of \(e_1,e_0\), and their supports are disjoint from each other and from \(e_2^{\otimes L}\). Every support has even size \(6^L\). The nondegenerate top row space for the second observer must therefore contain a totally isotropic subspace of dimension \(2^L+1\), so its dimension is at least \(2(2^L+1)\). The augmented observer has at most \(2^L+k\) rows. This proves \(k\ge2^L+2\), without requiring the old \(C\) cross or any hidden-image condition for the lower bound. If the common extra image is only presented in an ambient lattice, one may use a basis of its actual local image when both fixed-extra short maps remain onto.

## Integer compression and the common tensor holds

Use the expanded five-hold construction in the [one-square result][square], with the single measurement on four original free coordinates (not the alternative source-tag-only construction). Put \(z_g=(93,110,111,117)\cdot z\) on those four actual zero-observer free axes. There is a literal onto integral record
\[
 q:S\longrightarrow Q_0=\mathbf Z^9,\qquad
 q=(X_0,\dots,X_3,P_0,\dots,P_3,z_g).
\]
The remaining tags make \(X_i\) independent of \(P_i\); the free functional is primitive. Its least section over \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\) divides the residual site sums equally by five and sends the free record to \(z_g(93,110,111,117)/46759\); other free axes are zero. This is \(R\)-integral and induces the metric \(\sum_i w_i[P_i^2+(X_i-P_i)^2/5]+z_g^2/46759\) on \(Q_0\). The original short and full row arrays factor through \(q\).

Let \(B:Q_0\to\mathbf Z^5\) comprise the four tag-derived holds and \(W=z_g-17(c+4d)\), and let \(K=\ker B\). The \(B\)-only inherited least lift is \(R\)-integral. One check uses the exact matrix \(12 B G^{-1}B^{\mathsf T}\) computed in actual raw weights:
\[
 \begin{pmatrix}
 3&0&0&0&-306\\
 0&15&30&495&-102\\
 0&30&111&1245&-1071\\
 0&495&1245&20745&-3723\\
 -306&-102&-1071&-3723&864558
 \end{pmatrix}.
\]
It has determinant one modulo seven, while \(4 B G^{-1}B^{\mathsf T}\bmod2\) is nondegenerate: its top row space is the orthogonal sum of \(P_0\) and the two tag/indicator pairs \((P_2,e_2),(P_1,e_1)\), with pair Gram \(\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)\). Consequently \(D_B=G^{-1}B^{\mathsf T}(BG^{-1}B^{\mathsf T})^{-1}\) is integral at 2 and 7; \(4G^{-1}\) is integral at 2 and \(G^{-1}\) is integral at 7 on the physical raw source. The [exact replay](../../computations/support/cp397-common-observers-on-original-tensor-powers.js) gives raw common denominator \(72202797375\), prime to 14. In what follows write \(D_B^q\) for its version on \(Q_0\), and \(P=I-D_B^q B\) for the inherited orthogonal projection onto \(K_R\) on that chart.

The five holds are primitive; choose an integer splitting \(Q_0\simeq \mathbf Z^5\oplus K\), \(K\) of rank four. For example, for base order \(u=(u_0,u_1,u_2,u_3,w)\), an integer section in the record is
\[
 P_i=(u_0,2u_2,u_1-4u_2,-3u_2),\quad X=(0,0,170u_2-u_3,0),\quad z_g=w .
\]
On \(K\), independent integer coordinates are \(X_0,X_1,X_3,t=-3P_1-2P_3\); their inverse is \(a=255t, X_2=255t-2X_1,\ P_i=(0,3t,-6t,-5t)\), and \(z_g=17(c+4d)\). Thus \(X:K_R\to R^4\) is onto by a change of determinant a unit at 2 and 7.

Tensor the **integer splitting** \(L\) times. Hold every coordinate of \(Q_0^{\otimes L}\) except the all-\(K\) block. Their number is \(9^L-4^L\), and they are jointly primitive integer linear measurements of the original source through \(q^{\otimes L}\). On the compressed chart the simultaneous hold-only least lift of any values \(f\) is \((I-P^{\otimes L})Jf\), for any fixed integer section \(J\) of those coordinates. It is integral over \(R\). It is followed by the actual conditional short least lift in \(K_R^{\otimes L}\), which is the tensor product of the one-square conditional least lifts: this follows from the inherited orthogonal decomposition in each copy. Their sum is the actual least lift for the augmented short observer; the two components are orthogonal. Composing with \(q\)'s raw least section tensored \(L\) times gives the actual raw sections, for arbitrary extra values. In fixed-extra short coordinates the two selected crossed entries are precisely \((-1/17)^L\) and \((-4/23)^L\). No equality of the other Gram entries is asserted.

## Actual hidden tensor images and depths

On the last all-\(K\) block, the aggregate map is literally \(X^{\otimes L}\) and is onto \(R^{4^L}\). Hence for either short observer the full named output and every fixed-short hidden-image fibre are exactly the original ones, after subtracting the inherited horizontal shift. The shift belongs to the actual output image and induces no saturation. This equality uses the literal tensor maps before reduction.

To read the original local indices, use the unaugmented semilocal target change in one copy subtracting the actual old horizontal output. The resulting aggregate output is \(I_2\oplus T_A\) or \(I_2\oplus T_C\), with
\[
 T_A=\begin{pmatrix}2&1\\1&4\end{pmatrix},\qquad
 T_C=\begin{pmatrix}-4&1\\-1&2\end{pmatrix}.
\]
Each has Smith factors \(1,7\) up to units. Tensor the literal arrays and remove the \(2^L\) unit short directions. The original hidden length at depth \(h\) is thus
\[
 \begin{split}
 \ell_2(h)&=(4^L-2^L)h,\\
 \ell_7(h)&=(4^L-2^L)h-
 \sum_{j=1}^L \binom Lj 3^{L-j}\min(h,j).
 \end{split}
\]
For \(L=2\), the second line is \(12h-6\min(h,1)-\min(h,2)\). The single-site kernel witnesses \((1,-2,4,-8)\) for \(A\) and \((1,-2,4,-1)\) for \(C\) have full named output supported on one missing row with value \(\pm7\); their two-copy tensors give actual \(49\)-depth directions. Full aggregate surjectivity on \(K_R^{\otimes L}\) preserves those witnesses. This is a fixed CP397 tensor family and not a result on unrelated interacting frames or the unrestricted mixed determinant.

## Removing integral-split invisible directions

One can lower the explicit upper bound (without asserting optimality). Use the true orthogonal complement \(H=D_B^q(R^5)\) of \(K_R\), which is an integral-split summand over \(R\). In its \(B\)-coordinates let \(d=(1530,0,4335,4335,561108)\) and \(w=(0,0,0,0,1)\). The actual four aggregate outputs of the least \(B\)-lift of \(d\) are zero. With the inherited \(H\) metric divided by four, its three pairings \((d^2,d\cdot w,w^2)\) are \((6172650,3,209/56629645)\). The replay verifies this from the same raw B-only section. Thus the rational plane
\[
 J=\langle d\otimes w,\ w\otimes d\rangle\ \subset\ H^{\otimes2}
\]
is invisible to the actual tensor output. In the tensor metric divided by sixteen its Gram determinant is a unit at both 2 and 7: it is 1 and 5 modulo the respective primes. Its orthogonal projector is therefore integral over \(R\); the Gram inverse has unit denominators there and the scaled metric on \(H^{\otimes2}\) is integral. Hence \(H^{\otimes2}\) splits into this invisible plane and its orthogonal rank-23 complement on the actual semilocal lattice.

For each pattern with \(s\) copies of \(H\) and \(L-s\) copies of \(K_R\), pair the \(H\) positions in increasing order and use this splitting on every pair. In addition to the last \(K_R^{\otimes L}\), leave all blocks with at least one invisible \(J\) unheld. Every such additional block is itself invisible to the actual tensor output, and is orthogonal to the blocks used for the short lift. The number of retained coordinates is
\[
 \sum_{s=1}^L \binom Ls\,4^{L-s}23^{\lfloor s/2\rfloor}5^{s\,\bmod\,2}.
\]
It is 63 instead of 65 at \(L=2\). The raw lifts and hidden-image conclusion are unchanged because the additional unheld blocks are orthogonally split and observer-invisible.

For a primitive **integer** list of measurements do not identify the true \(H\) with an arbitrary integer section of \(B\). Let \(W_{\mathbf Q}\) be the rational invisible-plus-all-\(K\) subspace just specified, and choose a basis of the free quotient of the integer compressed tensor lattice by \(W_{\mathbf Q}\) intersected with that lattice. This intersection is saturated by definition; it localizes exactly to the semilocal orthogonal kernel because the displayed projectors are \(R\)-integral. The primitive measurement list given by this quotient, pulled back by the actual onto compression, therefore realizes the intended raw orthogonal lifts. No assertion that arbitrary prechosen mixed integer slots already express this quotient is needed.

[square]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3280331ea907a87b5ace743e44f0a97090139f40/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md
