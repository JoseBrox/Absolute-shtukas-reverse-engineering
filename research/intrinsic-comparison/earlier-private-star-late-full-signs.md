# A rank-three private repair attains the four local signs on each selected late split

**Result.** The reweighted [earlier-private star](earlier-private-star-quarter-calibration.md) admits new independent private corrections on each late edge. They retain its four singleton norms, all six within-edge singleton covariances, every prescribed adjacent-disjoint singleton covariance of the three-edge star, and all previously checked mixed readings with the old fixed probes. On each late edge one can now realize **both fine signs \(+\rho\) and both merged signs \(-\rho\)** with an explicit unit split. The two chosen own-edge splits are not certified as outgoing mixed splits: each fails the critical zero comparison with a same-bit singleton on the other late edge. The proof gives an exact necessary noncommuting defect \(>0.039\) for any completion preserving the new singleton geometry. In particular this is not a valid full star chart, nor a second opposite-bias split on either edge.

## 1. Put the private covariance exactly at its required value

Use the reweighted common late components with \(\beta=7/2\) from the cited note. Write \(S'=S_0+|J_0|\) for their common within-group covariance (also the squared norm of each component), and \(c=S'-2\beta^2K_o\) for the across-group common covariance. Thus the old shared component on one edge is \(E+O\) on its designated fine group and \(E-O\) on its merged group, with independent orthogonal parts
\[
 e=\|E\|^2=(S'+c)/2,\qquad o=\|O\|^2=(S'-c)/2.
\]
Here “independent” is not required between \(E\) and \(O\); they are orthogonal in the actual common grid and disjoint in the even/odd decomposition for purposes of computing the norm. The future correction is independently tensored with that grid.

Set
\[
  V=1-S',\qquad L=\ell-S',\qquad T=r_0-c.
\]
We need private unit conventions of variance \(V\), within-group pair covariance \(2L-V=r_0-S'\), and across-group pair covariance \(T\). Take real scores in decreasing order on a rank-three full flag:
\[
 (u_1,u_2,u_3)=\left(
  \sqrt{3(V-L)/2}-\sqrt{L/2},\ \sqrt{2L},\
  -\sqrt{3(V-L)/2}-\sqrt{L/2}
 \right).
\]
They are strictly ordered here, centered, and \((u_1^2+u_2^2+u_3^2)/3=V\). Both fine and merged pairs will be opposite full flags, so their covariance is the reversal value \(\mu=2L-V\).

Write \(a,b,d\) for a basis; \(a\mid ab\) denotes top line \(a\), upper plane \(\langle a,b\rangle\). In both types use the fine full flags
\[
               U_1=a\mid ab,\qquad U_2=d\mid bd.
\]
In the **high** type use
\[
               Y_1=a\mid ad,\qquad Y_2=(a+b)\mid d(a+b).
\]
The \(Y\)'s are opposite. Across the pairs, \(U_1,Y_1\) have positions \((1,3,2)\), and the other three have one asymmetric top-line/upper-plane incidence, giving a 3-cycle. These are exact all-prime statements: for the three 3-cycles one may take common bases \((a,a+b,d)\), \((d,a,b)\), \((d,b,a+b)\) respectively for \((U_1,Y_2),(U_2,Y_1),(U_2,Y_2)\), with determinant \(\pm1\). For the within pairs use \((a,b,d)\) and \((a,d,a+b)\). The equal-top cross pair already shares the coordinate basis. Thus the mean across-pair covariance in this type is
\[
 \nu=\frac14\left(\frac{u_1^2+2u_2u_3}{3}-\frac{3V}{2}\right).
\]
In the **low** type, over \(\mathbb Z[\zeta_6]\), let the top lines of \(Y_1,Y_2\) be \(a+d,a+\zeta_6d\), and let their upper-plane defining functionals be \((1,1,-1)\) and \((1,1,-\zeta_6^{-1})\). Every pair of distinct full flags is opposite: evaluate the defining functional of either upper plane on the top vector of the other. The results are units, using \(\zeta_6-1=\zeta_6^2\) and its inverse multiples. For such an opposite pair the two top lines and the intersection of the upper planes form a primitive splitting: the unit transversal evaluations give a direct sum decomposition with that kernel line. Restriction of scalars preserves the primitive splitting. In particular the across-pair covariance is always \(\mu\).

In both types the fine pair halfway convolution has weights \((-\sqrt{L/2},\sqrt{2L},-\sqrt{L/2})\) in the \(a,b,d\) frame. Let \(B\) be its unit version, the high-line-\(b\) score \((-\!1/\sqrt2,\sqrt2,-\!1/\sqrt2)\). Both merged upper planes omit \(b\), with a unit defining functional there; both fine upper planes contain it without it being a fine top line. Hence the actual pairings are
\[
 \langle B,U_i\rangle=\sqrt L,\qquad
 \langle B,Y_j\rangle=m:=u_3/\sqrt2
       =-\frac{\sqrt{3(V-L)}+\sqrt L}{2}.
\]
The two-flag splittings with \(B\) follow from those unit incidences. No common triple splitting with both merged flags is assumed.

The exact test below gives \(\mu<T<\nu\). Use independent lower/high-type tensor factors weighted by \(\sqrt{1-\theta},\sqrt\theta\), with \(\theta=(T-\mu)/(\nu-\mu)\). On the high type, use four independent equally weighted copies to symmetrize each sign group internally. Each required across-group covariance is now exactly \(T\); the common reader \(B\) is unaffected by that symmetrization. Reuse this construction independently on both late edges. Since nothing added reads an external edge, all old singleton and old-probe cross comparisons are unchanged. The indicated reverse mixed paths into early probes remain split on the new axis because those probes have constant residual there.

## 2. A unit split achieves the two positive and two negative local signs

In the actual common grid for the reweighted shared components, take the unit directions \(E/\sqrt e,\ O/\sqrt o\), and take the new independent private reader \(B\). For a split with coordinates in these directions the two groups' pairings are its two ordinary dot products with
\[
        v_f=(\sqrt e,\sqrt o,\sqrt L),\qquad
        v_m=(\sqrt e,-\sqrt o,m).
\]
This formula uses only the explicit pair splittings in §1. The three directions themselves really are orthonormal, not a Gram assumption on the four singleton flags. Set
\[
 g=v_f\cdot v_m=c+\sqrt L m,\qquad
 z=\|v_m\|^2=S'+m^2,\qquad
 D=\ell z-g^2.
\]
The minimum norm squared of a split attaining \((+\rho,-\rho)\) is
\[
     R_\rho\frac{\ell+z+2g}{D}<1 .
\]
It is attained by the actual combination
\(\rho((z+g)v_f-(\ell+g)v_m)/D\) of those three split directions. Fill the remaining variance with an independent centered scalar. This gives both fine and both merged signs on the chosen coordinate split of each late edge. The construction may be tensored with the existing balanced bit layer for its stated finite pair tests. It does not assert a uniform exact finite Hilbert law for the old Gaussian normalization, nor new prime-depth or mixed-price assertions.

## 3. Second-pass test: outgoing mixed zero needs a defect greater than 0.039

Let \(X_f\) be the full unit half-convolution of the new two fine labels on \(f\), with common part \(E+O\) and private reader part \(\sqrt{L}\,B\), before division by \(\sqrt\ell\). For a singleton \(Z\) of the same bit value on \(g\), the actual pair comparison is
\[
 r=\langle X_f,Z\rangle=\frac{\eta+2\beta^2 K_o}{\sqrt\ell}.
\]
Indeed the two private corrections are independent, and the same-bit raw covariance is the disjoint covariance \(\eta\) with the odd-mode difference reversed. The unchanged graph term and shared sign scalar are already included in \(\eta\). A split \(C_f\) attaining both positive fine signs needs \(\langle C_f,X_f\rangle\ge\rho/\sqrt\ell\) by convolution superadditivity. Outgoing comparison with carried bits would require \(\langle C_f,Z\rangle=0\). If these three flags co-split, Bessel would give \(\rho^2+(\eta+2\beta^2 K_o)^2\le\ell\), whereas the exact computation gives a positive gap greater than \(0.027\). The construction of §2 is subject to this Bessel test: on shared factors it uses the designated common scalar grid, and on each private factor at most two of these three flags are nonconstant. Thus the new split genuinely fails this outgoing mixed comparison.

More generally \(X_f,Z\) split, so in their actual pair grid express \(X_f=(rZ)*(\sqrt{1-r^2}\,Q)\) with \(Q\) unit. By two-flag Cauchy, any replacement split realizing the prescribed local fine signs and mixed zero necessarily has convolution defect at least
\[
  \langle C_f,X_f\rangle-r\langle C_f,Z\rangle
       -\sqrt{1-r^2}\langle C_f,Q\rangle
     \ge \rho/\sqrt\ell-\sqrt{1-r^2}>0.039 .
\]
The argument does not assume that the three flags have a common splitting for a proposed noncommuting repair. This isolates a quantitative requirement beyond the verified local sign fit.

**Exact controls.** The [exact checker](../../computations/check_late_rank3_sign_repair.py) computes logarithm intervals by rational atanh series (positive geometric tail), encloses square roots by integer squaring, and checks
\[
    -0.506<\mu<-0.505,\quad
    -0.350<T<-0.349,\quad
    -0.341<\nu<-0.340,\quad
    0.9910< R_\rho(\ell+z+2g)/D<0.9913.
\]
It also certifies the strict outgoing defect threshold, and the primitive bases and transversal evaluations used above are displayed explicitly.
