# AHE14–15 — Exact Frey splitting grid, density-one positivity and exhaustive finite certificates

CP-H03, H-002. Work on the actual semistable Q Frey family with k=v2(b)>=4, as in AHE5–6 and AHE11. The low-k stable family is discussed separately at the end. Every estimate is for the full multiplicative extension size exp(s), not for a normalized residue distance. All asymptotic statements proved below have the indicated restrictions; Milestone 2 on the critical uniform family remains open.

## AHE14. Exact shadow-grid characterization and analytic separation

Sort the roots e3<e2<e1 of the raw monic Frey cubic and write L=e2-e3, R=e1-e2, H=L+R, t=L/H. These are pairwise coprime positive integers. The even gap has dyadic valuation k>=4. Let d(n) be as in AHE12 (rad(n) for odd n, 4 rad_odd(n) if k=4 and 8 rad_odd(n) if k>4 for the even gap). Write d_L,d_R,d_H for these three effective radical moduli; they are pairwise coprime, divide the corresponding gaps and have product 4N. Let m be the actual raw splitting coefficient (four times the minimal-frame coefficient), and u=-m-e3. Then exactly
$$
d_Hd_L\mid u,\qquad d_Hd_R\mid H-u.
$$
Indeed at an odd p dividing a gap the two corresponding raw roots collide, so the node abscissa is their common residue, and the primitive raw splitting condition is m plus that abscissa=0 mod p. If p|H the extreme roots coincide, so both residues agree. At 2 the even parameter b has raw colliding roots 0,-b, both multiples of 16; the exact condition is m=0 mod4 (good minimal model, k=4) or m=0 mod8 (multiplicative minimal model, k>4). The same translated congruences hold for these effective moduli. Conversely these are all conditions of AHE6. In particular with D=H/d_H, the admissible points are u=d_H j, where j runs over the single integer progression
$$
d_L\mid j,\qquad d_R\mid D-j.
$$

Put K=K(t), K_c=K(1-t), E=E(t), where t is the elliptic integral parameter (not the modulus). From the period formula in AHE11 (or directly integrate xw along the two cycles), put
$$
g(t)=1-E/K,\quad h(t)=E(1-t)/K_c=1-g(1-t),\quad
w_0=\frac{\pi}{4KK_c},\qquad f(t)=g(t)+w_0.
$$
The complete integrals in this notation have K(t)=integral_0^(pi/2) (1-t sin² theta)^(-1/2) dtheta, E with exponent +1/2. The real lower oval gives g=t times the mean of sin² theta with the positive K measure, so 0<g<t, and t<h<1. Legendre's relation gives h-g=2w_0. Thus f=(g+h)/2, f(1-t)=1-f(t), f>w_0, 1-f>w_0. In particular the actual area A_raw=4KK_c/H and the actual splitting coefficient alpha_raw=e3+H f(t). The exact full-size formula is
$$
e^{s(U_{\mathbb Q})}
=\frac{4KK_c}{\pi}\min_{j:\ d_L\mid j,\ d_R\mid D-j}
       |f(t)-j/D|.
\tag{14.1}
$$
This includes the raw-to-minimal factor and conductor (through the actual grid); the scale 4KK_c/pi cannot be dropped. Under interchange of L and R, j maps to D-j and the minimum is unchanged.

**Exterior exclusion.** Any u<=0 or u>=H has physical norm strictly greater than 1. Thus if the progression has no interior point, s>0; a sufficient condition is D<d_L+d_R. If L,R>1 then neither endpoint is admissible (d_L,d_R>1, coprime to H). Exterior points have u<=-d_Hd_L or u>=H+d_Hd_R. In this case every exterior lift has norm greater than
$$
1+(A_{\rm raw}/\pi)d_H\min(d_L,d_R)
\ \ge\ 1+\pi d_H\min(d_L,d_R)/H.
$$
Here K,K_c>=pi/2. This is a lower bound for full size when all admissible points are exterior, independent of any Diophantine conjecture.

**Interior arithmetic constraint.** For any lift of norm <=1, reduce its interior rational point u/H=j/D to P/Q, 0<P<Q, gcd(P,Q)=1. Because D is coprime to d_L d_R, reduction gives
$$
Q\mid D,\qquad d_L\mid P,\qquad d_R\mid Q-P,\qquad
Q\ge d_L+d_R .
$$
We call this auxiliary integer triple (P,Q-P,Q) the shadow triple of the lift. The term is descriptive only, not a second elliptic curve presumed to have the same size. Neither P/Q=1/2 nor u=L is possible: the first would require d_L=d_R=1 and L=R=1, excluded here; the second would violate d_H|u and gcd(H,L)=1. This exact restriction is useful even in the small-conductor range; no statement that every candidate is a near-split.

**Cusp estimate.** For t<=1/2, K_c>=integral_0^1 ds/sqrt(t+s²)>=0.5 log(1/t), by using s=pi/2-theta in the first part of the K_c integral. Hence f(t)<=t+1/log(1/t)<=2/log(1/t). If Q<=0.25 log(1/t), then f<=1/(2Q), so the distance to any interior P/Q is >=1/(2Q) and its full size is >=log(1/t)/(2Q)>=2. Reflecting gives the additional necessary condition
$$
Q>\tfrac14\log\big(H/\min(L,R)\big)
$$
for norm <=1. This does not treat the growing denominators in general.

**Near-CM estimate.** The standard differential identities for K,E, with parameter t, give
$$
g'=\tfrac12+\frac{(g-t)^2}{2t(1-t)},\quad
f'=\tfrac12+\frac{(f-t)^2+w_0^2}{2t(1-t)},\quad
w_0'=\frac{(f-t)w_0}{t(1-t)}.
$$
The function K(t) is strictly log-convex, by the integral and Hölder (or differentiating log of the integrand and integrating). Thus log(KK_c) is strictly convex and symmetric, with negative derivative for t<1/2. Since its derivative is (t-f)/(t(1-t)), f lies strictly between t and 1/2 for t!=1/2. Let b_*=|L-R|. Every admissible u has nonzero u-L divisible by d_Ld_R and nonzero 2u-H divisible by d_H. Consequently
$$
e^{s(U_{\mathbb Q})}\ge\frac{A_{\rm raw}}{\pi}
\max\{0,(d_H-b_*)/2,d_Ld_R-b_*/2\}.
\tag{14.2}
$$
If b_*<d_H+2d_Ld_R there is no admissible u in the closed interval with endpoints L,H/2, since their distances from a point inside would sum to b_*/2 but must be at least d_Ld_R+d_H/2. In that case the full norm is at least (A_raw/pi) min(d_H/2,d_Ld_R). More directly put B_* = max(d_H,2d_Ld_R). If b_*<=B_*/2, the RHS distance in (14.2) is >=B_*/4. On this explicit subfamily with B_*>=H^epsilon, 0<epsilon<1, we obtain an independent bound e^s>=c H^(epsilon-1), hence s>=-delta h_F-C_delta for any 2(1-epsilon)<delta<2, using 2h_F=log H-O(log(2+log H)) (AHE5 or A_raw formula). This is a genuine restricted exponent saving near the symmetric CM shape, not a uniform saving for every triple with small conductor.

For every fixed P/Q in (0,1), f is strictly increasing with range (0,1) and has a unique inverse point t_{P/Q}; f'>1/2 gives |f(t)-P/Q|>=|t-t_{P/Q}|/2. The remaining small-size regime contains a genuine inhomogeneous approximation problem with simultaneous arithmetic support constraints. For bounded Q, d_L,d_R<=Q and the prime supports of the two gaps are restricted; H has the indicated Q divisor in its power part. No polynomial irrationality measure for these inverse targets on those varying arithmetic points is asserted. An exact-splitting exclusion for all non-CM points is not proved.

### Independent density theorem (all constants absolute unless specified)

For H<=X, count unordered primitive positive gap triples with the even gap divisible by 16. The number of triples with s<=0 is O(X^(3/2) log(2X)); this includes possible exact splits. Indeed interior admissibility implies D>=d_L+d_R. For n=max(L,R)>=H/2, write q(n)=n/rad(n) (this q is an integer power-part function, not a Tate parameter). Then q(H)>=D>=d_n>=rad(n), so q(H)q(n)>=n>=H/2.

For Y>=1 the number of positive a<=X with q(a)>=Y is O(X/sqrt(Y)): a contains the square of v=prod p^floor(v_p(a)/2), with v²>=q(a). Count multiples of v² for v>=sqrt(Y) and sum X/v² (including the case Y close to 1). In H in [Z/2,Z], split q(H) into dyadic ranges [Y,2Y); then q(n)>=Z/(8Y). The two separate counts for H and n multiply to O(Z^(3/2)) per dyadic range (if the second threshold is below 1 use the trivial bound Z). Summing ranges and dyadic Z<=X proves the assertion. This proof deliberately drops the remaining coprimality and progression constraints, so is an upper bound, not an independence heuristic.

There are asymptotically at least cX² eligible unordered primitive triples: count pairs b=16 mod32, 1<=b<=X/2, odd a<=X/2, coprime a,b. The counts before coprimality are asymptotic to X²/256, and deletion of pairs sharing an odd prime has limiting relative upper bound sum_{p odd}1/p²<1, with total error O(X log X) by the elementary multiple-count estimates. Each unordered triple arises at most twice. Thus the bound above gives strict s>0 on a density-one subfamily. In fact for each fixed 0<epsilon<1, outside O_epsilon(X^(2-epsilon/6)) triples one has
$$
e^{s(U_{\mathbb Q})}>\pi H^{1-\epsilon}
$$
for sufficiently large H. Exclude min(L,R)<H^(1-epsilon/3) (O(X^(2-epsilon/3)) pairs) and q(n)>H^(epsilon/3) for any n=L,R,H (O(X^(2-epsilon/6)) by the square-divisor count in dyadic H blocks, with at most O(H) other choices). Then d_H>=H^(1-epsilon/3), min(d_L,d_R)>=H^(1-2epsilon/3) and D<=H^(epsilon/3)<d_L+d_R, so the quantitative exterior estimate proves the claim. This is an actual full-size estimate in a sufficiently broad counting sense, but does not cover the rare critical family, which may contain all serious abc candidates. It is not a request to promote Milestone 2.

On the fixed Galois stable field of AHE6–7, the same density conclusions hold with fixed field constants. For k>=4 choose an actual minimizing coefficient. If it is rational, the integral coset is exactly the Q coset and the size is unchanged. If nonrational, AHE7's Galois dispersion gives its norm >=c_K A_raw rad_odd(LRH); at k<=3 every coefficient is nonrational and the same lower bound holds. In these nonrational cases s<=0 implies rad(H)rad(n)<=C_K H by A_raw>=pi²/H, and therefore q(H)q(n)>=n/C_K. The preceding counting argument and typical-gap bounds apply. The actual low-k full size still equals log rad_odd-2h_F+O_K(1); this counting result does not improve the uniform height-deficit barrier of AHE7.

## AHE15. All subunit sizes certified through H=4096

AHE11 screened 319076 triples numerically and certified three of its smallest near-splittings individually. AHE14 now gives an exact complete finite exclusion before any transcendental evaluation. Reproducible check_grid.py computes every actual CRT progression with the signed Frey normalization and independently the grid above. At H<=4096 it verifies 319076 eligible unordered primitive triples, only 159 satisfying D>=d_L+d_R, exactly 22 with interior points, and exactly 24 interior lifts (smallest reduced shadow denominator 8). All other triples have strictly positive size by theorem. The 22 interior triples are evaluated with rigorous rational interval AGM, not floating-point quadrature or ranking.

For clarity the AGM certificate uses a0=1,b0=sqrt(1-t), a_(n+1)=(a_n+b_n)/2, b_(n+1)=sqrt(a_n b_n). M=AGM(a0,b0); c0²=t, c_(n+1)=(a_n-b_n)/2. The classical formulas are K=pi/(2M) and 1-E/K=S=sum_(n>=0) 2^(n-1)c_n² (DLMF 19.8.5–6). All operations use outward rational interval arithmetic I and PI from CP-H01/certify.py. After 12 iterations M is bounded by the current b lower and a upper endpoints. For C an upper bound on the first omitted c13, verify C<=b_lower. The identity c_(n+2)=c_(n+1)^2/(4 a_(n+2)) implies all omitted c decrease by at least factor 4, using the lower b bound; the weighted-square terms decrease by factor 8. Therefore add interval [0,(8/7)*2^12*C²] to S. Repeat at 1-t, independently check the Legendre relation S+S_c+2MM_c/pi=1, and use f=S+MM_c/pi, scale=pi/(MM_c). The script checks strict positivity, and separation from 1, for all 24 interior candidate norms; the exterior lower bound is >1. For a subunit candidate it verifies strict nearest-lift uniqueness against every other interior candidate. Reversing the order of gaps is harmless by f(1-t)=1-f(t) and j->D-j.

Exactly **eight negative sizes** occur; the other 14 interior triples have norm strictly >1. All subunit values are nonzero. The following are the rigorous logarithmic intervals, with the primitive unordered gaps and actual reduced shadow coordinate (use the listed order of gaps):

- (1,512,513), 1/9: [-5.036574353390,-5.036574353389].
- (243,1805,2048), 33/128: [-3.999239314902,-3.999239314901].
- (625,2048,2673), 25/81: [-2.095954088538,-2.095954088537].
- (1,3887,3888), 25/324: [-1.899762478519,-1.899762478518].
- (23,2025,2048), 23/128: [-1.308700691756,-1.308700691755].
- (11,3125,3136), 11/56: [-0.442004773687,-0.442004773686].
- (1,80,81), 7/27: [-0.194162949212,-0.194162949211].
- (1024,1377,2401), 88/343: [-0.134126861049,-0.134126861048].

The first is now the rigorously certified minimum over the whole scan, not just the floating-point ranking. In particular all 319076 have nonzero size (in multiplicative norm). This does not establish a uniform lower bound as H grows or rule out an exact split beyond the scan.

Classical sources (directly checked formulas): [NIST DLMF 19.7.1](https://dlmf.nist.gov/19.7.E1) for Legendre's relation; [19.4.1–2](https://dlmf.nist.gov/19.4) for derivatives; [19.8.1–6](https://dlmf.nist.gov/19.8) for AGM (DLMF modulus squared equals our parameter t). The size formulas and arithmetic congruences are AHE1–2/5–6/11; the analytic inequalities, grid restriction, counting estimate and explicit interval tail are proved above. No transcendence or general Diophantine approximation theorem assumed.
