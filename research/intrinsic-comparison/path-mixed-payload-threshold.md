# Combining ordinary payload and active incidence overlap

The [ordinary insertion](path-parity-payload-threshold.md) and [active overlap](path-active-overlap-threshold.md) may be present **simultaneously**. In their joint scope, a path of three standalone parity names still requires total normalized contamination
\[
              \epsilon_{\rm ordinary}+\epsilon_{\rm packet}>1/6750 .
\]
This strengthens treating the two individual restrictions as unrelated: mixing the two perturbations cannot do better than the pure ordinary upper bound at fixed total budget. This is not a sufficiency claim, nor does it cover changing the true flags or using resonant active amplitudes.

Use both models' hypotheses: centered literal-bit-orthogonal \(H_i\) supported only on ordinary rows, fixed CP267 nonresonant signed active amplitudes with original moved-axis values, individually split-preserving upward/reverse-dual transvections and their grade lane, and all the old norm/pair comparisons. A counted active packet has source-weight \(\epsilon_{\rm packet}\) if an overlap may delete one of its original spectral counts. The ordinary union is measured by \(\epsilon_{\rm ordinary}\). The median step still uses only the ordinary mass; active owning incidences are preserved, and the proof applies whenever the total is at most \(1/6750\).

In each amplitude-balance equation errors now add: ordinary rows may counterfeit a target or source grade, and active overlap may delete a true target or source grade. Use the same exact \(K,y,z\) prices, with the two bounds separately for their contributions (they need not have the same sign). The resulting phase inequality is
\[
  q^2\le (15\bar D+V_*)S/15
     \quad\text{when there is no active charge},\qquad
  |q|\le\sqrt{(15\bar D+V_*)S/15}+\delta
     \quad\text{in general},
\]
where
\[
 S=\frac{33}{1600}+\frac{1677}{800}\epsilon_{\rm ordinary}
                   +\frac25\epsilon_{\rm packet},\qquad
 \delta=\frac9{20}b_H\,\epsilon_{\rm packet}.
\]
Here \(V_*=\frac13\sum_{i<j}\|H_i+H_j\|^2\) is the true ordinary variance penalty. Indeed the ordinary phase Cauchy and added ordinary energy terms combine with \(V_*\) as before; active overlap has bounded amplitude and adds the linear phase term and its energy charge. The same-edge loss upper cap cannot increase on active overlap because the two affected grade gaps multiply as \(g^2-4p^2\delta_{\rm local}^2\), while ordinary \(H_i\) still increases the required variance loss. Completing the square in the positive part of \(q-\delta\) gives exactly the combined loss cap
\[
 F(S,\delta)=4Mp^2+Lp\delta+B\delta^2+
       \frac{S(Lp+2B\delta)^2}{4(15-BS)},\qquad
 M=3/128,\quad L=12-32M,\quad B=16+64M .
\]
All denominators are positive in the claimed budget range.

At fixed total \(\epsilon\), replace an amount \(t\) of ordinary insertion by active overlap. Then \(S\) falls at rate \(1677/800-2/5\), and \(\delta\) rises at rate \(c=(9/20)b_H\). The partial derivative ratio is
\[
 \frac{\partial_\delta F}{\partial_S F}=\frac{4(15-BS)}{Lp+2B\delta}
       \le\frac{60}{Lp_L}.
\]
The exact rational root/entropy box verifies \(60c<(1677/800-2/5)Lp_L\), so this substitution can only decrease the cap. Pure ordinary insertion already fails up to total \(1/6750\), proving the statement. The certificate `check_path_mixed_payload_threshold.py` checks the strict derivative comparison and reruns both underlying certificates.

