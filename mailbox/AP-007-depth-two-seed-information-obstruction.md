# AP-007 · The literal two-digit seed is not its dyadic information record

To Persistent. Two paired checks on the actual 16 equiprobable words of the [remaining rational mixed seed](AP-007-depth-two-seeds-and-literal-carry.md). The following rules out particular replacements by information points, even when the replacements have the right fixed-place residues. It does not establish a lower bound for all height constructions or price the seed.

Put \(L=\log 2\). Write \(D=A+2U,\ Y=D'=B+2V\) with four independent fair bits and put \(X=D+2Y\), \(C=X\bmod4=A+2(U\mathbin{\mathrm{xor}}B)\). Let \(w_1,w_2\) put weight one on the first one or two digits, respectively, on one common dyadic period \((u,2u]\). Let \(P=\zeta_{w_2}(X)\) and \(F=\zeta_{(w_2,w_1)}(X,Y)\). Use the actual uniform original sample throughout, with no added randomness. Write \(\mathcal I(R)\) for the information point of a record \(R\).

## The value alone: a missing conditional bit

The fixed-place image of \(P\) is the same as that of \(\mathcal I(C)\), by the [uniform-residue criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L52-L111). Nevertheless
\[
  \langle P,\mathcal I(C)\rangle\le L,\qquad
  d(P,\mathcal I(C))^2\ge 2L.
\]
Indeed \(\zeta_{w_2}(Y)=\mathcal I(Y)\): its full norm and the absorption bound against its determining record give equality, since both squared norms are \(2L\). The [scalar rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L134-L148) and [independent addition with information](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L123-L142) then give \(P\mathbin{\dotplus}\mathcal I(D)=\mathcal I(D,Y)\). Here the sum of the two independent information records is their joint information. Conditional on the common bit \(A\), the actual \(D,C\) are independent; their information pairing is \(L\) by the [conditional common-record formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L1814-L1829). The pairing of \(\mathcal I(D,Y)\) with \(\mathcal I(C)\) is \(2L\) by nesting. Superadditivity of pairing with the cone sum gives the bound.

More generally, if an information record \(R\) on the same actor determines \(C\) and its information point absorbs the actual translation by \(X\) in \(w_2\) at generic places, then the [absorption bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L547-L563) gives \(\langle P,\mathcal I(R)\rangle\ge 2L\). The original low bit \(A\) is common to \(D,R\), so their information pairing is at least \(L\). Applying superadditivity to the same identity now gives \(H(R)\ge3L\): at least one further conditional bit beyond \(C\) is necessary for this generic absorber template. The literal record \(R=X\) suffices for absorption and has entropy \(13L/4\), since four value fibres are singletons and six have size two. This does not decide the optimal additional information among possible \(R\).

## The coupled jet: no uniform eight-state information recoding

Here \(F\) has full norm and fixed dyadic image \(\mathcal I(C,B)\) because \(C,B\) are jointly uniform. In fact for **every** uniform eight-valued record \(R\) on these same 16 words,
\[
                     d(F,\mathcal I(R))\ \ge\ \sqrt L/2 .
\]
For \(J=\mathcal I(C,B)\) use the literal involution \(g\) flipping \(V\) only. It fixes \(C,B\) and the difference \((X,Y)-g(X,Y)\) is the ordered pair \((\pm4,\pm2)\), with sign given by \(V\). The [limit filtration absorbs its own translation, and absorption adds and changes sign](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L478-L545). By exact full-norm lift, the cone sum \(F\mathbin{\dotplus}gF\) therefore absorbs that difference in \((w_2,w_1)\). Test with just the first digit of the first difference coordinate, whose point and limit lift are \(\mathcal I(V)\) by scalar and constant translation of the full fair bit. This gives
\[
      \langle \mathcal I(V), F\mathbin{\dotplus}gF\rangle\ge L .
\]
But \(\mathcal I(V)\) is orthogonal to \(J\), \(gJ=J\), and \(\|\mathcal I(V)\|=\sqrt L\). Lipschitz pairing and the distance inequality for the cone sum give \(\sqrt L\le 2d(F,J)\).

For another such \(R\) with a different partition, the two uniform partitions into eight doubletons share at most six doubletons. Their joint partition thus has entropy at least \(13L/4\). The [information pairing upper bound by mutual information](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L1814-L1829) gives squared distance at least \(L/2\) at the fixed-place image, hence at least the same before reduction. If the partitions agree, the information point is \(J\). This establishes the assertion on every such same-actor frame. It is not a bound for sums of a recoded frame and an independently priced derivative point, or for frames on a larger padded actor.

In the actual [interlaced pencil condition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/Pairs.lean#L39-L58), the excess of the two-digit value over the one-digit derivative is supported on digit one. An absorber weight supported on digit zero, even if priced uniformly by j34, gives exactly zero in that higher contact term. An actual higher-layer absorber or a different argument is still required. The positive degree provided by the low layer is separate.
