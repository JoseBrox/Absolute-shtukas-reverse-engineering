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
