# The fixed repair improves conditioning for every positive modal weight

**Result (outstanding, scoped).** For the same fixed native map \(F\) and its paired-witness repair \(F'\), keep the actual Gram blocks and vary the six modal weights independently over positive reals. Then
\[
  \frac{\|F'\|^2}{\|F\|^2}<\frac{1137}{1000},\qquad
  \frac{\|(F')^{-1}\|^2}{\|F^{-1}\|^2}<\frac{879}{1000},\qquad
  \frac{\kappa(F')}{\kappa(F)}<\sqrt{\frac{999423}{1000000}}<1 .
\]
This covers all independent modal weights on these fixed Gram blocks, not arbitrary new Gram cross terms or an optimal choice of repair. It supersedes the earlier mixed and directional regions for this pair of maps.

## Inverse: use the sign of a block Schur certificate

Let \(J\) and \(J'\) be the actual inverses in weighted Gram coordinates. Split their \(X\)-domain into the orthogonal modes \(A=\{-\}\), \(B=\{0,+\}\). For each \(E=A,B\) write \(H_E,T_E\) for the old raw second and fourth moments of its corresponding Gram compression, and add primes for the repair. The normalized moments are \(H_E/d,T_E/d^2\), with \(d=250\). For the old whole squared norm \(L\) one has \(L\ge T_E/(dH_E)\), since the ratio of the second trace power to the first bounds the largest eigenvalue below. For the new diagonal Gram blocks use \(\sqrt{T'_A}/d\) and \(H'_B/d\) as respective upper bounds. The single oriented cross-block squared Hilbert–Schmidt norm is \(C'/d^2\), where \(C'\) is the corresponding exact sum of signed fourth-moment products. There is no factor two in this one-block norm.

Take \(m=251/500\) and \(c=879/1000\). The exact four coefficient tests are
\[
 m^2T_A^2-H_A^2T'_A>0,\quad S_A=(c-m)T_A>0,\quad
 S_B=cT_B-H_BH'_B>0,\quad S_A S_B-H_A H_B C'>0.
\]
They have 15, 6, 18 and 45 strictly positive coefficients, respectively, in the modal weights (one weight may be factored out homogeneously). The cross term \(C'\) itself includes negative coefficients; the computation retains them. The diagonal block gaps below \(cL\) are at least \(S_A/(dH_A)\) and \(S_B/(dH_B)\), respectively. Their product exceeds the squared cross-block operator norm, since it exceeds the squared Hilbert–Schmidt norm. The block quadratic form is positive definite, proving the inverse bound.

## Forward: verify continuous cells by exact endpoint inequalities

Only eight source rows change, occupying six complete Gram groups with twelve coordinates altogether. The \(X^+\) part of the target is literally unchanged. First leave that part out and normalize the larger of the two remaining output weights to one. In either orientation the other weight is \(t\in[0,1]\), and the difference \(D(t)\) of the repaired and original raw forward row Grams is affine in \(t\).

Normalize the original partial squared norm to one by common scaling of the source weights \(p_i\), \(i\in\{-,0,+\}\). On each \(t\)-interval construct exact affine positive lower bounds \(f_i(t)/p_i\) for the old squared norm from a single source-mode Rayleigh probe. Then the three ratios \(z_i=f_i(t)/p_i\) belong to \([0,1]\). For each dyadic box in \(z\) with upper corner \(b\), it suffices to show
\[
     \frac{137}{1000}\operatorname{diag}_i\!\left(
          \frac{f_i(t)}{b_i} H_i\right)-D(t)\succ0 ,
\]
where \(H_i\) are the original source Gram blocks grouped by mode. The full matrix is affine in \(t\), so verify the two endpoints. The complement of the twelve affected Gram coordinates has zero perturbation on its own square block and positive weighted Gram. Eliminating it leaves a \(12\times12\) Schur matrix with exact rational entries. Its exact positive leading pivots give the endpoint certificate.

Boxes not accepted by these tests are excluded by an old target Rayleigh probe with exact raw coordinates \(q\). If its dual Gram length is \(d_q(t)=d_0+d_1/t\), its lower bound for the old squared norm takes the form
\[
                  \sum_i z_i N_i/[d_q(t) f_i(t)]
\]
with \(N_i\ge0\) the exact quadratic numerators in the source inverse Gram. On the given interval the positive factor \(d_q(t) f_i(t)\) is convex: expansion gives a linear part and a positive multiple of \(1/t\). At an endpoint \(t=0\) use the limit for probes supported on the nonvanishing weight. Replacing the denominators by their endpoint maxima and \(z\) by the lower box corner certifies a whole-box exclusion if the result exceeds one. No numerical singular-value samples enter this step.

The full verifier checks 27 contiguous output-ratio intervals in the two orientations, a binary partition of each source cube, 643 accepted boxes with two exact Schur tests each, and 468 exact old-Rayleigh exclusions. Floating-point iteration only proposes probes and boxes; their rationalized data, inequalities and complete cell coverage are verified exactly. Thus \(D(t)\preceq (137/1000)H_P\) under the partial normalization for all positive weights. Restore the \(X^+\) mode: both raw row Grams gain the same positive semidefinite summand, and the original full norm dominates the original partial norm. This preserves the forward comparison. Multiplying the certified squared ratios gives the claimed strict condition-number factor.

## Exact replay

Run the [forward checker](sixteen-letter-global-forward-modal-bound.js) and the [inverse checker](sixteen-letter-global-inverse-modal-bound.js) with the same six immutable source inputs, in this order:

1. [`sixteen-letter-eight-donor-actual-root-conditioning.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-actual-root-conditioning.js)
2. [`sixteen-letter-eight-donor-complementary-transpose.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-complementary-transpose.js)
3. [`sixteen-letter-eight-donor-integral-isomorphism.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-integral-isomorphism.js)
4. [`sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js)
5. [`sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js)
6. [`sixteen-letter-eight-donor-complementary-transpose.json`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64cb6fa3728cc608f0f2c832be97e3dc2bfac9a6/research/intrinsic-comparison/sixteen-letter-eight-donor-complementary-transpose.json)

The inverse checker independently obtains the exact old and repaired moments in both adjoint orientations. The forward checker regenerates candidate dyadic regions and probes, then requires exact source and target Rayleigh inequalities, contiguous interval cover, a full binary source-box partition, and exact endpoint Schur positivity. No floating-point singular-value estimate is used as a certificate.
