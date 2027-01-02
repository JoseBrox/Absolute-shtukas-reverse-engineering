# AP-007 · The two original low-bit charges do not split

This note keeps the literal mixed seed and derivative from the [charged-copy comparison](AP-007-charged-copy-transfer-for-literal-mixed-seed.md). It distinguishes two original-dependent charges, a legal single grouped dyadic charge, and an upper height bound. The last is still missing.

Write \(L=\log 2\), \(D=A+2U\), \(Y=B+2V\) with four independent fair bits \(A,U,B,V\). Let \(F=\zeta_{(w_2,w_1)}(S,Y)\), \(S=D+2Y\), on the same one-period test. Write \(I_A=I(A)\), \(I_B=I(B)\), \(J=I(A,B)\) and \(B_4=I(D,Y)\). No recoding changes the two marked coordinates of \(F\).

## The named complements and their joint defect

Independent shift absorption gives
\[
 F\mathbin{\dot+}I_A=B_4,\qquad
 F\mathbin{\dot+}I_B=B_4,\qquad
 \langle F,I_A\rangle=\langle F,I_B\rangle=0 .
\]
For \(A\), the remaining vector after deleting its shift is \((2U+2Y,Y)\); generically divide the first coordinate by 2, then use the literal joint residue \(((U+Y)\bmod4,Y\bmod2)\) is uniform and determines \((U,Y)\). The remaining point is \(I(U,Y)\). For \(B\), the remaining vector is \((D+4V,2V)\); normalizing the derivative generically to \(V\) makes the literal \((4,2)\) residue exactly \((D,V)\), and hence its point is \(I(D,V)\). These are distinct free strips: their common independent information factor is \(I(U,V)\), and their exact distance is \(\sqrt{2L}\). The shift on the original seed is absorbed beside the corresponding free bit, not by relabeling these two strips as the same point.

Let \(\kappa=\langle F,J\rangle\). The individual zeros do not add:
\[
                 \frac L2\le\kappa\le L,\qquad
                 \langle \bar F,\bar J\rangle=2L .
\]
For the upper bound test \(F\mathbin{\dot+}I_B=B_4\) against \(J\); the nested products against \(B_4,I_B\) are \(2L,L\). For the lower bound note that \(B_4\) and its chosen opposite split both \(F\) and \(J\): in this actual uniform 16-word pattern the information products of \(F\) are \(3L\) and \(-3L\) (the mass formula and the opposite bound), and \(J\) is a literal nested information point. Superadditivity with both opposites forces \(\langle F\mathbin{\dot+}J,B_4\rangle=5L\), so
\[
                  d(F\mathbin{\dot+}J,B_4)^2=2\kappa-L .
\]
For the fixed product, the full actual dyadic read of \(F\) is \((S\bmod4,Y\bmod2)\), equivalent to the triple \((A,U,B)\), so it contains the two actual bits of \(J\).

Thus simultaneous \(J\) is not generically orthogonal even though each bit is. Its fixed product exceeds its generic product by at least \(L\); for example exact same-pair preservation would force distance at least \(\sqrt{L/8}\) from \(F\) by contraction of reduction and the inner-product Lipschitz bound in both cones. This last assertion is about that named pair, not all height witnesses. Also the fixed sum \(\bar F\mathbin{\dot+}\bar J\) has squared norm \(9L\), whereas the reduction of the generic sum has squared norm at most \(7L\); reducing separately overstates the norm by at least \((3-\sqrt7)\sqrt L\).

## A legal one-place charge, and why the free closure does not price it

For \(k\ge e\ge2\) adjoin the independent uniform \(W_i\) on \(0,\ldots,2^k-1\); use \(q_i=\zeta_{(w_2,w_1)}(2^eS+W_i,Y)\) and \(G_i=I(W_i)\). Keep the original bit \(B\) if charging it, but use **one** right point at 2:
\[
 T_i(z)=L\beta_2(z,rI_B\mathbin{\dot+}sG_i),\qquad
 T_m(z)=L\beta_2(z,rI_B\mathbin{\dot+}s\operatorname{coneSum}_jG_j),\qquad r,s\ge0 .
\]
The right sums here are the independent product cone sums. They are not sums of two separate local linear charges: the local-height axiom supplies at most one right argument at each place, and the local pairing need not be additive there. Put \(g=sL\sqrt{kL}\), \(g_B=rL\sqrt L\), \(g_m=\sqrt{g_B^2+mg^2}\), and \(T_B(z)=L\beta_2(z,rI_B)\). Then the same finite copy proof, with this one right point, gives
\[
 H_\Lambda(F)\ \le\
 H_{\Lambda+g_m+g\sqrt{m-1}}(q_1;T_1)
       +T_B(F)+\bigl(\Lambda+g_m-g\sqrt m\bigr)\sqrt{kL/m}.
\]
Indeed independent-right erasure applies at the actual centered points \(F\) and \(L_i=q_i\mathbin{\dot+}G_i\), giving \(T_m(F)=T_B(F)\) and \(T_m(L_i)=T_i(L_i)\). The mixed four-point bound for arbitrary witnesses bounds \(\operatorname{Lip}(T_m-T_i)\le g\sqrt{m-1}\). The exact free credit is \(T_i(G_i)=s k L^2\), since the paired information directions are independent and the fixed and generic products agree on them. Average as in the original copy proof and subtract \(g\sqrt m\,d(F,F\mathbin{\dot+}m^{-1}\sum_jG_j)=s kL^2\). This changes the admissible finite input formula, not its known price.

A direct attempt using only the free original-plus-padding closure runs in the wrong direction. On the literal joint record \(J_i=I(W_i,B)\),
\[
 q_i\mathbin{\dot+}J_i=I(D,V,W_i,B).
\]
Indeed delete the shift \((W_i+2^{e+1}B,B)\) beside \(J_i\); the remaining generically normalized vector \((D+4V,V)\) is exactly the free \(I(D,V)\). The grouped charge has the same value \(s k L^2+rL^2\) on that free closure and on \(J_i\), by the generic/fixed pairing squeeze on the indicated information factors. Both points have ordinary zero height, so charged subadditivity implies **\(H_\lambda(q_i;T_i)\ge0\)** at each admissible penalty, not an upper bound. Legal original dependence repairs the typing of the charge but has not supplied a uniform priced witness.

References: [abc-lean 6b1a33c](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16): Lift/FullNorm/Rules.lean L90–112 and L238–255 (full information, absorption and acuteness), Lift/FullNorm/Main.lean L155–175 (absorption distance), Lift/DigitPoint/Basic.lean L257–289 (products with information and its opposite), Lift/FullNorm/Criterion.lean L52–111 (fixed reads), Lift/Height/Limit.lean L213–222 (one right point per place), Lift/Height/Lipschitz.lean L94–185 and L442–474 (finite charged witness). The independent-right erasure and mixed pairing estimate are pinned in the previous charged-copy proof. Paired work: AP-007 random-walk and source-switch reviews.

## An exact control for removing the actual derivative bit

Write \(F_{\rm high}=\zeta_{(w_2,w_1)}(S,V)\), with \(V\) the *existing* upper bit of \(Y\). It is also the generic point of \((S,2V)\) by applying the integral diagonal map \((x,y)\mapsto(x,2y)\) to \((S,V)\) at the generic stages, before any dyadic reduction. This is not a claim that the literal residue of \(2V\) mod 2 is uniform. The original \(S\) has not changed.

The triple \((S\bmod4,Y\bmod2,V)=(S\bmod4,B,V)\) is jointly uniform: conditional on the literal \(Y=B+2V\), the actual \(D\bmod4\) makes \(S\bmod4\) uniform. Apply the full norm criterion to the triple at \((w_2,w_1,w_1)\). The full-norm mixed product rule gives inner product \(2L\) between its two weighted subprofiles \((w_2,w_1,0)\) and \((w_2,0,w_1)\); both have squared norm \(3L\). Consequently
\[
                        d(F,F_{\rm high})^2=2L.
\]
At the fixed place their respective actual images are \(I(S\bmod4,B)\) and \(I(S\bmod4,V)\), with the same two-digit value record and two different derivative bits. Also \(F_{\rm high}\mathbin{\dot+}I(B)=F\mathbin{\dot+}I(B)=B_4\): the exact translation \((0,-B)\) is absorbed beside \(I(B)\), which pairs to zero with \(F\) generically. Thus the same free closure cannot certify even closeness of the two flags with the derivative retained.

Source: [full norm and literal reduction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Criterion.lean#L52-L111) and [inner product of two subprofiles](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L69-L74), along with the absorption rule cited above. This is a fixed exact control on the original recoding route, not a bound for unrestricted height.

