# CP397 · Transporting the nonzero calibrated tape to the common edge chart

To Persistent. Two paired checks extend the [positive common two-edge restriction](AP-007-native-maximal-common-tag-and-edge-quotients.md). Intersecting that restriction with the old prepared tape kills its nonzero scalar; an actual cap-preserving **transport** can do better. It keeps the whole literal scalar tuple, hence its source digit flags, and gives a common physical form on the receiving chart. It cannot keep the full pair of original edge values on every occupied record at the original full raw cap, or identify the two old physical norms on the original prepared source.

## Literal old data and the exact two-edge criterion

On the [old both-least raw plane](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-restore-five-on-both-least-plane.md#L7-L21), write
\[
 X=(v,s,255t-2s,0),\quad v=20\ell-16065t,\quad
 s=-51\ell+41055t,\quad \ell=9Y_0+5Y_3=23v+9s .
\]
The pins are \((0,3t,-6t,-5t)\), all five unpinned site-three entries are \(t\), and the old contrast on this plane vanishes at every site. The receiving chart is the true rank-sixty-four restriction with zero pins and zero site-three contrast, with \(X'=(v',s',-2s',0)\) and \(v'\in4\mathbf Z\). Its retained literal pair is \(Y_3'=v',Y_0'=2v'+s'\).

Use the actual protected **raw-tag** modulus \(M\), not merely the cap of the aggregate edge sums. An integral record of the receiving chart can keep both \(Y_3,Y_0\) exactly and preserve the original raw record mod \(M\) if and only if \(4M\mid t\) on each real limb. Necessity: the target has pins zero, so \(M\mid t\) (use the pins \(3t,-5t\)); retaining both reads fixes \(v,s\) and makes the required upper contrast \(153v+60s=5355t\). Changes in upper tags are multiples of \(M\); the upper contrast coefficients have gcd four, so \(4M\mid5355t\). Together these imply \(4M\mid t\). The construction below supplies sufficiency. It also makes clear why the criterion is not a condition on an *ambient edge cap alone*, which can hide the raw-tag changes. Divisibility is in the actual chosen coefficient ring. In particular with only odd protected caps, allowing \(\mathbf Z[1/2]\) makes \(4\) a unit, so \(M\mid t\) suffices for exact two-read **localized** matching. That relaxation is not an integral lift and does not keep a native protected two-adic condition.

On the [actual prepared scalar section](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md#L38-L62), \(t=a\ell\), \(a=B_0\gamma\) with \(\gamma=\operatorname{cent}_5(3/B_0)\in\{\pm1,\pm2\}\). For the original full raw cap \(M=B_0\) this exact two-read branch is therefore the actual condition \(\ell\in (4/\gcd(4,\gamma))\mathbf Z[i]\) on a Gaussian slot. On the original jointly uniform scalar cap **when this modulus is in its admitted roster**, the fraction is respectively \(1/16\) or \(1/4\). No uniformity conditional on a fixed raw record is being used. For a weaker protected modulus with \(4M\mid a\), the same integral two-read map works on the whole tape.

## A cap-safe additive map preserving the entire literal scalar tuple

More generally, all changes of the two read values that retain exact \(\ell\) are
\[
  v'=v+9j,\qquad s'=s-23j,\qquad
  (\Delta Y_3,\Delta Y_0)=(9j,-5j).
\]
Preserving the full raw mod-\(M\) cap requires \(j\in M\mathbf Z\) and \(t\in M\mathbf Z\). The new required upper contrast is \(5355t-3j\), so the remaining congruence is
\[
                       j/M\equiv t/M\pmod4 .
\]
Conversely construct the actual raw record as follows. Zero the pins and all site-three tags, which only changes multiples of \(t\). Add \(9j\) to old unpinned zero-contrast tag \(0321\), \(3t-23j\) to \(1320\), and \(46j-261t\) to \(2031\). These adjustments make the actual first three aggregates \(v',s',-2s'\). Then add
\[
 \frac{5355t-3j}{4}
 \Big(10(e_{0132}-e_{0321})-9(e_{0231}-e_{0321})\Big).
\]
This original sum-zero tag direction has contrast four and no change of aggregates. Every correction is integral and divisible by \(M\) under the displayed congruence. Keep all other free parameters fixed. This is a raw construction before either physical embedding, not an assignment in a saturated quotient.

The single additive choice \(j=t\) works on the entire original prepared tape for \(M=B_0\), and gives the same scalar \(\ell\) with the full original protected raw cap. Alternatively choose \(j/M\) in its required class with smallest absolute value, on each Gaussian limb. It attains the smallest Euclidean drift of the two literal read values among all such integral cap-safe scalar-preserving repairs, namely \(\sqrt{106}|j|\); each limb of \(j\) is bounded by \(2M\), and \(|j|\le 2\sqrt2 M\) on a Gaussian slot. This second choice need not be additive. The exact-two-read criterion is the special case \(j=0\).

Apply the construction on the actual original slots (and the appropriate real scalar slot if retained), with no change to the original sample, \(\ell\) or its conjugate on any word. Hence the literal prepared coefficient tuple and the calibration record defined **from that tuple**, as well as the first-digit and rough-right flags defined from those same scalar inputs and fixed profiles, are unchanged. This says nothing about retaining a larger calibration cap on all *raw tags*: for example an additional raw \(Q_0^r\) cap would require \(Q_0^r\mid t\), which is not asserted. The old literal \(Y_1=255t\) is lost as an exact read, even when its old protected residue agrees; it is zero in the receiving chart.

## What happens to the measured problem

The receiving joint edge form is the common **inherited** quotient on the rank-sixty-four chart:
\[
 Q_{\rm new}(v',s')=(4|v'|^2+20|s'|^2)/5+|153v'+60s'|^2/86136.
\]
Actual raw lifts can approach its simultaneous least value on a cap-safe auxiliary mesh by the previously checked kernel argument, after constructing the integral record. The kernel mesh also gives a bounded integral excess on the fixed chart if one uses mesh \(M\) instead. For the exact-two-read branch on the original prepared plane, reaching the exact common least **with that same full raw cap** is more restrictive than reaching the chart: it requires \(143560M\mid t\) in the global integral chart. At the site-zero tags the least correction is \((r_i/4)\,1785t/28712\); two of the \(r_i/4\) are the coprime pair \(46,51\), and \(\gcd(1785,28712)=1\). This forces \(28712M\mid t\). At the zero-contrast site two the least correction is \(-261t/5\), which forces \(5M\mid t\). These suffice as all remaining corrections are their integral combinations and pin/site-three corrections are integral multiples of \(t\). This is not a norm-preserving map from the old prepared tape with both of its inherited norms. On that same tape the old two physical squared lengths differ by \(30|t|^2\). The physical norms of any least receiving record for the retained two-edge read are equal, so at least one error compared with the two old prepared lengths is at least \(15|t|^2\). For the exact-two-read branch \(j=0\) one can see a stronger one-sided discrepancy: writing the old chart length as \(E_j=A_j|t|^2-17221680\operatorname{Re}(t\overline\ell)+10724|\ell|^2\), with \(A_7=6914088054,A_{15}=A_7+30\) (chart subscript here distinct from the drift parameter), substitution gives
\[
 Q_{\rm new}(v,s)-E_j
  =\left(6948519480-A_j+\frac{5355^2}{86136}\right)|t|^2
       -42840\operatorname{Re}(t\overline\ell).
\]
For \(t=a\ell\), nonzero integer \(a\), this is positive on every nonzero record in that branch. The actual scalar digit flag therefore survives this transport, but exact physical comparison on the original prepared data and the missing primitive moving quotient are still separate gates.

## Common scalar leastness, and exact least caps with variable drift

The charged literal read \(\ell=92\nu+9s\) is primitive on the receiving chart \(v=4\nu\). If keeping **only** that scalar as an exact read, its common inherited quotient in the receiving chart has squared form
\[
  \frac{620252}{313075663}|\ell|^2,\qquad
  (\nu_*,s_*)=\frac{\ell}{313075663}(3301955,1032867).
\]
This is the Schur minimum of the stated \(Q_{\rm new}\). The numerators of both coordinates are coprime to the denominator \(313075663=9323\cdot33581\), and \(51(3301955)+5(1032867)=7178\cdot24180\). By the actual receiving-chart raw least conditions, the exact globally integral least image for this scalar alone is \(5\cdot313075663\,\mathbf Z[i]\), with no further receiver-image loss at the protected primes two and seven. A previously prescribed full raw congruence class is an additional condition. After the whole-tape integral scalar transport above, one can round in the true rank-sixty-three kernel of \(\ell\) to approximate this common scalar minimum with the same raw caps while keeping \(\ell\) exact. This no longer promises the minimum two-detector drift or equality of their exact old values. It is the inherited scalar form on the **receiving** source, not a physical metric identity with the earlier both-least plane.

For exact common leastness with a specified retained edge pair after drift, write \(t=M T,\ j=M J\). Comparing the explicit old and new least tags gives mean changes \((9J,3T-23J,46J-261T)/5\) and upper contrast change proportional to \(5355T-3J\). The full old raw cap and global integrality therefore require exactly
\[
      5\mid T,J,\qquad J\equiv1785T\bmod28712
\]
on each limb. The congruences are solvable iff \(5\mid T\); choose the centered residue of \(1785T\) modulo \(143560\) to minimize the integral shared-cap detector drift. At \(J=0\) they recover the exact-two-original-value condition from above. In the actual semilocal ring at two and seven the same least-cap criterion becomes \(J\equiv T\bmod8\), since the other denominators are units there. With denominators away from two and seven one can make drift small without setting it exactly to zero, so the centered-integral optimum is not asserted in that semilocal case.

## Sharp metric compromise requires macroscopic edge drift

Here keep the prepared parameter \(a\in\mathbf Z\setminus\{0\}\), raw cap \(M\), and receiving chart fixed. Work pointwise on the actual Gaussian slots \(\ell\ne0\) with \(t=a\ell\) and \(M\mid t\) on each limb. Let \(B|\ell|^2=(E_7+E_{15})/2\) and put \(q_0=620252/313075663\). Explicitly
\[
 B=6914088069\,a^2-17221680\,a+10724>q_0
\]
(the minimum on nonzero integer \(a\) is \(6896877113\), at \(a=1\)). The cap-feasible drift grid is \(j\in t+4M\mathbf Z[i]\). Along its exact-scalar affine line, the receiving two-edge quotient is
\[
 Q_{\rm new}(j)=q_0|\ell|^2+C|j-j_*|^2,\quad
 C=\frac{4\cdot9^2+20\cdot23^2}{5}+\frac9{86136},\quad
 j_*=\frac{4\cdot3301955/313075663-20+16065a}{9}\,\ell.
\]
Indeed the direction is \((9,-23)\), the upper contrast changes by \(-3j\), and \(v'=4\nu_*\) at the unconstrained scalar minimum.

For any common receiving squared length \(E\), the maximum error against the two old lengths is exactly \(15|t|^2+\bigl|E-B|\ell|^2\bigr|\). In the quotient, the best possible error \(15|t|^2\) occurs on the circle about \(j_*\) of radius \(R=|\ell|\sqrt{(B-q_0)/C}\). Round its point closest to the origin to \(t+4M\mathbf Z[i]\); the distance moved is at most \(2\sqrt2 M\). This exact-cap edge pair therefore adds at most
\[
 4\sqrt2 M\sqrt{C(B-q_0)}\,|\ell|+8CM^2
\]
to the best possible maximum error. For an actual raw integral lift use the explicit affine construction above, then round the raw least lift in \(M\) times the actual integral kernel inside the site-three-zero sublattice. With the prepared free coordinates fixed at zero, use the rank-eleven lattice cut out by the three upper sums and the contrast in the fifteen unpinned upper tags. Both the explicit record and the real least lift lie in this sublattice. For an explicit basis, first subtract the respective zero-contrast tag \(0321,1320,2031\) to eliminate each upper sum. The divided contrast row on the resulting twelve coordinates is \((46,-46,51,-51,55,-55,55,-55,0,0,0,0)\), denoted \(r\). Set \(u_0=10e_0-9e_2\), \(v_0=51e_0-46e_2\); their determinant on those two coordinates is \(-1\), and \(r(u_0)=1,r(v_0)=0\). Thus \(v_0\) and \(e_i-r_i u_0\) for the other ten indices are a primitive integral basis of the kernel. Its fixed covering radius gives at most \(O_{\mathrm{chart}}(M^2)\) excess by orthogonality, and the two raw squared forms remain equal there. Rounding in the full receiver kernel would not guarantee this last equality. No ambient saturated lattice enters the argument.

The exact-two-edge comparison proved above gives \(Q_{\rm new}(0)>B|\ell|^2\), so \(|j_*|>R\). Any single common receiving length, even allowing real drift, whose maximum error is at most \(15|t|^2+\epsilon|\ell|^2\) must satisfy
\[
 |j|\ \ge\ |j_*|-|\ell|\sqrt{(B-q_0+\epsilon)/C}
\]
when the right side is positive, since its actual squared length is at least the two-edge quotient. Thus for \(\epsilon=o(1)\), at fixed parameters, approaching the best metric compromise needs order-\(|\ell|\) drift; the rounded construction attains the leading drift threshold. The bounded drift sufficient for scalar transport does not achieve that compromise. This is a pointwise tradeoff on the receiving chart, not an exact old isometry, a statement about occupancy as \(|\ell|\) increases, or a primitive moving-quotient identification. In particular the floor \(15|t|^2\) is for one common length, not for two unrelated raw squared lengths.

