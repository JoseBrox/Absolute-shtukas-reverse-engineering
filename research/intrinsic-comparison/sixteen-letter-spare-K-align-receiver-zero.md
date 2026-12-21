# Align both marked reads at receiver zero without increasing return rank

**Result (outstanding, scoped).** The already-paid spare K packet can be retuned so that K0 and K2 agree on the two visible \(D_4\) readings at OR3 receiver zero, both reading \((23715,2345)\). All sixteen return directions remain primitive, both axes annihilate all six typed OR3 kernels, and the old wedges and dyadic probes survive. This is not equality of the five other visible reads or a complete \((23)\) isometry.

## The fixed internal skew cannot close the odd gap

For the [previous primitive repair](sixteen-letter-spare-K-primitive-return-repair.md), the \(e_{83}\) readings at receiver zero differ by \(41649\), an odd integer. Lawful direct marked changes have even \(D_4\) coefficient by the [raw parity calculation](sixteen-letter-spare-K-rank16-return-parity.md). An integral mediation through the fixed spare internal skew \(S\) also gives an even result. This last assertion permits all literal \(P_3^+\) inverse section directions, not just the two stable axes, and does not impose dyadic, rank or fixed-other-row constraints on the mediated blocks.

To check the assertion let \(P\) be the actual 32-row \(P_3^+\) table and \(M_0=PSP^t\) the induced section matrix. Append to each bare carry system the 32 equations saying that the actual input or output reading is the image of its proposed section under \(M_0\). Reducing and eliminating the raw block variables over \(\mathbf F_2\) gives the spaces of possibly liftable section coordinates of dimensions 26 for each K input axis and 20 for the outgoing OR3 \(D_4\) read. Their full pairing via \(M_0\) is zero over \(\mathbf F_2\). The replay works with the relaxed binary systems: every integral admissible lift reduces to them, so an integral saturation converse is not required for this obstruction. A raw odd reading alone is not enough; both literal sections must be present.

## Change the skew, keep the actual inverse sections

Use the zero-based integral mode bases of the pinned checkers, with the old strict and carried-mark rows unchanged. Write \(K_j\) for the \(K\to K\) modes in the 1,808-variable, 1,504-row system, and \(L_j\) for the \(K\to\mathrm{OR3}\) modes in the 1,290-variable system with the extra exact dyadic rows (1,586 rows in total). Set
\[
\begin{aligned}
 R&=K_{49}-K_{50},\qquad S'=S+R-R^t,\\
 T'&=-2K_{371}+2K_{389}-K_{396},\\
 L'&=L_{74}-L_{104}+L_{299}+L_{315}-L_{319}.
\end{aligned}
\]
The three old inverse section rows numbered \(8,13,29\) are unchanged modulo literal \(P_3^-\). The new \(PS'P^t\) has twelve unit Smith factors and differs from \(M_0\) modulo two. For the new incoming \(e_{83}\) row the actual positive inverse section is \(P_{14}-P_{26}+P_{28}\). For the outgoing \(f_3\) functional take the signed section from \(P_5-P_{20}+P_{22}-P_{28}\); its dual coordinate is \(-e_{26}-e_{30}+e_{31}\). The paired section reads a unit. The residuals solve the literal opposite image equations and the tested old cross-pairings remain zero. These are actual sections, not a reconstruction from a residue or an equal-rank surrogate.

Let \(n=(1,4,-3,3,-7,-3)\) across the six receivers. Add \(41649T'\) from K2 to the spare, add \(-n_jL'\) from the spare to receiver \(j\), and add \(3573n_jBB\) directly from K2 to receiver \(j\), with true negative mates. This changes the two K2 visible reads by \(41649n_j\) and \(7146n_j\), respectively. In particular at receiver zero the old \((-17934,-4801)\) becomes \((23715,2345)\). Every added OR3 read is a multiple of \(f_3\). Other visible readings are intentionally retuned, not aligned.

The compensation satisfies
\[
  n\cdot(-91623,26088,68966,-24863,37392,-176834)=0 ,
\]
preserving the old relation used in the primitive-return construction. The exact alternating form is \(J^8\oplus0_{165}\). The two earlier principal 16-Pfaffian tests now give \(12908178661\) and \(352688872640\), coprime. If the same corrections are installed only at receiver zero, the two readings are aligned but the extra factor \(3848166J\) raises rank to eighteen. This separates literal receiver alignment from primitive return.

All new arrows remain strict for the very same natural second projectors on the same charts. The old wedges and the installed old-to-old and J blocks are untouched. No new stock is charged. The [exact replay](sixteen-letter-spare-K-align-receiver-zero.js) checks the source pins, the fixed-skew binary obstruction, both actual integral sections, 160,704 new carry products, two Pfaffians and both alternating profiles. Pass the [pinned primitive-return checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bc76ce6580b9b49522a1d9519c4d458edbcdf2eb/research/intrinsic-comparison/sixteen-letter-spare-K-primitive-return-repair.js) first, followed by its unchanged inputs.
