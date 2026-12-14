# AHE62 — Charged Pell deficit and growing-rank radical growth

CP-H15 / H-013. H14 start dedf6905298977657652795bdc0dfd0bd0dfc3ef; Main CP-093 9603129d23deab9d32995ed745fe58d7094222dd. Inputs the actual low-dyadic stable coordinate calculation AHE34–35, AHE36/39 primitive-order argument, and AHE58 trace scope. New unconditional lower-size gains without the shallow-power-part hypothesis. No fixed strict exponent below two is claimed.

## 1. A fixed depth-three reference field with a much smaller explicit cost

Use the actual Pell triples
\[
 X_n+Y_n\sqrt2=(3+2\sqrt2)^n,\qquad
 L=1,\quad R_{\rm gap}=2Y_n^2,\quad H=X_n^2,\quad n\ {\rm odd}.
\]
Thus signed \(a=-1,b=-2Y_n^2\), and \(v_2(Y_n)=1,\ v_2(b)=3\) as in AHE36. In the actual AHE34 good-model construction replace the representative (15,8) by the congruent pair \((a_0,b_0)=(-1,-8)\) modulo 16. The proof of AHE34 works verbatim for this representative: the perturbations of A=b-a and B=-ab are divisible by 16, and the good model obtained from the reference has \(v_2(u^2)=5/3\), uniformly at every dyadic embedding.

With \(\rho=3r,\ U=3u\), the actual two monic equations are
\[
 P(\rho)=0,\quad U^6=C(\rho),\qquad
 P(X)=X^4-28X^3-144X^2-1728,\quad
 C(X)=108X^3-2268X^2-7776X.
\]
Here r is a reference flex abscissa and \(u^6=4F(r)\) as in AHE34. Their exact polynomial discriminant and resultant are
\[
 \operatorname{disc}P=-2^{20}3^{17},\qquad
 \operatorname{Res}(P,C)=-2^{20}3^{29}.
\]
They are independently checked by integer Sylvester determinants. A monic integral minimal factor of P has discriminant dividing the full polynomial discriminant, and \(C(\rho)\) is a unit outside 2 and 3. The relative polynomial \(X^6-C(\rho)\) has unit discriminant outside those primes. Hence the actual fixed field \(K=\mathbf Q(\rho,U)\) has degree at most 24 and is unramified outside 2 and 3. This does not require either monic polynomial to be irreducible. At every odd prime the original rational curve already has good or multiplicative reduction, preserved under this extension.

For clarity a standard local different bound gives a considerably smaller root-discriminant estimate than the raw polynomial bound. For a finite local extension of \(\mathbf Q_p\) of ramification index e, pass to its maximal unramified subfield and use a uniformizer with Eisenstein polynomial of degree e. The different exponent in extension units is the valuation of its derivative. The nonzero derivative terms have distinct valuations modulo e (their powers of the uniformizer are distinct); hence this valuation is at most that of its leading term, \(e\,v_p(e)+e-1\). Thus the normalized discriminant exponent is at most \(v_p(e)+1-1/e\). In the present field e≤24, so averaging over all completions yields
\[
 \boxed{[K:\mathbf Q]\le24,\qquad \operatorname{rd}(K)<2^5 3^3=864.} \tag{62.1}
\]
This is a certified upper bound, not a maximal-order discriminant calculation. It uses only tame support information and the general different bound including wild primes. We choose this fixed reference field once for all the odd-index Pell curves. No uncharged compositum with a different reference field is used.

## 2. A closed odd seed with an additional exact square-prime gain

Put \(\epsilon=3+2\sqrt2,\ R_n=\operatorname{rad}_{\rm odd}(X_nY_n)\) and \(Z_n=X_nY_n/(2R_n)\). AHE39's seed squares \(13^2\mid Y_7\) and \(31^2\mid Y_{15}\) are supplemented by the following direct modular certificate:
\[
 p_*=1546463\ \text{is prime},\qquad
 \epsilon^{773231}\equiv1\pmod {p_*^2}
 \quad\text{in }(\mathbf Z/p_*^2)[\sqrt2].
\]
In particular \(p_*^2\mid Y_{773231}\). We do not claim a new discovery of this Pell-Wieferich prime or need any hypothesis on the number of such primes. The exact check uses trial-division primality and binary power in the two-dimensional algebra.

The following odd seed closes the ranks of apparition:
\[
 n_9=3^3\cdot5\cdot7\cdot13\cdot53\cdot743\cdot1487\cdot77323\cdot773231
     =43009932947869241773965.
\]
All nine prime factors are certified prime. For verification the orders of \(\epsilon^2\) in the norm-one group of the corresponding quadratic residue algebra are
\[
\begin{array}{c|rrrrrrrrr}
p&3&5&7&13&53&743&1487&77323&773231\\
\operatorname{ord}(\epsilon^2)&2&3&3&7&27&371&743&38662&386615
\end{array}
\]
Every displayed order divides \(2n_9\). The orders at 31 and \(p_*\) are 15 and 773231, respectively. Their upper and minimality tests are exact modular powers and division by each prime factor of the asserted order. Thus every prime dividing the seed belongs to \(X_{n_9}Y_{n_9}\). Notice that the order at 77323 has 2-part exactly 2; retaining this is needed to keep n odd. The seed contains 7,15 and 773231 as divisors, and no assertion about factoring its huge Pell term is required.

For any odd multiple n of \(n_9\) such that each prime of n belongs to \(X_nY_n\), we have the exact power-part bound
\[
 \boxed{Z_n\ge 13\cdot31\cdot1546463\,n
                =623224589\,n.} \tag{62.2}
\]
Indeed for an odd p|n the order of \(\epsilon^2\) divides \(2n\) and is prime to p (it divides \(p-({2\over p})\)). Apply the ordinary odd-prime binomial lifting in the unramified quadratic algebra to \(Y_{2n/p^{v_p(n)}}\), giving \(v_p(Y_{2n})\ge1+v_p(n)\). Since \(Y_{2n}=2X_nY_n\), the power part contains the full p-power in n. For each of the three extra seed primes, its seed index divides n and is coprime to that prime; the same lifting from the square gives \(v_p(X_nY_n)\ge2+v_p(n)\). These three extra factors therefore hold even if a seed prime is included in n. The prime 2 has v2(Y_n)=1 and adds no obstruction. The argument does not estimate the multiplicities of any other primes.

For the actual stable height and norm, AHE34/36 give
\[
 e^{2h_F}={H\over 4K(t)K(1-t)2^{5/3}},\qquad t=1/H,
 \qquad 4K(t)K(1-t)\sim2\pi n\log\epsilon .
\]
Since \(R_n=X_nY_n/(2Z_n)\), (62.2) yields
\[
 \limsup {R_n\over e^{2h_F}}
 \le {2^{5/3}\pi\log\epsilon\over \sqrt2\,623224589}.
\]
By (62.1) the limsup of \(\operatorname{rd}(K)R_n/e^{2h_F}\) is less than \(10^{-3}\); for this conservative bound use \(2^{5/3}<4,\ \pi<4,\ \log\epsilon<2\). The exact integer comparison \(864\cdot32\cdot1000<623224589\) is in the checker. The normalized reduced-conductor degree \(\bar n\) of this stable curve is at most \(\log R_n\), since there is good reduction at all places over 2. Hence these actual sequences are eventually inside the **charge-inclusive** critical domain
\[
 \bar n+\log\operatorname{rd}(K)<2h_F .
\]
Unlike the original constant 403 in AHE36, this explicit construction beats the proved fixed field charge. We retain the actual dyadic good-coordinate scale and do not infer a growing deficit from the constant alone.

## 3. Unbounded-rank gain over every fixed polylogarithmic order

Recursively, from the above odd seed \(n_r\) with r distinct prime factors and the support property, choose a primitive prime \(p_r\) of the actual Lucas term \(U_{2n_r}=Y_{2n_r}/2\) and set \(n_{r+1}=p_r n_r\). Existence follows from Bilu–Hanrot–Voutier's n>30 theorem on the pair \((\epsilon,\epsilon^{-1})\) (sum 6, product 1, non-root-of-unity ratio), as in AHE39. Its order is exactly \(2n_r\), so \(p_r\ge2n_r-1>n_r\), is odd, and is new to the seed. It divides \(X_{n_r}Y_{n_r}\); divisibility of \(Y_{2n_r}\) into \(Y_{2p_rn_r}\) preserves every old support prime and the new one. Thus the support property and all the original seed divisibilities persist, with rank increasing by one. One may choose the least primitive prime at each step; no actual factorization of these astronomical terms is asserted.

Take the actual odd indices \(N_r=n_r^{\,n_r}\) and their corresponding curves (capital \(N_r\) here is an index, not the elliptic conductor). Every prime of \(N_r\) belongs to its Pell product, so (62.2) and the charge-inclusive deficit hold. The number of positive divisors of \(2N_r\) is at least \(2(n_r+1)^r\). The unconditional primitive-order lower bound (39.1), obtained by selecting one distinct prime for every divisor greater than 30 and using \(p_m\ge m-1\), therefore gives, with a uniform absolute c>0 for large r,
\[
 \log R_{N_r}\ \ge c(n_r+1)^r\log N_r
 \ \ge c(\log N_r)^{1+r/2}.
\]
The second inequality uses \(\log N_r=n_r\log n_r\le n_r^2\). The constant in (39.1) is uniform, so this is not an extrapolation of a fixed-r estimate with uncontrolled r-dependent constants. Since \(h_F\sim N_r\log\epsilon\), the true low-dyadic full minimum satisfies AHE35's bound \(2h_F+s\ge\log R_{N_r}-O_K(1)\). We obtain
\[
 \boxed{\quad
 {2h_F+s\over(\log h_F)^A}\longrightarrow+\infty
 \quad\text{for every fixed }A>0
 \quad}                                                     \tag{62.3}
\]
on one actual growing-rank, charge-inclusive strict-deficit sequence in one fixed stable field. This strengthens the fixed-r sequences of AHE39 while paying the actual field cost. It is an unconditional lower gain, not an upper bound on the power part of scale \(H^\beta\) with \(\beta<1\). In particular (62.3) does not give a fixed positive multiple of h_F or a strict exponent below two. No growth assumption on the unknown prime-power factors is used.

## 4. General unconditional lower gain from an established radical theorem

For a separate uniform baseline, apply Pasten's published Theorem 1.4 in *The largest prime factor of n²+1 and improvements on subexponential ABC*, Invent. Math. 236 (2024), 373–385, https://arxiv.org/abs/2312.03566. The statement on the actual PDF p.2 was checked. For coprime positive \(L+R_{\rm gap}=H\), write \(R_{\rm all}=\operatorname{rad}(LR_{\rm gap}H)\), and let \(q\) be the least of the three largest prime factors (P(1)=1). Apply its first bound with \(\eta=\log(H/\min(L,R_{\rm gap}))/\log H\), and its second bound with q. They give
\[
 \max\{\log(H/\min(L,R_{\rm gap})),\,\log H/q\}
 \le \exp\big(C\sqrt{(\log R_{\rm all})\log_2 R_{\rm all}}\big).
\]
Here \(\log_2\) means iterated natural logarithm, not log base two; absorb bounded exceptional values into constants. On the actual low-dyadic Frey domain in the ten fixed fields, if the left side is at least \((\log H)^\delta\) for some fixed \(\delta>0\), inversion gives
\[
 \log R_{\rm odd}\gg_\delta {(\log\log H)^2\over\log\log\log H}.
\]
Indeed if \(\log R_{\rm all}\ge(\log\log H)^2\) the asserted weaker bound is immediate; otherwise \(\log_2 R_{\rm all}\le2\log\log\log H\). Thus the actual full minimum satisfies
\[
 s\ge-2h_F+c_\delta {(\log h_F)^2\over\log\log h_F}-O_K(1)
\]
for sufficiently large h_F. This applies to every odd-index Pell curve, without the shallow or support-closure hypotheses, as well as many smooth-gap and cusp families. This last result is an attributed consequence of established unconditional radical estimates, not a new improvement of Pasten's theorem.

The principal gap remains the independent polynomial radical lower bound, which would give a fixed strict-exponent saving on the actual low-dyadic domain. Neither the growing-rank gain nor the published subexponential estimate implies it. We have not proved that any of AHE58's shallow blocks occur infinitely often or that the ultra-small quartic branch occurs. The exact checker verifies the reference discriminant/resultant, all eleven prime and order certificates, the three square-prime seeds and the charge bound. Infinite statements follow by the above proofs, not by finite Pell factorization.
