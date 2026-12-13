# CP-A52 supplement — Actual diagonal relative cotangent and loss of phase/Ext

A-043 / F0.7b. Work on the actual CP087-O ordinary monic overlap, not on a substitute higher gauge. Pin Main e05592a7a6fb3b4920572abd3effc5baac9a22b9, refreshed to 46e96f931974e0c58b866f562da6e9ad4ae8eefe. Write root uniformizer r_0 with r_0^M=p, p=5, geometric M=p^n, g=M/L, L=p^N; Z=bV, b=r_0^v, v=d_i ell>0. V is a unit. Retain all original second-root W factors via the actual common monic flat base change. Here r_0 is not the r=x(A4) of the arithmetic note.

## A274. The actual diagonal relative cotangent and its high-weight phase

Use the actual lower unit algebra A_L=B[Y]/(Y^L-a), C_g=A_L[Z]/(Z^g-b^g Y), D=A_L[V]/(V^g-Y). Since the equations are monic regular, the relative cotangents over A_L are two-term complexes; on the D side use dlog V and divide the monic relation by the unit Y. The induced conormal map from the C_g side multiplies by Z^g, and the differential map multiplies by Z. Thus cotangent transitivity and derived base change identify the identity pullback of L_(D tensor^L_Cg D)/D with L_(D/C_g) and give the free model
$$
Q_g=
[D f_g\xrightarrow{(-Z^g,\;gZ^{g-1})}
D u_g\oplus D e_Z\xrightarrow{(g,Z)}D t_g]
$$
in degrees -2,-1,0. The sign of f_g is fixed as displayed. The original common W extension is flat; transitivity over the common base retains this presentation after base change. These are actual relative cotangents (standard cotangent transitivity and complete intersection presentation, e.g. [Stacks, cotangent complex of a local complete intersection](https://stacks.math.columbia.edu/tag/08SH)). No claim that the original syntomic mapping spectrum is its cotangent.

For g2=k g1 the actual transition induced by the monic presentation gives
$$
Q_{g_2}\longrightarrow Q_{g_1}:
\qquad k Z^{g_2-g_1},\quad \operatorname{diag}(k,1),\quad 1.
$$
Indeed the first conormal comparison is the same factorization of the geometric sum as CP087-O; the lower unit relation changes by Y2=Y1^k. One may compute over B with the two regular monic relations and cancel the lower relation which maps identically to V^M-a. The remaining differential in log V is unchanged. This recovers the above cone map, or check its two displayed chain equations directly. All elements used are invariant on the actual graded monic diagrams.

Let G=M v_p(g), R_0= M v_p(L), h be a generator of (g,Z), equivalently a unit times r_0^min(G,v). Since r_0 is regular and one of the entries (g/h,Z/h) is a unit, H^-2=0, H^0=D/h, and H^-1=D/(h Z^{g-1}) with syzygy w_g=(-Z/h,g/h). This follows by an integral basis change, not by dividing by a zero divisor. The H^-1 transition multiplies by k h1/h2; H^0 reduces. RA213, developed independently during this session, obtains the same presentation with opposite f_g sign and computes its additional intermediate-contact extension class. Preserve that class.

The genuine high row weight ratio is T^4, T=V'/V, viewed as the character mu_g -> mu_M (the high phase, **not** the finer-output character into mu_L). It has exact order g at the original group level when p=5. The base-change diagram through D tensor_(A_L) D induces on identity cotangents [D --g--> D] -> Q_g, u_g,t_g the indicated inclusions. CP087-P gives for the high character a map C_M=[D --M--> D] -> Q_g with degree -1 vector (4L,0) and degree 0 scalar 4. In particular the distinction from a chosen primitive phase in the output quotient is typed. AP203 independently calculates the annihilator for actual lower-output phase characters; the following is the high-character case and its finite reduction.

As 4 is a unit, compute the annihilator of the same chain map with 4 removed. A homotopy of its scalar s to zero has components (a,b) in degree 0 and t in degree -1, with equations
$$
s=g a+Z b,\quad sL=M a-Z^g t,\quad 0=M b+gZ^{g-1}t .
$$
Before reduction, cancellation of the regular g reduces the last two equations to L b+Z^{g-1}t=0. Set delta=gcd(L,Z^{g-1}), interpreted as the principal common root-power ideal generator. Such b are exactly the multiples of Z^{g-1}/delta. Hence the annihilator ideal in D is
$$
\boxed{(g,\ Z^g/\delta)}.
$$
Its root-valuation exponent is h_phase=min(G,vg-min(R_0,v(g-1))). The exact p-power scalar order of the high phase after the map into Q_g is p^ceil(h_phase/M). All valuations refer to r_0-powers on the actual flat monic coefficient, not arbitrary fields.

For derived reduction mod p^P with P<=n put R=MP. Use the same free source, target and homotopy equations, now M=0. The annihilator condition becomes s in (g,Z), together with sL in Z^g Ann(gZ^{g-1}). These are sufficient: choose t for the second relation and a,b for the first. The exact root-power exponent of the scalar annihilator is
$$
H_R=\max\left(\min(G,v,R),\
\max(0,\min(R,vg+\max(0,R-G-v(g-1)))-R_0)\right).
$$
This follows by taking the intersection of the first ideal and the ideal quotient of Z^g Ann(gZ^{g-1}) by L. The powers and intersections are exact since D is flat over the root DVR. At P=N it reduces to min(G,v,R). Thus, for instance, on the actual M=125,L=5,g=25,v=1 chart, the high phase has group order 25 but its image in Q_g has order 5, integrally and at output reduction. At M=625,L=5,g=125,v=1 the analogous loss is from 125 to 5. This is an explicit typed loss under an actual cotangent map, not a failure of CP087-P on the phase group itself. C43 AP203 gives the analogous precise order and loss for the finer-output phase of a strict transition, with its correct lower-level coefficient inclusion. Neither computation is a substitute for the two original marked cup maps.

## A275. An explicit first-order chain detector of the ordinary overlap's low Ext class

Use CP087-O's actual free DG D-module model K_g with A_g=D[T]/(T^g-1), augmentation epsilon, e of homological degree 1, gamma_j of degree 2j, d(ae)=Z(1-T)a and d(a gamma1)=Z^{g-1} N_g epsilon(a)e where N_g=sum_(j=0)^(g-1)T^j. For the normalized monomial representative a=sum_(j=0)^(g-1)a_j T^j define a D-linear map partial_g: K_g -> Q_g (Q_g reindexed homologically):
$$
\begin{aligned}
a&\mapsto \sum_j j a_j,\\
ae&\mapsto (Z a_{g-1},-\epsilon(a)),\\
a\gamma_1&\mapsto-\epsilon(a),\\
\text{higher degrees}&\mapsto0.
\end{aligned}
$$
This agrees with the degree-zero first-order unit derivative and includes the wrap correction; do not drop that term. It is an explicit chain map. In degree 1, differentiation on the normalized cyclic monomials of (1-T)a gives -epsilon(a)+g a_(g-1). In degree 2 the image of the differential is (Z^g,-g Z^(g-1))epsilon(a); in degree 3 augmentation of (1-T)a vanishes. Higher checks are zero. This is a first-order D-linear detector on the specified overlap model, not an asserted universal derived derivation of an unverified cofibrant E-infinity model.

For g2=k g1 and the actual CP087-O transition F, the detector square commutes up to the explicit chain homotopy from degree 0 of K_g2 to degree 1 of Q_g1
$$
s(a)=(-\sum_j \lfloor j/g_1\rfloor a_j,0),
$$
with other components zero. In degree 0 the difference of derivatives is -g1 times the carry sum, giving d s. In degree 1 use the change in carry under the cyclic shift by T; this gives s d and exactly the wrap terms of the two chain maps. In degree 2 augmentations commute and both maps multiply by the actual coefficient k Z^(g2-g1). This proves naturality up to the specified integral homotopy, also after derived finite reduction. No artificial choice of separate cohomology representatives.

Now take the CP087-O O6 witness for omega=1-T^g1 in the kernel of H0 of the strict transition. Its upper prefix lift maps under F to N_g1 e and its lower image is zero. Applying partial_g1 yields the upper cycle (Z,-g1)=-h1 w_g1. In
$$
\operatorname{Ext}^1_D(D/Z,H^{-1}Q_{g_1})
\simeq D/Z \qquad(g_1>1)
$$
the class is -h1 mod Z (the relation h1 Z^(g1-1) is divisible by Z). This calculation for the fixed witness can be made after choosing a unimodular complement to w_g1, which splits the displayed complex into its two-term torsion blocks. Thus **when v<=M v_p(g1), the detector sends the fixed extension witness to zero**, while the original ordinary Ext residue 1 in D/(Z,k) is nonzero. Its image is zero integrally and hence remains zero on derived finite coefficient reduction of this map. In the deeper chamber the coefficient -h1 can survive. This is a concrete compatible first-order detector that loses the ordinary low extension witness. It does not show that the full relative cotangent transition is always diagonal or always loses all extensions: E31 RA213 proves its own indispensable intermediate-chamber Ext. Nor does it assert that arbitrary higher cup operations factor through partial_g, or identify allowable syntomic lift corrections. It shows why the ordinary low extension and the relative cotangent of the actual overlap should be retained separately in constructing the marked higher comparison.

Verification: [overlap_cotangent.js](../computations/CP-A52/overlap_cotangent.js) executed in ECMAScript, 819 chain checks, 336 transition checks, 1280 homotopy-annihilator checks on small DVR quotients, 16 Ext checks, and actual p=5 depth/precision calibrations for M=25,125,625. The general identities above are algebraic; these diagnostic cases are not a computation of full syntomic mapping spectra. Read publication-refresh C43 AP203–205 and E31 RA211–213: the cotangent presentation and phase loss independently overlap, while the actual output-specific maps and second-root path require the correct coefficient inclusion. Preserve C43's warning that a primitive ordinary Ext residue times a Hodge path detector is not automatically the true torsion phase's Hodge coefficient. H10's typed divided outputs and conductor-deformation torsion are separate native constructions. No new central gate or independent degree proof.
