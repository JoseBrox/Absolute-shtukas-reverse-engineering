# CP-058 / CB62 — Exact unsmoothing and the depth-weighted irregularity residual

**Scope:** D/main, F0.5c. This is a deduction on the actual integral local Coleman map and specialization of CB53, not a conjectural uniform bound on Bernoulli irregularity, and not an independent degree lower bound. Keep the actual raw cyclotomic order, the normalization factors and the saturation costs of CB47–49. We distinguish the finite arithmetic certificate from an asymptotic estimate.

## CB62a. Exact elementary factor at every odd prime

Fix an odd prime \(p\) and a positive even \(k\). Write \(j_{p,k}\) for the actual order of the raw bottom cyclotomic moment in the integral-image local \(H^1(\mathbb Q_p,\mathbb Z_p(k+1))\), as in CB53. Use the same norm-compatible cyclotomic system and the same natural Galois action and inverse-character specialization. Write additively in Iwasawa Kummer cohomology. Let
\[
 z=(1-\zeta_{p^m})_m,\qquad u=(1+\zeta_{p^m})_m
\]
be the norm-coherent uniformizer and unit, respectively, in the full inverse-limit Kummer module \(M_\infty\). Norm coherence of \(z\) follows from the cyclotomic product identity. In this module \(u=(\sigma_2-1)z\), with \(\sigma_a\) the cyclotomic action of \(a\in\mathbb Z_p^\times\). Specialization at weight \(k\) evaluates this natural action by \(\chi^{-k}\), as checked in CB53. Define the actual unsmoothed class \(z(k)=\operatorname{sp}_k(z)\), and let \(j^0_{p,k}\) be its order in the same integral local lattice (infinity for zero). The finite primitive-root trace identity of CB48/AP82 gives
\[
 (1-p^k)s_{k+1,p}=2^k\operatorname{sp}_k(u)
                  =(1-2^k)z(k).
\]
Since \(1-p^k\) is a unit, we have the exact order identity
\[
 \boxed{j_{p,k}=v_p(2^k-1)+j^0_{p,k}.}                      \tag{62.1}
\]
It holds in every positive even weight at every odd prime, with infinity allowed. This is a statement on actual integral cohomology, not just removal of an Euler factor from rational period values. In particular its elementary-factor contribution summed over any prime set is bounded by \(\log(2^k-1)<k\log 2\). Dyadic raw orders remain zero by the separate cohomological argument of CB24/AP48.

**Trivial tame branch.** If \(p-1\mid k\), use the exact specialization of the valuation sequence in CB53:
\[
 U_\infty/fU_\infty\ \longrightarrow\ M_\infty/fM_\infty
       \longrightarrow\mathbb Z_p/(1-(1+p)^{-k})\longrightarrow0,
\]
on this tame branch, with \(f=\gamma-(1+p)^{-k}\). The first arrow is injective, the middle term is the actual rank-one torsion-free local lattice by (53.2), and the last cyclic quotient has length \(1+v_p(k)>0\). The coherent uniformizer has valuation one and its class generates this quotient. It follows that \(z(k)\) itself is primitive in the middle lattice:
\[
 p-1\mid k\quad\Longrightarrow\quad
 j^0_{p,k}=0,\qquad j_{p,k}=v_p(2^k-1).
                                                               \tag{62.2}
\]
Thus the full trivial-branch saturation contribution in CB53 is already included in the elementary factor here, not a second factor to be charged again. In particular \(p=3\) agrees with \(j_{3,k}=1+v_3(k)\) by the usual valuation formula for \(2^k-1\).

## CB62b. Nontrivial even branches: exact mod-\(p\) obstruction

If \(p-1\nmid k\), let \(m\) be the unique even integer in \([2,p-3]\) congruent to \(-k\) modulo \(p-1\). Choose an integer \(a\), \(1<a<p\), primitive modulo \(p\). The norm-coherent unit
\[
 u_a=(\sigma_a-1)z
     =\big((1-\zeta_{p^n}^a)/(1-\zeta_{p^n})\big)_n
\]
specializes to a unit multiple of \(z(k)\), because \(a^{-k}-1\) is a \(p\)-unit. In the nontrivial even tame component the full norm-coherent Kummer module and its unit submodule coincide by the valuation sequence. The integral Coleman map of CB53 is an isomorphism on this component. The Coleman series of \(u_a\) is \(f_a(X)=(1-X^a)/(1-X)\), with \(X=1+T\); the root product identity verifies the norm condition. In the same convention as CB53, its measure \(\mu_a\) on \(\mathbb Z_p^\times\) has Amice transform
\[
 \log_p f_a(X)-p^{-1}\log_p f_a(X^p).
\]
For \(m\ge2\) even, use the formal substitution \(X=e^t\) near \(t=0\). The positive-degree coefficients of \(\log f_a(e^t)\) follow by integrating
\[
 \frac{ae^{at}}{e^{at}-1}-\frac{e^t}{e^t-1}
\]
using the Bernoulli generating series. The constant term \(\log_p a\) does not affect these moments. This gives
\[
 \int_{\mathbb Z_p^\times}x^m\,d\mu_a(x)
       =(a^m-1)(1-p^{m-1})\,B_m/m .
\]
This identity is on the integral Coleman measure; evaluation at \(x^{-k}\) gives the specialization on the relevant tame branch, with the exact natural-action convention of CB53. Modulo \(p\), \(x^{-k}\equiv x^m\) on units, and the factors \(a^m-1,\ 1-p^{m-1},\ m\) are units. Also \(B_m\) is \(p\)-integral in this index range, either by its elementary recurrence or the Bernoulli denominator theorem. Thus the actual unsmoothed class is primitive if and only if \(B_m\not\equiv0\bmod p\). In particular
\[
 \boxed{\quad j^0_{p,k}>0
    \ \Longleftrightarrow\
    (p,m)\text{ is an irregular Bernoulli pair}
       \qquad(p-1\nmid k).\quad}                           \tag{62.3}
\]
The condition includes a possible vanishing class, and makes no assumption that its order is one. When the branch is regular, the original raw order is exactly \(v_p(2^k-1)\) by (62.1). Equations (62.2)–(62.3) use no ordinary-point period comparison outside the Fontaine–Laffaille range; in fact no such comparison is required at any weight, since CB53 provides the integral specialization.

For any finite depth bound \(d\), the actual truncated residual after this elementary factor is effectively computable even for a zero class:
\[
 \min(d,j^0_{p,k})=
        \min(d+e,j_{p,k})-e,\qquad e=v_p(2^k-1).
\]
Thus the exact scalar congruence computation of A143 and CB53 at sufficient finite precision computes the new truncation, retaining the CB53 trivial-branch term when converting from the scalar measure valuation. There is no need to test eventual nonvanishing. This is a finite algorithm, not a uniform complexity bound in the input height.

## CB62c. A weighted, same-band arithmetic residual

For a fixed triple retain its actual corrected depths \(d'_p\) and write \(W\) for the set of even weights in one CB45/CB58 band \([L,2L]\), \(k\ge4\), \(n=|W|\). Let \(B\) be a controlled prime cutoff (for example CB58's \(\lfloor\sqrt L/\log L\rfloor\) for large \(L\)). For each odd prime \(p\) define the ordinary irregular index set
\[
 I_p=\{m:2\le m\le p-3,\ m\text{ even},\ p\mid\operatorname{num}(B_m)\}.
\]
Define \(b_p(W)\) to count those \(k\in W\) with \(-k\bmod(p-1)\) in \(I_p\); in particular the trivial tame branch is not counted. The depth-weighted irregular mass is
\[
 \mathfrak I_W(B)=\sum_{\substack{p>B\\p\ {\rm odd,active}}}
                   d'_p\log p\ \frac{b_p(W)}n .
\]
We deliberately include *all* these active primes; the actual CB47 residual set at a particular weight can be smaller and weight-dependent. Since \(\sum_p d'_p\log p\le3h\), this sum is finite for every triple.

For each weight the part of the CB47 truncated raw bottom order mass from odd active primes \(p>B\) is at most
\[
 k\log 2+\sum_{\substack{p>B\\p\ {\rm odd,active}}}
      d'_p\log p\;{\bf1}_{-k\bmod(p-1)\in I_p},               \tag{62.4}
\]
by (62.1)–(62.3) and \(\min(d,e+j^0)\le e+\min(d,j^0)\). This upper estimate charges every irregular branch its entire corrected depth; no high-order irregularity or nonvanishing assumption is made. Averaging over the same \(W\), for every \(\theta>0\) the proportion of weights for which the second term exceeds \(\theta h\) is at most \(\mathfrak I_W(B)/(\theta h)\), by interchange of the finite sums and Markov's inequality. One can intersect this family with the single weighted small-prime family in CB58, using the sum of the two removed proportions; no independence assumption on the primes or on irregular branches is used.

Consequently, a sufficient remaining distribution estimate for the actual CB47 residual is \(\mathfrak I_W(B)=o(h)\) uniformly on the selected bands, with the ordinary controlled terms of CB58 also included. It gives the full raw residual \(o(h)\) per retained weight on a density-one subfamily of the same band by choosing a slowly vanishing \(\theta\). For a prescribed epsilon-height tolerance use the fixed-tolerance positive-fraction band construction of CB58 and the corresponding quantitative weighted estimate. Neither formulation is a new independent lower bound on the actual quotient. The ordinary normalization, local mixed-image saturation and pure transport allowances must still be charged. An unnormalized sum over the full retained rank does not follow from these per-weight statements.

Writing \(i(p)=|I_p|\), an elementary rigorous count is
\[
 b_p(W)\le\min\left(n,\ i(p)\left(\left\lfloor L/(p-1)\right\rfloor+1\right)\right).
                                                               \tag{62.5}
\]
Each index specifies one even residue class modulo \(p-1\) on the length-\(L\) interval. For \(p>2L+1\) the counted indices lie in the actual translated interval of \(-W\bmod(p-1)\), namely the even indices in \([p-1-2L,p-1-L]\). Thus data on that particular near-\(p\) range may be much stronger than a bound on total irregularity.

For any subset of the remaining primes with a verified bound \(i(p)\le I\), the contribution of that subset to \(\mathfrak I_W(B)\) is
\[
 \ll Ih(1/B+1/L),
\]
with absolute implied constant for the bands under consideration. This is a rigorous bound on the corresponding subset, not an extrapolation from numerical evidence to unbounded \(p\). For example Hart–Harvey–Ong's published computation, *Irregular primes to two billion*, arXiv:1605.02398v1, https://arxiv.org/pdf/1605.02398, §1 and Table 2 (pp.1–3), reports \(i(p)\le9\) for all odd \(p<2^{31}\). Using that verified published range as an external computational input gives the displayed bound with \(I=9\) for just those primes. The paper's opening statement and Table 2 were checked from the actual page images; main did not independently repeat their computation. No bound beyond that range is inferred and no heuristic Poisson distribution is assumed. The finite-range statement does not by itself solve the uniform asymptotic problem, because active primes and the weight cutoff grow with the triple.

This isolates an exact sufficient irregularity statistic. In particular regular branches and all trivial branches contribute only the completely controlled elementary factor. More refined use of actual higher valuations can improve (62.4), but merely bounding the number of irregular primes in an unweighted prime interval would not control the depth-weighted quantity \(\mathfrak I_W(B)\) for arbitrary triples.

## Verification and sources

The exact script check_dual_bottom_irregularity.js independently checks the tame mod-\(p\) Kummer criterion for both the unsmoothed and smoothed moment for the listed primes through 43 and even weights through \(4(p-1)\). Over the tame extension \(\mathbb Q_p(\zeta_p)\) restriction is injective on the mod-\(p\) cohomology by restriction-corestriction. The actual restricted unsmoothed Kummer product is
\[
 \prod_{a=1}^{p-1}(1-\zeta_p^a)^{a^k\bmod p}.
\]
If its valuation is nonzero modulo \(p\), it cannot be a \(p\)-th power. Otherwise remove the uniformizer factor (a \(p\)-th power) and test the remaining unit product of the actual factors \((1-\zeta_p^a)/(1-\zeta_p)\). The smoothed product is the same construction with \(1+\zeta_p^a\). Raising a unit to \(p-1\) preserves the \(p\)-th-power test and gives a principal unit. With \(\pi=\zeta_p-1\), the unit group \(U_1=\mu_p U_2\) and the convergent logarithm on \(U_2\) give \((U_1)^p=U_{p+1}\); this holds also for \(p=3\), since \(v_\pi(p)=p-1\). Hence the exact test is whether the raised unit minus one is divisible by \(\pi^{p+1}\). The finite ring \((\mathbb Z/p^2\mathbb Z)[\pi]/(\Phi_p(1+\pi))\) suffices because \(2(p-1)\ge p+1\) for \(p\ge3\). Valuations below this precision are read from the unique minimum of coefficient valuations times \(p-1\) plus the basis exponent. These tests are on actual finite Kummer products, not arbitrary period-coordinate cubes.

There are 532 unsmoothed and 532 smoothed tests; all agree with (62.2)–(62.3) and the elementary factor at mod-\(p\) precision. The independently computed irregular index sets in this finite range contain precisely \((37,32)\). The script also tests finite interval counts and truncated order identities. These are not computations of higher infinite-level Iwasawa orders or of global Selmer groups; the integral higher-order elementary-factor theorem follows from the norm-coherent specialization identity, not from the finite checks.

The ordinary Coleman map input, specialization and measure convention are exactly CB53, with Sharifi's exposition of the Coleman exact sequence (section on the Coleman map, https://www.math.ucla.edu/~sharifi/notes/iwasawa.pdf), local duality and Shapiro. The new elementary unsmoothing and negative-index Bernoulli criterion use actual \(1-\zeta\) and \(1+\zeta\) unit identities and the Coleman transform just computed. Earlier project CB26/AP49 concern the smoothed scalar test in their restricted ranges; do not identify their raw scalar valuations with the general actual cohomological order without CB53's correction. The external computation citation above is finite-range only. No independent expert review or kernel verification, no uniform estimate for the unrestricted larger-prime residual, no marked global lower bound, AP4 or RAG-P1.
