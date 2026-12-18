# A fixed scalar receiver for both signed anchors and polarities

This note uses the genuine signed middle action and actual gauge supports of [CP-290](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/5b9ae09), the actual weighted folded section of [CP-292](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/1a52f10fe9a8b718ba5d493aba7db0bf1c3f3f59), and [Prices' stationary one-anchor private phase](price-followup/gauged-overlap-triangular-detector.md). The common two-anchor matrices are the sign-twisted ones in [the typed read atlas](signed-gauged-typed-external-reads.md), not the oriented CP-283 lift. The graph observations below are on the actual double-middle supported circuit, where the corner gauges are zero, not on all old singleton flags. [Prices' active rank-two alternative](price-followup/both-anchor-stationary-observers.md) uses a *typed chart coordinate* receiver. Here imposing an *equivariant split scalar* receiver has a different sharp cost.

## 1. Minimal common primitive observer, including both polarities

Let \(W=\langle b,a\rangle\) be the actual \(A\)-middle, \(Y\) the retained \(B\)-middle (or its specified actual pure section), \(C\) the private register. On \(W\) put \(T_0=(-1,1;0,1)\), \(T_1=(1,0;1,-1)\). The old supported internal plus graph reads \(u=(1,1)\) on \(W\), with the whole \(Y\) and private registers retained. Recovering arbitrary detector inputs takes at least \(\operatorname{rk}(Y)\operatorname{rk}(C)\) new scalar-linear readings beyond that graph, simply by rank. Use the genuine dual fold: \(uT_0^t=(0,1)\). Tensor it with the unchanged full \(Y,C\) registers to attain this bound with actual changed graph rows. If the private register itself transforms, all of its coordinate read values are kept and its invertible change of basis does not affect the row span. The resulting read is split by integral subtraction in the actual marked basis. It recovers the actual inherited and repaired images, hence not only their rational ranks. It is natural under every stated supported \(B\)-sheet inclusion, projection, complement and further retained suffix selection, with actual projected and section diagrams kept separate. Both directions and all coefficient base changes follow using the same split read. For the original private rank two and full \(B\)-middle this is **four additional rows**, not four new per-chart arbitrary pins; with one \(B\)-sheet it is two. On a fixed \(A\)-ray it just restricts the two rows: the original \(u\) is already unit on either old coordinate, but reads 2 on \(b+a\); one of the two literal extra coordinate rows restores dyadic primitivity there.

There is a sharp genuine primal-only obstruction on the original CP-290 inert private register if one keeps the CP-292 one-anchor stationary phase \(V=1+(1+T_0)\otimes E\), where \(E:0\to1\) sends the first private coordinate to the second and kills the second. The orbit of \(u\) under both signed primal anchors is
\[
  \Lambda=\langle(1,1),(-1,2)\rangle
          =\{(x,y):y-x\equiv0 \pmod 3\}.
\]
It is fixed under both anchors and also under \(1+T_0\). Thus every word built from the two primal anchors, \(V,V^{-1}\), and supported \(Y\)-restrictions still has rows in \(\Lambda\) on each retained private/receiver lane. The original and one changed block already span it, so no additional words remove the factor 3. In the actual top source \(g=(1,1)\), the primitive phase creates the second direction \((1+T_0)g=(1,2)\). The primal-only observer reads \((2,1)\) on \(g\) and \((3,3)\) on \((1+T_0)g\). Thus the extra top direction has **exactly one** 3-primary saturation factor and is invisible at residue 3, despite the true top gain. If the physical top ideal is \(U^a\), the two observed factors on that ambient receiver are \(U^a\) and \(3U^a\). This is an auxiliary graph-observation loss, not an added intrinsic branch defect.

Even if dual *folds* are excluded, two authentic graph words attain the minimal two extra rows per retained \(B\)-lane on an active suffix. In the two private input registers use old readings \(u_0,u_1\) and the additional reads
\[
                   u_0T_0 V^t,\qquad u_0T_1 V^{-t}V .
\]
Modulo \(u_0,u_1\), represent a row by the differences \(y-x\) in its two middle blocks. These two rows then give \((3,2),(2,1)\) with determinant \(-1\). This uses the inverse of the genuine intrinsic-dual phase, not a fictional extra primal alphabet change. These rows collapse on idle suffixes; there use the genuine passive dual-fold observation instead. A common observer on both sectors can of course use the dual folds throughout, independently of the phase. The distinction between fixed scalar receiver and an authentic typed private coordinate matters again when private transitions are active.

## 2. A sharp rank-four private presentation for a fixed scalar receiver

A **fixed scalar receiver** means a specified equivariantly split summand \(Rw\) of the private coefficient register \(C=Rw\oplus D\); its projector and inclusion are retained literally. It can carry either scalar character, absorb that character in \(D\), and take \(w\) trivial. The coefficient order in the following lower bound is the actual selected characteristic-zero branch at 3, with \(2\) invertible and \(3\) regular. The stationary phase may mix private coordinates and need not preserve old physical port projectors. All phases below leave the physical \(B\)-spectator register intact.

If \(\operatorname{rk}D\le2\), the cross-block transfer of any stationary operator into \(Rw\) corresponds to an \(S_3\)-equivariant map \(D\to\operatorname{End}(W)\) (conjugation action). In characteristic zero,
\[
 \operatorname{End}(W)=\langle I\rangle\oplus\langle J_0\rangle\oplus F,\qquad
 J_0=\begin{pmatrix}1&-2\\2&-1\end{pmatrix},\qquad
 F=\{M:\operatorname{tr}M=\operatorname{tr}(MJ_0)=0\}.
\]
Indeed \(J_0\) anticommutes with both anchors. The trace pairing separates the two scalar characters and leaves \(F\) as the irreducible standard plane (its order-three trace is \(-1\), with no scalar-character component). A transfer of rank at most two is therefore in \(\langle I,J_0\rangle\) or \(F\), by exact finite-group decomposition over the fraction field. Put \(v=(1,-1)\). In the first case an integral matrix has integral coefficients of \(I,J_0\) at 3 because 2 is a unit, and \(J_0v=3(1,1)\). In the second case the matrix is \((p,q;p+q,-p)\), so the sum of its two coordinates on \(v\) is \(3p\). A stationary scalar-to-scalar receiver block itself commutes with both signed anchors, so is scalar (the first commutant is \((P,Q;0,P+2Q)\), and the second forces \(Q=0\) by a unit equation). Thus the receiver on the true section
\[
               J_{a,b}=U^a(Rv+U^{b-a}W)
\]
cannot exceed \(J_{a,b}\) at 3 when \(0<b-a\le v_U(3)\), including the exact CP-292 example. This is a fixed-scalar lower bound even for a general stationary invertible phase on \(W\otimes C\); a typed receiver line that moves under the group does not meet its hypotheses.

Take instead \(D=\mathfrak{sl}_2(R)\), private action by conjugation under the actual \(T_0,T_1\), with \(w\) fixed. Evaluation \(K(x,A)=Ax\) is equivariant. On \(D\) in the basis \((H,E_{12},E_{21})\), \(H=\operatorname{diag}(1,-1)\), write the two conjugation matrices as \(R_j\). There is also a unimodular equivariant identification \(Q:D^*\to D\):
\[
 Q=\begin{pmatrix}1&-1&1\\-1&2&-1\\1&-1&2\end{pmatrix},
 \qquad \det Q=1,\qquad QR_j^t=R_jQ.
\]
Use the square-zero outward block \(F_{\rm out}:W\otimes D\to W\otimes Rw\) given by \(K\), and the square-zero inward block \(G_{\rm in}:W\otimes Rw\to W\otimes D\) determined by the adjoint
\[
                 G_{\rm in}^t(x,\phi)=(Q\phi)^t x .
\]
Both are equivariant over the integers and after every base change. Let \(P=(1+G_{\rm in})(1+F_{\rm out})\) in the active suffix sectors, identity elsewhere. The receiver row of \(P\) is \((1,F_{\rm out})\); that of \(P^{-t}\) is \((1+(F_{\rm out}G_{\rm in})^t,-G_{\rm in}^t)\). Thus both use independent private transfer columns. The trace-zero matrices acting on either \(g=(1,1)\) or \(v=(1,-1)\) span the full receiver by the two off-diagonal matrix units. The same holds for any primitive vector locally (one coordinate a unit; use \(H\) and the appropriate off-diagonal unit). Consequently for the true weighted section repeated along the private register, the fixed scalar receiver has off image \(J_{a,b}\) and on image \(U^aW\), in **both** polarities. The same statement holds on the top ideal times its primitive graph line. The proof holds in reduced/unreduced finite coefficient precision by direct unit pivots; this is not inference from an isomorphism after inverting 2 or 3. It proves sharp total private rank **four** for attaining the full all-prime middle gain with this fixed split scalar receiver; it intentionally tensors a new private register with the carrier, rather than relabeling the old inert rank two. If using a paired exchange that changes the tested pair, transport the entire \(A\)-tagged test to the corresponding \(B\)-tag, not an identification of their unrelated scalar receivers.

## 3. Exact price of also fixing the old projected receiver

There is a further restriction even with arbitrary active private rank. Suppose the same stationary phase, with the same equivariantly split scalar receiver, is required to preserve the **projected** profile
\[
                P_{K,c}=U^K(Re_1+U^cW)
\]
as its exact on-image when the old projected source (not its section) is repeated along the private register. Each individual scalar transfer is then an operator preserving \(e_1\) modulo \(U^c\), by testing one private component at a time. Their full transfer image is conjugation-stable by equivariance, so each operator must preserve all three primitive ray lines \(e_1,e_2,e_1+e_2\) modulo \(U^c\); a matrix preserving the first two is diagonal, and preserving the third makes its entries equal, over any quotient ring. Thus the transfer is scalar modulo \(U^c\). In the exact old \(q\)-projection of CP-292, the marked path gives projected generators \(e_1,U^3e_2,Ue_2\) before the common repair, so \(c=1\) here; the true section instead has \(a=K+1,b=K+3\).

For every branch and weighted section the true on image is accordingly bounded by
\[
                  U^a(Rv+U^{\min(c,b-a)}W).
\]
The same proof in the dual holds for a primitive ray in the dual three-ray orbit (whose primitive bases have the same unit determinantal property), if its actual projected comparison is likewise declared. This bound is attained in both polar directions by replacing \(F_{\rm out},G_{\rm in}\) above by \(U^c F_{\rm out},U^c G_{\rm in}\). All transfers preserve the projected lattice and its full receiver image is unchanged (the primal identity block is literal; the dual identity block differs by \(U^{2c}\) and is invertible on the projected lattice when \(c>0\) in the selected local ring). Evaluation on \(v\) from independent private transfer inputs produces its full \(U^{a+c}W\). The dual identity block likewise induces identity on the required line modulo \(U^c\), while the exact transferred ideal is already present; these statements imply equality at all finite depth. For \(c=0\) the primitive transfers alone give the whole desired image, so no invertibility assumption on the scalar block is needed.

In the actual \(c=1,b-a=2\) family this bound restores **one of two** missing \(U\)-layers (half the original normalized carry gap, \(1/56\)), at both 2 and 3, with the old projected comparison unchanged. A full fixed-receiver gain of \(1/28\) necessarily changes the projected read. This is compatible with an active rank-two chart-coordinate construction preserving the projected read: its private scalar projection is transported, not an equivariantly fixed split scalar summand. In particular neither result shows these strengthened stationary demands are imposed on the original transported circuit.

Run python check_fixed_scalar_bipolar_signed_receiver.py for the exact graph words, the unimodular equivariant dual identification, and integer finite-depth/branch tests. All claims about unchanged coefficient branches and supported restrictions concern the selected repaired double-middle circuit, not nonnative unselected gauges or arbitrary Beal slots.
