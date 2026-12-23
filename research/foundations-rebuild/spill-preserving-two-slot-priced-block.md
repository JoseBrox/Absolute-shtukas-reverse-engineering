# A spill-preserving two-slot priced block

On the two original separately generated aperture windows, a two-slot ordinary meet saves two scalar \(q\)-digits compared with tensoring the one-slot meets. The saving is witnessed by literal mixed lifts that retain the earlier graph terms. One table of prices on the original words gives an exact determinant for the displayed scalar lift coefficients. This is a local positive-rank block, not a rank-bearing global price comparison or a norm of physical graph lifts.

## 1. The actual one-slot block

Use the original pair-2 left apertures \(A<B\), with Gaussian masses \(202/240,203/240\), from [the two-window example](nested-aperture-subdivisions-and-simultaneous-cuts.md). Fix one original pair-2 right name \(r\), and keep its original \(q=q_r\in\{2,7\}\) and the same positive strict right leaf in both readings. We describe the left coordinates before the common integral right-section map, as in [the paired integral construction](integer-paired-lifts-on-two-aperture-windows.md). The common right map is injective on the strict source carriers and does not change the ordinary comparison between the two displayed source lifts.

With \(P_x,Q_x,R_x\) the original three path cuts, put
\[
 D=P_B\cap R_A,\qquad E=P_B\cap Q_A,\qquad H_A=P_A\cap R_V.
\]
Use the [literal graph lift](the-two-literal-left-aperture-graphs.md). For \(d\in D\), the actual lift to \(E\) is
\[
 e(d)=d+h(d)+p(d),\qquad h(d)\in H_A,\quad p(d)\in P_V.
\]
Set \(T(d)=d+h(d)\) and \(P(d)=p(d)\), so \(e=T+P\). The image \(T(D)\) is a primitive graph over \(D\) in \(P_B\cap R_V\). The original opposite-frame decomposition makes \(P:D\to P_V\) an injection with primitive image: in \(M_L=P_V\oplus R_V\), projection along \(R_V\) carries the primitive opposite-frame leaf \(E\) injectively to a direct summand, as in the [common chain frame](nested-left-aperture-chain.md#2-a-common-frame-from-the-literal-graphs). In particular \(T(D)\) and \(P(D)\) are disjoint primitive physical grades. This argument uses the actual marked graphs, not an identification by equal rank.

Retain the original columns \(1=e_1\), \(2=e_2\), \(3=e_1+e_2\), \(4=e_1+qe_2\), and define output maps
\[
             X=e_1T-e_2P,\qquad Y=e_1T.
\]
Here \((i,T),(i,P),(i,E)\) mean the indicated original label on the literal route from \(D\). The lifts on the two readings are:

| Reading | Output | Actual lift |
|---|---|---|
| Lower | \(X\) | \((3,T)-(2,E)\) |
| Lower | \(qY\) | \(q(3,T)-q(2,E)+(4,P)-(1,P)\) |
| Higher | \(qX\) | \(q(1,T)+(1,P)-(4,P)\) |
| Higher | \(Y\) | \((1,T)\) |

These identities follow by substituting \(E=T+P\) and the original columns. Below, label \(2\) uses \(E\subset Q_A\) and label \(3\) uses \(T(D)\subset R_V\); labels \(1,4\) use \(P(D)\subset P_V\). Above, label \(1\) also uses \(T(D)\subset P_B\). The two upper label-1 terms combine within the same original named source. No score is evaluated on a receiving grade in place of its original path.

In the actual common chain coordinates, let \(b\) be the transverse \(e_2\)-coefficient on \(D\) in the basis \((e_1+e_2,e_2)\), and let \(z\) be the earlier standard \(e_2\)-coordinate on \(P(D)\). The lower strict condition is \(z-b\in qD\), and the higher one is \(z\in qD\). The \((b,z)\)-columns of \(Y,X\) are \((-1,0)\), \((-1,-1)\), a unimodular change of the two axes. The remaining contributions of \(X,Y\) lie in the unconstrained \(H_A\) and \(e_1+e_2\) coordinates. Thus the literal map \((X,Y)\) is a common integral graph section over \((b,z)\), and the comparison splits as the exact strict lattices \((X,qY)\) and \((qX,Y)\) on that section.

## 2. Two slots and actual admission

Tensor the two strict lists first, then take their ordinary meet. In the output basis \(XX,XY,YX,YY\), where juxtaposition denotes the disjoint product, the \(q\)-exponent vectors are \((0,1,1,2)\) and \((2,1,1,0)\). Their meet on this block has basis
\[
                    q^2XX,\quad qXY,\quad qYX,\quad q^2YY .
\]
Thus the four-axis scalar strict index is \(q^6\), rather than \(q^8\) from tensoring the one-slot meets. Each quantity is per unit of the common primitive two-slot physical factor. The product identity is ordinary, before reduction. In particular
\[
 qXY=X\boxtimes(qY)=(qX)\boxtimes Y ;
\]
the lower lift uses at most eight original words and the higher lift at most two, after combining repeated labels. Reverse the slot order for \(qYX\). The [primitive product rule](primitive-products-at-every-depth.md) extends these maps across the actual product object, not just on decomposable vectors.

Neither exchanged axis is an image of one original word. For example, on a nonzero vector of \(qXY\), the \(e_1\boxtimes e_1\) and \(e_2\boxtimes e_1\) coefficient components occur on the disjoint physical grades \(T(D)\boxtimes T(D)\) and \(P(D)\boxtimes T(D)\); both components are nonzero by injectivity of the product routes. One original word has a single scalar tensor coefficient line, which would force the two projected physical components to be proportional, also after contracting the unchanged right coefficients. The same argument applies to \(qYX\).

For every \(N\ge3\), the block has actual lifts in the original **score-only** unpadded supporting windows. Use these two active slots and in every remaining slot the same original filler name \((2+,1)\) on its actual two \(S_1\) upper paths. Require its right score to be at least \(3\max(0,\alpha_R)\) and its left score in both readings to be at least \(3\max(0,\alpha_{L,A},\alpha_{L,B})\). Both left tests use one path and hence give a single stronger upper cut on that path. These fixed Gaussian cuts have positive rank. Each active-slot route is in its own strict domain, so its score there is nonnegative, including the original left center. Since \(3(N-2)\ge N\), the entire suffix pays both supporting thresholds in both readings for every displayed word. This uses the same existing suffix and primitive support, with no change of paths or scores.

The extension provides a positive-rank block at every \(N\); it does not give a rank fraction bounded away from zero. It does not impose exact word counts or the own count budgets of [the global price-degree result](paired-multiword-price-degrees.md). Additional words in the actual supporting windows can enlarge their images, so the exact strict index is not asserted for their whole restrictions to this block.

## 3. One original word-price table

For each whole original word \(w\) in these lifts, let \(z_w>0\). Declare the scalar coefficient energy of formal route amplitudes to be
\[
              \sum_{\rho}\frac{|a_\rho|^2}{z_{w(\rho)}} ,
\]
where \(\rho\) records the reading and the literal physical route within its original named word. Routes in the same word retain the same price. Orthogonality here is only the declared scalar coefficient convention; no orthogonality or norm bound for the physical maps \(T,P,E\) is assumed. The common suffix, when used, is included in \(w(\rho)\).

Let \(L\) be the stacked scalar coefficient matrix of the two displayed lift lists on the common four-axis basis. The exact coefficient determinant is
\[
 \begin{split}
 \mathcal P(z)&=L^t\operatorname{diag}(z_{w(\rho)}^{-1})L,\\
 \det\mathcal P(z)
  &=\sum_{|R|=4}\det(L_R)^2\prod_{\rho\in R}z_{w(\rho)}^{-1}.
 \end{split}
\]
The expression records repeated uses of the same original price. It is positive and bounds from above the determinant of least scalar coefficient energy when minimizing over any declared route list that includes these lifts: the selected linear lift is one feasible choice for every vector of the common block. This is neither the complete bare coefficient Gram nor a determinant of minimum physical lift energies.

At unit original prices the one-slot coefficient energy matrices of the ordered lists below and above are
\[
 A_0=\begin{pmatrix}2&2q\\2q&2q^2+2\end{pmatrix},
 \qquad
 A_1=\begin{pmatrix}q^2+2&q\\q&1\end{pmatrix}.
\]
Indeed, use the lower route order \((3,T),(2,E),(4,P),(1,P)\) and upper route order \((1,T),(1,P),(4,P)\) in the displayed lift table and take their coefficient dot products. With \(D_0=\operatorname{diag}(q^2,1,1,1)\) and \(D_1=\operatorname{diag}(1,1,1,q^2)\),
\[
 \mathcal P(1)=D_0(A_0\otimes A_0)D_0+D_1(A_1\otimes A_1)D_1 .
\]
Expanding this four-by-four determinant gives \(288(5q^4+6q^2+2)\). The principal determinant on the two exchanged axes is \(12(5q^2+3)\). In particular:

| \(q\) | Four-axis determinant | Exchanged-axis determinant |
|---|---:|---:|
| \(2\) | \(30528\) | \(276\) |
| \(7\) | \(3542688\) | \(2976\) |

An immediate bound is \(\det\mathcal P(z)\le(\min_w z_w)^{-4}288(5q^4+6q^2+2)\); the Cauchy–Binet formula retains the exact dependence on individual prices. The arithmetic strict index \(q^6\) and the scalar coefficient determinant measure different things.

[A standalone exact calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/spill-preserving-two-slot-priced-block) reproduces the coefficient checks above, not the physical rank proof.
