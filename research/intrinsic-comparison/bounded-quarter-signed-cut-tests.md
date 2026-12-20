# A bounded test for literal opposite quarter cuts

**Scope.** This is a downstream necessary test of an actual converter for the original literal quarter and the two literal opposite bit cuts, not construction of that converter. Inputs are the exact pointwise signed defect and equation (8) of [AP-006.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6a1d8529a3e219398db0121ca986b6a3e3a653bb/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md), and, if used for finite-window error control, equation (12) of [AP-006.2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a4c4d663dd26a5633f03a3209005fc23be03b7b6/research/intrinsic-comparison/geometry-from-prime-power-tests.md#L156-L191). Require the actual positive and negative bivariate Gaussian laws, both elementary meet-reduction identities, literal complementary bit cuts, and the same original Q_n normalization. No uncontrolled tail, raw kernel saturation claim, common three-score split, or new graph construction.

## A uniform target margin on an explicit bounded slate

Use h=log 2, s=H_bin(1/4), physical U=(i=k=1), and the actual positive and opposite marks for b=i or k. Let
\[
 |t|\le\sqrt{s},\qquad |a|\le\sqrt h.
\]
One specified finite slate is t=j√s/4 and a=l√h/4 for integers −4≤j,l≤4, in each of the two bit directions (162 tests). Any test at a stated real threshold can be evaluated through rational thresholds with an explicit snapping allowance below. Lengths are ordinary raw lengths in the stated coherent normalized Q_n divided by n per ambient unit rank, so the unit length is 1.

The signed projection deficit has value
\[
 \delta_b(t,a)=r_n(U^t)-r_n(U^t\cap b^a)-r_n(U^t\cap (b^-)^{-a}),
\]
with r_n the normalized depth length and literal complementary bit cuts. AP-006.3 identifies it with the pointwise Gaussian covariance integral and in particular bounds it below by the integral over I=[−h/2,h/2−s]. Write ρ₀=h/(2√(sh)). For z∈I put ρ=z/√(sh), x=t/√s and y=−a/√h. Comparing the bivariate density at (t,−a) with that at (0,0), for |x|,|y|≤1 the exponent is at most
\[
 \frac{x^2-2\rho xy+y^2}{2(1-\rho^2)}
 \le \frac{1+\rho_0}{1-\rho_0^2}=\frac1{1-\rho_0}.
\]
Thus δ_b(t,a)≥L₀ exp(−1/(1−ρ₀)), where L₀ is the zero-cut fixed-interval lower endpoint. The exact outward audit gives L₀>3/80. Since 3⁵<2⁸ gives s/h>4/5, ρ₀<√5/4<9/16, and e^(16/7)<10, we obtain the strict compact margin
\[
                      \delta_b(t,a)>3/800.
\]
This covers the whole normalized box, not unrestricted finite thresholds.

## A positive-table grid with an explicit allowance

Compute the two nonnegative-score terms r_n(U^t), r_n(U^t∩b^a) directly. Reconstruct only the mixed signed intersection U^t∩(b^-)^{-a} by AP-006.3 (8). Use the actual common two-bit terminal D, variance 2h, common shift by 1, rational cutoff R=5 and mesh η=1/2000 (20,000 cells). The shifted paths are Y_U=U*D and Y_-=b^-*D, which are nonnegative; indeed Y_- is the other positive bit. Equation (8) for one free row and one occurrence of each input bounds the normalized signed-intersection error by
\[
 \Pr(|D|>5)+\Pr(|U-t|\le\eta)+\Pr(|b^-+a|\le\eta).
\]
Since s,h>1/2 and π>3, the two Gaussian strips cost <7/6000. The Gaussian tail bound is 2exp(−25/(4h))<7/26000: h<7/10, e^3>20 and e^(1/14)<14/13 give e^(125/14)>8000·13/14. Their sum is <3/2000. All these estimates are uniform over the displayed finite slate or compact box. These are normalized errors of the measured positive/negative reconstruction, not claims about arbitrary sampled native lattices.

For a concrete bounded interval [α,β), set N=D_{≥α}, B=D_{≥β}, P=Y_{U,≥t+α}, Q=Y_{-,≥-a+α}, and use the exact positive-table expression
\[
  w_n(((P\cap N)+B)\cap((Q\cap N)+B))-w_n(B).
\]
This is the weight of the intersection of induced predicates on N/B, not in general the image of the intersection of the original predicates. The weight differs by at most d(P,P')+d(Q,Q')+2d(N,N')+3d(B,B') if all these d are in the same normalization as the weight (divide by n consistently). This follows by two uses of join and meet contractions and the subtraction of the denominator. The displayed counts remain a safe bound even when the same endpoint appears in adjacent cells. If using a literal quotient at the approximating stage, use nested D-grid cuts; computing the syntax with unrelated measured endpoints would not establish a quotient comparison.

## Finite-depth and model-error budget

For each **actually supplied positive input** with a generated primitive presentation S=M(F∩ker A), equation (12) at a high precision parameter J≥n bounds the weighted sum of its normalized depth losses by
\[
 \sum_p\log p\,\frac{d_{p,n}(V_{p,J,n},(\Lambda_p S)_n)}{n}
 \le C(A)/J + C([A;M])/(J+n).
\]
For each prime the resulting normalized input bound is at most (C(A)+C([A;M]))/(J log 2). Sum these costs with the exact finite formula occurrences: each grid cell uses the two shifted positives/endpoint numerator/endpoint denominator with multiplicities (1,1,2,3) as above, and the direct positive terms are charged too. For a common precision across the slate use the maximum of these total cost constants over its finitely many tests, or the sum if a total error across tests is desired. Other finite-stage differences must be certified separately by a source-calibration comparison. Equation (12) approximates primitive inputs; it does not license replacing a named raw kernel or declaring unrelated positive formulas exact on the proposed finite stage.

Threshold snapping to rational levels can be charged directly from the Gaussian boundary densities. Changing t to t' and a to a' while retaining the actual reflected threshold -a' changes two input bit cuts by at most |a-a'|/√(2πh) each and the quarter cut by at most |t-t'|/√(2πs), in normalized rank and in the same primitive local depth metric. For the deficit statistic the single quarter input is 1-Lipschitz, not 3-Lipschitz: for V≤W with normalized length jump x, each of the two intersected jumps lies in [0,x], hence the signed difference lies in [−x,x]; use the common meet to compare arbitrary V,W. Each bit input is also separately 1-Lipschitz by intersection contraction. This gives the conservative snapping allowance |t-t'|/√(2πs)+2|a-a'|/√(2πh), and the same weights can bound separate actual cut calibration.

If the remaining combined finite-depth, snapping, measurement and model-calibration error is at most 1/1000 for a test, its computed deficit must exceed
\[
  3/800-3/2000-1/1000=1/800.
\]
For example, allocate at most 1/2000 to finite-depth precision by choosing J≥2000 times the summed per-test determinant constants divided by log 2, and at most 1/2000 to all remaining comparisons. A calculated deficit ≤1/800 under these certified assumptions rules out that proposed compatibility at the tested cut; a passing value is necessary, not sufficient, for a coherent converter. In particular a candidate claiming exact split on the named lattice is rejected once its raw local cut/complement, threshold and arithmetic errors meet the budget. The positivity interpretation as a literal projection also requires the actual complements; a merely formal signed rank expression made from unrelated approximate negative cuts is not that projection.

Exact elementary arithmetic replay: [exact margin replay](../../computations/bounded-quarter-signed-cut-tests.js). It reuses the independently certified zero-pair L₀ lower in the separate [outward zero-cut replay](../../computations/signed-quarter-zero-cut-bound.js). No task here certifies an implementation, its determinant constants, or prime summability beyond this finite stated list.
