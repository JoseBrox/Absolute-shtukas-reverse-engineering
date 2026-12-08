# CP-055 / CB46 — Full real regulator rank at every even weight at least four

**Track:** D/main, F0.5c. This sharpens the conservative threshold of CB42--43 and closes the finite interval of weights left there. All three channels are assumed active. The actual AP24 real Hodge metric, normalization and sign inputs remain those of CB9/CB36/CB40. No higher p-adic period formula, independent degree lower bound or AP4 is used.

## Theorem

For every even k>=4, let r=k/2+1 and Y>=1 be the rectangular period ratio of the actual Legendre fiber (with a<=b as before). Then
\[
 \log\|\eta\wedge\xi_a\wedge\xi_b\|_\infty
 =-h_\infty+O(k\log(2+k+Y)).
\]
In particular the real regulator on the three-dimensional indexed class space is injective. The error constant is absolute. Weight two is not covered; its invariant real coefficient has dimension two, as already noted in AP24.

The CB41/CB43 quotient by the actual marked plane consequently has its positive definite real quotient metric for **all** even k>=4. The same finite lattices and two-sided finite-real comparisons, with the CB43 error, apply without omitting a huge finite initial set. The marked kernel, short columns, and full-height determinant are unchanged. This improves the practical weight range, not the independent lower-bound problem.

## 1. Raw coordinates, parity determinant and row estimates

Use the three real Hodge coordinates and the raw determinant D of CB40/CB42. In the following formulas put s=Y^2 and
\[
 F_j(m,n)=\frac{(n^2s)^j}{(m^2+n^2s)^{r+j}},\quad j=0,1,2.
\]
At j=0 the numerator is one, and (0,0) is omitted. All column sums use these same three components. Let V be the untwisted sum, V_0=(s_0,0,0) the n=0 row, s_0=2 zeta(2r). Let R_o,R_e be the untwisted sums over odd n and nonzero even n, respectively, and H=H_o,H_e the corresponding twists by (-1)^m. Thus R=R_o+R_e and V=V_0+R. Set c_r=1-2^{1-2r}. As in CB42,
\[
 D=\det(V,H,c_r V_0-2R_o-H_e),\qquad
 E=H_2 R_{o,1}-H_1 R_{o,2}.
\]
The three actual Hodge coordinates are obtained by the fixed invertible cosine-coordinate change from F_0,F_1,F_2, followed by the actual row and column normalizations. In particular the resulting minor differs from Y^{3r}D by a nonzero factor of absolute log O(k log(2+k)), in both directions. The original upper estimate from AP24 and CB9 still applies.

For a new stable numerical certificate, denote by A,B,C,D' the positive parity sums (even,even), (even,odd), (odd,even), (odd,odd), respectively, with m first. Homogeneity gives A=2^{-2r}V. The n=0 even and odd rows give H_e=A-C+c_r V_0, so exact column operations yield
\[
 D=\frac{6}{1-2^{-2r}}\det(C,D',B).                       \tag{46.1}
\]
Indeed H=B-D', R_o=B+D', and the third column is -2(B+D')-A+C, congruent to 3C modulo V. This is a useful exact identity, not an approximation dropping a small difference column.

The expansion of CB42 gives
\[
 D=s_0(2+c_r)E+
 s_0\{H_2H_{e,1}-H_1H_{e,2}
           +c_r(H_2R_{e,1}-H_1R_{e,2})\}
       -\det(R,H,2R_o+H_e).
\]
All untwisted components are nonnegative and decrease with j, and twisted components have absolute value bounded by the corresponding untwisted components. Write H_* = max_j |H_j|. The repeated R_o term in the last determinant vanishes. Consequently
\[
 |D-s_0(2+c_r)E|\le (16+18R_0)H_* R_{e,0}.              \tag{46.2}
\]
Here s_0<=4 and c_r<1 suffice. Independently of s, integral comparison gives R_0<=20Y^{1-2r} as in CB42.

## 2. Small and transition ranges together: 1<=s<=r, r>=16

We can replace the Gaussian approximation of CB42 by a direct monotonicity argument. For B_0=|n|Y, comparison with an integral bounds the untwisted row zero by B_0^{-2r}(1+B_0 I_r), where I_r is the integral of (1+x^2)^{-r} over R. The inequality (1+x^2)^r>=1+r x^2 gives I_r<=pi/sqrt(r). With s<=r, zeta(2r),zeta(2r-1)<11/10, and pi<22/7, this yields
\[
 R_0\le10Y^{-2r},\qquad R_{e,0}\le17\,4^{-r}Y^{-2r},
 \qquad T_{\ge3,0}\le20\,3^{1-2r}Y^{-2r}.                 \tag{46.3}
\]
For the last bound, sum 2(1+pi)n^{1-2r} over n>=3, using a first term and the integral tail. T denotes the sum without parity restriction over |n|>=3.

For the n=+-1 rows divide by 2Y^{-2r}. In this normalization put
\[
 U_j=\sum_m(1+m^2/s)^{-r-j},\quad
 V_j=\sum_m(-1)^m(1+m^2/s)^{-r-j},
\]
and U_M,V_M the corresponding sums with the extra factor m^2 and exponent -r-2. The exact identity is
\[
 V_2U_1-V_1U_2=s^{-1}(V_1U_M-U_1V_M).
\]
The positive decreasing sequence (1+m^2/s)^{-r-1} gives
\[
 V_1\ge1-2(1+1/s)^{-r-1}>1-2/e>1/4
\]
since (1+1/r)^{r+1}>e. The function x^2(1+x^2/s)^{-r-2} is strictly decreasing for x>=1: the sign of its derivative there is the sign of s-(r+1)x^2, which is negative. Thus V_M<0 by the alternating series test. Finally U_M>=2(1+1/s)^{-r-2}. The contribution E_1 formed using just the n=+-1 rows therefore satisfies
\[
 E_1\ge2Y^{-4r}s^{-1}(1+1/s)^{-r-2}.
\]

Adding the other odd rows changes E by at most 4R_0 T_{\ge3,0}. On [1,r] the function s(1+1/s)^{r+2} is decreasing (its logarithmic derivative is (s-r-1)/(s(s+1))). Its maximum is 2^{r+2}. The ratio of this tail error to E_1 is at most 4800(2/9)^r<1/2 for r>=16. Hence
\[
 E\ge Y^{-4r}s^{-1}(1+1/s)^{-r-2}>0 .
\]
In (46.2) the absolute error divided by E is at most
\[
 196\cdot10\cdot17\,4^{-r}s(1+1/s)^{r+2}
 \le133280\,2^{-r}<4\quad(r\ge16).
\]
Since s_0(2+c_r)>=5, D>=E. Multiplying the lower bound by Y^{3r}, and using Y<=sqrt r, gives exp(-O(r log(2+r))), which in particular is sufficient for the lower bound exp(-pi Y-O(r log(2+r+Y))).

This proves the entire low/transition range for r>=16, replacing the enormous threshold in CB42. The displayed threshold inequalities hold at 16 by exact rational arithmetic and thereafter by geometric monotonicity.

## 3. Large Y: s>=r, every r>=4

Use CB42's Gamma integral Fourier transform with z=2pi B_0 |nu| and
\[
 J_u(z)=\int_0^\infty x^{u-3/2}\exp(-x-z^2/(4x))\,dx.
\]
The transform for component j is
\(B_0^{1-2r}\sqrt\pi J_{r+j}(z)/\Gamma(r+j)\).
All transforms are positive. Integration by parts gives J_{u+1}=(u-1/2)J_u+(z^2/4)J_{u-1}. In particular
\[
 \frac{J_u}{J_{u-1}}\le u-\tfrac32+
                 \frac{z^2}{4(u-\tfrac52)}.
\]
At a half-integer frequency z^2>=9r. For u=r,r+1 and r>=4 one has
\[
 z^2(1-1/(u-\tfrac52))\ge4(u-\tfrac32).
\]
At r=4 check u=4,5 separately (12>=10 and 108/5>=14). For r>=5, the lower bound 9r(1-1/(r-5/2))>=27r/5 exceeds the maximum right side 4r-2. The recurrence now yields J_{u+1}/(uJ_u)>=1+1/(2u). By Poisson summation H_2>=(1+1/(2(r+1)))H_1 and H_1>=H_0>0. Thus H_*=H_2 and
\[
 E\ge H_2 R_{o,1}/(2r+3).
\]

A more precise even-row estimate removes the large constants of CB42. The zero Fourier frequency in the n=+-1 rows gives \(R_{o,1}\ge2I_{r+1}Y^{1-2r}\). Since \(I_r/I_{r+1}=r/(r-1/2)\le8/7\) and \(I_{r+1}\ge1/(2\sqrt r)\) (integrate over |x|<=1/sqrt r, where (1+1/r)^{r+1}<4 for r>=4), integral comparison for the even rows gives
\[
 \frac{R_{e,0}}{R_{o,1}}
 \le 2^{1-2r}\left(\frac{\zeta(2r)}{2Y I_{r+1}}
       +\frac{I_r}{I_{r+1}}\zeta(2r-1)\right)
 < \tfrac52\,2^{1-2r}.
\]
The part c_r(H_2R_{e,1}-H_1R_{e,2}) is nonnegative. By the positive Fourier sums the other bracket is at least -H_2 R_{e,0}, and the last determinant error in the expansion is at most 18H_2R_0R_{e,0}. Since R_0<=20Y^{1-2r}<=5/32, the possibly negative error divided by E is at most
\[
 (4+18\cdot5/32)(2r+3)(5/2)2^{1-2r}<4.
\]
The maximum in r>=4 is at 4. Thus D>=E. Retain the single positive term n=1, nu=1/2 in H_0 and use the saddle interval in AP24b/CB42; it gives H_0>=Y^{-r}exp(-pi Y-O(r log(2+r))). Combining the lower bound on R_{o,1} with D>=E and multiplying by Y^{3r} proves the required lower bound uniformly in this range. All constants are independent of Y,r.

## 4. Certified compact complement: 4<=r<=15, 1<=s<=r

Use (46.1), not the poorly conditioned subtraction of nearly equal columns. In det(C,D',B), scale the second column by (1+s)^r and the third by s^r, leaving the first unchanged. All scalings are positive, and each summand of each scaled column is
\[
 \left(\frac{\lambda(s)}{m^2+n^2s}\right)^r
 \left(\frac{n^2s}{m^2+n^2s}\right)^j,
 \qquad \lambda=1,\ 1+s,\ s
\]
in the respective parity classes. The fractional linear ratio in the first factor is monotone or constant; the second factor is nondecreasing. Exact endpoint products therefore enclose each positive summand. Sum over the square |m|,|n|<=24 using quadrant multiplicities. On [1,r] the omitted unscaled tail per component is at most \(8\,24^{2-2r}/(2r-2)\) by the square shell bound. Multiply by 1,(1+r)^r,r^r for the three columns. This uses full-lattice tails, not merely empirical term decay. Compute all bounds with outward integer rounding at scale 2^64, and enclose the six-product determinant. Recursively bisect [1,r] only where the lower bound is not strictly positive. Bisection in s, rather than Y, avoids irrational endpoints.

[check_real_rank_all.py](check_real_rank_all.py) executed locally in Python with the standard library, no floating point. It terminated for each r=4,...,15. Counts (evaluated, covering) by r:
\[
 (5,3),(5,3),(5,3),(9,5),(9,5),(9,5),(9,5),(9,5),
 (9,5),(11,6),(11,6),(11,6).
\]
Total 102 evaluated intervals, 57 covering intervals; largest depth four. Minimum certified lower bound on the scaled determinant across the cover was 1222868278906584966 / 18446744073709551616. This is a certificate for every real s in the prescribed compact intervals, not a sample at rational s. Git blob 8d60ed5cf6d52462969d8d571ec23ab139f4461a; SHA-256 45c156fdd23e6800c00a0a4c9dbae4d4685cd70fd85d4eaa964bc993ae0224ff. The stored file matches the executed script. Together with the analytic ranges this covers every r>=4; r=3 is independently covered by CB40's earlier analytic and certified compact proof. The finite compact set of weights can be absorbed in the absolute error constant because each scaled determinant has a proved positive uniform lower bound.

## Consequences and limits

Multiplying by the actual Hodge-coordinate factors and using the upper estimate of AP24 gives the theorem. Apply CB41's Euclidean quotient formula and finite lattice comparison exactly as in CB43; its full-rank hypothesis now holds for every even k>=4. The one-layer conductor and collision modification is the same CB16/CB37 construction; no norm is reassigned. The ordinary source comparisons, shortness/abundance and determinant estimate retain the same leading log R_*-h. This proof is real analytic plus rigorous finite inequalities, not a new Hodge realization theorem, independent degree lower bound, or proof of abc. The underlying AP24 formula and weight normalization are pinned inputs, and independent mathematical review remains pending.
