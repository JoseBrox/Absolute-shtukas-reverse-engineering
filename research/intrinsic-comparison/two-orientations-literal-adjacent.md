# Two adjacent physical edges with both split orientations

This changes the singleton carrier of the literal shared-coordinate star (CP-242). It gives a primitive, finite common rank chart on \(xy,xz\), for **both** choices of split coordinate of each edge and both biases, the four singletons of each edge, all their independent coordinate-bit carries and all fifteen bit joints. The original four physical bit cuts remain literal on every line. There are 79 marks. Separately, two vertex-disjoint edges admit the corresponding list by an independent tensor product. These are not a joint three-edge chart, an arbitrary alphabet descent, or a proof of general comparison/price closure. The new chart also identifies a stricter native root-grade condition than equal site slopes.

## Exact scalar parameters

Use the covariance normalization by \(\log 2\), and put
\[
 p=1-\tfrac38\log_2 3,\qquad \Delta=p(5p-2),\qquad
 s=132/10^4,\ u=47/10^4,\ v=312/10^4.
\]
Here \(p\) is an entropy parameter, not a prime. Use positive amplitudes \(a,b,c\), write \(q=sa+ub\), and set
\[
\begin{split}
 W&=6(sa^2+ub^2+vc^2)-16q^2-16v^2c^2,\qquad G=6sa^2-16q^2,\\
 A&=2p+3a-8q,\qquad B=2p+3b-8q,\qquad C=2p+(3-8v)c,\\
 P&=sA^2,\qquad X=P+uB^2,\qquad Y=vC^2 .
\end{split}
\]
Choose the solution in the closed sup-norm box of radius \(10^{-6}\) about the rational center \((.28483553,.10572591,.12067819)\) to
\[
              X=Y=2\Delta+2W,\qquad P/2=\Delta+G.
\]
Existence is exact, not numerical evidence. Let \(F=(X-2\Delta-2W,Y-2\Delta-2W,P/2-\Delta-G)\), take \(D\) to be the inverse of the rational Jacobian at the rational center and rational midpoint of the proved entropy interval, and apply \(z\mapsto z-DF(z)\). The companion checker bounds its sup-norm derivative by \(1/100\) on the full box for actual \(p\), and movement of the center by \(10^{-7}\). Thus it is a strict contraction of the box into itself. The checker uses the rational atanh-series remainder for both logarithms, exact inverses, and rational interval arithmetic on polynomial expressions. It also proves \(0<A,B,C<8p\) and \(f^2=2p-4p^2-W>0\).

## Literal row ledger and actual rank flags

Use 20,000 base rows, with 1,250 on each physical state \((x,y,z,w)\in\{\pm1\}^4\). The four scores \(B_x,B_y,B_z,B_w\) are literally the indicated coordinate signs on each row. For \(i=f,g\), denote the edge \(xy\) or \(xz\) by \(i=(x,\xi_i)\). There are four scalar residual axes \((D_{fx},D_{fy},D_{gx},D_{gz})\). Reserve disjoint triads with two target rows \(i_-,i_+\) and one source row \(j\), each of the three kinds of row having the mass specified below before the auxiliary fills. The displayed vector is the residual vector on \(i_+\); negate it on \(i_-\) and use zero on the source.

| Triad family | Mass | Target state | Source state | \(D\) on positive target |
| --- | --- | --- | --- | --- |
| shared \(x\) | \(s\) | \(++++\) | \(-+++\) | \((2,0,-2,0)\) |
| private \(f,x\) | \(u\) | \(++++\) | \(-+++\) | \((2,0,0,0)\) |
| private \(g,x\) | \(u\) | \(++++\) | \(-+++\) | \((0,0,2,0)\) |
| private \(f,y\) | \(v\) | \(++-+\) | \(+--+\) | \((0,2,0,0)\) |
| private \(g,z\) | \(v\) | \(+-++\) | \(+--+\) | \((0,0,0,2)\) |

Fill unused rows using opposite residual-vector pairs inside each full four-bit state (greedy allocation in a fixed lexicographic order is sufficient). Use \(8sn\) rows in pairs of \(\pm(1,0,1,0)\) to cancel the shared \(x\)-axis cross covariance, \(n(1/4-8(2s+u))\) rows for each of \(D_{fx},D_{gx}\) in single-axis \(\pm1\) pairs, and \(n(1/4-8v)\) rows for each of \(D_{fy},D_{gz}\) likewise; here \(n=20,000\). Give the remaining rows zero. These are nonnegative even row counts, fit the actual physical cells, and give conditional means zero on all sixteen states and covariance \(I_4/4\) for the four residual axes. Consequently they are orthogonal to all bit scores. Use the literal diagonal splits
\[
 C_{i,x}^{\sigma}=B_x+\tfrac12 B_{\xi_i}+\sigma D_{ix},\qquad
 C_{i,\xi}^{\tau}=B_{\xi_i}+\tfrac12 B_x+\tau D_{i\xi}.
\]
For edge \(i\), give its raw scalar \(E_i\) the values \(2a,-a,-a\) on the shared source and targets; use \(2b,-b,-b\) on its own private \(x\)-triads and \(2c,-c,-c\) on its own private outer triads; set the rest of the raw scalar to zero. Center with the addition \(4qB_x+4vc B_{\xi_i}\). The \(E_i\)'s are now centered and orthogonal to each of the four bits and each \(D\) axis. Their variances are \(W\) and their cross covariance is \(G\): the only common raw support is the shared triad, and the two bit projections overlap only on \(x\). Let \(F_f,F_g\) be independent centered unit scalar sign registers, independent also of the row ledger. The singleton labelled \((\sigma,\tau)\) has starting score
\[
 U_i^{\sigma,\tau,\mathrm{raw}}=
 p(B_x+B_{\xi_i})+2p(\sigma D_{ix}+\tau D_{i\xi})+E_i+\sigma\tau f F_i .
\]
The full physical rank is \(4n\) after the two independent sign factors. Every physical flag is unchanged; only selected singleton flags use the following elementary shear in each scalar fill cell.

On a triad for the moving coordinate, the singleton's high target is the one where its signed residual contribution is positive. Its low target is the other; for the \(g\) edge on a shared triad these roles reverse relative to the \(f\) edge at the same common-bit sign. The actual grade order is high target, source, low target, with target width \(8p\) and source-minus-low gap equal to \(A,B,C\) for the three masses. For selected singleton flags replace \(j\) by \(j+i_{\rm low}\) in this ordered basis. On \(f\)-family \(x\) triads select the singleton with \(\tau=+\) in each fixed-\(\sigma\) group; on \(g\)-private \(x\) triads use the same rule. On half the shared triads the \(g\) edge selects \(\tau=+\) and on half it selects \(\tau=-\), independently of \(\sigma\). On each private outer triad select \(\sigma=+\) in each fixed-\(\tau\) group. The common family has \(sn=264\) triads, so the half split is exact.

All bit joints and every \(C\) are preserved by each shear relevant to them. On \(x\)-moving triads \(B_x\) rises by 2, the other bits are constant, and the largest possible absolute change of a split residual is 2, only in an \(x\)-oriented split. The \(x\)-oriented center rises by 2 and the other orientation rises by 1 while its split residual is constant. On an outer-moving triad reverse the roles for that edge; the other edge sees its base splits constant. Other-edge carries may add the moving bit, but it has a nonnegative target-minus-source jump. An actual physically unused spectator is constant on **each** singleton's own triad in both orientations, so its independent carry is literally convolution by the original spectator-bit grade (and by any joint of the two spectators). Both complementary cuts of every used spectator are retained, not just its covariance. No two-sided reduction of a moved-bit upper flag for a sheared singleton is needed.

## Exact covariance rows and finite acceptance tests

For two flags on the same triad with the same target orientation, unequal shear status transposes the source and low target in the relative grade matching. This position costs the square of the source-minus-low gap when their grades agree up to added constants. Equal status keeps the raw match; for opposite target orientations all four shear choices give the raw match. A common basis in the latter comparison is the two target vectors and the source modified by the sum of the two optional target terms. It has determinant \(1\) up to ordering. The checker also verifies all relevant prefix-union minors are \(0,\pm1\), so these are primitive comparisons over every field, and the rank calculation can use the same unit pivots over any integral coefficient order.

A same-edge singleton pair that differs in the outer bit loses \(X\), and one that differs in the common bit loses \(Y\). The pair differing in both retains its raw comparison. In fact the raw equal-group covariance is \(6p^2-2p+2W\), and the opposite-both covariance is \(K=2p-4p^2\). The first two scalar equations give the same final covariance \(K\) for every unequal same-edge pair. Each individual norm squared is \(2p\).

For adjacent edges with the same physical \(x\) sign, the shared-triad orientations are opposite, so the comparison is the raw \(M=p^2+G\). With opposite physical \(x\) signs, the shared orientations agree and exactly half the shared triads have different shear status, for **each** choice of the two outer signs. This loses \(P/2\), leaving \(p^2+G-P/2=K\). On an \(x\)-private triad the other edge's singleton is diagonal and its target-minus-source jump is \(2p+8q>0\). On an outer-private triad the other edge's bare singleton is constant. Consequently they are unchanged by the relevant shear, including after adding any of their allowed spectator carries, which either preserve that difference or raise it. Covariances between a singleton and a bit or a split therefore remain their raw values. In particular each own-orientation fine comparison is \(2p\), each own merged comparison is \(p\), and opposite orientations on the same edge compare by their center coefficient dot product; all four split residuals are orthogonal.

The [exact checker](../../computations/check_two_orientations_literal_adjacent.py) enumerates 3,160 unordered marked pairs, including diagonals. On the 229 canonical physical contingency-table classes there are zero covariance conflicts; it also checks 745 actual comparable pairs and 105 independent pairs. Canonicalization permits row/column permutations and transpose on the actual sixteen physical bit words. The table check is symbolic in \(p,K,M\): there is no issue of approximate equality, in addition to the exact proof of existence and all-prime relative ranks. Centered independent tensor repeats give the usual Gaussian covariance snapshots but are not an additional stability assertion for unidentified flags.

## Separate disjoint matching

A two-bit version uses just the two private families, each of mass \(t=1/40\), taking targets at \(++\) and sources at \(-+\) and \(+-\), respectively. The two axes on their own targets have scores \(\pm2\), zero at source, and conditional-mean-zero single-axis \(\pm1\) fills give variance \(1/4\) per axis. Use rank 80 to see the capacity directly. Use common raw amplitude \(h\) for both families and the same center adjustment and singleton selection, with \(E\) variance \(4t(3-8t)h^2\). Choose \(h\in(.06,.08)\) to solve
\[
 t(2p+(3-8t)h)^2-8t(3-8t)h^2=2\Delta .
\]
The exact checker proves opposite endpoint signs, the necessary lane bound and positive sign fill. The same rank proof gives both orientations and uniform own distinct covariance \(K\). Take independent copies of this two-bit construction on disjoint physical edges. Every cross-module comparison then uses a tensor of two matched bases, so has only the literal bit-carry terms from each module. This checks a separate disjoint matching, 79 marks/3,160 pairs/164 table classes (841 comparable, 169 independent). It does not put a disjoint matching into the very same adjacent-edge chart.

## Native affine root grades: unequal one-bit slopes change actual reads

Use the unshifted homogeneous interpretation in CP-222: in \(R_N=\mathbf Z_\ell[z]/(z^N-\ell)\), the invariant word row is \(b_\alpha=z^{R(\alpha)}e_\alpha\), with \(0\le R(\alpha)<N\) and \(R(\alpha)=a_0+\sum t_k\alpha_k\) for physical \(\alpha_k=0,1\). Coefficient-register copies retain the same word grade. Give the unit shear line its actual saturated native lift in the two-row quotient by the other target:
\[
 z^{R(j)-r} e_j+z^{R(i_{\rm low})-r}e_{i_{\rm low}},
 \qquad r=\min(R(j),R(i_{\rm low})).
\]
Each packet moves only one bit, from \(0\) to \(1\). A negative slope on that bit makes the graph reduce modulo \(z\) to the low target. The two-dimensional singleton upper cut then meets the literal bit-upper cut in dimension two instead of one. This is an actual change of the upper-cut comparison, and all tested shears moving that bit have the same sign of change; other families see that bit constant. Thus exact preservation of all literal singleton–bit reads forces the three moved-bit slopes nonnegative.

With those slopes nonnegative, a positive slope makes each of that site's sheared graph lines reduce to the **source**, erasing precisely the rank transposition for the intended same-orientation singleton pair against its unsheared companion. For a same-edge pair differing only in the outer sign this erases a positive summand of \(X\) exactly when the common-bit slope is positive. For a pair differing only in the common sign it erases the positive \(Y\) exactly when that edge's outer-bit slope is positive. Other packets cannot cancel this: positive slopes specialize their selected shear to raw, preserving opposite-orientation matches and only removing, not adding, existing losses. These pairings are increased by the lost strictly positive weights. Consequently this marked homogeneous lift preserves the actual residue rank reads only if \(t_x=t_y=t_z=0\). Conversely those equalities leave the displayed packets primitive in the chart, with every listed pairwise residue rank unchanged; \(t_w\) is not tested by the new shears. If the independent CP-222 spanning-tree parity anchors are also unit native maps, their equal-site-slope conclusion then forces \(t_w=0\) as well. The equal-site-slope condition alone, with a nonzero common slope, is insufficient for this chart. This argument is a check on the **actual saturated homogeneous lift**, not a general obstruction to a shifted or re-presented native model, or a claim of universal weighted price tightness.


**Finite-depth price of the actual packet read.** Quotient by the high target and write \(m=R(i_{\rm low})-R(j)\). The sum of the displayed singleton upper cut with the moved-bit upper cut has precisely \(R_N/(z^{\max(0,-m)})\) as its cokernel: modding out the low target leaves the source coefficient of the graph. The sum against the unsheared same-orientation singleton upper cut instead has \(R_N/(z^{\max(0,m)})\) as its cokernel. These are two fixed named packet restrictions (using the original marks and their specified row projections), not new adjustable word links. Their sums are computed before specializing. For \(|m|<N\), the nonzero factor contributes exactly \(|m|\) to base prime depth one and zero to higher depth increments; the expanded integer Smith checks include primes \(2,3,5\) and root lengths \(2,\ldots,7\). Select an outer-plus \(f\) label in each \(x\)-group for its \(x\)-moving packets, and a common-plus singleton on each private outer family for its respective moved-bit comparison. Including the corresponding unsheared companions, the sum of these named controls, normalized by the full physical rank, gives
\[
  \frac{\log\ell}{N}\bigl((s+u)|t_x|+v|t_y|+v|t_z|\bigr).
\]
Each selected per-fill control appears with multiplicity equal to the packet count for the relevant family; the auxiliary fill factors cancel in the normalization. This is a local cut-price certificate, not a computation of all chart prices or a theorem that their weighted limits converge.

[Exact checker](../../computations/check_two_orientations_literal_adjacent.py).
