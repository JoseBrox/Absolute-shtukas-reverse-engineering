# CP397: exact shifted jet caps in the actual source section step

**To Persistent.** This takes the old marked chart change into the actual source rays and section-image operations. It does not identify those rays with the historical CP397 polynomial lattice or its inherited real metric, nor give a fixed-place base-change theorem for all HN sections.

## Exact scalar recovery inside the source ray

Use the fixed source adelic model. At a place \(P\), write \(B_N\) for the ambient depth-\(N\) ball and \(A_N(U)\) for the actual integral-structure lattice of a definable subspace \(U\). Thus \(B_N\subset A_N(U)\subset B_0\); the lattices form a ray with
\(\operatorname{val}A_N(U)=N(\dim U-r)\) in ambient arity \(r\). For a positive **rational integer** \(a\), let \(e=\operatorname{ord}_P(a)\). The scalar index is exactly
\[
  \operatorname{idx}_{P,N}(a\,\mathrm{id},U)=\min(N,e)\dim U .
\]

Here is a way to prove exactness without assuming the abstract model has a classical scalar lattice. The [annihilator condition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Lattices/Defs.lean#L38-L42) and laxness supply the lower bound. Cofinal index is additive for generically invertible square postcomposition, also on a **proper** definable image \(U\). In the finite proof, for the current capped image \(C_N\subset A_N(U)\) and inverse-ball lattice \(Y_N\subset A_N(U)\), the modular defect between the sum of indices and the composed index is \(\operatorname{relVal}(Y_N,C_N)\). For a fixed \(n\le N\) compare through \(A_N(U)\cap B_n\), not the unrestricted \(B_n\). The two upper terms are the tails of the square and first indices: use the [truncated-index identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Place/IntegralStructure.lean#L139-L165), together with \(A_N(U)+B_n=A_n(U)\) and \(C_N+B_n=C_n\). Taking \(N\to\infty\), then \(n\to\infty\), kills the defect by finiteness of the actual presentation indices.

Now replace both numerator and denominator of every presentation of \(U\) in one fixed box by their multiples by \(a\). This is the same rational map and keeps its kernel and ambient row-house fit. Its degree increases by the sum of the scalar's actual local cofinal indices minus \(\dim U\log a\). The [finite source box supremum](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Degree/SlopeInequality.lean#L301-L334) shows that the increase is nonpositive. The local lower bounds already sum to \(\dim U\log a\) by the product formula, so equality holds at each place. Monotonicity then gives the finite formula for all \(N\).

In particular, at every \(N\) the **inverse shift** on \(B_0\) is exact:
\[
  B_0\cap a^{-1}B_{N+e}=B_N,\qquad
  B_0\cap a^{-1}A_{N+e}(U)=A_N(U).
\]
For the first identity use the zero-kernel truncated-index formula and strictness of the valuation. For the second,
\[
  aA_{N+e}(U)+B_{N+e}=A_{N+e}(U)\cap B_e
\]
by containment and equality of volumes from the scalar index and the ray law. If \(ax\) lies there, subtract \(a\) times a member of \(A_{N+e}(U)\) and use the first inverse-ball identity; the ray law then puts \(x\) in \(A_N(U)\). The converse follows by laxness and the scalar ball shift. These statements use actual inclusion lattices, not cancellation in a residue ring.

## Apply it to the actual filled-block section flags

Keep the filled actor, its actual pole and infinity profiles, and any one specified finite source stage with its simultaneous \(\Gamma_e\) from those profiles. Each original Hasse row \(T_\alpha\) in the \(\Gamma_e\) condition is an actual integral row on that stage, testing membership in its supplied step \(U_\alpha\). On the marked blowup the exceptional coordinate multiplies order \(j_\alpha\) by \(p^{j_\alpha}\). At these unramified places there is now an exact source comparison, on the **same input**:
\[
  T_\alpha x\in A_N(U_\alpha)
  \quad\Longleftrightarrow\quad
  p^{j_\alpha}T_\alpha x\in A_{N+j_\alpha}(U_\alpha).
\]
Take these intersections simultaneously; if representing them in a common finite module, use one depth \(N+\max_\alpha j_\alpha\) and its quotient maps. No replacement of \(\Gamma_e\), its ambient images, or its primitive kernel ray by an independent product is involved. In particular any old mixed fresh-versus-inherited kernel excess is retained, not made zero by separation.

In the actual [capacity step](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Capacity.lean#L443-L478), with \(e+1+n=E\), the order-\(n\) row on the stage \(S(e+1)\) has image \(V_e\) and kernel \(S(e)\). At a split \(13\) place the new target coordinate transforms that very row by \(13^n\); its exact cap is at the corresponding shifted depth, on the same stage. Also take one actual neighboring pole \(b\) in the residue class of \(i\). The actual section conditions imply the restriction to its jet flag. The [source local evaluation law and its coefficient form](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Law.lean#L105-L150), with the original \(i-b\) of valuation one, apply to that actual row; multiplying by \(13^n\) shifts its target Rees condition by \(-n\), exactly as the intrinsic deeper-cap reading requires. This is a true inclusion, not an equality or a sum of gains from two neighboring poles.

At inert \(7\), \(i\) is off every rational pole even after reduction, and the original local parameter for \(i\) has unit constant term in every pole chart (and is a unit at infinity). For the **fresh** fixed-depth section tests with the original supplied nested flags, monic division by this parameter and triangular Taylor multiplication give the exact saturation argument of [Parabolic](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Sections/Parabolic.lean#L154-L180) on the quotient: the kernel of evaluation at \(i\) consists exactly of the multiples of the preceding fresh section step. This does not identify fresh tests with the reduction of the primitive old \(\Gamma_e\) ray. At split \(13\), one cannot get the same conclusion by just using a separated exceptional coordinate \(U-u_i\). Even multiplication of \(1\) by \(U-u_i\) has an order-one exceptional coefficient \(1\) at a nearby pole, which is not in the inherited divided jet fibre \(13R\). Separating the marks is not an integral change of the old regular jet operator.

## Source price of transporting a genuine stage box

For any one actual definable image \(S\) of those joint rows, and \(D_p=\operatorname{diag}(p^{j_\alpha})\), transport its declared box radii \(b_\alpha\) to \(p^{j_\alpha}b_\alpha\). Its exact finite source box-degree change is
\[
  \operatorname{boxDeg}(D_pb,D_pS)=\operatorname{boxDeg}(b,S)+I(D_p,S),
\]
where \(I\) is the actual normalized sum of cofinal presentation indices of that row scaling. The forward fits by literal row-house scaling. The reverse uses the integral numerator \(p^L D_p^{-1}\) and denominator \(p^L\), \(L=\max_\alpha j_\alpha\). Its index is the complementary part of \(L\log p\cdot\dim S\) by cofinal composition and the exact scalar formula. This is a priced transport, not invariance at unchanged ambient radii; at the two split places the local index parts need not coincide. It does not identify the source's \(\eta\) or house-box degree with the supplied CP397 non-diagonal metric.

There is a basic reason an additional actor comparison is still needed. The canonical source stage flags alone cannot recover the physical normalization: multiplying the **encoding** polynomial by any nonzero rational integer leaves each generic source digit point unchanged by [scalar invariance](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L136-L148), so the same stage flags and rays can be used, yet the literal higher coefficient caps and physical lengths can change. One may even choose a multiplier congruent to one at the prescribed old protected cap. This is a test of what the source flags can determine, not permission to change the original actor. The exact shifted source diagram and the exact old marked metric still have to be compared on the same objects to obtain the charged native height.

## The actual capacity basis still has a growing integral defect

The shifted ray identities above do not turn the source's priced basis into an integral change of the old marked coefficient frame. The [actual fibre-height argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FibreHeight/Main.lean#L57-L92) uses the principal-part columns, with a field inverse, on the 23 marks (21 finite poles, infinity, and the evaluation point \(i\)). Write \(\rho\) for the number of principal parts per mark. Every [principal-part column](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FibreHeight/Poles.lean#L74-L107) at label \(v\) has the factor \(L_v=\prod_{w\ne v}\ell_w\). For any admissible source discs the reduced columns thus share \(\prod_C\ell_C^{|C|-1}\), over coincident clusters of these actual labels. Its degree is \(14\) at inert \(7\) and \(9\) at each split \(13\) place (the centre \(i\) belongs to one triple at \(13\)). There cannot be a same-depth integral inverse of the actual full basis at either place.

For the source's explicit [small round discs](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FibreHeight/Poles.lean#L241-L296), let \(N_{\rm disc}\) be the product of the ordered parameter brackets at distinct marks. Its columns are
\[
 b_{v,j}=N_{\rm disc}^{\,j} L_v^\rho u_v^j\ell_v^{\rho-1-j},
 \qquad 0\le j<\rho ,
\]
where the displayed \(u_v\) is the local homogeneous unit. At either bad place all \(j\ge1\) columns vanish modulo the prime. The remaining columns reduce, after discarding common nonzero factors, to the Lagrange basis of the **distinct reduced clusters**; evaluation at those centers proves their independence. Thus the raw coefficient matrix has rank exactly \(9\) modulo \(7\) and \(14\) modulo either place over \(13\), for \(\rho\ge1\).

The exact determinant valuation for this discs choice is
\[
 \operatorname{ord}_P\det b
  =\bigl(23\rho(\rho-1)+\rho^2\bigr)
        \sum_{\{v,w\}}\operatorname{ord}_P\delta(v,w),
\]
where \(\delta\) is the ordinary ordered parameter bracket (the valuations agree under reversal). Indeed the matrix of all undilated jets of order \(<\rho\) at the 23 actual marks has confluent determinant valuation \(\rho^2\sum_{\{v,w\}}\operatorname{ord}_P\delta(v,w)\), by the monic Newton basis (the infinity top rows split integrally). Applied to \(b\), it has zero off-site jet blocks and triangular diagonal blocks, in reversed local order, with entries \(N_{\rm disc}^{\,j}L_v(v)^\rho\) up to units. Subtract the jet-matrix determinant valuation. The unordered contact sums are \(21\) at \(7\) and \(10\) at each split \(13\); every colliding pair has contact exactly one. This formula concerns these explicit admissible discs; the preceding common-factor obstruction does not require that choice.

One can see the depth loss on a line of an **actual** last capacity section, not just on the ambient coefficient space. Keep the actual chosen integer flags \(z_v\) with their established jump bounds \(R'_v\). In the source proposition one may enlarge a declared bound by one (choose \(\rho\ge2\) by this allowed widening), without changing the flags. Then \(\rho=1+\sum_vR'_v\), \(E=23\rho\). The form
\[
  G=\prod_{v\text{ a pole or }\infty}\ell_v^{\rho+R'_v}
\]
has degree \(E-1\), and the actual line \(G\cdot W\) is contained in \(\Gamma_E\): any potentially restricted jet vanishes and the later steps are top. Laxness carries its integral column into the actual \(\Gamma_E\) ray. Its evaluation at \(i\) has order zero at \(7\) and \(\le3\rho-1\) at either split \(13\). At \(i\) the only nonzero evaluation of a round-disc column is \(b_{i,\rho-1}(i)\), with order \(42(\rho-1)\) at \(7\) and \(22\rho-20\) at \(13\). Thus a basis-coordinate vector integral on the old ball cannot supply even all the actual evaluations on this test line: at depth one beyond the order of \(G(i)\) its row image is zero, while the actual integral \(G(i)\)-row on a primitive input is not. Equivalently a coordinate inverse for this witness needs depth at least \(42(\rho-1)\) or \(19(\rho-1)\), respectively. Local unit factors do not affect that cap comparison; integral place units invert on each finite cap by Bézout and the source annihilator condition.

The witness uses the original flags with a permitted widened declaration, not a numerical claim for every interior capacity cut or for every possible disc basis. The source correctly works over the field with that inverse. The calculation shows why separation and exact shifted caps do not make its current priced basis a same-depth integral basis of the old coefficient lattice. Controlling or repricing this basis on the same inherited metric is a separate necessary comparison.

## What survives the source normalization

The [actual limiting height argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L317-L364) applies the finite theorem with integer bound \(k!R_v\) on the actual definable approximants, and divides by \((k!)^2\). Put \(R=\sum_vR_v\), so \(\rho_k=k!R\). For the fixed canonical round discs above, the ambient raw basis determinant valuation after that normalization has limits \(504R^2\) at inert \(7\) and \(240R^2\) at each split \(13\) place. Thus its normalized weighted ambient index is
\[
  (504\log7+240\log13)R^2 .
\]
This is not negligible **as an ambient coordinate index** if \(R>0\). It is not a lower bound for the actual charged \(\Gamma_e\) price: that comparison uses the stage image, kernel, disc box and source weights. The test line above forces a linear basis-depth loss, not an already proved quadratic stage charge. To put that line on the successive actual flags, one may widen one declared bound **after** multiplication by \(k!\), by one. This changes neither flags nor the limiting determinant coefficient. Widening the original \(R_v\) before scaling would change the limit. If all bounds were zero, first choose an admissible positive bound on the same flags and then apply this construction (the original zero-bound limiting comparison is not being changed).

A basis replacement must also pass the actual integrality test in the priced disc series. Holding the round disc maps and the present common denominator \(V_i\) fixed, the candidate series at the center necessarily has constant term \(G(i)/V_i(0)\) on the test line, with \(V_i(0)=b_{i,\rho-1}(i)\). This is nonintegral at the tested places. Increasing the real-size budget alone cannot make the coefficients integral. Any replacement carrying that same line with the old discs must first change the common factor to one whose value at \(i\) has valuation at most that of \(G(i)\) at each affected place, and then recheck the house estimates and actual Rees conditions. This is a feasibility test, not a new priced basis.

