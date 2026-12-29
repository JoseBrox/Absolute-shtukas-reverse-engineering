# CP397: the Frobenius degree jump does not commute with the generic shear

The [finite-range symmetric-power model][bounded] can be calibrated in one bounded period range. To carry its fixed-cap periodicity to higher periods without charging an early profile again, a natural attempt is to increase the symmetric degree by a factor of seven along the clock. The quotient–remainder law for geometric occupancies does give the desired probability coupling. It does **not** give a generic arithmetic transport intertwining even the simplest literal source shear.

The obstruction below is a statement about ordinary symmetric modules and exact diagonal covariance, not a no-go for arbitrary graded or arity-one lifts of CP397.

## 1. The probability coupling and the generic error

Let \(J'\) have geometric law \(\Pr(J'=j)=(1-q)q^j\), \(0<q<1\). The quotient and remainder in \(J'=7J+R\), \(0\le R<7\), are independent, with \(J\) geometric of parameter \(q^7\) and \(R\) of mass proportional to \(q^r\). Thus a monomial occupation can be scaled by seven without inventing a new random specimen. But the naive packing
\[
  x^j y^{d-j}\longmapsto x^{7j}y^{7(d-j)}
\]
does not commute with the generic shear \(x\mapsto x+y\) on two independent coordinates of the original specimen. Over residue characteristic seven it does, by Frobenius. In characteristic zero, for every \(j>0\) the image of the sheared packed monomial has the forbidden \(x\)-degree \(7j-1\) with coefficient \(7j\). Ordered by highest remaining forbidden degree, these errors are independent. In fact the packed subspace and its shear meet only in \(\langle y^{7d}\rangle\): a nonzero highest \(x\)-degree \(7j\) in a packed polynomial produces a nonzero coefficient at \(7j-1\) after shear, and no lower packed degree can cancel it. The error concerns nearly the entire generic rank, even though its coefficients vanish in the first cap.

This shear is not an optional additional symmetry. On actual jointly uniform primitive CP397 specimens \(V,W\), with a common supported profile, the source [change of variables][shear] identifies the combined filtration for \(V,W\) with that for \(V+W,W\). The old signed raw chart is unchanged in this test. Reindexing degrees or quotient–remainder symbols is not a substitute for that generic identity.

## 2. Arbitrary equivariant corrections still incur a large rank error

Let \(K\) be characteristic zero and \(r\ge2\) a fixed raw frame dimension. Allow arbitrary finite multiplicity spaces \(P,Q\) on which raw dilations and shears act trivially. Consider a \(K\)-linear map
\[
 T:P\otimes\operatorname{Sym}^d K^r\longrightarrow Q\otimes\operatorname{Sym}^{d'} K^r,
 \qquad d'>d ,
\]
which is exactly equivariant for the determinant-one diagonal torus of the same raw frame. Determinant twists do not change this hypothesis. The source monomial of weight \(\alpha\) can map only to the target monomial of weight
\[
       \alpha+k{\bf1},\qquad k=(d'-d)/r .
\]
Indeed two characters agree on that torus only when their exponent vectors differ by a constant vector. If \(k\) is not integral, \(T=0\). Suppose \(k\) is a positive integer and let \(g\) be \(x\mapsto x+y\), fixing the other frame coordinates. Then
\[
 \operatorname{rank}(gT-Tg)\ \ge\
       \min\!\left(1,\frac{k}{d+1}\right)\operatorname{rank}T .      \tag{1}
\]
To see this, fix the exponents of all coordinates other than \(x,y\). Let \(t\le d\) be the remaining \(x,y\)-degree. In this stratum the map is arbitrary from the input multiplicity at a monomial of \(x\)-degree \(j\) to the target multiplicity at degree \(j+k\); write it \(T_j\). After projecting to output degrees \(\ell<k\), \(Tg\) vanishes. The \(\ell\)-th projected component of \(gT\) on column \(j\) is \(\binom{j+k}{\ell}T_j\). Select up to \(k\) nonzero columns of largest \(\operatorname{rank}T_j\). In the first as many rows the scalar matrix of binomial coefficients is nonsingular: polynomials \(\binom{X}{\ell}\) form a triangular monic-up-to-unit basis of consecutive degrees, evaluated at distinct \(X=j+k\). Tensoring this scalar inverse with the common output multiplicity space shows the projected error has rank at least the sum of the selected ranks. The largest ranks supply at least \(\min(1,k/(t+1))\sum_j\operatorname{rank}T_j\). The same shear preserves each outside-exponent stratum, and the shifted outside weights remain distinct in the target, so their error ranks add. This proves (1).

In particular for \(d'/d\to7\) the relative rank error is bounded away from zero at fixed \(r\) (asymptotically at least \(\min(1,6/r)\)), even allowing arbitrary coefficient corrections inside each allowed weight space, arbitrary trivial multiplicities, or coefficients divisible by high powers of seven. At \(r=2\), for the degree jump \(7d\) it gives full relative error. A nonzero approximately shear-equivariant transfer of this type cannot become exact simply by raising the degree or by pushing the error into a finite prime cap.

The hypotheses matter. Exact torus covariance is used before the shear, the raw frame rank is fixed in the asymptotic conclusion, and the multiplicities carry no compensating nontrivial action. This does not exclude transfers built from more than ordinary symmetric degree, moving auxiliary representations, approximate torus covariance, or constructions not based on a transfer between individual degree spaces. It also does not identify any arithmetic cost in the source height normalization. What remains to be constructed is a coherent period change that respects the signed cofinal prime data **and** the actual generic change of variables, not just the geometric occupancy distribution.


## 3. Twisting the generic torus by seven does not fix the transfer

There is a separate rank test for a proposed Frobenius-twisted covariance map. In this test, do **not** assume the exact ordinary torus covariance of §2. Let \(D=\operatorname{diag}(3,1/3,1,\ldots,1)\) on the literal raw frame and \(U(t)\) the same unipotent shear with parameter \(t\). Suppose the transfer has rank defect at most \(r_U\) in intertwining \(U(1)\) with \(U(1)\), and at most \(r_D\) in intertwining source \(D\) with target \(D^7\). The identity \(DU(1)D^{-1}=U(9)\) gives two estimates: intertwining \(U(9)=U(1)^9\) costs at most \(9r_U\), whereas conjugating the target by \(D^7\) costs at most \(2r_D+r_U\) and gives target \(U(3^{14})\). Thus
\[
  \operatorname{rank}\big((U(3^{14}-9)-1)T\big)\le 2r_D+10r_U.
\]
At a nonzero parameter the fixed space of the characteristic-zero shear in ordinary \(\operatorname{Sym}^{d'} K^r\) consists exactly of the polynomials independent of the moved variable. Its dimension as a fraction of the full target is \((r-1)/(d'+r-1)\) at each common multiplicity. Therefore
\[
   \operatorname{rank}T\le \dim(\text{target fixed space})+2r_D+10r_U .
\]
For fixed \(r\), growing target degree and transfers of rank comparable to the target, two small normalized generator defects are impossible. This does not obstruct the actual field conjugation of the CP397 specimen: it fixes the rational shear parameter, and no seventh-power torus action is required of that raw involution. It concerns a purported generic lift of the characteristic-seven degree/torus twist, not the known semilinear action at the prime.

An [exact rank replay][replay] checks the projected binomial blocks for distinct multiplicity ranges and the characteristic-zero versus mod-seven packing discrepancy. The rank arguments above are by direct algebra, not Lean formalizations.

[replay]: ../../computations/support/cp397-degree-transfer-shear.js

[bounded]: cp397-symmetric-occupation-rees.md
[shear]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L430-L455

## 4. Nonlinear resets on one common occupation carrier

There is a second, independent cost obstruction which does not assume a linear or constant occupation scale. Work in a common ordinary symmetric carrier with arbitrary degree/copy multiplicities; write \(D\) for the degree and copy, of degree \(N=N(D)\). On it the monomial occupations are uniform compositions conditional on \(D\), hence exchangeable in a primitive basis. Suppose a proposed model of the normalized one-digit period ladder uses monotone jumps \(F_e(D,J)\), \(J\) the occupation of its marked primitive direction, with total squared norm tending to one. The following test assumes:

1. Matched periods have the same reduced marked line in these same degree blocks and their actual local pairing tends to one (as in the [source period ladder][ladder]). Hence the pairing sandwich implies that \(\|F_e-F_0\|_2\to0\) on the shared occupation law for each fixed \(e\).
2. At the early period, \(k\ge2\) independent primitive input directions have the same conditional laws and their generic pairwise crosses tend to zero; they can be placed in one primitive frame.
3. The actual Rees lattice of the right probe \(B_e F_e\) is invariant under the literal cap-preserving representative change \(u\mapsto u+7^m v\), with fixed \(m>0\). The source admits unbounded fixed \(B_e\) in this test: for unit-normalized band profiles on the ladder, take \(B_e=7^e\sqrt{\log(8/7)}\) under the one-digit stairs, with the same \(7^4\)-uniform sample and fixed \(m=4\). Assume the relevant largest degree is subexponential in \(h\) (or the weighted rounding error below tends to zero).

These are assertions about one proposed occupation implementation, not deductions from a successful scalar comparison in some other model. By condition 2 and conditional Jensen, \(\mathbb E[(\mathbb E[F_0\mid D])^2]\le1/k+o(1)\), applying Jensen to the mean of the \(k\) actual independent probes. Condition 1 then gives
\[
           \mathbb E\operatorname{Cov}(F_0,F_e\mid D)
                     \ge 1-\frac1k-o(1).
\]
For \(i\le j\), expand the transformed monomial of occupation \(j\). The \(i\)-occupation term has coefficient \(7^{m(j-i)}\binom ji\). Literal Rees invariance therefore forces
\[
  0\le F_e(D,j)-F_e(D,i)
      \le \frac{m(j-i)+v_7\binom ji+1}{h B_e}.
\]
The extra one is the floor error. By Legendre's formula the binomial valuation is at most \(\lfloor\log_7 N\rfloor\) when \(N\ge1\) (there is no nontrivial inequality at \(N=0\)). Write \(\eta_e(D)=(\lfloor\log_7 \max(N,1)\rfloor+1)/(hB_e)\). For two independent conditional copies of \(J\), the covariance identity as one half the expectation of the product of differences, and monotonicity of \(F_0\), give
\[
 \operatorname{Cov}(F_0,F_e\mid D)
 \le \frac{m}{h B_e}\operatorname{Cov}(F_0,J\mid D)
      +\eta_e(D)\sqrt{\operatorname{Var}(F_0\mid D)} .
\]
Under condition 3 the last term tends to zero after averaging. Thus the **early** occupation charge satisfies
\[
   \frac1h\mathbb E\operatorname{Cov}(F_0,J\mid D)
               \ \ge\ \frac{B_e}{m}\left(1-\frac1k-o(1)\right).
\]
Since \(e\) is arbitrary, this charge cannot remain bounded on a common carrier satisfying all three conditions. The estimate allows nonlinear monotone resets and different degree/copy jumps, and does not compare a small error in the transported score to an unbounded occupation by an invalid Cauchy–Schwarz argument.

There is an exact Archimedean meaning as a **relative** metric charge. In the actual adapted base frame change one auxiliary Hermitian norm by multiplying the marked direction length by \(\exp(\sigma)\) and each of the other directions by \(\exp(-\sigma/(r-1))\), leaving the determinant unchanged. The factorial factors in the ordinary symmetric-power monomial norms agree in the two metrics and cancel in their difference. Exchangeability and \(\sum_iJ_i=N\) give the entire measured height difference divided by \(h\) as \(\sigma r/(r-1)\) times the left-hand charge. The two measured costs cannot both stay bounded. This does **not** by itself claim their absolute height in either one fixed metric, cancellation of monomial factorial terms for nonlinear \(F_0\), or equality with the source \(H_\Lambda\). Cross-degree transports without shared residue occupations are outside this bound.

[ladder]: cp397-odd-quotient-flags.md#6-a-coherent-period-ladder-obstructs-a-fixed-euclidean-gram-chart

## 5. Intrinsic integral carry lattices at subexponential degrees

There is a basis-independent integral way to record the characteristic-seven carries, unlike taking the packed monomial subspace in §1. It is also too small a change to alter the normalized pairings in the bounded-degree regime of the earlier construction.

Write \(\Lambda=\operatorname{Sym}^N_R R^r\) over the actual DVR at 7. The ideals \((7,X_1^{7^j},\ldots,X_r^{7^j})\) are stable under integral changes of basis, by the characteristic-seven freshman's dream. In degree \(N\), sufficiently high powers of such an ideal, divided by their common power of 7, give the lattice with monomial exponents
\[
  \Gamma_j=\sum_\alpha 7^{-Q_j(\alpha)}R X^\alpha,\qquad
  Q_j(\alpha)=\sum_i\left\lfloor\frac{\alpha_i}{7^j}\right\rfloor .
\]
Indeed, in an ideal power of exponent \(t\ge\lfloor N/7^j\rfloor\), the \(X^\alpha\) coefficient of least valuation uses \(Q_j(\alpha)\) of the nonconstant generators, and \(t-Q_j(\alpha)\) copies of 7. Normalize by the common scalar \(7^{q_j}\), \(q_j=\lfloor N/7^j\rfloor\); the interleaving depth is at most \(r-1\), since \(0\le q_j-Q_j(\alpha)\le r-1\).

One may combine any subset of the levels once each. The combined monomial exponent is \(-\sum_jQ_j(\alpha)\), and normalization by \(7^{\sum_jq_j}\) gives interleaving depth at most \((r-1)\lfloor\log_7 N\rfloor\) for \(N\ge1\). This combined lattice is also stable under integral changes of basis: a multinomial term with nonnegative flow matrix \(A\), row masses \(\alpha\) and column masses \(\beta\), has valuation
\[
    \sum_{j\ge1}\big(Q_j(\alpha)-Q_j(A)\big).
\]
Here \(Q_j(A)\) sums the floors of the individual entries; at each level it is at most both the row and column floor sums. In particular the valuation covers \(\sum_{j\ {\rm selected}}(Q_j(\alpha)-Q_j(\beta))\), as required for lattice inclusion. Taking all levels gives the ordinary divided-power lattice up to \(7\)-adic units, by Legendre's formula. Arbitrarily repeated weighted levels are not included in this stability assertion.

This is a pairing-level estimate, not just determinant proximity. After undoing the harmless scalar, suppose \(\Lambda\subseteq\Gamma\subseteq7^{-s}\Lambda\). The same inclusions hold after either actual real Rees move, by applying the inclusions on all step intersections and summing their shifts. On the quotient of any nested pair of left flag steps the relative index of the two induced lattices is between zero and \(s\) times the quotient rank, both before and after the move. Thus its change in the signed Rees pairing is at most \(s\) times the rank times the absolute left jump. Common scalars cancel from the moved-versus-unmoved quotient. For a finite direct sum of degree slices with normalized rank, the error after division by \(h\) is bounded by the maximum \(s/h\) times the rank-averaged absolute left jump. At fixed \(r\), subexponential maximum degree, and bounded normalized left norm, this goes to zero. This applies in particular to the \(N\le h^2\) construction; replacing the ordinary lattice by these coherent carry lattices or divided powers does not change its limiting pairing. It does not rule out a genuinely different cross-degree transport or a change of filtration jumps, and does not use a general height bound for those other constructions.

## 6. Approximate generic shear forces affine occupation scores

The bounded-period degree model uses a linear occupation jump. In the fixed-degree **ordinary** symmetric carrier there is also a rigidity statement for genuinely nonlinear attempts to change that score. Let \(r\ge3\), let \(J,K\) be the first two occupancies in a uniform weak composition of \(N\) into \(r\) slots, and let \(f\) be a monotone jump as a function of one occupation. Give the combined filtration the monomial weight \(f(J)+f(K)\); it is the ordinary cone sum of the two flags in their common frame. Let \(g\) be the actual generic unit shear of the first two variables. Then, in the normalized generic filtration metric for this degree,
\[
 d^2(F,gF)\ \ge\ \tfrac14\inf_{\lambda,\eta}\mathbb E[(f(J)-\lambda J-\eta)^2].
                                                               \tag{2}
\]
The bound is uniform in \(N\) and \(r\ge3\). It allows arbitrary degree/copy weights by averaging the right side. It says nothing about a shear that also mixes different degree carriers.

Here is the displacement part. Hold all spectator exponents fixed, so the active total is \(t=J+K\) and the weights \(w_j=f(j)+f(t-j)\), \(0\le j\le t\), are symmetric under \(j\leftrightarrow t-j\). The shear matrix in this stratum is Pascal. Between any two disjoint symmetric row and column sets its rank is at least half the smaller cardinality: choose the lower half of the rows and the upper half of the columns, including the center on whichever set contains it if needed. Pairing these in increasing order gives row indices no larger than their paired column indices; the corresponding Pascal minor is strictly positive in characteristic zero (the binomial path determinant, with a nonintersecting family for this order). The disjoint symmetric sets used below cannot both contain the center.

Let \(m\) be a median of the \(w_j\). In a simultaneous splitting of the moved and original filtrations denote their weights by \(x,y\). The mass \(x>m+s,\ y\le m\) is the projected rank from columns of weight \(>m+s\) to rows of weight \(\le m\), divided by \(t+1\); it is at least half the upper-tail mass since the rows have at least half the total size. The analogous projection for \(x\ge m,\ y<m-s\) is at least half the lower-tail mass. On \(x\ge m\ge y\) the squared distance dominates the sum \((x-m)^2+(y-m)^2\); integrate the two tails. This gives
\[
  d^2(F,gF)\ge\tfrac12\,\mathbb E\operatorname{Var}(f(J)+f(K)\mid J+K).
\]
The shear acts within each spectator stratum, so this is one rank-weighted average, not two incompatible splittings.

For the conditional variance, put \(T=J+K\), let \(P\) be the self-adjoint operator \(f\mapsto\mathbb E[f(K)\mid J]\), and \(Q\) the conditional operator \(f\mapsto\mathbb E[f(J)\mid T]\). The quadratic form of the residual \(f(J)+f(K)-\mathbb E[f(J)+f(K)\mid T]\) is \(2(I+P)-4Q^*Q\) on functions of \(J\). On the orthogonal polynomial of degree \(j\) in the marginal of \(J\), the two operators have eigenvalues
\[
  P:\ (-1)^j\frac{j!}{(r-1)^{\overline j}},\qquad
  Q^*Q:\ \frac{r-2}{(j+1)(r+j-2)}.
\]
To verify them, the falling-factorial moments are
\(\mathbb E[(K)_{\underline j}\mid J]=(N-J)_{\underline j}j!/(r-1)^{\overline j}\) and
\(\mathbb E[(J)_{\underline j}\mid T]=(T)_{\underline j}/(j+1)\), by counting compositions. For the leading coefficient of \(Q^*\) on degree \(j\), condition on \(J\): \(K\) has beta-binomial law with \(N-J\) trials and mixing variable \(\operatorname{Beta}(1,r-2)\). The leading coefficient of \(\mathbb E[(J+K)^j\mid J]\) is then the \(j\)-th moment of one minus that variable, \((r-2)/(r+j-2)\). Self-adjointness and preservation of each polynomial degree filtration give the stated diagonalization, including the finite support cases.

The residual eigenvalues vanish on degrees zero and one. For even \(j\ge2\) they are at least \(2-4/3\); for odd \(j\ge3\) the negative \(P\) term has magnitude at most \(1/4\) and the \(Q^*Q\) eigenvalue at most \(1/4\), so the residual is at least \(1/2\). This proves (2). The assumption \(r\ge3\) is real: with two variables the total \(J+K\) is fixed; a nonlinear score antisymmetric about \(N/2\) can leave the pair sum constant. Equation (2) forces approximate generic same-profile shear to make the jump close to affine within this specific occupation class; it does not transfer a generic metric approximation to equality of actual prime Rees lattices.

### An observable version of the period obstruction

In the same ordinary occupation class, the approximate-shear bound also permits using the **measured** cap self-pairing rather than literal equality of whole Rees lattices. Keep \(r\ge3\), the common degree/copy blocks, the actual primitive split for independent directions and the shared reduced direction for matched periods. Assume the normalized generic shear defects tend to zero for each fixed profile. By (2) replace its jumps in each block by their \(L^2\) affine projections \(b_e(D)+\alpha_e(D)(J-\mathbb E[J\mid D])\); monotonicity makes \(\alpha_e\ge0\). This changes the generic and residue metrics by \(o(1)\). It also changes the normalized local pairing by \(o(1)\): the [pairing continuity estimate][continuity] is bounded by the other operand's norm times the filtration distance, and scaling the second operand by \(h\) then dividing by \(h\) preserves the bound. The ordinary rounded Rees calculation differs from the real gauge version by \(O(1/h)\) times the mean absolute left jump. There is no need to identify the rounded lattices before and after projection.

Write \(v_D=\operatorname{Var}(J\mid D)\), \(w_D=\operatorname{Cov}(J,K\mid D)=-v_D/(r-1)\) for distinct primitive variables in a block. Norm one and the independent-companion generic test give
\(\mathbb E[\alpha_e^2(v_D-w_D)]\to1\).
Matching the entire second pairing between periods in the source forces the reduced unit points to coincide as before. In the actual common occupation chart this forces the weighted squared slope difference \(\mathbb E[(\alpha_e-\alpha_0)^2(v_D-w_D)]\to0\), since \(v_D-w_D\le 2v_D\).

For period \(e\), compare the right family at the source-admissible fixed amplification \(B_e\) and the literal representative shift of contact order \(m\). The adapted two-variable symmetric gauge of [the finite-range calculation][bounded] gives a self-minus-translated deficit, up to \(o(1)\), of
\[
  \mathbb E\!\left[\alpha_e^2(v_D-w_D)
        \left(B_e-\min\{B_e,m/(h\alpha_e)\}\right)\right].
\]
The term is zero when \(\alpha_e=0\). To see the sign, the adapted right exponent is the sum of the clipped \(J\) contribution and the remaining \(K\) contribution. Covariance with the left \(J\) replaces \(v_D\) by \(w_D\) on exactly that remaining part. Degree means cancel in the difference. Consequently measured self-pairing saturation implies that the weighted \(\alpha_e^2(v_D-w_D)\) mass on \(h\alpha_e>m/(B_e-\varepsilon)\) tends to zero for each \(0<\varepsilon<B_e\). Slope closeness with period \(0\) implies that the early mass on \(h\alpha_0>2m/(B_e-\varepsilon)\) also tends to zero: outside the late exceptional set, that inequality forces \(|\alpha_e-\alpha_0|\ge\alpha_0/2\).

Since the actual \(B_e\) are unbounded, the early occupation charge \(\mathbb E[\alpha_0(v_D-w_D)]/h\) is unbounded (indeed has diverging lower limit). For each fixed \(e\), on its good mass this charge is at least \((B_e-\varepsilon)/(2m)\) times the early slope mass there. The affine projection preserves the conditional covariance with \(J\) exactly, so the relative metric-cost interpretation in §4 applies to the original, possibly nonlinear jumps, with the factor \(r/(r-1)\) now absorbed in \(v_D-w_D\). This version assumes approximate generic shear and the measured cap self-pairing, not exact finite-stage Rees equality or a subexponential degree bound. It still assumes the **same degree blocks and shared occupation geometry** for both operands and does not obstruct a genuine change of that geometry.

[continuity]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/BusemannPairing.lean#L141-L155
