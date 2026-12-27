# Common actions and one fixed-row lift obstruction on the original two-seven arrays

The AP-007.33h [focus note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0118c633a94682c4adc9497c79888f02661981c6/mailbox/replies/AP-007-33h-focus.md) asks for depth-compatible actions preserving two arrays and a fixed row. It does not specify those actions or its directional gain. Here is a finite check on the separate original AP26c.2 admitted arrays. Its positive part gives two specified, compatible linear actions with exact source map identities. Its negative part gives one lower action that cannot lift with a fixed row. It neither tests the unspecified 33h actions nor establishes a directional gain for the mixed determinant.

## The fixed data

Take the actual \(R\ge-3\) [third-view cut](../foundations-bridges/a-third-cut-loses-the-ordinary-named-comparison-at-two-and-seven.md), not a rank replacement. Keep the two physical tags \(\mathsf A,\mathsf B\), their original common ordered output coordinates, and the prescribed physical tensor transport on \(\mathsf B\). Write \(q=14,b=-4441\), and \(U=\langle e_1,e_4\rangle\). Both arrays have \(LL=q^2e_1,MM=q^2e_4\); their remaining actual columns are
\[
\begin{array}{c|cc}
  \mathsf A & LK=(2q,7bq,0,0)& HL=(7q,0,2q,0)\\
  \mathsf B & MH=(0,7q,0,2q)& KM=(0,0,2q,7bq).
\end{array}
\]
Work at 7. Let \(R_h=\mathbb Z/7^h\) and \(M_{\gamma,h}\subset R_h^4\) be the actual image of the four original columns for tag \(\gamma\). These are absolute ambient caps. Reduction \(M_{\gamma,h+1}\to M_{\gamma,h}\) is onto because the same integer column array is reduced; no new intersection or saturation is taken. Fix the literal row \(e_2^*\) on the whole target, not just its restriction below. A common action uses the same matrix on both ordered coordinate lists and never identifies or exchanges the two tags.

## Two exact compatible actions and their order

Take \(S:x_3\mapsto2x_3\) and \(K:x_3\mapsto x_3+x_2\), with all other coordinates unchanged. Both fix the whole ambient \(U\) pointwise and leave \(e_2^*\) fixed. They preserve the actual two image lattices over \(\mathbb Z_{(7)}\): the third coordinate of either lattice is in \(q\mathbb Z_{(7)}\), and \(q e_3\) is itself in each image, by
\[
 HL-LL/2=2q e_3,\qquad KM-b\,MM/2=2q e_3.
\]
There are actual source automorphisms in the original four-column bases. The only changes of basis vectors on each source are as follows; the names in this table indicate domain basis vectors, not renamed target slots.
\[
\begin{array}{c|cc}
    & S_{\gamma} & K_{\gamma}\\\hline
 \mathsf A & HL\mapsto2HL-LL/2
     & LK\mapsto LK+(7b/2)HL-(7b/4)LL\\
 \mathsf B & KM\mapsto2KM-b\,MM/2
     & MH\mapsto MH+(7/2)KM-(7b/4)MM .
\end{array}
\]
For \(T=S,K\), these satisfy \(T A_\gamma=A_\gamma T_\gamma\) on the whole source, where \(A_\gamma\) is the original column map. Their determinants are 2 and 1, respectively, units at 7; both fix the two paid source labels exactly. These are equations with the same original arrays. They allow the displayed changes of the two donor coordinates, not arbitrary mixing of labels and not pointwise fixation of every donor. Reduction gives the same compatible action at every cap.

On the actual cap-49 images \(x_2=0\), so \(K\) acts identically there, not on the ambient \(R_2^4\). With the rightmost map acting first,
\[
              SK(v)-KS(v)=x_2 e_3 .
\]
Thus the orders agree on both actual cap-49 arrays and disagree on the actual cap-343 \(LK\) in \(\mathsf A\) and \(MH\) in \(\mathsf B\) by \(49e_3\) and \(98e_3\), respectively. The fixed row and the paid columns are unchanged even at cap 343. This measures a genuine new carried change in the named \(e_3\) direction; no support function, score gain or norm inequality is asserted.

## A weaker lower stabilizer need not lift

Consider the common linear stabilizers of both absolute image sets, requiring \(e_2^*\) fixed and \(U\) preserved **setwise**, with the actual paid columns fixed modulo the cap. On the lower cap the two tagged images are respectively \(7R_2 e_1+7R_2 e_3\) and \(7R_2 e_4+7R_2 e_3\). Therefore \(D=\operatorname{diag}(2,1,1,1)\) belongs to this lower group. Its two paid-column constraints at that cap are vacuous because the paid vectors reduce to zero. This \(D\) does not fix ambient \(U\) pointwise.

For any actual cap-343 vector the respective carry identities are
\[
  2x_2=7b\,x_1\quad(\mathsf A),\qquad 2x_2=7\,x_4\quad(\mathsf B)
       \pmod{343}.
\]
They follow on all four actual columns, including the paid ones. The fixed upper row therefore determines \(x_1/7\bmod7\) or \(x_4/7\bmod7\), where the notation means the canonical quotient of a class divisible by 7. In \(\mathsf A\), all lifts of the lower \(LK\) class \(28e_1\) have \(x_2=49\); all lifts of \(D(28e_1)=7e_1\) instead have \(x_2=98\). No fixed-row cap-343 action can descend to \(D\), even as a function on those actual image sets. Thus the transition of these setwise-\(U\) stabilizers is not onto.

For comparison, at cap 343 the common map \(H(x)=(2x_1,x_2+(7b/2)x_1,x_3,x_4)\) preserves both actual image sets and reduces to \(D\) on their lower image sets. This follows from the same carry identities: for \(\mathsf A\) the row doubles with \(x_1\), and for \(\mathsf B\) the correction vanishes because \(x_1\) is divisible by 49. The third coordinate is free in \(7R_3\), the active outer coordinate in \(7R_3\), and the other outer coordinate in \(49R_3\); these descriptions follow from the displayed columns or the exact enumeration. This relaxed lift preserves the actual marked subgroup \(q^2(R_3e_1+R_3e_4)\) setwise but not the full ambient \(U\), the fixed row, or the paid upper vectors pointwise. It is not a lift in the prescribed stabilizer group.

The stronger pointwise-\(U\) condition is different. On the lower raw arrays any such common linear action fixes their two named outer directions and acts on their intersecting line \(7R_2 e_3\) by a unit scalar. This exhausts its effective action on the two image sets. Each such pair of restrictions lifts by scaling \(e_3\) by a 7-local unit. There is no pointwise-\(U\) non-surjectivity claim on induced raw-array actions, and the entire ambient operator is not reconstructed from these restrictions.

## Replay and limits

The [independent finite replay](../../computations/support/check-common-actions-on-the-native-third-cut.js) regenerates the columns from the original two ordered tensors and the declared cut margins. It checks all 16 exact source-column relations before reduction, enumerates both full absolute image sets at \(7,49,343\), and checks the two orders and their reductions on every element. The two cap-343 action orders disagree on 14,406 of 16,807 elements per tag. It also checks the fixed upper row in every vector and the two incompatible fibres. As an adversarial cross-prime control, the same \(K\) fails on the original dyadic cap 4; swapping the middle rows for the distinct dyadic carry gives a separate check, not an all-prime identification. No metric, general group extension, or general impossibility result follows.

Pinned sources: [third-view note, §§1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b97a56bc0e73f9fddb8b4a7c4f486c2eda929bd9/research/foundations-bridges/a-third-cut-loses-the-ordinary-named-comparison-at-two-and-seven.md), [original tensor/cut replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b97a56bc0e73f9fddb8b4a7c4f486c2eda929bd9/computations/support/the-two-seven-third-view-cut.py). The shared integral-witness perspective is also used in [AP-007.26](a-mixed-determinant-for-nonadapted-original-cuts.md), where the exact raw output is kept separate from its saturation. No transfer of its determinant formula is needed here.
