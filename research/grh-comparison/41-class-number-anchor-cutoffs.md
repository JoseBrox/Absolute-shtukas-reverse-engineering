# CP-060 / CB67 — Generalized Bernoulli anchors and a nearly linear weight-band prime cutoff

**Scope:** D/main, F0.5c. New unconditional-in-the-local-Coleman-inputs aggregate branch estimate for the actual unsmoothed cyclotomic orders of CB53/62. It improves CB54/58 and the simultaneous and weighted cutoff results AP91/96/A147. It does not assume Ferrero–Washington, a distribution of irregular primes, nonvanishing at positive integer weights, or the independent marked degree lower bound. The larger-prime residual remains open.

## CB67a. One aggregate class-number budget for all nontrivial even branches

Fix an odd prime p. Use the actual norm-coherent cyclotomic uniformizer z=(1-zeta_(p^n)) and its integral specializations z(k) from CB62. For positive even k the order j^0_(p,k) is its order in the actual free integral H^1(Q_p,Z_p(k+1)); allow infinity. On the trivial even tame branch p-1|k it is zero by CB62.2. We treat all other even branches together, rather than estimating a large negative integer Bernoulli anchor separately for each branch.

Choose an integer a in [2,p-1] primitive modulo p. For nontrivial even b mod p-1, the norm-coherent unit u_a=(sigma_a-1)z specializes at every k=b mod p-1 to a unit times z(k): the multiplier is a^(-k)-1. This is the natural-action inverse-character specialization of CB53, not evaluation at a^k. Let mu_a be the actual integral Coleman measure of u_a, with transform
\[
 {\cal L}_a(X)=\log_p f_a(X)-p^{-1}\log_p f_a(X^p),
 \qquad f_a(X)=(1-X^a)/(1-X),\quad X=1+T.
\]
Use the integral even-branch isomorphism of CB53/62. Define the restricted power series in z_0 in Z_p
\[
 F_{b,a}(z_0)=\int_{\mathbb Z_p^\times}
        \omega(x)^{-b}\langle x\rangle^{-z_0}\,d\mu_a(x).
\]
Its coefficient of z_0^n has valuation at least n-v_p(n!)>=n/2 by the same logarithm/exponential coefficient estimate as CB54. At positive even k on branch b the exact valuation of this series equals j^0_(p,k), with infinity retained. Indeed the component of u_a is related to the actual z(k) by the unit above; neither a period basis nor the elementary factor 2^k-1 is being divided out of an assumed scalar lattice.

Use the single **parameter** z_0=-1 on every branch (it is not a positive-weight cohomology class). Set chi=omega^(-b-1), a primitive odd Dirichlet character modulo p. Write
\[
 B_{1,\chi}=\frac1p\sum_{x=1}^{p-1} x\chi(x).
\]
Then the exact analytic anchor is
\[
 \boxed{F_{b,a}(-1)=(a\chi(a)-1)B_{1,\chi}.}                 \tag{67.1}
\]
Here a chi(a)-1 is a unit since b is nontrivial and a is primitive modulo p. We give a finite Fourier proof to fix the sign and factor of p.

The transform of the measure x mu_a is D L_a(X), D=X d/dX. Put G(X)=X/(1-X)-a X^a/(1-X^a); the apparent singularity at 1 is removable with value (a-1)/2. Then D L_a=G(X)-G(X^p). At X=xi a nonidentity p-th root of unity, differentiation of the geometric sum gives
\[
 \xi/(1-\xi)=-p^{-1}\sum_{s=0}^{p-1}s\xi^s-1 .
\]
For r=1,...,p-1 let s_r be the representative in [1,p-1] of a^{-1}r mod p. It follows at these roots that D L_a is the value of the polynomial
\[
 C(X)=\sum_{r=1}^{p-1}c_rX^r,\qquad
 c_r=(a s_r-r)/p-(a-1)/2.
\]
Indeed the first term of this polynomial gives the difference of the two finite derivative sums, while the second term uses the sum of the nonidentity monomials equal to -1. At X=1 both D L_a and C vanish, since sum_r (a s_r-r)/p=(a-1)(p-1)/2. The Amice transform evaluated at the p-th roots is the discrete Fourier transform of the actual measure on residue classes modulo p. This uses convergent evaluation on |X-1|<1 and the fact that a character x->xi^x is constant on these residue classes. Inversion over Q_p(xi) shows that the mass of x mu_a on r+pZ_p is exactly c_r (zero on pZ_p). Since F_{b,a}(-1) is the integral of chi(x)x against mu_a and sum chi=0, substitution r=a s mod p gives (67.1). For a=2 the masses are -(-1)^r/2, in agreement with CB53's alternating measure formula. No p-adic L-value at a negative weight outside the cohomological specialization range is identified with a class by this calculation.

Let
\[
 H_p=v_p(h^-_p),\qquad h^-_p=h(\mathbb Q(\zeta_p))/h(\mathbb Q(\zeta_p)^+)
\]
be the valuation of the classical relative class number. In the p-adic embedding of the character values, B_{1,chi} is integral unless chi=omega^-1: reduce the numerator modulo p, using the power sum on F_p^*. For that exceptional character it has valuation -1. The classical relative class-number formula is
\[
 h^-_p=Q\,2p\prod_{\chi\ {\rm odd}}(-B_{1,\chi}/2),
\]
where the CM unit index Q is 1 or 2 (only that it is prime to p matters; the quotient of units by roots of unity and real units is killed by 2, since u/bar u is a root of unity). See Fukuda, *Relative class numbers of subfields of the p-th cyclotomic field*, J. Théor. Nombres Bordeaux 34 (2022), 135–140, p.136, DOI 10.5802/jtnb.1195, https://www.numdam.org/item/10.5802/jtnb.1195.pdf, general abelian relative class-number formula and generalized Bernoulli definition. The source formula and definitions were checked against its actual page image. The product over odd characters is the same product as the indicated norms over imaginary cyclic subfields. In particular every factor is nonzero. The nontrivial even b in (67.1) give precisely the odd characters other than omega^-1. Therefore with
\[
 m_b=v_p(F_{b,a}(-1))=v_p(B_{1,\omega^{-b-1}}),
 \qquad \boxed{\sum_{b\ {\rm even,nontrivial}}m_b=H_p,}       \tag{67.2}
\]
all m_b are finite nonnegative integers. Moreover H_p<=p: each complex character sum divided by p has modulus at most (p-1)/2; applying the formula gives h^-_p<=4p ((p-1)/4)^((p-1)/2), and the elementary resulting log_p bound is <=p for p>=5 (p=3 gives H_p=0 by the empty sum). This is an upper bound on the aggregate anchor valuations, not a claim that the actual p-adic L-function zeros are all simple or that H_p equals the ordinary irregularity index i(p).

Let mu_b be the minimum coefficient valuation of F_{b,a}, D_b the largest index attaining it. These are the Gauss valuation and restricted Weierstrass degree, not the Iwasawa mu and lambda for an unspecified normalization. By (67.1) and the coefficient bound,
\[
 0\le \mu_b\le m_b,\qquad D_b\le2m_b,\qquad
 \sum_b\mu_b\le H_p,\quad \sum_bD_b\le2H_p.                 \tag{67.3}
\]
Restricted Weierstrass preparation gives p^mu_b times a restricted unit of absolute value one on Z_p times a monic polynomial of degree D_b with roots of nonnegative valuation. When m_b=0 this polynomial has degree zero and all actual orders on this branch vanish. Equation (67.3) is the improvement over the earlier sum of separate O(p) branch-degree bounds (which gave O(p^2) total). This uses the same standard restricted preparation as CB54.

## CB67b. Exact weighted counting and improved effective prime range

Let W be the single band of even weights in [L,2L], k>=4, selected in CB45/58; n=|W|=L/2+O(1). The actual active depths d'_p satisfy sum_p d'_p log p<=3h. Put R=max(4,ceil(log_2 L)). Call k bad at a nontrivial branch b of p if
\[
             j^0_{p,k}>\mu_b+D_b R.
\]
This includes infinity, but a degree-zero branch has no bad weights. By the product of root distances, a bad k is within valuation >R of some root of the polynomial. Each such ball, if it meets Z_p, lies in a single residue class modulo p^R. Intersect it with branch b modulo p-1 and the length L interval. It contains at most L/((p-1)p^R)+1 integers. Summing over the branches with their **total** degrees gives
\[
 \#\{k\in W:k\ {\rm bad\ at}\ p\}
       \le 2H_p\left(\frac L{(p-1)p^R}+1\right).
                                                               \tag{67.4}
\]
The trivial branch has no bad weights. In particular the bad fraction is bounded by an absolute constant times p^(-R)+p/L, since H_p<=p. On all other weights the order is bounded by (1+2R)m_b <=(1+2R)H_p. This counting requires neither independence among primes nor a uniform positive-weight nonvanishing theorem.

The definition of the bad set via actual preparation data is convenient for proof. An effective conservative test uses j^0_{p,k}>(1+2R)m_b instead, where m_b is the valuation of the explicit finite Teichmuller sum B_{1,chi}; the same counting bound holds since this bad set is contained in the one above, and all retained orders satisfy the latter threshold. One can also use the cruder threshold (1+2R)H_p for every branch, with the same count. Exact finite valuation of the anchor is available by increasing precision until nonzero (nonvanishing proved by the class-number formula); for the actual positive weight use CB62/A143's finite truncated-order test at the threshold plus one, so even vanishing classes are detected without assuming their eventual nonzero residues. No practical polynomial-time computation for very large p is asserted.

**Simultaneous selection.** Take B_s=floor(sqrt L). Delete every weight bad at some odd prime <=B_s (use the conservative threshold if desired). By (67.4), the proportion deleted is
\[
 O\left(\sum_{p\ge3}p^{-R}
            +\frac1L\sum_{p\le B_s}p\right)
     =O(3^{-R}+1/\log L),
\]
using Chebyshev pi(x)=O(x/log x) (AP91). For every retained weight, the unsmoothed mass at all these primes satisfies
\[
 \sum_{p\le B_s} j^0_{p,k}\log p
     \le (1+2R)\sum_{p\le B_s}H_p\log p
     =O(R B_s^2)=O(L\log L).
\]
The last estimate uses theta(B_s)=O(B_s) and H_p<=p; the dyadic raw order is zero. Adding back the elementary smoothing factor over any prime subset costs at most k log 2 by CB62. Thus the same simultaneous range controls even the **sum over all retained weights** by O(L^2 log L)=o(h) at the AP20 cutoff L<=K_*=O((1+h)^(1/5)). This strengthens AP91's one-third-power range and CB54's simultaneous bound. It is not a sum-over-weights estimate for the other parts of the inverse budget.

**Depth-weighted selection.** Now take B_w=floor(L/(log L)^2) for sufficiently large L. This is a nearly linear weight-scale cutoff rather than CB58's nearly square-root cutoff. For a weight k put
\[
 D_{\rm bad}(k)=\sum_{p\le B_w,\ {\rm odd,active},\ k\ {\rm bad\ at}\ p}
                                    d'_p\log p .
\]
We deliberately charge the full depth on every bad branch, including a zero class. Interchanging finite sums and using (67.4),
\[
 \frac1n\sum_{k\in W}D_{\rm bad}(k)
       \ll (3^{-R}+B_w/L)\sum_{p\le B_w}d'_p\log p
       \ll h/(\log L)^2 .
\]
Delete weights with D_bad>h/log L; the discarded fraction is O(1/log L). On the retained single common family,
\[
 \boxed{\quad\sum_{p\le B_w,\ {\rm active}}
     \min(d'_p,j^0_{p,k})\log p
       \ll h/\log L + R B_w^2=o(h).\quad}                  \tag{67.5}
\]
The second term is O(L^2/(log L)^3), using Chebyshev. Smoothing contributes O(k), and the actual normalization and mixed allowances remain as in CB66.1. More generally one can use any B=o(L) and the corresponding mean/Markov threshold: bad depth mean O(h(3^-R+B/L)), moderate contribution O(R B^2). At fixed tolerance this can reach a small constant times L with the allowed loss of a small fraction of weights. The explicit version (67.5) gives density-one within the band and preserves CB58's original-cutoff positive-fraction result when A,N are fixed in terms of epsilon. Its h/log L term does not remain o(h) after multiplication by the band rank; retain the simultaneous range for the stronger summed budget.

Combining with the deep-only CB66 and the high-order reduction A158/AP101 leaves the large-prime, deep, high-order residual **only beyond B_w**. This changes neither the global comparison nor the independent lower-bound problem. For arbitrary remaining p one can use its actual H_p rather than the upper bound p in (67.4). In particular, with q=floor(sqrt L), for j^0_{p,k}>q divide branches into those with (1+2R)m_b>q and all others. The former have count at most (1+2R)H_p/q by (67.2); the latter can have large order only in a bad root ball. Hence the fraction of weights with j^0>q is at most
\[
 \min\left(1,\ O\left[
 H_p\left(\frac{R+1}{q}\left(\frac1{p-1}+\frac1L\right)
             +\frac1{(p-1)p^R}+\frac1L\right)\right]\right).
                                                               \tag{67.6}
\]
For p>B_w the bracket is O(H_p/L) at this choice of R,q. Thus a sufficient bound on the remaining weighted tail is
\[
 \sum_{\substack{p>B_w,\ p\ {\rm odd,active}\\d'_p\ge AL}}
        d'_p\log p\,\min(1,H_p/L)=o(h).
\]
For any actual subset of these primes with H_p=o(L) uniformly, the corresponding contribution is sublinear. One may instead use CB62's smaller irregular-branch count or AP101's exact layer averages when advantageous. We do not know a uniform estimate on this statistic for arbitrary triples, and for p much larger than L the elementary class-number bound does not suffice. The high-order tail, including possible vanishing positive-weight values, is still open. No extrapolation from finite irregularity data is made.

## Verification and dependencies

The exact script check_class_anchor_selmer.js evaluates all nontrivial even branches at primes through 101 using generalized Bernoulli sums with Teichmuller lifts modulo p^9, computing the anchor valuation to precision 8. It checks (67.1) by the actual finite measure masses c_r and independently the alternating mass at a=2. For each of 25 primes it also computes an exact integer determinant for multiplication by the polynomial \(\sum_{i=0}^{(p-3)/2}(2[g^i]_p-p)X^i\) in Z[X]/(X^((p-1)/2)+1), g a primitive root. Its determinant is the product over odd characters of the numerators p B_{1,chi}; its p-valuation minus ((p-1)/2-1) is therefore the exact class-number valuation in (67.2). This uses fraction-free Bareiss elimination, not approximate class numbers. The 542 nontrivial-branch comparisons and 25 determinant valuations agree; the only positive H_p among these primes are H_37=H_59=H_67=H_101=1. These are finite scalar/integer checks on the proved formulas, not an actual computation of positive-weight higher Galois cohomology or the infinite-level distribution.

Source inputs: integral Coleman exact sequence and specialization CB53/62 (Sharifi's Coleman section, already audited in CP-056), restricted Weierstrass preparation as in CB54, and the classical relative class-number formula specified above. The finite Fourier derivation and counting are supplied here. No conjectural main conjecture, Vandiver or uniform nonvanishing hypothesis. Independent expert review and kernel verification pending. No new global comparison, marked independent degree lower bound, AP4 or RAG-P1.
