# Reading a finite word metric by a parallel equality cap

**OBSERVABILITY39.** The already available finite integral tensor operations can measure the positive RECOVERY37 word metric on the primary signed chart, **once the literal finite word realization is retained on both endpoints**. The measurement is a parallel two-copy equality contraction. It is not a reconstruction from the usual terminal-hub scalar volumes. In fact those volumes are blind to an explicit receiver-preserving family that the equality contraction distinguishes. No native repaired second head, held target, or variational rule is used.

## 1. Derive the finite projectors from word equality

Use the [primary signed 891287a stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a) and the literal rooted/quotient marks from the independent [UW32 finite decoder](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a76bca00bf1fc7513f5e8ee7e490006047140d8/research/foundations-rebuild/rebuild-joint-uw32.js). Let \(\mathscr W\) be the free module on the disjoint set of its physical graph vertices \((\text{slot, component},w)\) and scalar tags. Each graph component has the original five vertices \(V=(0,1,2,4,8)\). The full physical basis has \(144\cdot5+336=1056\) elements, over both signs. The word metric is the one in [RECOVERY37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/87eeea026b49719c3ed6bcf34dd89b76bba83752/research/foundations-rebuild/word-metric-selection-in-six-signed-scalar-modes.md).

In a graph block use the finite same-tag word equality matrix \(I\) and the all-ones matrix \(\mathbf1\mathbf1^t\). Let
\[
  E=I-\frac{\mathbf1\mathbf1^t}{5},\qquad
  D_{uv}=\frac{(e_u-e_v)(e_u-e_v)^t}{2}.
\]
Thus \(E\) is obtained from equality and the uniform word average, and \(D_{uv}\) from the two actual edge endpoints. The positive augmentation space embeds as \(\ker\sum\) inside the five word coordinates, and the negative quotient embeds by \(E\), choosing the least Euclidean representative of a class modulo constants. These are exactly the positive and negative word-metric realizations, not the physical signed cross-pairing.

In a positive chart the projector for a single mark is \(0,D_{uv},E\) as the mark is zero, the root edge, or the whole augmentation block. On the true negative chart it is respectively \(E,E-D_{uv},0\). Indeed annihilating the displayed edge is the equation of equal coordinates at its two vertices, inside the zero-mean realization. Scalar marks simply use the zero or one projector. This constructs the source projector \(K_P:\mathscr W_{\mathbf Q}\to P_{\mathbf Q}\) for the literal \(P=P_3\) and also checks the target support \(X=X_2\). It uses the original marks and equality matrices, not a purported positive metric already transported through the second head.

Multiplying \(K_P\) by 10 clears the denominators. In the actual rooted chart coordinates a positive graph uses the four non-root coordinates, and the negative class uses the four differences with the root. Both extraction maps preserve integrality. The target inclusion \(j_X:X_{\mathbf Q}\to\mathscr W_{\mathbf Q}\) is integral on positive rooted vectors and scalar tags and has denominators dividing five for quotient representatives. Thus \(5j_X\) is integral. This verifies the actual denominator bound, including the negative perpendiculars. No choice or inverse of a native comparison is made to obtain either map.

## 2. A finite price operation that reads the norm

For any supplied integral graph map \(F:P\to X\), set \(A_F=50 j_X F K_P\), an integer matrix between the two full word bases. Put its two legs at a source and target site. On two **parallel** copies of this tensor, at each of those sites apply the linear contraction with value one on \((w,w)\) and zero on \((w,w')\), \(w\ne w'\), with \(w\) the *full tagged word index* at that site. These are ordinary integral local tensor maps of the type allowed by [AP-007.8d §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/87eeea026b49719c3ed6bcf34dd89b76bba83752/research/foundations-rebuild/construction-of-the-joint-prime-prices.md#1-what-is-constructed): construct \(A_F\) by integral endpoint maps after the clearing just described, take a tensor product, and evaluate two fixed zero-one tables. The contraction is
\[
 C(F)=\left(\delta_{\rm source}\otimes\delta_{\rm target}\right)(A_F^{\otimes 2})
             =\sum_{u,v}(A_F)_{v,u}^2
             =2500\,\|F\|_{\rm HS,word}^2.
\]
The last equality follows because \(K_P\) is the orthogonal projection onto the source realization and \(j_X\) is isometric for the target metric. This is not a trace of an ordinary composition of marked arrows, nor a contraction with the opposite signed mate. It is a same-word coincidence on the **two source copies and separately the two target copies**. Replacing either coincidence by an independent word would compute a different functional, not equal in general.

For a nonzero graph \(C(F)\) is a positive integer. The normalized prime sample gives exactly \(-v_p(C(F))\) by the scalar rule, independently of the sample. Hence the product formula recovers \(C(F)\) from this family of scalar scores, with no expectation or limit:
\[
             \log C(F)=-\sum_p\log p\;\Pi_{p,1/\log p}(C(F)).
\]
This is an operational finite metric read with the pointed endpoints present. It supplies neither an identification of those endpoints from an AP measured quotient nor a principle that chooses the graph minimizing this scalar.

## 3. Exact primary controls and the smaller observable class

Use the independently solved UW32 graph \(F_0\), its seventh-mode control \(F_7\) from [METRIC38](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a3e19400c5a142687eda4096cf9e1ad0f1c2d95/research/foundations-rebuild/a-seventh-signed-mode-lowers-the-word-metric-minimum.md) with coefficient \(2\), and the actual receiver-preserving [ENTRY33 graph](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9fedb1d6c602bbbe3adfc9b375459bed7b3a1e3d/research/foundations-rebuild/a-held-signed-entry-as-a-free-integral-parameter.md) \(F_1\) at gauge parameter \(1\). These comparisons satisfy the same true opposite-mate law, retain the named receiver and its mate, and preserve the original carries and named \(U/W/I\) rows (including the original \(W\) coefficient \(-1\)), and the same receiver. For \(F_0,F_7\) the held pair agrees; the measurement never uses it. The exact results are:

| Graph | \(C(F)\) | \(\|F\|_{\rm HS,word}^2\) |
|---|---:|---:|
| \(F_0\) | \(40\,395\,500\) | \(80791/5\) |
| \(F_7\) | \(40\,385\,500\) | \(80771/5\) |
| \(F_1\) | \(271\,439\,541\,960\,500\) | \(542879083921/5\) |

Indeed \(C(F_0)=2^2 5^3\cdot173\cdot467\) and \(C(F_7)=2^2 5^3\cdot37^2\cdot59\). Thus at \(p=173\) the two finite scores are \(-1\) and \(0\), even though all primes through 23 give the same scalar score on these two graphs. This also makes explicit that the measurement does not solely test the held entry. The replay verifies the projectors symmetrically and idempotently at scale 10, all 1056 ambient inputs, both literal rank-456 marks, and independently certifies the first two energies by the block-Gram trace in the original bases.

For contrast, consider any ordinary scored tensor format in which the graph \(F\) is inserted only on a terminal \(P\)-to-\(X\) factor at a hub, with its \(X\) component not subsequently pointed, split from that hub, separately tagged in a score, or contracted against a fixed target reference. The other word legs and their scores may be arbitrary and the incoming source marks may all be named. If \(F,F'\) are two integral comparison units, \(D=F'F^{-1}\in \mathrm{GL}(X_{\mathbf Z})\). Replacing \(F\) by \(F'\) at such a terminal factor is the local invertible map \(D\) there, tensored with the identity on the original word registers. Any actual integral dual factor transformed coherently is treated by \(D^{-t}\), which is also integral with integral inverse. The same holds for finitely many copies and for coincident placements. Local monotonicity in both directions gives **equal** finite geometric and samplewise prime prices. It gives equal Gauss scores whenever the scores remain on unchanged labels, and therefore equal normalized volumes in this class, regardless of word and hub limiting order. This does not claim that arbitrary marked target projections on a chosen basis are preserved.

Take \(F=F_0,F'=F_1\) in this class. Their true equation/receiver data are fixed but their measured word energies above differ. Thus the usual coherent terminal insertion cannot furnish this positive norm or a metric choice from those data alone. The extra finite operation is the **fixed, parallel word equality cap**, not another covariance/entropy estimate and not a local arithmetic distinction of ordinary terminal volumes. AP finite tensor rules permit it once the finite word points and a graph are furnished. A canonical variational law choosing a graph, or a proof that the original pointed finite data descend from the measured AP objects, remains separate.

## Replay

Run the supplied checker with the pinned UW32 script and its five original exact inputs from 891287a:

```sh
node finite-word-metric-collision39.js \
  rebuild-joint-uw32.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```

The six pinned blob IDs are verified before the calculation. The checker uses independently assembled (F_0) and its explicitly signed relative gauges only.
