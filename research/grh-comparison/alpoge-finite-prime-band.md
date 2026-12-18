# A finite prime band for the Alpöge zero-free-half-plane input

**Status.** Exact finite-kernel transfer and sharp information bound. The power saving required on the band is not proved. This is distinct from CP137's local Euler factors and CP104/110's critical-line Artin positivity tests.

## 1. The exact source benchmark

The original project's [M40988:12–16](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L16) defines
$$
 \Phi(v)=\int_0^v \frac{1-(1-u)_+^4}{u}\,du.
$$
[M29208:18–37,50–58](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L18-L58) uses \(K_t(p)=\Phi(t/p)/t\), a Galois-element weight \(w_c(p)\) uniform on the unramified arithmetic Frobenius class (zero at ramified primes), and completely split auxiliary primes \(q\). For \(X=qx\), the exact-endpoint bound on every finite prime set \(S\) is
$$
 \sum_{p\in S}w_c(p)\log p\,[K_x(p)-K_X(p)]
 \le \frac4{|G|}\log q+C x^{-\delta}.
$$
Here \(\exists A\ge1,\forall B,\exists C\), eventually in \(x\), uniformly for the indicated \(q\in[x^A,x^B]\), labels \(c\) and finite \(S\); the field is fixed first. The truncated condition uses \(Z\ge X^2\) and \(X(1-x^{-\delta})\le x'\le X\). [M98999:12–129](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L12-L129) supplies the implication from the latter to the former, paying \(O(X/Z)\) and an endpoint error. [M64602:13–26](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64602.lean#L13-L26) then uses the separate split-prime abundance input to continue the centered prime series. [M48539:37–65](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48539.lean#L37-L65) relates the weights to degree-one primes of subfields; [M48857:15–25](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48857.lean#L15-L25) separates those terms from the absolutely convergent higher-power remainder.

At [Sutherland's readable pin](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14), these first two inputs are [FrobeniusWeight, lines 18–58](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/FrobeniusPrimeSums/FrobeniusWeight.lean#L18-L58) and [weightedPrimeSumBound_of_truncated, lines 12–129](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/14-l-function-zeros/src/P/GaloisPrimeEstimates/ArithmeticDegree/WeightedPrimeSumBoundOfTruncated.lean#L12-L129). Original [M13623:7–14](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13623.lean#L7-L14) maps \(w750324,w640480,w562178\) respectively to regularized Artin holomorphy, regularized Artin GRH, and announced Artin holomorphy. [M86128:7–19](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M86128.lean#L7-L19) has **two** inputs: \(w568843\) supplies the Galois prime-estimate package, while \(w850815\) is the extra quantified profile/degree estimate ([M33881:20–42](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33881.lean#L20-L42)). The [Further Theorems checks](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#artingeneralizedriemannhypothesis) separately cover the two unconditional regularized statements, not new independent proofs of the corresponding conditional wrappers. The source paths and displayed hypotheses were inspected; no Lean replay was performed here.

## 2. One compact positive band made from the same kernel

Set \(F(y)=e^{-y}\Phi(e^y)\). Direct integration gives
$$
 F(y)=
 \begin{cases}
 4-3e^y+\frac43 e^{2y}-\frac14 e^{3y},&y\le0,\\
 (25/12+y)e^{-y},&y\ge0.
 \end{cases}
$$
These two analytic branches agree through the fourth derivative at zero. Their analytic difference, right minus left near zero, is
$$
 e^{-y}\int_1^{e^y}(1-u)^4/u\,du
   =y^5/5+O(y^6).
$$
Thus for \(D=d/dy\), in distributions,
$$
 D(D-1)(D-2)(D-3)(D+1)^2 F=24\delta_0.
$$
The coefficient is the jump of the fifth derivative, not the sixth. Every classical term vanishes on each open branch; no derivative of a delta survives.

Put \(h=\log2\), \(k=\log3\), and let \(E_u f(y)=f(y+u)\). Define a single filter
$$
 \psi=(E_h+E_k-2)(E_h-2)(E_h-4)(E_h-8)(E_h-1/2)^2 F.
$$
Indeed
$$
 E_h-e^{ah}=\int_0^h e^{a(h-u)}E_u(D-a)\,du,
 \qquad
 E_h+E_k-2=\left(\int_0^h E_u\,du+\int_0^k E_u\,du\right)D.
$$
These identities follow by integrating the derivative of \(e^{a(h-u)}f(y+u)\); the operator identities extend to distributions. Composing them exhibits \(\psi\) as 24 times a positive convolution of interval densities reflected to the negative half-line. Its support is \([-5h-k,0]=[-\log96,0]\); it is positive in the interior, and zero at both endpoints. In particular its mass \(M=\int\psi>0\).

**Exact prime-window transfer.** For any \(T>0\),
$$
 B_c(T)=\sum_{T<p<96T}w_c(p)\frac{\log p}{p}\psi(\log(T/p)).
$$
If \(Q(z)=(z-2)(z-4)(z-8)(z-1/2)^2=\sum_i b_i z^i\), its kernel at each prime, before multiplication by \(w_c(p)\log p\), is exactly
$$
 \frac1p\psi(\log(T/p))
 =\sum_i b_i\left[K_{2^{i+1}T}(p)+K_{3\cdot 2^iT}(p)-2K_{2^iT}(p)\right].
$$
The coefficients are rational. The cancellation is at each prime on the **same** marked arithmetic data, not an exchange of separately divergent prime sums. The two ends are exact at every prime and restriction. Equivalently this is a finite linear combination of paired differences of precisely the original kernel, with ratio 2 or 3 and no assumption that these ratios are auxiliary split primes in the source theorem.

**No Mellin loss on the relevant strip.** For \(J(s)=\int\psi(y)e^{-sy}\,dy\), the convolution formula gives
$$
 J(s)=24\frac{e^{sh}+e^{sk}-2}{s}
  \prod_{a\in\{1,2,3,-1,-1\}} e^{ah}\frac{e^{(s-a)h}-1}{s-a},
$$
with removable values used. Thus \(J(s)\ne0\) for \(-1<\Re s\le0\). In \(\Re s<0\) the sum of the moduli of the two exponentials in the first factor is strictly less than 2. On \(\Re s=0\), equality requires both phases to be 1, which by irrationality of \(\log2/\log3\) occurs only at the removable value zero. The other roots lie on \(\Re s=a\). Replacing the first factor by a single repeated-step difference already gives a positive compact band, but also introduces spurious Mellin zeros on \(\Re s=0\).

**Arbitrarily short fixed rational bands.** The two-scale construction allows \(h=\log((N+1)/N)\) and \(k=\log((N+2)/(N+1))\) for any integer \(N\ge1\). These logarithms are rationally independent: any integer relation between the logarithms would give a multiplicative relation, and valuation at a prime of \(N+1\), coprime to \(N\) and \(N+2\), forces the exponents to agree; the remaining ratio \((N+2)/N\ne1\) forces both to vanish. All kernel coefficients and dilation ratios stay rational. Here \(k<h\), so the prime ratio is \(e^{6h}=(1+1/N)^6\), tending to one. The mass is \(\asymp h^6\). The normalized density \(\psi/M\) has total variation \(O(h^{-1})\): use one of its normalized exponential interval densities, whose total variation is at most twice its maximum \(O(h^{-1})\), and convolve with the remaining probability densities. Thus a normalized prime-sum estimate obtained by partial summation loses only \(O(h^{-1})\), even though separately evaluating the signed unnormalized endpoint terms and dividing by their mass can magnify errors by \(O(h^{-6})\). The analytic continuation criterion fixes the band before sending \(T\) to infinity; it does not assert that a moving-band bound gives the same result.

## 3. Exact conditional input supplied by this band

For arbitrary bounded prime coefficients \(a_p\) put \(B_a(T)=\sum_p a_p\log p\,\psi(\log(T/p))/p\). If
$$
 B_a(T)=\alpha M+O(T^{-\delta}),\qquad 0<\delta\le 1/2,
$$
then the Dirichlet series \(D_a(w)=\sum_p a_p\log p\,p^{-w}\) has \(D_a(w)-\alpha/(w-1)\) holomorphic on \(\Re w>1-\delta\). For \(\Re s>0\), absolute summation and \(T=p e^y\) give
$$
 \int_1^\infty (B_a(T)-\alpha M)T^{-s}\frac{dT}{T}
   =J(s)D_a(1+s)-\alpha M/s+H(s),
$$
where the entire correction \(H\) comes only from \(p<96\) and the subtraction of their bounded log intervals. The left side is holomorphic for \(\Re s>-\delta\). Subtract \(\alpha J(s)/s\) on the right; the difference of constants divided by \(s\) is removable because \(J(0)=M\). Divide near the closed strip by the nonvanishing multiplier; patch to the original series on \(\Re s>0\) by uniqueness. No division is needed at possible zeros of \(J\) lying strictly to the right.

There is also a centered, **one-sided** acceptance test. Let \(B_{\mathbf Q}\) use all rational primes with \(a_p=1\), and suppose for every \(c\in G\)
$$
 B_c(T)-\frac{B_{\mathbf Q}(T)}{|G|}\le C_cT^{-\delta}
$$
eventually on the same band with the same field and data. The sum of the differences is exactly zero for \(T\) beyond the ramified primes. Adding the other upper bounds yields the matching lower bound for each label. Thus every \(D_c(w)-D_{\mathbf Q}(w)/|G|\) is holomorphic in \(\Re w>1-\delta\), **without requiring an error estimate for the rational prime count** at this stage. The subfield identity in M48539 then gives a holomorphic logarithmic derivative for \(\zeta_{L^H}/\zeta_{\mathbf Q}\) throughout that half-plane, because terms from residue degrees or powers \(\ge2\) converge absolutely in \(\Re w>1/2\). The finitely many ramified Euler corrections are holomorphic there. Integrating on the simply connected half-plane yields a nonvanishing holomorphic continuation of the quotient, normalized at a point with \(\Re w>1\).

Likewise pairing with a nontrivial irreducible character cancels the rational series by \(\sum_c\chi(c)=0\). The unramified first-power term is its exact Artin logarithmic-derivative term; the higher powers and finitely many ramified terms are holomorphic in the indicated range. Exponentiation gives a nonvanishing holomorphic continuation of each such Artin factor there. Thus if the centered bound could be proved for every \(0<\delta<1/2\), it would give the right open half-plane for the nontrivial factors; the rational factor, functional equation and critical-line question must still be treated at their own scope. This does not reproduce M86128's extra Artin positivity input. The source's one-sided inequality alone cannot be applied termwise to this signed finite combination, and signs or growing scale constants cannot be silently discarded.

**Calibration against the earlier Landau criterion.** For a fixed Galois \(L/\mathbf Q\), even the single *absolute lower* bound \(B_{1}(T)-M/|G|\ge-C T^{-\delta}\) suffices for Dedekind zero-freeness in \(\Re w>1-\delta\). Use the classical Landau argument already applied to a different kernel in [repository Chapter 61, PL1–2](../../manuscript/61-prime-sum-landau-transfer.md). In this normalization \(D_1(w)=-|G|^{-1}\zeta'_L/\zeta_L(w)\) plus a holomorphic correction for \(\Re w>1/2\). A hypothetical real abscissa of convergence of the Mellin transform of the eventually nonnegative function \(B_1(T)-M/|G|+C T^{-\delta}\), above \(-\delta\), must be a real pole by Landau. At any such pole \(s=\rho-1\), with \(\rho\) a real zero of \(\zeta_L\) of multiplicity \(m\), the residue is \(-m J(s)/|G|<0\); this contradicts nonnegativity as real \(s\) approaches the pole from the right. The correction for the finite initial interval is entire. No zero, real or nonreal, then remains in the open strip, because \(J\) is nonzero there. An absolute *upper* bound instead has the opposite real-pole sign and the same argument does not work.

Conversely, Dedekind GRH for that top field gives the absolute two-sided compact-band error \(O_L(T^{-1/2}\log^2(2T))\) for every label, by partial summation with the GRH part of [Lagarias–Odlyzko, §9](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=39). Indeed the prime counting function with \(w_c(p)\log p\) weights is \(Y/|G|+O_L(\sqrt{Y}\log^2(2Y))\) (prime-power contributions of order at least two have this error scale); the test \(\psi(\log(T/y))/y\) is supported on \([T,96T]\), with derivative \(O(T^{-2})\) there and zero endpoints. Thus the one absolute lower test for the identity label for every \(0<\delta<1/2\) is an exact fixed-field GRH criterion with this particular compact filter, not an estimate obtained from the common integral system.

## 4. Sharp one-pair information radius and actual fields

Assume \(X\ge x\ge1\) and \(Z\ge X\). For \(p>Z\) the exact polynomial identity is
$$
 K_x(p)-K_X(p)=3(X-x)/p^2-\frac43(X^2-x^2)/p^3+\frac14(X^3-x^3)/p^4.
$$
Indeed \(-\partial_t K_t(p)=p^{-2}(3-\frac83t/p+\frac34(t/p)^2)\) for \(t\le p\), whose bracket decreases from 3 to \(13/12\). For \(p\le t\), \(-\partial_t K_t(p)=(13/12+\log(t/p))/t^2\); hence all increments are nonnegative. If \(\vartheta(v)=\sum_{p\le v}\log p\le C_\vartheta v\) (for instance the Chebyshev upper bound), Abel summation gives
$$
 \sum_{p>Z}\log p\,[K_x(p)-K_X(p)]\le 6 C_\vartheta(X-x)/Z.
$$
For the endpoint error at \(x'\le X\), sum the derivatives over \(p\le t\) and \(p>t\). The log term below \(t\) sums to \(\int_1^t\vartheta(v)dv/v\), and the squared-prime tail above \(t\) is \(\le 2 C_\vartheta/t\). Therefore the total replacement error is \(\le(97/12) C_\vartheta\log(X/x')\). At the original shifted endpoint this is \(O(x^{-\delta})\) uniformly once \(x^{-\delta}\le1/2\). Consequently the source's transfer implication remains valid with \(Z\ge\max(X,(X-x)x^\delta)\), instead of \(Z\ge X^2\). This is a smaller sufficient cutoff in the transfer, not a new proof of the required truncated prime estimate.

**Sharpness from actual quadratic fields, not synthetic arrays.** Fix all split/inert local data at odd primes \(p\le Z\), prescribe splitting at 2, and require a fixed auxiliary prime \(q\le Z\) to split. For any \(R\ge Z\), any added split/inert prescription at the odd primes through \(R\) is realized by a single real quadratic field. Choose unit residues with the requested Legendre symbols, and impose residue 1 modulo 8. Choose a prime \(r\in(R,2R)\) (for integral \(R\ge2\), by Bertrand) and impose a nonsquare unit at \(r\). CRT gives a positive representative \(0<D<8r\prod_{3\le p\le R}p\); the nonsquare at \(r\) guarantees degree two. The squarefree part has precisely the requested local types; \(\log |\mathrm{Disc}|\le \vartheta(R)+O(\log R)\). The local algebras through \(Z\), not merely their degree-one ranks, are fixed. The real signature is fixed too.

The split-label completion tail is \(\sum_{p>Z}\mathbf1_{\rm split}(p)\log p\,[K_x(p)-K_X(p)]\), since both inert and ramified primes contribute zero. It is between zero and the entire unweighted tail. Prescribing all primes through \(R\) inert or all split after \(Z\) approaches the two bounds as \(R\to\infty\), by absolute convergence. The **exact** minimax error for estimating the full moment from *only* those prescribed finite local algebras and the signature is half this unweighted tail. The midpoint attains it. The PNT \(\vartheta(Y)\sim Y\) gives \(\sum_{p>Z}\log p/p^2 \sim 1/Z\); if \(Z/X\to\infty\) and \(X>x\), the minimax error is \((3/2+o(1))(X-x)/Z\). Even for all \(Z\ge X\to\infty\), the two derivative bounds already give matching order. This is an information bound with no field identifier, discriminant bound or inter-prime datum available to the estimator.

For several pairs \((x_i,X_i)\) using the same prime label and finite list, a signed linear combination has exact minimax error \(\frac12\sum_{p>Z}\log p\,|\sum_i\lambda_i[K_{x_i}(p)-K_{X_i}(p)]|\), by choosing the Legendre signs of each summand in the extremizing direction through \(R\). At \(Z\ge\max_i X_i\), if the first nonzero moment \(\sum_i\lambda_i(X_i^j-x_i^j)\) is at \(j=1,2,3\), the error for fixed pairs is asymptotic to its absolute value times respectively \(3/(2Z), 1/(3Z^2),1/(24Z^3)\), by Abel summation and the PNT. If all three vanish, the tail is exactly zero, without an estimate. This is the joint-data reason one can gain from linked long- and short-endpoint comparisons; separately estimated copies do not yield this cancellation.

The minimax statement also allows **adaptive queries of arbitrary primes** after the prescribed prefix. In the deterministic worst-case model, write \(b_p\) for the absolute summand of the chosen functional at \(p>Z\). With at most \(m\) queries the exact error radius is half the sum of all \(b_p\) except the \(m\) largest. For the lower bound feed the algorithm any coherent split/inert answers, e.g. all split on the queried primes. The resulting finite transcript has two completions approaching the opposite extremes of every unqueried weight, by the same CRT proof through arbitrarily large \(R\). Removing \(m\) terms cannot decrease the remaining total by more than the \(m\) largest. Conversely query those largest terms, and output the midpoint of the unknown interval, using the known sign at each prime. Ramified answers cause no additional error because each split indicator is still 0 or 1. This makes no claim about algorithms given a defining polynomial, discriminant bounds, or other global data.

Finally, the field dependence in the source cannot be dropped. Let \(q\in[x^A,2x^A]\) be prime, fix the split prefix through \(x\), and set \(X=qx\); arrange by the same CRT that every prime to \(X\) splits, or that every prime in \((x,X]\) except \(q\) is inert. Both fields have \(q\) split and matching local algebras below \(x\). Their moments on \(S=\{p\le X\}\) differ by \(4\log q+O(1)\) with absolute error. To see this, replacing \(K_t(p)\) by \(4\mathbf1_{p>t}/p\) costs absolute weighted error \(O(1)\), using the derivative estimates above or the same two Chebyshev sums. Mertens' bound \(\sum_{p\le y}\log p/p=\log y+O(1)\) then applies; omitting \(q\) costs \(O(\log q/q)\). One may derive this Mertens bound from \(\log(\lfloor y\rfloor!)=\sum_{n\le y}\Lambda(n)\lfloor y/n\rfloor\), the Chebyshev bound on \(\sum_{n\le y}\Lambda(n)\), and the bounded summed prime-power difference. The all-split finite moment is \(4\log q+O(1)\), in contrast to the source main term \(2\log q\) for degree two. There can be no onset and error constant depending only on degree and such a fixed finite prefix while \(A,B>A,C\) are common. Here \(\log|\mathrm{Disc}|\ll qx\), so dependence on discriminant or other genuinely global data is not ruled out. This family varies with \(x\) and does not contradict the fixed-field theorem.

For the classical Chebyshev and PNT inputs see [Kedlaya, Number Theory, chapter 2](https://kskedlaya.org/ant/chapter-2.html). The [exact control script](../../computations/check_alpoge_finite_prime_band.py), run with Python 3.12.16, checks the polynomial identities, both ends of the compact band, and prescribed Legendre symbols in two actual quadratic fields. It does not numerical-test the asymptotic prime-distribution claim, run Lean, or supply the missing power bound.
