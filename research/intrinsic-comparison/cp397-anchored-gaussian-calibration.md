# CP397: a common Gaussian real witness and anchored native finite lines

On the original CP397 expanded-hold carrier, one fixed Gaussian binary frame realizes the entire inherited real metric up to the factor \(\log 2\). In the **same chosen log-volume family**, the original finite observer diagrams can be realized along a chosen scalar line at 2 and at 7. A single uniform shift suffices for all input names and all depths. This proves an anchored existence statement, not an identification of all local model lattices with native raw vectors. In particular the anchoring and its orientation are extra choices.

## A fixed signed real frame

Fix a number field and one of the source's Gaussian local log-volume families. Let \(c>0\) be the [fair-coin normalizing factor][normalize] of its common Gaussian value \(J\). Assign distinct binary sites to the 168 original physical axes, including tied positions, and do not change these sites between inputs. In the [Gaussian model][model], binary unit profiles have common squared norm \(\log 2\). Indeed normalization gives it for the first binary site, and finite site relabeling is isometric. For disjoint finite binary supports, one site permutation moves the two supports into the two copies; the [copy inner-product theorem][rotation] then makes their filtration points orthogonal. Signed coefficient addition is the source's \(F(\xi+\eta)=F(\xi)\mathbin{\dot+}F(\eta)\). Applying it to \(\xi,-\xi\), the cone norm of their sum is zero, so their norms are equal by the cone norm identity and Cauchy–Schwarz. Induction over disjoint singleton supports gives
\[
 \big\|F(\operatorname{ofCoeffs}\xi)\big\|^2=(\log 2)\sum_i \xi_i^2
\]
for every real signed binary coefficient vector on the fixed finite frame. Applying this to a sum gives the real signed inner product, and the cone inner-product definition gives the Euclidean distances of the images. Here the underlying \(J\)-label is \(c\cdot\operatorname{ofCoeffs}\xi\); the normalized model only incorporates this factor in its notation.

The 72 independent original native coordinates consist of 24 source tags and 48 free ports. For each such coordinate \(i\), let \(\xi_i\) be its real physical coefficient vector on the original 168 axes, including its original tied copies. These vectors are fixed before any observer is chosen. The physical coefficient map, followed by \(F\), therefore preserves all inherited real forms and least responses on the same frame, scaled by \(\log 2\) in the squared norm. There is no fit to one ray. We use the expanded-hold least response from [the paid record][record], for which one common global integral denominator \(m=59617725\) is a unit at 2 and 7.

## One anchor for the entire local diagram

On the local side use the actual same normalized labels \(c\cdot\operatorname{ofCoeffs}\xi_i\) in the chosen family's \(\Delta_{\mathfrak p}\), with a single added shift \(\beta\) in each of the 72 labels. Let \(U_i\) be the resulting local lattice and \(C_i=U_i\cap B_0\). These are coefficient clips in the model, not assigned native caps. The variance parameter of the label is at most \(4c^2\log 2\), using the actual copy weights \(4,4,4,3\) and unit weights on the free ports. Choose one integer
\[
 \beta>2c^2\log 2+\log(2\cdot72).
\]
For each place, the source's bounded clipping estimate, or directly the Laplace bound on the pair of labels \(0,(-c\,\xi_i,-\beta)\), gives
\[
 -\operatorname{val}(C_i)\le\exp(Q_i/2-\beta).
\]
In fact modularity writes the left side as \(\operatorname{val}(U_i+B_0)-\operatorname{val}(U_i)\); shifting both labels in a single frame makes it exactly the local pair loss. Since all the clips are contained in \(B_0\), modularity gives subadditivity of this deficit under finite intersections. Thus \(V=\bigcap_i C_i\) has \(\operatorname{val}(V)>-1\). The [model lattice points][points] realize inclusions faithfully: if every point of \(V\) were in \(B_1\), the identity would be a homomorphism \(V\to B_1\), contrary to strict volume. Choose one actual \(w_{\mathfrak p}\in V\setminus B_1\). Use this point for **all** raw coordinates and all depths at that place.

Over \(\mathbf Q\), \(k\mapsto k w_p\) embeds \(\mathbf Z/p^h\) in \(B_0/B_h\) at every \(h\ge1\). Indeed for nonzero \(k\), if \(\nu=v_p(k)<h\), the [exact scalar preimage rule][divisor] implies \(kw_p\in B_h\) only if \(w_p\in B_{h-\nu}\subseteq B_1\). If \(\nu\ge h\), the lower bound on multiplication puts the image in \(B_h\). Consequently the injection uses the real same chosen point on every line and every chart coordinate. In a number field place there is an analogous rational line with ramification-scaled depths: an integer of valuation \(e_{\mathfrak p/p}v_p(k)\) is tested at depth \(e_{\mathfrak p/p}h\). We do not choose the anchors or log-volume families compatibly across number fields.

For any actual integer receiver \(A\), the pullback of its clipped image
\[
 \big(A\textstyle\prod_i C_i+B_h^r\big)/B_h^r
\]
to the marked scalar line in each output is **exactly** its original image \(A(\mathbf Z/p^h)^N\) over \(\mathbf Q\). One inclusion uses \(\mathbf Z w_p\subseteq C_i\). For the reverse enlarge the clips to \(B_0\) only for the membership test. Integer unimodular Smith operations on source and output preserve the boxes. A diagonal entry \(d_i\) has \(d_i B_0\subseteq B_{v_p(d_i)}\), forcing precisely the original divisibility of the integer output along the line, by the scalar injection at depth \(\min(h,v_p(d_i))\); a zero row forces zero modulo \(p^h\). Undo the Smith operation to return to the literal output names. This is a pullback on that line, not a description of the entire clipped image away from it. The rational-line argument at matching ramified depth is identical.

In CP397 take \(A\) to record the four old edges, the actual holds, and \(\kappa=X_0\) as a retained named row. This keeps \(\rho=7\kappa\) from [the raw diagram][divisor] **without** pretending that dividing \(\rho\) is legal at unchanged ambient depth. Fixed exact native short values and holds can be treated by first comparing the full capped receiver, then correcting its short/hold discrepancy by \(p^h\) times a right inverse of that marginal over \(\mathbf Z_{(p)}\). These marginals are onto at 2 and 7 on the expanded-hold source. In the zero-hold kernel, a semilocal residue lifts to an integral kernel element by multiplying by the inverse of the common denominator modulo \(p^h\). For an arbitrary represented integer fibre, subtract an actual integral representative first and then apply this to the kernel. Thus the original exact fixed-fibre residues are recovered, rather than only arbitrary modularly held fibres. At the model point itself the corresponding claim is about the line pullback and the integer fibre, not arbitrary ambient fibres.

## Calibration and limits

The source's [common-raise law][raise] charges \(r\beta\) when the matrix has \(r\) output rows. For example, when the border stays at label \(-n\), the common-shift identity is
\[
 \Delta([L\mid I],(p+\beta,-n))=
 r\beta+\Delta([L\mid I],(p,-n-\beta)).
\]
This is a charge in the source units, not an extra raw coefficient, nor a term included in the physical Frobenius norm. The truncation \(U_i\cap B_0\) is a separate imposed cutoff.

There is even a strict distinction between these two operations using the same fixed labels. Take an integer \(D>\max_i Q_i/2+\log(2\cdot72)\) and choose the common integer shift with \(\beta>D+1\). Relative to the ball \(B_{-\beta+D}\), the common intersection of all \(U_i\) with that ball has volume greater than \(\beta-D-1/2\), by the same shifted-pair bound. An integral right inverse for the surjective divided chart sends the product of this common lattice into the whole untruncated input box. Its output contains the product of \(r\) such lattices and hence has strictly positive log-volume. After the \(B_0\) clipping, the output lies in \(B_0^r\) and has volume at most zero. Thus in this actual family the native scalar-line realization and the source \(\Delta\) coexist but the latter is not the volume of the clipped image. This alone does not disprove equality of any renormalized loss after subtracting their known common shifts. The real norm and the local volume formulas are two distinct calibrations on the same selected family and fixed input frame.

For independent checks use \(X=e_0\), \(X_A=(1,-2,4,-8)\), \(X_C=(1,-2,4,-1)\) on that single fixed real section (or its \(m\)-scaled integral columns). They give \(Y=(2,0,0,1),(0,0,0,-7),(0,0,7,0)\), respectively, with \(\kappa=1\) and \(\rho=7\) in each case. Their expanded-hold squared physical energies are \(4/5+10404/46759,\ 276/5+226576/46759,\ 87/5\); the \(A,C\) cross is \(108/5\). The finite embedding keeps the actual output differences modulo 4 and 49 all at once, not just their lengths. The \(7\)-adic anchor is not canonical: both \(w_7\) and \(-w_7\) satisfy the same labelled lattice conditions, and \(7w_7\) and \(-7w_7\) are different modulo \(B_2\). This is an existence result with an orientation, not a decoder from unlabelled volumes.

## Independent physical obstruction with both fifth holds

The exact real full-\(X\) least response on the source with **both** fifth holds is different. Write \(J_X\) for this physical least lift (not the source's Gaussian \(J\)). On each site's unheld tag \(t\), it has value
\[
 (X_i-P_i)/5-\frac{q\cdot X}{86190}\frac{r_t}{w_i},
 \quad q=(-153,-18,21,-36),\quad w=(4,4,4,3),
\]
where the old strict contrasts \(r_t\) in lexicographic unheld order are \((184,-184,204,-204,0)\), \((220,-220,220,-220,0)\), \(0\), and \((9,-9,0,0,0)\), respectively. This follows by the least-norm solution to the one remaining strict contrast equation, orthogonal to the per-site sums; the old expanded free part is unchanged. The actual four column denominators have common denominator \(20150791050=2m_0\). For all three labelled rays above \(q\cdot X\) is odd. At the common odd scale \(m_0=10075395525\), the least lift has half-integrality on exactly two unheld tags at site 0, four at site 1, and two at site 3. Multiplying this common scale by any odd integer leaves that parity pattern unchanged.

For an integral lift of the same scaled aggregate and both holds, twice its difference from the least lift has zero sum at each site and zero total strict contrast. Its parity mask is the eight half-tags. The squared physical debit is one quarter of its weighted squared norm by orthogonality of the original least lift. If the two odd coordinates at site 3 differ, the total zero contrast implies their difference is a multiple of \(8\) (the other two active site contrasts are multiples of \(8\)); site 3 alone costs at least \(96\) in that weighted norm. Otherwise those odd entries agree and their even balancing entries force site 3 cost at least \(18\). Site 1 costs at least \(16\), and its contrast is a multiple of \(440\). If site 0 costs less than \(24\), its only nonzero entries can be the two opposite odd signs, whose contrast is \(\pm408\), not canceled by a multiple of \(440\) with zero site-3 contrast. Hence the total is at least \(58\). It is attained at sites \(0,1,3\) by \((0,0,-1,-1,2)\), \((-1,-1,1,1,0)\), and \((-1,-1,0,0,2)\), in the respective lexicographic unheld orders. All other differences vanish. The [exact replay][checker] verifies the half-tag pattern and floor, including both actual held-out seven rays.

The sharp squared debit is thus \(29/2\) above the physical least value on these odd rays at the same common scale; it is zero on even aggregates \(X_0+X_2\). The extra parity can be read from \(Y_{12}+Y_{23}+Y_{30}\bmod 2\) if those original tags are kept. Therefore requiring both fifth holds, an integral physical lift and the **exact** least norm cannot be achieved by the undilated common odd calibration, even though the expanded-hold anchored existence above works. This is a separate physical obstruction, not a contradiction to the external model or a claim that no marked normalization or charged lift exists.

[model]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Basic.lean#L76-L87
[normalize]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/OfLogVolume.lean#L193-L235
[rotation]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Rotation.lean#L89-L122
[points]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/RankModule/Points.lean#L283-L374
[divisor]: cp397-literal-image-divisor-correction.md
[record]: cp397-shared-edge-record-comparison.md
[raise]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/LogVolume/Basic.lean#L104-L128
[checker]: ../../computations/support/cp397-anchored-gaussian-calibration.js
