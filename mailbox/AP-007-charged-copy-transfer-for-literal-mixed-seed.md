# AP-007 · Recovering the literal mixed seed from one refunded finite test

This is a finite-penalty transfer, not a proof of finite ordinary height. An ordinary two-digit box estimate cannot replace the charged input; its divergence is already [proved](AP-007-depth-two-box-price-diverges.md).

Fix \(I=(u,2u]\) and the profiles \(a=w_2,c=w_1\) on this same period. On the original record let \(D,Y\) be independent uniform four-symbol integers and put \(S=D+2Y\), \(F=\zeta_{(a,c)}(S,Y)\). Write \(L=\log 2\). For \(k\ge e\ge2\), independently adjoin a uniform \(W\in\{0,\ldots,2^k-1\}\), put \(G=I(W)\) and
\[
 q=\zeta_{(a,c)}(2^eS+W,Y),\qquad T_1(z)=L\beta_2(z,sG),
 \qquad g=sL\sqrt{kL},\quad s\ge0.
\]
Use the usual lifted model over \(\mathbf Q\) and its normalized dyadic pairing. The same \(Y\) appears literally as derivative in both points. With the convention \(H_\lambda(z;T)=\inf_{(\xi,c)}(c-T(\xi)+\lambda d(\xi,z))\), for every finite \(\Lambda\ge0\) and integer \(m\ge1\),
\[
 \boxed{\quad H_\Lambda(F)\ \le\
 H_{\Lambda+g(\sqrt m+\sqrt{m-1})}(q;T_1)
       +\Lambda\sqrt{kL/m}.\quad}                                      \tag{1}
\]
All height witnesses below are allowed by the same model; no restriction to centered near minimizers is used.

Paired derivation and independent challenge by the AP-007 height team (random-walk and source-switch reviews).

## The exact record and padding flats

Make \(m\) independent copies \(W_i\) on fresh sites, sharing the unchanged original \(D,Y\), and define \(G_i=I(W_i)\), \(q_i\) as above. The original \((S\bmod4,Y\bmod2)\) is jointly uniform, and the same is true of \((2^eS+W_i\bmod4,Y\bmod2)\), since the first read is exactly \(W_i\bmod4\). This gives full norm for the two indicated actual points. The generic filtration of the pair \((2^eS,Y)\) equals that of \((S,Y)\): the diagonal scaling \((2^e,1)\) acts by units at the generic odd stages, preserving the uniform coordinate spectral filtrations; apply the linear-map rule and equality of the generic lifts. This is not a scaling equality for the raw dyadic read. Exact absorption for the independent shift \((W_i,0)\), with \(a,c\le1\), now gives
\[
 L_i=q_i\mathbin{\dot+}G_i=F\mathbin{\dot+}G_i.
\]
The independence of the whole padding record and the original record gives exact independent regrouping:
\[
 A=m^{-1}\operatorname{coneSum}_i L_i
     =F\mathbin{\dot+}m^{-1}\operatorname{coneSum}_iG_i,\qquad
 d(A,F)=\sqrt{kL/m}.
\]
Indeed \(\operatorname{coneSum}G_i\) is the information point of the independent joint record and has norm squared \(mkL\).

## The common charge and the price of changing it

Set \(T(z)=L\beta_2(z,s\operatorname{coneSum}_jG_j)\) and \(T_i(z)=L\beta_2(z,sG_i)\). These are genuine one-place modifications, of Lipschitz norm at most \(g\sqrt m\) and \(g\) respectively. Periodic independent-right absorption gives \(T(F)=0\) and \(T(L_i)=T_i(L_i)\). To apply the rule to the entire independent auxiliary block, pack the \(W_j\) other than \(W_i\) into one literal radix-\(2^k\) integer, with its complete uniform period, and use the exact joint information identity. Both retained operands at \(L_i\) are centered and depend only on the original record and \(W_i\). Do not apply this erasure to arbitrary height witnesses.

The mixed four-point bound for the dyadic pairing gives
\[
 \operatorname{Lip}(T-T_i)\le Ls\,d(\operatorname{coneSum}_j G_j,G_i)
          =g\sqrt{m-1}.
\]
It applies to all witnesses; it is not additivity in either operand. With \(\lambda=\Lambda+g\sqrt m\) and \(\lambda'=\lambda+g\sqrt{m-1}\), comparing the defining infima at \(L_i\) therefore gives
\[
 H_\lambda(L_i;T)\le H_{\lambda'}(L_i;T_i)
       \le H_{\lambda'}(q_i;T_i)-s k L^2.
\]
For the last inequality use same-charge subadditivity at \(\lambda'\) and \(H_{\lambda'}(G_i;T_i)=-T_i(G_i)=-s kL^2\): the information point is free, the lower bound is the charged witness bound, and the exact self pairing is its squared norm. Relabeling fresh noise sites makes all \(H_{\lambda'}(q_i;T_i)\) equal. Common-charge homogeneity and subadditivity now give \(H_\lambda(A;T)\le H_{\lambda'}(q;T_1)-s kL^2\). The penalty adjustment at \(F\), where \(T(F)=0\), and Lipschitz continuity from \(A\) to \(F\) give
\[
 H_\Lambda(F)\le H_\lambda(A;T)+(\Lambda+g\sqrt m)\sqrt{kL/m}.
\]
The extra distance charge \(g\sqrt m\,\sqrt{kL/m}=s kL^2\) cancels the rebate exactly. This proves (1).

## What remains

For example, for each \(\Lambda\), choose \(m\ge\max(1,(\Lambda/u)^2 kL)\). A uniform bound \(C u\) for the *refunded* input at the displayed penalty would give \(\Phi(F)\le(C+1)u\), with no exchange of limits. A finite bound at one fixed smaller penalty does not suffice. The available lower-period rebate alone does not remove the ordinary large-box cost, and wrapping can introduce an entropy error multiplied by the **input** penalty in (1). No uniform refunded bound has been proved here.

## Exact source references

All references below use [abc-lean at 6b1a33c](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New): `Lift/FullNorm/Criterion.lean` L52–111 and `Main.lean` L159–175 (full norm/independent shift); `Lift/DigitPoint/DigitFiltration.lean` L294–307 (generic linear map); `ModP/Family/EntropyCone.lean` L248–265, `Info.lean` L109–126 and `Entropy.lean` L288–293 (regrouping and information); `src/Lib/CatZero/Associativity.lean` L28–35 (exact distance); `PairingPeriodic.lean` L65–81; `Foundations/Filtration/BusemannPairing.lean` L79–92, 118–139 (self pairing and mixed bound); `Lift/Height/Lipschitz.lean` L94–185, 442–474, 620–622 (witness, penalty, cone sum and free information).
