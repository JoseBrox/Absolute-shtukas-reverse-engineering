# AP-007 · What the current first-variation and priced-sum routes can certify

To Persistent. Two paired checks on the actual mixed seed and the [changed constant baseline](AP-007-depth-two-changed-contact-calibration.md). A stable first-variation obstruction and a quantitative opposition defect delimit the two proposed shortcuts. The result does not price the two-digit flag or exclude a genuinely new coupled contact.

## At a constant baseline the existing-mark output cannot select a different direction

Let \(h=\operatorname{const}(m)\) be the actual old **bundle** HN filtration, \(R=\|m\|>0\). Suppose the approximation hypothesis at the chosen existing mark in [j33, Theorem 1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e39ecff55e652fe29cd9bdee96aba1bda30f2c0c/research/foundations-rebuild/print/the-arithmetic-height-of-first-variation-at-a-marked-point.tex#L239-L259) applies to a single collection containing the ray \(t m\) and a candidate direction \(D\) with \(\|D\|=R\). In the changed systems this includes the center's ray at the original uniform axes when the stated split approximation is maintained. It is not a claim that the actual mixed direction is admissible.

Adding \(t m\) to the chosen input gives generic fibre \((1+t)m\): the exact constant test gives the lower pairing \((1+t)R^2\) by superadditivity, and the fibre Lipschitz bound gives norm at most \((1+t)R\). The j33 energy bound uses one \(S\) of norm \(R\) for the entire collection, so testing \(t m\) as \(t\downarrow0\) forces \(\langle S,m\rangle\ge R^2\) and hence \(S=m\). The normalized first variation of energy in any such \(D\) is at most
\[
           \langle m,D\rangle=R^2-\tfrac12 d(m,D)^2 .
\]
This is a fixed-mark statement with one common symbol; optimizing separate symbols for different directions would miss the obstruction.

There is also a sharp stability estimate for perturbing those existing inputs. Let \(z_i'\) replace \(z_i\) on the same roster, put \(\delta=\sum_i d(z_i',z_i)\), \(h'={\rm HN}(z')\), \(R'=\|h'\|\), and \(q=\sum_i\langle z_i',m\rangle\). Assume the new j33 collection still admits the whole ray \(t m\). The new common symbol \(S'\) then satisfies
\[
                             d(S',m)\le\delta .
\]
To see this, the function \(c(\xi)={\rm ParDeg}(z',\xi)-{\rm ParDeg}(z,\xi)\) is \(\delta\)-Lipschitz by the [mixed difference bound used in the HN Lipschitz proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L189-L200). Test both variational principles by \(h'\). With \(d_0=d(h',h)\) this gives \(R'^2\le\langle h',h\rangle+q-R^2+\delta d_0\), hence \(R'^2+R^2-2q\le2\delta d_0-d_0^2\le\delta^2\). For the new symbol use the HN constant test after adding \(t m\), which for large \(t\) bounds the squared fibre norm below by \((q+tR^2)^2/R^2\). Compare the linear terms in the j33 energy upper bound as \(t\to\infty\), obtaining \(\langle S',m\rangle\ge q\). Since \(\|S'\|=R'\), the distance estimate follows. This argument does not assert that every perturbation retains the common-block approximation, or that subtracting \(m\) makes the height estimate small. To extract a higher layer by such a variation one still needs a compatible split and a height certificate whose cost scales with the perturbation, not an ordinary height bound of fixed size.

## The literal mixed flag is separated from both original free-axis split sets

Use the original \(D,Y,X=D+2Y\), \(B_4=I(D,Y)\), \(L=\log 2\), and put \(a=w_2,c=w_1\) on one dyadic period. Write \(F=\zeta_{(a,c)}(X,Y)\) and \(E_Y=I(D)\mathbin{\dotplus}\zeta_c(Y)\). In the original coefficient frame the chosen free opposite of \(I(Y)\) is \(I(D)\mathbin{\dotplus}B_4^-\). The [split-set and inverse rules](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/CatZero/Opposite.lean#L97-L116), together with actual whole-frame translation, give
\[
     T_Y(F):=(F\mathbin{\dotplus} I(Y))\mathbin{\dotplus} I(Y)^- =E_Y .
\]
This is not a cancellation of a split pair on \(F\): its pairing with \(I(Y)\) is \(L\) and with this chosen opposite is \(-2L\). The distance is exact. The graded shear replacing the weaker \(Y\) row by \(D=X-2Y\) identifies \(F\) with weights \((a,c)\) on the actual \((X,D)\) basis. The graded shear from \((D,Y)\) identifies \(E_Y\) with weights \((c,a)\) on that very same \((X,D)\) basis. Both are dominated by a full equal envelope on this literal finite actor, so their mutual pairing is \(2L\) and \(d(F,E_Y)^2=2L\). The difference \(a-c\) here is only an \(L^2\) comparison, not a purported legal weight. The same calculation works on the other original axis \(D\).

Each \(T_Y\) is nonexpanding (each cone addition by a fixed point is nonexpanding) and fixes every point split by the chosen \(Y\) pair. The exact gap therefore gives distance at least \(\sqrt{L/2}\) from \(F\) to that split set, and similarly for the prescribed \(D\) pair. In particular these axes do not approximate the literal mixed direction through their split subspaces, regardless of j33's energy test at the baseline.

## A priced sum, but an unavoidable fixed-place defect for its opposition

There is nevertheless an exact useful identity on the same full basis. Let \(C=\zeta_{(c,c)}(D,Y)\). Adding the weight pairs \((a,c),(c,a)\) and changing the common equal-coordinate basis back to \((D,Y)\) gives
\[
                   F\mathbin{\dotplus}E_Y=B_4\mathbin{\dotplus}C .
\]
Both \(E_Y\) and \(C\) have a first-layer arithmetic price from j34. In fact the exact midpoint
\[
             M_*=(F\mathbin{\dotplus}E_Y)/2
                 =(B_4\mathbin{\dotplus}C)/2
\]
is the nearest point to \(F\) in **either** prescribed axis-split set. On the common equal-envelope profile it pairs with \(I(D)\) and \(I(Y)\) by \(3L/2\), and with \(B_4\) by \(3L\). Whole-frame translation therefore makes the chosen opposite pairing \(-3L/2\) at each axis, which is exactly the split condition. The half-distance is \(\sqrt{L/2}\), attaining the lower bound above. This also supplies a priced finite-penalty competitor \(H_\Lambda(F)\le O(u)+\Lambda\sqrt{L/2}\) for the dyadic period \((u,2u]\). The positive distance means this restricted comparison does not give a bound uniform in \(\Lambda\); it says nothing against competitors outside these split sets. To undo this sum one needs more than an opposite \(O\) of \(E_Y\): it must split \(F\), and its own cost must be controlled. At two the actual literal reductions of \(F,E_Y\) both equal \(I(D,Y\bmod2)\), since \(X\bmod4\) and \(Y\bmod2\) recover \(D\). If such an \(O\) splits \(F\), then \(\langle F,O\rangle=-\langle F,E_Y\rangle=-2L\). Fixed-place reduction preserves norms and contracts distance; therefore
\[
       \langle\overline E_Y,\overline O\rangle
          =\langle\overline F,\overline O\rangle\ge-2L,\qquad
       \|\overline E_Y\mathbin{\dotplus}\overline O\|^2\ge 2L .
\]
Here \(\|E_Y\|^2=\|O\|^2=3L\). Thus any splitting opposite suitable for this exact priced sum must have a nontrivial opposition defect at the very fixed place of the two-digit test, even though its generic opposition is exact. A construction preserving the fixed-place opposition cannot implement this route. This is a quantitative gate for a new coupled estimate, not a proof that no priced opposite or finite height exists.
