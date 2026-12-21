# A spare K packet repairs the typed OR3 return at primitive rank sixteen

**Result (outstanding, scoped).** The actual \((23)\) mismatch on the marked OR3 kernel goes from \(194\) to \(0\) while the return keeps integral alternating form \(J^8\oplus0_{165}\). Both stable axes of K0 and K2 now annihilate all six typed OR3 kernels. The repair retunes other marked rows and uses a genuine spare K packet, so it leaves the fixed-row class of the [earlier parity obstruction](sixteen-letter-spare-K-rank16-return-parity.md). It is not a full alphabet isometry, a full marked equality, or a stock closure theorem.

## Actual strict arrows

Use the [four-copy K form](sixteen-letter-max11-k-prime-seven-four-copy-repair.md) and the [pinned parity replay](sixteen-letter-spare-K-rank16-return-parity.md). Start from its uncorrected \(\mathrm{stableForm}\): **replace**, rather than append to, the old A/B cross-arrow repair. Keep the two old wedges and all the installed earlier J blocks. On the four K pairs with axes \(e_{83},e_{67}\), in that order, use the coefficients
\[
  w=(89508,-4843,0,0,109966,-33429,489378,-72738).
\]
Use the even-indexed \(w\)'s for direct \(BA\) arrows to receiver zero. On the second pair use \(BB\) arrows to all six receivers with coefficients \((-2,-1,1,4,2,1)\). These latter arrows change only the \(e_{67}\) read, by twice the coefficient times \(f_3\) at each receiver.

Use the previously unused physical K transform \([8,2,1,4]\), representative \([8,11,4,2]\), with the fixed lawful skew block and its own \(BA\) arrow to receiver zero. From the first, third and fourth K pairs add the odd-indexed \(w\)'s times the following strict K+ to K− block into the spare packet:
\[
 T=z\otimes d+(e_{67}+e_{79})\otimes r
       +e_{67}\otimes u+e_{79}\otimes(u-d),
\]
\[
\begin{aligned}
 z&=e_{64}+e_{66}+e_{80}+e_{82}-e_{27}-e_{88}-e_{90},\\
 d&=e_{50}+e_{51}-e_{52}+e_{58}+e_{59}-e_{60},\\
 r&=-e_7+e_{18}+e_{74}+e_{88},\qquad u=e_{50}+e_{51}.
\end{aligned}
\]
Include every true negative transpose. The exact strict blocks kill the original second image at the source and land in the original second image at the target. Thus cross-products between these strict updates vanish, including their products with the previously installed strict supported blocks. The actual carry calculations check both signs.

The \(T\) read at \(e_{83}\) vanishes. At \(e_{67}\) it has the explicit spare inverse section with positive part \(-e_{83}\) and negative part \(T[e_{67}]-(-e_{83})S\) in the literal signed \(P_3^-\), where \(S\) is the spare skew block. Pairing this section against the spare \(BA\) arrow reproduces the precise old \(e_{83}\) covector \(\alpha\) on the other axis, where \(\alpha_{6}=-2,\alpha_{11}=-4,\alpha_{14}=2\) and its other coordinates are zero in the fixed \(D\) basis. The reverse pairing has the opposite sign, and same-side pairings vanish. This supplies the effective mediator terms without assuming a global new comparison inverse.

## Integral certificate and controls

For stable row indices \(171,172,175,176\) and every one of the six receivers, the repaired \(D\)-read is exactly its \(D_4\) coefficient times \(f_3\). The selected original \((23)\) coordinate at row \(175\), column \(81\), is now zero. This is a kernel restriction, not equality on the entire marked receiver; the \(f_3\)-visible coefficients can change. The old dyadic testers still vanish on these added blocks.

The alternating elimination gives eight unit pairs and exact zero residual. Independently the principal 16-Pfaffians on sorted index lists
\[
\begin{gathered}
 (8,28,34,53,58,59,79,95,111,127,143,159,172,174,175,176),\\
 (8,28,34,53,58,79,81,95,111,127,143,159,171,172,173,174)
\end{gathered}
\]
are \(33901\) and \(352688872640\), with gcd one. This certifies primitivity at every prime once rank sixteen is known. Removing the \(f_3\)-only retuning gives \(J^8\oplus689416J\); removing the spare mediation instead gives \(J^8\oplus28J\), with the remaining zero blocks understood. Both simplifications raise the rank to eighteen.

There are 24 newly distinct K chart IDs per sign, disjoint from the 792 existing IDs in this census. The raw correction peak is \(978756\). No small-metric claim is made. The [exact replay](sixteen-letter-spare-K-primitive-return-repair.js) checks the source pins, 153,792 carry products, the primitive and hostile forms, the old probes, and the two coprime Pfaffians. Its arguments are the [pinned parity wrapper](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aba34b38f812c3db2a37255191b9d41e7bb45ed1/research/intrinsic-comparison/sixteen-letter-spare-K-rank16-return-parity.js), the [original four-copy checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.js), and the original inputs directory, in that order.
