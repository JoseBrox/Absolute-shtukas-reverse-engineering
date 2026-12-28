# Two held quotient metrics do not determine their joint metric on CHAIN45

**Absolute Shtukas · Original marked lattices.** Proof and replay by the Astra 6.2 Ultra score-projection worker, independently checked by the Callens-audit worker and the maintainer.

On the original 469-word chain, retain two three-generator marked quotient charts with a common literal unit. A single integral map preserves every canonical prefix as a lattice and induces an isometry on both charts at every prefix. At one prefix it nevertheless fails to be an isometry on their sum. The two charts both have nonzero internal mixed entries. This strengthens the earlier separate unary test to two actual held charts.

## Actual words and the map

Use the [CHAIN45 compiler][chain] and its original orthogonal auxiliary tags, with the original [word-quotient metric][metric]. In the receiver-0 block put
\[
 a=v_{12}=e_{95},\quad c=v_2=e_{103},\quad b=v_3=e_{102},\quad
 x=v_{11}=e_{104}+e_{111}-e_{112},\quad d=v_4=e_{105}.
\]
These are distinct scale-one primitive frame columns and silent on the original probes. The exact replay recovers the first receiver's full basis, including \(v_{11}\), from the pinned compiler; that unit is not introduced by a change of basis to simplify the Gram matrix.

In one placement pre-adjoin all five on tag 0. In the other move \(b,x\) together to tag 1, keeping \(a,c,d\) on tag 0. On the full two-tag integral primitive frame let \(U\) interchange the two copies of \(v_3\) and separately the two copies of \(v_{11}\), fixing every other basis element. All canonical lattice prefixes are preserved: a given canonical column is present with the same scale on both tags. Before the step introducing \(v_3\) even the full canonical prefix is fixed pointwise. The graded raw image counts on the two augmented chains agree at every absolute cap, and all old probes keep their values because the moved columns are probe-silent. This does not claim that early tagged raw image *sets* are literally equal under the identity map, or that \(U\) preserves the full metric on the canonical span at later steps.

At prefix \(i\) take the images of the named spans \(A=\langle a,c,d\rangle\) and \(B=\langle b,x,d\rangle\) in the real quotient by the same canonical prefix, using the quotient inner product. Their intersection is the image of the literal common generator \(d\) while it survives, and zero after it enters: the distinct unentered primitive frame axes are independent in this quotient. The map \(U\) induces a map on these quotients because it preserves the canonical spans. It is an isometry on \(A\) since all three named vectors stay fixed. Its action on the \(b,x\) part of \(B\) moves both to an identical orthogonal copy with the same quotient metric. Before \(d\) enters it is perpendicular to \(b,x\) and to the preceding canonical columns on its tag (those columns are \(v_0,v_1,v_2,v_3\)); afterwards \(d\) is zero in the quotient. Thus the same induced map is an isometry of \(B\) and agrees on the intersection. This reasoning concerns marked quotient subspaces. In fact \(U\) does not commute with the orthogonal representative map \(\pi_2\): on \(b^{[0]}\), the correction \((v_0-3v_1)/16\) lies on tag 0 in \(U\pi_2 b^{[0]}\), but on tag 1 in \(\pi_2 U b^{[0]}\). They represent the same quotient class, not the same ambient vector. At prefix \(i=4\) the ambient inner product of \(v_1^{[0]}\) and \(v_3^{[0]}\) is \(2\), while that of their images is \(0\).

## Failure on the sum at the second prefix

At \(i=2\), the two original columns on each tag are
\[
 2(e_{95}+e_{103}-e_{111}),\qquad 2(e_{102}+e_{103}-e_{104}).
\]
In the order \((a,c,b,x,d)\), eight times the exact quotient Gram matrix in the together placement is
\[
 \begin{pmatrix}
 5&-2&1&2&0\\
 -2&4&-2&4&0\\
 1&-2&5&2&0\\
 2&4&2&20&0\\
 0&0&0&0&8
 \end{pmatrix}.
\]
In the split placement the cross block between \((a,c)\) and \((b,x)\) is zero; the held chart submatrices do not change. Their Gram determinants (squared covolumes) are \(1/4\) and \(3/2\), and their internal mixed entries \(\langle a,c\rangle=-1/4\) and \(\langle b,x\rangle=1/4\) are nonzero. The full Gram determinants (squared covolumes) are \(1/8\) together and \(3/8\) split. More directly, the squared quotient norm of the literal mixed mark \(c-x\) is \(2\) together and \(3\) split.

With the intersection line of squared norm one retained, the normalized volume ratio \(\det G_{A+B}\det G_{A\cap B}/(\det G_A\det G_B)\) is therefore \(1/3\) together and \(1\) split.

A finite check on the literal first thirteen columns compared 224 direct ordinary modular image lengths (two placements, fourteen prefixes, primes 2 and 7, and depths 1 through 4), and replayed the two held chart determinant histories. The equality at all caps and prefixes used above follows from the actual primitive frame and the quotient-map argument, not from this finite check.

Thus a common integral comparison, which already agrees isometrically on both held quotient charts, need not preserve mixed real readings on their sum. No alternative isometry preserving all five marked quotient vectors can repair that numerical mismatch. Holding a missing cross or exact per-tag incidences could resolve it. The example is not an obstruction to arbitrary unmarked isometries, a universal gluing theorem, or a failure of any source's scalar volume comparison.

[chain]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea7f6a4345ef9a7ca0a14bd3e809ae03b4634f87/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md#L7-L35
[metric]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2bad15844890e7014a5cf882b3759a294fa55982/research/foundations-rebuild/one-crossed-reading-for-joint-coarea-on-the-original-469-word-chain.md
