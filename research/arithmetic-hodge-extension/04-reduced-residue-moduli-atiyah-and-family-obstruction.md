# AHE8–9 — Actual logarithmic moduli Atiyah comparison and an algebraic-family no-go

CP-H02, H-001, F0.7a-H/F0.5c-H. This is a genuine comparison with the classical *moduli* connection and its jets, not the conjectural arithmetic base of the other routes. Independent review pending. Work over Z[1/6] for finite comparisons; the 2,3 and stable-field lattices are treated separately in AHE1 and AHE6. No target inequality used.

## AHE8. The projected connection and the reduced residue condition

Use c=c4,d=c6,D=c^3-d^2=1728 Delta. On the framed universal Weierstrass chart Y^2=4X^3-(c/12)X-d/216, put w=dX/Y, eta=Xw. The actual primitive lift v+mw of AHE1 is eta+(T/12)w with T=12m-b2. Cup trace is 1. The Hodge quotient projection of eta generates the dual. In particular the log de Rham extension on the stable nodal chart has this integral basis by the same principal-part calculation at the section as AHE1; no new noncanonical lattice.

The Gauss–Manin connection has
\[
 \nabla w=-\tfrac1{12}d\log D\, w+B\,\eta,\qquad
 B=\frac{2c\,dd-3d\,dc}{D}.\tag{1}
\]
Here dd is the differential of d=c6, not a second derivative. Formula (1) follows from the following elementary de Rham reduction: with g=c/12,h=d/216,f=4X^3-gX-h,D_0=g^3-27h^2, G=dg,H=dh, set
\[
 A_0=-\frac{g^2G-18hH}{4D_0},\quad
 B_0=\frac{3(-3hG+2gH)}{2D_0},\quad
 R=\frac{g(-3hG+2gH)}{2D_0}+2 A_0X-2B_0X^2 .
\]
Then (A_0+B_0 X)f+R'f-Rf'/2=(XG+H)/2, giving the result by the exact differential d_X(R/Y). This also agrees with Fonseca, Appendix A, Lemma A.1 (original PDF p.60). The calculation can be performed over Q first and the displayed rational coefficient formula is integral away from 6 and the indicated divisor. No p-adic unit-root complement is substituted.

Project along the chosen primitive complement eta+(T/12)w. The resulting logarithmic connection on the Hodge line W has local form
\[
 a_T=-\frac1{12}d\log D-\frac{T}{12}B
 =-\frac14 d\log c+\frac{(d-Tc)B}{12c}
 =-\frac14 d\log c+\frac1{12}(1-Tc/d)d\log j .\tag{2}
\]
Use the first equality where c or d vanishes; the last equality is for c,d units near a cusp, since B=(c/d)dlog j. On the smooth weighted Weierstrass moduli stack over Z[1/6], with boundary D=0 away from c=d=0, B is the Kodaira–Spencer isomorphism W^2 -> Omega^1(log cusp) in the chosen frame: the numerator annihilates the scaling direction (4c,6d), and off D is nowhere zero in the relative horizontal quotient because c,d not simultaneously zero. At a cusp c,d are units; dlog j has a simple logarithmic pole with residue -1 in a local smoothing parameter, since D is smooth transverse to the scaling direction. Thus the map extends as an isomorphism of the indicated log lines. The log Gauss–Manin extension is the usual canonical semistable extension; the basis and the w-column are the explicit local checks needed here. Work on étale charts, or descend with the usual weight changes. See Fonseca §5.4 and Harron–Xiao §3.2 for the general KS and projected connection construction.

**Actual moduli jet torsor.** The log first principal-parts sequence on moduli is 0->W tensor Omega^1(log cusp)->J^1_log(W)->W->0. A splitting of the Hodge filtration gives the projected connection as above; changing a splitting by h in Hom(W^vee,W)=W^2 changes the connection by -h composed with KS. A connection is equivalent to an O-linear jet splitting by j^1-connection (fix this sign convention). Thus the corresponding affine torsors are identified, with the linear part KS, and consequently the extension itself is identified with J^1_log(W) tensor W^(-2), using KS on the left. This is a pullback from moduli, not an ordinary relative Atiyah class over Spec Z; the latter loses the differential directions. The assertion follows on the chart from (1)–(2) and is functorial under changes of Hodge frame.

For a semistable arithmetic point, p>=5 multiplicative of depth n, pull back this log jet extension to the local arithmetic ring. Formula (2) identifies the residue of the projected splitting, in a trivialization, with -(1-Tc/d)/12 times the generator of the boundary quotient. The ordinary moduli jet lattice pulls back with left ideal (D), of valuation n; its primitive lifts have T=d/c mod p^n. In contrast the actual ordinary de Rham extension U of the *regular model* is the kernel of that residue restricted to the **reduced** divisor, with T=d/c mod p. This is precisely AHE1; at all nodes the same evaluation is obtained. Hence the ordinary-jet pullback sits inside U with local index p^(n-1), not equality when n>1. Over a DVR with residue uniformizer use its valuation instead of p; under ramification the full depth changes and the reduced condition stays one layer. This comparison preserves the conductor charge and does not conflate ordinary jets on moduli with the ordinary truncated de Rham complex. It needs no arithmetic relative derivation of Z itself.

At infinity give the jet torsor its Chern splitting from the actual Hodge metric A=|Omega_1|^2 y, y=Im tau. The Hodge-orthogonal projection of the flat connection on W is its Chern connection (in a holomorphic frame, its coefficient is partial log A; differentiate the cup pairing with the antiholomorphic frame). In AHE2 notation its complement coefficient is
\[
 \Theta=4\pi^2 E_2^*(\tau)/\Omega_1^2.
\]
The period determinant gives B=Omega_1^2 d tau/(2 pi i): indeed Omega_1 dOmega_2-Omega_2 dOmega_1=Omega_1^2 d tau and the cup determinant for w,eta is 2 pi i. With the hyperbolic cotangent norm ||d tau||=y, the **full physical size for a specified splitting** satisfies the exact metric identity
\[
 2\|a_T-a_\Theta\|_{\rm hyp}
 =\frac{A}{12\pi}|T-\Theta|
 =e^{s_{\rm lift}}.\tag{3}
\]
Thus the Chern deviation of the genuine reduced-residue moduli jet torsor is an independently identified realization of the same scalar, with an explicit constant, not just a normalized distance. This uses the genuine Hodge and hyperbolic metrics. The curvature gives positivity of W on a compact nonisotrivial geometric base, but does not itself give a pointwise lower bound for (3).

**Local conormal interface for C/E/D.** At the enhanced cusp put U1=c-T^2,V1=d-T^3. The equations D and Z=d-Tc have first-order terms
\[
 D=3T^4 U1-2T^3 V1+O((U1,V1)^2),\quad Z=V1-T U1.
\]
The determinant of these two linear forms is T^4, a unit at a multiplicative cusp (p>=5). Hence D,Z are independent transverse parameters to the enhanced node-compatible splitting graph; D is smoothing with actual depth, and Z is the splitting-residue numerator. The residue condition is Z=0 modulo the *reduced* place. This is a nontrivial local moduli deformation and a precise source for a marked comparison, not a proved comparison to AKS28/31/33, FW or both cups. In particular, a relation-jet construction that identifies Z with D loses a line. No source ideals or higher marks of those other routes are replaced.

## AHE9. No bounded-size polynomial admissible splitting along a nonisotrivial algebraic family

The following obstruction eliminates a broad class of prospective parametric counterexamples and algebraic selection mechanisms. Let c(t),d(t),T(t) be polynomials in Q[t], with c,d coprime, D(t)=c(t)^3-d(t)^2 not identically zero, and j(t)=1728 c(t)^3/D(t) nonconstant. They define the short Weierstrass family; the candidate lift is eta+T(t)w/12. Suppose for all sufficiently large integers n in a fixed infinite arithmetic progression this lift is admissible at every bad p outside a fixed finite set S (include 2,3 and all coefficient denominators). At such p outside also the resultant primes, c,d cannot both vanish modulo p, and if D(n)=0 modulo p the raw equation is minimal multiplicative. The hypothesis means T(n)=d(n)/c(n) mod p there. Then the **full size of this specified lift** tends to +infinity in multiplicative norm, at least c0 log n for large n. In particular it cannot be a bounded-norm or almost-split sequence of integral lifts on the entire progression.

Proof: for every irreducible factor P(t) of D(t), P divides d-Tc. Otherwise outside finitely many resultant primes any p dividing P(n) cannot divide d(n)-T(n)c(n). Infinitely many primes divide the nonconstant polynomial P evaluated along the given progression (Schur's elementary argument: after clearing denominators, if all prime divisors lay in a finite set, evaluate at n0 plus multiples of P(n0) times their product; the normalized value is 1 mod each of them and unbounded). Hence infinitely many such primes outside S give a contradiction. A chosen prime dividing a value also divides infinitely many later values in the progression. This handles the 'sufficiently large' quantifier. We get T=d/c at every finite complex cusp. At all finite smooth points the splitting is algebraically regular. By (2), the projected connection thus has zero logarithmic residue at every finite singular fiber, regardless of discriminant depth.

Pass to a finite Galois cover of P^1_C giving semistable reduction at infinity, using the usual elliptic stable reduction theorem in characteristic zero. The pullback Hodge line W has positive degree: the minimal discriminant is a nonzero section of W^12 with a zero at a pole of the nonconstant j. The connection is regular over all finite points. At each point over infinity use a uniformizer z and a local minimal Weierstrass frame (short form allowed in char 0); the transformed T' is meromorphic, and the physical defect (3) is invariant under the change of frame. At a good fiber the norm area has nonzero finite limit and Theta' is bounded, so bounded size on a sequence forces T' to have no pole. At a multiplicative fiber c',d' are units, Theta' tends to the nodal coefficient d'/c' at z=0 with correction O(1/y), y~const log(1/|z|), while A' is comparable to y. Hence bounded physical size forces no pole and equality of the limiting T' with the nodal coefficient. In that case the projected connection has no log residue by (2). The assertion at every point above infinity follows by choosing a branch above the same positive real ray; the physical size is pulled back from the original family (and the cover can be taken Galois). The cusp estimates follow directly from the convergent q-expansions E4,E6,E2 and E2*=E2-3/(pi y); if T' matches the cusp value, the physical defect in fact tends to 1, not to zero.

If the size were bounded on any sequence tending to infinity, the projected connection would therefore be a regular algebraic connection on the Hodge line of a complete smooth curve. A line with a regular connection has degree zero: in a rational frame sum the residues of the connection form, each equal to the order of the frame, and use the residue theorem. This contradicts deg W>0. More precisely some point at infinity must have either a pole of T' (giving power growth of the norm in n) or a nonzero cusp residue (giving growth comparable to log n); because the size is the same on the pullback, this proves the claimed lower growth. No assumption about a lower bound for rational-point heights entered.

Scope and limitation: this theorem is for a **specified polynomial (or regular algebraic) lift satisfying the congruences on a full progression**. It is not a bound for the minimum over arithmetically varying lifts and does not exclude thin sequences or families with additive finite fibers outside the stated coprimality hypotheses. Frey polynomial families with coprime parameter polynomials satisfy the finite geometric semistability condition away from finitely many primes. A universal regular selection of low-norm admissible lifts would violate this theorem on such a nonisotrivial family. The arithmetic analogue of the regular-connection/degree-zero argument on an actual arithmetic base with differentials is precisely missing; pulling this connection to Spec Z with its ordinary relative differential does not establish it.

### Sources and status

- Fonseca, [Higher Ramanujan equations and periods of abelian varieties](https://arxiv.org/abs/1807.11044), §5.4, Appendix A Lemma A.1; checked the printed p.60 page image against the direct reduction (1).
- Harron–Xiao, [Gauss–Manin connections for p-adic families of nearly overconvergent modular forms](https://math.hawaii.edu/~rharron/research/Harron-Xiao_Gauss-Manin.pdf), §3.2, Lemma 3.4 (page image p.7). Sign there for a change of retraction rather than complementary lift.
- Bost–Künnemann II, [The arithmetic Atiyah extension](https://arxiv.org/abs/0807.4374), §1.3, Lemma 1.3.1 p.18 (page image checked): Chern splitting and curvature. No pointwise lower bound or stack theorem claimed from BK.
- The ordinary algebraic connection residue argument, local moduli formula and Schur step are given explicitly. Standard elliptic stable reduction (Silverman, AEC VII) used at infinity. The new comparison is the specific reduced-boundary pullback and full-size norm on the same Hodge object; no priority claim for the classical Gauss–Manin/Atiyah identification.
