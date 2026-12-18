# Exact Frobenius moments in small-height quadratic cubes

**Status.** A finite-family power estimate on actual number fields, not an estimate on any fixed field as the scale grows. It handles the exact kernel and split-prime parameter in the released Alpöge moment, after centering against the same rational prime data, and also the compact positive band. The scale changes the family.


The preceding result is [the compact-band and cutoff comparison of CP-151](alpoge-finite-prime-band.md).

## 1. The finite arithmetic cube

Fix a real \(B\ge1\), an integer \(k\ge 2\), a sufficiently large scale \(x\), and one specified prime \(x\le q\le x^B\). Put \(X=qx, Z=Xx\), \(L=x^{1/3}\), and let \(P\) be the primes in \([L,Z]\) other than \(q\). There is a family of \(2^h\) distinct real quadratic fields, with \(h=O_{B,k}(\log x)\), such that:

1. Every field has 2 and \(q\) split, is unramified throughout \(P\), and has \(\log |\operatorname{Disc}|=O_{B,k}((\log x)^2)\).
2. With the uniform measure on the family, the split/inert signs \(\xi_p\in\{1,-1\}\) at \(p\in P\) are exactly \(k\)-wise independent fair signs.
3. There is one multiquadratic compositum and explicit common integral presentations. Over a good prime the arithmetic sign is a reading of the residue Frobenius, not an unrelated abstract random variable.

Here is an elementary construction. Use \(h+1\) distinct private primes \(\ell_i\in[(\log x)^3,2(\log x)^3]\), indexed by \(0\le i\le h\); these exist for large \(x\) by the PNT and lie below \(L\). For each \(i\), choose
$$
 d_i=\ell_i a_i,\qquad a_i\equiv\ell_i^{-1}\pmod {8q},
$$
positive, avoiding in \(a_i\) all the \(\ell_j\) and all the primes in \(P\). Restrict initial candidates to \(a_i=u_i+8q n\), \(1\le n\le Y=\lceil x^D\rceil\), with \(u_i\) the least positive representative. The exponent \(D\) below is fixed in \(B,k\). Avoiding \(\ell_i\) in \(a_i\) makes its valuation in \(d_i\) exactly 1; avoiding the other markers makes the squareclasses of all \(d_i\) independent.

**Uniform choice of a good row.** For any nonempty \(S\subset P\) of size at most \(k\), let \(\chi_S(a)=\prod_{p\in S}(a/p)\). This is a primitive nontrivial Dirichlet character modulo \(m_S=\prod_{p\in S}p\le Z^k\). We claim the average of \(\chi_S(a_i)\) over the allowed candidates is at most \(1/4\) in absolute value, uniformly in \(S,i\). The proof follows.

Let \(\mathcal V=P\cup\{\ell_j\}\). The sum \(\sum_{p\in\mathcal V}1/p\le C_B\) for large \(x\): use Chebyshev and partial summation, or the bound \(\sum_{p\le Z}\log p/p=\log Z+O(1)\) and \(\log L=\tfrac13\log x\); markers add \(o(1)\). Thus \(\prod_{p\in\mathcal V}(1-1/p)\ge \exp(-2C_B)\). For a fixed integer \(r\), approximate the avoidance indicator by its Bonferroni alternating sum over products of fewer than \(r\) distinct primes in \(\mathcal V\). Pointwise absolute error is at most the sum of divisibility indicators at degree \(r\). Divisibility by such a product \(b\) imposes one residue class on \(n\) modulo \(b\), since \((b,8q)=1\), so its count differs from \(Y/b\) by at most one. The total error divided by \(Y\) is therefore at most
$$
 E_r+O(Z^r/Y),\qquad E_r=\sum_{\substack{U\subset\mathcal V\\|U|=r}}\prod_{p\in U}p^{-1}\le C_B^r/r!.
$$
In particular the allowed proportion differs from \(\prod(1-1/p)\) by at most \(2E_r+O(Z^r/Y)\). For the character sum over any retained divisibility class, if \((b,m_S)>1\) it is identically zero; otherwise the values form an invertible linear progression modulo \(m_S\). The bound \(O(\sqrt{m_S}\log(2m_S))\) holds on every such interval. Indeed subtract full periods and expand the interval in additive Fourier characters: the primitive Gauss sums have magnitude \(\sqrt{m_S}\) at units and vanish at nonunits (by CRT and the prime quadratic Gauss sum), and the sum of the absolute interval Fourier coefficients before division by \(m_S\) is \(O(m_S\log(2m_S))\) by the geometric-sum bound. The total character mean numerator divided by \(Y\) is bounded by
$$
 E_r+O\big(Z^r/Y+Z^{r+k/2}\log(2Z)/Y\big).
$$
First choose \(r\) so \(E_r<\exp(-2C_B)/100\), then \(D>(B+2)(r+k/2)+2\), using \(Z\le x^{B+2}\). This gives the claimed \(1/4\) even after conditioning on avoidance.

Choose \(d_i\) independently among these finite candidates for \(i=1,\ldots,h\). For any \(S\), multiplication by the fixed \(\chi_S(\ell_i)\) leaves the mean bound unchanged. The event that \(\chi_S(d_i)=1\) for every row has probability at most \((5/8)^h\). There are at most \(k Z^k\) relevant \(S\), so \(h=\lceil\log(2kZ^k)/\log(8/5)\rceil\) suffices for existence of rows covering all of them. A deterministic finite search can also certify the chosen rows. Take any allowed \(d_0\). For \(\varepsilon\in\mathbf F_2^h\), let \(D_\varepsilon\) be the squarefree part of \(d_0\prod_{i=1}^h d_i^{\varepsilon_i}\) and set \(K_\varepsilon=\mathbf Q(\sqrt{D_\varepsilon})\). The private prime \(\ell_0\) ensures these are genuine fields even for \(\varepsilon=0\), and all other markers show the fields are distinct. All \(d_i\) are positive and congruent to 1 mod \(8q\), so taking squarefree parts preserves the square unit class mod \(8q\). Since \(d_i\le O_B((\log x)^3 q x^D)\), the logarithmic discriminant is \(O_{B,k}((\log x)^2)\).

For each \(S\) as above, the product of signs is
$$
 \prod_{p\in S}\xi_p(\varepsilon)
 =\chi_S(d_0)\prod_{i=1}^h\chi_S(d_i)^{\varepsilon_i}.
$$
This averages to zero by the covered-row property. Fourier inversion on each coordinate subset of size at most \(k\) proves exact fair independence. (Any such squareclass-row construction must have \(2^h\ge \sum_{j\le\lfloor k/2\rfloor}\binom{|P|}{j}\): subset sums of row-label columns of size at most \(\lfloor k/2\rfloor\) are distinct, since their symmetric differences have size at most \(k\).)

The common field is \(\mathbf Q(\sqrt{d_0},\ldots,\sqrt{d_h})\). Since \(D_\varepsilon\equiv1\pmod8\), the maximal quadratic order has integral monic presentation \(\mathbf Z[z]/(z^2-z+(1-D_\varepsilon)/4)\), embedded via the product of square roots divided by its square factor. At \(p\in P\) the reduction is \(\mathbf F_p^2\) or \(\mathbf F_{p^2}\). The split indicator is \(\dim\ker(\mathrm{Frob}-1)-1\) on this two-dimensional étale \(\mathbf F_p\)-algebra. Restrictions to any smaller prime list preserve the local reading and the same affine squareclass relations. This is an actual arithmetic presentation, without a common height degree or field-uniform analytic estimate.

## 2. Transfer for the original Alpöge moment

Read [M29208:18–58](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L18-L58), [M40988:12–16](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L16), and the exact renamed [FrobeniusWeight:18–58](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean#L18-L58). Write \(K_t(p)=\Phi(t/p)/t\) for that kernel, \(a_p=\log p[K_x(p)-K_X(p)]\ge0\), \(A=\sum_p a_p\), and \(w_{1,\varepsilon}\) for the identity Frobenius weight (one for split primes and zero for inert or ramified primes). The q hypothesis is satisfied **in every field** of the cube. On \(P\),
$$
 (w_{1,\varepsilon}(p)-1/2)a_p=\xi_p(\varepsilon)a_p/2.
$$
Use the *same* convergent rational full moment \(A\) throughout. The centered full moment is
$$
 \sum_p w_{1,\varepsilon}(p)a_p-A/2
 =S_\varepsilon+O_B(x^{-2/3}\log x),\qquad
 S_\varepsilon=\tfrac12\sum_{p\in P} a_p\xi_p(\varepsilon).
$$
To see this, below \(L\) use \(K_x(p)=(25/12+\log(x/p))/x\) and \(\vartheta(L)\ll L\). Above \(Z\) the exact tail inequality in the preceding note gives \(O(X/Z)=O(x^{-1})\). At \(q\) bound \(4\log q/q\ll_B \log x/x\). The complement estimates are deterministic, whether or not its primes ramify.

Moreover
$$
 V:=\tfrac14\sum_{p\in P}a_p^2\asymp_B \frac{\log x}{x}.
$$
For the upper bound split at \(p=x\). Above \(x\), use \(a_p\le4\log p/p\), summing squares by Chebyshev and partial summation. Below \(x\), bound
$$
 x^{-2}\log x\sum_{p\le x}\log p\,(25/12+\log(x/p))^2\ll \log x/x
$$
using \(\vartheta(v)\ll v\) and the elementary integrable logarithmic-square weight, or by dyadic subdivision. For the lower bound on \(x<p\le2x\), \(K_x(p)\ge\Phi(1/2)/x\) and \(K_X(p)\le(25/12+\log q)/X=O_B(\log x/x^2)\). The PNT gives \(\sum_{x<p\le2x}(\log p)^2\asymp x\log x\), and omitting one prime does not affect the order.

For \(2j\le k\), \(\mathbb E S^{2j}\) is precisely the independent Rademacher moment: expanding it, every monomial with a nonempty odd-exponent support has mean zero. The moment is at most \((2j-1)!! V^j\), by counting pairings (a term with repetitions may be counted more than once). Therefore for every fixed \(0<\delta<1/2\), outside a proportion
$$
 O_{B,j,\delta}\big((\log x)^j x^{-j(1-2\delta)}\big)
$$
of this finite family, the centered error is \(O(x^{-\delta})\). For a target exceptional fraction \(x^{-C}\), take \(j\) fixed but large enough that \(j(1-2\delta)>C\). The conclusion holds for either Galois-element weight, with both simultaneously (the deterministic ramified tails still have the same bound). By nonnegativity the original uncentered left-hand side is bounded above by \(A/2+O(x^{-\delta})\) **for every finite prime set** in each such field. This does not replace \(A/2\) by \(2\log q\) at power accuracy; the rational prime comparison and the fixed-field unbounded quantifier are indispensable missing inputs.

**Both signs at the square-root scale.** If \(k\ge4\), then \(\mathbb E S=0\), \(\mathbb E S^2=V\), and \(\mathbb E S^4\le3V^2\). Hölder interpolation gives \(\mathbb E|S|\ge\sqrt{V/3}\), so \(\mathbb E S_+=\mathbb E(-S)_+\ge\sqrt{V}/(2\sqrt3)\). For each positive part, its second moment is at most \(V\). The Cauchy–Schwarz inequality, splitting at \(\sqrt V/(4\sqrt3)\), gives probability at least \(1/48\) of exceeding that level, in each direction separately. The deterministic remainder is \(o(\sqrt{V})\). Thus a constant positive fraction has each sign of deviation at least \(c\sqrt{\log x/x}\). An estimate uniform across this finite family cannot gain the logarithm at exponent \(1/2\) with an absolute constant, even at the polylogarithmic log-discriminant heights above.

## 3. Compact bands and a stronger discriminant adversary

Fix one of the compact filters \(\psi\) in the preceding note with support \([-\log R,0]\) and mass \(M\). Apply the same cube to all primes needed for compact observations with \(T\in[x,bx]\), \(b>1\) fixed (for large \(x\) these primes belong to \(P\) except perhaps \(q\)). On each observation the centered normalized moment is a linear form in the same signs, with weights \(\tfrac12\log p\,\psi(\log(T/p))/(Mp)\). The omitted \(q\) is a deterministic \(O_{\psi,b}(\log x/x)\) contribution. Each variance is \(O_{\psi,b}(\log x/x)\) by Chebyshev and is also bounded below at this scale by PNT on a closed interior subinterval where the fixed positive filter has a positive minimum. The same moment bounds hold. For a finite or continuum of \(T\) in that interval, the normalized band functional is \(O_{\psi,b}(1/x)\)-Lipschitz in \(T\): differentiate the smooth test and sum \(\log p/p=O_b(1)\) over the expanded band. A net of mesh \(c x^{1-\delta}\) has \(O_{\psi,b}(x^\delta)\) points, so the exceptional fraction bound remains polynomially small simultaneously for all \(T\) upon increasing the fixed \(k\). This supplies linked finite-window power control without changing the observation's field between neighboring windows; the cube still changes with the overall scale.

There is a separate worst-case construction which improves the earlier all-split discriminant cost. If \(m\) odd primes are specified, with largest at most \(Z\), put \(4\cdot2^m+1\) distinct auxiliary odd primes, outside the list and below \(C[Z+(m+1)2^m]\) for sufficiently large absolute \(C\), using the PNT (the bound can be taken from \(\pi(2Z)-\pi(Z)\) when the 2-power term is smaller). Their signatures are their residues mod 8 and their \(m\) Legendre signs, at most \(4\cdot2^m\) possibilities. Two different auxiliary primes share a signature. Their product \(D\) is positive squarefree, is 1 mod 8, and splits at all specified primes. In particular with all primes through \(Z\) specified, this gives
$$
 \log|\operatorname{Disc}(\mathbf Q(\sqrt D))|
 \le 2(\log2)\pi(Z)+O(\log(2+\pi(Z)))=O(Z/\log Z),
$$
better than the CRT cost \(O(Z)\) for this all-split direction. For a fixed-ratio compact band choose \(Z=\lceil Rx\rceil\); the centered normalized identity-label moment is then half the rational band, tending to \(1/2\) by the PNT and partial summation. For the original paired moment take \(Z=\lceil X\rceil\), so \(q\) splits and the identity-label truncated sum is \(4\log q+O(1)\), using the unweighted evaluation in the preceding note. Thus no error constant/onset uniform up to those field heights can guarantee a decaying centered upper bound from degree, signature and bounded local tests alone. This is an all-split example, **not** a counterexample to an identity-label lower bound; no optimal global discriminant threshold is asserted.

## 4. One chosen field throughout a polynomial range

The same construction can supply the centered **original paired** estimate concurrently at every real scale \(x\le t\le x^A\), for any fixed \(A\ge1\), in almost all fields of a single cube. Choose a prime \(q\in[x^A,2x^A]\), keep this one split parameter throughout, and set \(Z=qx^{2A}\) and \(L=x^{1/3}\). The avoidance and character proof in §1 uses only polynomial upper bounds for \(Z,q\) and the bounded reciprocal sum between \(L\) and \(Z\), so it applies unchanged with constants allowed to depend on \(A\). For each \(t\), \(t\le q\le t^{A+1}\) eventually, and the same tail estimates apply: below \(L\) the error is \(O(t^{-2/3}\log t)\); above \(Z\) it is \(O(qt/Z)\le O(t^{-1})\); the frozen split prime contributes \(O_A(\log t/t)\). In particular the variance is \(O_A(\log t/t)\) for the corresponding weighted sign sum on the *same* cube.

The full centered paired moment is \(O(1/t)\)-Lipschitz in the differential sense: the sum of absolute derivatives after weights \(\log p\) is bounded by the endpoint derivative control in the preceding note, applied at \(t\) and \(qt\), with the latter derivative multiplied by \(q\). Absolute tail estimates justify differentiation on compact scale ranges. On each dyadic scale block \([y,2y]\) use a net with \(O(y^\delta)\) points and mesh \(c y^{1-\delta}\). At the net points the fraction exceeding a fixed multiple of \(y^{-\delta}\) is \(O((\log y)^j y^{-j(1-2\delta)})\) by §2. The sum over all dyadic blocks beginning at \(x\) is \(O((\log x)^j x^{\delta-j(1-2\delta)})\) when \(j(1-2\delta)>\delta\). Increasing the fixed \(j\le k/2\) makes this any prescribed power saving. Lipschitz extension therefore gives a simultaneous bound \(O(t^{-\delta})\) on the entire polynomial range and for every finite prime set in the corresponding one-sided uncentered comparison. This result gives one genuine small-height field per increasingly long range, not a single field for the unbounded sequence of ranges.

## 5. Planted deviations of either sign at lower discriminant cost

The identity-label **lower** band condition is not contradicted by all-split fields. The following separate construction gives both signs. Fix a positive compact filter, an exponent \(0<\delta<1/2\), and an arbitrary amplitude constant \(C>0\). For all sufficiently large \(T\) there are real quadratic fields with logarithmic discriminant \(O_{C,\psi,\delta}(T^{1-\delta})\) whose normalized centered identity-label bands are respectively above \(C T^{-\delta}\) and below \(-C T^{-\delta}\). The two fields may match every prescribed unramified local type at odd primes through \(T^{1-\delta}\), split at 2, and have one separately specified split auxiliary prime of polynomial size, provided that prescription is consistent with the prefix.

Select a closed positive interior subinterval of the log band; there are \(\asymp_\psi T/\log T\) primes there by the PNT, and each normalized weight is \(\asymp_\psi \log T/T\). Plant split, or plant inert, at \(m=\lceil c_\psi C T^{1-\delta}/\log T\rceil\) chosen primes there, avoiding the auxiliary prime. Specify the requested prefix, auxiliary split prime, and some auxiliary odd prime beyond the band and all previously specified primes at which \(D\) is nonsquare, to rule out rational squares. Choose that latter prime to have logarithm \(O(\log T)\) by Bertrand, since the auxiliary prime is of polynomial size. The CRT modulus \(M_0\) for these unit prescriptions and residue 1 modulo 8 has \(\log M_0\ll\vartheta(T^{1-\delta})+m\log T+O(\log T)\). Vary \(D=d+M_0 n\), \(1\le n\le Y=\lceil T^3\rceil\), and take its squarefree part; each candidate gives a real quadratic field of log-discriminant \(\le \log D\).

At any unplanted prime \(p\) in the band, other than the prescribed auxiliary if present, the residues of \(D\) modulo \(p\) occur within one of uniform counts, so the mean of \((D/p)\) is \(O(p/Y)\). Replacing \((1+(D/p))/2\) by the true split indicator changes it only where \(p\mid D\), a fraction \(O(1/p+1/Y)\); this covers square factors and ramification. The unplanted contribution to the mean centered moment is consequently \(O_\psi(1/T)\), since the total absolute weights are bounded. The fixed auxiliary, if in the band, contributes only \(O_\psi(\log T/T)\). The planted contribution has the chosen sign and magnitude at least \(2C T^{-\delta}\) upon choosing \(c_\psi\) sufficiently large. Taking one candidate at least as extreme as its mean gives the assertion in each sign. Repetitions among squarefree parts are harmless for this existence argument.

For the original paired moment take \(T=x\), plant in \((x,2x]\), include the required \(q\) split, keep any common prefix through \(x^{1/3}\), and use \(Z=Xx\), \(Y=\lceil Z^3\rceil\). At unplanted primes in \([x^{1/3},Z]\) the summed mean error is \(O(x^{-1/3}A+Z A/Y)\) by the crude uniform bound, but the useful stronger estimate is \(O_B((\log x)^2/x)\): for the \(1/p\) part use \(a_p\le (25/12+\log x)\log p/x\) below \(x\), and \(a_p\le4\log p/p\) above \(x\); for the \(p/Y\) part use \(ZA/Y\) with \(A=O_B(\log x)\) from the kernel comparison in the preceding note. The deterministic discarded prefix and tail cost \(O_B(x^{-2/3}\log x)\), and weights at planted primes are \(\asymp_B\log x/x\) by §2. Thus either sign of the desired rational-centered paired deviation also occurs at log-discriminant \(O_{B,C,\delta}(x^{1-\delta})\). This is an upper bound on the height needed for a counterexample to field-independent error constants, not a proof of an optimal global discriminant threshold or a contradiction to a fixed-field estimate.

**Provenance and boundary.** The source definitions above were read in the archived and readable versions, not replayed. The arithmetic proof is ordinary CRT, Chebyshev/PNT, quadratic Gauss sums, and independent squareclass characters; the absolute-shtuka use is the linked realization and finite quantitative test, not a new unconditional prime-distribution theorem for a fixed number field. Computation checks finite residues and moments only. The project still needs a mechanism that holds in one specified field on unbounded windows, or another input supplying the released fixed-field comparison.

**Reproducible control.** The [quadratic cube checker](../../computations/check_quadratic_prime_moment_cubes.py), run with Python 3.12.16, verifies 32 actual fields, 256 finite local root counts, the exact low-order moments, and both planted sign examples. It does not sample the asymptotic prime-distribution statement.
