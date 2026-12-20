# Pairwise partitions need not give a common partition in the released abc caller

The [exact moving-frame comparison](rational-abc-moving-frames-on-a-common-entropy-partition.md) uses one common partition of the input flags. This hypothesis genuinely restricts the released proof. In an admissible input to the quantified caller M75062, three actual bounded translated flags admit exact split partitions **pairwise**, including their local specializations, but no common split partition for the triple. The obstruction also survives the original label-transport requirements. This is a counterexample to inserting the split hypothesis into every caller input, not a counterexample to the source theorem.

All references below use the mirror pin and provenance described in [CP-096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md). These are mathematical deductions from the available source declarations, not a new Lean build.

## A binary shear on actual source coordinates

Take two allowed binary coordinates with labels \(r,s\), and the actual source flags for the singleton partitions \(r\) and \(s\), divided by \(\sqrt{\log 2}\). Write these normalized flags as \(X,Y\). Their laws are standard Gaussian. The finite permutation
\[
  (r,s)\longmapsto (r+s,s)\qquad\text{over }\mathbf F_2
\]
is an allowed renaming, as in [M85227](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M85227.lean#L42-L75). Write \(Z\) for the actual translate of \(X\) by this shear. The shear fixes \(Y\) and fixes the joint two-bit partition. The source addition \(\boxplus_2\) of the two singleton flags comes from that joint partition; equivariance therefore yields
\[
  X\boxplus_2Y=Z\boxplus_2Y.
\]
Nevertheless \(d(X,Z)^2=2\). The partitions \(r,r+s\) have entropy \(\log 2\) separately, and their joint partition has four equal cells and entropy \(2\log 2\). The source distance identity in [M35644](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M35644.lean#L129-L138) gives the unnormalized squared distance \(2\log 2\). A common Boolean \(L^2\) realization would make the displayed addition cancellative, which is impossible.

Each pair does have a genuine common partition: \(X,Y\) come from independent singleton directions, \(Z,Y\) are their image under the displayed shear, and \(X,Z\) are obtained by the opposite shear fixing \(r\). The physical renamings transport the actual local specializations and preserve that exact splitting. This distinguishes failure of a simultaneous partition from a failure of any one pair.

## Bounded actual flags and the quantified input

Use the original clipping and integer-grid operator with
\[
 q(t)=\operatorname{clip}_{[-256,256]}(\lfloor16t\rfloor).
\]
Its finite cuts are actual admissible steps on the normalized source flags, and quantization commutes with the finite renamings. In each known singleton model the \(L^2\) distance from the input to \(q/16\) is at most \(\varepsilon=(1+\sqrt3)/16<3/16\). The rounding error is at most \(1/16\); the squared clipping error is bounded by the standard Gaussian fourth moment divided by \(16^2\). Let \(X_0,Y_0,Z_0\) be the three quantized and divided flags. If their cuts lay in a common partition, translating both by the same \(Y_0\) in its actual Boolean model would preserve their distance. The source addition is [1-Lipschitz in each argument](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M10674.lean#L45-L56); the exact unrounded equality makes the distance of these two translated outputs at most \(4\varepsilon\). It would follow that \(\sqrt2\le6\varepsilon<9/8\), a contradiction. Each pair of quantized flags still sits in its moved singleton model.

For the literal [M93939 record](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M93939.lean#L15-L36) used by [M75062](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M75062.lean#L12-L23), take the three translations to be identity, coordinate swap and the displayed shear, with \(N_v=-1,-2,-3\) and \(H=3\). The base flag is \(q(X)\); the actual translated flags are the three bounded flags just considered. The matrices \(\left(\begin{smallmatrix}1&-N_v\\0&1\end{smallmatrix}\right)\) have determinant one, distinct first-row directions and the required height. Their moving evaluations at \((u,1)\) are transverse for \(u\ge0\). Choose two distinct typed label names and make the separate integer-valued label functions identically zero. Then the original label disagreement is exactly zero for these renamings. This is an allowed instance of the quantified input, not a statement about which witness the proof chooses for a particular label approximation problem.

In fact the failure is not caused by zero labels. For legitimate source label data, first obtain the source's label-transport witnesses using the zero **entropy flag**. The labels and the finitely many witnessing renamings depend on only finitely many coordinates. Place the two new entropy bits outside their union and compose each witness with the indicated permutation on the new bits. These added permutations fix every original label, so the exact original label-transport estimates are unchanged, and the original witnesses fix the new entropy inputs. This gives another admissible record with the same label data and the nonsplit triple. It does not assert that the original existence proof chooses this record when presented with a fixed base entropy flag.

## A separate moving-node boundary

The one-frame case of [M70770](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M70770.lean#L42-L77), under its original size guard, can take \(N=-1\), the binary shear as translation, and moving point \((0,1)\). Both frame forms evaluate to one there. Evaluation on the actual nested coefficient domains is their largest allowed step, so the derived flag is \(q(Z)\) itself. It lies outside the original fixed model of \(X,Y\): for any \(V\) in that model,
\[
 d(V,X)=d(V\boxplus_2Y,X\boxplus_2Y)
        =d(V\boxplus_2Y,Z\boxplus_2Y)\le d(V,Z).
\]
Hence \(d(V,Z)\ge1/\sqrt2\), and quantization leaves a positive gap. The derived flag can still lie in a **different** model.

The positive split transfer thus applies when the actual chosen translations stay in a common partition, not just when they satisfy the separate label coupling. The released callers and their residue or tangent bounds are not refuted. The next comparison must retain genuinely nonsplit joint data, or establish that a specific construction in the proof never needs the nonsplit input exhibited here.
