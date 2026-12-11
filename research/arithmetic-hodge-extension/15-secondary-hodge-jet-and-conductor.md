# AHE28 — Actual second-jet tensor and its exact conductor cost

CP-H05; H-004; on AHE8,12–14,18,20,23. This is a genuinely differentiated Hodge lift along the pole interpolation, with actual first/second ordinary jets and induced Hodge metric. It is not a Green function of a splitting divisor or an independent inequality for the arithmetic normal degree.

## 1. Ordinary jets of the horizontal pole section are integrally regular at all orders

Keep the actual blowup surface X' of AHE12 and an admissible interior lift u. Its pole rho and horizontal section sigma_rho of B=O(1) are those of AHE13. AHE20 proves the strict pole and original section disjoint on X', with exactly a=n-min(n,s) shared blowups at each bad prime (s the actual valuation of u or H-u), reduced stopping depth r. In the local final cusp chart write y=(cusp coordinate)/p^(n-r). In the corresponding affine frame Y or X, the primitive linear form defining the pole pulls back to an affine linear polynomial in y with integral coefficients. Its value at the section has exact valuation a, by the primitive determinant intersection LRH/g and AHE20. Its y-coefficient is divisible by p^(n-r), so after division by p^a it is integral, with unit value at the section. This division is exactly removal of the shared vertical divisor factors of the pole, not a rescaling of its real gradient metric. In good-prime charts no removal is necessary.

On the ordinary formal neighborhood of the section put z=y-y(P'). The actual normalized local horizontal section is s_0+s_1 z with s_0 a unit, s_1 integral, v_p(s_1)>=n-r-a. Its ordinary second principal part has zero quadratic coefficient, and the actual projected connection in the chosen frame has
\[
 -d\log(s_0+s_1 z)=-\frac{s_1}{s_0+s_1 z}\,dz .
\]
All Taylor coefficients at z=0 are integral and determined by the single ratio s_1/s_0 (the jth coefficient is a signed power of that ratio). In particular the ordinary second and higher jets of the pole section and the induced regular connection impose no new independent finite congruence beyond that actual ratio. The weighted lower divisibility bound for the slope is exactly the already-known exceptional tail sum log(g/(4N)); there can be further valuation if the affine coefficient itself is not a unit. No fixed extra divisor imposed by merely asking for more integral ordinary jets at P'.

This calculation retains the finite exceptional factors. AHE20's Fubini–Study tangent normal metric differs from the actual Hodge/hyperbolic metric by log(pi(1+t²)/(t(1-t)A_t)), where A_t=4K K_c. Its cusp cost is not removed by this local normalization. The real norm below is computed directly in the actual Hodge/hyperbolic frames.

## 2. The actual differentiated complement in the full GM connection

Work in the normalized real Legendre parameter t=L/H, w_t=dx/(2y), v_t=x w_t on y²=x(x-1)(x-t). The complete first-column connection of AHE12 and the second column are
\[
 \nabla w_t=\frac{v_t-tw_t}{2t(t-1)}\,dt,\qquad
 \nabla v_t=\frac{v_t-w_t}{2(t-1)}\,dt .
\]
The second follows by reducing -x(partial_t F)/2 as in AHE12: with F=x(x-1)(x-t), take A=-1/[2(t-1)], B=1/[2(t-1)], Q=(x-x²)/(t-1) in (A+Bx)F+Q'F-QF'/2=-x partial_t F/2. This exact rational identity is checked symbolically.

The pole interpolation of AHE13 defines a varying lift ell=v_t-s_rho(t)w_t, where s_rho(t)=(1-rho)t/(t-rho), with fixed actual pole rho. It has s_rho'=s_rho(1-s_rho)/(t(1-t)), and at the arithmetic point s=s_rho(t)=u/H. Project the derivative of this primitive quotient lift to W along its own splitting line (equivalently, the second fundamental form of the complementary line in the full GM connection, valued in Hom(B,W) tensor Omega). If s is any varying lift, the coefficient of w_t dt is
\[
 C(t,s)-s',\qquad C(t,s)=\tfrac12+\frac{(s-t)^2}{2t(1-t)} .
\]
For the actual pole interpolation it is J_2(t,s)/(2t(1-t)), where
\[
 J_2(t,s)=t+3s^2-2ts-2s.
\]
At the arithmetic point put J_2^I=LH+3u²-2Lu-2Hu (integer). With the raw frames of AHE12 the secondary tensor gamma has coefficient -J_2^I/2 in the unscaled generator of W_raw² tensor the log cotangent line. Indeed w_t²=H w_raw², and dt/[t(t-1)] is H times the evaluated log line generator. The actual induced norm (Hom quotient metric from AHE2 and hyperbolic log metric AHE12) is
\[
 \boxed{\|\gamma_\rho\|=\frac{|J_2^I|}{2}\left(\frac{A_{\rm raw}}{\pi}\right)^2 .}
\tag{28.1}
\]
The class and its norm are derived from the actual chosen pole and its complete GM derivative. No arbitrary positive auxiliary line has been optimized.

## 3. Exact arithmetic divisor of the secondary tensor: one conductor, not two

Put M=4N=d_Ld_Rd_H. The actual integral progression forces
\[
 M\mid J_2^I/2.
\tag{28.2}
\]
At odd p use L=u=0 mod d_L, H=u=0 mod d_H, or L=u=H mod d_R. The polynomial is invariant under reflection (L,u)->(H-L,H-u). At the dyadic member L or H, its valuation is at least r+1, where r is 2 or 3: the gap is divisible by 16 and u by 2^r, and every term has that valuation bound. If the even member is R use reflection. Thus J_2^I is even with the indicated full dyadic correction.

The actual Hom(B,U_Hodge) lattice has generator M w_raw² in these conventions; the evaluated ordinary cotangent is M times its log generator. Equation (28.2) therefore makes gamma integral in the actual line Hom(B,U_Hodge) tensor Omega_log, or in the full dualizing Hom line tensored with Omega_ord. It does NOT prove integrality in the product of both reduced ordinary lines, which would require M²|J_2^I/2. In fact (1,512,513), u=57, M=456 gives J_2^I/2=-24168=-53 M, with exact valuation of M at every prime of M. Hence the double-conductor claim fails at every bad prime of a genuine near-split. In the entire finite interior-grid test of CP-H04, all 1186 satisfy (28.2) and none satisfies the double condition. The general one-conductor result and the single counterexample are proved, not inferred from that finite test.

Where gamma is nonzero its arithmetic divisor identity on the evaluated line is exactly
\[
 \widehat{\deg}(\overline{\operatorname{Hom}(B,U_{\rm Hodge})}
                    \otimes\bar\Omega_{\log})
 =\log\frac{|J_2^I|}{2M}-\log\|\gamma_\rho\|.
\]
Its degree is -log M-2log(A_raw/pi). This is an actual secondary metrized line/section calculation, not a positive class into the dual target by sign reversal. The finite charge must not be discarded. For (1,512,513), ||gamma|| in [7.472827609304,7.472827609305] and S_lift about .006496. For the compact record (80000,453871,533871), J_2^I/2=-68945 M and ||gamma|| in [3.184717184933,3.184717184934] while S_lift about .0006971. Exact interval checks use the same actual metric as CP-H04.

## 4. Exact Chern-transversality and obstruction to a lower-size conclusion

The actual orthogonal complement is s=f(t); its derivative is f'=C(t,f)+w_0²/[2t(1-t)] by AHE14, w_0=pi/(4KK_c). At a point where the varying pole lift equals it, the derivative of the deviation is
\[
 2t(1-t)(f'-s_\rho')=J_2(t,f)+w_0²<0.
\tag{28.3}
\]
To see the strict inequality, use that f lies between t and 1/2 (including t=1/2), so t(1-t)+(f-t)²<=f(1-f). Also w_0<min(f,1-f), as proved by the real oval averages. Thus J_2(t,f)<=-f(1-f) and w_0²<f(1-f). On a fixed compact subinterval these inequalities give strict uniform transversality at the graph, and by continuity in a small uniform tube around it. The actual pole graph cannot be tangent to the Chern graph along that interval. One equivalent real statement is that t(1-f(t))/((1-t)f(t)) is strictly increasing, since its logarithmic derivative is 1/[t(1-t)]-f'/[f(1-f)]>0. This supplies a nonzero genuine Hodge derivative with an independent norm, not just determinant positivity.

The same fact shows the limitation: on a compact shape near any small deviation, |J_2(t,s)| is bounded below and above by positive constants, so |J_2^I| is of order H² and the second tensor norm stays of order one, even when the first physical deviation approaches zero. Its nonvanishing/positive norm and its degree do not force a lower bound for the first norm. The arithmetic divisor can carry log(|J_2^I|/(2M)) of full height order. The regularity of all ordinary pole jets, the nonzero derivative and the single-conductor divisibility are thus not an independent residue-degree inequality or a small map into the required double-conductor line. A new arithmetic positivity principle involving the *actual* first deviation, not merely the second tensor's norm, would be necessary. AHE18's Levi obstruction also remains in force. No general arithmetic intersection positivity or supported marked D² cup is inferred.
