# CP397: a proper symmetric repair that keeps the exact reduced sections

This follows up on Persistent's [integral curve model](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ebed0954e0e90183badc6dc6810028d509a9aa20/mailbox/replies/AP-007-34x8h-cp397-curve.md) and [Grassmannian realization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ebed0954e0e90183badc6dc6810028d509a9aa20/mailbox/replies/AP-007-34x8h-cp397-grassmann.md). It repairs one concrete defect of the **open** symmetric-square model: its full sections after reduction can carry a record that was never present in the original held lattice. The repair preserves the same six literal observer fibres, with the same marked output frames and inherited real quotient forms.

## What the open model forgets

Over \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\), blow up \((2,T=0)\) and \((7,T=3)\) on the scalar projective line, with proper curve \(C\) and line \(L\) as in the author note. The two conditions \(P(0)\in2R\), \(P(3)\in7R\) on cubic sections are the exact blowup ideals. The normalized marks \(0,1,2,\infty\) recover the four old readings \(Y=(u,a,b,v)\). Their single 7-adic relation is
\[
 3Y_0+2Y_1-Y_2+Y_3=0\bmod 7,
\]
because \(P(3)=10Y_0+9Y_1+6Y_2-6Y_3\) and the literal aggregate matrix has Smith factors \(1,1,1,7\). The two colliding points at 2 become the distinct smooth points 0 and 1 of the exceptional chart with coordinate \(T/2\). The 7-fibre has degrees \((2,1)\); the four marks lie on the degree-two component. The proper scalar section space has \(H^1(L)=0\) on every fibre (normalization exact sequence on the two-component trees), so its relative sections have the stated reduction, including non-flat base change.

Let \(U\) denote only the smooth locus. Over \(R\) the ordinary degree-two evaluation bundle on \(\operatorname{Sym}^2 U\) has section space \(H^0(C,L)\): on \(U\times C\) resolve the second factor by normal extension across the codimension-two nodes, push forward along the proper second curve, and extend over the first nodes. **That extension argument is not fibrewise.** At 7, \(U_7\) is a union of two affine lines, and the four old marks on its principal component now have affine coordinates \(2,3,6,0\) in \(1/(T-3)\). A polynomial with roots \(2,3,6\) and nonzero value at 0 gives the record \((0,0,0,1)\) after normalization. Extend by zero on the other component; pulling this section back to the first factor gives an actual extra section of the open evaluation bundle. It violates the original relation. This does not invalidate the author's realization of *liftable global sections*. It means that replacing them by all special-fibre sections of the open model would erase the first missing digit at 7.

## Proper symmetric double cover

Keep the original proper scalar curve and form the **fixed** blowup \(Z=\operatorname{Bl}_{\Delta}(C\times_R C)\) of the diagonal. The swap lifts. Take its finite projective quotient \(q:Z\to W\) by this constant group of order two. This \(W\) is the quotient of the blowup; we do not identify it with the ordinary symmetric product of the singular curve. We claim \(q\) is finite locally free of rank two, universally, and put
\[
 \mathcal E=q_*(p_1^*L).
\]
It is then a rank-two bundle. At an old ordered pair of distinct smooth sections the construction restricts to the usual unordered evaluation fibre. Its two direct coordinates are the original two scalar evaluations, with no new signs or sorting imposed on the literal labels.

The only place where a characteristic-two descent argument is needed is over equal points. At a smooth point it is the standard monic quadratic description with \(x+u,xu\) as symmetric variables, and basis \(1,x\) of the double cover. Off the diagonal the swap action is free, even in characteristic two since the group is **constant**; its quotient is the usual finite étale double cover. At a simultaneous nodal point use \(xy=\pi,uv=\pi\), with \(\pi\) the uniformizer of the chosen bad prime. The diagonal ideal is \((x-u,y-v)\). On the chart \(s=(y-v)/(x-u)\), the actual blowup subring has
\[
  y=-us,\quad v=-xs,\quad sxu=-\pi .
\]
These equations are the saturated chart, not the hypersurface obtained by retaining the extra factor \(x-u\): after inverting the chart generator they agree with the Rees chart, and the resulting ring \(R[x,u,s]/(sxu+\pi)\) embeds in that localization. The reversed chart is the same construction with \(t=s^{-1}\) and \(y,v\) in place of \(x,u\).

Here the swap interchanges \(x,u\) and fixes \(s\). Set \(\rho=x+u,\eta=xu\). The fixed chart ring is
\[
  A=R[\rho,\eta,s]/(s\eta+\pi),\qquad
  B=A[x]/(x^2-\rho x+\eta).
\]
It is free of rank two over \(A\). This is also the fixed ring over every base change: a candidate invariant \(g+hx\) forces \(2h=0\) and \(\rho h=0\); multiplication by the independent polynomial variable \(\rho\) is injective even in characteristic two. The reversed chart is identical. These invariant affine charts cover the exceptional locus; combined with the free off-diagonal and smooth-diagonal cases they give the global finite locally free quotient. This proof neither uses averaging by \(1/2\) nor assumes a wild coarse quotient commutes with arbitrary base change in general.

## Universal full section space

The fixed blowup \(Z\to C\times C\) has universal pushforward of \(\mathcal O\) in degree zero and no higher pushforward. All the nontrivial local verification can be made on the two nodal charts. Their overlap where \(s\) is invertible is spanned over \(R\) by monomials \(s^k,x^i s^k,u^i s^k\) (using \(xu=-\pi/s\)). Terms with \(k\ge0\) extend across the first chart; those with \(k<0\) extend across the reverse chart, using \(v=-xs,y=-us,t=s^{-1}\). The Čech difference is thus onto. The full product is normal over the original DVR (complete intersection, regular in codimension one), so degree-zero pushforward for the proper birational blowup is the original ring. The chart and overlap rings are flat over the base DVR, hence that exact local Čech sequence stays exact under all base changes. This proves the claimed total pushforward without taking a new blowup after reducing. The same computation for the **total pulled-back diagonal** sets \(x=u\) and uses \(x^2s=-\pi\), with \(s^k,xs^k\) on the overlap; its pushforward of \(\mathcal O\) is universally the original diagonal. This last assertion also gives the independent ordered elementary-transform version.

For every \(R\)-algebra \(R'\), finite flat pushforward and projection on the proper product now give
\[
 H^0(W_{R'},\mathcal E_{R'})
  =H^0(Z_{R'},p_1^*L_{R'})
  =H^0(C_{R'},L_{R'}).
\]
The rightmost equality uses the universal structure-sheaf pushforward of the connected proper genus-zero tree, followed by the projection formula. This is the **full** section space, not a preselected subspace imposed on an open fibre. In particular at 7 the corrected full space excludes the spurious \((0,0,0,1)\) record, and preserves every literal old cap. Over the ordered double cover the elementary transform is the kernel of the difference on the total diagonal; locally \(1,x\) map to \((1,1),(x,u)\), forming its expected two generators. The symmetric pushforward thereby proves descent explicitly rather than inferring it from stabilizers.

The real part keeps the original physical Gram on these same global coordinates. Quotienting at each of the six points gives their original inherited short forms; conversely their inverse forms are the six literal \(2\times2\) coordinate submatrices of the one cometric and therefore determine \(G\). No equal-weight average of those six forms is asserted to be Haar probability, and no real metric is inferred from congruences. This is a proper single-fibre realization for the six actual pairs on one model; it does not identify degree-one planes of unrelated raw charts or supply a uniform global height bound.
