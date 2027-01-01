# A short guide to the original absolute shtukas foundations

We want one geometry that can describe the same object over the reals and modulo every prime power. A shtuka over a finite field relates an object to its **Frobenius transform**: in characteristic $p$, Frobenius sends a scalar $x$ to $x^p$. The original project asks how to retain analogous maps together with the integral data that connect those different places. This guide starts with the original named objects. The [equation-first guide](research/foundations-rebuild/GUIDE.md) starts from a different primitive.

## Start with sixteen words

List the sixteen words made of four bits. Group their positions as $12|34$, $13|24$ or $14|23$. The word `0101` is read as `01|01` in the first grouping and `00|11` in the second. The word is the same; the rules attached to a pair of positions may read it differently. We call a grouping and its readings a **frame**.

A **mark** names something we must carry through a comparison: an input, an output, a cut, or an actual map between them. A **cut** keeps the directions visible above a chosen threshold; a **flag** is a nested family of cuts. The four single-bit flags agree across the three frames. The hard part is to keep the readings that use several bits, including readings from different frames in the same calculation. Moving the physical positions and carrying the readings with them is not the same as permuting the named readings on a fixed lattice. [One fixed model](research/intrinsic-comparison/sixteen-letter-fixed-carrier-mark-permutation-rigidity.md) excludes every nontrivial permutation of its fifteen marks.

## What the tests teach us

### 1. Check more than pairs

Two views may agree wherever both are defined and still fail to extend to three. In a [fixed three-frame example](research/astra63/B-001-tagged-compensation-triple.md), each view fixes two of six entries and requires total zero. Any two views leave room to adjust an unseen entry. The three views together fix all six entries and force total one instead. **Gluing** means producing a common record that satisfies all the views simultaneously, not just solving each pair.

### 2. Check more than the first layer

At **depth** $h$ at a prime $p$, calculations take place modulo $p^h$. Reduction of an already valid input can differ from solving the equations again: the two solutions of $2x=0$ modulo $4$ both reduce to zero modulo $2$, but the equation modulo $2$ admits both residues. The [marked interval test](research/intrinsic-comparison/saha-marked-interval-G004.md) finds a joint constraint that first appears modulo $4$. On the separate [repaired receiver](research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md), the specified factor at $7$ can be repaired while literal tests still detect two bits at $2$. A **receiver** here is a named output that collects specified inputs.

### 3. Say which kind of product works

An [external tensor product](research/intrinsic-comparison/packet-product-size-tensor.md) combines separate packets when the output size is the product of their sizes. That does not define a product where the factors share a word, a mark, or a hidden variable. In a shared calculation the same variable must satisfy both conditions. Solving once with a shared input and solving twice with independent inputs are different operations.

## Two ways to build the geometry

### Start with the original words

The native route uses a **lattice**, an integer span of independent vectors, as the underlying model for its specified word diagrams. It asks which maps preserve the actual cuts, the named projections back to them, and the real pairing used to measure volume.

- **Proved on stated models.** The [balanced product](research/intrinsic-comparison/sixteen-letter-balanced-product.md) gives a common integral model for the positive cuts at threshold zero. One [fixed signed pair](research/intrinsic-comparison/sixteen-letter-fixed-reciprocal-comparison.md) can be compared on the whole original lattice. The [native signed rank-456 core](research/intrinsic-comparison/sixteen-letter-fixed-UW-integral-signed-second-head.md#a-determinant-one-comparison-on-the-same-paired-core) has a determinant-one map, so it is invertible over the integers. Its literal rank-457 border is singular. A different rank-458 enlargement is invertible, but recovers the old border by restriction and projection, not as an invariant block.
- **More cuts on the same word.** On the specified word, [four cut levels](research/intrinsic-comparison/sixteen-letter-quarter-mixed-all-upper-cuts.md) can vary together on a pair of edges, and [six levels](research/intrinsic-comparison/sixteen-letter-quarter-two-mixed-upper-cuts.md) can vary together on three edges sharing an endpoint. The proof uses the actual joint rule for choosing the marked cuts. On a bounded range of levels it uses one sufficiently fine finite model, not a different one for each choice. This does not compare all edge configurations or preserve additional named cuts.

An integral repair can still change a real measurement. [Keeping the original third residual](research/intrinsic-comparison/cp391-retained-third-residual-bridge.md) gives compatible ordinary retractions at powers of five on one overlap. [Releasing one original arm](research/intrinsic-comparison/cp397-carried-arm-bridge.md) restores the ordinary images on another but makes its fixed marked word cost more in the real metric.

On one fixed CP397 chart, [integral metric probes](research/intrinsic-comparison/cp397-integral-riesz-anchors.md) read two original coordinates using the inherited inner product. If the probes must satisfy all the original hold equations, they need one extra digit at 11. Releasing just the strict fifth constraint for one probe removes that delay at the five tested primes. This is a readout, not equality of the probe Grams or a source prime-volume comparison.

On a fixed CP397 sign slice, the [original tensor receiver](research/intrinsic-comparison/cp397-sign-tensor-aggregate.md) recovers the ordered factors, even though its normalized aggregate loses prime depth. A [different integer representative](research/intrinsic-comparison/cp397-sign-representative-repair.md) makes the copies orthogonal at the old diagonal norms and preserves all named readings and the sharp finite raw caps. It changes the old mixed Gram. Separately, [weighted source copies](research/intrinsic-comparison/gaussian-finite-weighted-copy-law.md) retain the original named law exactly, so the native aggregate’s Gaussian limit cannot by itself identify that law.

- **Still open.** Use compatible maps for *all* original frames at once, including unequal depths and changes of alphabet, and identify the correct real volume on those same objects. [An integral isomorphism can still change real volume](research/intrinsic-comparison/sixteen-letter-eight-donor-real-covolume.md). The rank-456 benchmark does not derive its labels or companion maps from first principles.
- **Witt and condensed mathematics.** [Chapter 65](manuscript/65-witt-frobenius.md) constructs two maps when the parameter $q$ is raised to a power. One rescales the input of a series; the other multiplies copies of the series evaluated at different arguments. The integral model keeps both maps before inverting denominators. The [condensed comparison](research/condensed-witt/README.md) studies these operations as the parameter varies, and computes exact denominators and lattice changes in stated coefficient models. Recovering the marked coefficient lattice and both maps intrinsically on the actual absolute-shtuka overlap is still open.

Even when a polynomial can fit the values on every proper subset of the marked points, one polynomial over the integral ring may fail to fit them all. [The proper-subset test](research/condensed-witt/proper-subset-evaluation.md) computes the missing condition. The [coefficient functional](research/condensed-witt/integral-pushforward.md) detects it by checking whether the leading coefficient of the interpolating polynomial is integral. An independent projective model supplies this functional. Finding it on the intrinsic overlap remains open.

The same functional also gives a [map back from a composition](research/condensed-witt/composition-adjoint.md) of the supplied algebras. Modulo two, the simplest example has a nonzero return map whose outputs are all killed by the original forward map.

On a fixed raw bit register, an [ordered word move](research/condensed-witt/cubic-middle-native-operator.md) preserves the two marked cubic middle signals on one literal face. Requiring the second face or a named label loses the fresh signal. A [separate associated-graded test](research/condensed-witt/cubic-marked-face-two-physical-interfaces.md) recovers the final cubic coefficient without recovering the middle. Neither test constructs the intrinsic overlap.

A [raw lift on the same sixteen letters](research/condensed-witt/two-raw-cubic-legs-on-the-sixteen-letter-register.md) keeps both cubic stages. [Dropping the fourth-bit score](research/condensed-witt/cubic-fourth-bit-scored-deletion.md) preserves the divided arithmetic read but changes the scored comparison. [Keeping that score on the unchanged suffix](research/condensed-witt/cubic-marked-read-with-retained-fourth-bit-score.md) restores one limiting test, not the full scored overlap.

The [coupled two-row test](research/condensed-witt/cubic-marked-suffix-two-row-scored-test.md) detects a score that deletion or splitting into fixed pairs misses. The [separate finite route](research/condensed-witt/cubic-multirow-prime-interface.md) keeps both middle signals on outputs the original labels can reach. Its extra 3-adic digit is for the marked scalar, not for the whole word space.

There is an [external arithmetic check on the simplest Witt series](research/condensed-witt/one-letter-endpoint-content.md). Take the quotient of its two forward outputs, one at the center and one at a primitive root. Le Blanc's formula says exactly when the greatest common divisor of the coefficients drops as we read more terms. That divisor measures this one series comparison, not the integral change of basis or the inverse map.

### Rebuild from systems of equations

[AP-007](research/foundations-rebuild/GUIDE.md) starts with scores of equations and recovers ranks and arithmetic from them. It supplies a starting plane under stated inputs. On a specified tuple, the [equation-first comparison](research/foundations-rebuild/the-local-lattice-pairing-and-a-prime-sum-inequality.md) now bounds the change from modifying the tuple's lattice at a prime and uses its real height in the same comparison. The global bound still imports the source height theorem. For the original words, we have not identified that real size with the inherited joint pairing while keeping the same named maps at the depths the proofs need.

## Why this matters

The goal is to **derive** arithmetic comparisons in a common language. Sharing notation or getting the same number on one example is not enough. For each comparison, ask which objects and maps are the same, which hypotheses come from elsewhere, and where the proof stops.

## Where to go next

- [Original foundations PDF](manuscript/print/native/manuscript.pdf), [editable manuscript sources](manuscript/print/README.md), and [proof status](manuscript/STATUS.md).
- [Longer examples](GUIDE_NATIVE_DETAILS.md), [background](GUIDE_BACKGROUND.md), and [technical reading paths](RESEARCH_INDEX.md#technical-reading-paths-for-the-four-site-atlas).
- [Master plan](MASTER_PLAN.md#sixteen-letter-foundation) for the next structural tests; [exact replays](computations/README.md) for the finite checks.
