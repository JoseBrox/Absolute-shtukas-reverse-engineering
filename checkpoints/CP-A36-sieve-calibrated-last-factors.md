# A213 — a sieve-selected calibrated exponent eliminating low multipliers in the last cyclotomic factors

Scope: A-024; refine the prime-exponent construction A209 and CP-067 CB90 on the **same calibrated positive-surplus family**. This gives another almost logarithmic gain in the controlled prime range, independent of the actual Coleman orders. It does not bound the unrestricted high-order tail.

## 1. Uniform upper bound for prime pairs in the prescribed short progression

Retain the notation of CB87/A209: H large, z=kappa H^(1/5)/(log H)^2, a0,c0 the coprime odd z-smooth precursor, h0=log c0<=8z^2. The selected dyadic transfer exponent s and the odd exponent congruence modulo q=2^(A+3) are those of CB82. Put X=H/(2^s h0). We choose w prime in
\[
 {\cal W}=\{w:(1-1/\log H)X<w\le X,\quad w\equiv r\bmod q,\quad w\text{ prime}\},
\]
where r is the actual prescribed odd class for either calibration separately. As in A209, q is polylogarithmic, X>=H^(3/5-o(1)), and the uniform Siegel--Walfisz asymptotic implies
\[
 \# {\cal W}\gg M/\log H,\qquad M=X/(q\log H).
\]
Here M is the length of the interval of integers n in w=r+qn (up to O(1)). In particular log M is comparable to log H. We retain the possible ineffectivity of the onset from Siegel--Walfisz.

For any positive integer a with a<=H^2, the number of w in this progression for which both w and aw+1 are prime satisfies the uniform bound
\[
 \#\{w\in{\cal W}:aw+1\text{ prime}\}
 \ll M\frac{(\log\log(3a))^2+1}{(\log M)^2}+M^{1/2}.
 \tag{213.1}
\]
The two linear forms in the variable n are r+qn and a(r+qn)+1. For each odd prime ell not dividing a there are exactly two distinct forbidden residue classes of n, since ell does not divide the power of two q. We discard the primes dividing 2a from the sieve (only increases the count). Both actual prime values exceed the sieve limit used below, since they are at least (1-o(1))X. This is an upper-bound sieve on a short interval, not a prime-pair asymptotic.

Here are details to make the uniformity in a,q and the length M explicit. In the Selberg upper-bound sieve (Kedlaya, *Notes on analytic number theory*, [Theorem 13.1](https://kskedlaya.org/ant/chap-selberg.html)), use squarefree d composed of primes ell<=z_s not dividing 2a. For the product of the two linear forms the density is multiplicative with g(ell)=2/ell, and the counting error for each d is at most O(2^omega(d)), by the CRT and the elementary interval count. Set the Selberg weight support R_s=M^(1/12), and take z_s=R_s^delta for a sufficiently small fixed absolute delta>0. The denominator in the upper bound is
\[
 H_s=\sum_{d<R_s,\ d\mid \prod_{\ell\le z_s,\ell\nmid2a}\ell}
                   \prod_{\ell\mid d}\frac{2}{\ell-2}.
\]
It is at least half the full Euler product over these primes: weight each subset by the displayed product divided by that full product. The expected log d in this distribution is sum (2/ell)log ell << log z_s, by the elementary Chebyshev/Mertens estimate. Choose delta so this expectation is at most (log R_s)/2 and apply Markov's inequality.

The full product is
\[
 \prod_{\ell\le z_s,\ell\nmid2a}(1-2/\ell)^{-1}
 \gg \frac{(\log z_s)^2}
             {\prod_{\ell\mid a,\ \ell>2}(1-2/\ell)^{-1}}
 \gg \frac{(\log M)^2}{(\log\log(3a))^2+1}.
\]
For the first inequality compare to the square of the Mertens product, excluding 2. For the second, split the prime divisors of a at log(3a): the product over the smaller primes is O((loglog(3a))^2+1) by Mertens and the convergent quotient with the square of its factors. The sum of reciprocals over larger prime divisors is O(1), from the bound on their number by log(a)/loglog(3a). This proves the claimed absolute bound including bounded a.

For completeness the error term needs no strong estimate for the optimal weights. Their explicit formula in Theorem 13.1 bounds their absolute values by the product of (1-g(ell))^-1 over the primes dividing d, hence by 3^omega(d)<=d (all sieve primes odd). Expanding the quadratic error over d_1,d_2<R_s gives the crude upper bound O(sum d_1^2 d_2^2)=O(R_s^6)=O(M^1/2), using 2^omega(lcm(d_1,d_2))<=d_1d_2. The main term is M/H_s. This proves (213.1) with absolute constants and no loss from the progression modulus other than M. The standard upper-bound sieve formula was checked in the cited reference; the denominator and error estimates are supplied here to avoid an unstated uniform linear-form hypothesis.

## 2. Select a single exponent avoiding the low multipliers in all final factors

For large H define
\[
 J=\lfloor\log_2\log\log H\rfloor,\qquad
 B_0=\lfloor \log H/(\log\log H)^4\rfloor .
\]
Form the fixed list of positive multipliers
\[
 {\cal A}=\{2^j b:\max(0,s-J+1)\le j\le s,\ 
                    1\le b\le 2^{s-j}B_0\}.
\]
This list depends on the precursor and calibration but not on the prime w yet to be selected. It has at most 2^J B_0 elements and a<=2^s B_0=H^o(1), since CB82 gives s=O(log H/loglog H). In particular all these a satisfy the range of (213.1).

By the union bound and (213.1), the fraction of W for which there exists even one a in A with aw+1 prime is
\[
 \ll 2^J B_0\,\frac{(\log\log H)^2}{\log H}
        +O(2^J B_0\log H/M^{1/2})
 =O(1/\log\log H)+o(1).
\]
Thus one can choose w prime with all aw+1 composite for this entire finite list. The argument works separately in each of the two prescribed odd congruence classes of CB82; it has not relaxed either calibration. Set u=2^s w, and form a=a0^u, c=c0^u, b=c-a and actual height h=log c=u h0. By the same interval selection h=H(1+O(1/log H)), and the exact dyadic and real cusp estimates of CB87/A209 are unchanged. In particular the discounted radical surplus is still positive of order at least z/log z, not a family obtained by discarding the surplus.

For any odd p>z dividing b, let m_p=ord_p(c0/a0). Since both endpoints are z-smooth, all these primes come from b. As in CB87/A209, m_p|u and m_p|p-1, and
\[
 v_p(b)=v_p(\Phi_{m_p}(c0,a0))+v_p(u).
\]
Consider first the part where m_p=2^j w and j>=max(0,s-J+1). If p<=B_0 u then
\[
 p=1+2^j w b',\qquad 1\le b'\le2^{s-j} B_0.
\]
But 2^j b' was one of the forbidden multipliers. Therefore **none of these primes occurs below B_0 u**. This conclusion is independent of the valuation of the cyclotomic bottom and independent of the distribution of irregular primes.

The remaining orders cost little. For m_p a pure power of two the total contact charge is bounded by (h0+log 2)2^s+log u=o(h). If s>=J, the sum of the budgets for orders m_p=2^j w with j<=s-J is at most
\[
 (h0+\log2)\sum_{j=0}^{s-J}\varphi(2^j w)
       =(h0+\log2)2^{s-J}(w-1)
       \le 2^{-J}h(1+\log2/h0).
\]
When s<J there are no such orders. This is exactly the CB90 concentration calculation; each prime with odd part w has p>w, hence contributes no extra v_p(u). Summing the displayed budgets gives
\[
 \boxed{
 \sum_{z<p\le B_0u}v_p(abc)\log p
            =O(h/\log\log h).}
 \tag{213.2}
\]
Here h0 tends to infinity by the actual precursor collision, and w>=H^(3/5-o(1)) as before. In particular, since h0<=8 kappa^2 H^(2/5)/(log H)^4, for a sufficiently small absolute c_kappa>0 the controlled range includes
\[
 \boxed{
  Y_*(h)=c_\kappa\, h^{3/5}(\log h)^5/(\log\log h)^4.}
\]
For example c_kappa=1/(32 kappa^2) is admissible for sufficiently large H. This is another gain of order log(h)/(loglog(h))^3 over A209's h^(3/5)(log h)^4/loglog h. The same pointwise bound applies to the actual distinguished residual mass within the specified range, hence to its mean over the retained common weight band.

The still uncontrolled high-order factors now have p>B_0 u in the last at most J dyadic orders 2^j w, and are supported on their corresponding progressions modulo 2^j w. All early factor contributions and all low multipliers in the final factors have been paid. There is still no uniform bound on the depth-weighted high Coleman orders among those much larger primes. In particular the proof supplies no claim that cyclotomic factors are squarefree, no Bateman--Horn lower bound, and no independence assumption on cyclotomic valuations. It uses only an upper-bound sieve, the already established asymptotic supply of calibrated prime exponents, the exact LTE/cyclotomic budgets, and the smaller positive surplus of CB87.

## Verification scope

This is an asymptotic proof on the pinned A209/CB90 family. It uses Siegel--Walfisz exactly as A209, and the Selberg upper-bound theorem in the cited checked source. No finite computation of the onset is claimed. The integer grouping, union bound, and CRT density are exact. No unrestricted prime-order mean, no global determinant estimate, and no change of the height or weight-band rule is asserted.
