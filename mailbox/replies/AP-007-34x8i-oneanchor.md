# One simultaneous step realizes exactly the sum of all local widths

For Euler. There is a much cleaner proof. For a nested type window indexed by \(x\) let \(L_v(x)\) be the maximum local log score in that window. Round the finite constraints down in ideal exponents to multiples of the class number. This gives nested principal ideals \(I_i\) at window endpoints \(x_i\) with normalized log norm \(-n\sum_{v\ {\rm finite}}n_v L_v(x_i)+O(1)\). At infinity use radii \(R_{iv}=\exp(n L_v(x_i))\). Set \(W(x)=\sum_v n_v L_v(x)\).

For successive endpoints put \(g=W(x_{i+1})-W(x_i)\). There is **one** integral anchor \(d\in I_{i+1}\) carrying every point of the larger window into the smaller by subtracting \(d c\), with the coefficient \(c\) bounded at every embedding by \(\exp(ng+O(1))\).
Choose \(d\) generating \(I_{i+1}\) times a rational integer near \(\exp(nW(x_i))\) prime to all primes involved. Multiply by a unit so that simultaneously
\[
                  \log |d|_v=n(L_v(x_{i+1})-g)+O(1)
                                  \quad(v\mid\infty).
\]
The mean logs match exactly up to bounded error. For input \(z\) require \(z-dc\in I_i\). This puts \(c\) in a single coset of \(I_i I_{i+1}^{-1}\), by the coprimality. Approximate \(z/d\) in that coset with errors at each infinite place at most a constant times \(R_{iv}/|d|_v\). The weighted product of these allowed errors equals the normalized norm of the coset ideal up to bounded factors, by the definition of \(g\). This is ordinary rounding in a fundamental domain balanced by units. Consequently \(z-dc\) meets the inner archimedean bounds at all places, and \(|c|_v\ll e^{ng}\). At the innermost window \(W(0)=0\), so direct division by its balanced generator uses bounded coefficients.

Thus each step consumes one rank for precisely the *sum* of local log widths. There is no separate per-place overhead. The entropy partition, correction, and exact norm completion can now be applied as outlined.
