# AHE38 — Short integral rational bases and a sharper non-Galois field charge

CP-H08, H-006; on AHE1–2 (accepted on the stated rational semistable domain), AHE6/30/34–35, and Main's CP084-T. New elementary deductions, independent review pending. No target height inequality, conditional Vojta consequence or unproved higher transfer used.

## 1. Short-house rational basis: exponent one instead of two

Let L be any number field of degree d, with root discriminant rd(L). Give its Minkowski space the house norm max_sigma |sigma(x)|, using each complex pair only once in the real volume. Let lambda_i be the successive minima of its ring-of-integers lattice for the house unit ball. As in CP084-T, Minkowski's second theorem gives
\[
 \prod_{i=1}^{d}\lambda_i\le (2/\pi)^{r_2}|\mathrm{disc}(L)|^{1/2}.
\]
The following complementary-dimension argument improves the last-minimum estimate in CP084-T. For every i select independent integers of house at most lambda_i spanning V_i of rational dimension i, and likewise V_(d+1-i). The products of these two spaces span L. Otherwise some nonzero linear functional x -> Tr(a x), with a in L nonzero by nondegeneracy of the field trace, would vanish on all products. Then V_(d+1-i) would lie in the orthogonal complement of V_i for the nondegenerate pairing Tr(a xy), whose dimension is d-i, a contradiction. Products of the selected integral elements have house at most lambda_i lambda_(d+1-i), so
\[
 \lambda_d\le\lambda_i\lambda_{d+1-i}\quad(1\le i\le d).
\]
Multiply all d inequalities. This gives the absolute bound
\[
 \boxed{\lambda_d\le (2/\pi)^{2r_2/d}\operatorname{rd}(L)
                   \le\operatorname{rd}(L).}
 \tag{38.1}
\]
In particular there is a rational basis of L consisting of algebraic integers of house at most rd(L). This is not a claim about a Z-basis of O_L. The argument works in every degree, and does not require the field to be Galois. It uses exactly the convex body and the trace pairing already appearing in Main's CP084-T, now with all complementary pairs rather than only the more-than-half-dimensional subspace.

For the relative-generator interface of CP084-T, take K contained in L, r=[L:K]. Choose r of these integers spanning L over K. As in CP084-T, a grid with integer coefficients from 0 to binom(r,2) avoids the nonzero product of pairwise embedding differences. The resulting primitive integral theta has
\[
 \log\operatorname{house}(\theta)\le \log\operatorname{rd}(L)+3\log(2r).
\]
For prime r use a single basis element outside K, giving just log rd(L). This sharpens the coefficient of log rd in the generator component of CP084-T; its conditional transport, external proof and encoding requirements remain unchanged. No general polylogarithmic transport is deduced.

## 2. Actual trace congruence for a nonrational Hodge lift

Let m be an algebraic integer satisfying the actual reduced node conditions with rational residues r_p mod p at every prime over each p dividing a squarefree positive integer N. This includes the coefficient m of the actual AHE30 splitting over a base extension of a rational semistable elliptic curve. It also includes just the odd node conditions on the low-dyadic stable Frey coefficients of AHE34. Let L=Q(m), d=[L:Q]>=2 for nonrational m. These conditions descend to L by contraction of primes, regardless of whether L is already a good field at two. Put B=rd(L) and
\[
 R(m)^2=d^{-1}\sum_\sigma|\sigma(m)+\alpha|^2
\]
for any real alpha (in the application this is the actual real Hodge coefficient). If m is considered over a larger field, this normalized RMS is identical.

For any x in O_L and each p|N,
\[
 \operatorname{Tr}((m-r_p)x)\equiv0\pmod p.
\]
Indeed the different at a prime over p has valuation at least e-1, and m-r_p lies in that prime. Thus (m-r_p)/p lies in the inverse different at all primes, giving the integral trace. Taking an integer CRT residue r for the r_p,
\[
 N\mid\operatorname{Tr}((m-r)x)
 \quad\text{for all }x\in O_L.
\]
In particular
\[
 N\mid d\operatorname{Tr}(mx)-\operatorname{Tr}(m)\operatorname{Tr}(x).
 \tag{38.2}
\]
Write b=Tr(m)/d, a real rational number. If all the integers in (38.2) vanish on a rational basis, then m=b by the nondegenerate trace pairing. Since m is nonrational, (38.1) supplies some integral x of house at most B for which the integer in (38.2) is nonzero. Its absolute value is at least N. On the other hand
\[
 |d\operatorname{Tr}((m-b)x)|\le d^2 B
       \big(d^{-1}\sum_\sigma|\sigma(m)-b|^2\big)^{1/2}
 \le d^2 B R(m).
\]
The last inequality is the ordinary mean/variance identity with real center b, valid also for conjugate complex embeddings. Thus the actual coefficient bound is
\[
 \boxed{R(m)\ge \frac{N}{d^2\operatorname{rd}(L)}.}\tag{38.3}
\]
It is independent of the real scalar alpha. It does not merely bound a normalized residue distance; the physical conversion is the exact AHE30 factor A/pi (or A_raw/pi).

## 3. Consequences for actual base-change minima

Let E/Q be semistable with minimal invariant differential w, A=||w||^2, conductor N and actual multiplicative sizes S_Q,S_K as in AHE30. Rational admissible coefficients in any finite field K/Q are exactly the original Q coset. Every nonrational coefficient satisfies (38.3) and [Q(m):Q]<=D=[K:Q], rd(Q(m))<=rd(K). Since the original coset has step N and S_Q<=AN/(2pi), we obtain, for D>=2,
\[
 \boxed{\frac{S_{\mathbf Q}}{\min(\operatorname{rd}(K)^2,\,
                        D^2\operatorname{rd}(K)/2)}
              \le S_K\le S_{\mathbf Q}.}\tag{38.4}
\]
Here the first term in the denominator is the independent AHE30 bound without a degree penalty; the second is the trace estimate. For D=1 the sizes are equal. For Galois fields retain AHE30's stronger bound S_Q/rd(K), without a degree penalty. Exact zero causes no exception. The improvement is a single root-discriminant exponent in arbitrary bounded degree, or with the explicitly retained polynomial degree factor. It is not a degree-free exponent-one theorem.

In AHE34's actual low-dyadic stable coset, all admissible coefficients are nonrational, so with D=[K:Q], odd support R_odd, k=1,2,3,
\[
 2h_F+s_K\ge
 \log R_{\rm odd}-\log\operatorname{rd}(K)-2\log D
    -\frac{k+2}{3}\log2-\log\pi . \tag{38.5}
\]
Use the exact raw norm factor and dyadic height identity of AHE34. This improves the lower side of the AHE35 band when the degree is bounded and the root discriminant is large, while AHE35's degree-free bound and Galois variant remain available. On the ten fixed fields the costs are absolute constants. There is still no polynomial lower bound for R_odd in height on the critical low-dyadic family. Removing field overhead is not a proof of Milestone 2.

The proof uses Minkowski's second theorem, the standard different/trace-dual identity and the ramification lower bound e-1 for the different, at the same scopes as CP084-T and AHE30. The companion small cubic-field diagnostics use exact trace matrices and field discriminants; they are tests, not the proof of (38.1) or of the actual elliptic comparison.
