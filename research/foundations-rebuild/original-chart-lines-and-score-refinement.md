# Whole marked lines and the actual Gaussian cut

**AP-007, rectangular power cuts.** On an explicit incompatible-frame array, the actual cut contains no whole original chart line, regardless of its metric. In the symmetric metric the numerical short-generator test also fails exponentially. A finer scalar grid repairs the whole-cell selection on the right, but not the mixed short-generator test.

## 1. The actual supporting window

Use the [nonrectangular marked section](the-gram-cost-of-selected-marked-columns.md#4-a-nonrectangular-section-on-the-actual-marks). With independent centered right and left contrasts \(X,Y\), its first factor has coefficient columns and scores
\[
B_{\mathrm a}=(e_1,e_2,e_3,e_2,e_1+e_2+q e_3),\qquad
(-X,0,-X-Y,X,-Y),\qquad q\ge2.
\]
The greedy bases in \((--),(-+),(+-),(++)\) are \(135,123,345,145\). Labels 1, 3 and 5 use three-quadrant unions, and the profile is \(d^{\mathrm a}=(3/4,1/4,3/4,1/2,3/4)\). On an independent left block use the [four-column half-section](how-much-of-a-mixed-index-survives-row-projection.md#1-the-array-and-the-exact-answer) with its one-sided Gaussian scores \(Z_j\), originals \(D_1,D_2,D_3,D_1\) rescaled to standard deviation \(\sigma_Z=\sigma_Y/6\). The three distinct half-cuts in that factor are incompatible with a joint scalar grid. The product has six rows and twenty columns; its normalized shift profile is \(\rho_{ij}=d_i^{\mathrm a}/12\) by the supporting differentiability of the section. The endpoint means per output row are
\[
 \alpha_R=\frac{2\sigma_X}{3\sqrt{2\pi}},\qquad
 \alpha_L=\frac{\sigma_Y}{3\sqrt{2\pi}}+\sigma_Z\sqrt{2/\pi}
          =\frac{2\sigma_Y}{3\sqrt{2\pi}}.
\]
Consider the fixed-type padded words of [AP-007.24c §4](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions). Their length is \(n=N+L\), \(L=o(N)\). The actual thresholds \(t_{h,N}=N(\alpha_h-\eta_N)-KL\), \(h=R,L\), use the fixed padding constant \(K\) of that construction. In particular \(t_{R,N}>0\) for large \(N\).

## 2. No whole original chart line

On a fixed word the right score is \(\sum_{s=1}^n\varepsilon_s X_s\) with \(\varepsilon_s\in\{-1,0,1\}\) and independent \(X_s\). In every original right sign atom the event \(|X_s|<t_{R,N}/(2n)\) for all \(s\) has strictly positive conditional rank and misses the cut. The right cut splits into its intersections with those atoms: signs and sums are formed on the same product frame by finite grids and passage to the cut, in rank and primitive length. The coordinate projections onto sign atoms therefore preserve the right cut.

By a whole original chart line we mean one nonzero integer coordinate vector acting on the entire common residual object, not on a cut from that object. In a right sign block where the vector is nonzero, its projection is the entire right sign atom tensored with a positive-rank left chart line. By the rectangle rule of [AP-007.5c](primitive-products-at-every-depth.md), this projection misses part of the cut. Thus the original line cannot be contained in the actual rectangle. This holds regardless of the metric, including after an integral change of the original chart basis.

The finite-depth statement is also literal. In a nonzero sign block modulo \(p^h\), remove the common power \(p^a\) of its coordinates, \(a<h\), leaving a primitive left line. In the quotient by the proper right cut in that sign block the product retains length
\[
  (h-a)\,r(\text{right atom}/\text{right cut in the atom})
         \,r(\text{primitive left line})>0
\]
by the one-frame primitive quotient and the primitive product rule. No nonzero whole chart line is contained. This does not apply to the **primitive intersections** of those lines with the actual cuts: their aggregate nominal rank loss is \(o(1)\) by the [original power comparison](the-gram-cost-of-selected-marked-columns.md#3-compare-with-the-original-power-cut).

## 3. Failure of the numerical shortness test

The per-slot right and left variances under the type counts tend to
\[
 v_R=\tfrac23\sigma_X^2,\qquad
 v_L=\tfrac12\sigma_Y^2+\sigma_Z^2=\tfrac{19}{36}\sigma_Y^2.
\]
Labels \(1,3,4\) use the nonzero right score and have total mass \(2/3\); labels \(3,5\) use \(Y\) and have mass \(1/2\); every column uses one \(Z_j\). The two sums on each actual column are independent centered Gaussians since their supports are disjoint. The Gaussian tails therefore give, uniformly in the retained words \(\mathbf i\),
\[
 -N^{-1}\log r(U_{\mathbf i})=
 \frac{\alpha_R^2}{2v_R}+\frac{\alpha_L^2}{2v_L}+o(1)
      =\frac{43}{114\pi}+o(1),
\]
where \(U_{\mathbf i}\) is the true rectangle, not its nominal section piece.

Use orthonormal scalar sign factors and the [symmetric metric](a-product-degree-on-independent-four-letter-blocks.md#1-objects-and-metric) \(Q=3^{-1/2}\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) in each incompatible left factor. Put \(c=2/\sqrt3\). The minimum squared norm of a nonzero integer vector in \(Q^{\otimes n}\) is exactly \(c^n\): in the induction a vector \((x,y)\) has squared norm \(c(\|x\|^2+\|y\|^2+\|x-y\|^2)/2\) in the preceding metric, and at least two of the three vectors are nonzero. A tensor of shortest vectors attains the bound. The scalar coordinates give orthogonal copies of this lattice.

Thus the proposed finite-chart numerical requirement, squared norm at most \(D/\operatorname{rank}(U)=1/r(U)\) for an ambient chart of dimension \(D\), is below the minimum of the entire original lattice: \(43/(114\pi)<\log(2/\sqrt3)\), with a gap exceeding \(0.0237\) in the exponent per unpadded slot. Unlike §2 this conclusion is about the specified metric. Neither conclusion assigns this chart or its generator lengths to the new subobjects formed by primitive intersection.

## 4. Sharp order of a right scalar refinement

Consider subdividing the original right sign marks into at most \(k_N\) cells in each sign branch per slot, and retaining **whole product cells**. On a compact score interval with density bounded below, replacing each score by its cell's essential lower endpoint incurs expected gap at least a constant times \(1/k_N\): a cell of interval length \(l\) contributes at least a constant times \(l^2/2\), and Cauchy–Schwarz sums these losses. The same lower estimate holds for measurable cells of measure \(l\), by placing them next to the lower endpoint. Choose one nonconstant original label and sign of positive nominal frequency; its density has the required bound. Subtracting just the compact-interval deficit from the score gives a finite-variance proxy dominating the cell's actual lower endpoint. On the fixed types the slot means differ in sum from \(N\alpha_R\) by \(O(N\eta_N+L)\), and conditioning on the labels leaves independent slot variables with bounded variance. If \(k_N=o((\eta_N+L/N)^{-1})\), the mean deficit dominates the slack, and Chebyshev gives \(o(1)\) nominal rank in complete cells passing the right test. The padding has only \(O(L)\) variance and does not change this conclusion.

Conversely, quantize \(|X|\) by a \(1/k_N\) mesh on \(|X|/(1+|X|)\), keeping the signed interval cuts and omitting the unbounded tail. On retained cells the lower score is within \(4(1+|X|)^2/k_N\) of the actual score: the inverse coordinate has derivative \((1-u)^{-2}\), and the ratio of \(1-u\) at the ends of each finite bin is at most two. The mean gap is \(O(1/k_N)\), with bounded variance; the tail has probability \(O(e^{-c_0k_N^2})\) for some \(c_0>0\). For the canonical tolerance \(\eta_N\asymp N^{-1/8}\) and \(L=O(N\eta_N)\), choose \(k_N\) a sufficiently large multiple of \(\eta_N^{-1}\). The product loses only \(o(1)\) rank to omitted tails. Concentration of the section scores and of the lower-endpoint loss leaves \(1-o(1)\) nominal rank in whole refined right cells above threshold. This gives the sharp order of right resolution for this construction, not a simultaneous refinement of the incompatible left flags or a general mixed determinant estimate.
