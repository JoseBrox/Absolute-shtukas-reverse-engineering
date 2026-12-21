# Removing the nuisance prime by changing the paid two-column basis

There is an integral repair on the same \(469\)-row carrier if one may change the ordered basis of the two already marked 7-columns. It keeps the original physical identity row \(r_{319}\), the original detector covectors, and the complete terminal equation lattice. It removes the nuisance factor at every prime and keeps the desired local length profiles. It can also keep the exact original finite labelled prefixes to any prescribed depth at 7. It **does not** keep the exact original paid prefix as a tower, and it does not supply the two digits lost by genuine 7-adic sharing. The distinction between changing a paid column and renaming a detector is essential.

## 1. Input and the allowed move

Use the exact original \(469\)-row chain of [CHAIN45](a-native-column-chain-for-the-Alpoge-comparison45.md) and [CUT46](first-nonconstant-native-Alpoge-column-cut46.md), as used by [the same-selector half-cut](joint-native-half-cut-gluing.md). The common input pin is [3abfddc50f857a087fd52a202e5d999175aa0c80](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3abfddc50f857a087fd52a202e5d999175aa0c80). Source blobs are `c29f65f888896e600d00ce21c681d338cd9f174b`, `8a8182cf71f11dbaa78c78e57627ed69fd5ef0e7`, and `4e9273adb0ecf1d53d01a44f63a833cf1d14cdb2`, respectively. This is the relative pole-8 chart, not the separate 456 core.

Let
\[
  x=f_{301},\qquad y=f_{302},\qquad z=f_{303},\qquad W=\alpha y+\beta z .
\]
The two actual paid columns at indices \(302,303\) are \(7y,7z\). The cut is the **same literal** \(r=r_{319}=f_{156}+f_{162}+x+7W\). The actual tail gcd is \(7\), so \(\gcd(\alpha,\beta)=1\), and \(\beta\equiv145\bmod343\) gives \(\beta\in\mathbf Z_7^\times\) and \(|\beta|>1\). Neither \(e_{132}\) nor any of its sparse frame support lies in this pair. In an independent re-execution of the released CUT46/CHAIN45/ROBUST42/ASSIGN41 chain (the only modification is a support-output hook), the full coefficient \(\alpha\) is positive with 373 digits and \(\beta\) negative with 375 digits. The extracted full \(\beta\) has exact valuation one at each prime \(2903,6269\). These two divisibilities and primalities are checked exactly without factoring the remainder. The named physical observations throughout are \(y,z\), not the changed paid columns.

Choose integers \(u,v\) with \(u\beta-v\alpha=1\). Put \(H=uy+vz\). Replace the two paid columns, in these two positions, by
\[
                                  7H,\quad 7W .                       \tag{1}
\]
Leave all other columns, read covectors, receiver tags and cut selectors alone. This is an integral \(\mathrm{SL}_2(\mathbf Z)\) change in the span of the two original columns; it does not add stock. The first changed prefix is \(303\). Before that prefix and after both changed columns have been paid at the same old clock, the actual row lattices are literally the same. In particular every original raw terminal kernel, and its values on the original detector vectors in the original coordinates, is the same at every prime, including the complete named \(7\)-adic pair. The early \(2\)-adic probes and the \(e_{132}\) cut are independent of this block. Equation (1) is **not** a preservation of the old compiled step \(7y\) or of its individual per-column receipts.

## 2. All-prime nuisance removal and its uniqueness within the paid block

In the new frame the last two entries of the literal cut are \(0,7\), because \(W\) is now the second paid direction. Thus the last tail gcd is 7 and the two tail ratios at \(301,302\) are \(7,1\), instead of \(7,|\beta|\). The same selector of rank one on the same two tags gives, per copy, the clipped departures from the unchanged old lengths:
\[
 \Delta_{301}=\tfrac12\min(h,\nu_p 7),\qquad
 \Delta_{302}=\tfrac12\big[\min(h,\nu_p(7\cdot1))-\min(h,\nu_p7)\big]=0,\qquad
 \Delta_{303}=-\tfrac12\min(h,\nu_p7).
\]
Here \(7\times1\) is the combined factor on the active axis; it is clipped once. The \(e_{132}\) half-cut is unchanged, with the half-digit at \(372\). In particular the 7-adic tagged steps at \(301,302,303\) remain \((1/2,1,1/2)\) and the other primes receive **no** contribution from \(r\). No choice of a prime dividing the old \(\beta\) was needed.

The criterion is sharp within this two-column move. For any unimodular new basis \((H,J)\), let \(H=uy+vz\), and let \(b'\) be the coefficient of \(J\) in \(W\). Up to the sign of the basis determinant,
\[
                               b'=u\beta-v\alpha .
\]
If \(b'=0\), the last tail crossing moves to \(302\) and does not give the prescribed ordered 7 profile. If \(b'\ne0\), the old calculation applies with combined factor \(7|b'|\) at \(302\). Removing all off-7 nuisance requires \(|b'|\) to be a power of 7. Preserving the 7 profile **at every depth** requires \(b'\) to be a 7-unit: a high enough depth sees its extra valuation even if depth one does not. Together these requirements are exactly \(|b'|=1\). The construction (1) realizes that condition.

## 3. Marked transport: exact finite moduli and the unavoidable disagreement

For any positive integer \(M\) coprime to \(\beta\), solve
\[
                        u\beta\equiv1\pmod{|\alpha|M},
             \qquad v=(u\beta-1)/\alpha.
\]
Here \(\alpha\ne0\) on the actual chart and \(\gcd(\alpha,\beta)=1\); thus the inverse exists. This gives \(v\equiv0\bmod M\), and \(u\) is a unit modulo \(M\). Consequently the old and new **named** \(y,z\) prefix tests at \(303\) agree through any prescribed moduli dividing \(M\), both for the actual equation (with scale 7) and for the primitive one. The other prefixes already agree without a modulus. For 7 take \(M=7^D\), so any desired finite horizon \(h\le D\) is respected with one such integer surgery. There is no single such surgery respecting every horizon of the **uncut** ordered primitive prefix: taking all \(7^D\) would force \(v=0\), so primitivity gives \(u=\pm1\), leaving \(|b'|=|\beta|>1\).

The discrepancy at each actual nuisance prime is sharper still. If \(\ell\mid\beta\), any move with \(|b'|=1\) has \(v\) a unit mod \(\ell\). The physical pair \(y=0,z=1\) then satisfies the old **uncut** prefix \(303\) modulo \(\ell\) but not the new one. Since \(\ell\ne7\), scale 7 is a unit there, so this is a failure of both actual and primitive prefix groups. The probes on all other blocks may be zero: the frame is unimodular, so these labelled coordinates are available on the real carrier. This test is explicitly uncut (clock zero), not an assertion that the same point obeys the active cut at deeper clocks. In particular this is a native witness in the uncut chart modulo either \(2903\) or \(6269\), setting all other frame coordinates to zero. If both tags are compared, copy the pair \((0,1)\) identically on them; it still obeys the old detector comparison. Therefore the prime can be removed from the ordered length profile only by changing the named prefix test already at its first residue layer. Arbitrary finitely many prefix clocks away from the nuisance primes can be preserved by the same construction. This is not a relabeling of \(z\).

## 4. Sharp comparison on the genuinely shared 7-adic cut branch

Keep the actual two-tag detector equalities on the old \(y,z\). Since the change (1) is unimodular, these equalities also hold for \(H,W\), but the named outputs are still \(y,z\). Use the same literal selector \(C=(1,\Delta-1)\) with finite \(\Delta=2^s7^d\) as in the common-half-cut test; \(0\le k\le h\) is the cut clock at ambient depth \(h\). The old and changed systems have the same shared numerical defects \((0,\epsilon,1+\epsilon,2)\), \(\epsilon=1_{k>d}\). In the changed coordinates this follows by the same exact prefix calculation, now with actual cut coefficient \(7W\) and primitive tail \(W\). The terminal named pair remains the actual diagonal \(T_h^2\), \(T_h=7^{h-1}(\mathbf Z/7^h)\), not the split four-digit pair. No nuisance factor is left on the shared tail at \(p\ne7\), since the comparison there is \(7\Delta W=0\) against \(\Delta W=0\) and 7 is a unit.

For the literal **labelled** comparison at \(303\), both raw systems impose \(7\Delta W=0\bmod7^k\). The raw paid conditions to compare are \(7y=0\bmod7^h\) and \(7H=0\bmod7^h\). For the primitive systems the old cuts are \(y=0\) and \(\Delta z=0\bmod7^k\), whereas the new cuts are \(H=0\) and \(\Delta W=0\bmod7^k\). Under \(y=0\) the old cut is equivalent to \(\Delta W=0\) because \(\beta\) is a unit. The reference is still made on the separate tags before sharing; \(\Delta\) is not saturated afterwards. The exact coordinate identity
\[
                                y=\beta H-vW
\]
then compares the two raw groups and both primitive groups on the same labelled \(y,z\) domain.

In either case we are comparing whether a multiple of \(vW\) is already zero on the fixed allowed \(W\)-image. For raw fibres the allowed \(W\)-image is \(7^{\max(0,k-d-1)}O/7^hO\), and the required vanishing is \(7vW=0\bmod7^h\). For primitive fibres it is \(7^{\max(0,k-d)}O/7^hO\) and \(vW=0\bmod7^h\). Hence the exact condition to preserve **both** labelled fibres is
\[
                           \nu_7(v)\ \ge\ h-\max(0,k-d).             \tag{2}
\]
The primitive requirement is the stronger one; if \(k>d\) it agrees with the raw requirement. If (2) fails, the actual labelled primitive probe \(y=0,\ z=7^{\max(0,k-d)}\), copied identically on the two tags, obeys the old primitive shared cut (\(\Delta z=0\bmod7^k\)) but fails \(H=0\) since \(H=vz\). Its earlier paid entries and independent \(e\) block can be zero. The unimodular frame supplies this witness without substituting a proxy labelled direction. Thus (2) is not only a sufficient clock bound.

In particular, at the simultaneous full cut clock \(k=h\) the one fixed integer choice \(\nu_7(v)\ge d\) preserves the **entire** shared \(y,z\) prefix law at every \(h\), both actual and primitive. This special comparison is possible because that cut already constrains \(W\). In an uncut or split experiment the free direction makes the conclusion false without the full \(v\equiv0\bmod7^h\) requirement for both fibres. For split tags this is seen on the primitive pair \(y=0,\ W\in\ker C\) of tag rows, where \(\ker C\) has a unit coordinate; use \(z=W/\beta\) modulo \(7^h\). This explains why full-clock equality on a shared active branch and equality of the original ordered chart at arbitrary clocks are different claims.

The two missing terminal shared digits remain missing: (1) is an invertible change in the existing block and does not create independent 7-primary stock. No metric, choice of source fraction or recovery of the original ordered compiled comparison is implied.

## Replay

Run `node marked-nuisance-prime-surgery.js` for arithmetic checks against the independently extracted exact coefficients. Giving the released CUT46, CHAIN45, ROBUST42 and ASSIGN41 scripts followed by the pinned native data directory re-extracts those values through the old checker before applying the surgery. The checker verifies the exact tail algebra, signed determinant-one moves, capped profiles, and the necessity and sufficiency of the explicit mixed-clock marked condition. The native run covers 144 shared clock cases, 12 complete terminal checks (with every labelled pair traversed at each), 55 actual primitive mixed-clock separators, and 64 split-prefix separators. The old released source replay also passed its 336 finite tail checks, including 122 genuinely clipped cases. Two residue-consistent alternate coefficients are separate hostile controls, not reconstructions of the physical row.
