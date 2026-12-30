# Two maximal proper gluings for the fixed CP397 alphabet comparison

Keep exactly the two [original CP397 charts and held non-product alphabet change](./cp397-nonproduct-alphabet-marked-overlap.md): physical site reflection σ=(0 2), literal alphabet transposition τ=(01 12), and named held pair-word 23, which τ fixes. The full four-mark images match over all rings but their original inherited quotient norms disagree in general. There are exactly two maximal linear mark refinements on which the original norms agree, and both are realized by actual integral raw isometries. Their overlap reveals two separate dyadic cap failures.

## The two actual branch maps

Write X for the original four aggregates on the 168-axis pinned F/G stock. The old four reads are
```
J=X₁,   a=2X₀+J,   b=2J+X₂,   c=2X₂+X₃.
```
On the fixed reflected chart the corresponding native coordinates read a′=2J+X′₀, b′=J+2X′₂, c′=X′₂+X′₃. Enforcing the literal τ labels forces, over the reals,
```
X′=(X₂,J,X₀,X₃−δ),     δ=X₀−2X₂.
```
The squared inherited full four-mark quotient form uses the fixed weights (4,4,4,3)/6 on the aggregates, by equal distribution over the original six tags at each site. Thus the reflected minus old energy is exactly δ(δ−2X₃)/2. A linear refinement on which these **original full-observer norms** agree must lie in one of the two hyperplanes
```
P: X₀=2X₂,           M: X₀=2X₂+2X₃.
```
Indeed a product of two distinct linear forms vanishes identically on a linear subspace only when one restriction vanishes identically. This is a maximality statement with the two original quotient norms held fixed; a further refinement that changes what is minimized is a different metric problem.

Both hyperplanes split primitively in the old raw source: in each case solve for X₀ using one actual unit source-tag axis. On P apply the actual physical reflection σ. On M follow σ with sign reversal of every original axis of origin 3, including its tied copies and its free axes, not of all axes arriving at site 3. This sign change preserves the homogeneous tied/zero F/G equations and the original orthonormal metric. On M it supplies precisely X′₃=−X₃ as required by the literal labels. Both maps are true raw integral isometries on their original branch to the corresponding reflected branch. In particular they act on the literal vectors and their caps, not just on the isomorphism classes of the observed images.

Use A₀=a−J and B=b−2J. Over any coefficient ring, the branch P image is A₀=4B and the branch M image is A₀=4(c−B), with J,B,c arbitrary. These are exact labelled images, obtained by substituting the original split equations, without dividing by 2. At the real level the four marks determine the four aggregates. Their original least raw vectors are the equal-tag distributions, and thus already lie in their corresponding branch. The isometries transport those vectors exactly. They do not imply that the least-vector selector descends through a fixed unshifted dyadic cap: adding 2^h to X₃ on P changes no 2^h-level mark, but changes each original site-3 least coordinate by 2^{h−1}/3, nonzero at that depth. Away from 2 and 3 the relevant division by six is a unit.

## Three different dyadic overlap images

For a fixed modulus m, use the same actual raw observer in each definition:

1. Reduce the literal integral overlap P∩M and then read it.
2. First reduce the two raw branches, intersect them in the **same raw cap**, and then read.
3. Intersect the two **separately projected** marked cap images.

All three have A₀=4B. Their additional conditions on d₀=c−2B, over R=Z/m, are respectively
```
d₀=0,           2d₀=0,           4d₀=0.
```
For the first, the actual integral equations force X₃=0. For the second, their difference after reduction only gives 2X₃=0, and X₃=d₀ is directly read on P. For the third, subtract the two projected equations; those equations are sufficient at each branch because its X₀ solution is primitive. Thus at 2^h for h≥2 the image sizes are in ratio 1:2:4; at depth one they are 1:2:2, and they coincide at odd modulus. The source vector with aggregate 2^{h−1}e₃ witnesses the extra raw-intersection reading. For h≥2, 2^{h−2}e₃ on P has an alternate representative on M with X₀=2^{h−1}; its image is in the projected intersection but not the raw-intersection image.

## A reduced scalar metric test can falsely pass

The cleared polynomial F=2(Q′−Q)=δ(δ−2X₃) descends to these marked caps modulo 2^h for h≥2. Indeed the ambiguity δ↦δ+2^(h−1) changes F by a multiple of 2^h. This is just an integer polynomial test at finite depth, not a real norm over a finite field.

For fixed J,B the number of marked pairs with F=0 modulo 2^h is h·2^(h−1). To count, both δ and δ−2X₃ must be even. Dividing by 2 turns the test into a product being zero modulo 2^(h−2). There are (k+2)2^(k−1) pairs with zero product modulo 2^k (grouping a nonzero first factor by valuation and then adding the zero case). Lifting each divided coordinate once and retaining the two choices of X₃ gives h·2^h raw pairs; exactly two share each marked pair. The two actual branch images have union size 2^(h+1)−4 for the same fixed J,B. These counts agree at h=2,3 but differ already at h=4. In particular the actual X=4e₀ has (J,B,c)=(0,0,0), A₀=8 modulo 16, and F=16≡0, yet no representative in either real-isometric branch gives those marked values. Thus reduced equality of the old scalar polynomial is weaker than being a reduction of one of the true isometries.

## Exact branch coherence and its dyadic boundary

The full sign reversal on origin 3 is integral over Z but does not fix every site-3 contrast on the common overlap. At R=Z_(2)∩Z_(7), use instead the following Householder map on the six original origin-3 tag coordinates: subtract (X₃/3) times the all-ones vector, make exactly the same change on their tied copies, and leave all free coordinates unchanged. The six weights are equal. This map is an involutive raw isometry, flips X₃, and fixes the entire zero-sum subspace. Therefore the P map σ and the M map σ followed by this isometry agree on the actual integral overlap, including every reduction of that overlap at 2 and 7. It is not a map preserving the extra raw overlap that appears after reducing the separate branches first.

In fact *no* such pair of branch isometries, agreeing on the actual integral overlap and realizing the marked outputs, can agree on the full raw cap overlap at any depth 2^h. Pull the reflected chart back by σ. The maps agree on the common aggregate kernel and are isometric there. Their unique rational linear extension to P+M preserves the squared norm of the component in that kernel and transforms the aggregate component by X↦(X₀,X₁,X₂,X₃−δ). To see this, compare the pairing with every common kernel vector on each branch and extend by linearity; the orthogonal aggregate least space maps into itself. For the actual one-tag e₀ (with its tied copies), the squared raw norm is 4 and its image under the extension would have squared norm 9/2. Such an image cannot be dyadically integral on the original raw coordinates. Now take 2^(h−1)e₃ on P and 2^(h−1)(e₃+2e₀) on M. They coincide in the actual raw cap at 2^h. Equality of their transported raw caps would make the image of e₀ under that extension dyadically integral, by subtraction and division by 2^h. This contradicts the calculated norm. Thus coherence is exact on the cap of the actual integral overlap but cannot extend to the additional classes in the intersection of raw branch caps.

Even without requiring exact agreement on the integral overlap, full raw-cap agreement is impossible at any fixed h≥2. Indeed it would imply agreement modulo 2^h of the two kernel isometries O₊,O₋ on every actual aggregate-zero vector, hence on the semilocal kernel. Let γ₃ be the contrast component of the literal e₃, so 2γ₃ lies in that kernel over Z_(2). Compare the same two marked representatives as above, and let Φ₋ be the rational extension using the minus kernel action and the required aggregate map. Dividing the unscaled difference by two gives Φ₋(e₀)+(O₋−O₊)γ₃/2. For h≥2 the second term is dyadically integral, and the first again has nonintegral norm square 9/2. They cannot sum to an integral vector as full cap agreement would require. The threshold is sharp: at h=1 the independent plus and full sign-minus maps coincide modulo 2, though they do not agree on the actual integral overlap. If exact overlap agreement is required, the Householder pair supplies the best possible full-overlap repair with one fewer output bit: on any common raw cap at 2^h, X₃ is killed by 2, so the subtractive correction (X₃/3)·1 vanishes modulo 2^(h−1).

There is also no pair of globally integral raw branch isometries agreeing on their full actual overlap. After pulling back by σ, their common restriction to the aggregate kernel is a lattice isometry. The norm-one vectors span exactly the old free part; in its orthogonal complement, the norm-six shortest vectors span the origin-3 six-tag contrast lattice, since the other sites have contrast-root norm eight. Thus the common restriction preserves that contrast lattice. The contrast component of a raw tag of site 3 with aggregate 1 lies in the class γ=e_tag−(1/6)·1 modulo the integer origin-3 contrast lattice; for aggregate −1 it lies in class −γ. The actual e₃ on P forces the induced common lattice map to send this input contrast class to γ. The actual e₃+2e₀ on M has the identical input site-3 contrast but must be sent to −γ. Other contrast blocks and the aggregate component cannot affect this class, by orthogonality and preservation of the norm-six sublattice. The class γ has order six, so the two requirements are incompatible. This does not deny the two separate integral branch maps; it denies agreement on the entire raw overlap from a single pair of such maps over Z.

Neither branch is a global alphabet action or a fix of the earlier independently held singleton 0. What is proved is one actual transport on each of the maximal real-compatible refinements of the held-pair chart, with a precise failure of interchange of reduction, raw intersection and projected observation.

The [exact cap replay](../../computations/support/cp392-cp397-actual-overlap-refinements.js) checks the marked images, counts and the depth-16 impostor on the actual aggregate coordinates. The [CP392 fixed-cut companion](./cp392-stationary-high-fixed-cut-transport.md) is a different original chart comparison, with stationary high labels and a separate graded obstruction.
