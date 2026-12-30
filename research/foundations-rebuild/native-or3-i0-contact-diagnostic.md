# The remaining nested-seed contact is a scalar test

Use the [actual nested-seed comparison](native-or3-nested-seed-antipode.md) on either original sheet, in its proved small-\(N\) range and with \(T\ge45s/8\). Write \(L(q)=\langle\zeta_q,f\rangle\) for its actual generic pairing. Its remaining first-constituent test is \(L(v_0)=l_0(v_0)\), with \(v_0=( (T+N)b,\,(T-\mu)b+N(e_0-d))\). This note proves a reduction and an underdetermination result for the known inequalities; it does not decide the actual contact.

## Scalar reduction and the conditional cross term

The first grade of \(v_0\) dominates the second. Thus the graded shear \(\tau V\mapsto\kappa\) does not change the point, and the two terms in its exact split now depend on the independent completed real and imaginary records. In the actual old raw uniform tuple \(J=J_\mathrm{re}\times J_\mathrm{im}\) the compensator splits as
\[
 f=(T+N)\operatorname{Info}(J_\mathrm{re})
   \dotplus \big((T+N)\operatorname{Info}(J_\mathrm{im})\dotplus N\operatorname{Info}(H)\big).
\]
Here the imaginary part has actual \(c=C_{\rm lo}+5H+\mathrm{shift}(J_\mathrm{im})\). The orthogonal independent subcone decomposition eliminates the cross terms; the complete independent real seed \(K\bmod25\) makes the real contribution zero by the same full-norm noise rule. Consequently the remaining equality is exactly a scalar contact test on the old imaginary record, with the displayed second profile of \(v_0\). This is not a reduction to a resampled or independently placed complex value.

If the contact does hold, the published candidate \(w_0=\zeta_{v_0}\dotplus g\) is not just a generic opposite of \(u=\zeta_{(0,\mu b+Nd)}\); it also has zero generic pairing with \(a=Ny\). Indeed \(L(a)=0\) by the upper support tests (the \(d_i\) have zero first slot) and centered acuteness for the reverse inequality. Hence \(\langle a,g\rangle=-\langle a,\eta_0\rangle\). Equality at \(v_0\) likewise gives \(\langle\zeta_{v_0},g\rangle=-\langle\zeta_{v_0},\eta_0\rangle\). Thus both split the free line through \(\eta_0,g\), so
\(\langle a,\zeta_{v_0}\dotplus g\rangle=\langle a,\zeta_{v_0}\rangle+\langle a,g\rangle=0\),
using the common full-norm profiles for the final equality. The source [opposite/split identities][split] give the opposition and cancellation. The exact contact and a useful direct charge are distinct remaining requirements.

## The available contact inequalities cannot decide the scalar test

For \(s\le t\le9s/8\), let \(e_t\) indicate the first digit on the complete ratio-five interval \((t,5t]\), and set \(d_t=(0,b-e_t)\). The original mixed seed supplies each of these single windows, so the exact constant-majorant contacts include the sliding family. Use the same nonnegative profile domain dominated by multiples of \((b,b)\), with the ordinary profile \(L^2(d\mu/\mu)\) inner product. Define
\[
 L_+(q)=\inf_{s\le t\le9s/8} N\langle d_t,q\rangle .
\]
Let \(d_*=(0,b\,\mathbf1_{\mu>\mu_*})\), \(\mu_*=(3\sqrt{10}/4)s\), and define
\[
 L_-(q)=\min\{L_+(q),\,N\langle d_*,q\rangle\}.
\]
The two windows above the cutoff have total log mass \(\log5\), since the cutoff is inside the overlap and \(\log(5s/\mu_*)+\log((45/8)s/\mu_*)=\log5\). Every \(d_t\) has the same mass and squared norm, as does \(d_*\); these are support arrays, not required to be digit profiles. Thus both functionals are nonnegative, positively homogeneous, superadditive and \(N\sqrt{\log5}\)-Lipschitz. They are silent on pure first-slot profiles and the mixed \((b,e_t)\) for every \(t\), and attain \(TN\log5\) at each \(\eta_t=T(b,b)+N(b,e_t)\): the \(d_t\) term attains the infimum, and every competing \(d_{t'}\) or \(d_*\) has the required full \(b\)-mass and nonnegative \(e_t\)-contribution.

On \(v_0\) the first-digit \(c\) grade is decreasing in \(\mu\), so integrating it on a sliding interval of fixed log width is maximized at \(t=s\). Hence \(L_+(v_0)=l_0(v_0)\). Neither \(d_s\) nor \(d_*\) samples the \(N\)-bonus on \(I_0\setminus I_1\). Their ordinary support measures, counting both digit grades, are \(36s/8\) and \((85/8-3\sqrt{10}/2)s\), respectively. Therefore
\[
 L_+(v_0)-L_-(v_0)
 =Ns\left(\frac{49}{8}-\frac{3\sqrt{10}}2\right)>0.
\]
These are two comparison functionals with the stated calibrations, **not two realizations of the source pairing**. Thus no argument using just those inequalities, the pure first-slot silence and all sliding single-window contacts can decide the remaining exact equality.

A discriminating next test is the \(c\)-prefix \(b\,\mathbf1_{\mu\le\mu_*}\) on the literal old mixed \(25\times5\) box. It uses two digit grades although its total log mass is \(\log5\). If the joint nested-seed profile consisting of full \(b\) on the first slot and this prefix on the second had the required full norm, independent old translation would give the extra silence, and the same tight tangent bound would apply with \(d_*\), giving the explicit strict deficit for the actual pairing. The published [varied-depth criterion][criterion] in the form used here covers a single complete window in the scalar \(C_{\rm lo}\) input, not that two-grade prefix. We do not assume the additional silence, conclude nonopposition of the first candidate, or claim a charged upper.

Two independent checks on the actual-record reduction and on the comparison functionals. No Lean compilation claimed.

[split]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ForMathlib/CatZeroCone/Opposite.lean#L59-L85
[criterion]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Criterion.lean#L52-L83
