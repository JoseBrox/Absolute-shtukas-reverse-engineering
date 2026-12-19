# Why the mixed fourth-head isomorphism does not propagate through the four fixed ports

The original [mixed high comparison](sixteen-letter-mixed-high-fourth-head-unit.md) is a genuine integral isomorphism \(P_5\to X_4\) of rank \(68\). It does not extend through the fixed shared-head anchor using the four candidate blocks below. The obstruction is an exhaustive computation on the full indicated marked spaces, not a search over a bounded list of coefficient vectors.

## Fixed diagram and equations

Use the original pure tail-zero anchor with its fixed first-head retraction. The tied tensor-square donor uses the original normal masks \(2,3,6,7\). Its first-head and fourth-head shears independently use the physical tail \(2\) or \(10\). All four choices give commuting donor retractions and integral donor fourth-head restrictions on the two indicated normal fibers.

Allow arbitrary coefficients on the following mixed fourth-head blocks:
- upper blocks from pure \(7\) to tied square \(3\) and from tied square \(7\) to pure \(3\);
- lower blocks from pure \(6\) to tied square \(2\) and from tied square \(6\) to pure \(2\).

Each is required to send the old fourth-head negative summand to the positive summand and preserve the literal first-head sign. Other physical bits are unrestricted. Write \(F\) for the fixed first-head correction on these charts. In the first-head gauge \(I-F\), a proposed upper block \(H\) and its lower companion \(L\) propagate by the sum \(LF_{\mathrm{upper}}-F_{\mathrm{lower}}H\). Impose preservation of every literal carried fourth-head cut for the upper block, lower block, and this whole sum. We do not impose separate vanishing of the summands in the last expression. No independent new top-to-bottom correction or other mixed blocks are allowed.

## Exact reduction modulo two

In the two directions the carry equations are integer homogeneous systems of widths \(248+180\) and \(144+98\), with respectively \(825\) and \(1{,}206\) nonzero rows before removing repetitions. Their rational ranks are \(397\) and \(240\). The [independent replay](sixteen-letter-mixed-high-fourth-head-propagation-obstruction.py) computes integer necessary bases by exact row arithmetic, removing common content and reducing with odd pivots. These bases reduce to independent rows of ranks \(397\) and \(240\) modulo two, giving allowable dimensions \(31\) and \(2\) for the binary forward and return variables. Reducing the unrepaired forward rows alone would give a larger space and would introduce spurious isomorphisms.

The quotient of the actual high partner restriction by the primitive diagonal images has a three-dimensional pure component and a \(33\)-dimensional donor component. The donor map is an integral unit. For each of the three nonzero binary return vectors, compute the image of the entire forward binary kernel in the \(3\times3\) Schur correction space. Their cardinalities, up to ordering of the return basis, are \(1,2,2\). None gives an invertible Schur complement modulo two, for any of the four independent donor-tail choices. With a zero return vector the pure defect is unchanged. An integral unit would reduce to a unit modulo two, so no propagation with these four blocks can preserve the high unit.

As a positive control the replay uses the same physical bases and reconstructs the known unpropagated high unit, with whole determinant \(-1\) and normalized Schur complement \(-I_3\). Omitting its lower companion blocks leaves respectively \(10\) and \(48\) nonzero propagated fourth-head mark pairings. Thus the obstruction concerns simultaneous marked propagation, not the high restriction by itself.

This does not exclude other donor gauges, new marked blocks, a different pure anchor, or a more general mixed original carrier. A [separate direct-block obstruction](sixteen-letter-active-dual-graph-direct-port-obstruction.md) rules out one active dual degree-one graph source for several original targets, without addressing multi-step paths. The four-block computation is due to the signed construction worker, with an independent reconstruction of the native bases, odd-pivot saturation, and full Schur checks by its paired reviewer.
