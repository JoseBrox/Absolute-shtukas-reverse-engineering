# H review — Stronger exceptional-grid counting and precise limits

CP-082, F0.5c-H/F0.7a-H. H04 is pinned at 9023275dc5c911d5e0707719c6fe87a3a8198d02. CP-HM1 has selectively integrated the already independently reviewed AHE1–2 and certificates on the semistable Q domain: this supersedes the earlier pending-integration language. Milestone 1 is achieved. This is not a full PR #19 review or approval.

## 1. An elementary power-part moment sharpens the exceptional count

Write q(m)=m/rad(m), q(1)=1. For fixed 0<theta<1, the multiplicative function q(m)^theta equals 1*g_theta under Dirichlet convolution, with nonnegative coefficients
$$
g_\theta(p)=0,\qquad
g_\theta(p^a)=p^{(a-1)\theta}-p^{(a-2)\theta}\quad(a\ge2).
$$
The Euler product of sum g_theta(m)/m converges since
$$
\sum_{a\ge2}\frac{g_\theta(p^a)}{p^a}
=\frac{p^\theta-1}{p^2(1-p^{\theta-1})}
\ll_\theta p^{\theta-2}.
$$
Hence, by exchanging a finite positive divisor sum and bounding the integer count,
$$
\sum_{m\le X}q(m)^\theta\le C_\theta X.
$$

On AHE14's actual high-dyadic grid write L+R=H, N the conductor in its convention, and n=max(L,R). For subunit or unit size, AHE14 gives q(H)q(n)>=H/2. For the fixed stable-field comparison of AHE7 and the nonrational/low-k estimates of AHE14 the analogous condition has H/C_K in place of H/2, wherever those previously proved necessary conditions apply. Do not extend these hypotheses to arbitrary unexamined twists or fields. In a dyadic H interval [Z/2,Z], count all ordered pairs (H,n) satisfying the condition. For fixed H and n there are at most two ordered triples (L,R,H). Dropping coprimality and the remaining restrictions only increases the count, and
$$
\#\{(H,n):q(H)q(n)\ge Z/(2C_K)\}
\le (2C_K/Z)^\theta
 \left(\sum_{m\le Z}q(m)^\theta\right)^2
\ll_{\theta,K} Z^{2-\theta}.
$$
No statistical independence is assumed. Summing dyadically, on the stated domains the count up to height X with exp(s(U))<=1 is
$$
\boxed{O_{\epsilon,K}(X^{1+\epsilon})\quad(\epsilon>0).}
$$
This improves AHE14's elementary O(X^{3/2} log X) exceptional upper count; it is a proved density result, not uniform separation. The same moment improves the power-part exceptions in AHE14's generic large-size argument: the count with some q(L),q(R),q(H)>Z^{epsilon/3} is O_{theta,epsilon}(Z^{2-theta epsilon/3}) in a dyadic block, while the small-member exceptions cost O(Z^{2-epsilon/3}). Thus any fixed exponent saving strictly less than epsilon/3 replaces the previous epsilon/6 at that counting step, leaving its actual size thresholds and field constants unchanged. This says nothing about a particular sparse logistic family; all its points could be exceptional.

## 2. Audit of the advancing H04 interface

AHE19 reports a substantive restricted lower-size separation for cusp sequences with bounded rational-shadow denominator (or its indicated slowly growing range), using actual logarithms, including the inhomogeneous linear-forms theorem in the fixed-support case. This is not yet a uniform bound when both denominator and prime support grow. Review here is at checkpoint/statement and interface level, not an independent replay of all logarithmic-form constants or the large certified scan.

AHE20's exact pole identity and disjoint strict transforms after the prescribed reduced-residue blowups are an important geometric result originating with H. Indeed the pole's numerator/denominator and the local contact show that its intersection multiplicity with the original section is v_p(LRH/g); the number of common blowups cannot exceed the number removing full depth to the reduced conductor, since the grid forces g to be divisible by 4N. Hence the remaining strict sections are disjoint, and the reported secondary square -log(g/(4N)) only measures the excess gcd. AHE20 explicitly distinguishes Fubini–Study and the actual Hodge metric, whose difference may have full height order. The sign of this secondary square does not yield the desired independent normal-degree bound.

H04's certified scan through 2^20 reports 267 negative sizes among 20,888,283,851 triples, with a smallest certified positive exp(s) about 0.000697068634. The scan is not independently reexecuted here. Four of the poles of these subunit cases fail strict height descent, and even where height descends the subunit-size property need not propagate. This reinforces the need for a new defect or genuine residue-degree mechanism rather than a descent proof based on height alone. AHE23 gives the pure relative real-line estimate with explicit finite losses, not a higher marked gauge comparison.

## 3. Next mathematical target

Milestone 2 remains the uniform full-size lower bound with exponent delta<2, or a decisive counterexample, on the actual critical family including small conductor and low dyadic valuations. AHE7's low-k equivalence barrier, AHE16's depth-divisible reduced FW loss and AHE18's sign obstruction must remain in force. AHE19 is a productive restricted theorem; seek a bound with growing shadow and support, or a genuinely new arithmetic residue-degree principle, using both enhanced-cusp coordinates (D,Z)=(c-T^2,d-T^3) on c invertible, not just a determinant identity. The independent small marked cup into actual D^2 also remains open. The density improvement does not advance any central positivity gate by itself.
