# The original repeated mover cannot charge external scalar cuts

1 January 2027 · Independent CP397 comparison at the eligible calibration place. This strengthens the [signed-compensator tests](AP-007-native-opposite-symmetry-and-split-debt.md) for a specific candidate class. It does not construct an internal cut carrying the missing signed gain.

## Actual mover versus external cuts

On the copied active summand, the source right filtration $u$ (in particular the original calibration $u_A$) enters the pairing as $u^{\mathrm{pow}\,m}$. Its Rees steps at every depth are powers of the **one** Rees step for $u$, not independently chosen moves in the coefficient slots. This law follows from the [defining adelic pairing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Lattices/Defs.lean#L103-L111) and the [exact Rees powers](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Pairing.lean#L159-L196). The [actual copied chart](AP-007-cp397-augmented-calibration-step.md) distinguishes the shared active slots from the silent held kernel. Here we consider only the active slots and common eligible local chart; this does not put the same mover on the silent kernel or assert a decomposition of the original internal dependent filtration.

Let $S\subset K^m$ be a generic subspace involving only the external coefficients of the copies, and $W^S$ its lift in $W^m$. A basis of the primitive external intersection $S\cap \mathcal O^m$ extends to an integral basis of the whole module (use the Gaussian integer PID, or the actual DVR at the place for the local calculation). Both the change of basis and its inverse preserve the repeated steps. The [lax reduction law](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/Reduction.lean#L243-L254) applied in both directions gives equality on actual reductions. Thus the indicator pairing is the coordinate-plane pairing,
\[
 b_Q(1_{W^S},u^{\mathrm{pow}\,m})=(\dim S)\,\operatorname{mean}(u)
\]
when one copy has rank unit one; use $(\dim S)/m$ instead if the entire active space is normalized to rank one. The scalar term is the degree change of the whole one-copy space, as in the [full-row pairing formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/FiltrationPairing.lean#L45-L75). Therefore every external scalar cut has zero charge against the centered original mover, and so does every finite flag built solely from such cuts by the Lovász formula. This is a calculation of the original pairing, not use of an auxiliary diagonal mover or a change to the original marks.

A stronger finite-stage check for complementary $S,T$ does not require centering. If the internal baseline and moved lattices are $M,M'$ on one finite DVR stage, the actual repeated lattices are $\mathcal O^m\otimes M,\mathcal O^m\otimes M'$. Intersecting with the corresponding external lift gives $(S\cap\mathcal O^m)\otimes M$ or $(S\cap\mathcal O^m)\otimes M'$ respectively, by choosing an integral basis of the internal lattice in each case. The splitting quotient is the external quotient
\[
 \mathcal O^m/\big((S\cap\mathcal O^m)+(T\cap\mathcal O^m)\big)
\]
repeated once per internal rank, at **both** stages. Thus every elementary divisor in the splitting debt and its total length is unchanged. The debt may have arbitrarily large individual exponents; no amount of depth in an external shear makes this actual repeated mover release it. Simultaneously transporting the lattices and marks by an eligible local unit change preserves these conclusions. It does not assert such a change at the bad places.

## A quantitative gap from external scalarization

Suppose integer stage representatives $y_h$ for the original left term have jumps in $[-Rh,Rh]$, $R$ fixed, and paired with the original repeated right stage $u_h^{\mathrm{pow}\,m}$ have $\liminf_h h^{-2}b_Q(y_h,u_h^{\mathrm{pow}\,m})\ge g>0$. Assume the right norms after the same rank normalization are at most $C h$ and that its normalized mean divided by $h$ tends to zero (or center exactly). Use the same normalized rank convention for the pairing and indicator metric. Let $U_{h,t}$ be the actual left cuts and choose *independently at each cut* any external comparator $X_{h,t}=W^{S_{h,t}}$. Write
\[
 \delta_{h,t}=\rho(U_{h,t})+\rho(X_{h,t})-2\rho(U_{h,t}\cap X_{h,t}).
\]
This is the square of the indicator distance. The [left Lipschitz estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/BusemannPairing.lean#L140-L152) bounds each cut's change by $C h\sqrt{\delta_{h,t}}$ when the one-place weight is absorbed in $C$. Centering controls the residual all-row term and any small mean of the rounded stages. Cauchy–Schwarz in the sum of at most $2Rh+O(1)$ cuts gives
\[
 g\ \le\ C\liminf_h\sqrt{2R\,h^{-1}\textstyle\sum_t\delta_{h,t}},
 \qquad
 \liminf_h h^{-1}\textstyle\sum_t\delta_{h,t}\ge g^2/(2RC^2).
\]
Use the appropriate limiting filter if the source realization uses it. No comparator nesting is required. In particular a bounded-width attempt to witness the known positive source calibration as a pure-active repeated calculation cannot make its actual cuts rank-close **on average** to external scalar ones. This is not a no-go for internally dependent cuts, mixed active/held cuts, or another native height. It is not a proved transport of the source left term onto the physical carrier.

## Mixed external cuts under a separately typed silent summand

A related conditional test covers mixed external cuts. Suppose a **finite ordinary stage is actually typed** as $M^{m+\kappa}\to (M')^m\oplus M^\kappa$, with the same internal baseline module on the active and silent copies and $M'$ the true internal Rees lattice of this mover. This common internal identification is an extra premise; it is not supplied for an arbitrary native held kernel by the copied chart. On an internal Smith coordinate let the move have exponent $a$, so the outer lattice is $\pi^{-a}\mathcal O^m\oplus\mathcal O^\kappa$. For any external $k$-plane $S$, write $p_I$ for its primitive Plücker wedge in the old coordinates and $d_I$ for the number of active indices in $I$. Relative to the moved coordinates the wedge entries are $\pi^{a d_I}p_I$. The primitive intersection with the moved lattice then gives exact gain
\[
 \Delta_a(S)=\min_I\bigl(\operatorname{ord}(p_I)+a d_I\bigr)-\min_I\operatorname{ord}(p_I).
\]
This uses primitive intersections individually, not saturation of their sum. The function is concave, vanishes at zero and has slopes in $[0,\min(m,k)]$. After summing internal Smith coordinates the mean-normalized gain is therefore at most $\Delta_{\bar a}(S)$ by Jensen; it is nonpositive when the mover is centered, and the upper error is at most $\min(m,k)|\bar a|$ with approximate centering before whole-space rank normalization. The same cut-distance estimate then tests an attempted positive paired witness in such a typed mixed stage. This excludes mixed **external** coefficient cuts under the stated premise, not cuts varying with the internal Smith directions; it does not realize the source mover on the original raw active/held pair.

## Exact diagnostic for a genuinely coupled nested lift

For a candidate actual nested pair $L\subset L'$, let $H=L'/L$ and $H_S,H_T$ be the actual images of $L'\cap S,L'\cap T$ in $H$. The signed release is exactly
\[
 \ell(H_S\cap H_T)-\ell\big(H/(H_S+H_T)\big),
\]
since the gains of the two intersections minus the gain of the whole lattice are $\ell(H_S)+\ell(H_T)-\ell(H)$. For a literal one-sided move adding $\pi^{-b}\mathcal O v\subset S$ with primitive baseline line generator $v$, the release is $\min(b,d)$, where $P_SL\cap Kv=\pi^{-d}\mathcal O v$ and $P_S$ projects parallel to the actual complementary $T$. To see this, the whole gain is already covered by $S$, and the extra intersection with $T$ identifies with $(P_SL\cap (L\cap S+\pi^{-b}\mathcal O v))/(L\cap S)$. A unit-valued integral functional on $v$ that vanishes on the **actual** $T$ forces $d=0$; a chart coordinate retraction is insufficient unless it has this vanishing. Neither diagnostic identifies the original coupled mover with a one-sided dilation.

## Coordinate-growth check without a repeated or commuting move

On a literal finite stage with old lattice $L^m$, an external cut $W\otimes S$ has a coordinate projection onto a $k$-set $I$ given by a unit Plücker minor of the primitive external lattice, $k=\dim S$. This projection identifies its actual baseline intersection with $L^k$ and is generically invertible on the cut. For **any** actual moved lattice $L'$ in the same ambient space, suppose the selected coordinate images are contained in actual lattices $E_i$ on the respective copies of $W$. The moved intersection projects into $\prod_{i\in I}E_i$. Its signed gain is therefore at most $\sum_{i\in I}\operatorname{grow}(E_i/L)$ by determinant length. The argument does not treat $L'$ as a product or require simultaneous Smith bases for its different marginals.

In particular, nonpositive mean growth on every literal coordinate bounds every external indicator charge above by zero. A positive external indicator requires actual positive marginal growth on at least one selected coordinate. Global centering alone does not give the needed marginal statement: for a **synthetic control** with active exponents $(h,-h)$ and a silent coordinate, pairing the first active line with its cap-congruent graph into the silent coordinate at depth $h$ can release $h$ splitting digits despite zero total mean. The actual original repeated source right term has no such positive coordinate mean. For an independently proposed native coupled lift the marginal assumption must be checked on its literal moved lattices, not on finite residue counts.
