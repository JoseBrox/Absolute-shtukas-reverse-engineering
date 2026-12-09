# CP-059 / CB65–66 — Nonmatching Kummer saturation without full diagonalization and deep-prime residual

**Scope:** D/main, F0.5c. Retain the actual AP42a,b/AP65/AP69 local classes and lattice comparisons, CB38–39/CB49/CB59, and A114's absolute directional lifting theorem. This extends A29/A151 in the bottom-dominated range, without assuming that the full local lattice is diagonal. CB66 refines the previously isolated residual of CB47 and CB62. Neither result gives the independent global lower bound.

## CB65. Exact additional mixed order in a nonmatching, possibly nondiagonal local lattice

Let p>k+2 be odd, k>=4 even, with all the good-normalization hypotheses of CB39/A140/CB59, so the displayed weight scalars and clearing denominator are units. Write t=p^d v, q=t^2, d>0, v a unit, and put a=v_p(d), c_u=v_p(log_p v)-1. Assume the genuinely nonmatching case 0<=c_u<a, with c_u finite. Equivalently t is a p^c_u-th power but not a p^(c_u+1)-th power in Q_p^*. The case of torsion unit part (infinite order) is covered instead by the matching condition of CB59. We use the actual reference class R of AP42a/A140, with top Kummer class of t.

Write X,Z=C+A,H=X-r_p Z for the actual marked zero-valuation classes as before, and use the actual integral-image valuation-zero lattice L. The rational bottom line of H^1(Q_p,Q_p(k+1)) is included into H^1(Q_p,V); denote its saturated integral intersection by L_b. At these good primes L_b is the actual rank-one integral Tate cohomology lattice, by the exact Tate filtration sequence (CB25). Put
\[
 s=\operatorname{ord}_{L}H,\quad
 s'=\operatorname{ord}_{L/L_b}(H\bmod L_b),\quad g=s'-s\ge0,
 \quad L^{\rm quot}=L/(L\cap\mathbb Q_p H).
\]
The two orders are finite by the nonzero top logarithm. In the good normalization that logarithm has valuation d, while Z has top-log valuation 2d. The integral-image top unit logarithm lies in p Z_p; divided by p denote this integral functional on L by \(\lambda_0\). Thus \(\lambda_0(H)\) has valuation d-1. Let \(\nu=\operatorname{ord}_{L_b}C\), with infinity for C=0.

**Theorem.** Suppose
\[
  s'\le d-2,\qquad \nu<\infty,\qquad
  \operatorname{ord}_{L} A\ge\nu+g+1,\qquad
  2d-(2k+1)\ge a.                                         \tag{65.1}
\]
Then the actual mixed-image saturation and exterior orders are exactly
\[
 \begin{split}
 b&=\operatorname{ord}_{L^{\rm quot}}\bar Z=\nu+g,\\
 e&=\log_p[L^{\rm mix}:L^{\rm quot}]=a-\min(c_u,b),\\
 b^{\rm mix}&=\max(c_u,b),\\
 w_2&=\operatorname{ord}_{\wedge^2\Lambda}(\eta\wedge H)
       =s+\min(c_u,b),\\
 w_3&=\operatorname{ord}_{\wedge^3\Lambda}(\eta\wedge H\wedge Z)
       =s+c_u+b .
 \end{split}                                               \tag{65.2}
\]
Here \(\Lambda\) is the actual full integral cohomology image. Unlike CB59, the additional cyclic direction need not lie on the distinguished Z-line. Unlike A151, no full diagonal lattice is required. Conditions (65.1) are sufficient; they are not claimed necessary.

Proof. The primitive vector \(h_0=p^{-s}H\) projects to a vector of exact order g in \(L/L_b\). For any primitive bottom generator B, choose a complementary integral summand and write \(h_0=p^g h'+c_0B\) with h' primitive in that complement. If g>0 then c_0 is a unit. The exterior \(H\wedge C\) has exact order s'+nu in \(\wedge^2 L\). The analytic term has wedge order >=s+nu+g+1 by (65.1). Consequently the actual wedge identity gives \(b=\nu+g\) with no cancellation at that order. This is the CB44 bottom-dominance calculation applied directly to H.

Since s<=s'<=d-2, the functional \(\lambda_0\bmod p\) kills h_0 and descends to \(L^{\rm quot}/p\). If g=0, the image of B is primitive there and has zero top functional; the hypothesis on A implies that \(p^{-b}\bar Z\bmod p\) is a unit multiple of it. If g>0, in the quotient \(p^{-g}\bar B=-c_0^{-1}\bar h'\), and the top functional of h' has valuation d-1-s'>=1. Again \(p^{-b}\bar Z\) is primitive with zero top functional modulo p. This proof uses only the actual saturated bottom and marked quotients, not a basis of period parameters with assumed integral diagonal shape.

Now choose compatible Kummer roots of t so that its cocycle is divisible by p^c_u. The A140 reference binomial cocycle gives \(R/p^{c_u}\in\Lambda\). The top valuation map \(\Lambda\to Z_p\) is onto by integral exactness of the positive-degree Tate filtration (its H^2 vanishes as in CB25). Choose any integral valuation-one lift m_0. Then
\[
 U=R/p^{c_u}-(d/p^{c_u})m_0\in L
\]
has top functional a unit: the first term has top unit logarithm of valuation one, whereas d/p^c_u is p-divisible and the integral top log of m_0 belongs to p Z_p. Therefore \(\bar U\) and \(p^{-b}\bar Z\) are independent modulo p in \(L^{\rm quot}\) and extend to an integral basis. This is the actual primitive independence needed in A151.

From AP42a, after cancelling R in eta and writing the same bottom multiplier beta/psi_0 as A140/A151, the two even analytic tails have order >=2d-(2k+1) by GT24. Thus
\[
 \eta-dm_0\equiv p^{c_u}U+(\beta/\psi_0)Z\pmod{p^a L}.
\]
The scalar beta/psi_0 is a unit. Apply CB49's exact cyclic enlargement: its extra generator in the quotient is the image of this vector divided by d, up to an old integral vector. The numerator has exact order min(c_u,b), so e=a-min(c_u,b), positive since c_u<a. In \(\Lambda/(L\cap\mathbb Q_p H)\) use the valuation splitting and the two independent primitive vectors just found. The order of the remaining eta column is min(a,c_u,b)=min(c_u,b). Its two-column wedge with Z has order b+min(a,c_u)=b+c_u: the U-coordinate of eta is p^c_u modulo p^a, so cannot cancel. Splitting off h_0 gives the plane and triple formulas, and their difference is max(c_u,b). This proves (65.2). No division of a cocycle by an unverified period order was used.

### An effective sufficient range from a single smaller-degree lattice

Assume in addition
\[
       a\ge2,\qquad 1\le c_u<a .
\]
Then A114 applied to **degree one**, not to the full degree k, gives its exact diagonal zero-valuation lattice, with factors p and p^2 in the intrinsic Hodge frame: the valuation exponent a>=2 and unit exponent c_u>=1 meet the threshold of that absolute theorem, and the CB25 determinant proves equality. The integral normalized contraction to degree one kills the original bottom (k>=4) and has unit multipliers on rows 0,1. The actual analytic formulas of AP65 show that the contracted H has both coordinates of valuation d: r_p times the even direction has strictly higher valuation. Its actual order is d-2. In particular s'<=d-2. This only uses a diagonal lattice in degree one.

GT24 gives \(s\ge d-(2k+1)\), since the good-normalization Z is integral and r_p has valuation d. Thus \(g\le2k-1\). Also the last inequality in (65.1) holds since d>=p^a and p>=k+3. Hence the explicit finite-bottom condition
\[
                 \nu\le2d-4k-1                             \tag{65.3}
\]
implies all of (65.1), by the analytic-tail order \(2d-(2k+1)\). This yields an actual exact mixed formula for every such nonmatching unit even when a<k+1, the range not covered by A151's full diagonal proof. Computing b still requires s and s', or the actual joint-order criterion. The separate A151 full-diagonal theorem covers high-order bottom cancellation and zero bottom in its own range; (65.3) does not.

A sharper bound when \(2\le a\le k\) follows directly from A114. For j<i let m0=i-j. In A114's formula the unit exponent is c_u>=1 and the valuation exponent is a>=2, so the term with m>=1 is >=m0+(a-2)m-j; the term with m=0 is >=m0. Therefore the required exponent \(E_j\) is at most \(j+1+\max(0,j+2-a)\) for j<k, and \(E_k=k+1\). The largest exponent is at most \(2k+1-a\) in this range. All Hodge coordinates of H have valuation >=d: the leading analytic X has depth d, while r_p times Z has no smaller valuation (in particular the bottom C belongs to its actual integral bottom Tate lattice). Hence
\[
 s\ge d-(2k+1-a).
\]
Contraction through degree a-1 has exact diagonal lattice by A114 in that degree and kills the original bottom, giving \(s'\le d-a\). It follows that
\[
                  g\le 2k+1-2a.                            \tag{65.4}
\]
If c_u>=nu+(2k+1-2a), (65.2) therefore gives the exact \(b^{\rm mix}=c_u\) without computing g. In particular for a=k, the bound is g<=1.

Actual further examples outside the A151 full-diagonal hypothesis: k=4, p=11 or 13, d=p^4, t=p^d(1+p)^(p^c_u) with c_u=1,2,3. Their raw bottom orders are zero by CB53 and its finite anchor checks; the good normalizations are those of A140. Here a=k, nu=0, and (65.3)–(65.4) give \(b^{\rm mix}=c_u\) exactly on the actual local lattice, even without knowing whether the full lattice happens to be diagonal. At p=37 the raw bottom has order one, so the same formula holds for c_u=2,3. These are eight symbolic actual local parameters at a valuation divisibility below the full-diagonal sufficient threshold; they are not eight runs of the general splitting-field algorithm. The plane/triple orders retain s and g as specified by (65.2); no unsupported exact values for them are supplied.

For c_u=0, (65.2) remains true whenever the actual test s'<=d-2 and the other conditions (65.1) hold; the degree-one diagonal sufficient proof does not cover that unit range. Likewise no arbitrary exceptional dyadic statement is inferred. A29/A152's genuine finite dyadic certificates and capped cases are kept at their stated scopes.

## CB66. Only deep active primes need remain in the cyclotomic inverse residual

Use the single band [L,2L], disjoint depth windows and rank/tolerance accounting of CB45/CB58. Write d'_p for the actual corrected active depths, A for the upper-window factor, N for the number of candidate windows, and S_k for CB47's actual normalization/exceptional set. Use CB47's all-active local inverse estimates with their named modern rational comparison inputs, and CB62's exact integral unsmoothing \(j_{p,k}=v_p(2^k-1)+j^0_{p,k}\) at odd p. The dyadic raw order remains zero. For this calculation A>=2; either fixed A,N in the prescribed-tolerance selection, or the slowly growing choices of CB58 are allowed.

In CB47.3 the residual included every active odd prime in S_k, even with shallow depth. These primes need not remain in the residual. Indeed, by the actual rational weight normalization height bounds and the elementary small-prime sum,
\[
 \sum_{p\in S_k}\log p=O(k\log(2+k)).
\]
For \(p\in S_k\) with \(d'_p<AL\) one has, regardless of cyclotomic vanishing,
\[
 \sum_{p\in S_k,\ d'_p<AL}\min(j_{p,k},d'_p)\log p
          \le AL\sum_{p\in S_k}\log p
          =O(Ak^2\log(2+k)).
\]
This is a noncyclotomic allowance, sublinear at the AP20 cutoff in the stated choices of A. The existing \(F_{p,k}\) allowance on S_k remains paid. Outside S_k, shallow primes have exact zero inverse order by CB39; the middle-window depth sum is <=3h/N and AP66's inverse estimate applies there even for zero bottom. At deep primes outside S_k the ordinary O(k) allowance is <=O(h/A) by the total depth budget. Thus the proof of CB47.4 yields the sharper reduction
\[
 B^-_{k,\mathrm{act,mix}}\le
 C\left(h/N+h/A+A k^2\log(2+k)+\log(2+h)+\sqrt{1+h}\right)
       +2\sum_{\substack{p\ {\rm odd,active}\\d'_p\ge AL}}
                    \min(j^0_{p,k},d'_p)\log p .             \tag{66.1}
\]
We have absorbed the completely controlled elementary-factor contribution O(k) using CB62.1. The mixed-image lcm allowance, finite source sandwiches and reduced layer are charged just as in CB47.4; no inverse estimate at inactive arithmetic places is asserted. The estimate holds even at deep exceptional normalization primes. It does not impose any nonvanishing hypothesis.

For the weighted cutoff \(B=\lfloor\sqrt L/\log L\rfloor\) of CB58, take its actual density-one subfamily. The part up to B in (66.1) is bounded by the previous weighted \(O(L+h/\log L)\), since \(j^0\le j\). Beyond B, define the **deep-only** irregularity statistic
\[
 \mathfrak I^{\rm deep}_W(B,A)=
 \sum_{\substack{p>B,\ p\ {\rm odd,active}\\d'_p\ge AL}}
      d'_p\log p\ \frac{b_p(W)}{|W|},
\]
using the exact irregular branch count \(b_p(W)\) of CB62. The same averaging argument gives deletion fraction at most \(\mathfrak I^{\rm deep}_W(B,A)/(\theta h)\) for threshold theta h on the remaining truncated unsmoothed mass. It may be smaller than CB62's original all-depth statistic; the uniform sufficient condition is now \(\mathfrak I^{\rm deep}_W(B,A)=o(h)\) (or a quantitatively small bound at a prescribed tolerance). Its support contains at most \(3h/(AL\log B)\) primes, by the total active depth budget. This is not a bound on the weighted sum itself: a single unhandled irregular prime could carry much of the depth mass. In particular counting the number of irregular primes without depth weights is not enough.

At fixed epsilon, the ordinary error can be made <=epsilon h+C_epsilon and the initial selected family retains a positive fraction of the original cutoff by CB58. The deep residual remains explicitly additional to that estimate. For slowly growing A,N, the same near-full-exponent growing rank and o(h) ordinary error apply. Do not multiply per-weight estimates by rank without accounting for it. For the special case that all deep primes outside B land in regular or trivial branches on a chosen subfamily, (66.1) has no large-prime residual on that subfamily. There is no uniform proof of such abundance. The explicit finite order algorithm CB62/A143 can certify the residual for any given triple and band, including zeros at any tested precision, without assuming eventual nonvanishing. Neither that finite calculation nor the known finite-range irregularity table solves the asymptotic deep-only weighted problem.

## Verification and limits

The companion exact finite script checks the elementary A114 exponent bounds, the primitive two-column and bottom-dominance lattice identities in finite models, and the anchor residues used for the symbolic parameters. No actual general local splitting-field computation, infinite-level period computation, or independent verification of the full AP63/AP65/GT24/A114 input chain. The extension in CB65 follows from the actual comparison inputs and the exact filtered quotient argument above; finite models are checks, not its proof. CB66 is a deterministic height-sum deduction on CB47/CB62, not a new distribution theorem. No independent marked lower bound, AP4 or RAG-P1.

### Late coordination with A30 and C22: the residual is both deep and high-order

A30/A157 independently obtains the same mixed-order identities in the two-grade diagonal, deep finite-bottom range (without full diagonalization). CB65 retains the general actual primitive-independence criterion (65.1) and the higher-contraction estimate (65.4). C22/AP96.3 independently pays normalization-exceptional primes of bounded depth using their scalar-support height; AP96's additional summed root-removal bound is useful separately from CB58's weighted deletion.

Combine CB66 with A30/A158's moderate-order removal, retaining CB62's exact unsmoothing and all the actual mixed allowances. Set \(R=\max(1,\lfloor\sqrt L\rfloor)\). At the deep odd primes remaining in (66.1),
\[
 \sum_{d'_p\ge AL}\min(R,d'_p)\log p
 \le \frac{3Rh}{AL}.
\]
Consequently in (66.1) one can add \(O(h/(A\sqrt L))\) to the controlled budget and replace the residual by twice
\[
 \mathcal T_k(B,A,R)=
 \sum_{\substack{p>B,\ p\ {\rm odd,active}\\ d'_p\ge AL,\ j^0_{p,k}>R}}
       (d'_p-R)_+\log p ,
\]
after intersecting with CB58's small-prime retained family and paying its \(o(h)\) per-weight bound. The inequality used is
\(\min(j^0,d)\le\min(R,d)+\mathbf1_{j^0>R}(d-R)_+\), including \(j^0=\infty\).
It is sufficient to control the average of this statistic over the same original band \(W\) by \(o(h)\); Markov deletion with a vanishing threshold dominating the normalized mean then retains a density-one subfamily. The exact layer sum of higher truncations can be smaller still. This joint deep/high-order reduction is a synthesis of CB66 and A158, not an estimate of the unrestricted statistic. It pays even heavily occupied irregular branches if their actual unsmoothed orders are moderate. No independent lower bound or new uniform arithmetic distribution result follows.

A30 pin: [CP-A30](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/28ed81245a417a787260ce1d947cc5591f0b6a29/checkpoints/F0-5c-A30-normalized-log-norm-middle-gauge-and-dyadic-orders.md). C22 pin: [CP-C22](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/015bd30bebdc10c566fcbcf43a905b7c76a8fb9a/checkpoints/F0-5c-C22-full-pullback-trace-completed-coefficients.md).
