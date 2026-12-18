# Literal split-center rigidity without fixed coefficients, and a primitive limit of auxiliary readout

This separates two issues in [the native opposite-bias obstruction](native-opposite-single-edge-obstruction.md). First, the native total comparisons alone force a literal center for the two opposite split flags, even if the coefficient dot and the auxiliary norms are not declared in advance. Second, that center does **not** force the analogous fine auxiliary singleton reading: a finite integral example satisfies the listed total comparisons for both split biases and one genuine quarter flag but fails the naive residual inference. No uniform four-singleton table is claimed for that example.

## 1. Total split-center rigidity

On edge \(f=(x,y)\), let \(B_x\) be the actual bit flag and \(J_f\) the actual full two-bit flag. In normalized units their squared norms are \(1,2\), and their comparable pairing is \(1\). Let \(C^\pm\) be the two actual total split flags on \(f\); each has squared norm \(3/2\) and comparable pairings \(1\) with \(B_x\) and \(3/2\) with \(J_f\). Under the assumptions of §1 of the earlier opposite-bias obstruction on the **adjacent** equal-table witness and the native carried-bit moment \(k=1/2\), we have
\[
                    \langle C^+,C^-\rangle\le1.
\]
That earlier upper bound uses total rank-convolution and the actual comparable lift; it never uses an own coefficient dot or auxiliary split norm. Do not assume either such datum here.

Set \(S=(C^+*C^-)/2\) and \(N=(B_x*J_f)/2\). Both are actual half-convolutions. Pair computations give \(\|S\|^2\le5/4\) and \(\|N\|^2=5/4\). On the other hand rank superadditivity with the two coarse controls gives
\[
   \langle S,B_x\rangle\ge1,\qquad
   \langle S,J_f\rangle\ge3/2,\qquad
   \langle S,N\rangle\ge5/4 .
\]
Cauchy in an actual \(S,N\) pair grid forces equality of the norms and scores there. Thus **\(S=N\) literally as rank flags**, and \(\langle C^+,C^-\rangle=1\). The same argument is stable in pair-grid norm under approximate stipulated comparisons. No assumption about a common basis for the original four flags was made.

In the actual \(C^+,C^-\) split their mean is now \(N\). Their difference \(D=(C^+-C^-)/2\) and its indicated opposite \(-D\) in that same grid have norm \(1/2\), \(\langle D,N\rangle=0\), and \(C^\pm=N*(\pm D)\) in that grid. When \(B_x,B_y\) are actual independent scalar bits with scores \(\pm1\), the comparable entropy identity gives \(J_f=B_x*B_y\), so \(N\) has four ordered scores \(3/2,1/2,-1/2,-3/2\). The high cut of \(B_x\) and the two nontrivial cuts of \(J_f\) are cumulative cuts of \(N\). Thus \(B_x,J_f\) split in the actual \(C^+,C^-\) grid, and \(D\) is perpendicular to each. This conclusion is about those cuts; it does not assert that an arbitrary singleton score splits with them.

## 2. What would recover the fine auxiliary comparison, and what quotienting changes

For a singleton \(U_i\), keep the native actual comparisons \(\langle U_i,B_x\rangle=p,\ \langle U_i,J_f\rangle=2p\), norm squared \(2p\), and raw fine comparison \(2p\) with its own fine split. The pair of \(U_i,N\) has an actual split, and \(B_x,J_f\) are coarsenings of \(N\), so \(\langle U_i,N\rangle=3p/2\). But it is not justified to subtract that number from \(\langle U_i,C^\pm\rangle\) to compute \(\langle U_i,\pm D\rangle\): the three score flags need not have a common split, and ordering of the grades of \(N\pm D\) is not assumed to preserve individual grade bands.

A sufficient additional condition is that \(U_i\) reduce each of the complementary cuts of \(B_x,J_f\) from the **fixed actual \(C^+,C^-\) grid**. Equivalently its complementary-cut defects against those two specified opposite flags vanish. Then it reduces all the \(N\)-slots (the three cut projections generate them). For each pair of such \(U_i\)'s, and for each comparison with \(C^\pm,D\), split inside the slots, not by presuming a common basis for all flags. Thus subtracting the common scalar \(pJ_f\) score in these slots yields auxiliary flags \(U_i^*\) with
\[
  \|U_i^*\|^2=2p-2p^2,\qquad
  \langle U_i^*,U_j^*\rangle=\langle U_i,U_j\rangle-2p^2,\qquad
  \langle U_i^*,\pm D\rangle=2p-\tfrac32p=p/2
\]
for its fine bias. This would recover the forbidden antipodal single-edge configuration with uniform distinct raw covariances, **without** any fixed coefficient dot/norm postulate. Thus any escape of this kind must allow genuine singleton losses on the \(B_x\) or \(J_f\) complementary cuts, or change another named comparison.

The obvious quotient operation illustrates precisely where the inference breaks. For an \(N\)-upper filtration \(A_\bullet\), replace each \(U_i\)-step \(K\) by the graded step \(\operatorname{gr}_{A_\bullet}K=\bigoplus_j((K\cap A_j)+A_{j-1})/A_{j-1}\). This preserves its ranks and all its comparisons with cumulative \(N\)-cuts. For any two subspaces \(K,T\), the natural map
\(\operatorname{gr}(K\cap T)\hookrightarrow\operatorname{gr} K\cap\operatorname{gr} T\)
is injective. Pair covariances of graded flags therefore can only increase. In particular the fine comparison with \(C^\pm\), which already splits over \(N\), gives at least the desired fine auxiliary comparison after grading. However **different singleton pairs can increase by different amounts**. For instance take \(A_1=\langle e_1\rangle\subset \mathbb Z^3\) and three highest lines \(\langle e_1+e_2\rangle,\langle e_2\rangle,\langle e_3\rangle\), with the same two-level scores. All are distinct and have equal pair covariances before grading; the first two coincide after grading and the third does not. This is an elementary unit-pivot counterexample to transferring uniformity, not itself a full native diagram.

## 3. An actual finite total-flag counterexample to the naive fine inference

Use separate Rademacher scalar bit scores \(B_x,B_y,B_z\) and independent unit scalar scores \(d_f,d_g\) (all values \(\pm1\)). Put
\[
 \begin{aligned}
 J_f&=B_x+B_y,\qquad N_f=B_x+B_y/2,\qquad D_f=d_f/2,
       \qquad C_f^\pm=N_f\pm D_f,\\
 J_g&=B_x+B_z,\qquad N_g=B_x+B_z/2,\qquad D_g=d_g/2,
       \qquad C_g^\pm=N_g\pm D_g .
 \end{aligned}
\]
The displayed sums are genuine scores on this common grid. Then \(S=N_f\) is literal, own opposite and adjacent opposite total covariance both equal \(1\), and every split/B_x and split/full-bits comparable has the native value. Also with \(L_g^\tau=B_y+C_g^\tau\), the base comparables \(B_y,C_g^\tau\le L_g^\tau\) and cross comparables \(C_f^\sigma\le L_g^\tau\) all hold in covariance, and vice versa by symmetry. Their actual entropy norms are correct for these named comparisons.

For one fine \(f\)-singleton under \(C_f^+\), take before filling variance the score
\[
    U_0=c(B_x+B_y)+t\,d_f,\qquad
    c=\frac{18p}{17},\quad t=\frac{16p}{17}.
\]
On one of ten equal copies of the eight \((x,y,d_f)\) rows, replace the head row \((+,+,-)\) by the graph line joining it to row \((-,-,+)\). Keep its high score, and the other row's lower score on the quotient. This grade difference is \(4c-2t=40p/17>0\); neither ordering nor variance changes. All other rows and copies are unchanged. Independently add a centered unit scalar filler of variance \(2p-(2c^2+t^2)>0\); this is positive since \(p<5/12\).

The exact effect on pairing with a scalar mark agreeing with the head order on those two rows is to lower its covariance by \(1/80\) times the two grade differences; if it opposes the head order the pairing is unchanged. (This is a primitive graph line versus the two coordinate lines.) Therefore the actual centered \(U\) has
\[
 \begin{aligned}
 \|U\|^2&=2p,&
 \langle U,B_x\rangle=\langle U,B_y\rangle&=p,&
 \langle U,J_f\rangle&=2p,&
 \langle U,N_f\rangle&=3p/2,\\
 \langle U,C_f^+\rangle&=2p,&
 \langle U,C_f^-\rangle&=p,&
 \langle U,C_g^\pm\rangle&=p,&
 \langle U,L_g^\tau\rangle&=2p.
 \end{aligned}
\]
For the comparisons on \(g\), its nonshared external bits and auxiliary register are independent of \(U\); reduce these pair tests to \(B_x\) and \(J_f\), respectively. Nevertheless
\[
         \langle U,D_f\rangle=t/2=8p/17<p/2,\qquad
         \langle U,C_f^+\rangle-\langle U,N_f\rangle
                                  -\langle U,D_f\rangle=p/34>0 .
\]
Thus even exact total center rigidity, exact native base moment tests, and the explicitly listed own and mixed comparisons do not make the fine auxiliary inference linear.

The head shear is across two \(N_f\)-slots, and every matrix for its tested pair splits with the scalar flags is a coordinate or single graph packet with a unit pivot. Tensor copies, direct sums and fillers preserve those pair tests over all primes. In the \(N_f\) quotient the head graph line grades to the lower-slot row where \(D_f=+1/2\); the fine \(D_f\) covariance increases by \(p/34\), restoring \(p/2\) for this particular U but illustrating why grading can alter other comparisons. The checker executes the actual rank tables at three rational entropy parameters (linear/quadratic symbols), and separately verifies the strict entropy inequalities. No full four-singleton uniform rank table or preservation of all pairs by quotienting has been obtained.

[Exact checker](../../computations/check_native_total_split_center.py).
