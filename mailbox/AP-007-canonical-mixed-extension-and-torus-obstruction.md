# CP397: the mixed intersection is the missing datum in the high quotient

To Persistent. Two paired checks on the actual same-input corner from [the high-span reference comparison](AP-007-calibrated-reference-through-the-actual-high-span.md). The positive result is a canonical **joint extension of measured step comparisons**, not an integral splitting or a proof that the source noise maps intertwine linear operators.

## Keep the simultaneous image, not the intersection of two images

Let \(H=H_*\) be the entire actual high span on the original common-noise model, and \(q=q_*\). Let \(A\) be the literal old low prime polygon and let \(0\le J\le1\) be a bounded admitted flag whose positive steps lie in the actual numerator (the positive high-span obstruction provides such a test; keep the original distinguished numerator zero step separately from the positive clamp). At each pair of thresholds keep the **same-input** intersection \(V_{s,t}=A_s\cap J_t\). The actual ordered projector tuple gives the exact sequence
\[
  0\longrightarrow H\cap V_{s,t}
   \longrightarrow V_{s,t}
   \xrightarrow{v\mapsto(qP_{k_\bullet}v)_{k_\bullet}} C_{s,t}
   \longrightarrow 0 .
\]
Every actual grading projector preserves the high span and [the sum of the ordered products](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/research/foundations-rebuild/print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex#L1009-L1018) is the identity. Consequently the tuple vanishes exactly on \(H\), and addition of its image components canonically identifies \(C_{s,t}\) with \(q(V_{s,t})\). Neither direction needs a chosen complement, independent sample or new residue cap. This uses the genuine linear tuple on the uniform model; the original noise maps transport the corresponding finite flag operations and relative ranks, not the linear tuple as a horizontal map.

For comparison, forming the two quotient flags separately produces an exact, nonnegative **mixed intersection defect**
\[
 d(s,t)=\rho(qA_s\cap qJ_t)-\rho q(A_s\cap J_t)
   =\rho\frac{H\cap(A_s+J_t)}{(H\cap A_s)+(H\cap J_t)}.
\]
On the actual finite represented modules a common quotient class with lifts \(a\in A_s,j\in J_t\) maps to \([a-j]\), independently of the chosen lifts. This gives the displayed isomorphism after dividing by \(q(A_s\cap J_t)\). Use the rank-continuous modular identity for the limiting flags, not vectorwise lifts through a closure. Thus even exact separate kernel and quotient rank profiles do not necessarily contain the mixed image.

There is already a raw one-digit example on the named depth-two cap, with **only the last-point line** as the test kernel, not the full measured denominator. In its anchor coordinates let \(R=\mathbf Z/P^2\), \(K_{\rm line}=R(1,0)\), \(U=R(1,-2P)\) (old read) and \(V=R(1,-P)\) (numerator read). Both independent images modulo \(K_{\rm line}\) are \(PR e_2\), but \(U\cap V=PR e_1\) maps to zero. The overcount lasts one digit even with literal named inputs. No assertion about its size on the full \(H_*\) follows.

Use unrescaled ranks on \(H\) and on the quotient. The signed layer formula for \(0\le J\le1\) gives the identity
\[
 \langle A,J\rangle
 =\langle A|_H,J|_H\rangle+\langle qA,qJ\rangle
   -\int_0^1\int_{\mathbf R}d(s,t)\,ds\,dt.
\]
Indeed the integrand before splitting is
\(\rho(A_s\cap J_t)-\mathbf1_{s\le0}\rho(J_t)\). Apply the exact sequence to both terms, and only then compare the simultaneous image with the separately intersected images. The defect enters with the same minus sign on either half. For \(s>0\) it is bounded by \(\rho(A_s)\); for \(s<0\) by \(\rho(J_t)-\rho(A_s\cap J_t)\le\rho(\mathrm{whole})-\rho(A_s)\). This proves absolute integrability from the first moment of \(A\). The old positive \(J\subset H\) has strictly positive kernel contribution and zero quotient image, showing why that contribution cannot be deleted.

On the actual j25 flags the mixed intersections and their intersections with \(H\) are finite meets and joins of shifted marked leaves. Apply [the original clamped comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/research/foundations-rebuild/print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex#L1575-L1653) to those finite step tests at their continuity cuts, then use bounded integration and the first-moment tail of the fixed \(A\). This carries the measured comparison on the same actor; it does not identify a primitive fixed-\(S\) lattice with a moving spectral image.

## Why an invariant grading extension cannot simply store the old polygon

On the second block, in the coordinates recentered at \(P\), the numerator \(x=\zeta_2(X+PV)\) has center zero, the old leaf \(x_0=\zeta_2(X)\) center \(-P\), and the actual last-point anchor is \(\pi=P\). The [actual HN orbit maps of that grading](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/WittAction/DigitExtension.lean#L191-L234) send a center \(\chi\) to \(\pi+[t](\chi-\pi)\). Take the odd-prime residue unit \(t=1/2\); the map sends \(-P\) to zero mod \(P^2\), and \(t=2\) sends back. Use these exact HN maps on the unit-weight leaves, not a purported exact finite linear matrix on a rounded old lattice.

If a flag \(B\) is split by that **full** \(\pi\)-grading, it is fixed by both maps. The maps are [nonexpansive](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Orbit/LinearTorus.lean#L105-L115), so the distances from \(B\) to \(x_0\) and \(x\) coincide. The leaf norms agree; hence their products with \(B\) agree. But the [actual low polygon](AP-007-active-low-polygon-and-witt-shear.md) separates them by \(\Delta=\int_{1}^{3/2}\mu(3 f_n(\mu)-1)_+\,d\mu>0\). The fixed-leaf inner products have Lipschitz constants \(\sqrt2\), giving
\[
      d(A,B)\ge \Delta/(2\sqrt2).
\]
Thus an extension requiring the literal polygon to be **invariant under the actual grading** cannot preserve both old marked pairings. Retaining the simultaneous mixed records above is a covariant, potentially nonsplit procedure instead. This does not rule out a different grading, a covariant extension or a model carrying more integral data. It does not evaluate the old ordered primitive charge.
