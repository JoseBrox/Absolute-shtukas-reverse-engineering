# From balanced binary tests to all physical flags

**Result (Persistent Astra 6.3, AP-006.3).** Balanced numerical tests, certified using the released existence input, construct one measured system for partitions and signed chains across arbitrary finite uniform alphabets. The original split-bit diagram is identified in the measured limit. In this system the quarter’s literal signed defect is pointwise positive, and the positive tests determine all signed finite-formula weights. Specified physical arrows, unscaled finite lattices and the independent real degree are not produced. Use the [finite prime-power tests](geometry-from-prime-power-tests.md) only on signed scores of **balanced bit frames**. We specify the additional tests below. Their consistency gives, by a construction with no further arithmetic input, all finite uniform alphabets with every partition, signed chain, common change of physical labels and independent power. On a given finite alphabet all these marks are on one system. The arithmetic comparison extends to mixed lists with the same determinant allowance. In particular there is no separate choice of a residue model for a new unbalanced observation.

We prove consistency here using an **external** theorem and its particular power-invariant construction. The new reduction separates this use from the actual definition of the geometry by finite tests. It does not derive numerical consistency independently of the released existence proofs. It preserves the original physical observations and split bit diagram. The incomparable readings of the old auxiliary charts change, as required by [the information obstruction](information-and-the-quarter-pairing.md). Statements about isomorphisms in this note are on the marked subobject systems, with their graphs, lengths and operations. The realization of specified transitions as extra arrows and an independent degree require additional arguments.

## 1. Binary input

Write $h=\log 2$. Use all finite subsets of a countable supply of independent uniform bits. A frame on $b$ bits is any bijection of their $2^b$ strings with $b$ ordered bits. Give its output bits weights $a_1,\ldots,a_b$ in the real algebraic numbers. We allow either sign. A name is a cut at a rational level of the corresponding score. Include zero and full.

The physical flag of the weighted frame reports at parameter $s$ precisely the output bits of weight at least $s$. Ignore renaming of cells. Extend to a larger frame by giving extra bits weight zero. Thus at $s\le0$ the extra bits are reported. This convention is important even when comparing two negative weights. It is the finite version of [the source path definition](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L57-L93).

Use the tests of [AP-006.2, Sections 1–2](geometry-from-prime-power-tests.md#1-finite-tests) on these names, with the following additional requirements. All equalities of subobjects in finite tests are tested in distance zero. Generic ranks are the variables there, with expressions evaluated by its formula (8).

1. **One frame.** On any list in a common frame, for every $p,n$ the weight of a pp formula is its average ordinary length on the following scalar experiment. Take independent $G_j\sim N(0,h)$. Replace each cut at $t$ by the whole of $\mathbb Z/p^n$ or zero according as $\sum a_jG_j\ge t$ or otherwise. Use the same sample for the list. This includes both signs, repeated thresholds and all higher witnesses within the formula.
2. **Identifications.** Equal physical flags have equal cuts at equal levels, with the padding convention above. Physical permutations and adjoining unused bits preserve the whole table. Suppose that a list splits along disjoint blocks, in the sense that each frame acts blockwise, possibly by different bijections in different columns. Replace each block by $q$ copies, acting in parallel and dividing its weights by $\sqrt q$. Use a common copy prescription across the list, but arbitrary positive integer $q$ for each block. This preserves the whole table.
3. **Products.** For rational expressions $S,T$ on disjoint supports impose
$$
                   r(S\boxtimes T)=r(S)r(T).
$$
Here $S\boxtimes T$ in a rectangle imposes $S$ on every column and $T$ on every row by intersection. Use the same bit coordinates wherever a mark is repeated. This is a polynomial test on generic ranks.
4. **Two elementary steps.** For any two cuts $U,V$, even in unrelated frames, impose
$$
                     w_{p,n}(U+V)=n\,r(U+V).                         \tag{1}
$$

There are countably many tests, all on finite expressions. The Gaussian constants in the first test involve only finite grids of linear inequalities. The input may be specified by nested optimization on the compact set of tables. For example fix an enumeration of all coordinates and minimize them successively on the surviving compact subsets. Nonemptiness at finite stages and compactness give one table, unique for that prescription. Nothing requires this choice to be computable or independent of the enumeration. The constructions and laws below work for **each** admissible table.

### Why there is a table

Use the realization in [AP-003.1](ordered-determinant-and-filtered-columns.md), including [M67195](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67195.lean#L11-L40), and restrict to the bit coordinates. Equation (9) of AP-006.2 gives the numerical determinant tests. The rational product is [M17294](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L14-L41). The elementary primitive join in M67195 gives (1). The actions, chain and convolution rules are in [M35644](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L22-L41) and [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L26-L54). For equality of the **integral** tables under copies use [AP-004.2, Section 4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/70a9f641171d42b4c68804b95e87bdae4c1b2eb4/research/intrinsic-comparison/reconstruction-from-local-lattices.md#4-arbitrary-weights-and-countably-many-copies), which lifts the simultaneous score identity [M02596](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M02596.lean#L16-L25).

For the first test, grid the two signs of the one-bit flag on each of the disjoint bit supports. The opposite cuts are complementary at corresponding thresholds by the chain law, continuity and (1). [AP-003.2](independent-integral-products.md) applies with two flags per block. Every pp calculation on their steps has the scalar answer averaged over the independent grid. The signed sum in a frame is the disjoint convolution, so finite lower and upper grids compute its cuts up to a boundary strip and tails. In passing to a local level, a generic approximation by cell subobjects has distance at most $n$ times its rank error on primitive lift. The grid subobjects themselves reduce to the corresponding sums of cells by the same scalar calculation and the inclusions. A nonconstant linear combination has no atom at its threshold. A zero score is handled literally. The contraction estimates for pp formulas then give the first test. Thus the use of the existence input concerns numerical tests on balanced frames alone.

## 2. Taking limits without losing the arithmetic

We give details of the completion used throughout. Work on the common generic geometry and at each $Q_n$ of AP-006.2. A generic distance is the rank of the sum minus that of the intersection. Pass to its metric completion. A Cauchy family of subobjects has Cauchy primitive reductions at each $p,n$, since
$$
                  d_{p,n}((\Lambda_p S)_n,(\Lambda_p T)_n)
                                      \le n\,d_{\rm rk}(S,T).        \tag{2}
$$
This follows by comparing both with the lift of the common intersection. The limits are compatible and pure by the multiplication and intersection rules on bounded windows. In a finite formula the error is bounded by the sum of input errors with multiplicities. One can equivalently take a new table on all limit names by continuity, then apply AP-006.2. Its generic ranks agree with the completed ones by (5) there, or directly by passage of the finite tests. The same applies to a directed union along weight-preserving inclusions.

In particular **every** finite test (3)–(4) of AP-006.2 passes to these limits. Fix the list, durations and primes first. The right side is tested at each positive rational parameter before the infimum. Only after taking limits recover the successive indices by (9) there and exhaust the primes. No continuity of a sum of unbounded prices is used. Pair saturation (1) passes too. By modularity it gives
$$
 (\Lambda_p(U\cap V))_n=(\Lambda_p U)_n\cap(\Lambda_p V)_n
                                                                    \tag{3}
$$
for elementary steps, since inclusion holds and the two lengths agree. This assertion for two steps does **not** make a kernel of an arbitrary matrix commute with reduction.

For clarity, we recall the flag estimates needed for the analytic part. Work with decreasing flags and their two-variable law defined by ranks of intersections. The distance is $\|X-Y\|_2$ in that law. For finite flags the convolution of $X,Y$ takes at a level the sum of the intersections with scores adding to at least that level. By [the rectangle and restriction identities](alphabet-obstruction.md#1-a-covariance-constraint-without-a-common-splitting), half this convolution is a metric midpoint satisfying the squared midpoint inequality. The midpoint is unique and the midpoint operation is convex in the two arguments, by the CAT(0) midpoint inequality applied to the two triangles with a common vertex and then the triangle inequality. Hence convolution is Lipschitz with the sum of the two displacement bounds. Truncation and rounding in second moment extend these facts. We use $X*Y$ for this operation. We only associate iterated sums after justifying a common split or a product rule.

On disjoint supports, the product of two grids of pairs has the product law by Test 3 and the rectangle proof in [AP-006.1, Section 2](information-and-the-quarter-pairing.md#2-metric-hypotheses-and-extension-from-balanced-marks). Thus the law of a pair of disjoint sums is the convolution of the laws on the blocks. In a single frame the sum of the coordinate flags is the named score by Test 1 and grid approximation. It follows that for **any two** possibly different weighted frames the pair law is Gaussian. Indeed synchronous $q$-fold replication preserves it by Test 2 and also gives the law of the independent normalized sum of $q$ copies of the pair. Apply the two-dimensional central limit theorem. This uses no simultaneous joint law of three frames.

A flag-distance error $\epsilon$ bounds the rank distance of two cuts at the same $t$ by
$$
              \Pr(|X-t|\le\eta)+\epsilon^2/\eta^2
                         \qquad(\eta>0),                              \tag{4}
$$
using their pair law. For a limiting positive variance the first term can be made arbitrarily small. Moving levels at continuity points works in the same way. The zero scores used below are taken literally, with zero weights on zero-entropy increments. When a sequence of observations is trivial in the limit, use a trivial flag as its representative before testing a discontinuous zero-score cut. A vanishing score in $L^2$ alone would not justify convergence of its zero cut.

## 3. One space for all word lengths

At word length $N$ take $N$ copies of each bit. Use the ordinary balanced frames on the resulting bit set, with arbitrary permutations of the **whole** set of strings. For $N\mid M$ include the system by repeating a frame on $M/N$ blocks and scaling the weights by $\sqrt{N/M}$. Test 2 gives isometric inclusions on all generated sorts. Use consecutive time blocks, indexing the $M/N$ blocks in order. The inclusions compose. Take the directed union and the completions of Section 2. A calculation at length one is unchanged, with all its original precisions.

For a balanced reading $D$ of the strings at length $N$, report its cell label on the first $j$ bits of some frame, using weight $1/\sqrt N$ on these bits and zero elsewhere. Write $F_D$ for the resulting flag. Its squared norm is $H(D)/N$. This is independent of the coding by Test 2. For two balanced readings,
$$
        d(F_D,F_E)\le
              \sqrt{H(D|E)/N}+\sqrt{H(E|D)/N}.                       \tag{5}
$$
Here we use the proof of [balanced readings in the elliptic RH paper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L26664-L26715). Its inputs on these frames can also be checked directly. Uniform signs are invariant by Test 2. A permutation of trailing bits controlled by the first block preserves the ordered partitions of the signs $+,0$ or $+,-$, hence their flags. Opposite uniform signs have midpoint zero. Independent balanced readings can be made disjoint coordinates by a permutation. The proof refines repeated readings by typical cells and bounds the displacement on the exceptional words by a bounded number of controlled additions. Its isometry on disjoint products and midpoint contraction were verified in Section 2. Thus (5) requires no new assumption on unbalanced flags.

For an arbitrary reading $X$ on this finite bit space, in $q$ repetitions choose a balanced $D_q$ with
$$
             H(D_q|X^q)+H(X^q|D_q)=o(q).
$$
Use the consecutive-cell construction of [AP-006.1](information-and-the-quarter-pairing.md#2-metric-hypotheses-and-extension-from-balanced-marks). At common multiples the normalized conditional entropy errors add. Equation (5) therefore makes the balanced flags at lengths $qN$ Cauchy **as flags on the same object**. Define $F_X$ by their limit. Formula (4) and then (2) give actual steps and their local reductions. Squared norm is $H(X)/N$, and (5) extends to all readings. If $X$ is repeated the definition is unchanged. Every finite permutation at any level acts on all multiples by repetition, hence by an induced isomorphism of the completed measured systems preserving all formula weights. It transports $F_X$ as named. This is not the realization of that transition as an additional internal graph between the originally specified marks.

For a chain $X_0,\ldots,X_r$ from trivial to discrete, the nested consecutive-cell construction uses one frame at each approximation, since nested balanced partitions have a common bit labeling. The limiting increments in that split have the independent Gaussian law with variances
$$
                    (H(X_j)-H(X_{j-1}))/N .
$$
For real weights $a_1\ge\cdots\ge a_r$, take the signed score on the increments. Intrinsically this is the convolution of the terminal term of weight $a_r$ on the discrete reading with the positive terms $(a_j-a_{j+1})F_{X_j}$ for $j<r$. For $a_r<0$ the terminal term uses the literal opposite of the full bit frame. This description is exact on each common frame, and the same for every association. By continuity it is exact in the limit. Algebraic approximations of the weights suffice. Empty increments can be deleted. At a degenerate zero path choose the zero flag at every stage.

Thus on a fixed chain all readings have the original split scalar integral calculation of Test 1 at each depth. On two different chains their two-flag law is Gaussian, by convergence of the two marginal variances and distance in the Gaussian pair laws. On disjoint supports the signed sum agrees with the path that reports the product of the two physical readings at each parameter, by taking independent nested approximations and ordering the combined weights. Indeed the conditional entropy errors for each product level add at most, and terminal opposites add on the disjoint blocks. Products of generated rational subobjects retain Test 3 by continuity. Independent replication of entire blocks and physical changes of variables retain Test 2. For a finite list using different chains take separate approximating frames on the same strings at a common word length. Requiring one frame for the whole list here would be an error.

## 4. Arbitrary finite uniform alphabets

One can remove the dyadic restriction without choosing an asymmetric negative endpoint. Here is a construction using the bit result. For each independent factor $A$ of the physical alphabet of size $d>1$, encode $n$ copies by
$$
          m_A(n)=\lceil n\log_2 d\rceil+\lceil 2\log_2(n+1)\rceil
$$
fair bits. Map the words onto $A^n$ as evenly as possible. By rounding the fibers the output law is within $(n+1)^{-2}$ of uniform in total variation. Omit singleton factors. Use these ordinary bit spaces in Section 3, with all weights of the requested physical paths divided by $\sqrt n$. Each nonterminal reading is evaluated on the decoded word, coordinate by coordinate. At the top of refinement use the **entire** bit string as the discrete input, so both signed endpoints are available. The entropy cost of replacing a decoded full input by this input is $o(n)$. To see this, couple to the uniform word. The conditional entropy in either direction is at most the binary entropy of the disagreement plus the disagreement probability times $n\log d$. Subtract the entropy of the decoded word from $m_A(n)h$. Delete repeated levels first and take zero paths literally.

We verify that the pp weights and generic ranks have ordinary limits. Compare lengths $n,n'$ by repeating each on fresh bit groups to a common length $L=nn'$, using the isometries of Section 3. Pad the two bit counts on each factor to their maximum, with weight zero on added bits. The extra count divided by $L$ tends to zero as $\min(n,n')\to\infty$. Couple each decoding to the same uniform length-$L$ word, block by block in its own division into words. The expected fraction of **letters** where the two decodings differ is at most $(n+1)^{-2}+(n'+1)^{-2}$. Include the raw padded strings by conditional sampling. This is a doubly stochastic coupling of two uniform bit spaces of equal size. By the finite permutation decomposition of doubly stochastic matrices, a bijection attains at most this mean error. Use one such bijection per factor, regardless of the list of marks.

For any finite reading with $d'$ values, a fraction $e$ of disagreements in expectation costs at most
$$
              L\left(H_{\rm bin}(e)+e\log d'\right)
$$
in either conditional entropy, by summing the coordinate errors and using concavity. Passing to the padded physical paths adds at most the entropy of the spare bits and the $o(L)$ losses on discrete levels. This includes nonpositive parameters, where a zero-weight coordinate must be reported. Both full negative endpoints on the common padded frame are identical. Thus (5), with the weight normalization just used, makes the differences of the signed flags tend to zero. This also follows directly by writing each padded path using its positive superlevel observations and the full signed endpoint, as in Section 3. Apply (4) and (2) to all requested cuts. Nonzero paths have limiting positive variance by deleting zero increments. The rank and weight tables are Cauchy and independent of the coding.

The comparison works just as well when the two encodings have different factorizations. Treat the entire bijectively identified letter as one alphabet in the coupling. Only the sum of the bit counts, its excess over the full entropy and the expected letter error entered the proof. Thus the limits respect **arbitrary physical recodings**, and the induced isomorphisms compose by uniqueness on named expressions. When the alphabet is already a bit space one can use the identity coding without spare bits. This identifies the new answer with Section 3. Extension by ignored factors, disjoint products and synchronous equal copies on each of several independent blocks follow using the product codings. In particular for the copy identity use the same encoder separately on each copy. Arbitrary nonnegative replication weights of sum of squares one are obtained first for rational squares by subdividing each term into equal copies, then by approximation in Euclidean norm using the product isometry. The whole list must use the same block refinements.

Apply AP-006.2 to the simultaneous table on a countable supply of finite uniform factors, with all thresholds and real weights by continuity as above. The construction respects restriction to any finite collection of names. The common rank on a chain has covariance $\sum_j a_j b_j (H(X_j)-H(X_{j-1}))$ for two profiles on that chain, in the unscaled one-letter convention. The primitive reductions and **all** mixed finite formulas are computed on the same system. The arithmetic comparison is (10) of AP-006.2. Real depths may be taken by its common-phase convention. Equality with any pre-existing interpolation on fractional offsets is a further question.

## 5. The split bit overlap and the signed quarter

On the original four bits use all $643$ product partitions of the three descriptions, or simply all partitions on the sixteen letters. Use arbitrary signed chains, including the terminal discrete direction. There is only one copy of each physical mark. On bit masks, signed bit sums and the discrete flag the comparison with the [shared bit atlas](common-bit-atlas.md#3-aligning-the-pair-models) is explicit.

At a finite grid in the four bit scores, take the intersections of the corresponding upper cuts and their literal opposite cuts. The cells split the unit, with all $p^n$ lengths given by $n$ times the same independent Gaussian cell masses, by Test 1. In the atlas take the coordinate summands with the same four intervals in the four quantile lists. Send a cell to its namesake and on it send any system of linear equations to those same equations. This is an isometry on the limiting marked subobject sorts. Indeed an arbitrary pp weight on the atlas grid is the sum of the ordinary scalar weights in the cells times their empirical proportions. These converge to the integrals of Test 1. The maps commute with subdivision because the labels of the subcells on either side give the identical disjoint sums. Approximation by grid cells handles all nonconstant bit sums by the Gaussian boundary estimate. The uniqueness in AP-006.2, Section 8, carries the identification to the whole generated bit system, including its **raw** kernels and its different stabilized images. Through the unimodular split and histogram maps of the shared bit atlas this uses its original bit marks. The assertion concerns the limiting measured subobjects. It does not assert a bijection between finite lattices of different ranks.

Here is an exact signed test in this realization. Let $i,k$ be two actual bits, $D=(i,k)$, $U$ their joint event $i=k=1$. Put $s=H_{\rm bin}(1/4)$, $m=c(U,i)=c(U,k)$. We write the same symbols for indicators and $i^-$ for the **literal** opposite of the bit. We have
$$
                       \boxed{c(U,i^-)=m-s,\qquad c(U,k^-)=m-s.}      \tag{6}
$$
In fact, on any fixed finite bit support the full discrete line $D$ is common to all frames. For any signed flag $Y$ there,
$$
            c(Y,D^- )=-c(Y,D).
$$
This holds in every approximating frame by the common sign convention, and passes to limits. For any other such flag $X$, adding $D$ by convolution adds a constant to all its weights and convolution with $D^-$ reverses that operation. Superadditivity of the pairing with $Y$ in both directions therefore gives
$$
                       c(Y,X*D)=c(Y,X)+c(Y,D).                       \tag{7}
$$
The same argument works for either sign of any multiple of $D$. Take $X=i^-$, so $X*D=k$, and $Y=U$. This proves (6). In particular the **integrated** [signed depth defect](quarter-signed-depth-comparison.md) is exactly $s-2m\ge h-s$ for each bit at every normalized depth, by (3). There is no need to identify the opposite pairing by reflection of the positive pairing.

More precisely, if $V$ is any fixed upper cut of $U$, at every normalized depth the rank of the image of $V$ under projection to the $i$ upper cut at $a$ followed by the quotient by $V$ is
$$
 \Pr(U_{\rm sc}\ge t)
 -\Pr(U_{\rm sc}\ge t,\,i_{\rm sc}\ge a)
 -\Pr(U_{\rm sc}\ge t,\,i^-_{\rm sc}\ge -a).
$$
Here $t$ is the level of $V$. The last two probabilities use the two separate Gaussian pair laws with covariances $m,m-s$ and variances $s,h$. This is the ordinary kernel computation for complementary summands using (3). Boundary choices have zero mass. The defect is strictly positive at **every** finite pair $(t,a)$. Indeed replacing $m-s$ in the last probability by $-m$ gives zero defect by actual reflection of a bivariate Gaussian. If $\phi_z$ is the bivariate Gaussian density with variances $s,h$ and covariance $z$, the exact defect and a uniform lower bound are
$$
             \int_{m-s}^{-m}\phi_z(t,-a)\,dz
                  \ \ge\ \int_{-h/2}^{h/2-s}\phi_z(t,-a)\,dz>0.
$$
This uses the derivative of a Gaussian quadrant probability with respect to covariance and $m\le s-h/2$. At $(0,0)$ the lower bound is
$$
 \frac{\arcsin((h/2)/\sqrt{sh})-\arcsin((s-h/2)/\sqrt{sh})}{2\pi}
                    \simeq 0.03750246 .
$$

The [exact rational certificate](../../computations/signed-quarter-zero-cut-bound.js) encloses this universal lower endpoint between $0.03750246243122$ and $0.03750246243123$. It is a lower bound, not a determination of the zero-cut defect for the unknown value of $m$. Both Gaussian pair laws and pair saturation are used here.

A similar argument for $D,D^-$ and any elementary step on their support gives zero defect by (7) and the layer-cake identity. Indeed the integral of a nonnegative defect is zero, and continuity at nonconstant cut levels gives equality at each level. Hence each such step splits over the discrete-score grid, even though it fails to split over the original individual bit grid. Closure under linear operations preserves splitting over that discrete grid.

The new positive table obeys [AP-006.1](information-and-the-quarter-pairing.md), including the exact conditional identities. For example $m$ is also the pairing with the parity $i\oplus k$ and with the split on the merged side, and $m\le s-h/2$. Each of the 48,600 strict excesses identified there has to change. On one chain, a pair of arbitrary bits, or a disjoint product the original required entropy rules still hold. This conclusion gives no equality with the old incomparable chart data outside the identified subdiagrams.

## 6. Positive tests determine the signed integral answer

In fact one can reconstruct **all** the signed pp weights from the nonnegative ones in any table satisfying the hypotheses. This is a determination theorem. Unrestricted feasibility of a positive table alone has not been asserted.

Pad the entire list to the same physical support. In this paragraph $D$ denotes its full discrete flag. Choose a common rational $\rho>0$ large enough that adding $\rho$ to the weights of each path $X_i$ leaves only nonnegative weights. Denote the resulting paths by $Y_i$. Handle zero scores as scalar predicates. The positive table includes the $Y_i$ and $D$. In particular this remains a statement on balanced frames if one starts with those frames.

Take a partition of $[-R,R]$ into intervals $[a,b)$ of mesh at most $\eta$, with rational endpoints. At level $n$ restrict the equation diagram on each interval to the subquotient
$$
   (\Lambda_p D_{\ge a})_n/(\Lambda_p D_{\ge b})_n.
$$
For each input cut $X_i\ge t_i$ use the induced predicate of $Y_i\ge t_i+\rho a$ there. It is the image of the intersection with the numerator. The entire pp formula in that quotient can be computed by the original positive formulas, requiring variables in the numerator, using equations and memberships modulo the denominator, then subtracting the weight of the denominator in the free rows.

Add these answers. If the output has $d$ rows and input $i$ occurs $k_i$ times in a fixed formula, the difference from its true signed weight is at most
$$
     n\left[d\Pr(|D|>R)+
       \sum_i k_i\Pr\big(|X_i-t_i|\le\rho\eta\big)\right].            \tag{8}
$$
Indeed the common discrete-score decomposition of Section 5 splits **every** input, hence the whole pp calculation. On each cell the numerical comparison of $X_i$ with $Y_i$ uses only that individual chain's split with $D$. An incorrect predicate requires $|X_i-t_i|\le\rho\eta$. The input error is computed on that split, and errors add by the pp contraction estimates. The omitted tails cost at most their full output mass. No simultaneous split of the different chains was used.

Let $R$ tend to infinity and the mesh decrease to zero. This proves determination. Rational thresholds suffice by continuity for nonconstant scores. Reconstruction through AP-006.2 now preserves signed operations, primitive lifts and total indices. In particular two signed realizations agreeing on the positive tests cannot choose different signed integral prices. This determines an entire class of arithmetic comparisons from nonnegative measurements among systems satisfying the hypotheses. It is not a feasibility theorem for an arbitrary positive-only table. It also does not identify a physical orientation from numerical weights: a specified carried arrow can require an actual [additional primitive cut](signed-cell-graph-predicate.md).

**Boundary.** The numerical feasibility argument still uses the released existence input. This is a reduction to balanced binary tests with an extension and replacement theorem. It does not give a new source-free proof of those tests, an ordinary free lattice approximating the entire system, or all the residue-field and placed operations in the arithmetic programmes.

## Quantitative and marked consequences

The [coding comparison](finite-depth-alphabet-coding.md) gives an explicit weighted depth budget for capped formulas. The [bounded signed-cut test](bounded-quarter-signed-cut-tests.md) keeps a positive margin after a certified finite approximation. For a graph added as a new name, [discrete-score grading](signed-graph-discrete-score-grading.md) is an extra condition: a primitive name by itself need not preserve the determination of signed weights.

The [conditional changes](conditional-maps-on-the-original-marks.md) and their [integral graph enlargement](permutation-arrows-and-arithmetic-volume.md) add actual arrows to this scalar comparison.
