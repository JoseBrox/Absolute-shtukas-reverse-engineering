# Exact word-Euclidean lift cost of the marked entry-11 switch

**Abstract.** Use the actual fixed signed entry-11 carrier of Artuskg's original marked diagram, switched to 2 or 7 as in EJ. Count only the original physical word coordinates at each tagged vertex, with the original copy multiplicities, and optimize over all full literal reader competitors. The word-only least cost is rank one on the observed report: the measured internal coordinate \(m\) has positive cost, while \(x\) has no separate word cost at fixed \(m\) because its private outside slack is not a physical word. The proof gives the exact full-coordinate quotient and a checkable finite rational coefficient for \((p,r,n)=(2,1,1)\). Neither a general recovery theorem nor a W metric is used.

Use the original signed finite entry-11 carrier, with its true two-tag rules, in the nonunit switch of AP27EJ derived from Artuskg's unmerged proposal #79. Count each actual physical stable word vector in each original tagged vertex, with the ordinary Euclidean square of its word coordinates. On that single specified norm, the outside scalar \(x\) has zero cost once the internal observed return coordinate \(m\) is fixed: the original scalar observation slack is not a word coordinate. On the nonzero \(m\)-line, however, the entire full-coordinate least lift has an exact positive quadratic cost. We derive an exact finite minimum for every \(p=2,7\) and fixed \(r,n\ge1\), compute its coefficient at \((p,r,n)=(2,1,1)\), and give positive bounds independent of \(n\) for each fixed \(p,r\). Neither the general recovery claims of the draft nor any finite W realization is used.

## 1. One physical count on the actual finite integer presentation

All equations, marked \(x,m\), and individual \(p\)-clocks are those of AP27EJ. In particular put \(q=126\), \(s=p^r\). The measured physical return is \(m=qA_0\) relative to the zero terminal \(O\); the outside row is \(s x=m+p^{r+1}t,\ y=x\). The original zero-probe prescription is used. Over the reals the allowed reader at each local site is the span of its actual primitive stable word basis. Use exactly the order
\[
 3\text{ OR1 sites},\quad 6\text{ OR3 sites }0,\ldots,5,\quad 5\text{ K sites}
\]
with respective stable ranks \(25,16,2\), physical word dimensions \(64,64,96\), and total stable rank 181 on each tag. Let \(D_T\) be the actual physical basis row matrix for site type \(T\). If its stable coefficients are \(u\), the counted physical vector is \(D_T^{\mathsf T}u\), not the stable-coordinate vector with a putative identity Gram. Each site's Gram is \(G_T=D_TD_T^{\mathsf T}\), positive definite. The raw Euclidean square norm is the sum of these squares over all site blocks, over both tags, and over the **original vertices**. When one identical reader occupies sites in two original vertices, it is included twice, not once per glued class. A reuse of a vertex in a switch equation makes no additional vertex or copy cost.

We use no separate cost on gauges, private signal auxiliaries, private optional slacks, or the scalar outside observer slack. These are scalar labels or auxiliaries, not the physical reader waveforms whose word coordinates are counted. The return is \(H_{\rm fix}u\) and is not an extra source cost. This is a genuine positive Euclidean form on actual raw words; ignoring scalar extras makes the full presentation a seminorm if one appends those extras as extra variables. For fixed \(x,m\) the observer slack is the real number \((s x-m)/p^{r+1}\) and imposes no further restriction on the words. Both optional scalar slacks at each original cell are likewise uniquely solved over \(\mathbb R\) once their two tagged actual reads are fixed. Their rows are retained; they are not replaced arithmetically by free divisibility. This real solution space is the span of the ordinary kernel of the original finite integer matrix: its rational kernel has a rational basis, whose denominators can be cleared on complete witnessed solutions. Thus no external competitors were removed by first demanding an integral or preassigned gauge section.

## 2. Orthogonal elimination in the true word coordinates

The stable positive OR3 word space is identical at all six receivers. On it let \(w_f\) be the unique least word-norm vector with \(f(w_f)=1\) for the actual old \(f=e_{28}^*-e_{12}^*-e_{20}^*\). This exists since the actual old row \(D_4\) has \(f(D_4)=1\). If \(F\) is the corresponding row of values on the original 16 basis rows, write
\[
       \rho=\|w_f\|^2=(F G_{\rm OR3}^{-1}F^{\mathsf T})^{-1}.
 \tag{1}
\]
The word-orthogonal projection onto \(\mathbb R w_f\) is \(u\mapsto f(u)w_f\). On every nonzero receiver \(i>0\), the removed word lies in the same allowed stable site, both probes vanish on it, and its extension by zero is radical for \(H_{\rm fix}\) because the return sees only \(f_i\) there. This is the actual signed supported-radical statement from the overlap proof; it can also be checked row by row from the retained form, whose 16 columns of each such site are multiples of \(F\). Replacing all nonzero OR3 readers, in all tags and vertices, by this same projection preserves every return, every probe and every literal nonzero-reader sharing. Moreover the switches at 1 and 4 are coordinatewise scalar linear equations on the two tags. Applying the same linear projection of the true 64-word space to **all four** operands commutes with the tag coefficients, hence with the full switch rows. It is not a projection onto different frame-dependent unit choices. This step decreases the count and does not change admissibility.

Next consider one real zero terminal and one tag with prescribed gauge \(g\). This is the affine slice of the actual kernel \(H_{\rm fix}u=0\) with \(a=7g\). All original marked identities remain, in particular \(f_i=q_i g\) and the unused marked \(b\)-reading is not artificially fixed. The slice is nonempty by the actual signed integral \(k_g\) and is exactly specified by these \(H_{\rm fix}\) and \(a\) constraints. For a terminal whose 0-reader is used in an unrestricted splice, the absent extra observation on that reader makes it cost precisely one additional copy of its squared norm. There is no cross-vertex term at that site: the splice must have the **same raw vector** of all 64 coordinates. Similarly a terminal whose 1-reader is used in a splice contributes one further copy of that 1-reader's squared norm. At an unrestricted splice all other physical blocks have no extra at-site sharing or return constraints besides the observed \(x_1=f_1-18a\), and minimal cost sets them to zero after the two literal slots have been supplied. They do not have zero-terminal conditions.

Let \(G^{[0]}\) be the full direct sum word Gram on the 181 stable coordinates. Let \(G^{[1]}\) be obtained by doubling just the first OR3 block (the genuine receiver 0). Fix a row basis \(J\) of the row space of the signed \(H_{\rm fix}\) and let \(L\) be its 16 rows followed by the actual integral \(a\)-row on all 181 coordinates. Set \(e=(0,\ldots,0,7)^{\mathsf T}\). Then the exact three squared-norm coefficients for zero, 0-shared, and 1-shared terminals are, respectively,
\[
 \begin{split}
 C_0 &= e^{\mathsf T}\bigl[L(G^{[0]})^{-1}L^{\mathsf T}\bigr]^{-1}e,\\
 C_U &= e^{\mathsf T}\bigl[L(G^{[1]})^{-1}L^{\mathsf T}\bigr]^{-1}e,\\
 C_V &= C_0+q^2\rho .
 \end{split}
 \tag{2}
\]
These are costs for a unit gauge **on one tag**. Indeed the full-rank \(L\) follows from the actual \(a=7\) kernel lift. The minimum in the first two cases is attained uniquely on the full weighted space by \((G^{[j]})^{-1}L^{\mathsf T}[L(G^{[j]})^{-1}L^{\mathsf T}]^{-1}e\). This retains all 181 possible stable coordinates, the actual zero return, and all old probes; no unmarked components are assumed orthogonal to the gauge in advance. The conditional 1-reader has \(f=qg\) and necessarily is \(qg w_f\) at the minimum by the preceding compatible projection, so its additional squared cost is exactly \(q^2\rho\,g^2\). The other 0-reader weights are unaffected by projection at 1. No type in this diagram has both slots shared with unrestricted splices.

These site minima really assemble simultaneously. All switch operands after the nonzero-reader projection are multiples of the same \(w_f\), on each tag. Then, for fixed gauges, their 64-coordinate equations hold precisely when the original coefficient-weighted scalar equations hold on those gauges; necessity applies \(f\), and sufficiency multiplies the equalities by \(w_f\). Over \(\mathbb R\), \(q,q_4\) are nonzero and the compared \(\alpha\) or \(\beta\) gauges agree exactly, as opposed to their true annihilator ideals in the raw finite problem. Supply the entire minimizing zero-reader at receiver 0 where it is shared, with its actual minimizing \(b\)-read; there is no switch at that receiver. Its only other occurrence is in the corresponding unrestricted splice. The latter is then completed with the literal projected reader of the appropriate terminal at 1, and its return and both slacks are the originals. Thus (1)–(2) give an exact Hilbert quotient of all full native lifts, not a surrogate norm from the gauge presentation.

## 3. Exact scalar minimum for the original measured return

Write \(o=(o_1,o_2)\) for the **free absolute** gauge of the zero terminal \(O\), and do not set it to zero in the full least problem. For every cell put \(u=a_{k,j}\), \(v=a_{k,j+1}\), \(d=D_k\), where these are the relative \(\alpha\)- and \(\beta\)-signals of the original diagram. Its two absolute tag gauges are
\[
           g_U=o+(u,-u/s),\qquad
           g_V=o+(v,(d-v)/s).
 \tag{3}
\]
The \(U\)-terminal has its 0-reader copied into the private optional vertex; the \(V\)-terminal has its 1-reader copied there. The origin \(O\) itself has a copied 0-reader in the single measurement and is counted once as a zero terminal, with weight \(C_U\). The first signal terminal \(A_0\) has a copied 1-reader in that measurement and weight \(C_V\); each other \(\alpha\) signal terminal has weight \(C_0\). The last \(A_n=0\) is the origin, not one more terminal. The designated \(D_k\) has weight \(C_0\), with just its absolute \(\beta=o_1+s o_2+d\) constrained. An \(\alpha\)-only signal of relative value \(a\) has least gauge square \((o_1+a)^2\); a \(\beta\)-only signal of relative value \(d\) has least gauge square \((o_1+s o_2+d)^2/(1+s^2)\). These minima are jointly attainable because no other channel of a signal-only terminal is compared.

Consequently with \(A_0=m/q\) the exact squared least word norm is the minimum over \(o\), the original \(\alpha\) signals and the \(\beta\) signals \(D_k\) of
\[
\begin{aligned}
 & C_U\|o\|^2+C_V(o_1+A_0)^2+
         C_0\sum_{k=1}^{n-1}(o_1+A_k)^2\\
 &+\sum_{k=0}^{n-1}\left\{
     C_0\sum_{j=2}^{p-1}(o_1+a_{k,j})^2+
     \frac{C_0}{1+s^2}(o_1+s o_2+D_k)^2 \right.\\[-2pt]
 &\hspace{58pt}\left.+
     \sum_{j=0}^{p-1}\bigl[
      C_U\|o+(a_{k,j},-a_{k,j}/s)\|^2+
      C_V\|o+(a_{k,j+1},(D_k-a_{k,j+1})/s)\|^2
             \bigr]\right\},\\
 &a_{k,0}=0,\quad a_{k,1}=A_k,\quad a_{k,p}=A_{k+1},\quad A_n=0 .
\end{aligned}
 \tag{4}
\]
This derivation also preserves actual external competitors at fixed \(x,m\): take the exact minimizing raw words, then set the real original slacks as required, in particular the outside \(t\), and observe the fixed \(x,m\). Conversely every full lift is bounded below by the right side from the site projection and the exact terminal minimizations. The quadratic is coercive in its optimization variables for fixed \(A_0\), since the individual absolute signal terms and the positive origin cost bound all those variables. Its coefficient in \(A_0^2\) is positive. For example, keeping only the two actual origin/first-signal costs gives the lower bound \(C_U C_V A_0^2/(C_U+C_V)\). Taking \(o=0\) and all variable signals zero except the fixed \(A_0\) gives the upper bound \((C_U+C_V)(1+s^{-2})A_0^2+C_V A_0^2\): the only nonzero \(U,V\) gauges then occur at the first-row edges adjacent to \(A_0\). These give nontrivial \(\Theta(1)\) bounds in \(n\) at fixed \(p,r\) on the same positive measured line. The complementary asymptotic analysis, if used, is on this word count and need not change its weights.

## 4. Exact finite branch and original stock constants

For \(p=2,n=1\) there are two cells, no intermediate \(\alpha\) terminals, and one \(\beta\) signal \(D_0\). Put \(A_0=1\) in (4), and write \(z=o_2+D_0/s\). The two \(U\)-gauge terms and the origin leave \(C_U[2o_2^2+(o_2-1/s)^2]\), which minimizes independently at \(o_2=1/(3s)\). The remaining two-variable minimization gives the exact coefficient \(\eta_s=E-v^{\mathsf T}M^{-1}v\) of \(A_0^2\), with
\[
 \begin{gathered}
 E=C_U(1+2/(3s^2))+C_V(2+1/s^2),\qquad
 v=\binom{C_U+2C_V}{-C_V/s},\\
 M=\begin{pmatrix}
 3(C_U+C_V)+C_0/(1+s^2) & C_0 s/(1+s^2)\\
 C_0 s/(1+s^2) & 2C_V+C_0s^2/(1+s^2)
 \end{pmatrix}.
 \end{gathered}
 \tag{5}
\]
For the exact original stable rows let \(D=236649560888355213951850171864509\) (just the common rational denominator, distinct from the basis matrices and local signal labels). The exact values are
\[
\begin{array}{c|c}
 \rho & 315/124\\
 D C_0 &1260114734766645659185963254899976330737\\
 D C_U &1260623999069781542988083496836980147313\\
 D C_V &1269658849726557039215482332307106150402 .
\end{array}
 \tag{6}
\]
They are obtained from (1) and the \(17\)-constraint inverse in (2) over \(\mathbb Q\), with the original exact \(D_T\) and signed \(H_{\rm fix}\) captured directly from the unchanged, pinned native checker. The checker verifies the original alternating sign, the block sizes and order, the supported-radical column identities above, \(f(D_4)=1\), vanishing old probes on the stable OR3 rows, and the complete \(H_{\rm fix}u=0,a=7,f_i=q_i\) conditions on both rational minimizers. It separately recomputes (4) from direct two-gauge Hilbert constraints and checks four exact settings, including the branch of (5). In the case \(r=1\), thus \(s=2\), the exact positive quotient coefficient on the measured return coordinate is \(\eta_2/126^2\) with (5)–(6), approximately \(603.2716665\). The least squared word norm is \((\eta_2/126^2)m^2\). With the target measured line in the usual unit coordinate \(m\), the nonzero coarea factor of the measured read is \(126/\sqrt{\eta_2}\); there is no asserted two-dimensional coarea on \((x,m)\) for this choice because \(x\) is a zero-cost coordinate at fixed \(m\).

This real comparison and AP27EJ concern the **same** diagram and measurements. For the just evaluated \((2,1,1)\) branch, AP27EJ says ordinary outside input is \(2\mathbb Z\), directly fresh outside input first loses that digit at depth 3, and actual raw already loses it at depth 1. The marked \(m\) has ordinary ideal \(252\mathbb Z\) and its fresh and raw reductions differ at depth 2. The real coefficient above is neither index; a nonzero outside \(x\) at \(m=0\) costs no words in this declared form. No artificial scalar weight is silently attached to restore an arithmetic comparison. Adding a separately declared weight on a scalar slack would be a different count.

## Exact provenance and replay scope

Artuskg (AI-assisted research), [external unmerged PR #79](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/79), [exact head §8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b239be28246718557a2a0408387d77dbec36344/research/foundations-rebuild/recovery-under-joint-receiver-equations.md#L466-L522), blob f5a6f3da81fee2931474d181de460d744211cfea, provided the actual switch and observations for its chosen unit primes. AP27EJ primary and companion exact source SHA-256 e514cd831a91cc2c5f7958c9a3968166657b974269873a16227bc7b587fe006f and 7098dca90b23400841154c54707af3560246e4bf7597c35541354820c368cd7a give the original switched-prime arithmetic on exactly these marked diagrams. The finite signed word stock at d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e is [the original signed repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md) blob 7ca1355e6543cf04abcc4a24c619c9ab99dcb376, signed native checker blob 984bad3db25c0fa9158bcd861f72a9f73ff74a09, [overlap §§1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/gluing-overlapping-marked-receivers.md) blob 44492ef842b47e5fdaaaeabf69c32f60d2f75934, and [native signed cycle checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/check-actual-cyclic-native-overlap.js) blob 6430cb5f8c33f04bf0647e1766d9021c9b6a0655. Our checker takes the repository root, verifies that exact Git blob, reuses only its stock signed capture path (which checks the original raw data pins), reads the actual source blocks with Node's file permissions confined to the configured stock directory, and uses rational arithmetic afterward. It does not evaluate arbitrary metric choices or produce a finite model of W.

## Navigation and verification

- [Companion: the free-origin cost along the chain](stable-real-cost-along-the-original-delayed-entry11-measurement.md).
- [Appendix: the sharp word-only correction rate](word-only-free-origin-rate-addendum.md).
- [Exact signed-stock replay README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-entry11-word-euclidean-lift-cost/README.md); the stock reconstruction takes an explicit checkout path and computes the exact rational word-Gram restrictions.
