# AHE19 — Inhomogeneous cusp separation and spacing of exceptional shadows

CP-H04; H-002; F0.7a-H/F0.5c-H. On AHE1–15, H start c2545f3e9acafcbe68222668b98c94f1bfeabaa3 and main adb70887a6a3c0533b3d169d1b91439bb3ed592a. These are independent restricted estimates for the actual full physical size. No conductor-height inequality or period conjecture assumed.

## 1. Grid and full norm

Use AHE14's high-dyadic Q-Frey family, primitive positive L+R=H, even member divisible by 16, and effective radical moduli d_L,d_R,d_H. The actual integral progression, in the sorted real-root frame, is u=d_H j, d_L|j, d_R|D-j, D=H/d_H. In an interior lift put P/Q=u/H in lowest terms, with 0<P<Q. Then
\[
Q\mid D,\qquad d_L\mid P,\qquad d_R\mid Q-P.
\]
In particular every prime of L divides P and every prime of R divides Q-P. This is stronger than merely controlling Q. Write t=L/H, K=K(t), K_c=K(1-t), E=E(t) in the parameter convention. The actual physical lift size (not its normalized distance) is
\[
S_{\rm lift}=\exp(s_{\rm lift})=\frac{4KK_c}{\pi}\left|f(t)-\frac{P}{Q}\right|,
\quad f=1-E/K+\pi/(4KK_c).
\]
The extension size is the minimum over integral lifts; exterior lifts have size >1. Reflection t -> 1-t and P -> Q-P is allowed as a symmetry of this formula, not a change of the original arithmetic Frobenius endpoints.

## 2. A proved subpower bound deep in the cusp

Fix kappa>0 and A>0. Suppose t<=H^(-kappa) (or reflect), Q<=(log H)^A, and all prime factors of LR belong to one fixed finite set S_0. Then for sufficiently large H, with effective constants depending on S_0,kappa,A,
\[
S_{\rm lift}\ge c(\log H)^{-C}.
\tag{19.1}
\]
In particular this implies s_lift >= -epsilon h_F-O_epsilon(1) for every epsilon>0. It is a bound for the minimum if the minimizing shadow obeys the hypotheses, e.g. if D<=(log H)^A and the support/cusp hypotheses hold. It asserts no separation for an unrestricted minimizing shadow or at all finitely many smaller H.

Proof: Let ell=log(16R/L). For 0<t<=1/2 use the convergent K,E power series and the complementary logarithmic expansion ([DLMF 19.5.1–2](https://dlmf.nist.gov/19.5), [19.12.1,3](https://dlmf.nist.gov/19.12)). With t the squared modulus these give, uniformly,
\[
K=\pi/2(1+O(t)),\quad E=\pi/2(1+O(t)),\quad
K_c=\tfrac12\log(16/t)+O(t\log(1/t)).
\]
For the last estimate, the coefficient at t^m is ((1/2)_m/m!)^2<=1 and the complementary constant d(m) is bounded between 0 and log 4 by its digamma recurrence; the m>=1 tail is thus O(t(1+log(1/t))). The ordinary series have bounded coefficients as well. Since ell differs from log(16/t) by log(1-t)=O(t), we have
\[
4KK_c/\pi=\ell(1+O(t)),\qquad f=1/\ell+O(t).
\]
Consequently the actual error satisfies
\[
|\Lambda|:=|P\ell-Q|\le C_0 Q(S_{\rm lift}+t\ell).
\tag{19.2}
\]
For the nonzero form Lambda use the inhomogeneous linear-forms theorem, not the homogeneous integer logarithm bound. Namely ell=4 log 2+sum_(p|LR)(v_p(R)-v_p(L)) log p. Lambda is a rational integer linear combination of logs of fixed positive rational primes and the nonzero rational constant -Q. It cannot vanish: otherwise log(16R/L)=Q/P is nonzero algebraic and its exponential would be transcendental by Hermite–Lindemann, whereas 16R/L is rational. The coefficients have absolute values <=C_1 Q log H. Baker–Stewart [*Further aspects of transcendence theory*, §2, pp.153–154](https://www.numdam.org/article/AST_1977__41-42__153_0.pdf) records the explicit bound
\[
|\Lambda|>(B\Omega)^{-(16nd)^{200n}\Omega\log\Omega'},
\qquad \Omega=\prod_i\log A_i,\quad\Omega'=\Omega/\log A_n
\]
for algebraic coefficients and logarithmic bases, degrees <=d and multiplicative heights bounded by B and A_i>4. Here d=1, use A_i=max(8,p_i) and B>=max(8,C_1 Q log H); include a spare prime with coefficient zero if necessary to ensure n>=2. Thus for fixed S_0 the lower bound is c(log H)^(-C). The error Q t ell decays as a power of H times a polylogarithm, negligible compared to it. Divide (19.2) by Q (which is itself polylogarithmic). This proves (19.1). On this family AHE5 gives h_F=(1/2)log H+O(log log(2H)); the stated additive logarithmic inequality follows, asymptotically. No use of abc.

**Growing support refinement.** For any fixed 0<A<1/400 the fixed support hypothesis can be dropped, retaining the cusp and shadow bounds, with the conclusion log S_lift >= -o(log H), uniformly. Indeed the bases can be all primes of 2P(Q-P), together with a spare fixed prime if needed. Their product is <=C Q². For n distinct primes, log(n!)<=sum log p<=2 log Q+O(1), so n log n<=(2+o(1))log Q uniformly as Q grows. Consequently (16n)^(200n) <= C_delta Q^(400+delta) for every delta>0. The remaining factors Omega log Omega' have size Q^{o(1)}: split the sum of log log A_i into finitely many small primes and large primes where log log A_i/log p is arbitrarily small. The log Omega' factor itself is at most O(log Q). Absorb these into delta. The logarithm of B Omega is O(log log H+log Q). For A<1/400 choose delta small enough that A(400+delta)<1. The Baker bound then has negative logarithm O((log H)^{A(400+delta)} log log H)=o(log H), and Q t ell remains negligible. Dividing by Q loses only O(log log H). Bounded Q is covered by the fixed support argument. The exponent 1/400 is a conservative consequence of the actual inhomogeneous theorem constant, not an optimal analytic threshold.

## 3. Uniform spacing in small-shadow strata

Fix eta>0 and A>0. In each dyadic height band X<=H<=2X, for all sufficiently large X, **at most one primitive ordered pair (L,R) per reduced shadow P/Q** has
\[
Q\le(\log(2X))^A,\qquad S_{\rm lift}\le H^{-\eta}.
\tag{19.3}
\]
Here L,R may be ordered consistently without reflection, and a pair is counted once for this shadow. This gives O((log X)^(2A+1)) pairs of height <=X with some such sufficiently small shadow/size. It does not imply a uniform lower bound, even for one fixed shadow.

Proof: AHE14's derivative identity (write w_0=pi/(4KK_c)) gives
\[
\frac{df}{d\log(L/R)}
 =t(1-t)f'(t)
 =\tfrac12\{t(1-t)+(f(t)-t)^2+w_0^2\}.
\]
On 1/(2X)<=t<=1-1/(2X), A_t=4KK_c<=C(1+log X) by the same cusp estimates and compactness. Thus this derivative is >=c(1+log X)^(-2). If two lifts obey (19.3) at the same shadow, their f-values differ by <=C X^(-eta), since A_t/pi>=pi. By integration between the two t-values,
\[
|\log((L_1/R_1)/(L_2/R_2))|\le C(1+\log X)^2 X^{-\eta}.
\]
Hence the same upper bound (up to an absolute factor) holds for the absolute difference of this quotient from 1, for large X. For distinct primitive pairs the quotient is not 1. Its prime bases belong to P(Q-P), and its integer exponents have maximum B<=C log(2X). Matveev's real-field bound in [Bugeaud–Mignotte–Siksek, *Classical and modular approaches to exponential Diophantine equations I*, Theorem 9.4, p.16](https://arxiv.org/pdf/math/0403046) gives
\[
\log\left|\prod_{p|P(Q-P)} p^{b_p}-1\right|
>-C(P,Q)(1+\log B),\qquad
C(P,Q)=1.4\cdot 30^{n+3}n^{4.5}\prod_{p|P(Q-P)}\log p .
\]
Here field degree is 1, bases positive integers, so modified height is log p. Ignore bases of zero exponent or retain them with the same bound. For n=0 distinct pairs are impossible; for n>=1 the theorem applies. Uniformly C(P,Q)<=C_delta Q^delta for any delta>0: log C is O(1)+O(n)+4.5 log n+sum log log p, and sum log p<=2 log Q; splitting off the small primes proves the assertion. Taking delta<1/A gives a lower bound exp(-o(log X)), contradicting the preceding power-small upper bound. This proves spacing and the count (O(log^(2A) X) possible shadows per band). The argument uses the derivative with respect to the logarithmic ratio, not a fixed lower bound on t away from the cusp, so also covers varying small shadows close to the boundary.

For one fixed reduced shadow and distinct pairs H_1<=H_2 satisfying S_lift<=H_i^(-eta), all sufficiently large pairs have t in a fixed compact subinterval about the unique t_*=f^{-1}(P/Q). There the derivative of the logarithmic ratio is bounded below. Applying Matveev to their ratio with B<=C log H_2 gives
\[
1+\log\log H_2\ge c_{P,Q}\eta\log H_1-O_{P,Q}(1).
\]
Thus any sequence of successive such pairs is extraordinarily lacunary, but the theorem does not forbid infinitely many sufficiently widely separated heights.

## 4. The inverse-target problem is genuine

For fixed P/Q, if t_* were algebraic, Matveev with the additional fixed algebraic positive base t_*/(1-t_*) would give a polylogarithmic full-size lower bound for all sufficiently large pairs in that shadow. The form is nonzero except when t=t_*, which for rational t_* is at most one primitive pair. Nothing here proves t_* algebraic. Nor is qualitative transcendence of t_* enough for the required irrationality measure against the constrained prime-support ratios.

Exact f(t)=P/Q on a rational Legendre parameter is precisely an algebraic splitting of the Hodge decomposition in the algebraic de Rham space (the complementary class lies in H^{0,1}). It is a case of Katz's question on algebraic Hodge splittings implying CM ([Katz, *p-adic interpolation of real analytic Eisenstein series*, Ann. of Math. 104 (1976), §4.0.8, p.501](https://doi.org/10.2307/1970966)). These high-dyadic rational Frey curves have nonintegral j at an odd multiplicative prime: among primitive gaps with an even member divisible by 16, at least one odd member exceeds 1. They cannot be CM. One cannot infer algebraic Hodge-splitting impossibility from ordinary linear independence of periods: in rectangular periods the relevant vanishing is a quadratic period/quasiperiod relation. Neither Katz's question nor a period algebraic independence conjecture is used as a known lower-bound theorem here. The exact finite scan AHE21 supplies genuine nonzero checks, not a replacement for this uniform obstruction.

**Scope:** the deep cusp with a sufficiently restricted shadow and the spacing theorem are unconditional. General small-conductor interior shadows of growing denominator, the quantitative approximation to the actual inverse target on a compact shape, and low-dyadic AHE7 remain open. No uniform Milestone 2 or asymptotic counterexample is claimed.
