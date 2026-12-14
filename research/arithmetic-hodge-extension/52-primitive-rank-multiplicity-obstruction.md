# AHE69 — Primitive-rank multiplicities and the remaining Pell radical obstruction

CP-H17 / H-014. Main CP-094 5424fb5f2cf12c26c53321631d9df8d22c049423, H16 104c0488026c39d1c48fc14a76a2a2913e5c1e24. Inputs the actual low-dyadic stable fields and true full-size order AHE34–35/38/62, the Pell support AHE36/39 and AHE58 trace scope. New exact arithmetic reduction, and a separately attributed consequence of a recent general radical estimate. No new proof of weak abc or presumed target inequality.

## 1. Exact primitive-prime-power decomposition

Write epsilon=3+2 sqrt(2), X_n+Y_n sqrt(2)=epsilon^n, U_m=Y_m/2. For every odd prime p let r(p) be the order of epsilon^2 in the norm-one group of the quadratic residue algebra F_p[sqrt(2)]. Thus r(p)|p-(2/p), and p divides U_m exactly when r(p)|m. Put
\[
 w(p)=v_p(U_{r(p)}),\qquad
 V_m=\prod_{\substack{p\ {\rm odd}\\r(p)=m}}p^{w(p)},\qquad
 R_m^{\rm prim}=\operatorname{rad}(V_m).
\]
The products are finite: every prime of rank m divides the nonzero integer U_m. In particular V_1=1. The standard odd-prime binomial lifting in the unramified quadratic algebra gives
\[
 v_p(U_{r(p)u})=w(p)+v_p(u).
\]
Indeed epsilon^(2r(p))-1 has the same normalized valuation as U_{r(p)} (the other factors are local units), and lifting powers of this principal unit gives the stated equality, including at the split odd primes. Also v_2(U_m)=v_2(m) by the odd-power and doubling argument of AHE36.

For m>1 define the positive rational cyclotomic factor \(C_m=\prod_{d|m}U_d^{\mu(m/d)}\). Möbius inversion of the displayed valuations shows that it is an integer, and for odd p its valuation is w(p) when m=r(p), is one when m=r(p)p^a with a>=1, and zero otherwise. To check the second assertion, when r(p)|m reduce to the divisor sum of v_p(t) for t|m/r(p); its Möbius transform is the indicator of positive p-powers. The constant w(p) contributes only when m/r(p)=1. At 2 the transform is one on powers of 2 and zero otherwise. Thus C_m/V_m is squarefree supported on primes dividing m, and
\[
 \log C_m=\phi(m)\log\epsilon+
       \sum_{d|m}\mu(m/d)\log(1-\epsilon^{-2d})
       =\phi(m)\log\epsilon+O(1),
\]
with absolute error, since the absolute values of the last terms have a summable series over all positive d. The denominator epsilon-epsilon^-1 cancels in the divisor sum for m>1. We get
\[
 \boxed{\log V_m=\phi(m)\log\epsilon+O(1+\log m)\quad(m>1).}       \tag{69.1}
\]
No factorization of large terms or hypothesis about their multiplicities is used.

For the actual odd-index Pell Frey family L=1, R_gap=2Y_n^2, H=X_n^2, let R_n=rad_odd(X_nY_n). Because Y_{2n}=2X_nY_n, U_{2n}=X_nY_n. Exactly
\[
 R_n=\prod_{m|2n} R_m^{\rm prim}.
\]
Moreover the log of the primitive-power product \(\prod_{m|2n}V_m\) differs from \(\log U_{2n}\) by at most \(\log(2n)\): the omitted extra powers are precisely the odd p-powers \(p^{v_p(2n)}\) at primes already in the support, together with the actual power of 2. Hence, uniformly for odd n,
\[
 \boxed{\sum_{m|2n}\log V_m=2n\log\epsilon+O(\log(2n)).}           \tag{69.2}
\]
This slightly sharper total error also follows directly from LTE, rather than summing the errors in (69.1).

## 2. Exact obstruction in terms of bounded-multiplicity primitive mass

For an integer B>=1 define
\[
 W_{n,B}=\sum_{m|2n}\ \sum_{\substack{r(p)=m,\ p\ {\rm odd}\\w(p)\le B}}
                  w(p)\log p .
\]
This is the actual logarithmic mass of the primitive primes of bounded exponent in their primitive Lucas term, *not* the bounded-exponent part of the final \(U_{2n}\); the latter would be changed by the exact LTE factors at primes of n. Distinct ranks have disjoint prime supports. Consequently
\[
 \frac{W_{n,B}}{B}\le\log R_n
 \le W_{n,B}+\frac{1}{B+1}\sum_{m|2n}\log V_m.                   \tag{69.3}
\]
The lower follows by discarding all the other primes and dividing the exponent bound. For the upper, the bounded-exponent part contributes at most W_{n,B}, and every other exponent is at least B+1.

On the one actual fixed stable reference field of AHE62 (or the earlier fixed depth-three class), AHE35 gives \(2h_F+s=\log R_n+O_K(1)\), and \(h_F=n\log\epsilon+O(\log(2n))\). Thus along any sequence of odd n tending to infinity the following are equivalent:
\[
 \boxed{
 \frac{2h_F+s}{h_F}\longrightarrow0
 \quad\Longleftrightarrow\quad
 \frac{\log R_n}{n}\longrightarrow0
 \quad\Longleftrightarrow\quad
 \frac{W_{n,B}}n\longrightarrow0\ \text{for every fixed }B .}     \tag{69.4}
\]
For the last implication use (69.3), take limsup at fixed B, then let B tend to infinity. Conversely if bounded exponents carry a fixed positive fraction of primitive log mass (for one fixed B) then (69.3) gives an actual strict exponent below two for the full size along that domain, even if Z_n is large enough that AHE58's logarithmic approximation estimate is ineffective. The uniform critical lower size on these Pell curves would follow from a uniform such positive fraction. We have not proved that fraction exists. On a given odd-index sequence failure of a fixed strict exponent means there is a subsequence with the limit zero on the left of (69.4); this distinction avoids falsely asserting a full limit on every bad family.

The obstruction is rank-local on the natural prime-power-index families. Write n=n_0 q^j with n_0 fixed odd, q an odd prime not dividing n_0 (absorb any fixed q-power into j). Let m=d q^{j-a} with d|2n_0 and fixed a>=0. For all sufficiently large j,
\[
 \phi(m)/n=\phi(d)(q-1)q^{-a-1}/n_0>0.
\]
Let \(W^{\rm prim}_{m,B}\) be the inner sum of W_{n,B} at rank m. Along any subsequence j->infinity, \(\log R_n/n\to0\) is equivalent to
\[
 W^{\rm prim}_{d q^{j-a},B}/\log V_{d q^{j-a}}\to0
       \quad\text{for every fixed }d|2n_0,\ a\ge0,\ B\ge1.       \tag{69.5}
\]
Necessity follows from (69.1), (69.3). For sufficiency, retain finitely many top layers a<=A. By the hypothesis their bounded-multiplicity mass is o(n). All the remaining layers together have log mass at most
\(\log\epsilon\sum_{m|2n_0q^{j-A-1}}\phi(m)+o(n)
 =2n q^{-A-1}\log\epsilon+o(n)\).
The error is uniform for fixed A by (69.1) or (69.2); then let A tend to infinity. Apply (69.4). This isolates the obstruction in *every* fixed top cyclotomic layer of the actual Pell sequence rather than treating a large total power part as an unconstrained integer.

The exceptional multiplicities are the corresponding Pell-Wieferich phenomenon: since r(p)|p-(2/p) and p does not divide that quotient, \(w(p)=v_p(U_{p-(2/p)})\). Thus \(w(p)>1\) iff \(\epsilon^{2(p-(2/p))}\equiv1\bmod p^2\) in the unramified quadratic algebra; higher w(p) require the corresponding higher congruence. A critical-size countersequence on the charge-inclusive Pell family would have to concentrate its top primitive cyclotomic log mass on primes of arbitrarily high such multiplicities, in the precise limit sense (69.4–5). This is an exact necessary and sufficient obstruction, not a proof that such concentration can or cannot occur. It provides a more specific arithmetic target than repeating the previous shallow-power-part hypothesis. We do not assert the infinitude or finiteness of any of these exceptional prime sets.

## 3. Separate attributed general lower gain with explicit field charges

For completeness the new general radical bound in H. Pasten, *A bound related to the abc conjecture*, arXiv:2612.02284v1, Theorem 1.1, p.1 (posted December 1, 2026), states that coprime positive a+b=c with radical R_all satisfy \(\log\log c\ll\log R_{\rm all}/\log\log R_{\rm all}\). The original PDF statement and the proof's final pages 5–6 were inspected. This is a recent preprint; we use its stated theorem as a named input, not a new independent certification of its proof or an established proof of weak abc. No conclusion of the December OpenAI arithmetic-tensor or abc manuscripts is used.

Set H=c, L=log H, u=log L, v=log R_all. The quoted theorem implies v>=c_0 u log u for sufficiently large H: first v>=u/C, then substitute log v>=log u-log C back into u<=C v/log v. For any actual low-dyadic (kappa=1,2,3) rational Frey triple stabilized over a field K on the hypotheses of AHE30/34/38, the no-rational-coefficient test applies. AHE30 gives \(2h_F+s\ge\log R_{\rm odd}-2\log\operatorname{rd}(K)-O(1)\); the short-basis trace bound AHE38 gives the parallel charge \(\log\operatorname{rd}(K)+2\log[K:\mathbf Q]\). Their constants are absolute here, including the bounded dyadic scale and pi. Since R_all=2R_odd and h_F=1/2 log H+O(log log(2H)), we obtain the following *corollary of that cited preprint*, not an independent radical theorem:
\[
 \boxed{2h_F+s\ \ge\
 c_1\log h_F\,\log\log h_F-
 \min\{2\log\operatorname{rd}(K),\
          \log\operatorname{rd}(K)+2\log[K:\mathbf Q]\}-O(1).}    \tag{69.6}
\]
The same transfer is valid for actual high-dyadic nonrational admissible coefficients, not for an unrestricted rational minimizing coefficient there. At fixed K this gives a uniform sublinear lower gain on *all* low-dyadic rational triples, not only the cusp or support-closed sequences. It retains an explicit varying-field charge. Earlier published subexponential bounds on the cusp/smooth-gap domains in AHE62 can be stronger there; (69.6) does not supersede them. Using the classical Stewart–Yu bound cited in Pasten's introduction in place of the new theorem gives the weaker previously available logarithmic gain. None of these input bounds supplies a fixed positive fraction of log H.

The new decomposition and obstruction (69.1–5) are independent of this recent theorem. Exact checks verify the odd-prime ranks and LTE and the cyclotomic valuations for small actual Lucas products; no large Pell factorization or empirical extrapolation. Uniform polynomial radical growth and the corresponding strict lower exponent for S remain open. No original higher marked comparison or free field enlargement inferred.
