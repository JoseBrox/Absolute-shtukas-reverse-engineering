# Raw crossing ranks on separated original score bands

**AP27AV.** The original depth-one \(3\)-adic projection is nonzero on every strictly separated score rectangle, including the small rectangle used in the fixed-gap grid test. At a fixed positive gap its unscaled projected rank is bounded below by a constant times the square of the smaller band width. The proof uses the opposite orientation of the original zero-graph defect, and does not tensor two raw images. The resulting grid lower bound is bounded below by a positive constant, not by a quantity of order \(\sqrt T\). No fixed-gap quadratic obstruction, upper rate, or actual-anchor separation follows.

Use the [original AP20d paths](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), their [AP14d ordinary reductions](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), and the same normalized-copy table as in [spectator transport](spectator-transport-and-obstructions-for-original-curvature.md). All scores are in common standard normal units. Write
\[
 P_t=U_1(-t),\qquad Q_t=U_2(t),\qquad R_t=U_3(t).
\]
The input interval is read in the actual \(S_1,S_2\) pair and the receiving interval in the actual \(S_1,S_3\) pair. For \(s,x>0\), let
\[
 \gamma_3(B,U;s,x)=w_{3,1}
 \operatorname{im}\bigl(P_B\cap Q_{B-s}\longrightarrow X/(P_{U-x}+R_U)\bigr).
 \tag{1}
\]
The source score interval is \([-B,-B+s]\), and the receiver retains \((-U,-U+x)\). Separately write \(\gamma_{\mathbb Q}\) for the corresponding generic rank. The source intersection and the denominator are original primitive bands or sums by their respective opposite-pair splittings. At \(3\) this is the depth-one length of the actual projected image, not its saturation or a generic rank.

## 1. A raw seed with genuinely separated source and receiver

In [AP25p (1), (11)](why-original-magnitude-cuts-do-not-align.md#5-a-single-level-at-large-positive-magnitudes), take the order \((i,j,k)=(2,1,3)\). The original permutations of the three named paths identify the corresponding zero-graph defect, which is the rank of the map
\[
                  Q_v\longrightarrow X/(P_{-v}+R_0).
                  \tag{2}
\]
This order is essential. The denominator is primitive because \(R_0\oplus P_0=X\) in the \(S_1,S_3\) pair and \(P_{-v}\subset P_0\). The receiver therefore uses positive \(S_1\) scores in \((0,v)\). The source \(Q_v\) uses \(S_1\le-v\) in the different \(S_1,S_2\) pair. Every receiving score exceeds every source score by at least \(v\).

For every \(v\ge4\), AP25p gives positive rank in (2), separately generically and in the original depth-one \(3\)-adic sort. Truncate the actual source to \(P_L\cap Q_v\) for \(L>v\) sufficiently large. This loses at most the original Gaussian tail \(\overline\Phi(L)\) in the source pair. The resulting bounded block \([-L,-v]\times(0,v)\) has positive projected rank and separation at least \(v\). Nothing is estimated at the prime by first taking a generic rank.

For a concrete seed take \(v=4,L=10\). The pre-truncation bound is
\[
 [\overline\Phi(4)-\overline\Phi(6.8)]^2/69>10^{-12}.
\]
Indeed Mills' inequalities give \(\overline\Phi(4)>4/(17\cdot3\cdot3^8)>1.19\cdot10^{-5}\), \(\overline\Phi(6.8)<2^{-23}/12<10^{-8}\), and \(\overline\Phi(10)<2^{-50}/20\). Thus the seed on \([-10,-4]\times[0,4]\) exceeds
\[
                            \beta=9\cdot10^{-13}.
\]
Endpoints of these Gaussian bands have rank zero.

## 2. At any fixed positive gap, the local rank is at least quadratic in the widths

Fix compact ranges of desired common centers \(m\) and strictly positive gaps \(\delta=B-U\). Choose \(v\) beyond their largest gap and fix one bounded positive block from (2). Let \(\theta=\min(s,x)/4\). Enlarge the two seed intervals to the cells of a common real \(\theta\)-grid that meet them. These enlargements are made in the two original pair frames, so the sum of the actual cell ranks is at least the seed rank. The receiver-minus-source left-endpoint differences are integer multiples of \(\theta\) in a fixed bounded range. There are \(O(1/\theta)\) such differences. Some difference \(\delta'\) therefore has a diagonal of cell pairs whose ranks sum to at least \(c_0\theta\). For all sufficiently small widths every candidate \(\delta'\) remains strictly above the desired gap range.

Write those cell pairs as \([a_i,a_i+\theta]\), \([b_j,b_j+\theta]\) with \(b_j-a_i=\delta'\). Their common centers \(m_i'=-(a_i+b_j)/2\) are spaced by at least \(\theta\). Put \(\lambda=\delta/\delta'\) and \(\mu=(1-\lambda^2)^{1/2}\). In the [original static spectator inequality](spectator-transport-and-obstructions-for-original-curvature.md#2-slice-an-actual-synchronized-spectator-without-eliminating-its-spill), the active widths are \(s/\lambda,x/\lambda\ge4\theta\). At every active common center in \([m_i',m_i'+\theta/2]\), the two active bands contain the selected cell pair. These center intervals are disjoint. The change to the active common-center variable gives the kernel
\[
            \frac{\lambda}{\mu}
            \phi\!\left(\frac{\lambda m'-m}{\mu}\right),
\]
with a positive uniform lower bound on those intervals: both centers stay bounded and \(\lambda\) stays in a compact subinterval of \((0,1)\). Integrating the cell ranks on the disjoint center intervals yields
\[
 \boxed{\quad
   \gamma_3(m+\delta/2,m-\delta/2;s,x)
                    \ \ge c\,\min(s,x)^2 .
 \quad}                                                               \tag{3}
\]
The constant is uniform on the chosen compact ranges. The same proof gives (3) generically. At \(3\) the spectator comparison uses the [ordinary product with a primitive factor](primitive-products-at-every-depth.md#1-statement) on each diagonal block: one factor is the actual raw active image, the other a primitive spectator grade. This is not a product of two raw projected images.

At either fixed baseline of the [original W pair](original-real-curvature-and-the-fixed-anchor-budget.md#4-quantitative-actual-anchor-threshold), the moving centers and gaps stay in such a compact range. The widths are both at least \(1/(4T)\) on phases \(z\in[1/8,3/8]\). Consequently its canonical depth-one phase arc \(I_{T,3}\) is at least \(c'/T\). This allows \(I_{T,3}\to0\): it gives no lower bound for the quadratic fixed-gap coefficient and does not decide the actual score-window comparison. In the [exact common-phase left formula](canonical-left-conductor-from-one-original-mod-three-projection.md#3-the-moving-anchor-phase-formula), deleting just the projected term while retaining the other exact terms would change the left loss by exactly \(I_{T,3}/T\ge c'/T^2\). This is a genuine secondary-scale correction, not a comparison with an error term of the same order.

## 3. The lower-separated rectangle: area floor and exact projection leakage

Now take the original score rectangle
\[
                    \mathcal B=[-1/4,-7/32]\times[0,1/32].
\]
Its gaps are strictly below both W baseline gaps. For every subrectangle with positive side widths \(s,x\), use the explicit seed above. Its desired center lies in \([3/32,1/8]\) and its gap in \([7/32,9/32]\). With \(\theta=\min(s,x)/4\) there are at most \(16/\theta\) seed diagonals; all their gaps are in \([7/2,15]\). Hence \(\lambda>1/70\), \(\lambda<1/10\), the active centers lie in \([-1,6]\), and the Gaussian kernel in the preceding proof exceeds \(1/500\). The last assertion follows from \(\mu>0.99\), the bound \(1\) on the absolute standardized kernel argument, and \(\phi(1)>1/6\). Therefore across this rectangle the actual projected rank satisfies the conservative bound
\[
                 \rho_3(I,J)\ \ge\ \frac{\beta}{256000}\,
                                 \min(|I|,|J|)^2 .                   \tag{4}
\]
In particular every positive-sized subrectangle has nonzero raw projected rank. Summing (4) over interior equal grid squares gives a positive constant lower for the total [rectangular grid variation](original-gaussian-projection-profile-and-rank-variation.md#4-a-fixed-gap-upper-bound-from-separated-grid-ranks), not growth of order \(\sqrt T\).

There is one exact measure consequence. If a finite positive measure \(\nu\) on \(\mathcal B\) dominates the actual projected rank on every subrectangle, then
\[
                          \nu\ \ge\ \frac{\beta}{256000}\,\mathcal L^2
                          \quad\text{on }\mathcal B.
\]
To see this, first use inner squares and endpoint continuity of the original Gaussian bands to pass the lower bound to their open interiors. Pack disjoint fine squares inside an arbitrary open subset of the box and sum (4), then exhaust its area. Regularity passes the open-set inequality to all Borel subsets. This is an ordering with respect to area, not a local-density upper bound. In particular a finite singular measure or finitely many deterministic score graphs cannot supply a dominating measure for the actual ranks. Bounded variation with an area component remains possible.

Finally the rank in (4) is **projection leakage**, not intersection rank in a common scalar model. Use the actual zero graph \(X=U_1(0)\oplus U_2(0)\), \(U_3(0)=\{(w,\varphi_0w)\}\), and put \(A=U_1(0)\). Transport \(U_2(a)\) to \(A\) by \(\varphi_0^{-1}\), writing its image \(A_2(a)\), and let \(A_1(b)=U_1(b)\subset A\). Let \(B_3(b)\subset A\) be the image of \(R_{-b}\) in the quotient by \(R_0\), identified with \(A\) by the true projection along \(R_0\). Both opposite-pair identities make \(B_3(b)\) a primitive complement to **both** \(A_1(b)\) and \(A_2(b)\) in \(A\), including at the ordinary residue level. Every source in \(\mathcal B\) maps under the zero projection into \(A_2(7/32)\); every receiving band lies in \(B_3(1/32)\). These two objects are disjoint by \(A_2(7/32)\subset A_2(1/32)\). Thus their actual intersections cannot account for the positive ranks in (4).

More explicitly let \(K_b\) and \(L_b\) project onto \(B_3(b)\) along \(A_1(b)\) and \(A_2(b)\), respectively. Both fix the same range, so \(N_b=K_b-L_b\) satisfies \(N_b^2=0\). On the entire chosen source box \(L_b\) is zero for \(0\le b\le1/32\). The actual projection to the receiving score interval \([b,c]\) is \(K_c-K_b\) after the true zero projection from \(U_2(0)\); hence its rank is that of the literal difference \(N_c-N_b\) on the transported original source band. This is not a computation of \(\ker\) after changing the receiver complement, and a scalar intersection in some other chart cannot replace it.

## 4. A common frame with independent scores does not bound the literal projection

In two disjoint original copies, take \(I=[a,a+h]\), \(J=[b,b+h]\) in the two sides of \(\mathcal B\), with \(3h<b-a\), and \(K=[0,h]\) on the second copy. Write \(C_I,C_K\) for the actual \(S_1,S_2\) bands, and \(D_J,D_K\) for the actual \(S_1,S_3\) bands. The literal receiver projection of \(E=C_I^L\boxtimes C_K^R\) to \(F=D_J^L\boxtimes D_K^R\) has depth-one rank \(\rho_3(I,J)(\Phi(h)-\Phi(0))>0\). Indeed \(C_K^R\to D_K^R\) is the original isomorphism through the common \(S_1\) grade quotient. Its primitive graph transports the first possibly raw projected image by the primitive-factor product rule. In particular (4) makes this rank at least a constant times \(h^3\) for small \(h\).

On these same copies set \(X=(S_1^L+S_2^R)/\sqrt2\) and \(Y=(S_1^L+S_3^R)/\sqrt2\). In the actual common frame \(12_L\times23_R\), they are independent standard normals, because \(S_2^R=-S_3^R\) in that frame. In this common frame \(E\) lies in the lower tail \(Y\le(a+2h)/\sqrt2\): its first factor has \(S_1^L\le a+h\) in pair \(12_L\), and its second lies in the original upper cut \(S_2^R\ge-h\), hence the lower tail \(S_3^R\le h\) in pair \(23_R\). On the other hand \(F\) lies in the true upper cut \(Y\ge(b-h)/\sqrt2\), as first read in its original \(13_L\times13_R\) frame. This is the same named upper cut in the common frame; its complementary score chart is not identified with the literal receiver chart. The projection onto that containing upper cut **along the common-frame opposite** kills \(E\), by \(3h<b-a\), whereas the literal receiver projection onto \(F\) has the positive rank just computed. Thus even these actual independent crossed scores do not justify substituting their convenient projection for the named one.

No estimate here proves or disproves the required \(o(\sqrt T)\) growth on this or another lower-separated box. The statements concern only the original projected ranks; there is no physical coarea or fixed actual-anchor result.
