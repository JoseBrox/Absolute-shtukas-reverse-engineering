# Elliptic Kummer evaluations: faithful samples, marking cost, and local correction

We stress-test the [shared elliptic Picard–Kummer evaluations](elliptic-picard-kummer-smith.md) against the additional arithmetic and Archimedean requirements in Glazer's *Primitive Recursive Schanuel*, v1.0.0, [f85acaa](https://github.com/elliotglazer/astra-6-3-math/tree/f85acaa66a368c350b9083ea1793fdc5fc294115), raw TeX SHA-256 7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7. There is a single bounded-height cubic sample at which the exact generic phase orbit is preserved at **every** composite modulus, whereas no rational sample can do that. There is also a sharp obstruction to a universal all-prime marked cover of the same complexity as the dyadic one. These are statements about the Kummer-geometric ingredient, not proofs of the uniform measurement theorem U, simultaneous analytic correction in general, or Schanuel.

## 1. One faithful cubic specialization for all moduli

Use the order-four family at t=2,
\[
 y^2=x(x+1)(x+4),\qquad \ell=y-3x,\qquad
 W=(x,3\ell^2/x).
\]
In the generic field the primitive nonconstant functions x,ℓ and rational constant 3 have the exact Kummer and mixed-prime description previously proved using Picard saturation. Let \(y_0=5/7\), and let \(x_0=\alpha\) be the positive root of
\[
                 49 x(x+1)(x+4)-25=0.
\tag{1}
\]
Put L=Q(α), \(l=5/7-3\alpha\), and let \(K_N=\mathbf Q(\mu_N)\), \(K_\infty=\bigcup_NK_N\). Then the sample functions \((\alpha,l,3)\), and hence \((\alpha,3l^2/\alpha)\), have exactly the *generic augmented Kummer annihilator and corresponding affine phase fibres* over \(L K_N/L\) at every integer N≥2.

**Arithmetic of the sample.** The monic polynomial in (1) has at 7 a single Newton polygon slope +2/3, so it is irreducible: any root has normalized rational 7-valuation −2/3 and requires local degree divisible by 3. Its discriminant is \(500369/49^2\), nonsquare since \(707^2<500369<708^2\). Thus L is a non-Galois cubic, so \(L\cap K_\infty=\mathbf Q\). In particular the cyclotomic character is still onto at the sample, and \(L K_N/K_N\) has degree 3 for every N. The local data used below are:
- At 5 the polynomial splits into simple roots 0, −1, −4 modulo 5. At the place reducing to 0 the orders of \((\alpha,l,3)\) are (2,1,0): \(\alpha\) has order 2 by (1), the other factors being units, and \(5/7\) has order 1. At the other two 5-places x and l are units. All have ramification degree one.
- At the 7-place (normalizing integral orders in L) the orders are (−2,−3,0); the \(5/7\) term dominates in l.
- At 3 there is a simple root \(\alpha\equiv1\), and the orders there are (0,0,1).
- At 47 the three distinct residues are \(\alpha=2,10,30\), whose quadratic signs are +,−,−. Thus 47 splits into degree-one places, and these different unit squareclasses can be compared against any single rational constant.

**Odd-primary Kummer test.** The 5-, 7- and 3-place order matrix on \((\alpha,l,3)\) has determinant −4. If \(w=\alpha^a l^b 3^c\in L^\times\) is a \(p^j\)-th power in \(L K_\infty\) for odd p, it is a \(p^j\)-th power already in L. In a finite cyclotomic extension containing the root and \(\mu_{p^j}\), its phase cocycle \(c_\sigma\) obeys \((\chi(\gamma)-1)c_\sigma=(\chi(\sigma)-1)c_\gamma\) by commutativity. Choose \(\gamma\) with \(\chi(\gamma)=-1\); \(-2\) is a unit modulo \(p^j\), so multiplication by a root of unity removes the cocycle and descends the root. The order determinant then forces \(p^j\mid a,b,c\). Conversely these divisibilities suffice. No archimedean estimate is used.

**Dyadic Kummer test.** First \(\alpha,l\) are independent modulo squares *even after multiplying their monomials by an arbitrary rational number*. If \(\alpha^a l^b/q\) is a square in L, with \(q\in\mathbf Q^\times\), comparing parity at the three 5-places forces b even, since q has the same order at each. If a is odd, the competing unit quadratic signs at the 47-places cannot be made equal by the same q: its order must be even at each and after removing this common order its unit sign is the same at each. Thus a is even. Since \(L\cap K_\infty=\mathbf Q\), every quadratic extension of L inside \(L K_\infty\) comes from a quadratic subfield of \(K_\infty\), hence a rational squareclass. Therefore \(\alpha,l\) have no nontrivial binary dependence modulo squares in \(L K_\infty\). The normalized elements
\[
          \alpha'=\alpha^3/\operatorname{Nm}_{L/\mathbf Q}(\alpha),
          \qquad l'=l^3/\operatorname{Nm}_{L/\mathbf Q}(l)
\]
have the same independence. It propagates to all dyadic levels: if \((\alpha')^a(l')^b\) is a \(2^j\)-th power, a,b are even, and after dividing the exponents by two, the possible sign in the root equation is absorbed using roots of unity already in \(L K_\infty\). Induction yields \(2^j\mid a,b\).

Now if \(w=\alpha^a l^b3^c\) is a \(2^j\)-th power in \(L K_N\), then \(w^3/\operatorname{Nm}_{L K_N/K_N}(w)=(\alpha')^a(l')^b\) is also such a power. Hence the two nonconstant exponents are divisible by \(2^j\). The remaining rational constant \(3^c\) is a \(2^j\)-th power in \(L K_N\) exactly when it is in \(K_N\): take the norm and use \(\gcd(3,2^j)=1\) to express 1 as a combination of 3 and \(2^j\). This is exactly the generic constant test.

Power conditions for relatively prime exponents combine by Bézout in the multiplicative group. The odd and even tests therefore give the exact generic annihilator at each full composite N. The cyclotomic projection is already full; the affine sign equation for \(W_1 W_2=3l^2\) is the same with aligned roots. Thus all the shared optimal elliptic rows lift to this *single fixed* algebraic sample, with no accidental phase loss. The marked sample field over Q has degree
\[
       3\,\phi(N)N^2\,2^{-\mathbf 1_{12\mid N}},
\tag{2}
\]
exactly three times the generic marking degree. The discriminant, residue tests and relevant integer order matrices are reproducibly checked in the accompanying script.

## 2. A rational-sampling obstruction, including a change in exact Smith index

At any rational point in the permitted open of this elliptic family, \(x(P)\in\mathbf Q^\times\). For an even modulus also carrying its quadratic conductor, the a-phase at a prescribed χ is forced by χ on \(\sqrt{x(P)}\), since \((x(P)^{1/N})^{N/2}\) is that square root. This is true also if x(P) is a square (then the sign is trivial). In the generic orbit the a-phase is free even after all primes are marked. Consequently **no rational sample** faithfully realizes that generic all-prime orbit. This assertion is about the orbit, not a claim that every rational sample loses every separate-prime optimal Smith index.

There is an explicit small-height sample where a separate-prime index does change. At \(t=-2/5\), take \(P=(2,18/5)\), so \(\ell(P)=12/5\) and \(W=(2,216/25)\). The exponent rows on primes 2,3,5 are \((1,3),(0,3),(0,-2)\) with primitive rank-two column lattice. In coordinates (a,b)=(v₁,v₁+v₂), their parities are the phase parities of 2 and 3, respectively. Thus the exact degree at every N is
\[
         \phi(N)N^2\,2^{-\mathbf 1_{8\mid N}-\mathbf 1_{12\mid N}}.
\]
At pure dyadic levels k≥3 the new condition is \(a\equiv(\chi^2-1)/8\bmod2\), with b free. The generic degree-two Smith determinant order is 8; the specialized one is 9, by the coupled parity calculation. In particular the loss at this point cannot be cured by changing the labeling of the same marked lifts or by increasing the depth. The cubic construction of §1 overcomes precisely this rational specialization problem.

## 3. Bounded norm and height are not bounded marking degree

For r elliptic blocks the generic full marking cover at modulus N has degree
\[
       b_0(N)=\phi(N)N^{2r}/2^{c_N}
\tag{3}
\]
where \(c_N\le r\) is the number of independent present quadratic phase equations (zero at odd N). This is the cardinality of the exact phase orbit: all cyclotomic units, and each translation fibre has index \(2^{c_N}\) in \((\mathbf Z/N)^{2r}\). Since the tuple of compatible roots plus primitive ζ_N generates the finite marking field, there is no lower-degree cover carrying this full labelled tuple over the same base. Over a fixed larger constant field the cyclotomic factor may be reduced by at most its degree, and the geometric translations supplied by x_j and ℓ_j still give at least \(N^{2r}/2^r\) over its cyclotomic extension. This does not rule out compressed instructions which do not mark the full tuple.

Glazer's U explicitly distinguishes dyadic \(\mathbf Z_2\)-maps on finite bands from ordinary integral maps subject to the norm rule [raw lines 1024–1065](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1024-L1065). His determinant bound is dyadic [lines 2074–2117](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2074-L2117). He takes a particular short marking \(2^v\) with \(v=\lfloor\tau_0\log_2 k\rfloor\) so \(b_0\le k^\lambda\), applies the return estimate [lines 1726–1824](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1726-L1824) and transports each row to \(e_*\) on its packet before the Archimedean gauge norm test [lines 2489–2551](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2489-L2551). Nothing there puts a real norm on the profinite row \(e_*g_i\) in the source marking.

The comparison with a full joint cover is precise. If \(N=\prod_{p\in S}p^{v_p}\) and the sum \(\sum_{p\in S}v_p\log p\le \lambda\log k/(2r+1)\), then the elementary upper bound \(b_0\le N^{2r+1}\) is enough to fit this particular cover budget. If instead every chosen prime has \(p^{v_p}\ge k^\tau\) for one fixed positive τ, then (3) gives \(b_0(N)\ge k^{2r\tau |S|}/2^r\). Unbounded |S| is incompatible with that budget, already on the explicit fixed elliptic curve.

In fact there is also a direct **packet-cost obstruction**, not only a failure of this sufficient cover bound. At any sample, a packet naming a particular image of ζ_N has mass ≤\(1/\phi(N)\), because restrictions of all embeddings to Q(μ_N) are uniformly distributed. Taking all higher extensions leaves this fraction unchanged. For at least one distinct call the left side of U's budget is at least \(2+2\log k\) [lines 1123–1135](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1123-L1135). Hence
\[
                \phi(N)\le \frac{k^{1-8\lambda}}{2+2\log k}
\tag{4}
\]
is necessary for U applied with such named packets. For the explicit faithful cubic sample and full marked tuples the packet is a single embedding of the field (2), so replace \(\phi(N)\) in (4) by the larger degree (2). Conversely, for this fixed sample and a fixed number of bounded-height calls, if that field degree is ≤\(3k^\lambda\), its packet mass ≥\(1/(3k^\lambda)\) easily meets the numerical height budget for small λ and large k. This last sentence checks the budget only, not availability of all of U's flags, diagrams, and analytic hypotheses. U's unrestricted *later* field extensions do not waive (4) for the particular named full-marking packets.

Endpoint height itself goes the other way. At any algebraic sample and every normalized place, roots of unity have absolute value one and \(|W_i^{1/N}|=|W_i|^{1/N}\). Thus the radical tuple with its cyclotomic coordinate has **exact** joint affine height \(h(1,W_1^{1/N},W_2^{1/N},\zeta_N)=h(1,W_1,W_2)/N\), independent of the phase. Including a fixed base point adds at most its fixed height. Deck phase multiplications on the root coordinates are complex Euclidean isometries, and preserve \(d\log\rho_i\). The logarithmic derivative of \(\rho\mapsto\rho^N\) is N, with inverse 1/N; it may cost \(\log N\) in ordinary chart conditioning, but does not force exponential height of the roots. Any root-coordinate chart which also inverts nearby root differences must separately record their separation, which can be of order 1/N.

An independent obstruction applies to **literal common integer lifts in one fixed Archimedean marking**. If all selected prime residues are realized by a single integral χ per row, then χ must be a unit at those primes. With all primes \(p\le P\), any such χ with \(|\chi|\le P\) equals ±1. If all rows have this bound, \(\chi^2-1\) vanishes at every row, contradicting degree-two evaluation rank. Thus an ordinary integral representative family of full rank for these prime sets requires at least one \(|\chi|>P\), and a literal all-prime integer lift is impossible for D≥2. Equivalently \(\log \zeta_N^\chi\) multiplied by N is \(2\pi i\) times an integral representative of χ, so putting these periods in one fixed bounded complex correction marking can force the same growth. This is not a counterexample to Glazer's transported dyadic test: on each relevant packet he bounds the ordinary row \(e_*\), not simultaneous integer representatives of the transported rows. Nor does it exclude the finite, precision-truncated CRT bounds for ordinary lifts when the prime set is sufficiently restricted.

## 4. A local analytic correction on the faithful sample, and a rank counter-test

The common arithmetic sample permits bounded centers and jets for the actual Kummer functions, not just formal abstract rows. On the complex x-disk \(|x-\alpha|\le 1/100\), choose the branch
\[
 y(x)=\frac57\sqrt{\frac{x(x+1)(x+4)}{\alpha(\alpha+1)(\alpha+4)}}
\]
with \(y(\alpha)=5/7\). The relative product differs from 1 by less than \(1.1\cdot1.01\cdot1.0025-1<1/4\), using \(1/10<\alpha<1/5\). Thus \(|y|<4/5\), and \(y'=y(1/x+1/(x+1)+1/(x+4))/2\) gives \(|y'|<5\). Since \(\ell(\alpha)>4/35\) and \(|\ell'|<8\), we have \(|\ell|>1/30\) on this disk. Use the real logs of the positive values at α to choose local logarithms; then
\[
       |(\log W_1)'|<12,\qquad
       |(\log W_2)'|<500,\qquad |1-1/x|>3 .
\tag{5}
\]
These estimates are independent of all marking orders and phases. In logarithmic root charts they are simply the estimates on the normalized log differences \(N(\log\rho(x)-\log\rho(\alpha))\), where the branch-specific constant cancels.

The Taylor entries of \(\log W_i(x)-\log W_i(\alpha)\) are in the fixed cubic L and have logarithmic height \(O(j\log(j+1))\) in order j. For completeness choose an integer B≥2 clearing the finitely many algebraic denominators in the coefficients of \(f(\alpha+s)/f(\alpha)\), \(f=x(x+1)(x+4)\), and in \(1/\alpha,y(\alpha)/\ell(\alpha),3/\ell(\alpha)\). The binomial series for the square root has coefficient denominators dividing \(4^n\) at exponent n (the half-binomial coefficients are signed Catalan numbers divided by powers of 2). Thus the j-th square-root series coefficient is integral after multiplication by \((4B)^j\). The coefficients of \(\ell(\alpha+s)/\ell(\alpha)\) and \((\alpha+s)/\alpha\) have denominators dividing \((4B^2)^j\) in the ring of integers of L. The log series contributes at most j!, so the log difference coefficients are integral after multiplication by \((4B^2)^j j!\). At all three conjugates the denominator points are nonzero and the embedding set is fixed, giving one positive complex disk radius and a Cauchy bound \(C^j\) (enlarge C for the first order). The stated height bound follows. This proves a finite jet-format bound independent of \(N\), not the source's full simultaneous conditioning of all flags.

For a concrete transversality test let r be rational with \(|r-\log\alpha|\le\varepsilon\le 1/1000\), and impose the algebraic slice \(Z_1=x-\alpha+r\) over L, leaving U and Z₂ free on the elliptic sheet. Choose \(\widetilde U,\widetilde Z_2\) Gaussian rational and rational respectively within ε of \(\theta=2\pi i\) and \(\log W_2(\alpha)\). At the algebraic center \((x,y,U,Z_1,Z_2)=(\alpha,5/7,\widetilde U,r,\widetilde Z_2)\) residuals are at most ε in
\[
             U=\theta,\qquad
             x-\alpha+r=\log x,\qquad
             Z_2=\log W_2(x).
\]
In free coordinates (U,x,Z₂) the analytic Jacobian is triangular with diagonal \(1,1-1/x,1\) and its inverse has infinity norm below 168 by (5). On the real slice the middle residual has derivative of magnitude >3 and so has a unique zero at \(|x-\alpha|\le\varepsilon/3\). Set U=θ and Z₂ to the indicated logarithm there; the displacement in all coordinates is ≤\(200\varepsilon\), using (5) and the y bound. The elementary inverse and branch estimate shows a real instance of the kind of residual-to-correction step used in [Glazer's raw lines 2566–2598](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2566-L2598), but here transversality is verified directly, not inferred from arithmetic measurements.

The same strong arithmetic orbit does **not** supply analytic transversality on a different slice. Impose both \(Z_1=r\) and \(Z_2=s\) constant, and choose the rational s strictly between \(\log W_2(\alpha)+300\varepsilon\) and \(\log W_2(\alpha)+301\varepsilon\). The algebraic center is still \(O(\varepsilon)\)-close in residual. But \(Z_1=\log x\) forces \(x=e^r\) on the small logarithm branch, with \(|e^r-\alpha|<0.4\varepsilon\); then \(|\log W_2(e^r)-\log W_2(\alpha)|<200\varepsilon\) by (5), excluding the second equality on the same sheet. Thus arbitrarily small residual and even exact full arithmetic transport do not imply local correction without a scale-relative analytic rank argument. Rational approximants here may require bit length increasing with \(-\log\varepsilon\); no claim is made that this deficient slice meets the source's branch, coefficient and scale hypotheses.

## 5. Faithful samples move with controlled approximation height

The cubic sample is not isolated. Put \(M_0=25\cdot3\cdot47\cdot29\), and vary
\[
                 y=\frac57+\frac{M_0 a}{2^m},\qquad a\in\mathbf Z,\quad m\ge0 .
\tag{6}
\]
Take y in a fixed positive compact interval around 5/7 and use the positive root of \(x(x+1)(x+4)=y^2\). Every root field obtained this way is again a faithful cubic sample with the phase equality of §1. Indeed \(v_7(y)=-1\), so the same 7-adic slope forces degree 3. At 5, congruence modulo 25 retains \(v_5(y)=1\), the three simple residues, and the split valuation comparison. At 3 and 47 the same simple roots and signs remain, since y has the same residues. Finally the monic discriminant
\[
                    144+140y^2-27y^4
\]
is nonsquare modulo 29: its residue equals \(500369/49^2\), with numerator \(3\bmod29\) a nonresidue and denominator a nonzero square. Thus the cubic is non-Galois. The odd valuation determinant, the mod-square comparison at 5 and 47, and the norm descent all apply exactly as before. The same is true for any real embedding of the cubic; positive x just specifies the chosen real arc and a convenient logarithm branch.

As \(a\) ranges over integers at fixed m, the spacing of y is \(M_0 2^{-m}\). To approximate a real target y in the interior of the interval within ε, choose m with \(M_0 2^{-m}\le\epsilon\) and take the nearest a. The rational sample has \(h(y)\le m\log2+O(1)\). For the monic cubic of x, clearing y's denominator squared and using the uniform archimedean root bound on the interval gives \(h(x)\le (2/3)h(y)+O(1)\). The same \(O(1+\log(1/\epsilon))\) bound holds jointly for x, y, ℓ and W. On the selected positive arc, \(dx/dy=2y/f'(x)\) is bounded, so the point itself is within \(O(\epsilon)\) of the target. The complex unit and inverse bounds persist uniformly on a fixed smaller arc. Thus this is a quantitative moving marked sample, not just one favourable isolated rational equation.

For target radius comparable to \(e^{-k^\gamma}\) on that arc, choose \(\epsilon\) of that order. With a fixed finite list of endpoint calls the cost is \(O(k^\gamma+\log k)\); the full marked fibre degree is exactly (2) and the minimum packet mass is at least \(1/(3N^3)\). Therefore, for a fixed positive margin \(\eta_0\), the **numerical height budget** of U holds at large k whenever
\[
                      3\log N/\log k+\gamma\le 1-8\lambda-\eta_0 .
\tag{7}
\]
A separate requirement \(b_0\le k^\lambda\), if imposed to invoke the source's particular return argument, is still as in §3. This direct positive real-arc construction supplies exact orbit retention, height cost and complex depth for explicit Kummer endpoints; it is not a replacement for source sampling of arbitrary sheets, arbitrary prescribed flags or nonconstructible comparison states.

[Exact checker](../../computations/check_elliptic_kummer_sample_complexity.py) for the local arithmetic, discriminant, and declared bounds.
