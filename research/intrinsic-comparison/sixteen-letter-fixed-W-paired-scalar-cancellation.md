# Paired scalar additions detect the twelve blind W directions

**Result (F0.7a).** On the [retiled max-9 allocation](sixteen-letter-integral-relative-U-with-degree-two-donors.md), it is possible to capture all twelve previously [blind scalar directions on the literal \(W\) comparison](sixteen-letter-fixed-W-scalar-obstruction.md) without losing the relative \(U\) isomorphism. The new free target on the overlap \(I=U\cap W\) has rank twelve. This is a joint repair of the indicated \(U\) and \(W\) data on this allocation, not a simultaneous \(U,W,I\) isomorphism, a whole-carrier comparison, or a bounded-entry result. The individually \(U\)-balanced [primal](sixteen-letter-fixed-W-primal-OR-obstruction.md) and [true-dual](sixteen-letter-fixed-W-dual-OR-obstruction.md) obstructions do not apply to these coupled scalar additions.

## Actual stock and marked maps

Per quarter, use six one-line inputs each of dense omission types \(\{2,9\}\) and \(\{2,12\}\), and six one-line targets each of types \(\{3,7\}\) and \(\{3,10\}\). The new inputs are present on the source of \(U\) and absent on \(W\) and \(I\); the new targets are present on the targets of all three cuts. Match each new input to its corresponding target by the unit coefficient. In addition, use the integral matrix \(L\) from the [exact replay](sixteen-letter-fixed-W-paired-scalar-cancellation.js) to read the old 26 scalar source coordinates into those twelve targets. These are 35 nonzero old-source arrows and 12 new matching arrows. Their endpoints agree on fixed heads 1 and 4, every source omits head 2 while every target contains it, and every carried label required on the source is present on the target. The new arrows kill the natural second-head image and land in that image, so their products with the other strict corrections vanish. No old mark is retuned on the old carrier.

The old retiled stock costs \(8,16,0,0\) units in these four masks; the exceptional allocation occupies none of these masks. The additional charge is 24 each, and the respective totals \(32,40,24,24\) are all below the calibrated \(1396800/28541\) units per mask. This counts original stock, not formal extra copies.

## Integral split and the intersection cost

The blind lattice \(N\) lies entirely in the first 26 old coordinates. The replay constructs an integral matrix \(B\) of twelve candidate basis rows from the exact old scalar equations and checks annihilation by every such equation, and
\[
 LB^{\mathsf T}=I_{10}\oplus\begin{pmatrix}0&1\\1&2483881\end{pmatrix}.
\]
This matrix is unimodular. Therefore the span of the twelve rows is primitive, so it equals the full integral kernel in their common rational span. It follows that \(L|_N\) is an integral isomorphism to the twelve newly available \(W\)-target lines, and the same section remains valid after every reduction.

On \(U\), the augmented matrix is triangular with the old rank-140 unit and an identity of rank twelve as its diagonal blocks. On \(W\), let \(A_W\) be the old split surjection and \(s_0\) a section. The enlarged map is \((A_W,L)\), with no new \(W\)-source. For outputs \((y,z)\), a section is
\[
 s_0(y)+(L|_N)^{-1}(z-Ls_0(y)).
\]
Its ranks are \(200\to180\), versus \(200\to168\) before the repair. This removes precisely the twelve named blind directions from the kernel; it leaves the other twenty. On \(I\) the new map is the graph of the old isomorphism and the new reads. Projection to the old target reproduces the old arrow, but the arrow into the enlarged target is not unchanged. The new comparison \(66\to78\) is primitive injective with free rank-twelve cokernel. A repair that also keeps \(I\) an isomorphism needs an additional construction.

From the repository root, replay against the pinned source files on Node:

```sh
node research/intrinsic-comparison/sixteen-letter-fixed-W-paired-scalar-cancellation.js research/intrinsic-comparison
```

The [sharp scalar tradeoff](sixteen-letter-fixed-W-scalar-I-tradeoff.md) fills any chosen number of intersection directions, at the same cost in independent $W$ detections under the stated frozen-core rules.
