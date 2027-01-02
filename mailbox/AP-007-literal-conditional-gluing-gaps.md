# AP-007 · Knowing the fixed read does not glue the literal derivative

Work on the original 16 labelled words with \(D=A+2U\), \(Y=B+2V\), four independent fair bits, \(S=D+2Y\), \(L=\log 2\). Put \(F=\zeta_{(w_2,w_1)}(S,Y)\) and \(B_4=I(D,Y)\). The common profile band is the same dyadic period throughout. This gives exact tests for some conditional gluing methods, not a proof or disproof of finite ordinary height.

## A full literal low record still leaves a gap

The fixed read is \(Z=(S\bmod4,B)\), equivalent on these words to \((D,B)\); it keeps every fixed dyadic digit of \(F\), including the **literal** low derivative bit. But every point \(\xi\) depending only on the actual record \(Z\) satisfies
\[
                        d(F,\xi)\ge\sqrt L.
\]
To see this, project the free point \(B_4=I(Z)\mathbin{\dot+}I(V)\) to the \(Z\)-dependent cone. Its exact projection is \(I(Z)\). Thus \(\Delta(\xi)=\langle \xi,B_4\rangle-\langle \xi,I(Z)\rangle\le0\) for any such \(\xi\), not just centered ones. The original \(F\) has \(\langle F,B_4\rangle=3L\) by the full-profile mass identity. Test the exact absorption \(F\mathbin{\dot+}I(B)=B_4\) against \(I(Z)\): superadditivity and nesting give \(\langle F,I(Z)\rangle\le3L-L=2L\). The mixed four-point bound gives
\[
 \Delta(F)-\Delta(\xi)\le d(F,\xi)d(B_4,I(Z))=\sqrt L\,d(F,\xi).
\]
This proves the claim without treating a horizontal point as a function of its fixed reduction.

In fact let \(R\) be any deterministic coarsening of the original 16 words which still reads \(A\) or \(B\). The analogous projection is \(I(R)\), even for nonuniform \(R\), and \(\|I(R)\|^2=H(R)\). Pair \(F\mathbin{\dot+}I(A)=B_4\) or \(F\mathbin{\dot+}I(B)=B_4\) with \(I(R)\). The retained bit guarantees nested product \(L\), so the same computation gives
\[
                       d(F,\xi)\ge\sqrt{4L-H(R)}
                       \qquad(\xi\text{ depends only on }R).
\]
Every proper such coarsening loses at least \(L/8\) in entropy: among partitions with at least one merger, the least loss comes from identifying only two of the sixteen equiprobable words. This also applies if \(R\) keeps the whole literal \(Y\) but loses any other original word distinction. It does not apply to a glued point that depends on the full word or on further data. A height witness confined to the indicated record cannot have distance \(o(1)\) as the penalty grows, regardless of how its retained cells are priced.

## Exact conditional first-digit lifts need not glue

Condition on the original bit \(A\). The literal remaining value/derivative pair is \((U+Y,Y)\). Its parities \((U\oplus B,B)\) are jointly uniform. Thus both first-digit lifts are exact, and the equal-profile integral graded shear to \((U,Y)\) identifies their joint point with \(I(U)\mathbin{\dot+}\zeta_{w_1}(Y)\). The direct independent \(A\)-glue is
\[
                         G_A=I(D)\mathbin{\dot+}\zeta_{w_1}(Y).
\]
It retains literal \(Y\) and has the same fixed read as \(F\). Nevertheless \(d(F,G_A)^2=2L\). The literal generic basis \((S,D)\) is full for equal two-digit profiles by the nonzero-determinant transformation of \((D,Y)\), **not** by joint uniformity of \((S,D)\bmod4\). In that full envelope graded identities give \(F\) the profile \((w_2,w_1)\) and \(G_A\) the profile \((w_1,w_2)\). Their product is \(2L\) and each norm squared is \(3L\). This checks the actual conditional construction; it does not assert that every other branch gluing fails.

A related direct convex glue of the canonical low- and high-derivative recodings also has an exact gap. Let \(x=\zeta_{w_2}(S)\), \(G=I(B)\), \(J=I(V)\), and endpoints \(F_{\rm lo}=x\mathbin{\dot+}G\), \(F_{\rm hi}=x\mathbin{\dot+}J\). The strong digit point \(x\) splits the independent \(G,J\) with zero products (use \(x\mathbin{\dot+}I(Y)=B_4\) and acuteness plus superadditivity). Hence their geodesic interpolation at \(0\le t\le1\) is \(M_t=x\mathbin{\dot+}((1-t)G\mathbin{\dot+}tJ)\) within this compatible sector. Set \(\alpha=1-t,\beta=t\). Both original complementary absorptions \(F\mathbin{\dot+}G=F\mathbin{\dot+}J=B_4\), the common whole-frame mass, and \(\langle F,I(Y)\rangle=L\) give
\[
 \langle F,M_t\rangle=(2+\min(\alpha,\beta))L,\qquad
 d(F,M_t)^2=2L\max(\alpha,\beta)^2 .
\]
For the lower product, split the weighted weak part into \(\min(\alpha,\beta)I(Y)\) and its nonnegative residual along \(G\) or \(J\); then use superadditivity and \(\langle F,x\rangle=2L\). For the upper product test the two complementary absorptions against \(M_t\): \(\langle B_4,M_t\rangle=3L\), and the compatible sector gives products \(\alpha L,\beta L\) with \(G,J\). The product with \(I(Y)\) is \(L\) by the full derivative profile for the lower side and the nested fixed read for the upper side. Thus even the best convex glue of these two exact recodings has gap \(\sqrt{L/2}\).

Exact source anchors at [abc-lean 6b1a33c](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16): ModP/Family/Info.lean L58–72, L137–145 (projection and nested information); ModP/Family/Entropy.lean L288–293 (nonuniform entropy norm); Model/Gaussian/Model/ConditionalProjection.lean L146, L169–170 and ModP/Family/EntropyCone.lean L211–230 (projection product); src/Lib/CatZero/Basic.lean L319–326 and Associativity.lean L116–152 (mixed bound and compatible sectors); Lift/DigitPoint/Basic.lean L119–148, L275–289, Lift/FullNorm/Rules.lean L69–74, L238–255 and Lift/FullNorm/Criterion.lean L52–111 (literal actors, full profiles). See [the verified grouped-right note](AP-007-original-low-bit-grouped-charge.md) for the complementary absorption on \(B\) and the derivative-only control. Paired work: AP-007 source-switch, scalar and random-walk reviews.
