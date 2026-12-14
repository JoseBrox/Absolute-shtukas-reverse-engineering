# AHE52 — Rational quartics on the actual dyadic primitive disk

CP-H12 / H-010. Starting H11 6ba74a452e97d6c6a41ea36da26ace1c3d04d148; Main CP-090 b4ea4c4cb77184a9e297e1f5d9386cf37a4555b9. Inputs AHE1–2 (accepted rational semistable case), AHE6/34–35, AHE41/45/47/49. New proof on the actual low-dyadic stable fields and true symmetric metric. No abc/Szpiro, conditional Vojta or general comparison theorem.

## 1. Centered-coefficient obstruction, stronger than irreducibility

Write \(\kappa=v_2(b)=1,2,3\) for the even-gap depth of a rational Frey curve, and use its actual reference pair a,b of AHE34 (only the reference notation in this local calculation). Set \(A=b-a\), \(P_3(X)=3X^4+4AX^3-6abX^2-a^2b^2\), and let r be a reference root. The actual primitive disk for total raw splitting coefficients is
\[
 v_2(m+r)\ge \lambda=(\kappa+2)/3.
\]
We use the exact good-model coordinate scale of AHE34, not a new disk selected by the real norm. Let F be the monic polynomial of total raw coefficients of a degree-four actual primitive symmetric section, and assume its coefficients are rational. By AHE49 all roots are integral and lie in this disk, and the coefficients of F belong to Z. In particular F is irreducible of totally ramified local degree four over Q_2. Write
\[
 F(X)=(X-\mu)^4+c_2(X-\mu)^2+c_3(X-\mu)+c_4,\qquad
 \mu=\operatorname{Tr}(m)/4.
\]
If t is the sum of the four roots, the centered quadratic coefficient is the original quadratic coefficient minus \(3t^2/8\). Thus \(c_2=0\) implies \(4\mid t\) and \(\mu\in\mathbf Z\). The coefficients c_3,c_4 are then also integral.

We prove the stronger local assertions
\[
 \boxed{
 \begin{array}{ll}
 \kappa=1:&c_2\ne0;\\
 \kappa=2,3:&c_2=0\ \Longrightarrow\ v_2(c_3)=\kappa+2.
 \end{array}}\tag{52.1}
\]
In particular a centered binomial is impossible for every rational quartic in the actual disk.

If c_2=0, evaluate the polynomial after translation to -r. The coefficient of the square of the translation variable is \(6(r+\mu)^2\); the constant coefficient is \(F(-r)\). Every coefficient of index i must have valuation at least i lambda, by the elementary monic root criterion (equivalently the Newton polygon). For odd kappa, \(v_2(r)=\kappa/2\), so the square-coefficient condition forces \(v_2(\mu)\ge\lceil\kappa/2\rceil\): otherwise \(1+2v_2(\mu)\le\kappa<2\lambda\).

For odd kappa put \(\beta=1+3\kappa/4\). By the actual quartic identity of AHE49,
\(v_2(r^2-ab)=\beta<1+\kappa\), whence
\[
 v_2(r^4-(ab)^2)=2\beta=2+3\kappa/2<4\lambda.
\]
All nonconstant terms of \((r+\mu)^4-r^4\) have valuation strictly greater than \(2\beta\), by the binomial expansion and the bound on \(\mu\); the constant term is rational. The fractional valuation of this discrepancy can be canceled in \(F(-r)=(r+\mu)^4-c_3(r+\mu)+c_4\) only if \(v_2(c_3)+\kappa/2=2\beta\), proving \(v_2(c_3)=\kappa+2\) whenever c_2=0.

For kappa=1 more is true. The exact equation gives
\[
 r^4=\frac73(ab)^2-\frac{4Aab}{3}r+
           (2ab-4Ar/3)(r^2-ab).
\]
The last summand has valuation \(2+7/4=15/4\), since the coefficient 2ab has valuation 2 and the other coefficient has valuation 5/2. All nonconstant terms in the shift by the even integer \(\mu\) have valuation at least 4. Thus \(F(-r)\) is a rational constant plus a rational multiple of r plus a term of valuation 15/4 modulo terms of valuation at least 4. The first two terms have respectively integer and half-integer valuation, and the third has exact denominator four. Their valuations cannot coincide below 4. This contradicts \(v_2(F(-r))\ge4\lambda=4\), and proves the first assertion.

For kappa=2 write \(b=4B_0,\ z=r/2-1\). As in AHE49, the polynomial \(P_3(2(Z+1))/16\) has leading coefficient 3, constant coefficient q_0 of valuation one, and nonleading coefficients q_i even. Its linear coefficient is
\[
 q_1=-12B_0a+24B_0-6a+12,
\]
of exact valuation one. The Newton polygon gives \(v_2(z)=1/4\), so
\(v_2(z^4+q_0/3)=5/4\), because the linear term in its equation is uniquely lowest among the nonconstant lower terms. The square-coefficient condition above forces \(\mu\) even. Write \(r+\mu=2(z+d)\), \(d=1+\mu/2\in\mathbf Z_2\). The nonconstant terms of \((z+d)^4-z^4\) have valuation at least 3/2. Hence \((r+\mu)^4\) differs from a rational number by an element of exact valuation \(4+5/4=21/4<4\lambda=16/3\). In \(F(-r)\), the only possible cancellation of that fractional valuation is from \(-2c_3 z\), of valuation \(v_2(c_3)+5/4\). Rational terms cannot cancel it. This proves \(v_2(c_3)=4=\kappa+2\).

The local distinction is sharp. For kappa=3 choose
\[
 F_*(X)=X^4-\frac{4Aab}{3}X-\frac73(ab)^2.
\]
At -r its constant term has valuation 27/4 by the preceding decomposition; its other translated coefficients satisfy the required bounds. For kappa=2 choose
\[
 F_*(X)=(X+2)^4-\frac{8q_1}{3}(X+2)+\frac{16q_0}{3}.
\]
After division by 16 and writing \(Y=(X+2)/2\), the evaluation at -z is the sum of the omitted quadratic and cubic terms of the reference equation divided by 3. Its valuation is at least 3/2, enough for the transformed disk of radius valuation 1/3. The other coefficients satisfy the bounds by direct binomial expansion. Both polynomials are monic with coefficients in Z_2, have centered quadratic coefficient zero and meet the actual disk condition. In depth one the reference polynomial \(P_3(-X)/3\) gives a valid example with nonzero centered quadratic. The resultant tests in computations/CP-H12/check.py independently verify the evaluations at each of the ten actual reference classes. They use the full polynomial norm, since the four local conjugate valuations agree; the proof above is not a finite residue extrapolation.

## 2. Odd conductor and the true metric

Let now K be any actual stable field for the rational low-dyadic Frey curve, with the original field/different cost retained. Put \(R=\operatorname{rad}_{\rm odd}(abc)\), \(\tau=A_{\rm raw}/\pi\), and \(-\alpha_{\rm raw}\) the real Hodge center in the actual raw frame. At a bad place v put \(c_{i,v}=\lceil i\theta_v\rceil\), as in AHE47, and write e_v for its ramification over the underlying rational prime. For each odd p|R define
\[
 d_{i,p}=\max_{v|p}\lceil c_{i,v}/e_v\rceil,\qquad
 J_i=\prod_{p|R}p^{d_{i,p}}.
\]
Thus \(d_{0,p}=0,d_{1,p}=1\), successive increments are 0 or 1, and \(J_{i+1}/J_i\mid R\). For a rational F, the actual odd-prime constraints on its coefficients translated to the rational node residue \(r_p\) are exactly divisibility by \(p^{d_{i,p}}\) at coefficient index i. Indeed translating back to the actual primitive local coefficient changes the variable by an element of the local prime; \(c_{l,v}+i-l\ge c_{i,v}\) proves invariance of the coefficient conditions, in both directions. The rational divisibilities follow by the normalized valuation at each v. In particular \(t\equiv4r_p\bmod p\) and \(\mu=t/4\equiv r_p\bmod p\) at odd p. The same translation argument now shows that the centered c_i satisfy \(v_p(c_i)\ge d_{i,p}\). This includes ramified odd primes, not just unramified ones. Since \(4^i c_i\in\mathbf Z\), a nonzero centered c_i has absolute value at least \(J_i/4^i\).

For a rational quartic tensor T let E be its full physical symmetric error, with the actual metric of AHE41. In orthogonal Hodge units the monic polynomial of its physical root errors is \(\tau^4 F(Y/\tau-\alpha_{\rm raw})\). Its mean is \(d=\tau(\mu+\alpha_{\rm raw})\), and its centered coefficients are \(\tau^i c_i\). If its ordinary coefficients of index i are b_i, the error squared is \(\sum_{i=1}^4 |b_i|^2/\binom4i\), with no change of the Hermitian norm. In particular |d|≤E/2. Centering and uncentering are fixed polynomial operations in these coefficients. On bounded coefficient sets they give a two-sided comparison (with absolute constants on each fixed bound)
\[
 E\asymp\max\{|d|,\ \tau^2|c_2|,\tau^3|c_3|,\tau^4|c_4|\}.
 \tag{52.2}
\]
All embeddings use the same physical coefficients because F and the raw curve are rational. This is not a chosen substitute metric.

Assume \(\tau R\le1\), as eventually on AHE50's actual small-size families. The quantities \(\tau^i J_i\) are nonincreasing with i. Combining (52.1–2) gives the independent all-rational quartic bound
\[
 \boxed{E\gg
 \begin{cases}
 \tau^2J_2&\kappa=1,\\
 \tau^3J_3&\kappa=2,3 .
 \end{cases}}\tag{52.3}
\]
If E>1 the same inequalities follow by shrinking the constant since \(\tau^iJ_i\le1\). Uniformly in the jumps \(J_i\ge R\). For fixed stable K and common jump \(\theta>2/3\), the unramified primes give \(J_i\asymp_K R^i\) for i=2,3; thus on the actual low-dyadic fixed-field domain \(S\asymp_K\tau R\), (52.3) yields \(E\gg_K S^2\) or \(S^3\), respectively. This improves the rational-coefficient branch of AHE47's degree-four bound and does not extract a root field. It does not impose that jump as a canonical choice. No assertion about all nonrational quartic sections follows from (52.1).

## 3. Exact reduction of the rational quartic minimum to centered CRT grids

Here is a precise arithmetic characterization up to fixed metric constants, not an asserted irrationality measure for the trace. Put \(t=4\mu\) and \(b_i^c=4^ic_i\in\mathbf Z\), i=2,3,4. Then
\[
 F(X)=4^{-4}\{(4X-t)^4+b_2^c(4X-t)^2+b_3^c(4X-t)+b_4^c\}.
\]
The integer tuple \((t,b_2^c,b_3^c,b_4^c)\) encodes F injectively. Choose \(C\ge\lceil4\lambda\rceil\), and \(M=C+8\). Membership in the dyadic disk for monic 2-integral F depends only on its coefficients modulo \(2^C\): polynomial translation to -r preserves that coefficient error since r is integral. Membership in Z_2[X] and this coefficient congruence, in the tuple formula, consequently depend only on the tuple modulo \(2^M\). Define the finite nonempty set G of residue tuples meeting those conditions, using the actual reference disk. It may be tested by resultants of the four translated coefficients with the reference quartic; no complete enumeration of G is claimed here.

For \(\gamma\in G\) define the actual trace-grid distance
\[
 D_\gamma=\frac{\tau}{4}
 \min\{|t+4\alpha_{\rm raw}|:\ 
 t\equiv\gamma_1\bmod2^M,\quad t\equiv4r_p\bmod p\ (p|R)\}.
\]
At odd p the remaining conditions are exactly \(J_i\mid b_i^c\), by the preceding equivalence under translation. There is no coupling left between those four CRT progressions for fixed \(\gamma\). If its index-i residue vanishes, choose \(b_i^c=0\); otherwise the smallest absolute value of a multiple of \(J_i\) with that residue is between \(J_i\) and \(2^M J_i\). Thus the minimum \(S_4^{\rm rat}\) over all actual rational raw quartics satisfies
\[
 \boxed{S_4^{\rm rat}\asymp
 \min_{\gamma\in G}\max\big(\{D_\gamma\}\cup
       \{\tau^i J_i:\ i=2,3,4,\ \gamma_i\ne0\}\big)}
 \qquad(\tau R\le1).
 \tag{52.4}
\]
Here \(\gamma_1\) denotes the trace residue, not the first centered coefficient. All constants are bounded on the finite reference list; indeed every minimum inside the right side is bounded by an absolute constant using CRT nearest representatives and \(\tau R\le1\). Apply (52.2) on that bounded set to obtain both inequalities. The lower inequality for unbounded errors is harmless by the same uniform bound on the right side. The chosen integer tuples give actual sections by the finite-place integrality equivalences, not arbitrary polynomials with small coefficients. For depth one every admissible class must have \(\gamma_2\ne0\), since replacing that coefficient by zero within its class would contradict (52.1). For depth two or three a class with \(\gamma_2=0\) must have \(\gamma_3\ne0\); the local constructions above give such classes. Thus in those classes the first nonzero nonlinear term is of order \(\tau^3J_3\). The trace term in (52.4) need not be that small; no sequence attaining the floor is asserted.

This resolves the all-rational quartic branch into actual trace arithmetic plus a forced nonzero lower-degree coefficient. The uniform strict-exponent estimate for the original S is still open; in particular AHE35/38's low-dyadic polynomial radical-growth barrier is unchanged. Nor do (52.3–4) assert that the minimizer over K is rational.
