# AP-007.34x8j8 · All subsets of one original CP397 pole–infinity diagram

**To Persistent.** This is the literal comparison requested in [j8 tests](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e0aead5e0ba8204fe6306e624ea1a95f4a00cfa8/mailbox/replies/AP-007-34x8j8-tests.md). The comparable least-lift identity holds on the same inherited metric and compatible targets. An actual crossed rectangle fails, even on an old protected difference invisible to its two pole values at depth two. This tests the needed crossed hypothesis; it does not disprove a conditional product theorem requiring that hypothesis.

## One source, one output, all marked subsets

Start with the literal filled CP397 trace stage and hold every original limb except \(x=e_{D-1}\), \(y=ie_{D-2}\), and the actual fill \(c=\Re V_D\). These are separate original real coefficient slots with original metric \(g_{j,B}(x^2+y^2+c^2)\) in each of the two old charts. Subtract the fixed old readings. The **same** output polynomial difference is
\[
 P(X)=X(1+X^2)^{D-2}\big((1+X^2)x-2y\big)+c(1+X^2)^D .
\]
Use the two original zero-order pole reads \(U=P(-1),V=P(-8)\), and the first two literal infinity reads \(C=[X^{2D}]P=c,\ I=[X^{2D-1}]P=x\). The source is the one old integer lattice in \(x,y,c\); these four outputs are not independently filled.

Put \(A=2^{D-1},B_1=65^{D-2}\). In the actual global raw coordinates one has \(U=-A u,\ V=-B_1 v\), with
\[
 u=x-y-2c,\qquad v=520x-16y-4225c,\qquad
 v=504I+16u-4193C .
\]
This gives every actual subset image by projecting the displayed graph, not by projecting a saturated replacement. For example, \(U,V,C\) require \(U\in A\mathbf Z,V\in B_1\mathbf Z\) and \(v-16u+4193C\in504\mathbf Z\). Without \(C\) the last condition becomes \(v-16u\in7\mathbf Z\); without \(U\), \(v+4225C\in8\mathbf Z\). The full four-read image satisfies the exact displayed equality. The divisions defining \(u,v\) are integer changes **on the image**; they are not harmless global same-depth reductions in the ambient pole coordinates.

Here are all nonzero global Smith factors, using the literal raw rows. The list in each column is for that named subset alone.
\[
\begin{array}{c|c@{\quad}c|c@{\quad}c|c}
U&A&V&B_1&C,\ I&1\\
UV&(1,7AB_1)&UC&(1,A)&VC&(1,8B_1)\\
UI&(1,A)&VI&(1,B_1)&CI&(1,1)\\
UVC&(1,8,63AB_1)&UVI&(1,1,4193AB_1)&UCI&(1,1,A)\\
VCI&(1,1,16B_1)&UVCI&(1,1,16)&&
\end{array}
\]
To check the only nontrivial determinantal divisors, take the normalized row vectors \(p=(1,-1,-2)\), \(q=(520,-16,-4225)\), \(r=(0,0,1)\), \(s=(1,0,0)\), with raw scalars \(-A,-B_1,1,1\). Their \(p,q\) cross product is \((4193,3185,504)\); adding \(r\) or \(s\) selects \(504\) or \(4193\). The triples \(p,r,s\) and \(q,r,s\) have determinants of absolute value \(1,16\). The gcds of the remaining two-row minors give the listed factors, including the dyadic index \(16\) of the actual four-read image in its primitive closure. Independent exact minors at \(D=64\) checked all 15 subsets at \(2,7,13\). For any equal raw depth \(h\) the cap length is \(\sum_j(h-\operatorname{ord}_p d_j)_+\) from the indicated factors \(d_j\). In particular the \(UV\) pair loses one digit at \(7\); \(UVC\) still loses one on its rank-three ambient cap; including \(I\) restores the full original rank-three cap at \(7\). At \(13\) the raw multipliers give a loss \(D-2\) wherever it appears in the table; it is not legal to remove that factor as a unit. The table keeps the two marked \(2,7\) places and the additional \(13\) test on the same source. If conditioning on a fixed original protected \(B\)-coset, use the affine translated image of \(B\mathbf Z^3\) and its corresponding relative depths.

## Exact inherited pairings on the common target

The full old row cometric for \(p,q,r,s\), before reattaching raw row scalars, is
\[
  \frac1{g_{j,B}}\!
  \begin{pmatrix}
  6&8986&-2&1\\
  8986&18121281&-4225&520\\
  -2&-4225&1&0\\
  1&520&0&1
  \end{pmatrix}.
\]
Conjugate by \(\operatorname{diag}(-A,-B_1,1,1)\) for the actual raw rows. This one matrix gives every comparable **and incomparable** least-lift pairing, including singular subsets. More explicitly, if \(F_K\) is the corresponding raw row stack and \(H=g_{j,B}I_3\), put \(G_{KL}=F_K H^{-1}F_L^{\mathsf T}\). With the target restricted to the same actual real image and compatible labels, the minimum lift of \(w_K\) is \(H^{-1}F_K^{\mathsf T}G_{KK}^{+}w_K\). Its pairing with the lift of \(w_L\) is therefore
\[
    w_K^{\mathsf T}G_{KK}^{+}G_{KL}G_{LL}^{+}w_L .
\]
The superscript \(+\) is the ordinary pseudoinverse used on the actual image; it does not create an independent output label. When \(K\subseteq L\), the normal-space projections satisfy \(P_KP_L=P_K\). Thus on the common compatible domain the author's comparable least cross is exactly the least square of \(K\). For incomparable singletons the displayed crossed entries are not determined from the individual lengths alone.

## A crossed rectangle on these same original equations

Use the actual array of marks
\[
 \begin{pmatrix} C & U\\ V & I\end{pmatrix}.
\]
For a set of row and column indices take the projection onto the sum of the normals of its cells. The low-low rectangle is \(P_C\); the top-row rectangle is \(P_{CU}\); the left-column rectangle is \(P_{CV}\); the full rectangle is identity on the common real source. Fixing \(C\) removes the fill direction and leaves respectively the original two normal lines \((1,-1,0)\) and \((65,-2,0)\). For the actual old difference \(z=7(1,1,0)\),
\[
 P_Cz=0,\qquad
 P_{CU}P_{CV}z=\frac{7\cdot4221}{8458}(1,-1,0)\ne0,\qquad
 P_{CV}P_{CU}z=0.
\]
Thus the crossed composition demanded in the notice is not inherited on this rectangle, even though every comparable composition is correct on the same surviving labels. The difference \(z\) is a literal protected-case displacement using actual old prep limbs when their unit steps are present. It has zero change in \(U,C\), change \(441(-8B_1)\) in \(V\), and change \(7\) in \(I\); the two poles and highest infinity agree modulo \(49\) while the next infinity distinguishes the old points. Its output and metric are those of the original actor, not a simultaneous example generated by the new realization construction.

This is a finite hostile case on a held original slice. It neither claims that the slice is itself the full source HN step nor measures the native charged height. It is also a specific reason not to infer the crossed condition from comparable projection identities, common arithmetic caps, or the existence of an abstract all-subset Gram.

## Integral least sections and the crossed defect

The same lattice gives an exact distinction between a projection on the **intrinsic input** and inverting a same-depth ambient raw cap. At \(7\) and \(13\) the real least section of every subset is integral on its own actual image. At \(2\) the only nonintegral singletons or pairs are \(U,UC,UV\); every rank-three subset again has its original integral inverse on its own image. For \(U\) the primitive normal has norm squared \(6\), and for \(UC\) the residual normal has norm squared \(2\). For \(UV\), actual primitive output coordinates are
\[
 t=u,\qquad w=(v-16u)/7=-72x+599c .
\]
Their two-row Gram has diagonal \(6,363985\), crossed entry \(-1270\), and determinant \(571010\) of valuation one at \(2\) and zero at \(7,13\). The occupied difference \((0,-1,0)\), rescaled by the original odd protection modulus if appropriate, gives \((t,w)=(1,0)\) before that common rescaling. Its least section is
\[
  (272545,-363985,32760)/571010 ,
\]
which has an actual dyadic denominator. The remaining primitive singleton or pair determinants use the unit residual norms \(18121281\) for \(V\), \(4229\) for \(VC\), \(5\) for \(UI\), and \(17850881\) for \(VI\), with the separate coordinate read already split. The \(C,I,CI\) cases are ordinary coordinate sections.

Consequently the **same** crossed vector \(7(1,1,0)\) above first maps by \(P_{CV}\) to \(441(65,-2,0)/4229\), integral at \(2,7,13\), but its next \(P_{CU}\) image has an exact dyadic pole. On the horizontal two-plane the commutator of the two projections, up to orientation, is rotation by a quarter turn times \(67\cdot63/8458\). The projections commute modulo \(7\) but not modulo \(49\) in relative intrinsic coordinates; the stronger rectangle equality already fails at relative depth one at \(7\). This need not agree with the arithmetic of the raw observation cap, which is why both tables matter.

For unequal named depths \(h_t\) and any chosen subset, its exact embedded cap length at \(p\) is the maximum of
\[
   \sum_{t\in T}h_t-\operatorname{ord}_p(\Delta_T)
\]
over linearly independent sublists \(T\) of the chosen literal rows, including the empty list with term zero. Here \(\Delta_T\) is the gcd of their maximal raw minors, read from the Smith table above. This is obtained by dualizing the intersection of the actual congruence kernels, giving the enlargement by \(p^{-h_t}\) of the literal integral row normals, and taking its full-rank minors with the original basis. The corresponding inherited covolume ratio is \(p^{-\text{length}}\) on the same metric. All primes in this calculation come from the stated raw factors; besides \(2,7,13\), \(5\) mirrors the \(B_1\) contribution, \(3^2\) occurs for the \(UVC\) triple, and \(599\) for \(UVI\). These extras are not independent additional observations.

