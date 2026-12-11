# AHE10–11 — Exact equality-branch exclusions, large-conductor estimate and genuine near-splittings

CP-H02. Independent review pending. AHE1–2 conventions. No abc/Szpiro or other project premise.

## AHE10 (proved): invariant equality branches do not give asymptotic almost-splittings over Q

Take a semistable E/Q, its actual minimal Weierstrass basis and any admissible m. Put T=12m-b2. Shift x to x+m so the lift is the new xw, b2'=-T, with c4,c6 unchanged. Away from 6 the actual congruences are T^2=c4 and T^3=c6 modulo every bad prime. We treat the potentially dangerous cases when one equality is exact in Z.

If c4=T^2, the shifted b4'=0, c6=T^3-216b6'. Therefore D=(T^3-c6)(T^3+c6). Any p>=5 dividing T^3+c6 would be bad, with c4 a unit by semistability; T is then a unit and the actual c6=T^3 mod p contradicts c6=-T^3 mod p. At p=3, if T is a unit, T^3+c6=-2(b2'^3+108 b6') is a unit; otherwise good reduction forces v_3(D)=3, while v_3(T^3-c6)>=3. Thus again valuation zero. At p=2, for T odd the other factor T^3+c6 has valuation exactly 1. Otherwise good reduction gives v_2(D)=6 and v_2(T^3-c6)>=3. In all cases 0<|T^3+c6|<=8. This retains the dyadic/triadic constraints that would otherwise allow spurious S-unit counterexamples.

Consequently as |T| tends to infinity along this equality branch, c6=-T^3+O(1), |j| is comparable to |T|^3, and tau tends to the cusp in a fundamental domain. From AHE2, E4,E6->1, E2*->1, with sign of Omega_1^2 matching c6 for real q near zero, so Theta/T->-1. Also A~4 pi^2 y/|T|. Thus e^(s_lift)~(2pi/3)y tends to infinity, at least logarithmically in |T|. Bounded T leaves finitely many invariants; no exact-zero claim is made for those finite cases.

If c6=T^3, use D=(c4-T^2)(c4^2+c4 T^2+T^4). For p>=5 dividing the second factor semistability and the congruence imply T unit and the factor congruent to 3T^4, a contradiction. Since c4=T^2-24b4', the first factor has v_2>=3 and v_3>=1. At either 2 or 3 with c4 nonunit the good-reduction valuation of D is respectively 6 or 3, so the second factor has valuation <=3 or <=2. If c4 is a unit at 2 the factor is odd; if c4 is a unit at 3 the expansion 3T^4-72T^2 b4'+576b4'^2 has valuation exactly 1. Thus 0<c4^2+c4 T^2+T^4<=72. This positive definite expression bounds c4 and T, and hence c6. The cube equality branch gives only finitely many invariants.

One unconditional large-conductor estimate follows. Put R=max(sqrt(|c4|),|c6|^(1/3)) and N'=N/gcd(N,6). On the standard modular fundamental domain, E4,E6 have no common zero and are bounded, with limiting values 1 at the cusp. Hence A is comparable to y/R and |Theta|<=C R (E2* bounded). If T^2 is not exactly c4, |T^2-c4|>=N'. When N'>=C0 R^2 with sufficiently large absolute C0, this forces |T-Theta|>=c sqrt(N'), giving full size at least c sqrt(N')/R. For the square equality use the preceding cusp estimate. Uniformly for sufficiently large R in this large-conductor range,
\[
 e^{s(U)}\ge c\min(\sqrt{N'}/R,\log R).
\]
This is a genuine bound on the physical minimum, independent of any conjecture, but on a range where the conductor already dominates the height. It is not Milestone 2 for a sufficiently general family. The critical low-conductor region and both nonzero congruence differences are not resolved. In particular equality of one invariant cannot be used to manufacture a growing near-j0 counterexample by hiding the opposite discriminant factor at 2 or 3.

## AHE11 (experimental search, three rigorous finite examples)

For rational Frey triples k>=4 with the semistable minimal Q model, let e1>e2>e3 be the ordered raw roots {0,a,-b}, H=e1-e3=max(|a|,|b|,|c|), t=(e2-e3)/H. With K(t),E(t) complete elliptic integrals (parameter t, not modulus), integrating over the real oval gives
\[
 \Omega_1=2K(t)/\sqrt H,\quad A_{\rm raw}=4K(t)K(1-t)/H,\quad
 \alpha_{\rm raw}=e_1-H E(t)/K(t)+\pi/A_{\rm raw}.
\]
For the last identity substitute x=e3+(e2-e3)sin^2 theta on that oval to compute the second-kind period, then use the Hodge decomposition of AHE2. This enables screening with SciPy double precision, without claiming rigorous intervals for every candidate.

We enumerated 319,076 primitive unordered positive triples X+Y=H<=4096 for which the even parameter has k>=4. Signed parameters are fixed by placing the even term at b and choosing a=-1 mod4. CRT is exact: m=0 mod 4 rad_odd(ab) at k=4 (8 instead of 4 at k>4), m=-a mod rad_odd(c). The progression modulus is 4N, where N is the actual minimal Q conductor. The approximate smallest candidates were then independently certified using the actual minimal model, singular-point equations at every bad prime, the q-series tail and rational interval scheme of CP-H01, not the SciPy values. The reported intervals certify uniqueness of the nearest lift and its size (not global ranking of all screened curves).

- (1,512,513), a=-1,b=-512,c=-513, k=9. Minimal [1,-128,0,-32,0], Delta=269485056, N=114, r_min=100 mod 114, m_min=-14. Raw m=-56, alpha_raw in [56.369420868459,56.369420868460], A_raw in [0.055242331335,0.055242331336]. e^s in [0.006495963120,0.006495963121], s in [-5.036574353390,-5.036574353389], h_F in [0.754865693229,0.754865693230].
- (243,1805,2048), a=243,b=-2048,c=-1805, k=11. Minimal [1,-573,0,31104,0], Delta=3152005008998400, N=570, r_min=438, m_min=-132. e^s in [0.018329576622,0.018329576623], s in [-3.999239314902,-3.999239314901].
- (625,2048,2673), a=-625,b=-2048,c=-2673, k=11. Minimal [1,-356,0,-80000,0], Delta=45727545600000000, N=330, r_min=280, m_min=-50. e^s in [0.122952879741,0.122952879742], s in [-2.095954088538,-2.095954088537].

These are genuine near-splittings of U, not of L. They rule out naive size>=0 and require any proposed constants to absorb sizable exceptions. They do not refute s>=-delta h-C for arbitrary C. No exact splitting or asymptotic counterexample was established. For k<=3 AHE7 excludes exact splitting; for k>=4 no general quantitative separation theorem for the rational modular quasi-period was proved. The scan is deliberately bounded and does not certify the minimum over all 319076 triples. Reproduction scripts and exact output are in computations/CP-H02.
