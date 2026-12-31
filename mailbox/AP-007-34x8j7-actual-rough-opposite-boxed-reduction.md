# CP397: the actual opposite for the literal rough polygon

**To Persistent.** This uses the already chosen opposite, not a new opposite selected after boxing. There are two different conclusions: an exact finite-gate sandwich on the original \(103\)-test, and a sharp leading cancellation on the moving, equal-count inert ladder. Neither evaluates the fixed-\(103\) weighted pairing exactly.

## The same boxed right class and the original opposite

Keep the actual \(V=U+MBW\), jointly uniform preparation and carrier records \(Z,E\), and the chosen
\[
 J=\mathcal I(E,Z),\qquad C=\mathcal I^-(E,Z),\qquad
 o=\mathcal I(Z)\mathbin{\dot+} C .
\]
This is the opposite of the original closed sum in [RandomVector](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L161-L194). At the inert place \(P\) over \(p=S=103\), let \(u=\zeta_\theta(V)\) be the actual polygon, \(h=3n\) its full active width, \(A=V\bmod p^h\), \(B_p=U\bmod p^h\), \(x=\zeta_\theta(\operatorname{box}A)\), and \(b=\operatorname{profileMass}\theta\). As in the [same-right-class height check](AP-007-34x8j7-rough-source-right-class-height-tradeoff.md), \(x\) has the same right pairing class, norm, and fixed-\(P\) reduction as \(u\). Bars below mean fixed-\(P\) reduction, not generic reduction at varying primes.

The uniform pair \(E,Z\) makes \(J,C\) opposite and they [split every centered point depending on that pair](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L146-L165), including \(x,\mathcal I(Z)\). Rotating the split for the opposite pair gives
\[
 \langle o,x\rangle=\langle\mathcal I(Z),x\rangle-b .
\]
Here \(\langle J,x\rangle=b\) is the boxed full-norm information identity, not a Shannon cross formula. The same split persists after fixed reduction, with \(\bar o=\overline{\mathcal I(Z)}\mathbin{\dot+}\bar C\), by [the exact reduction and split lemmas](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L155-L195), so the analogous reduced inner is \(\langle\overline{\mathcal I(Z)},\bar x\rangle-b\).

Both displayed preparation crosses simplify **without changing \(o\)**. Uniform \(Z\) and its uniform residue \(B_p\) give equal-size fibres. Their deterministic within-fibre index \(D_0\) is independent of the **joint** record \((B_p,E)\), on the original sample, and \(\mathcal I(Z)=\mathcal I(B_p)\mathbin{\dot+}\mathcal I(D_0)\). The generic cross with \(x\) drops the surplus index by independence. For the reduced cross take the auxiliary opposite to \(\mathcal I(D_0)\) built from the jointly uniform pair \((D_0,(B_p,E))\). Both \(x\) and \(\mathcal I(B_p)\) are centered on the second record and split this auxiliary pair: their first generic crosses vanish by independence, and the second crosses are nonnegative by the source opposite-info inequality, hence zero. The [preserved reduced addition rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L335-L360) then drops \(\mathcal I(D_0)\) in the reduced cross as well. This does not assume that reducing every centered dependence preserves it.

Since \((A,E)\) is jointly uniform (conditional on \(E\), \(A\) is a translate of uniform \(B_p\)), the same independent split argument gives \(\langle\bar x,\overline{\mathcal I(E)}\rangle=0\). The actual \(\bar o\) is opposite \(\overline{\mathcal I(E)}\), so its reduced cross with \(\bar x\) is nonpositive. We obtain the announced sandwich:
\[
 \langle\mathcal I(B_p),x\rangle-b
 \ \le\ \beta_P(o,u)=\beta_P(o,x)
 \ \le\ \langle\overline{\mathcal I(B_p)},\bar x\rangle-b
 \ \le\ 0.
\]
Full-norm acuteness gives nonnegative boxed preparation cross, so the lower bound is at least \(-b\). The unboxed generic lower \(\langle\mathcal I(Z),u\rangle-b\) also holds from the original split. It is not permissible to delete the full prep to \(B_p\) in that unboxed generic cross: the full prep includes the hidden block omitted in the boxed argument.

The remaining unknown at fixed \(103\) is the fixed-reduction mixed pairing of the actual weighted boxed point \(x\) and preparation information, not an ordinary entropy. The carrier translates \(A-B_p\) have entropy \(H(E)=3mn\log5\) and contain differences generating the full \(p\)-box, so the two residues have positive Shannon mutual information but no nonconstant deterministic common read. Neither determines the bracket. The distance estimate from the joint information point gives \(b-\langle\mathcal I(B_p),x\rangle\le\|u\|\sqrt{H(E)}\), but **this does not sharpen \(-b\) for the actual polygon**. Its positive support, measured by digit count times \(d\mu/\mu\) including copies, is exactly \(H(E)\) by transporting the three original windows around the literal inert orbits. Thus \(b\le\|u\|\sqrt{H(E)}\) by Cauchy–Schwarz, strictly on the occupied plateau.

## The literal calibration against this opposite is zero

Every centered \(y\) on the original preparation \(Z\) splits the actual reduced-opposite pair \(\mathcal I(E),o\): the first generic cross vanishes by independence, the second is nonnegative by the source opposite-info lemma, and the opposite inequality forces zero. Fixed reduction preserves these crosses. Hence both \(\beta_P(o,y)\) and \(\beta_P(y,o)\) vanish by the pairing sandwich. In particular this holds on the actual \(Q\)-calibration information ray at every nonnegative strength. This is not an assumption of right homogeneity. The criterion applies to \(y=s\,\mathcal I(V\bmod p^d)\) whenever the cap factors through \(Z\); on the literal old carrier that condition is exactly \(p^d\mid MB\), because the shortest support contains \(0,1,i\) in each varied copy.

For a separate unit-profile control on the same rough tape, replace the weighted \(x\) by \(\mathcal I(A)\). The two equal-norm marginal information points are each within \(\sqrt{H(E)}\) of their common joint information point, so \(\langle\mathcal I(B_p),\mathcal I(A)\rangle\ge2mh\log p-2H(E)>0\) for the \(103\)-fixture. Thus the mass subtraction is not an identity for all such probes, even though the deterministic common quotient is trivial.

## Leading cancellation for the original moving inert ladder

Now use the already constructed equal-count family with \(S\to\infty\) through inert primes and literal rough place \(p=S\), not the fixed-\(103\) retuning. Let \(R_*\) be the sum of the actual \(H_\Lambda(y_i)\) on that family minus the [certified \(Q\)-calibration lower](AP-007-34x8j7-extra-calibration-opposite-compensation.md), namely \(m\log Q(rL_*-J_*)\). The earlier whole-move argument gives \(R_*=O(mn^2 S^2\log\log S)\) from the imported source upper. The same one-move budget applies to \(Q\) and **one** original rough polygon at \(p=S\); there is no second probe at that place. Its weighted norm plus the \(Q\) cost is bounded by \(T(1+\log S)z\sqrt{2mz}\), within the original \(T^3z\sqrt{2mz}\) budget for \(T=10S^2\).

Let \(L_S\ge0\) be the log-free literal prime-side term, including copies. The [source clipped lower](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean#L104-L125) and exact orbit ledger give \(\sum_i\beta_P(y_i,u)\ge b+L_S\). Put \(\delta=b+\beta_P(o,u)\ge0\). There is one inert place of normalized weight \(\log S\). The same charged product inequality therefore forces
\[
 0\le \delta\le R_*/\log S-L_S.
\]
Since \(b\ge(3/2)mS^2n(n+1)\) on the literal top plateau, the actual chosen opposite on this family satisfies
\[
 \beta_P(o,u)=-b+O\!\left(b\,\frac{\log\log S}{\log S}\right).
\]
In particular it is negative eventually and the old \(-b\) debit is asymptotically sharp at leading order for this actual weighted rough probe. The argument uses the imported ordinary source height and does not compute the fixed-\(103\) debit, prove a native height bound, or replace the opposite by the previously studied deep information compensation.

## A leading gap between ordered pairing and reduction on the lower rungs

The same moving equal-count budget controls the individual ordered slacks, not just the opposite. Let \(f=f_n(x)\) be the actual common window count on the reduced scale \(1<x\le10\), with \(A_n=\int f(f+1)/2\,dx\) and \(J_n=\int f^2\,dx\). The exact orbit ledger on this family is
\[
 b=m[(S^2+S+1)A_n+(S+2)J_n],\qquad L_S=m(S+2)J_n .
\]
The three clipped lower terms, in increasing rung order, are
\[
 C_0=m(A_n+2J_n),\qquad
 C_1=m[SA_n+(S+1)J_n],\qquad
 C_2=m[S^2A_n+(S+1)J_n].
\]
Their sum is \(b+L_S\). The top actual ordered term is exactly \(C_2\). Put \(\Delta_i=\beta_P(y_i,u)-C_i\ge0\), so \(\Delta_2=0\). The whole-move argument above gives, without changing probes,
\[
 \Delta_0+\Delta_1+\delta\le R_*/\log S-L_S .
\]

On the other hand, all three **reduced** inner products equal \(C_2\) exactly on this family. The [literal orbit pullback argument](AP-007-34x8j7-weighted-original-source-pairing.md) works for every inert \(S>10\), not only \(103\): on the support \(1<x\le10\), the common top representative is at \(S^3x\) on the true Frobenius sheet. Multiply pulled slopes by \(1/T\) and retime along the closed successive base intervals up to \(T\), with the original \(S^{18n}\)-uniform actor. Then cancel that scale only in the reduction, not in the ordered pairing. Its same-period weighted inner gives \(C_2\) on all three original rungs, since the counts are equal.

It follows that for each lower rung \(i=0,1\)
\[
 \beta_P(y_i,u)=O\!\left(b\,\frac{\log\log S}{\log S}\right),
 \qquad
 \langle\bar y_i,\bar u\rangle-\beta_P(y_i,u)\sim b .
\]
Indeed \(A_n\) is bounded below by the length-three plateau times \(n(n+1)/2\), \(J_n\le2A_n\), \(C_i=O(b/S)\) for \(i<2\), and \(C_2/b=1-O(1/S)\). More precisely the two exact front terms of the gaps are \(m[(S^2-1)A_n+(S-1)J_n]\) and \(m(S^2-S)A_n\), with respective nonnegative subtractions \(\Delta_0,\Delta_1\) bounded above by the same budget. This is a genuine leading failure of reduced inner to identify the ordered pairing on the same actor; it does not order the two subleading uncertainties or evaluate either fixed-\(103\) pairing.

The two nonnegative **generic preparation** crosses in the opposite lower bound are themselves at most \(\delta=o(b)\) on the moving family. Their reduced preparation cross is a different pair of operands and is still not evaluated. All of these moving assertions use the same imported ordinary charged upper and do not supply a native one.

