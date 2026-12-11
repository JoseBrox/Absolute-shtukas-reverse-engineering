# AHE1–2 — Integral Weierstrass lift and actual Hodge size

F0.7a-H / F0.5c-H, CP-H01. Original deductions from AHE0 and the references below; independently reviewed favorably by Main/D at CP-081 and selectively integrated under the maintainer's explicit decision; see [CP-HM1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/06ff19cec5bd25fc9e55172a0f392acf7c7003a1/checkpoints/CP-HM1-reviewed-semistable-hodge-extension.md). All calculations here concern the **truncated** ordinary de Rham lattice on the minimal regular semistable model, not an unrestricted integral de Rham complex. No target inequality is assumed.

## AHE1 (proved here): actual basis and all-prime congruence

Let E/Q be semistable, with global minimal generalized integral Weierstrass equation
\[
 y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6.
\]
Use the usual invariants b_i,c_i,Delta. Let X be its minimal regular proper model, W,L,U,B as in AHE0. Let w=dx/(2y+a_1x+a_3) be the invariant minimal differential. Then W=Zw and B is dual to W. At each bad p let (x_p,y_p) be the unique geometric singular point of the minimal plane cubic modulo p; it is F_p-rational, including the nonsplit case (the singular point, not necessarily its branches, is rational). Write N=product of the bad p.

The rational second-kind differential xw represents an actual integral class v in L and its projection b to B is primitive. In this basis,
\[
 L=\mathbf Zw+\mathbf Zv,\qquad
 U=\mathbf ZNw+\mathbf Z(v+rw),\qquad
 r\equiv -x_p\pmod p\quad(p\mid N).
\]
The cup of w,v has algebraic trace +1 with the oriented complex comparison trace (2 pi i)^(-1) integral; in particular this is a unimodular basis. Equivalently, for p not dividing 6 and p|N,
\[
 (12r-b_2)^2\equiv c_4,\qquad
 (12r-b_2)^3\equiv c_6,\qquad
 12r-b_2\equiv c_6/c_4\pmod p.
\]
The node formula, rather than division by 12, is used at 2 and 3.

**Proof of the lattice, not just a generic identification.** The minimal Weierstrass model is contracted from X away from the zero section O; the minimal invariant differential generates its dualizing sheaf and the pullback generates the relative dualizing line of the minimal regular model in the semistable case. This follows also fiberwise: the smooth fiber has a nowhere-zero invariant differential, and on the normalization of every component of an I_n fiber the invariant dualizing section is a nonzero differential with opposite residues at its two branches (the line is trivial on every component; nonzero residue propagates around the cycle). At the section its leading coefficient is 1.

Use U_0=X\O and a Zariski open V containing O where t=-x/y is regular, its zero locus is O, and the pole corrections below are regular; V can be chosen in the smooth locus, by taking the union of neighborhoods of points of O and removing other poles. The standard formal equation with s=-1/y is s=t^3+a_1ts+a_2t^2s+a_3s^2+a_4ts^2+a_6s^3, giving
\[
 x=t^{-2}-a_1t^{-1}+O(1),\quad w=(1+a_1t+O(t^2))dt.
\]
These are integral expansions (the formal section parameter and the dualizing generator are integral; the displayed coefficients can be calculated over Q and hence over Z). Thus xw has exactly principal part t^(-2)dt and no simple pole, over every residue characteristic. With f=-1/t, the pair of local forms xw on U_0 and xw-df on V, and overlap function f with the appropriate Čech sign, is a genuine cocycle of [O -> omega]. The projection to H^1(O) is the class of a principal part +/-1/t; residue pairing with w is +/-1, so it generates the dual. This argument uses a Čech cocycle mapping to hypercohomology, not an assumption that X\O is affine (it need not be when there are exceptional components). The generic class agrees with the differential of the second kind. The exact Hodge sequence of Cais now proves the asserted basis; the orientation/cup sign is checked independently in AHE2.

At a regular node, étale locally after unramified descent, xy=p times a unit; the ordinary cotangent injects into omega with image (x,y)omega, as follows from the relation y dx+x dy=0. In particular the quotient is supported at the nodes and a dualizing generator has nonzero image. The quotient of the two truncated complexes is this skyscraper sheaf in degree one, so U_p is the kernel on H^1. Every node of the I_n cycle maps to the unique singular point of the Weierstrass cubic, even on exceptional components: the resolution is an isomorphism off that point. All these nodes are in U_0, where v is represented by xw. Thus the image of v is x_p times the image of w at every node. The image is unchanged by a coboundary since df maps to zero in the quotient. A class aw+bv lies in U_p exactly when a+b x_p=0 modulo p. This proves surjectivity to B and the single p-layer directly, even for n>1. At smooth primes the complexes agree. CRT gives the claimed global basis; v -> v+kw shifts r -> r-k. Cais 6.7 and 6.9 independently give the same conductor index. For the invariant congruences, complete the square and shift X=x+b_2/12; the equation is Y^2=4X^3-(c_4/12)X-c_6/216. At the double root d, c_4=144d^2, c_6=-1728d^3. Take 12r-b_2=-12d. This proves all three congruences, using c_4 a unit at a multiplicative fiber. The same proof works over a DVR and over a number field with local minimal models, but there need not be a global integral Weierstrass basis there.

## AHE2 (proved here): real formula with an independent normalization

Take the Hodge norm of w to be u^2=A=(i/2) integral w wedge conjugate(w). On H^1 use the positive Hodge metric with equal norms for w and conjugate(w), mutually orthogonal. Let period lattice Omega_1(Z+tau Z), y=Im tau>0. Thus A=|Omega_1|^2 y. The standard elliptic uniformization gives x=wp-b_2/12, w=dz. If eta_i are the full quasi-periods of zeta (zeta'=-wp), the periods of v are P_i=-eta_i-b_2 Omega_i/12. The Legendre identity eta_1 Omega_2-eta_2 Omega_1=2 pi i implies Omega_1 P_2-Omega_2 P_1=2 pi i. Hence the algebraic trace of w cup v is 1. Since integral w wedge conjugate(w)=-2iA, write
\[
 v=\alpha w-\frac{\pi}{A}\overline w,\quad
 \alpha=-\frac{b_2}{12}-\frac{\pi^2}{3\Omega_1^2} E_2^*(\tau),\qquad
 E_2^*=E_2-3/(\pi y).
\]
In particular v_B=pi/u, irrespective of the sign choice of the real periods. The formula for alpha follows from eta_1=pi^2 E_2/(3 Omega_1) and the displayed Hodge decomposition; alpha is real because the algebraic classes are real for the real structure. Under the other common overall normalization of the Hodge metric the norm ratio is unchanged. For the degree convention here h_F=-log u over Q (the usual stable Faltings height with this Hodge normalization; changes by an absolute convention constant only). The logarithmic BK size is exactly
\[
 \exp s(U)=\frac{A}{\pi}\min_{m\equiv r\pmod N}|\alpha+m|,
 \qquad 2h_F+s(U)\le \log N-\log(2\pi).
\]
Zero gives s=-infinity. If c_4>0 and q is real with E_4(q)>0 and c_6 E_6(q) nonzero, choose the fourth-root scaling by matching c_6=(2pi/Omega_1)^6 E_6; put sigma=sign(c_6/E_6)=sign(Omega_1^2). Then
\[
 |\Omega_1|^2=4\pi^2\sqrt{E_4/c_4},\quad
 \exp s(U)=\frac{\pi y}{3}\min_{m\equiv r}
 \left|(12m-b_2)\sqrt{E_4/c_4}-\sigma E_2^*\right|.
\]
For general shapes the preceding complex-period formula is the valid one. This second form isolates a modular approximation with the actual congruence and full physical norm, not merely a normalized distance.

## Exact examples and reproducibility

Inputs: Cremona 11a1 (LMFDB 11.a2) [0,-1,1,-10,-20], and Cremona 37a1 [0,0,1,-1,0] chosen for positive discriminant, different complex component count, and nonsplit multiplicative reduction. The invariant computations certify minimality: at the unique bad prime c_4 is a unit (hence no scaling can lower the discriminant); at every other prime Delta is a unit. The tangents at each singular point are distinct over the algebraic closure, split at 11 and nonsplit at 37. The valuation gives I_5 and I_1, respectively. All nodes of the I_5 fiber give the same congruence by AHE1.

- 11a1: b_2=-4, c_4=496, c_6=20008, Delta=-161051=-11^5. Singular point (5,5) mod 11, slopes 5,6. N=11; r=6; U=<11w,v+6w>. The nearest admissible m=-5. 
- 37a1: b_2=0, c_4=48, c_6=-216, Delta=37. Singular point (5,18) mod 37, tangent slope square 15 (nonsquare). N=37; r=32; U=<37w,v+32w>. Nearest m=-5.

For both cases the rational certificate brackets q using the intermediate value theorem on (j-1728) E4^3-j E6^2. The modular identity E4^3-E6^2=1728 Delta_mod guarantees this root yields the required j; matching both c_4 and c_6 by the period scaling gives the actual complex elliptic curve with w, not just its j. The root need not be proved unique for this certificate: any root inside the bracket with the specified signs and period scaling realizes the same curve. Both q intervals have absolute value <1/1000. Lambert series sum n^(k-1) q^n/(1-q^n) to M=18. The omitted absolute sum is bounded by (M+1)^(k-1) rho^(M+1)/((1-rho)(1-2^(k-1)rho)), via a geometric majorant. Pi is enclosed by Machin's identity with alternating series; logs by range reduction and the positive atanh series; all endpoints outward rounded with exact Fraction arithmetic, square roots via integer isqrt. No floating point used for the certificate. The |alpha+m|<N/2 strict interval certifies the unique closest m over the entire infinite progression. See ../../computations/CP-H01/certify.py and output.txt. Values below rounded outward in the output, not numerical guesses.

- 11a1: u=1.360714379822.., v_B=2.308781842960.., alpha=-0.047913580483.., defect 5.047913580483.., exp(s)=2.975061770347.., s in [1.090264801924,1.090264801925].
- 37a1: u=2.708898805933.., v_B=1.159730532092.., alpha=0.113219334661.., defect 4.886780665338.., exp(s)=11.414543243345.., s in [2.434888265457,2.434888265458].

## Source audit

- Bost–Künnemann I, arXiv:math/0701343v1, section 3.5.1, Prop 3.5.3, Cor 3.5.5, Theorem 3.7.3 (3.63): normalized RMS Hilbert–Schmidt size, orthogonal lift, covering radius upper bound, not a lower bound. Checked original text, PDF page 41 image. Künnemann, Oberwolfach Report 1/2005 p.56 explicitly constructs this truncated semistable Hodge extension; checked page image. Attribution, not a priority claim.
- Cais arXiv:0806.2688, Prop 5.7–8, Lemmas 6.4–5, Thm 6.7, Remark 6.9 (6.15), DOI 10.5802/aif.2490. The regular, no-multiple-fiber and semistable hypotheses are fulfilled here. Checked theorem and remark in text and PDF images pp.28,30. Note Art(X/S) differs from generic Art(E/K); the equality for semistable is with the latter (6.10). The Čech proof independently computes the image/kernel.
- Bost–Künnemann II arXiv:0807.4374v2, Theorem 3.2.5 and §4: relative arithmetic Atiyah class and qualitative vanishing for unitary connections on line bundles; verified theorem page image. It is not a bound for the present extension; lower-size investigations remain separate.
- Standard Weierstrass uniformization and invariant formulas, Silverman, Arithmetic of Elliptic Curves, III and VI; full quasi-period convention checked against Chen–Lin, Critical points of the classical Eisenstein series of weight two, §1 (eta_2=tau eta_1-2pi i, eta_1=pi^2 E2/3 for lattice <1,tau>). LMFDB 11.a isogeny class confirms Cremona/LMFDB label difference. The 37a1 coefficients and all arithmetic are checked directly. No external numerical data used as certificate.
