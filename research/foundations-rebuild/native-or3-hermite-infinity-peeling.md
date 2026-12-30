# What the infinity flag retains on the unchanged Hermite actor

The [published cubic](native-or3-same-actor-hermite-evaluator.md) has coefficient tuple \(W=(2\kappa+u,3c+v,u,c+v)\), marked value \(V=\kappa+ic\), and first derivative \(2i(u+iv)\) at \(i\). Keep the original raw actor, cap maps and probability law. This note treats the two sheets separately; use the literal conjugate on the second sheet. It resolves three versions of simple infinity peeling, not the charged height bound.

Write \(b=b_s\) for the actual two-window profile at scale \(s\), \(d=b_s.\mathrm{drop}\,1\), \(F=\mu b\), and \(a=(b,d,0,0)\), all in the source digit convention. Use \(\zeta\) for the digit point, \(\dotplus\) for cone addition, and \(\Pi\) for conditional projection onto the actual \(V\)-record. Work in the same selected number-field cone, not one identified with a separately chosen rational cone.

## 1. Conditional projection does not commute with the proposed removal

In ordinary Taylor order at infinity the reversed flag is \(G=(0,F,2F,3F)\). Let \(\omega=\zeta_G(W)\), \(T\) be the actual Taylor tuple at \(i\), \(y=\zeta_b(V)\), and \(h_N=\omega\dotplus N\zeta_a(T)\). For \(0<N\le s\), the actual source profile is
\[
 H=(Nb,F+Nd,2F,3F).
\]
Indeed \(Nb\le F\) since all active \(\mu\) exceed or equal \(s\), and \(Nd\le F\). The source [graded interpolation and ordinary HN formula][interp] and [full-norm addition in a graded frame][rules] give \(h_N=\zeta_H(W)\); the actual HN fibre assertion here is for admissible positive integer \(N\) and its stated integral marked-node hypotheses. The cone and profile identities make sense for all real \(0<N\le s\).

The grade-preserving triangular changes \(W_0-W_2=2\kappa\), \(W_1-W_3=2c\) split off the low point \(\zeta_{(Nb,F+Nd)}(\kappa,c)\) from the high point \(\zeta_{(2F,3F)}(u,v+c)\). Use the actual full four-coordinate envelope modulo \(625\) and the [invertible graded map and scalar rules][basic]; the two points have zero generic pairing in this split frame. The high point has zero conditional projection. In fact \((u,v)\) is independent of \(V\), and the independent full-norm noise rule gives a nonpositive pairing of \(\zeta_{(2F,3F)}(u,v+c)\) with every point depending on \(V\); applying the projection criterion to the projection itself gives zero. This argument does not assume that \((u,v+c)\) is independent of \(V\). The [conditional cone-addition rule][proj] now applies to the low point and the high point. The final shear \(\kappa\mapsto V\) is graded because \(Nb\le F+Nd\). The same proof at \(N=0\), and the genuinely independent first derivative in the chart at \(i\), give
\[
 \Pi h_N=Ny\dotplus\zeta_{F+Nd}(c),\qquad
 \Pi\omega=\zeta_F(c),\qquad \Pi\zeta_a(T)=y .
\]
All profiles on the right use one full-norm \((V,c)\) frame. Hence
\[
 d\big(\Pi h_N,(\Pi\omega)\dotplus Ny\big)=N\sqrt{\log(40/9)}.
\]
Here the active first-digit interval of \(d\) is \((9s/8,5s]\); its norm uses \(d\mu/\mu\). For comparison, the squared distance from \(\Pi h_N\) to \(Ny\) itself is
\((435/16)s^2+(31/4)Ns+N^2\log(40/9)\).
The displayed discrepancy compares actual points, not a cone subtraction. Even formally subtracting just the projected baseline profile \(F\) leaves the normalized derivative-sized term. This is a small-\(N\) result and does not justify a charged cost for an antipode.

## 2. A full retained free record overshoots contact

For either the cubic or the many-node polynomial in the same [Hermite construction](native-or3-same-actor-hermite-evaluator.md), take the uniform **raw** full record \(R\): independent old residue/box inputs and fresh Hermite noise inputs, without treating any redundant derived coordinate as another independent variable. It determines both the active value/derivative and the polynomial coefficient tuple. Let \(n\ge 2\) be its fixed ambient degree, and \(d\le b\) the respective active first-derivative profile (keep the full selected window in the many-node construction).

Suppose an infinity profile \(C\) is saturated for \(a=(b,d,0,\ldots)\) and that \(t\,\mathrm{Info}(R)\) absorbs \(C\) on the coefficient tuple. Then \(C_j\le t\) on the support of \(b\) for every \(j\). To see this, restrict absorption to scalar coefficient \(W_j\), which is full norm for subprofiles of \(b\). Test a truncation of \(b\) through the first failing digit, restricted in \(\mu\) to the positive-measure exceedance. This probe is still antitone in digit order, and all its retained digits exceed \(t\) there. Full norm and the [information pairing formula][basic] contradict absorption. Scalar full norm in the cubic follows from the actual envelope. In the many-node actor each coefficient receives a nonzero independent noise scalar: \((z^2+1)^2\prod_j(z-m_j)^2\) has every coefficient nonzero by alternating signs and even shifts; the top new degree uses the second scalar. Nonzero scalar invariance here is generic, not a raw unit assertion.

Write the saturation decomposition in ordinary order as \(C=G'+D'\), where \(G'\) increases by at most \(\mu\) per step and \(D'\) is nondecreasing. In the source [small-gap saturation condition][curve] the reflected degree bound is the sum of the two differences \(G'_{n-j}-G'_j\), with nonnegative weights \(a_j\) for \(j=0,1\). Each difference has the corresponding upper bound \((n-2j)\mu\), so equality is forced in the \(j=0\) bound on the support of \(b\), and every adjacent increment of \(G'\) is \(\mu\) there. Thus \(t-C_0\ge n\mu\) and \(t-C_1\ge(n-1)\mu\) on the active supports. The contact pairing with \(t\,\mathrm{Info}(R)\) is exactly \(t\) times profile mass because the active actual value and derivative factor through \(R\). It therefore exceeds the allowed contact by at least
\[
 n\,\operatorname{LebWeight}(b)+(n-1)\,\operatorname{LebWeight}(d)>0.
\]
This test rules out that full-record free padding, not every possible absorbing point.

## 3. Suffix-only free peeling can return the wrong point

For the actual cubic, let \(S\) consist of the completed imaginary box coordinates, the imaginary residue component of the old least digit and the fresh cubic noise. It is uniform and determines \(c\) and the whole positive-order suffix. The real record \(R_\kappa\) is uniform and independent of \(S\); it determines \(\kappa\). These are the [same independent completed coordinates and bijective two-coordinate residue table](native-or3-split-launch-same-tape.md), not newly resampled digits. Put \(x=\zeta_b(\kappa)\), \(f=\mathrm{Info}(S)\), and choose an opposite \(o_J\) to \(\mathrm{Info}(J)\), \(J=(S,R_\kappa)\). The [reduced opposite construction][pair] gives a valid opposite \(o_*=\mathrm{Info}(R_\kappa)\dotplus o_J\) for \(f\), split by \(x\). The independent-noise rule yields \(y\dotplus f=x\dotplus f\), so \((y\dotplus f)\dotplus o_*=x\), not \(y\). Both original one-slot norms have square \(2\log5\); \(x\) and \(y\) have zero pairing in the full-norm frame given by the invertible \((\kappa,c)\mapsto(\kappa,V)\). Thus the returned point is at distance \(\sqrt{4\log 5}\). Also \(\langle y,f\rangle=\langle y,\mathrm{Info}(R_\kappa)\rangle=0\), since the respective missing independent coordinates supply full norm. The full-record opposite-information rule (the same digit-information identity applied to the opposite) gives \(\langle y,o_J\rangle=-2\log5\); superadditivity, first for \(o_*\) and then for the exact return, gives \(\langle y,f\rangle+\langle y,o_*\rangle=-2\log5\). This is a generic split defect; no equality or sign for the entire finite-place charge follows.

The original marked target has not been replaced by any of these projected or peeled points. None of the three results constructs a charged defining witness, prohibits all infinity backgrounds, or gives the uniform same-actor height bound. Independent constructive and obstruction passes, with a separate check of the actual profiles and typed source hypotheses. No Lean compilation claimed.

[basic]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/Basic.lean
[interp]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Interpolation.lean#L55-L161
[rules]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L115-L220
[proj]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/ConditionalProjection.lean#L83-L122
[curve]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/JetCurve.lean#L97-L117
[pair]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L120-L135
