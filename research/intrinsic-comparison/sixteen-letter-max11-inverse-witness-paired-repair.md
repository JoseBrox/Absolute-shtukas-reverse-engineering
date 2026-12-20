# A marked paired step reduces the published inverse witness

**Result (F0.7a/F0.7b).** Keep the exact original signed marks, frozen companions and endpoint bases of the [max-11 marked isomorphism](sixteen-letter-eight-donor-complementary-transpose.md). A single additional paired strict correction preserves complementary transpose, both unit fourth-sector determinants, and the bound of 11 on raw entries. In the [root metric used for the published distortion certificate](sixteen-letter-eight-donor-actual-root-conditioning.md), it reduces the squared norm of the **same** inverse witness (target scalar row 127, normalized node 6, raw \(+e_{31}\)) at every positive scale. At the balanced scale the new squared norm is between 0.725 and 0.726 of the old one. The same repair also strictly decreases the inverse operator norm at the balanced scale. We do not compare the forward norm or the condition-number product.

## Exact paired step

Take the second and final pencil of the pinned complementary-transpose certificate, keeping its normalized source covector at node 0, raw coordinate 41. Form the target of an additional pencil from its original target vectors at zero-based indices \(1,3,4\), with multipliers \(-2,2,1\) respectively, **replacing** those entries' stored weights for this new step. As in the original construction subtract the true complementary adjoint of the resulting outer product. The existing two steps and their order remain unchanged. The determinant sensitivities on these three terms are \(-1307,-3420,4226\), and their indicated combination is zero, with the mixed terms zero. Independently the literal verifier recomputes the final two rank-90 fourth-sector determinants as \((1,1)\). It checks all 664,574 original marked pairings on 166 nonzero directed raw blocks. The actual change has 35 nonzero entries in the primitive endpoint bases, all of absolute value at most two, and rank at most two by its paired outer-product construction. No basis is changed.

## Exact witness quotient

For the squared norm of the original and modified inverse image of row 127, multiply by \(5\) and list coefficients in order \(a^{-1},1,a\):

| | \(a^{-1}\) | \(1\) | \(a\) |
| --- | ---: | ---: | ---: |
| Original | 992669956084572504688101450556182688162191246 | 1489844623614296995113340063232778921222789790 | 150196330854573756096805022102042099858975150 |
| Modified | 867321690493121155891049567586203975250104302 | 883733350149063793047373863909198314843660830 | 51303688044964927372349727963618137010640590 |

Eight times each new coefficient is less than seven times the corresponding old coefficient, so the squared ratio is \(<7/8\) for all \(a>0\) in the same reciprocal metric family. At \(a=10^{-1/5}\), the exact rational bracket \(6309/10000<a<6310/10000\) gives the sharper interval \((725/1000,726/1000)\). Equivalently the norm drops by about 15 percent on this scalar.

Run the [same deterministic conditioning replay](sixteen-letter-eight-donor-actual-root-conditioning.js) with `--paired-witness-step` inserted before the five pinned inputs. It checks the original hashes, adds the step in memory, verifies both determinant trails and the unchanged endpoint bases, reconstructs the new inverse with both integer products checked, and certifies the displayed ratio bounds. No new normalization or inverse witness is chosen.


## The inverse operator norm decreases

Write \(F\) for the original comparison and \(F_1\) for this same repaired comparison. For the balanced root metric, and throughout the rational bracket \(6309/10000<a<6310/10000\), the exact certificates give
\[
 \|F_1^{-1}\|_a < 6.68\cdot10^{22} < 7.4\cdot10^{22} < \|F^{-1}\|_a.
\]
Thus the inverse norm decreases by more than nine percent on the actual marked comparison, not just on a single test row. Neither the forward norm nor optimality among marked repairs is asserted.

For the upper bound, reconstruct each inverse in the original endpoint bases and check both integer products. The repaired squared Hilbert–Schmidt norm has coefficients
\[
 \left(
 \frac{127169631132380822559212172062386700784921307}{5},
 \frac{3004261469733638639625294314015815886095974379}{2},
 \frac{7929470092755252050058847857272947594134474456}{5},
 \frac{1359279920868493670625287879269668032296857365}{2},
 5628816719
 \right)
\]
in powers \(a^{-2},a^{-1},1,a,a^2\). Evaluate each term at the upper endpoint of its monotonic range. Their sum is bounded by the rational
\[
 \frac{177506757995808351423734989272701328270876021682850410892579}
      {39803481000000} < (6.68\cdot10^{22})^2.
\]
The operator norm is at most the Hilbert–Schmidt norm. The full comparison is an orthogonal direct sum of four isometric copies of the displayed quarter, so the operator norm bound does not pick up a factor of two.

For the original lower bound let \(I=F^{-1}\) on one quarter. In the row convention, form the rational test row
\[
 x=e_{127} I H_P(1) I^{\mathsf T} H_X(1)^{-1}.
\]
Scale away denominators. The metric at \(1\) is used only to *choose* this row; evaluate the quotient \(\|xI\|_{P,a}^2/\|x\|_{X,a}^2\) in the actual metric. Exact block Gram evaluation and the same rational bracket bound the quotient below by \((7.4\cdot10^{22})^2\). As a separate check, a test row on sixteen scalar coordinates, recorded verbatim in the replay, gives an original norm lower bound \(6.88\cdot10^{22}\), also above the repaired upper bound. The replay's marked checks, determinant, and endpoint-basis checks are unchanged.

## The condition number decreases even though the forward norm increases

At the balanced root scale the actual forward norms satisfy
\[
 49.91<\|F\|<49.93<49.97<\|F_1\|<49.99.
\]
Together with the inverse separation above this gives
\[
 \frac{\kappa(F_1)}{\kappa(F)}
  <\frac{4999\cdot668}{4991\cdot740}
  =\frac{3339332}{3693340}<\frac{181}{200}.
\]
Thus the condition number decreases by more than 9.5% for this particular repair. This compares the two literal marked maps, not an optimal comparison over all marked maps.

For the forward certificate put \(p=630957344\), \(q=10^9\), and test at \(a_0=p/q\). Exact fifth powers place the true balanced scale between \(p/q\) and \((p+1)/q\). In both endpoint metrics the fixed Gram blocks scale by powers \(-1,0,1\) of the parameter. Each endpoint quadratic form changes by at most the factor \(\eta=(p+1)/p\) in either direction, so the induced norm changes by at most \(\eta\), not \(\eta^2\).

For an upper threshold \(m\) at \(a_0\) form the exact symmetric matrix \(Q=m^2G_P-FG_XF^{\mathsf T}\), with the appropriate old or repaired \(F\). The replay proposes dyadic matrices \(L,R\) and verifies two inequalities over the rationals. With \(\delta\) the maximum row sum of \(|Q-LL^{\mathsf T}|\), they are \(\|RL-1\|_{\rm HS}<1/100\) and \(\delta\|R\|_{\rm HS}^2<9801/10000\). They imply \(\sigma_{\min}(L)\ge (1-\|RL-1\|_{\rm HS})/\|R\|_{\rm HS}\) and hence \(Q>0\). The thresholds at \(a_0\) are 49.92 and 49.98. Integral Rayleigh vectors certify the strict lower bounds after transfer to the true scale. Floating point proposes matrices and vectors only; BigInt residual and quadratic-form inequalities decide every assertion. The same marked replay certifies the four orthogonally transported quarters.

## The condition number improves on a closed interval of scales

For the same two marked maps and reciprocal root metrics, at **every** scale \(9/20\le ale2\) the repaired condition number is strictly less than \(99/100\) of the original. This is a uniform statement about the two maps, not a claim about a crossing, optimality, or any scale outside this interval.

The seven rational anchors below have strict upper bounds for the repaired forward norm, certified by the integer residual argument above at the exact given scales.

| Scale \(a\) | Upper bound |
| ---: | ---: |
| 0.45 | 59.20 |
| 0.50 | 55.90 |
| 0.60 | 51.20 |
| 0.70 | 48.10 |
| 0.90 | 44.40 |
| 1.80 | 44.30 |
| 2.00 | 45.40 |

In fixed orthonormal frames for the unscaled blocks, introducing \(a=e^t\) amounts to left and right multiplication of the matrix by diagonal powers of \(e^t\), with exponents equal to half the respective Gram exponents. At imaginary offsets the diagonal factors are unitary. Applying the three-lines theorem to scalar pairings with fixed unit vectors and taking the supremum proves log-convexity of the operator norm in \(t\). Thus on each closed cell between adjacent anchors, the larger adjacent upper bound is an upper bound throughout, including the cell interiors.

For any cell let \(U/100\) be that forward upper bound. Choose an original-forward integral test row for the cell, and use the fixed original-inverse test row from the balanced-scale certificate. Let \(N_F,D_F,N_I,D_I\) be their squared image and input norms, multiplied by \(5a\). The four polynomials have nonnegative integer coefficients and degree at most two. If \(L\) clears the denominators of the repaired squared inverse Hilbert–Schmidt Laurent polynomial, let \(H=L a^2\|F_1^{-1}\|_{\rm HS}^2\). It has nonnegative integer coefficients and degree at most four. The squared condition comparison follows on the cell from
\[
 99^2 L a^2 N_F(a)N_I(a) > U^2 D_F(a)D_I(a) H(a).
\]
Both polynomial sides are nondecreasing on the positive axis. On each of 512 closed equal subdivisions of each of the six cells, the replay evaluates the left polynomial at the left endpoint and the right polynomial at the right endpoint after clearing denominators to degree eight. All 3,072 strict comparisons pass. This controls all scales and both endpoints, not just sampled signs. The certificate uses the original forward rows proposed near \(0.45,0.55,0.60,0.90,1.40,1.90\), with exact Gram computations thereafter. The same pinned replay with `--paired-witness-step` checks the seven anchor certificates and the full interval.

## The small-scale leading condition ratio

For the same two marked maps, the ratio of their condition numbers has a limit as \(a\to0^+\), strictly between \(0.9347331926706295\) and \(0.9347331926706296\). This is an improvement of about 6.53% in the leading coefficient; it says nothing about a crossing or uniform behavior between this limit and the separately certified interval.

The fixed block frames have scale weights \(a^{\epsilon/2}\), with \(\epsilon\in\{-1,0,1\}\). Multiplying each weighted operator by \(a\) leaves only the block from exponent \(+1\) on the source to exponent \(-1\) on the target. For \(0<a\le1\), every omitted block is bounded in operator norm by its unscaled Hilbert–Schmidt norm times \(\sqrt a\); the orthogonal block decomposition gives the same order with the root-sum-square constant. Thus the four scaled norms converge to their leading block norms. The common forward block is identical for the two maps, nonzero and of rank 64 on one quarter. In the correction, the first arrow starts at a scalar source and its negative complementary adjoint ends at a scalar target, so neither changes this block. The replay checks all \(78\times240\) entries. The old and repaired inverse leading blocks \(C_0,C_1\) each have size \(48\times210\) and exact rank 30. The common forward factor cancels in the limiting ratio, leaving \(\|C_1\|/\|C_0\|\).

Let \(s_k\) be the exact leading Hilbert–Schmidt norm squared and \(l_k\) the squared Rayleigh lower bound on the same inverse block. With the constant root Gram matrices at scale 1, use the test vector obtained from coordinate row 376 by applying the leading block followed by its metric adjoint and clearing denominators. An independent test starts from row 360. For both tests the exact replay verifies
\[
 0\le (s_k-l_k)/s_k<10^{-38},\qquad
 (0.9347331926706295)^2< l_1/s_0
 \le \frac{\|C_1\|^2}{\|C_0\|^2}
 \le s_1/l_0<(0.9347331926706296)^2.
\]
The two Hilbert–Schmidt squares are \(145548616545838549823556707148815056797844157/5\) and \(127169631132380822559212172062386700784921307/5\), respectively. The narrow bracket is an exact sandwich, not an identification of the spectral and Hilbert–Schmidt norms. The four transported quarters are isometric, so the operator limits for the whole comparison agree with the quarter limits. Use the same pinned `--paired-witness-step` replay.

## The large-scale leading condition ratio

For the same marked maps the other limiting comparison is
\[
 0.60377833526<
 \lim_{a\to\infty}\frac{\kappa(F_1;a)}{\kappa(F;a)}
 <0.60377833530.
\]
The leading coefficient is therefore about 39.62% lower. This proves strict improvement for sufficiently large scales, not at every intermediate scale.

In the same fixed orthonormal block frames, the possible forward leading block from exponent \(-1\) to \(+1\) vanishes in both maps. The two next blocks, from dual to scalar and scalar to primal, both have weight \(a^{1/2}\) and agree literally between the two maps. Their sizes and ranks are \(210\times168\), rank 41, and \(168\times48\), rank 22. In particular the common forward leading factor is nonzero. Its norm is the larger of the two block norms; the exact Rayleigh square on the first is at least \(327302407/523104>625\), whereas the moment upper bound on the second is \(2032/5<625\).

The leading inverse block has weight \(a\) and runs from dual target to primal source. Each actual \(240\times78\) inverse block \(C\) has only 22 nonzero rows and exact rank 12. Dividing the operators by their respective leading weights makes all omitted terms \(O(a^{-1/2})\) in operator norm after normalization. Consequently the condition numbers grow as \(a^{3/2}\) times their leading coefficients, with common positive forward factor. It remains to compare the two inverse-block norms.

Use the constant Gram matrices at scale 1, multiplied by 5 at both ends (the factor cancels). Denote them by \(H_X,H_P\). If \(J\) is the set of nonzero rows of the inverse block, let \(N=C_J H_P C_J^{\mathsf T}\) and \(K=D(H_X^{-1})_{J,J}\) for a positive common denominator \(D\). The nonzero squared singular values of the weighted inverse block are the nonzero eigenvalues of \(KN/D\), which are nonnegative by similarity to a positive semidefinite symmetric matrix. For \(t_k=\operatorname{tr}((KN)^k)\), this gives
\[
 \frac{t_k}{D t_{k-1}}\le\|C\|^2\le\frac{\lceil t_k^{1/k}\rceil}{D}.
\]
At \(k=96\) the exact bounds for the old and repaired blocks yield the reported ratio. As a separate hostile check, an old-block Rayleigh row obtained from raw target row 236 and the repaired Hilbert–Schmidt upper bound already imply a strict ratio below \(13/16\). The four transported quarters are isometric, so their operator norms yield the same comparison on the original marked direct sum. The pinned `--paired-witness-step` replay checks both the exact cone statements and the moments.

## Uniform improvement on the entire large-scale ray

Together with the certified closed interval above, the same two marked maps now satisfy
\[
 \kappa(F_1;a)<0.99\,\kappa(F;a)\quad(a\ge9/20),\qquad
 \kappa(F_1;a)<0.96\,\kappa(F;a)\quad(a\ge4).
\]
This joins the finite interval to the large-scale regime. It is not a statement on every scale below \(9/20\), nor an optimum over all marked maps.

**Forward ray.** The function \(t\mapsto\log\|F_1(e^t)\|-t/2\) is convex by the block-weight argument above and has a finite limit at \(+\infty\) by the exact leading forward block. It is therefore nonincreasing: any positive secant slope would force growth beyond its finite limit. At \(a=2\) the existing upper anchor is 45.4 and at \(a=4\) a new exact anchor is 58.6. They give respective forward bounds \(45.4\sqrt{a/2}\) and \(58.6\sqrt{a/4}\) on their entire rays.

**Closed bridge.** On \([2,4]\) use the first forward bound and the repaired inverse Hilbert–Schmidt polynomial, with old norm lower bounds from exact Gram evaluations on two integer test rows per cell. In the notation above the squared comparison reduces to
\[
 2\cdot99^2 L a N_F(a)N_I(a)>4540^2 H(a)D_F(a)D_I(a).
\]
The six cells with endpoints \(2,2.25,2.5,2.75,3,3.5,4\) pass 3,072 exact closed mixed-endpoint comparisons. Independently all 54 full-cell Bernstein coefficients of the polynomial differences are positive. Positivity is thus certified throughout the bridge, not merely at anchors.

**Entire tail.** Write \(h_k\) for the nonnegative coefficients of the repaired inverse Hilbert–Schmidt square, \(k=-2,\ldots,2\). For a block-orthogonal sum the operator norm is at most the Frobenius norm of the matrix of individual block operator norms. Hence all terms below \(a^2\) can still use their Hilbert–Schmidt upper bound, while the top coefficient admits the sharper spectral upper \(\widehat h_2=3211000000\). Put \(E(a)=\sum_{k=-2}^1h_k a^{k-1}\), a nonincreasing function. Exact modal lower tests give \(\|F\|>27.5\sqrt a\), and old inverse lower bounds with squares \(\ell_1a\) and \(\ell_2 a^2\), for \(\ell_1=(4\cdot10^{22})^2\) and \(\ell_2=93000^2\). Comparing to the first inverse lower bound on \([4,M]\) gives squared inverse ratio at most \((E(4)+\widehat h_2M)/\ell_1\). On \([M,\infty)\), bounding the low terms using the first lower bound and the high term using the second gives \(E(M)/\ell_1+\widehat h_2/\ell_2\). Multiplying by the squared forward ratio upper \((58.6/(2\cdot27.5))^2\) yields strict squared bounds below \((24/25)^2\) in both ranges for \(M=10^6\). The exact replay also verifies a second cutoff \(M=1000\); neither cutoff presumes where any dominant inverse term crosses.

The same pinned `--paired-witness-step` replay checks all inequalities, with floating-point proposals restricted to the witnesses and dyadic factors, and all certification done by exact integers.


## Uniform improvement for every positive scale

The two **same** literal maps now satisfy
\[
  \boxed{\quad \kappa(F_1;a)<\frac{99}{100}\,\kappa(F;a)\quad\text{for every }a>0.\quad}
\]
The remaining gap below \(9/20\) is closed by two exact certificates. The sharper large-ray bound above still applies. These are condition-number comparisons, not a forward-norm improvement at every scale or an optimality statement.

**Small ray.** By block-weight log convexity, \(\log(a\|F_1(a)\|)\) is convex in \(\log a\). Its finite limit at \(-\infty\) follows from the same nonzero leading block as for \(F\); hence it is nondecreasing. At \(a=1/25\) the exact forward upper cut is 476. The old forward projection from exponent \(+1\) to exponent \(-1\) gives \(a\|F(a)\|>18.55\) on the whole ray. For the inverse take a fixed output test \(w\) in the \(-1\) sector of the primal-dual receiver, obtained by projecting an actual row of \(F^{-1}\). If \(H=5G\) denotes the unscaled Gram, the adjoint Rayleigh test gives the polynomial lower bound
\[
 a^2\|F^{-1}(a)\|^2
 \ \ge\ M(a)
 :=\sum_{\epsilon=-1}^1 a^{1-\epsilon}
 \frac{u_\epsilon H_{X,\epsilon}^{-1}u_\epsilon^{\mathsf T}}{wH_Pw^{\mathsf T}},
 \qquad u=wH_P(F^{-1})^{\mathsf T}.
\]
The exact replay uses two independent output rows, 376 and 360, and for each checks \(a^2\|F_1^{-1}(a)\|_{\rm HS}^2 < (24/25)^2M(a)\) on the entire interval, using mixed endpoints and Bernstein coefficients. Therefore the condition-number ratio on \(0<a\le1/25\) is less than \((476/25)(24/25)/18.55<0.98536\). The polynomial boundary at zero is used for certification only, not as a metric.

**Closed bridge.** Use right anchors \(.05,.07,.09,.12,.16,.22,.30,.375,.45\). If a right anchor \(p/1000\) has verified forward upper \(u/100\), monotonicity of \(a\|F_1(a)\|\) bounds the repaired forward norm by \(pu/(10^5a)\) on the whole preceding cell. The old forward and inverse test rows have their squared Gram quotients \(N_F/D_F,N_I/D_I\) with nonnegative quadratic numerator and denominator polynomials. Write \(H_0=L a^2\|F_1^{-1}(a)\|_{\rm HS}^2\), using a positive common denominator \(L\). The sufficient cleared inequality is
\[
 10^6\,99^2 L\,a^4N_F(a)N_I(a)>(pu)^2H_0(a)D_F(a)D_I(a).
\]
There are 4,608 exact mixed-endpoint comparisons and 81 independent positive Bernstein coefficients, with all closed endpoints included. The upper endpoint \(9/20\) joins the certified ray without a gap. As in earlier replays, floating approximations only propose integer test rows; all comparisons are exact.


## A four-parameter sector apart from the reciprocal ray

**Substantial independent metric extension.** Give the same physical modes \((-,0,+)\) of the actual source \(P\) and target \(X\) separate Gram weights
\[
 (\lambda_P,1,\mu_P),\qquad(\lambda_X,1,\mu_X).
\]
Throughout the unbounded sector \(\lambda_P,\lambda_X\ge144\) and \(\mu_P\ge144\lambda_P,\ \mu_X\ge144\lambda_X\), the same marked maps satisfy
\[
 \frac{\kappa(F_1)}{\kappa(F)}<\frac{72127}{76320}<0.95.
\]
There are no restrictions relating the two endpoints beyond these inequalities. In particular this is disjoint from the reciprocal one-parameter family. Arbitrary independent weights are not settled.

Normalize the weighted forward operator by \(\sqrt{\mu_X}\), and normalize both inverse operators by \(\sqrt{\mu_P}\). In either normalization the scalar-to-primal block is unchanged by the weights. Every other block has coefficient at most \(1/12\): either its non-primal output weight is at most \(\mu_{\rm target}/144\), or its nonscalar input weight is at least 144. Block orthogonality then attenuates the unscaled Hilbert–Schmidt norm of each remainder by at least this factor. The four physical quarters transport isometrically within each mode, so one-quarter operator comparisons yield the same result for the full marked direct sum.

The exact replay gives strict old scalar-to-primal lower norm cuts \(20\) (forward) and \(1.59\cdot10^{22}\) (inverse). The forward block is identical for the repaired map; the **difference** of the whole forward maps has unscaled Hilbert–Schmidt square \(75<9^2\), supported in 25 Gram-block contributions and absent on the selected block. The repaired inverse has selected Hilbert–Schmidt norm less than \(0.94\cdot10^{22}\) and unscaled remainder norm less than \(6.1\cdot10^{22}\). Projection gives the old lower norms; the triangle inequality gives the repaired upper ratios \(1+9/(12\cdot20)=83/80\) forward and \((0.94+6.1/12)/1.59=869/954\) inverse. Their product is the stated bound.

The old lower cuts are verified by the ratio of exact consecutive trace moments of the compressed square at orders 8 and 7, and checked again by independent row-adjoint Rayleigh tests from rows 18 and 127. The positive-semidefinite compression is similar to \(C^\mathsf T C H/5\) for the corresponding unscaled output Gram \(H\), since the input sector has unscaled Gram \(5I\). The pinned conditioning replay reuses exactly the same maps, basis, Gram blocks, and integer inverses as the reciprocal comparison.


## All strict mode orderings and separated independent weights

**Result (substantial, scoped).** The ratio of repaired to old condition numbers has a limit below one along **every** independent power ray on which the three exponents are strictly ordered at each endpoint. Unlike the preceding sector, this conclusion allows all source and target orderings. At finite scales, the improvement is certified whenever every adjacent sorted weight ratio at both endpoints is at least \(10^{40}\), or at least \(10^8\) when the inverse's extreme block is not \(X^-\to P^+\). No claim is made for independent weights in the remaining tie regions.

Write the squared-norm sector weights as \(w_i\) on \(P\) and \(v_j\) on \(X\). The forward block \(i\to j\) is scaled by \(\sqrt{v_j/w_i}\). The inverse uses the opposite endpoint roles. Exact Rayleigh lower bounds and repaired Hilbert–Schmidt upper bounds give each of the nine inverse block norm ratios below \(0.936\). Each of the eight nonzero forward block ratios is below \(1.02\): five blocks are literally unchanged, and the other three pass exact positive-definite upper tests and integral Rayleigh lower tests. The ninth block \(-\to+\) is identically zero for both maps. The whole repaired unscaled Hilbert–Schmidt norms are less than \(151\) forward and \(6.2\cdot10^{22}\) inverse. Each old nonzero forward block has norm above \(17\); each old inverse block has norm above \(90000\), and all but \(X^-\to P^+\) exceed \(2\cdot10^{21}\).

For a nonzero extreme-to-extreme block, every other block amplitude is at most \(s/\sqrt K\), where \(s\) is the extreme amplitude and \(K\) is the minimum adjacent sorted weight ratio at either endpoint. If the forward extreme block is absent, retain the two candidates from the smallest input weight to the second-largest output and the second-smallest input to the largest output. Every other supported amplitude is at most \(\max(s_1,s_2)/\sqrt K\). The two retained blocks have disjoint domains and ranges and are unchanged, so their joint norm is their maximum, even if they tie. This maximum is at most the old whole forward norm: the larger block alone is a projection lower bound. Thus no estimate separately maximizes incompatible entries of the matrix.

The ratios of total operator norms satisfy
\[
  \frac{\|F_1\|}{\|F\|}<1.02+\frac{151}{17\sqrt K},\qquad
  \frac{\|F_1^{-1}\|}{\|F^{-1}\|}<0.936+\frac{6.2\cdot10^{22}}{L\sqrt K},
\]
where \(L=90000\), or \(2\cdot10^{21}\) if the inverse extreme is not the indicated exception. The products are below \(0.963\) at \(K=10^{40}\) and below \(0.960\) at \(K=10^8\) in the nonexceptional case. On strict power rays \(K\) tends to infinity. After dividing by their largest supported amplitude, the forward and inverse representations converge to their nonzero leading block or blocks, since amplitude quotients are powers of the ray parameter times constants. Thus the condition ratio itself has a limit, at most \(0.95472\), including ties between the two forward fallback blocks. Exact dyadic positive-definite certificates at two precisions and independently seeded integer Rayleigh rows check the modal cuts. Numerical searches near weight ties were exploratory only.

## One tied endpoint, with whole two-block operators

**Substantial exact tie extension.** Along an independent power ray where exactly one endpoint has an adjacent tie of exponents and the other endpoint's exponents are strictly ordered, the limiting repaired-to-old condition ratio is strictly below \(1989/2000=0.9945\). The two equal exponents can have arbitrary positive prefactors. Finite near-ties and simultaneous endpoint ties are not covered by this statement.

At a source-minimum or target-maximum tie, the forward leading operator has two blocks with a common domain or a common range, and the inverse leader is a singleton. A source-maximum or target-minimum tie reverses these roles. The only possible missing extreme is the identically zero forward \(-\to+\) block. In that case the forward fallback is either the usual two orthogonal contenders or a common two-block operator and a singleton on disjoint domain and range. The lower-output/higher-input cross term cannot have the same leading exponent. All of these fallback blocks are unchanged, so their entire leading operator is unchanged, including when competitors tie. A genuinely shared domain or range is **not** estimated by the maximum of individual block norms.

For a shared-domain operator the squared numerator is the sum of output-Gram squares, with the input Gram as denominator. For a shared-range operator use its adjoint: its squared numerator uses the inverse input Grams, with the inverse shared-output Gram as denominator. After harmless block normalization, either case has a common positive Gram \(G\) and an affine numerator \(Q(\theta)\), where the closed interval \(0\le\theta\le1\) covers all relative positive prefactors and the pure-block endpoints.

On each certified cell choose an integer vector \(x\) and write \(\ell(\theta)=x^{\mathsf T}Q_{\mathrm{old}}(\theta)x/(x^{\mathsf T}Gx)\). Check the strict matrix inequality
\[
 c^2\ell(\theta)G-Q_{\mathrm{new}}(\theta)\succ0
\]
at both endpoints by exact integer residual bounds on dyadic factors. The matrix is affine for this fixed \(x\), so positivity on the whole cell follows from convexity. Any excluded directions are entire orthogonal Gram components on which both old and new positive semidefinite forms vanish; they cannot change either norm. Floating-point candidates supply no proof inequalities.

The exact replay covers all 18 forward two-block operators (8 literal identities, 10 strict certificates with \(c=17/16\)) and all 18 inverse two-block operators (with \(c=39/40\)). Strict certificates include both pure-block endpoints; unchanged operators already have ratio one. The preceding singleton bounds give
\[
  (17/16)\cdot0.936=(39/40)\cdot1.02=1989/2000 .
\]
This covers all actual leading cases with exactly one tied endpoint and establishes the claimed limit via convergence after leading-amplitude normalization.

## Simultaneous ties led by a whole forward rectangle

**Substantial exact tie extension.** Suppose a power ray ties the two **minimum** source exponents and the two **maximum** target exponents, with the remaining exponent at each endpoint strict. For all nine choices of tied mode pairs and arbitrary positive prefactors, the limiting condition ratio is strictly below \(1989/2000\). The forward leading operator is a whole \(2\times2\) rectangle of modes; the inverse leader is the singleton with both complementary modes. The inverse-rectangle regime is treated separately below; these statements do not cover all other ties or finite near-ties.

Seven forward rectangles admit an exact perturbation bound. For each changed block, divide its unscaled difference Hilbert–Schmidt square by the old squared block norm lower bound, then sum over the rectangle. Every weighted old block norm is a lower bound for the weighted old full norm. Therefore the sum bounds the squared ratio of the weighted difference Hilbert–Schmidt norm to the old full operator norm. The triangle inequality and the **specific** inverse singleton certificate give the required product in each case. The changed block squares are 24, 45, and 6 for \(0\to-\), \(0\to0\), and \(+\to0\), respectively. The unchanged and zero pure-block corners require no strict estimate on a zero-to-zero operator.

The other two rectangles, \(P^{0,+}\to X^{-,0}\) and \(P^{0,+}\to X^{-,+}\), need a whole-operator certificate. Write \(S,T\) for the nonnegative squared amplitudes, constant on each of the two source and target modal pieces, as affine functions on \([0,1]^2\). For fixed test vectors \(x,y\), set \(N=x^{\mathsf T}S C T y\) for the old operator block \(C\) and \(D=(x^{\mathsf T}S G x)(y^{\mathsf T}T H^{-1}y)\) in the two endpoint Grams. The old squared norm is at least \(N^2/D\) wherever \(D>0\). Completing the square gives the useful bilinear lower function \(2kN-k^2D\) with constant \(k\) on each cell, also valid at zero corners since there \(N=0\). The new squared norm is separately convex in the two parameters, by the maximum-Rayleigh formula for the operator and its adjoint. Hence on each closed cell it is bounded by the bilinear interpolation of its four corner values.

The exact replay chooses fixed integer test vectors and \(k\) per cell, and checks strict positive-definite inequalities at every accepted corner, on the true supported source space at pure endpoints. This certifies the forward ratio \(<17/16\) on each whole rectangle, not merely on its constituents or at numerical samples. The two inverse singletons satisfy the exact \(0.936\) ratio bound, and their product is \(1989/2000\). The dominant rectangles and inverse singleton are nonzero for positive prefactors, giving the limiting comparison by normalization and convergence as lower exponents vanish.

## Simultaneous ties led by the inverse rectangle

**Result (outstanding, scoped).** The inverse-led counterpart also improves the leading condition ratio strictly below \(1989/2000\). This holds for all nine choices of the two tied endpoint pairs, with arbitrary positive fixed prefactors on the original placed metrics and the same literal paired step. It is not a result about finite near-ties or general placed metrics.

Whiten the two endpoint Grams and write \(R_i(t)\) for the \(i\)-th of the two inverse source row pieces (row-vector convention), with the two inverse target column amplitudes squared given by \(t=(t_0,t_1)\). Put \(A_i=R_iR_i^*\), and use primes for the repaired map. The source row pieces have squared amplitudes \(s_0,s_1\). The squared old norm is at least
\[
 L=\max_i s_i\frac{\operatorname{tr}(A_i^2)}{\operatorname{tr}(A_i)},
\]
since every row operator is a compression, and the ratio of the two traces is at most the largest eigenvalue of a positive Gram. For the six rectangles whose inverse source pair contains the negative mode, let \(c=39/40\). The checker verifies coefficientwise strict positivity of
\[
 p_i=c^2\operatorname{tr}(A_i^2)
      -\operatorname{tr}(A_i)\operatorname{tr}(A'_i),\qquad
 p_0p_1-\operatorname{tr}(A_0)\operatorname{tr}(A_1)
                    \|R'_0R_1'^*\|_{\rm HS}^2 .
\]
Therefore the two diagonal slacks in \(c^2LI-A'\) are bounded below by \(s_i p_i/\operatorname{tr}(A_i)>0\); their product strictly exceeds the squared norm of the off-diagonal block, bounded by its Hilbert–Schmidt square \(s_0s_1\|R'_0R_1'^*\|_{\rm HS}^2\). The two-by-two positive-definite criterion bounds the new squared norm by \(c^2L\), strictly.

For the other three rectangles use the entire weighted Gram \(A\). The analogous coefficientwise certificate is
\[
 c^2\operatorname{tr}(A^2)-\operatorname{tr}(A)\operatorname{tr}(A')>0.
\]
Here the old trace ratio supplies the lower bound and the new trace supplies the upper bound. Both calculations were performed on exact modal products; whitening is used only to justify the inequalities. The replay clears denominators and verifies each trace coefficient twice, using source-side and target-adjoint formulas, and checks 93 strict polynomial coefficients in total.

In every nonzero complementary forward singleton the ratio is less than \(51/50\) or the block is unchanged. For the only identically zero complementary block the forward fallback uses unchanged blocks; the full leading fallback is unchanged, even when its contenders tie. The product of the bounds is \((39/40)(51/50)=1989/2000\). The limiting comparison follows by scaling out the leading powers with the specified positive prefactors; no estimate on the speed of separation is asserted.

## Explicit finite neighborhoods of the inverse-led ties

**Result (outstanding, scoped).** The inverse-led rectangles admit a finite neighborhood, not just a limiting comparison. Let \(a\) be the retained pair of low-\(X\) modes and \(b\) the retained pair of high-\(P\) modes, and let \(x,p\) be their respective omitted modes. All six weights are positive Gram weights, not square-root amplitudes. Define
\[
  \epsilon_P=\frac{w(P_p)}{\min_{j\in b}w(P_j)},\qquad
  \epsilon_X=\frac{\max_{i\in a}w(X_i)}{w(X_x)}.
\]
If both are at most \(1/1000\), the actual finite repaired-to-old condition ratio is less than \(499/500\) in all nine cases. There is no restriction on the ratio within either retained pair. The exact casewise common caps in the order \((-,0),(-,+),(0,+)\) for both pairs are:

| \(a\backslash b\) | \((-,0)\) | \((-,+)\) | \((0,+)\) |
| --- | ---: | ---: | ---: |
| \((-,0)\) | \(1/25\) | \(1/200\) | \(1/1000\) |
| \((-,+)\) | \(1/400\) | \(1/800\) | \(1/250\) |
| \((0,+)\) | \(1/60\) | \(1/70\) | \(1/10\) |

For the inverse, denote by \(L_I(i,j)\) the largest recorded squared old Rayleigh lower bound on mode block \((i,j)\), and let \(U_I(i,j)\) be the new squared Hilbert–Schmidt upper bound on that same block, with pure weights removed. Let \(c\) be the exact retained inverse ratio bound certified by the moment inequalities above; the checker uses respective numerators \(938,945,945;936,945,945;936,936,796\) over 1000. Split the operator into the retained block and its three omitted slabs. The block norm inequality bounds the square of the norm by the sum of the squared norms of the four blocks. Each omitted block can be compared to an old retained block sharing an endpoint, so the weights in that retained endpoint cancel, irrespective of how unbalanced the pair is. This gives
\[
 c^2+\epsilon_P\sum_{i\in a}\frac{U_I(i,p)}{\max_{j\in b}L_I(i,j)}
 +\epsilon_X\sum_{j\in b}\frac{U_I(x,j)}{\max_{i\in a}L_I(i,j)}
 +\epsilon_P\epsilon_X\frac{U_I(x,p)}{\max_{i\in a,j\in b}L_I(i,j)}
\]
as an upper bound for the squared inverse ratio. The omitted forward slabs are similarly bounded using the squared new block-operator caps and the squared old lower bound at \((p,x)\). If that singleton is unchanged, its contribution is one.

In the missing-\((-,+)\) forward corner, the \(2\times2\) macroblock matrix has the form \(\begin{bmatrix}0&B\\ C&D\end{bmatrix}\). The row and column stars \(B,C\) are literally unchanged, and the norm of the matrix with \(D=0\) is \(\max(\|B\|,\|C\|)\), at most the old whole norm. Compare each block of \(D\) with both unchanged stars at its shared endpoints and use the minimum of the two squared bounds. Their sum \(q\) bounds \(\|D\|^2/\|F_{\rm old}\|^2\), so the forward ratio is at most \(1+\sqrt q\). The replay proves the final bound by rational inequalities: for squared inverse envelope \(i^2\) and proposed condition bound \(R\), check \(R^2/i^2-1-q>0\) and its square \(>4q\). In all other cases it multiplies the rational squared envelopes.

This corner also has a wider, separate finite region: \(\epsilon_P,\epsilon_X\le1/100\) and \(10^{-30}\le w(P_+)/w(P_0)\le10^{30}\) give ratio \(<97/100\). Here the retained inverse moment proof uses \(c=411/500\) on the indicated positive sector: the homogeneous coefficient substitution with rays \((10^{30},1)\) and \((1,10^{30})\) certifies the strengthened inequalities throughout it. Both source-side and target-adjoint checks reproduce the finite receipts from the same five pinned blobs. These conclusions concern the nine inverse-led finite neighborhoods on the fixed map; they do not prove the forward-led finite statement or global optimality.
