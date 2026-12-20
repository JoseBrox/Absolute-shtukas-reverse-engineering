# Finite forward-led near ties on the native signed comparison

**Result (outstanding, scoped).** On the same actual 912-coordinate quarter and repaired endpoint map as the [leading and inverse-led comparisons](sixteen-letter-max11-inverse-witness-paired-repair.md), all nine forward-led choices have explicit finite neighborhoods with repaired condition number less than \(499/500\) of the original. This holds with no bound on imbalance inside either retained pair, including arbitrarily near the sole zero pure forward corner. These are sufficient neighborhoods, not the full metric comparison.

Let \(A\) and \(B\) be the retained source and target pairs, and let \(p,x\) be their complementary modes. Write \(P_i>0,X_j>0\) for the corresponding **squared-norm Gram weights**. The two suppressed ratios are
\[
  \epsilon_P=\max_{i\in A}P_i/P_p,\qquad
  \epsilon_X=\max_{j\in B}X_x/X_j .
\]
Each table entry bounds both ratios; rows are source pairs \(A\) and columns target pairs \(B\).

| | \((-,0)\) | \((-,+)\) | \((0,+)\) |
| --- | ---: | ---: | ---: |
| \((-,0)\) | 0.0067800 | 0.0249494 | \(4.90170\cdot 10^{-37}\) |
| \((-,+)\) | 0.0040108 | 0.1188600 | 0.1535969 |
| \((0,+)\) | 0.0001540 | 0.0017130 | 0.0070887 |

## Why an unbalanced retained pair does not break the estimate

Use the published exact unweighted lower bounds \(l^F_{ij}\), \(l^I_{ji}\) on squared block operator norms, and upper bounds \(u^F_{ij}\), \(u^I_{ji}\) on the *repaired* squared block norms, using operator bounds forward and Hilbert–Schmidt bounds inverse. A forward block carries squared scale \(X_j/P_i\) and an inverse block the reciprocal. Write \(K\) for the already certified dominating factor for the leading forward \(A\times B\) rectangle. For the two hard cases use \(K=17/16\). In the other cases use the orthogonal sum of corrected blocks on the retained rectangle, each divided by its same-block old lower bound, and then the operator triangle inequality: \(K=1+t/10000\), with \(t\) the first positive integer whose square \((t/10000)^2\) strictly exceeds that sum.

Set \(V=\max_{i\in A,j\in B}(X_j/P_i)l^F_{ij}\). For an omitted source block going to \(j\in B\), compare to the retained block in that same target column with largest unweighted lower bound. This gives
\[
 (X_j/P_p)u^F_{pj}\ \le\ V\,\epsilon_P\,u^F_{pj}/\max_{i\in A}l^F_{ij}.
\]
The dual same-row argument works for an omitted target block. Their denominators are positive: every retained row and column has at least one nonzero old block, even if the pure \((-,+)\) corner vanishes. The doubly omitted block uses \(\epsilon_P\epsilon_X\) and the maximum retained lower bound. The squared norm of an operator with many orthogonal source and target blocks is bounded by the sum of their squared norms (row-wise Cauchy–Schwarz). Use the leading rectangle as **one** block and the remaining row, column and corner as its extensions. Let the forward bound on the squared ratio be
\[
 K^2+\epsilon_P\sum_{j\in B}\frac{u^F_{pj}}{\max_{i\in A}l^F_{ij}}
 +\epsilon_X\sum_{i\in A}\frac{u^F_{ix}}{\max_{j\in B}l^F_{ij}}
 +\epsilon_P\epsilon_X\frac{u^F_{px}}{\max_{i\in A,j\in B}l^F_{ij}}.
\]
For the inverse bound divide by the old projection \( (P_p/X_x)l^I_{xp}\). The four corresponding terms are
\[
 (u^I_{xp}+\epsilon_P\sum_{i\in A}u^I_{xi}
 +\epsilon_X\sum_{j\in B}u^I_{jp}
 +\epsilon_P\epsilon_X\sum_{j\in B,i\in A}u^I_{ji})/l^I_{xp}.
\]
The product of these two increasing rational bounds is less than \((499/500)^2\) at each table cap. The next grid point fails this envelope, not necessarily the actual comparison.

## Two strips in the exceptional case

For \(A=(-,0),B=(0,+)\), the lower inverse block \(X^-\to P^+\) is unusually small. This explains the tiny symmetric sufficient cap, not an actual obstruction to a wider neighborhood. Put \(\pi_i=P_i/P_+\), \(\chi_j=X_-/X_j\). For \(3\cdot10^{-34}\le r\le 1/2\), the same exact receipts imply:
- \(\pi_0=r,\ \pi_-\le r/100,\ \chi_0,\chi_+\le r/10^4\): ratio \(<189/200\);
- \(\chi_0=r,\ \chi_+\le r/100,\ \pi_-,\pi_0\le r/10^4\): ratio \(<997/1000\).

In the first strip normalize the inverse relative weight to \(P_+/X_-=1\) and divide by the old block \(X^-\to P^0\) with weight \(r\); in the second use \(X^0\to P^+\) with weight \(r\). After dividing by \(r\), each repaired inverse block has a coefficient times \(r^d\), where \(d\) is the number of retained indices in that block minus one. For each of the three possible exponents \(-1,0,1\) take the larger endpoint bound on the declared interval and use the forward formula with the actual asymmetric suppression caps. Thus neither statement extrapolates the bound to untested middle regimes.

The exact replay uses the same five immutable native inputs, still checks the integral inverse identities, and computes nine rational certificates and both strips. It also checks 36 configurations with each retained pair imbalanced by \(2^{200}\), using weighted **global** old projection maxima, not the matching comparison used in the theorem.

Run [the replay](sixteen-letter-forward-led-finite-near-ties.js) with the pinned conditioning checker and the five native data files in this order; omit the old `--paired-witness-step` flag, since the wrapper installs the correction itself:

```sh
node sixteen-letter-forward-led-finite-near-ties.js \
  sixteen-letter-eight-donor-actual-root-conditioning.js \
  sixteen-letter-eight-donor-complementary-transpose.js \
  sixteen-letter-eight-donor-integral-isomorphism.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-complementary-transpose.json
```

The [conditioning source pin](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-actual-root-conditioning.js) and its input blobs are checked before running.
