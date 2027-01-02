# The fixed inert mixed trace admits one old right, not both in one flat

**AP-007, 2 January 2027.** Independently checked on the actual named \(H_J\) denominator in the measured fixed-place model. This extends the [three-total test](AP-007-fixed-inert-total-right-meet-defect.md) across the mixed trace for one old right. It also gives an exact incompatibility for the two-right flat.

Let \(S>20\) be the admitted old inert parameter, with the original full residue depth and the same central variance slab. The cuts in the [symmetric setup](AP-007-symmetric-measured-residual-two-old-rights.md) are
\[
  H_J=(T_1)_\Omega+(T_1^\sigma)_\Omega+(T_2)_\Omega+(l_1)_\ell .
\]
Keep the original trace \(l_1\) and high right flags \(u,v\) with the two marked opposite readings. All contributions below are in the fixed-place model unless explicitly called generic.

## The trace is an actual mixed character, not another sheet

Write the original first-block coefficient as \(a+ib\). The actual read \(2a\) is uniform mod \(S^n\) on the original roster, because this roster is full at that depth and \(2\) is an \(S\)-unit. Apply [the native reduction formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/reduction-of-digit-filtrations-at-a-fixed-prime.tex#L194-L301) separately to this rational actor and to the Gaussian actor. Use the same factorial phase, with the period chosen even in both applications; the rational actor has trivial Frobenius so permits this choice. The shift of the low band \(x\mapsto S^3x\) uses the same component of the phase circle; the Gaussian sheet swaps and the rational trace does not. In the actual coefficient module the Gaussian rows are \(C_\pm=(1,\pm i)\). The character embedding of the rational trace is the transpose of the actual map \((a,b)\mapsto2a\), so its row is \(C_++C_-=(2,0)\), at shallow layer \(S^{n-1}\), with the original first-digit weight \(\gamma=x\mathbf1_{(1/2,3/2]}\). The [fixed module rules](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/reduction-of-digit-filtrations-at-a-fixed-prime.tex#L534-L582) give lengths on this same represented character module. No independent sampling of the rational trace and coefficient pair is introduced; no generic rescaling is used as a claim about their fixed residues.

Against a sorted diagonal positive profile the shallow trace line meets a step exactly when both first-axis weights reach that step. The intersection formula thus integrates the trace weight times the minimum of those two weights, with measure \(dx/x\). For any nonnegative combination
\[
  \alpha T_1+\beta T_1^\sigma+\chi T_2+\delta u
\]
on the trace support, the two first weights are \((\alpha+\beta)\gamma\) on the unraised sheet and \((\alpha+\beta)\gamma+\delta U_0\) on the raised sheet. The second block is disjoint. The minimum is \((\alpha+\beta)\gamma\), which gives the pairing \(\alpha+\beta\) because \(\int\gamma^2\,dx/x=1\). This is linear on the whole indicated flat, including the pure high direction, and is the [ordinary adjoining criterion](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2584-L2638). Thus the reduced trace adjoins to the totals and \(u\) on one compatible fixed flat.

## A strict defect for the full marked denominator against \(u_r\)

In the order \(T_1,T_1^\sigma,T_2,l_1\) the low Gram is identical generically and after fixed reduction, namely
\[
\begin{pmatrix}3&2&0&1\\2&3&0&1\\0&0&4&0\\1&1&0&1\end{pmatrix}.
\]
It is positive definite, of determinant \(12\). The fixed cross entries with \(u\) for the totals are nonnegative, with the first strictly positive by the earlier orbit calculation; the trace cross entry is zero. Generically all four cross entries are zero by disjoint spectral support. The high right has a nonzero component off the low support, so both full covariance matrices are positive definite. The lower event for the four low variables uses their original thresholds \(\Omega,\Omega,\Omega,\ell\).

The conditional Gaussian union of the four low upper cuts has identical rank before and after reduction, so the monotone inclusion of the sum of the individually reduced cuts in the reduction of \(H_J\) is equality in the model. In the meet of this union with \(u\ge r\), the difference is exactly the change in the joint lower CDF for the four low thresholds and \(r\). As in the three-total test, increasing the nonnegative cross entries with \(u\) under positive-definite covariance interpolation strictly increases this CDF; each derivative is the strictly positive integral of the Gaussian density on the corresponding two boundary planes. Integrate on the same positive central slab. Monotonicity then gives the strict canonical inclusion
\[
 (H_J\cap u_r)[S,1]\ \subsetneq\ H_J[S,1]\cap u_r[S,1].
\]
This is a full-denominator defect with **one** original right in the measured position.

## Why the same step does not handle both rights

The old opposite high rights raise separate sheets on the trace overlap. Each alone has zero product with the trace because the other first-axis weight is zero. The two diagonal high flags are compatible with each other, and giving both nonzero weight raises both first-axis weights. In particular
\[
 \langle \rho_S l_1,\rho_Su\dotplus\rho_Sv\rangle
   = \int\gamma\min(U_0^u,U_0^v)\,\frac{dx}{x}>0
\]
on the common overlap \(1<x\le3/2\), with the sum of the two separate products equal to zero. On each positive-measure component with both high first weights above the cut, the two separate intersections with the trace line are zero, while its intersection with their sum is the actual whole shallow line. Its coefficient length is one. This disproves adjoining the trace to the two-right fixed flat by the same joint pairing law. It does not disprove other ways of measuring the simultaneous meet, a nonsplit finite realization, or compatibility at the moving place.

No faithful finite stage or arithmetic metric is constructed here, no growth rate for the Smith defect is claimed, and no uniform height follows.
