# An ordinary digit exchange on an original separated projection

**AP27BD.** A complete three-path composition on the original marked projection is \(3m\). Deleting one literal primitive intermediate grade changes it to \(2m\), without changing either endpoint. At every ordinary depth the deletion gains a positive digit length at \(3\) and loses a positive digit length at \(2\) on the original separated rectangle. One fixed mask works across every refinement of that rectangle. These are weighted tests of the same original projected block, not a growth estimate for the unweighted grid-rank sum.

Use the [original three zero directions](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), the [original ordinary reconstruction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), and the [literal radial grades and projections](triangular-stages-of-the-original-cross-zero-projection.md). The regular construction below adds permutation wires without changing any old scalar formula; a grade projector always keeps its original complementary grades.

## 1. Which carried blocks are the original source and receiver?

Use the [finite regular construction of AP-006.4b §2](../intrinsic-comparison/permutation-arrows-and-arithmetic-volume.md#2-the-finite-enlargement) for the actual \(S_3\) of label permutations. Each scalar test is the direct sum of its six carried physically permuted copies, with lengths normalized by six. Thus it retains its original value. In the zero chart \(X=A^2\), the permutations \((12),(23)\) have scalar coordinate actions on the three zero directions represented by the respective matrices
\[
 R_{12}=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 R_{23}=\begin{pmatrix}1&-1\\0&-1\end{pmatrix}.
\]
Both square to \(1\), and their product has order three. Removing the appropriate scalar matrix from each ordinary permutation wire fixes the two axes and the graph diagonal; the resulting two diagonal blocks are therefore equal. These residual maps \(c_\tau\) form a representation because they commute with the scalar matrices. They carry each \(A_i(r),B_j(r)\) to its relabeled mark: the first assertion is the actual zero-tail transport, and the second is the same transport on the quotient by \(U_j(0)\). Coordinate signs are units.

Let \(g=(12)(13)\), so on the ordered pairs of original residual marks \(g\) sends \(21\to13\to32\to21\). Set \(C=c_g^{-1}\) and \(N=1+C+C^2\) on the carried residual \(A\). Use one regular orbit of three fibers, with first fiber \(\alpha\), and identify its other two fibers with it using \(C,C^2\) from \(\alpha\). This is an ordinary isomorphism with identity return, not a basis change internal to either original score test. In the first fiber the three pulled-back \(E_{21}\) splittings are EXACTLY
\[
             \mathcal E_0=E_{21},\qquad \mathcal E_1=E_{13},
                   \qquad \mathcal E_2=E_{32}.
\]
Indeed pullback from the \(k\)-th fiber applies \(C^{-k}=c_g^k\) to its carried \(E_{21}\) grade. Every grade and its original complementary grades are carried together. Let \(\beta\) denote the second fiber. In these coordinates
\[
           N(x_0,x_1,x_2)=(z,z,z),\qquad z=x_0+x_1+x_2,\qquad N^2=3N .
\]

Let \(I\) be the radial span of an original negative source score band and \(J\) the radial span of an original positive receiver band, both on the same finite mesh. In the application take the [original lower-separated score box](raw-crossing-ranks-on-separated-original-score-bands.md#3-the-lower-separated-rectangle-area-floor-and-exact-projection-leakage) \([-1/4,-7/32]\times[0,1/32]\). Let \(S=E_{21,I}\) in fiber \(\alpha\), and \(F\) be the carried receiving \(E_{21,J}\) grade in fiber \(\beta\), so its pullback is \(E_{13,J}\). For bands containing multiple consecutive grades use their literal sums; all projectors use the other grades as complement, including the actual last tail. Write \(P_S,P_F\) for the corresponding primitive grade projections on the full orbit, set to zero on other fibers. On the fixed source \(S\) put \(m=P_FN|_S\). Its pullback to the first fiber is precisely the identity-coordinate map \(E_{21,I}\to E_{13,J}\) read with the actual \(E_{13}\) complement. The original signed zero projection is minus this map. Thus \(m\) represents the **original** band-to-band \(M\) block up to its known unit sign. All rank/length statements on a pair of fibers below use per-original-fiber normalization. If desired, choose one such pair in each of the two regular cycles, take the direct sum, and divide by six as in AP-006.4b; those displayed lengths are then multiplied by \(1/3\), with no effect on the assertions of positivity or comparison.

## 2. Two literal punctures and the absolute weighted length identity

Because the three fibers remain distinct before the sum is read at the end, the component of \(N|_S\) in its own intermediate fiber is just its input, already in the original grade \(S\). In particular \(P_SN|_S=\mathrm{id}_S\). On the target end \(P_FN|_F=\mathrm{id}_F\) for the same reason. The actual primitive projectors \(P_S,P_F\) are disjoint, since they belong to distinct fibers. Thus on their common ambient form the single integer grade operator
\[
       W(w_s,w_f)=1+(w_s-1)P_S+(w_f-1)P_F,\qquad w_s,w_f\in\mathbb Z .
\]
The remaining intermediate grades are untouched. Direct ordinary composition now gives
\[
       P_FN W(w_s,w_f)N|_S=(1+w_s+w_f)m .                         \tag{1}
\]
Indeed the full intermediate path is \(3m\), and the intervening \(P_S\) and \(P_F\) each contribute exactly \(m\). Setting a weight to zero deletes that actual primitive grade. With both deleted, only the complete third fiber can contribute: within the first fiber \(N|_S\) lies in \(S\), and within the second fiber only \(F\) can be read by \(P_FN\). Hence the third carried path has exactly the same \(m\), with no deletion or saturation within that third fiber required. Its literal refinement by all \(E_{32}\) grades gives one alternative three-carried composition; its individual grade terms need not be equal.

For \(a=1+w_s+w_f\ne0\), \(v=v_p(a)\), and ordinary depth \(H\), (1) gives the exact rule
\[
 w_{p,H}\big(\operatorname{im}(P_FN W N|_S)\big)
             =w_{p,(H-v)_+}(\operatorname{im}m),                    \tag{2}
\]
with depth zero length zero; for \(a=0\) the image is zero. This uses the same absolute ambient depth. A unit multiplier does not change length. If \(H\le v\) the image is zero. When \(H>v\), multiplication by \(p^v\) identifies the pure target band at depth \(H-v\) with \(p^vF_H\), and the image of \(m_H\) reduces onto that of \(m_{H-v}\) because the source is the same primitive band at both levels. The image of \(m\) need not itself be primitive. In particular (2) is not a rescaling of the original source or target clock.

Full, singly punctured, and doubly punctured paths are \(3m,2m,m\) up to the same fixed sign convention. Thus at three the full path is zero in the first ambient digit, while a single puncture has exactly the nonzero original rank. At two the single puncture instead kills the first digit of the full path. There is no generic change of rank or other-prime change of length between the full and singly punctured paths. At every \(H\ge1\) the absolute difference at \(3\) in favor of the puncture, and at \(2\) against it, is
\[
          w_{p,H}(\operatorname{im}m)-w_{p,H-1}(\operatorname{im}m).
                                                                    \tag{3}
\]
This is at least \(w_{p,1}(\operatorname{im}m)\): lift the depth-one source into the prescribed primitive band at depth \(H\), apply the same map, and multiply by \(p^{H-1}\) to put its whole residue image into the last ambient digit. No fresh intersection is used in the original image calculation.

For the specified box the original ordinary depth-one rank of \(m\) is at least \(\beta\min(|I|,|J|)^2/256000\) with \(\beta=9\cdot10^{-13}\), separately at \(2,3\) by §5. Thus the puncture exchanges genuinely positive ordinary digits in opposite directions at the two primes. This is a new weighted identity on an existing nonzero block, not a stronger magnitude bound for \(m\).

## 3. Keeping all three source grades and all three receiver complements

There is also a simultaneous cut formula, without choosing one source/receiver fiber. On the same orbit write \(S_\nu=\mathcal E_{\nu,I}\), \(F_\nu=\mathcal E_{\nu,J}\) in the first-fiber coordinates and let \(T_\nu\) be the actual complement of \(F_\nu\) with respect to the full \(\mathcal E_\nu\) splitting. The compressed norm on the three carried source grades maps
\[
 (x_0,x_1,x_2)\longmapsto
     \bigl(\pi_0(z),\pi_1(z),\pi_2(z)\bigr),\qquad z=x_0+x_1+x_2,
\]
where \(\pi_\nu\) projects along \(T_\nu\). Its image rank or length in one regular cycle, normalized by three, is EXACTLY
\[
 n_\star(I,J)=\frac13\left(
  \nu_\star(S_0+S_1+S_2)-
  \nu_\star\big((S_0+S_1+S_2)\cap T_0\cap T_1\cap T_2\big)\right).
                                                                    \tag{4}
\]
Here \(\star=\mathbb Q\) is generic rank, or \(\star=(p,H)\) is ordinary length at the indicated finite sort. Formula (4) describes the simultaneous **image of the projection of the norm at that sort**; the displayed kernel intersection is calculated there. It is not a claim that a separately constructed ordinary kernel reduces onto a fresh one. Its left side is the reduction of the prescribed norm image by primitivity of its input grades.

For disjoint \(I,J\) in this radial comparison the diagonal-fiber blocks of that norm map are zero. The three forward off-fiber blocks have the same size \(r_+\) as the original \(M\) block above, and the three reverse blocks have one common size \(r_-\), by the literal cyclic relabeling of all marks. Do not equate \(r_+\) and \(r_-\). Rank or image length subadditivity gives
\[
      \frac23\max(r_+,r_-)\ \le\ n_\star(I,J)\ \le\ r_++r_- .         \tag{5}
\]
For the lower bound select two successive forward arrows in a cyclic order, restricting to their two source and two target fibers. One cross-entry is the zero diagonal-fiber block, so the two actual forward images add as a block-triangular lower. The same choice in reverse order gives the reverse lower. All operations are projections of a single actual map at the same ordinary depth. Consequently a quantitative separated upper for the explicit three-join/three-complement expression in (4) would bound both original oriented projected rank sums; (5) alone does not give that upper. None of the weighted tests above proves any rate for the unweighted separated rank sum, or a full-carrier actual-anchor comparison.

## 4. One fixed mask works for every cell of a separated grid

The normalization in §2 need not be repeated on individual blocks. Take \(S_{\mathrm{big}}\) to be the entire original source band on the separated box in fiber \(\alpha\), and \(F_{\mathrm{big}}\) the entire receiving band in fiber \(\beta\). Fix \(W(w_s,w_f)\) once with their two literal projectors. For **every** actual subband \(S'\subset S_{\mathrm{big}}\), its image in its own intermediate fiber under \(N\) still lies in \(S_{\mathrm{big}}\). For **every** actual subband \(F'\subset F_{\mathrm{big}}\), the literal primitive receiving projector satisfies \(P_{F'}P_{F_{\mathrm{big}}}=P_{F'}\). The latter is the nested same-frame grade identity, not a new complement at each prime. It follows directly that
\[
 P_{F'}N W(w_s,w_f)N|_{S'}
        =(1+w_s+w_f)\,P_{F'}N|_{S'}
\]
with this one fixed ambient map. In particular for the \((1,1)\) versus \((0,1)\) masks, the per-cell difference (3) has the same sign at every source and receiver cell, positive at \(3\) and negative at \(2\) when subtracting full from punctured. Refining the separated box by any sufficiently fine equal mesh, summing over full interior cells gives a fixed positive lower on the magnitude of this **weighted grid-variation difference at every ordinary depth** in the respective primes. Indeed there are at least \(c'\theta^{-2}\) interior squares, and the original depth-one lower bound for each absolute length difference (3) is at least \(c''\theta^2\). The mask, original endpoints, and absolute depths are fixed across this comparison; there is no rephasing or change of clocks from cell to cell. This is still a difference between two weighted paths and supplies no growth rate for the unweighted grid-rank sum.

## 5. All-prime source of the strict two-prime comparison

Here are the pins behind the \(p=2\) use of AV. In standard normal units, for every fixed prime and depth, [AP25p (11)](why-original-magnitude-cuts-do-not-align.md#5-a-single-level-at-large-positive-magnitudes) gives the nonzero normalized zero-graph defect at \(v=4\), of size at least
\[
  \frac{[\overline\Phi(4)-\overline\Phi(6.8)]^2}{69}.
\]
It applies equally at \(p=2,H=1\): AP25p’s \(\nu\) is the original \(w_{p,H}/H\), not the generic rank. Use its actual order \((i,j,k)=(2,1,3)\), yielding \(Q_4\to X/(P_{-4}+R_0)\), and truncate the source at score \(-10\). The rank lost is at most \(\overline\Phi(10)\) in the very same original source frame, so the remaining block \([-10,-4]\times[0,4]\) exceeds \(\beta=9\cdot10^{-13}\). The proof of the denominator’s primitivity is the original relation \(R_0\oplus P_0=X\) and \(P_{-4}\subset P_0\), valid already at the prescribed ordinary depth. There is no binary division or signed-chart change in this step.

The [static spectator inequality](spectator-transport-and-obstructions-for-original-curvature.md#2-slice-an-actual-synchronized-spectator-without-eliminating-its-spill), as stated there for any fixed \(p\), multiplies the real rank of one primitive spectator grade by the **actual raw image length on the active block**, by the [primitive-factor rule AP5c (1)–(2)](primitive-products-at-every-depth.md#1-statement). It uses no product of two independently raw projected images. The [separated mesh argument](raw-crossing-ranks-on-separated-original-score-bands.md#2-at-any-fixed-positive-gap-the-local-rank-is-at-least-quadratic-in-the-widths) for the above fixed seed then applies verbatim: for \(\zeta=\min(|I|,|J|)/4\), at most \(16/\zeta\) actual seed diagonals give some total rank at least \(\beta\zeta/16\); the disjoint active-center intervals of width \(\zeta/2\) have Gaussian transport kernel \(>1/500\). This gives \(\beta\min(|I|,|J|)^2/256000\) on exactly the original lower-separated box in ordinary depth one, at \(2\) and \(3\) separately. Every endpoint tie, including the zero receiver anchor and coincident mesh endpoints, has zero Gaussian rank in its actual opposite-pair frame at every ordinary depth, so the half-open or nested-grade conventions agree in the faithful table. No additional cross-chart scalar law is used.
