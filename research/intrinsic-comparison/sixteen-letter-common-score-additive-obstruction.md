# An obstruction to additive scores with a common nonquarter coordinate

The [native four-cell comparison](sixteen-letter-four-cell-native-complete.md) recovers the full Gaussian pair and the three nonquarter cells have the same first-coordinate law. This does not allow those three cells to be represented by signed sums of two fixed site contributions on one common private probability space with the same first-coordinate random variable. A fixed rectangular cut detects the obstruction.

Write \(H=--\), \(M_1=-+\), \(M_2=+-\), and \(Q=++\). The argument uses only the following facts: the four cells have probability \(1/4\); \(X\) has the same normalized law on \(H,M_1,M_2\); \(Q\) is supported on \(Y\ge0\); and the unconditional pair \((X,Y)\) is standard bivariate normal with correlation \(0<\rho<1\). In particular, the argument does not depend on the precise allocation of the Gaussian density to the mixed cells.

## A necessary inequality for the common-coordinate representation

Let \(A_a,A_b,B_a,B_b\ge0\) have arbitrary joint law. A negative site contributes \(-A_i\) and a positive site contributes \(B_i\). Put
\[
 V_H=-\frac{A_a+A_b}{\sqrt2},\qquad
 V_{M_1}=\frac{-A_a+B_b}{\sqrt2},\qquad
 V_{M_2}=\frac{B_a-A_b}{\sqrt2}.
\]
Then \(V_{M_1}+V_{M_2}\ge V_H\) pointwise. Let \(X_*\) be any single first coordinate on this probability space; it may depend on all four magnitudes and any other data. A representation requires that each pair \((X_*,V_s)\) have the law of \((X,Y)\) conditional on its designated cell \(s\). Neither independence nor exchangeability of the four magnitudes is required.

The same necessary inequality holds in a different setting. On an actual triangle with signs \(--+\), an exact simultaneous copy of the three literal second-coordinate sums is supported where the two mixed sums add to at least the negative sum: the difference is twice the nonnegative site contribution, with the same scaling. If the three edges are also required to have the *identical random value* of the first coordinate, the argument below applies irrespective of how those second coordinates were constructed. Having the same first-coordinate *distribution* on the three edges does not suffice for this obstruction.

## A rectangle separating the three laws

Let \(I=(-T-1,-T)\), \(L=\rho T\), and \(J=(-5L/4,-3L/4)\). If \(x\in I\), the conditional law of \(Y\) is \(N(\rho x,1-\rho^2)\), and its mean has distance at least \(L/4-\rho\) from both endpoints of \(J\) for \(T>4\). For all sufficiently large fixed \(T\), uniformly on \(I\) its mass outside \(J\) is below \(1/16\) and its mass on \(Y\ge0\) is below \(1/4\). Write \(m_s(x)\) for the conditional probability of cell \(s\) given \(X=x\). Equality of the three normalized first-coordinate laws gives
\[
 m_H(x)=m_{M_1}(x)=m_{M_2}(x)
 =\tfrac13(1-m_Q(x))>\tfrac14
\]
for almost every \(x\in I\). Each of the three conditional probabilities of \(Y\in J\), on its own cell and \(X=x\), is therefore strictly greater than \(1-(1/16)/(1/4)=3/4\). This remains true when conditioning instead on \(X\in I\), an event of positive probability on each cell.

In the proposed representation, no point can have all three \(V_s\) in \(J\). Two mixed values in \(J\) sum to less than \(-3L/2\), whereas a negative value in \(J\) is larger than \(-5L/4\). Conditional on the single event \(X_*\in I\), the sum of the three probabilities of \(V_s\in J\) is consequently at most \(2\). The prescribed native laws give a sum greater than \(9/4\), a contradiction.

All interval endpoints have zero mass in the target laws, because each cell submeasure is dominated by the full Gaussian law. The same fixed rectangle excludes weak convergence of proposed finite representations to the three conditional native laws; convergence of moments is not needed. If convergence is asserted only for the full law, pass to a common weakly convergent subsequence of the four cell submeasures. Their masses, common first-coordinate law on the three nonquarter cells, and the closed support \(Y\ge0\) on \(Q\) pass to the limit. The limit again contradicts the rectangle bound.

## What remains possible

This excludes the indicated common-coordinate additive rule and the stronger, identical-coordinate triangle requirement with all three literal sums recovered jointly. It does not exclude distinct first-coordinate values on overlapping edges, nonadditive assignments that retain selected inequalities rather than the whole literal joint law, or the [original negative-cell joint comparison](sixteen-letter-overlap-negative-cell-surrogates.md) with its separate treatment of mixed cells. Nor does it change the complete native two-score result for a single edge.

A [different three-word test](sixteen-letter-outside-sign-dependence.md) does not assume additive site scores. It instead shows that preserving selected negative-edge scores when an outside sign changes is incompatible with the required native first-score laws and opposite products.

The arbitrary-coupling obstruction is from Boltzmann's comparison; the fixed-cut strengthening and independent check are due to the two marked-index Ultra workers.
