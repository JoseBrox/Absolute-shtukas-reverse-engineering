# Which five nonlinear port-stable observations can coexist?

This independently audits the reveal-six [ninth mark](reveal-six-independent-audit.md) and four further invariant physical candidates on the old 240-mark chart. Two larger catalogs are actual compatible extensions. The fixed reveal-six rank flag cannot coexist with one of the other two types, even if one redesigns that type's grades and both block-joint moments. This is a native rank/covariance obstruction on the old comparison set, not a no-go for arbitrary assignments that also replace the reveal-six flag.

Use physical words in lexicographic sign order with \(+\) before \(-\). Label the five physical partitions by the following output strings:
\[
\begin{array}{c|c|c}
        &\text{physical output labels} &\text{entropy}\\\hline
 R_0&0123400050006000&H_0\\
 R_1&0000123452346234&h_1\\
 R_2&0123044405550666&h_1\\
 R_3&0111200030004000&s\\
 R_4&0123400040004000&s
\end{array}
\]
Here \(H_0=27/8-(5/8)\log_2 5\), \(h_1=2+3p/2\), and \(s=H_0-(1-p)/2\). The entropy decrease \(H_0-s=(3/16)\log_2 3\) is merging three reveal-six singleton fibers into one. In particular \(R_3\) and \(R_4\) are physically **coarser than \(R_0\)**. Moreover \(R_3\) is coarser than the actual old \(U_B^{++}*J_A\), and \(R_4\) than \(U_A^{++}*J_B\); these are distinct native comparable constraints.

## Verified positive subcatalogues

Write \(J_A,J_B\) for the actual bit joints. The reveal-six \(R_0\) is its original grade \(H_0(J_A+J_B)/4+\lambda g\), with exact \(\lambda^2(15/8)=H_0-H_0^2/4\). For the other four choose coefficients \((a,b)\) of \(aJ_A+bJ_B\) as
\[
      (1,3p/4),\quad(3p/4,1),\quad(s/2,0),\quad(0,s/2)
\]
respectively, and fill the remaining entropy norm by distinct centered unit scalar Walsh sign modes of degree two in the old six independent singleton sign fills. There are enough such modes with mutually disjoint character labels: e.g. using edge-index order \(01,02,03,12,13,23\), use \((01,02),(23,02),(01,13),(23,13)\). They are mutually orthogonal, independent of the physical ledger and orthogonal to every old degree-one fill. The leftover squared variances \(h_i-2(a_i^2+b_i^2)\) are strictly positive. In the common gauge all these score terms are scalar on the paired middles, and every old active shear is upward for the chosen nonnegative block-joint coefficients (the scalar fill is unchanged). For \(R_0\) the stronger packet identity \(g_{\rm source}=g_{\rm target}\) holds. Therefore all grades remain integral rank flags using the original actual cuts and unit pivots; no covariance-only reassignment of a graph mark is needed.

Against every old 240 mark \(W\), the exact pairing is \(a\langle J_A,W\rangle+b\langle J_B,W\rangle\), with \(a=b=H_0/4\) for the reveal-six case. For the four scalar-fill cases this follows using the old raw paired bases and orthogonality of the degree-two fill to the old grade terms. For reveal-six it follows by the independent audit. Between the five candidate grades, in the displayed orthogonal-choice construction, the pairing is \(2(a_i a_j+b_i b_j)\) for distinct \(i,j\); the extra reveal-six \(g\) is orthogonal to the Walsh modes because it is physical-word-dependent and they are centered independent fills.

The [independent checker](../../computations/check_five_nonlinear_port_interactions.py) verifies all old-reference classes against the **existing** actual 240 table, not just balance of the new marginals. It also checks new-new classes and actual native comparable/independent requests. The two compatible catalogues are \(\{R_0,R_1,R_2\}\) and \(\{R_1,R_2,R_3,R_4\}\), with respectively two and four classes among unequal added pairs. Their physical partitions are invariant under local fold transformations, and block exchange interchanges \(R_1,R_2\) and \(R_3,R_4\) with their corresponding distinct Walsh modes. These extensions retain the old marked diagram; the enlarged common all-port cutoff list accordingly has 11 or 12 such marks, respectively. No coexistence of all five is inferred.

## Arbitrary port-stable grade replacement cannot combine reveal-six with the coarser merge

For definiteness take \(R_3\). Let \(R\) be **any actual all-port-stable flag** for its physical partition, with the required squared norm \(s\), and suppose that it coexists with the fixed actual reveal-six grade \(R_0\) and the indicated old marks. Define \(a=\langle R,J_A\rangle/2,\ b=\langle R,J_B\rangle/2\). Port stability gives actual reduction over the block-joint grades, so the full joint comparable condition yields \(a+b=s/2\). Pass to the common gauge. The old \(U_B^{++}\) is now exactly its raw flag; let
\[
      W=U_B^{++,{\rm raw}}-pJ_B,\qquad \|W\|^2=2p(1-p).
\]
Here this subtraction is a scalar change on each actual \(J_B\)-grade slot; \(W\) is orthogonal to both block joints. It is compatible with the actual word-diagonal \(g\), and \(\langle W,g\rangle=0\) by the reveal-six packet cancellations. These facts do not assume \(R\) is diagonal in these raw scalar bases.

Because \(R\) physically coarsens the old \(U_B^{++}*J_A\) and both flags are split over the actual \(J_A\)-slots,
\[
 s=\langle R,U_B^{++}*J_A\rangle
    =\langle R,U_B^{++}\rangle+2a,\qquad
 \langle R,U_B^{++}\rangle=2b.
\]
Let \(F=R-aJ_A-bJ_B\), again using actual gradewise subtraction. Its squared norm is \(s-2a^2-2b^2\). The required comparable pairing with \(R_0\) forces
\[
 \langle F,\lambda g\rangle=\delta=s(1-H_0/4)>0,\qquad
 \langle F,W\rangle=2b(1-p).
\]
If \(b<0\), \(\|F\|^2\le s-s^2/2\), already below \(\delta^2/r_0\), where \(r_0=H_0-H_0^2/4=\|\lambda g\|^2\). If \(b\ge0\), apply rank superadditivity to positive combinations of the two compatible orthogonal tests \(\lambda g,W\), then Cauchy, optimizing the two nonnegative weights. This gives the Bessel-type bound
\[
   s-2a^2-2b^2\ \ge\ \frac{\delta^2}{r_0}
                        +\frac{[2b(1-p)]^2}{2p(1-p)}.
\]
By \(a+b=s/2\), the left available norm budget after accounting for the second test is at most
\[
                 s-\frac{s^2}{2(1+p)} .
\]
But the certified bounds give
\[
       \frac{\delta^2}{r_0}
             -\left(s-\frac{s^2}{2(1+p)}\right)>.0284 .
\]
This is a contradiction. The exchange of \(A,B\) gives the same conclusion for \(R_4\). No assumption that the old proposed block coefficients of \(R_3,R_4\) are forced was used; only projector stability, the actual fixed reveal-six grade, and the stated comparable marks. With the proposed block coefficients still pinned, the simpler raw covariance shortfall cannot be repaired by any residual correlation either, and is \(>.29\). The result does not exclude rebuilding the reveal-six rank flag itself or dropping the common native comparable flags.
