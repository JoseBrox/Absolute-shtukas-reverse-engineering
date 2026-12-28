# CP397: a shared-index obstruction in the original site-local placement

The direct endpoint tests do not decide whether some different raw lift admits the shared-index product of the [OpenAI comparison][source]. For one natural site-local placement there is a stronger answer. **No raw lift with at least two nonzero source-site blocks is such a product in this placement**, even when all 48 original free axes are allowed arbitrary real coefficients. This applies to the actual CP397 inputs described below. It rules out this particular transfer of the source theorem, not the source theorem or a differently calibrated placement.

## The physical placement

There are four sites in cyclic order, six original source tags at each site, and six additional coordinates for each source tag: two ports at each other site. In the 168-axis physical chart the coefficient on a tied port equals the corresponding raw source-tag coefficient. For each directed adjacent arc at least one of its two ports is tied, and any remaining port there is killed. The opposite site's two ports are free. The [original reconstruction][cp] has 24 source, 66 tied, 48 free, and 30 killed coordinates. The local model has three mutually orthogonal types of symbols: a vacuum, the six source-tag basis symbols for that site, and a separate two-dimensional port space for each other origin. The original source axis is its one-site source monomial, and the original axis at a port is the two-site monomial consisting of the same source tag at the origin and the corresponding port (including the origin label) at the receiver. Distinct axes go to distinct orthonormal monomials. The lift and the equality of each tied coefficient can therefore be decoded by the original coordinate reads; no new arithmetic axes are allowed. Injective local changes of basis, or independent local enlargements that add no new coefficients to the placed tensor, preserve the cut ranks.

Write \(u_s\) for the six-vector of source coefficients at site \(s\). Let \(D_s\) be the span of the two six-vectors of coefficients on the free opposite arc from \(s\). Set
\[
 a_s=1_{\{u_s\ne0\}},\quad d_s=\dim D_s,\quad
 h_s=\dim(D_s+\mathbf R u_s),\quad H=\sum_s h_s,\quad m=\sum_s a_s .
\]
There are only three possible \((d_s,h_s)\) for \(a_s=0\) and five for \(a_s=1\); no assumption of independence of the free axes or of the two free columns is needed.

## Exact ranks

Flatten across any cut with the vacuum, one-excitation and two-excitation blocks kept separate. The crossing block uses one excitation on each side. Its ranks add over independently typed origin and receiving port spaces. For a singleton \(s\), the outgoing block has rank \(h_s\). The two adjacent incoming source vectors contribute \(a_{s-1}+a_{s+1}\) and the opposite incoming ports add \(d_{s+2}\). The singleton-side source vector is already in its outgoing column span. Since \(m\ge2\), the complement always has an active source and a tied edge lying entirely on that side. Its nonzero internal two-excitation component adds one independent vacuum-to-complement direction. Thus
\[
 R_s=1+h_s+a_{s-1}+a_{s+1}+d_{s+2}.
\]
For an adjacent pair cut both tied and free arcs cross for every origin (at least one tied arc from each origin). The crossing rank is \(H\); there is one independent additional direction for each active side, from a tied internal rank-one component in the two-excitation space. When a side has no active source, neither its internal tied component nor its source singles contribute, and no free arc is internal. Hence
\[
 R_{ij|kl}=H+1_{\{a_i+a_j>0\}}+1_{\{a_k+a_l>0\}}
 \qquad (\{i,j\},\{k,l\}\text{ adjacent}).
\]
Across the opposite cut all tied arcs cross and every free arc is internal. The crossing rank is \(m\). A side's source singles already lie in the crossing space, so its independent extra direction exists exactly when some internal free coefficients are nonzero:
\[
 R_{02|13}=m+1_{\{d_0+d_2>0\}}+1_{\{d_1+d_3>0\}}.
\]
These additions do not assume orthogonality of the six-vectors within an origin. An independent two-excitation component cannot be canceled by the crossing matrices, which have only one excitation in each local side. When an internal component lies wholly in the crossing span, it can be eliminated from the vacuum row or column; eliminating both causes no spurious vacuum-to-vacuum rank because the relevant source singles lie in disjoint source/port block types (an outgoing source row couples to an incoming port column, not to another source column).

## Shared-index contradiction

For a shared-index product an index of cardinality \(n_\nu\) contributes the factor \(n_\nu\) to the cut rank precisely when its support meets both sides. A factor whose support is internal stays a nonzero vector on one side and contributes rank one. This follows by viewing each shared index as a diagonal tensor in separately named bases and taking their tensor product, with only local regrouping of factors. Consequently for every two-two cut,
\[
 R_{ij|kl}\mid R_iR_j,\qquad R_{ij|kl}\mid R_kR_l .
\]
The three necessary divisibilities, on both sides, already rule out all 225 active-adjacent-two and all 375 active-three cases. For active opposite pair \(0,2\), only 4 of 225 cases survive, all with tuple \((4,6,4,6;8,4,8)\), where the paired cuts are \(01|23,02|13,03|12\). The only possible multiple-of-three shared index would have support exactly \(\{1,3\}\), by the singleton valuations. Both adjacent cuts cross this support but have no factor of three. For active-four, only 12 of 625 cases survive, all with tuple \((6,6,6,6;9,6,9)\). Singleton valuations of one mean the shared indices divisible by three have disjoint support; an adjacent cut of valuation two requires two supports, necessarily two pairs. A two-two cut crosses a perfect matching in zero or two edges, never one, contradicting the opposite cut of rank six. The argument allows indices shared across more than two sites. The [exact checker][checker] constructs the literal pin pattern, verifies that the 168 coordinates have the stated stock, and compares all seven formulas against 10,150 exact integer flattening ranks on physical representatives of every enumerated stratum. A separate replay across all ordered site patterns gives 24,325 ranks and tests 300 further signed/correlated representative tensors. The formulas above, not the finite sampling of coefficients, justify passing from strata representatives to all real free coefficients. No sufficiency of cut ranks has been used.

## Tensor powers do not remove the obstruction

If \(T\) is one of these placed tensors, grouping the local factors of \(T^{\otimes n}\) at their original sites raises every flattening rank to the \(n\)-th power. All divisibility failures persist. In the opposite-two survivor the same two singleton supports are the only possible sites of any \(3\)-bearing index, so the contradiction persists. In the all-active survivor, each singleton valuation becomes \(n\) and each adjacent-cut valuation \(2n\). This saturates the sum of singleton valuations on **both** sides of **both** adjacent cuts. Equality forces every \(3\)-bearing index with at least two sites to cross both those partitions and to meet each side in exactly one site: an internal support or a multiple incidence on one side creates strict slack. The only possible supports are then \(\{0,2\}\) and \(\{1,3\}\), neither of which crosses \(02|13\), contrary to its positive \(3\)-valuation. Thus no positive tensor power of a fixed literal lift passes the shared-index test. This is not a statement about border approximation or arbitrary local restrictions of larger unrelated tensors.

## Consequences on the actual named directions

The complete marked outputs in cyclic order are
\[
 M X=(2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ X_3+X_0),
\]
where \(X_s\) is the sum of the six source tags at \(s\). The first old \(A\)-ray \(X=(0,8,1,-2)/17\) gives \((8/17,1,0,-2/17)\) and has three active source blocks in every lift. The original held-out \(X=(1,-2,4,-8)\) gives \((0,0,0,-7)\) and all four blocks are active. Likewise the first old \(C\)-ray \(X=(8,7,0,-8)/23\) gives \((1,14/23,-8/23,0)\), and \(X=(1,-2,4,-1)\) gives \((0,0,7,0)\). Since \(M\) has determinant seven, fixing any one of these complete outputs fixes its \(X\), although it need not fix individual tag coefficients. The whole nonzero plane spanned by the displayed \(A\)-ray and its held-out direction also has at least two active blocks: if the held-out coefficient is nonzero then site 0 is active and sites 1, 2 and 3 cannot all cancel simultaneously; otherwise the \(A\)-ray has three active blocks.

The seven-digit exclusion extends to **every** original integral-at-seven raw lift of a first hidden digit. Over \(\mathbf Z_{(7)}\) suppose \(MX\in 7\mathbf Z_{(7)}^4\) but \((MX)/7\notin M\mathbf Z_{(7)}^4\). Then \(X\bmod 7\ne0\) (otherwise \(X/7\) witnesses membership). The kernel of \(M\bmod7\) is the line of \((1,-2,4,-8)\), whose four coordinates are all nonzero modulo seven. Hence every source block is active in any such lift, regardless of the free axes.

The [two-error theorem][two-error] requires the comparison target \(Y\) to be a product of shared indices, while not requiring the approximant \(Z\) to be one. The obstruction applies to taking a lift of these native vectors as \(Y\); it does not bar them from appearing as \(Z\), as a restriction of a different tensor, or in a distinct placement.

The placement respects the original physical Frobenius norm and literal decoder, which is why the obstruction is relevant to the attempted transfer. The comparison could still use a different local placement or a different calibrated intermediate tensor, with additional coefficient directions carrying genuine structure rather than the original free axes. This argument neither constructs that bridge nor shows it is impossible.

[source]: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L168-L184
[checker]: ../../computations/support/cp397-site-local-shared-index-obstruction.js
[cp]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b4d65cf4ebe669c316996e453cfb6f3865c100e1/research/intrinsic-comparison/cp397-orthogonal-seven-local-split.md#L7-L11
[two-error]: https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268
