# A rank-three private repair attains the four local signs on each selected late split

**Correction (CP-190).** [The shared graph reader does not have the claimed pairings](../../checkpoints/CP-190-star-graph-reader-correction.md). Treat the combined star realization and its propagated tests below as unproved; independently verified flag gadgets and rank inequalities remain available with their stated assumptions.

**Result.** The reweighted [earlier-private star](earlier-private-star-quarter-calibration.md) admits new independent private corrections on each late edge. They retain its four singleton norms, all six within-edge singleton covariances, every prescribed adjacent-disjoint singleton covariance of the three-edge star, and all previously checked mixed readings with the old fixed probes. On each late edge one can now realize **both fine signs \(+\rho\) and both merged signs \(-\rho\)** with an explicit unit split. The two chosen own-edge splits are not certified as outgoing mixed splits: in fact no split on the fixed new singleton geometry can achieve the critical zero comparison with a same-bit singleton on the other late edge; the reverse-convolution contradiction has an exact gap \(>0.039\). In particular this is not a valid full star chart, nor a second opposite-bias split on either edge.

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

## 3. Second-pass test: no outgoing mixed zero on this fixed geometry

Let \(X_f\) be the unit-normalized half-convolution of the new two fine labels on \(f\), with common part \(E+O\) and private reader part \(\sqrt{L}\,B\), before division by \(\sqrt\ell\). For a singleton \(Z\) of the same bit value on \(g\), the actual pair comparison is
\[
 r=\langle X_f,Z\rangle=\frac{\eta+2\beta^2 K_o}{\sqrt\ell}>0.
\]
Indeed the two private corrections are independent, and the same-bit raw covariance is the disjoint covariance \(\eta\) with the odd-mode difference reversed. A split \(C_f\) attaining both positive fine signs needs \(\langle C_f,X_f\rangle\ge\rho/\sqrt\ell\) by convolution superadditivity. The outgoing comparison with carried bits would require \(\langle C_f,Z\rangle=0\).

A **reverse** two-flag identity makes the contradiction independent of any co-splitting or additivity assumption on \(C_f\). In an actual \(X_f,Z\) pair grid define \(Q_*=rZ-X_f\), so that \(rZ=X_f*Q_*\). Then
\[
  0=r\langle C_f,Z\rangle
       \ \ge\ \langle C_f,X_f\rangle+\langle C_f,Q_*\rangle
       \ \ge\ \langle C_f,X_f\rangle-\sqrt{1-r^2}.
\]
The exact interval test gives \(\rho/\sqrt\ell-\sqrt{1-r^2}>0.039\). This is an obstruction for **any** candidate own split on the enlarged fixed singleton geometry. In particular allowing a nonadditive or graph-mixed split on these fixed singleton flags does not resolve the outgoing test. The necessary next change concerns the singleton geometry or its shared coupling, not just its split marks.

**Exact controls.** The [exact checker](../../computations/check_late_rank3_sign_repair.py) computes logarithm intervals by rational atanh series (positive geometric tail), encloses square roots by integer squaring, and checks
\[
    -0.506<\mu<-0.505,\quad
    -0.350<T<-0.349,\quad
    -0.341<\nu<-0.340,\quad
    0.9910< R_\rho(\ell+z+2g)/D<0.9913.
\]
It also certifies the strict outgoing gap; the primitive bases and transversal evaluations are displayed explicitly above.


## 4. Whole-family outgoing obstruction, including an extra signed scalar

The reverse argument also rules out **every** even/odd tuning in the shared construction, with arbitrary corrections independently private to each late edge. It even rules out a natural extension adding a common scalar whose sign is odd across the two bit values and reversed between the two late edges.

Write \(A=G_0+K_e\), \(A_\times=G_\times+K_e\). Keep the fixed borrowed modes \(W_f+P_e, W_g+P_e\) from the star and \(P_o\), with amplitudes \(\alpha,\beta\) such that
\[
 \alpha=(\eta-\beta K_o)/A.
\]
Thus all earlier disjoint comparisons are \(\eta\). The four labels on either late edge have the same shared component at a fixed bit value. In the basic family their common squared norm is
\[
 S=\alpha^2A+\beta^2K_o+|J_0|,\qquad
 J_0=\alpha^2 A_\times-\beta^2K_o-\eta,
\]
and between opposite bit values it is \(c=S-b\), \(b=2\beta^2K_o\). The shared even \(f,g\) scalar of variance \(|J_0|\) sets the adjacent opposite-bit covariance exactly to \(\eta\); their same-bit covariance is then \(\eta+b\). Independent private corrections can change none of these cross-edge readings.

There are two simultaneous necessary conditions. First the outgoing comparison with a same-bit singleton on the other edge gives, by the reverse identity above,
\[
 b\le\sqrt{\ell-R_\rho}-\eta.
\]
Second, the full half-convolution \(X_f\) of the fine pair, normalized by \(\sqrt{\ell}\), pairs with either merged singleton by at least
\[
        \frac{S-b-\sqrt{(\ell-S)(1-S)}}{\sqrt{\ell}}.
\]
This is the actual shared score pairing \(S-b\), plus the worst possible independent private pairing by Cauchy: fine half norm \(\sqrt{\ell-S}\) and merged norm \(\sqrt{1-S}\). A viable local own split with fine \(+\rho\) and merged \(-\rho\) puts the upper bound
\[
     -\frac{R_\rho}{\sqrt\ell}
          +\sqrt{(1-R_\rho/\ell)(1-R_\rho)}
\]
on that same covariance (the sharp reverse two-flag estimate in the cited star note). Neither estimate assumes a common triple splitting with the sought own split.

Cauchy in the actual orthogonal pair of available borrowed modes gives \(S\ge\eta^2/(A+K_o)\). The lower bound \(S-b-\sqrt{(\ell-S)(1-S)}\) is increasing in \(S\in[0,\ell]\) and decreasing in \(b\). Its lowest possible value under the outgoing bound is still above the required local upper bound: in the scale after multiplying by \(\sqrt{\ell}\), it is \(>-0.158\), whereas the stipulated upper bound is \(<-0.202\). The exact checker certifies the strict comparison. This proves that the apparently surviving odd amplitude in the rank-three §1 is only a genuinely local repair, never a simultaneous completion of this family.

### Allow an antisymmetric odd correction to alter the across-edge readings

For clarity a natural extension is still ruled out. Add an independent scalar of variance \(h\ge0\), with opposite signs on the two bit groups and negated between \(f\) and \(g\). This leaves all old earlier comparisons unchanged. Retune the signed even correction, replacing \(J_0\) by \(J_0+h\), to keep the adjacent disjoint value \(\eta\). Now
\[
 S=\alpha^2 A+B+h+|J_0+h|,\quad c=S-2(B+h),\quad
 B=\beta^2K_o,\quad \text{same-bit cross}=\eta+2(B-h).
\]
The outgoing bound, whenever its same-bit cross is positive, implies \(h\ge B-H\), where \(H=(\sqrt{\ell-R_\rho}-\eta)/2>0\); that inequality holds automatically if the same-bit cross is nonpositive. This extension is tested even when the generators used as corrections on an individual edge are noncommuting, as long as each such private factor is independent of every retained common score or scalar sector and of the other edge’s private factor.

For fixed \(\beta\), among \(h\ge\max(0,B-H)\) the smallest possible value of \(c-\sqrt{(\ell-S)(1-S)}\) on the feasible interval \(S\le\ell\) occurs at
\[
        h_0=\max(0,B-H,-J_0).
\]
Indeed for \(h\le-J_0\), \(S\) is constant and \(c\) decreases in \(h\); for \(h\ge-J_0\), \(c\) is constant and \(S\) is increasing. If \(S(h_0)>\ell\), no feasible \(h\) exists. Also \(S\ge B\) gives \(|\beta|<8\). The checker exhausts this closed interval by exact rational interval bisection. At each node it certifies either \(S(h_0)>\ell\), or, writing \(\Gamma=R_\rho-\sqrt{(\ell-R_\rho)(1-R_\rho)}\), both
\[
               c+\Gamma>0,\qquad
               (c+\Gamma)^2>(\ell-S)(1-S).
\]
The latter pair entails the strict failure of the required local upper bound. This leaves geometries with further odd directions not of the specified common scalar form, a different earlier coupling, or non-independent late private factors open.
