# AHE39 — Primitive-order extraction on strict-deficit Pell families

CP-H08, H-006; AHE34–36/38. This is an independent quantitative improvement to the power-part bound and low-dyadic size on actual infinite deficit families. It does not supply the shallow power-part condition required by AHE36 for a fixed delta<2.

## 1. A divisor-index radical bound

Retain epsilon=3+2 sqrt(2), X_n+Y_n sqrt(2)=epsilon^n, H=X_n^2, R=2Y_n^2, L=1 and Z_n=X_nY_n/rad(X_nY_n) of AHE36. Let tau(n) be the number of positive divisors. We prove the uniform unconditional estimate
\[
 \boxed{\log\operatorname{rad}_{\rm odd}(X_nY_n)
 \ge \frac{\tau(2n)}2\log(2n)-\frac{\tau(2n)}{30}-\log(30!).}
 \tag{39.1}
\]
The conservative cutoff 30 uses the classical Bilu–Hanrot–Voutier primitive-divisor theorem (the older real-Lucas theorem of Carmichael also suffices). The pair (epsilon,epsilon^-1) consists of real algebraic integer units, sum 6 and product 1, coprime nonzero rational integers, ratio epsilon^2 not a root of unity. Its Lucas term is U_m=Y_m/2. For every m>30 choose a primitive rational prime divisor p_m of U_m, meaning it divides neither (epsilon-epsilon^-1)^2=32 nor any earlier U_i. Thus p_m is odd.

Modulo p_m in the quadratic algebra F_p[sqrt(2)], the element epsilon has norm one. The order of epsilon^2 in its norm-one group is exactly m: the equation epsilon^(2i)=1 is equivalent to Y_i=0 mod p, since the factors 2 and sqrt(2) are invertible. Primitivity gives the minimal such i. In the split case the group has order p-1, and in the inert case p+1. Hence p_m>=m-1. Primes at distinct m are distinct. For each divisor m>30 of 2n, p_m divides Y_(2n)=2 X_nY_n by the order condition. All chosen primes therefore contribute to the odd radical of the actual Frey triple. Taking logs and using log(m-1)>=log m-1/(m-1) proves (39.1): the sum of log m over all divisors of 2n is tau(2n)log(2n)/2, and the omitted small terms sum to at most log(30!). No assertion on the multiplicities of primitive primes is required.

For both AHE36 index sequences n=105*ell^j with ell=2 or 3 (and j in the stated ranges), tau(2n)=8(j+2). Thus
\[
 \log R_{\rm odd}\ge \frac4{\log\ell}(\log n)^2-O(\log(2n)),\qquad
 \log Z_n\le \log H-\frac4{\log\ell}(\log n)^2+O(\log(2n)).
 \tag{39.2}
\]
Here R_odd=rad_odd(X_nY_n); X_nY_n is comparable to H and rad(X_nY_n)=2R_odd. These are bounds on the actual entire sequences, not on a density-one enlargement. On the low-dyadic sequence use its one fixed field of AHE34, so the complete minimum satisfies
\[
 \boxed{s(U_E)\ge-2h_F(E)+\frac4{\log3}(\log h_F(E))^2
                            -O(\log(2+h_F(E))).}\tag{39.3}
\]
Indeed h_F=n log epsilon+O(log n) and (38.5) has constant field/dyadic costs. This gives a growing unconditional gain over exponent two inside the strict deficit domain before the fixed field charge.

## 2. Arbitrarily high polylogarithmic gains on other infinite low-dyadic deficit sequences

Let n be odd, a multiple of 105, and suppose every prime dividing n divides X_nY_n. Then
\[
 Z_n\ge403n.
 \tag{39.4}
\]
For any odd p|n, write a=v_p(n). The order of epsilon^2 modulo p divides 2n (by the support assumption) and p-(2/p), hence is prime to p. Therefore it divides 2n/p^a. Binomial lifting at the unramified odd prime gives v_p(Y_(2n))>=a+1; this is also v_p(X_nY_n). At 2, Y_n has valuation one by AHE36. The seed squares 13^2|Y_7, 31^2|Y_15 are certified in CP-H07; both indices divide n. Binomial lifting in the odd unramified local quadratic algebra adds v_13(n), v_31(n), respectively, even if those primes already divide n. Thus the two primes contribute factors 13 and 31 beyond n to the power part. This proves (39.4), with no estimate of the other prime valuations.

For every fixed integer r>=3 construct an odd squarefree n0 divisible by 105 with exactly r prime factors, all dividing X_(n0)Y_(n0). Start at n0=105: 3 divides X_1, hence X_105 since the multiplier is odd; 5 and 7 divide Y_3, hence Y_105. Given such an n0, take a primitive divisor p of U_(2n0); it is odd and p>=2n0-1>n0. It divides X_(n0)Y_(n0), and is new to n0. Replace n0 by pn0. All the previous support primes and p persist by Y_(2n0)|Y_(2pn0), since Lucas divisibility here follows from the power factorization. This gives the desired squarefree n0 after r-3 steps. No effective size bound for n0 is needed.

Now take n=n0^a, a tending through positive integers to infinity, keeping n0 fixed. Every prime of n belongs to X_nY_n by the same divisibility. These are actual low-dyadic Frey triples with v2(R)=3, and one fixed reference field from AHE34 (a=-1, b=-2Y_n^2=8 mod 16; the exponent a here is the index exponent, not the signed Frey parameter). Formula (39.4) implies strict deficit for all sufficiently large a by the same computation as AHE36:
\[
 \limsup \frac{R_{\rm odd}}{\exp(2h_F)}
 \le \frac{2^{5/3}\pi\log\epsilon}{403\sqrt2}<1.
\]
This is before the fixed field charge, not a claim that the charge-inclusive deficit is always positive. The stable conductor and root discriminant costs remain the actual AHE34–35/38 costs. Since tau(2n)=2(a+1)^r, (39.1) and (38.5) give
\[
 \boxed{s(U_E)\ge -2h_F+c_{n_0}(\log h_F)^{r+1}-O_{n_0}(1)}
 \tag{39.5}
\]
for some positive c_(n0) and all sufficiently large a. In particular any prescribed fixed power of log h can occur as an independently proved gain over exponent two on an infinite strict-deficit low-dyadic sequence. Constants depend on the fixed seed. This uses all actual minimum and stable-lattice information, not a selected lift.

## 3. Precise remaining obstruction

The new upper bound on Z in (39.2) is still much larger than H^theta for any fixed theta<1 as an upper estimate. It does not justify substituting the logarithmic-form bound of AHE36 into the full high-dyadic sequence. For fixed r, even (39.5) has gain o(h_F); no fixed delta<2 follows. More generally, if a uniform delta<2 bound held on a high-dyadic Pell sequence, the actual upper size inequality would force log N >= (2-delta)h_F-O(1), hence exponential growth of its radical in n. On the low-dyadic fixed field the AHE35/38 two-sided bounds make the corresponding radical condition necessary and sufficient, up to slack and constants. Primitive-divisor extraction controls the number and order of distinct primes but not their powers; it is not an argument for that polynomial-in-H radical lower bound.

Reference: Bilu, Hanrot and Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. Reine Angew. Math. 539 (2001), 75–122; abstract and definitions on pp.1–2 of the authors' preprint, checked including page image. Apply only the n>30 theorem on the actual Lucas pair above. The companion exact diagnostics find some primitive-order primes by bounded modular search, check their distinctness and product, and verify one seed extension and its prime-power conditions without factoring the huge terms. The infinite claims are deductions from the theorem and the displayed identities, not extrapolations of the finite search.
