# A rank obstruction for reversible cloud maps with a common word register

**Absolute Shtukas · Equation-first foundations, AP‑007.34k boundary.** Proof by the Astra 6.2 Ultra score-projection worker, independently verified by the Callens-audit worker and the maintainer. The entropy estimate used here is the earlier four-reading result.

The four-reading obstruction is not limited to permutation tensors. It also applies to a lossless linear class with arbitrary auxiliary dimension and signed coefficients, as long as a single literal output word register retains the exact tap projections.

## Exact hypothesis and rank law

Use the original full-word alphabet \(W=(\mathbf F_2^3)^n\), \(D=|W|=8^n\), and the actual coordinatewise readings \(a,b,c,e=c+ab\) from [AP‑007.34k, §17][paper]. Work over \(\mathbb Q\). Use one output space
\[
 V=\bigoplus_{z\in W} V_z,\qquad \dim V_z=k>0
\]
with its literal word label. The tap projector for a reading \(f\) and a value \(s\) is the identity on the summands with \(f(z)=s\) and zero elsewhere.

For each ordered input \((x,y)\), let \(B_{xy}:\mathbb Q^k\longrightarrow V\) be linear. Assume the concatenation of the \(D\) maps at each fixed \(x\) is an isomorphism onto \(V\), and likewise at each fixed \(y\). Also require the image \(U_{xy}\) to be invariant under all three output tap projector families for \(a,b,c\). This is an exact no-erasure condition; it does not follow just from small weighted transport cost. The product of the three literal projectors is the projection onto \(V_z\) because the three readings together name the full word. Hence
\[
 U_{xy}=\bigoplus_{z\in W}(U_{xy}\cap V_z),\qquad
 r_{xyz}:=\dim(U_{xy}\cap V_z).
\]
The three sums obtained by fixing two indices and varying the third equal \(k\). Fixing \(x,y\) gives the dimension of \(U_{xy}\); fixing \(x,z\) or \(y,z\) follows by projecting the corresponding direct sum onto \(V_z\) and using invariance of every summand. Thus \(r_{xyz}/(D^2k)\) is a joint law with independent uniform marginals on every pair of full words. This law counts exact ranks, not coefficient magnitudes or singular values.

For each of the four readings \(f\), let \(K_f\) be any uniform bound on the number of output values allowed by the actual local tap for a fixed pair \((f(x),f(y))\). In other words, the sum of the allowed literal projectors must fix \(U_{xy}\); the list depends only on the two input tap values. Every outcome of the rank law then respects those lists. Consequently,
\[
 H(f(Z)\mid f(X),f(Y))\le\log_2 K_f,\qquad
 \sum_{f=a,b,c,e}\log_2 K_f>0.07619n.
\]
The last step is the [existing whole-word entropy estimate][entropy], which uses the pairwise uniform full-word marginals and therefore applies to this rank law. It is not a tensorization of the earlier one-letter bound. In particular no exact singleton local decoder at every tap exists in this class, for any auxiliary dimension.

## Sharp list size when three literal taps are exact

Suppose \(K_a=K_b=K_c=1\). Their three decoded strings specify one literal \(z\); since \(U_{xy}\) has dimension \(k\), it must be all of \(V_z\). The two fixed-input isomorphisms now imply that \(z\) is a Latin word operation. Write its three block rules as \(A(x_a,y_a),B(x_b,y_b),C(x_c,y_c)\). Each rule is separately bijective in either argument with the other fixed: a collision would give a collision in the full word operation by fixing the other two arguments. This is a block statement, with no assumption of coordinatewise operations inside a block.

Fix arbitrary input \(e\)-strings \(s,t\). Choose \(x_b=0^n,\ y_a=0^n,\ x_c=s,\ y_c=t\); then \(e(x)=s,\ e(y)=t\) for all remaining choices. Choose \(x_a\) with \(A(x_a,0^n)=1^n\). As \(y_b\) varies, \(B(0^n,y_b)\) ranges over every string. Therefore
\[
 e(z)=C(s,t)\mathbin\oplus B(0^n,y_b)
\]
ranges over all \(2^n\) strings for **every** fixed input pair \((s,t)\). The last tap must keep the entire \(n\)-bit output list, not just a list of exponential size with a small exponent. This is sharp: the ordinary coordinatewise XOR on \((a,b,c)\) with an unrestricted \(e\)-list satisfies the hypotheses, with the identity on the auxiliary block.

## This class is genuinely broader than fixed-coordinate Latin words

Take \(k=2\), a nonzero \(\delta\in W\), and an integer-valued \(t(x)\) taking the values \(0\) and \(1\). Send the first input basis vector to \((1,t(x))\) in \(V_{x+y}\) and the second to \((0,1)\) in \(V_{x+y+\delta}\), with addition in the original binary words. For fixed \(x\) or fixed \(y\), every output block receives one vector of each type, giving determinant \(1\) on that block in the indicated order. All the images split over words, hence preserve the tap projectors. For a fixed \(z\), as both input indices vary the rank-one images in \(V_z\) have three distinct directions, \((1,0),(1,1),(0,1)\). No single fixed word-respecting output basis makes all these lines coordinate axes. This example only verifies the strictly larger reversible class; it does not have compatible singleton lists.

An exhaustive check of the sharp XOR control at \(n=1,2,3\) covered 64, 4,096 and 262,144 ordered input pairs, respectively. Every conditioned \(e\)-input cell has its full list. The argument above proves the conclusion for all \(n\) and all three separated block rules, not just for XOR.

The result gives an exact readout obstruction, not a scored-price lower bound for arbitrary cloud constructions. It does not cover noninvertible, approximate, or lossy contractions, images not invariant under the tap projectors, or a proposed tensor with no such literal decomposition. It does not establish AP34n’s simultaneous variation or AP34a’s real pricing.

[paper]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/print/equations-on-copied-words.tex#L814-L845
[entropy]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d1dbb760835ca594dd0ba0986f4db1a204778c05/research/foundations-rebuild/audits/sharp-single-letter-latin-obstruction.md
