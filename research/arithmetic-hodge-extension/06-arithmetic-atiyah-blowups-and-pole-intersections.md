# AHE12–13 — Actual arithmetic Atiyah model, residue–degree identity and pole intersections

CP-H03, H-002 / F0.7a-H / F0.5c-H. Main input CP-080 at adb70887a6a3c0533b3d169d1b91439bb3ed592a; H input AHE1–11 at e52e55603a0d5b40212d2d13fc8dc38ac2ab4545. Proved here on those stated inputs. No abc/Szpiro, independent degree inequality or supported higher comparison assumed.

## AHE12. From reduced contact to an actual arithmetic jet torsor

First a local construction. Let R be a DVR, uniformizer pi, and let an arithmetic section of a relatively smooth curve meet a smooth horizontal boundary z=0 with z(P)=pi^n u, u a unit, n>=1. Blow up (pi,z), and follow the section in the pi-chart z=pi z1. The strict boundary is z1=0, and the section contact is n-1. Repeating n-r times, for 1<=r<=n, gives a relatively smooth neighborhood of the lifted section, with z=pi^(n-r) z', z'(P)=pi^r u. The relative logarithmic differential dlog z is identified with dlog z' (relative to R). The ordinary relative cotangent on the new chart has image pi^r times the log line at the point. Pullback of log first jets is compatible with this map, since the quotient is the same line and the log cotangent map is an isomorphism. Consequently a prescribed log connection at the section extends as a regular connection on a neighborhood in the new chart precisely when its log coefficient at the point lies in pi^r R. Indeed ordinary first jets are locally split and any integral point splitting extends locally in a free chart. This is an assertion about a neighborhood of the arithmetic section, not a regular connection on the complete generic fiber.

On the ordinary elliptic moduli chart away from 6 (étale locally at the cusp), AHE8 identifies the actual Hodge splitting torsor with the log Atiyah torsor by KS. Take the cusp parameter of contact depth n=v(Delta); r=1 gives exactly the actual U residue condition rather than full depth n. The forgotten full-depth index is pi^(n-1). The argument is local on the stack, uses a smooth chart and any necessary étale trivializations; it does not assert an integral relative GM formula on an unverified wild stack chart.

### A global scheme model with the exact dyadic charge

For the semistable Q Frey family of AHE5–6 (even parameter b with k=v2(b)>=4, a=-1 mod4), sort the raw roots e3<e2<e1 of {0,a,-b}. Let L=e2-e3, R=e1-e2, H=L+R, t=L/H. The gaps are positive and pairwise coprime. Write w_raw=dx/(2y), A_raw=||w_raw||^2 in AHE2's Hodge normalization. The integral minimal w_min=2w_raw. The raw generic lift is v_raw+m w_raw and put u=-m-e3. Define

$$
d(n)=\begin{cases}\operatorname{rad}(n)&n\text{ odd},\\
4\operatorname{rad}_{\rm odd}(n)&v_2(n)=4,\\
8\operatorname{rad}_{\rm odd}(n)&v_2(n)>4 .
\end{cases}
$$

Put d_L=d(L), d_R=d(R), d_H=d(H). The exact actual raw congruences from AHE1/6 are (proved also in AHE14)
$$
d_Hd_L\mid u,\qquad d_Hd_R\mid H-u,\qquad
d_Ld_Rd_H=4N .
$$

Consider X=P^1_Z with coordinate t on the affine chart, horizontal boundary C={0,1,infinity}, line B=O(1), with affine frame Y and infinity frame X=tY (the letters X,Y here denote the homogeneous sections). At the integral point P=[L:H], the only bad-prime contacts with C are the primes dividing LRH, with depth n=v_p(the corresponding gap). Blow up the strict cusp at the lifted section n-r_p times, where r_p=v_p(d(the gap)). Thus r_p=1 at odd primes; at 2 r_p=2 for k=4 and 3 for k>4. These are nonnegative numbers of blowups. Let f:X'->X, C' the strict boundary, P' the lifted section. All neighborhoods of P' used below are relatively smooth. The log relative line is
$$
\omega_{X'/\mathbb Z}(C')=f^*\omega_{X/\mathbb Z}(C).
$$
Indeed at each blowup the canonical line adds the exceptional divisor and the strict boundary subtracts it. Equivalently verify the equality in the pi-chart. The usual log form dt/(t(t-1)) has a simple zero at infinity as a section of the log line and t times it is a frame there. This identifies the log line with B, up to the specified sign of the affine frame.

Over C minus the cusps give B its actual squared Hodge-line metric: for the normalized elliptic equation y^2=x(x-1)(x-t), the frame Y corresponds to w_t^2 where w_t=dx/(2y), and ||Y||=A_t=4 K(t)K(1-t) on real 0<t<1. The infinity frame tY corresponds to the rescaled squared Hodge frame. Only the metric at the noncuspidal section is used; no smooth metric at the cusp is presumed. Over Q the change from raw to normalized roots is x=e3+H x_t, y=H^(3/2)y_t; the squared differential descends without a choice of square root, Y=H w_raw^2. The pullback integral generator of B at [L:H] maps to w_raw^2 (evaluate Y and X on the primitive pair L,H). This holds for the raw line, not a claim that the raw model is minimal at 2.

For a normalized generic Hodge lift eta+M w_t, where eta=x_t w_t, M=-u/H, the projected GM connection on B=W^2 is
$$
A_M=-\frac{t+M}{t(t-1)}dt .
$$
Here M is the splitting coefficient at the point, and the connection value in the displayed frame is a relative first-jet splitting. To prove the formula set F=x(x-1)(x-t) in the Legendre equation. The de Rham reduction
$$
(A+Bx)F+\partial_x Q\,F-Q\,\partial_x F/2=-\partial_t F/2
$$
holds for A=-1/(2(t-1)), B=1/(2t(t-1)), Q=(x-x^2)/(t(t-1)). Thus nabla w_t=(eta-t w_t)dt/(2t(t-1)). Projecting along the indicated complement and doubling gives A_M. The formula is rational; its integral meaning at 2 is proved next by congruences, not by an assumption of an integral short-equation GM theorem.

At primes p not dividing H use frame Y of B and log frame dt/(t(t-1)). The coefficient is (u-L)/H, so it is log-integral iff u is integral at p. At p|L or p|R the ordinary cotangent condition on the blown-up chart is divisibility by p^r_p, precisely u=0 mod p^r_p or u=H mod p^r_p respectively. At p|H use frame X=tY: A'_M=A_M+dlog t=-(M+1)dt/(t(t-1)). Relative to t dt/(t(t-1)) its coefficient is (u-H)/L. Again integrality is equivalent to integrality of u, and ordinary cotangent imposes u=0 mod p^r_p. Thus **the pullback of the ordinary relative Atiyah splitting torsor of f^*B on X' along P' is exactly the actual high-k Frey Hodge splitting torsor**, via the displayed rational affine map. This includes the dyadic lattice, without relying on integral moduli-stack KS at 2. Twisting the actual Hodge extension by its quotient dual identifies its splittings with splittings of the quotient-O first-jet extension; the generic affine map and equality of all integral affine lattices give the isomorphism of these rank-two extensions after twisting. The sign of the jet splitting versus connection is the usual j^1-connection convention of AHE8. This argument concerns evaluated arithmetic sections, not an identification of all families over X' with a universal integral elliptic curve.

For the complex orthogonal splitting use the actual Chern connection of the squared Hodge line B. By AHE8, with the hyperbolic norm on cotangent, the deviation of A_M from this connection has norm exactly exp(s_lift); the factor two from W to W^2 is essential. For differences du of lift parameters this also follows from
$$
\left\|\frac{dt}{t(t-1)}\right\|_{\rm hyp}=\frac{A_t}{\pi},\qquad
\left\|\frac{du}{H}\frac{dt}{t(t-1)}\right\|_{\rm hyp}
=\frac{A_{\rm raw}}{\pi}|du|.
$$
No optimization over auxiliary metrics. The hyperbolic norm of the pulled-back log line generator is A_raw/pi; the ordinary line is its sublattice of index 4N. Hence the exact arithmetic degree identity for this actual cotangent line is
$$
\widehat{\deg}P'^*\bar\omega_{X'/\mathbb Z}
=\log\pi-\log A_{\rm raw}-\log(4N)
=2h_F(E)-\log N+\log\pi .
$$
Here h_F=-log||w_min||=-0.5 log(4 A_raw) is the AHE2 normalization. The normal of the smooth section is the dual of its relative cotangent. With the dual metric its arithmetic self-intersection (degree of the metrized normal line) is the negative of this number. This is a conductor-sensitive arithmetic adjunction formula on a specified actual surface and actual extension, not a bound for it.

For comparison, if one stops at r_p=1 also at 2 and uses the Fubini–Study metric on B via the log frame identification, the same computation gives
$$
-P'^2=\log\sqrt{L^2+H^2}-\log\operatorname{rad}(LRH).
$$
The extra dyadic correction from rad(LRH) to 4N is exactly log2 for k=4 and log4 for k>4. The FS and Hodge/hyperbolic metric degrees differ by O(log(2+log H)), by AHE5 and A_t=4KK' (K(t)K(1-t) bounded above by a constant times 1+log H when min gaps>=1). These are separate specified metrics. Neither is silently used for the other. The total depth removed by blowups is sum_p (n-r_p) log p, not a free bounded index on the original moduli surface.

**Limit.** Arithmetic adjunction/regularity by itself does not give a sign on this degree. A local ordinary jet splitting at the arithmetic point is not a global regular connection on a proper generic curve as in AHE9. The integral class over an affine arithmetic point splits algebraically. Furthermore ordinary blowup operations along a section can change its normal degree by arbitrarily many log p without any change at infinity; generic smoothness/regularity alone does not force the needed sign. The specific conductor-reducing blowups above are canonical once the section and stopping depths are fixed, but no independent lower bound for their self-intersection is established. Such a bound of the required strength would already control the weak abc height deficit for this family. At k<=3 the stable-field construction and dispersion in AHE6–7 remain the actual model and barrier; this global P^1 jet identification is only asserted for k>=4 over Q. No circular inference from the displayed identity.

## AHE13. A single genuine pole and the exact arithmetic intersection it introduces

Write z for the variable Legendre parameter, t=L/H for its arithmetic value. For a specified admissible interior lift 0<u<H, u!=L (AHE14 excludes equality), let M=-u/H and
$$
\rho=\frac{t(M+1)}{t+M}
=\frac{L(H-u)}{H(L-u)}.
$$
This is a finite rational point outside [0,1], negative if u>L and greater than 1 if u<L. The rational interpolation
$$
M_\rho(z)=\frac{(\rho-1)z}{z-\rho}
$$
equals M at t, has M(0)=0, M(1)=-1, and is bounded at infinity. Direct substitution yields the actual projected connection A=-dz/(z-rho) on B. In frame zY at infinity its connection form is A+dlog z, regular there. Thus it is regular at all three geometric cusps, with exactly one extra simple pole of residue -1 at rho, consistent with the classical residue-degree theorem for B of degree one. The global horizontal section is (z-rho)Y (vanishing at rho). At the arithmetic point its connection difference from Chern is minus the logarithmic derivative of its squared norm:
$$
e^{s_{\rm lift}}=\|\partial\log\|(z-\rho)Y\|^2\|_{\rm hyp}(t).
$$
This is the actual full physical norm, not the norm of the section itself. Constant scaling of the section leaves this derivative unchanged.

The arithmetic cost of the new pole is exactly computable. Put
$$
A=L(H-u),\quad B_0=-Ru,\quad C_0=H(L-u),\quad A+B_0=C_0,
$$
and g=gcd(A,B_0)>0. Pairwise coprimality of L,R,H gives
$$
g=\gcd(H,u)\gcd(L,u)\gcd(R,H-u).
$$
Proof prime by prime: outside LRH no common prime can divide u and H-u. At p|H the valuation of g is min(v_p(u),v_p(H)); at p|L or R it is respectively min(v_p(L),v_p(u)) or min(v_p(R),v_p(H-u)). The admissibility conditions imply g>=4N by divisibility. The pole section is the primitive rational point [A/g:C_0/g] (signs allowed); its projective height is at most 2log H-log g, and its intersection with the original section [L:H] has exactly determinant ideal (LRH/g), because L C_0-H A=-LRH. Thus at every finite prime the intersection length is v_p(LRH)-v_p(g), with no unspecified cancellation. These are intersections on the original P^1_Z. On the modified model the corresponding strict transforms can only be used with the explicit blowup corrections; no equality with this original intersection is assumed. The primitive O(1) section s_rho=(C_0/g)X-(A/g)Y evaluates to an integer of absolute value LRH/g times the integral line generator. With the specified Hodge metric at P, the degree formula is exactly
$$
\widehat{\deg}P^*\bar B=\log(LRH/g)-\log\|s_\rho(P)\|.
$$
This is the arithmetic pole-divisor identity with the actual pole, finite gcd and real metric. It does not bound the gradient in the preceding formula. In particular a small gradient does not imply a small value of the section, and the new pole can carry substantial height and intersections. On the eight certified examples AHE15 the primitive pole height numerator max(|A|,|B_0|,|C_0|)/g is smaller than H (see local-output), but no uniform height descent, much less propagation of the near-splitting condition to the new pole triple, is proved.

This actual construction isolates the next independent problem: control the gradient of the primitive horizontal section at an arithmetic point under the exact finite intersection constraint, or bound the normal degree of the conductor-reduced section by a separate geometric mechanism. Neither follows from the divisor identity or positivity of a Chern curvature. AHE18 proves a local two-sign curvature obstruction to treating log of this gradient norm itself as a positive Green function.

Sources: AHE1–2,5–9 (Cais, BK I/II, classical GM, audited in earlier notes); elementary Cartier blowup adjunction as proved on the indicated chart; Legendre differential identity above; AHE14 for the real formulas. All further geometry and pole arithmetic here is explicitly derived. Exact symbolic and integer checks are in computations/CP-H03/check_local.py. No assumption on the missing supported arithmetic base, no theorem of general arithmetic intersection positivity invoked.
