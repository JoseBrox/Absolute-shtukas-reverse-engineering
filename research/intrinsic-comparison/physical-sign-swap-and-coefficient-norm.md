# The physical sign swap and the exact coefficient-norm boundary

On the original mod-4 signed projective chart, multiplying the actual \(t_X\) coordinate by \(i\) exchanges the two opposition signs. It acts nontrivially on their full common mod-2 algebra, even though its action on the closed residue field is trivial. On the first actual nonsplit cubic orbit, the coefficient norm detects the bare \(t_X\) shift but does not detect all one-sided physical sign mismatches. The ambiguity left by norm equality is exactly a norm-one constant ratio and a trace-zero first-jet ratio.

## 1. The physical sign maps on the original reduced support

Use the [CP-351 opposition-sign reads](mixed-native-carry-separated-marks-and-walsh-restrictions.md#1-sharp-rank-for-jointly-separated-local-marks) on
\[
  (A_{\rm src},B_{\rm src},C_{\rm src})=(9\cdot438^3,919^3,-271^3).
\]
Fix the original coefficient marks \(\beta=\sqrt{|B_{\rm src}|}\), \(\chi=\sqrt{|C_{\rm src}|}\), \(q=\beta\chi\), \(i\), and \(\zeta=\zeta_3\). On the \(C_{\rm src}\)-unit \(X\) chart write \(c=271^3,\ b=919^3,\ t=t_X\), so \(R=ct^2,\ t^4=b/c\), and \(q^2=bc\). Work on the actual finite-flat projective and monic real support before the raw Möbius equations. Take the original \(W_2=0\bmod4\) read, leaving its old dyadic endpoint and native labels fixed. Before separating the signs the remaining monic real equations are
\[
       Y^3=b+c-2R,\qquad Z^3=3YZ+2(\beta+\chi).
\]
Taking \(R=sq\), \(s=\pm\), gives the actual sign coefficient ring \(S_s\), with \(t_s^2=sq/c\). Its full common quotient with the other sign is \(S_0=B/(2,W_2,R-q)\), where \(B\) denotes the original native/geometry carrier. In particular \(S_0\) is not just the residue field.

On the linked mod-4 support define the **same-hand** map \(t\mapsto it\), keeping the coefficient marks, \(W_2\), \(Y\), and \(Z\) fixed. Then \(R\mapsto -R\) and \(t^4\) remains unchanged. The change to the \(Y\) equation is \(4R=0\) here; the \(Z\) equation is unchanged. On the sign rings the pullback is
\[
       j_s:S_{-s}\longrightarrow S_s,\qquad
       t_{-s}\longmapsto it_s,\quad Y_{-s}\longmapsto Y_s,\quad
       Z_{-s}\longmapsto Z_s .
\]
The inverse uses \(-i\), not the same hand. Two same-hand steps fix the sign but send \(t\) to \(-t\), and four steps are the identity. The two-step sheet change is nontrivial since \(t\) is a unit and 2 survives in the actual mod-4 sign chart. There is also a genuine opposite-hand choice on the linked support: \(t\mapsto i(R/q)t\). Since \((R/q)^2=1\) and \(R/q\) changes sign, this substitution squares to the identity. Its two sign reads use \(i\) and \(-i\) respectively. Both choices induce the same map \(t\mapsto\bar i\,t\) on \(S_0\). This is an involution, but not the identity: \(i-1\) remains nonzero modulo 2 in the monic chart over \(\mathbb Z_2[i,\zeta]\), and \(t\) remains a unit. The closed residue field alone would miss this change. Simultaneously transporting the two signs preserves their linked condition because the two maps agree on this full common ring.

These are maps of the declared mod-4 support. Keeping \(Y\) fixed would change its original characteristic-zero equation by \(4R\ne0\); no lift fixing the original characteristic-zero positive real reads, or preserving the raw Möbius equations, is claimed.

## 2. Foreign marks, receiver widths, and the internal return

Use the actual first nonsplit cubic of [CP-363](actual-cubic-orbit-sign-width-descent.md). Put \(O_0=\mathbb Z_2[\zeta]\) and \(D=O_0[\xi]/(\xi^3-\zeta)\); its closed extension is \(\mathbb F_{64}/\mathbb F_4\). Keep this same foreign orbit and its actual \(F,G\) receivers. Extend \(j_s\) by the identity on \(D\) and on the common first jet \(N\) of the [CP-366 maximal quotient](maximal-compatible-signed-quotient.md). In either width the quotient is
\[
                   Q_{s,v}=(S_s\otimes_{O_0}D)[N]/N^2 .
\]
The named \(F\) receiver sends \(N\) to its first jet \(\varepsilon\) at both widths. The \(G\) receiver sends \(N\) to \(\eta\) at width two and to \(0\) at width one. The physical map preserves these reads (with the same first-jet names), including the actual \(G\) deletion, although the induced width arrow on \(Q\) is the identity.

The internal relative return on the cubic is instead \(A_4\): it fixes the geometry, sends \(\xi\) to \(\xi^4\), and sends \(N\) to \(4N\). It commutes with the physical sign map but is not that map, its inverse, or its two-step sheet change. In particular on the mod-4 chart it kills the first jet; a test run only after this return cannot certify fidelity of the pre-return tangent observables.

## 3. Exact norm boundary on the full common ring

Put \(E=S_0\otimes_{O_0}D\), so the common residue chart is \(E[N]/N^2\). Restriction from each \(Q_{s,v}\) onto it is surjective, and the kernel is the square-zero ideal of multiples of 2. In particular units lift. The linked units are exactly the pairs of units with equal restrictions to this common ring. For a pair of independent readings, compare their restrictions by the ratio \(u=a(1+hN)\), with \(a\in E^\times,\ h\in E\) unique. If one first physically transports a sign read, make that transport before forming the ratio. This does not change the requirement that the ratio be \(1\) on the actual full common chart.

The norm here is the **coefficient** determinant norm of the finite étale cubic, not a norm along width lowering or a replacement for the source height. Its formula is
\[
   \operatorname{Nm}\bigl(a(1+hN)\bigr)
      =\operatorname{Nm}_{E/S_0}(a)\bigl(1+\operatorname{Tr}_{E/S_0}(h)N\bigr).
\]
Indeed multiplication by \(1+hN\) has matrix \(I+NM_h\), with determinant \(1+N\operatorname{tr}M_h\). The trace sends \(u+v\xi+w\xi^2\) to \(3u\), so the tangent kernel is exactly \(S_0\xi\oplus S_0\xi^2\). For completeness the constant norm in this basis is
\[
 \operatorname{Nm}_{E/S_0}(a_0+a_1\xi+a_2\xi^2)
      =a_0^3+\zeta a_1^3+\zeta^2a_2^3-3\zeta a_0a_1a_2 .
\]
Both formulas commute with coefficient base change and with the marked receiver reads on \(N\). The conjugate product equals the determinant because the three root differences are units after the finite étale coefficient extension, which splits the cubic faithfully flatly. In particular the norm respects simultaneous physical transport, which induces the same coefficient map on \(S_0\) from both sides.

Since the ratio map from independent units onto \((E[N]/N^2)^\times\) is surjective, the norm-compatible pairs modulo the genuinely linked pairs are exactly
\[
      \ker\bigl(\operatorname{Nm}:E^\times\to S_0^\times\bigr)
          \ \times\ (S_0\xi\oplus S_0\xi^2),
\]
using the additive law on the second factor. This is the complete lost test, not just a pair of examples. On the named minimal chart \(O_{\mathrm{geom}}=\mathbb Z_2[i,\zeta]\), \(S_0\) has dimension \(36=2\cdot2\cdot3\cdot3\) over \(\mathbb F_4\): the first factor is the nonreduced \(i\)-lane and the others are the \(t,Y,Z\) monic bases. Its maximal ideal has residue \(\mathbb F_4\); after adjoining \(\xi\) the dimension over \(\mathbb F_4\) is 108 and the residue field is \(\mathbb F_{64}\). Indeed \(i-1\) and \(t-1\) are square-zero in the common chart, \(Y^3=0\), and \(Z^3=YZ\) makes \(Z\) nilpotent. The norm on units is onto: the finite field norm is onto, and every base principal unit is the cube of a base principal unit since that unit group is a finite 2-group. Therefore the constant kernel has order \(21\cdot4^{70}\), the tangent kernel order \(4^{72}\), and the combined norm-compatible ratio group order \(21\cdot4^{142}\) on this chart. The numerical count refers to the specified minimal monic coefficient chart, not arbitrary enlargements. The constant factor can also be described constructively as \(E^\times/S_0^\times\), via \(v\mapsto\tau(v)/v\) for the cubic deck action \(\tau(\xi)=\zeta\xi\). A norm-one residue is of this form in \(\mathbb F_{64}^\times\), since the ratio map there is cubing and has image of order 21. Lift and divide by such a ratio to leave a principal unit \(u\) of norm one. The unit \(w=\tau(u)\tau^2(u)^2\) satisfies \(\tau(w)/w=u^3\). Taking its unique cube root in the finite 2-group of principal units gives the required ratio for \(u\). The fixed units are precisely \(S_0^\times\), since \(\zeta-1\) and \(\zeta^2-1\) are units.

## 4. Physical controls that the norm sees and misses

The bare physical change in \(t\) is multiplication by \(i\). Its coefficient norm is \(i^3=i\ne1\) in \(S_0\), since \(i^2=1\) there. Thus the norm does see this particular physical change.

For a sharper control, start with the genuinely linked pair \((1+t_+\xi N,1+t_-\xi N)\). After transporting only the negative read by \(j_+\), their full common ratio is \(1+(1-i)t\xi N\ne1\), but both norms are 1 by the trace formula. This uses the actual physical substitution rather than a free independent tangent. It is a pre-return control: \(A_4\) kills \(N\) modulo 4.

There is also a control that survives the internal return. Start with \((1+t_+Y_+^2\xi,1+t_-Y_-^2\xi)\), again genuinely linked. On the monic mod-4 sign chart \(Y_s^3=0\) (the actual constants \(b,c\) are 3 modulo 4 and \(q\) is odd). Since \(Y_s^2\) is square-zero, these units and their one-sided transports all have norm 1 by the same determinant linearization in the square-zero scalar \(Y_s^2\). In the common chart the one-sided physical ratio is \(1+(1-i)tY^2\xi\ne1\): \(i-1\ne0\) and the monic \(Y^2\) coefficient is independent, while \(t,\xi\) are units. Acting by \(A_4\) replaces \(\xi\) by \(\xi^4\) without killing this constant witness. These mismatches compare one transported reading with the other original reading; they do not contradict preservation of the linked module under simultaneous physical transport.

**Reproduction.** Run [the exact checker](../../computations/check_physical_sign_swap_and_coefficient_norm.py) with Python 3. It builds the actual monic mod-4 charts and their full common ring, tests both switch maps and the two receiver widths, checks the physical norm controls and the internal return, and counts the finite residue field norm. The proof uses the named coefficient cubic only. It does not reinterpret the source vector norm or a width restriction as this determinant norm.
