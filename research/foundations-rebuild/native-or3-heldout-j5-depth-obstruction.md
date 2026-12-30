# An exact depth obstruction for the held-out J.5 readings

The [finite split launch](native-or3-split-launch-same-tape.md) keeps the original CP397 held tape on each literal tag. It does not transport OpenAI's two window reads through the original single-tape cap system. The counterexample below even holds when the transport can also consult both split-sheet taps.

## The source test

In OpenAI's [Proposition J.5 and example](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8279-L8342), choose \(p=q_j=7\), \(b\lambda_b\log7=1\), and independent fresh residue labels \(x,y\) with only floor-zero taps in a fixed sector \(I\). On \(1/2\le r<2\), the two rows before reduction are \(x+y\) and \(x+8y\), at heights 2 and 1. Their difference is \(7y\) and their coefficient determinant is 7. The source maximum is \(\max(2,3-1/r)\); adding the second form contributes \(\omega(I)(\log2-1/2)\) in the source model. Reducing the rows to their coefficients modulo 7 before making the readings identifies the rows and loses this positive contribution. The source proposition does not impose our requirement of a map on the original caps at the same depths.

## Exact collision on the unchanged launch

Write \(R=7^8\), \(A=k_0+7^4 k_1\) for the original ordered record, and \(x=k_0\bmod7,\ y=k_1\bmod7\) with least representatives. Take the two allowed old tapes \(A=0,7^4\), and in both draws set the fresh real coordinate of the box modulo 2 to 1, all other fresh coordinates to zero, and both prescribed split labels to zero. Then \(W=0\) in the balanced lift. The chosen real \(R\)-box is the least representative of \(A-1\); hence the actual actors \(V\) are \(R\) and \(7^4\) respectively.

They agree modulo \(7^h\) for every \(h\le4\), on either original tag, and their two actual conjugate split reads modulo 25 are both 1, since \(7^4\equiv R\equiv1\bmod25\). But the second row has residues 0 and 1 modulo 7, and \(7y\) has residues 0 and 7 modulo 49. Therefore neither the second row at depth one nor the gap at depth two is a set function of the corresponding same-depth original packed cap, even with both split taps. The first row at depth one is likewise not determined on this pair. No linearity assumption is needed.

Depth five is necessary and sufficient for recovering \(y\) from a prefix of the packed tape, even if the split taps are supplied: take the digit in position four of the recovered least representative modulo \(7^5\). This computes the actual rows on the same actor without resampling. But no additive map from the full old cyclic tape (or its Gaussian line) to an exponent-49 group can send \(7^4\) times a generator to a nonzero element; hence the gap is not recovered by making the linear target of the packed extraction shallower.

## What remains open

This is an obstruction for the unshifted single-tape representation, not a no-go for the two original limbs when separately retained, a relative depth shift, or an enrichment carrying full \(Z\). In fact the two raw limbs give independent least residues unconditionally. What is not proved is that these are type-\(I\) variables at the required floor taps, independent of the retained context in OpenAI's sense, with the original placement and inherited pairing. The fixed split launch is at 5, where \(k(7)=0\), and cannot itself supply the \(p=7\) row switch. Its verified split absorption and CP397 cap extraction are unchanged. No native determinant increment, common height, or Witt-chain transport is claimed.

Two independent source/native comparisons and an exact replay of the displayed collision were performed. No Lean compilation.
