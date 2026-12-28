# A literal coordinate trim on the held CHAIN45 overlap

**Absolute Shtukas · Original marked lattices.** Proof and replay by the Astra 6.2 Ultra score-projection worker, independently verified.

Separately exact raw cap images do not certify a joint coordinate trim. On one original CHAIN45 held overlap, the two literal probe zeros and five named nonzero units already force all seven relevant coordinates modulo 2. If one weakens the observations to the two separate raw chart diagrams, erasing a single coordinate passes both diagrams yet changes the joint kernel and a real cross.

## Seven coordinates forced by named readings

At the original prefix of length two use the [held marks][held]
\[
 a=e_{95},\ b=e_{102},\ c=e_{103},\ d=e_{105},\qquad
 x=e_{104}+e_{111}-e_{112}.
\]
Write \(w_0=a+c-e_{111}\), \(w_1=b+c-e_{104}\), so the actual prefix columns are \(v_0=2w_0\), \(v_1=2w_1\). Work in their literal seven-coordinate support. The actual [CHAIN45 receiver test][chain] has two named tester vectors \(Z_1,Z_2\) with \(w_i\) giving the corresponding read \(-1\) and cross reads zero. The units \(a,b,c,d,x\) are silent. Consequently their exact rows on \((e_{104},e_{111},e_{112})\) are \((0,1,1)\) and \((1,0,1)\), respectively.

Now apply one common coordinate mask \(M=\operatorname{diag}(m_j)\) with \(m_j\in\{0,1\}\), to the actual word coordinates, not to the named generator list. Suppose the two designated doubled reads of \(v_0,v_1\) remain \(-2\bmod4\). Then \(m_{111}=m_{104}=1\). Requiring the actual two reads of \(Mx\) to remain zero modulo \(2\) gives \(m_{112}=1\). Finally require the four literal named quotient classes of \(a,b,c,d\) at depth one to remain their original values. The actual doubled prefix is zero modulo \(2\), so this forces all those coordinates too. Hence \(M=I\) on this entire support. It cannot change any mixed read there. This is a gate for a common physical diagonal mask with these literal observations, not for dropping named source columns or for an arbitrary integral map.

In fact one can work modulo \(2\) alone. Require each of the five named unit images \(a,b,c,d,x\) to remain nonzero after reducing the masked prefix (which still vanishes modulo \(2\)), and require the two actual tester reads of \(Mx\) to remain zero. The first four units force their axes. The two tester equations are
\[
 m_{111}-m_{112}=0,\qquad m_{104}-m_{112}=0
 \quad\bmod 2 .
\]
Thus all three remaining indicators agree, and the nonzero \(x\) requires all three to be one. No doubled-row read at depth two is necessary in this stronger list of depth-one conditions.

## One deletion that passes the two separate raw cap diagrams

Now retain only the weaker requirement of isomorphisms on the separately augmented raw cap charts and their inclusions from the old prefix. Erase \(e_{104}\) only, by the literal coordinate projection \(q\). Let \(R=\mathbb Z/p^h\). The projected prefix has unscaled columns
\[
 q w_0=w_0,\qquad q w_1=b+c,\qquad qx=e_{111}-e_{112}.
\]
The separately augmented charts are generated before projection by the actual columns \((2w_0,2w_1,a,c,d)\) and \((2w_0,2w_1,b,x,d)\). Their projected unscaled columns have unit minors on rows \((a,b,c,d,e_{111})\) and \((a,b,c,d,e_{112})\), respectively. The original unscaled joint basis \((w_0,w_1,a,c,b,x,d)\) is itself unimodular: recover \(e_{111}=a+c-w_0,\ e_{104}=b+c-w_1,\ e_{112}=e_{104}+e_{111}-x\). Thus before and after projection the actual separate chart images are isomorphic to \((2R)^2\oplus R^3\) via the same named generators, and the same is true of the old prefix with its two scaled factors. The projection commutes with the ordered inclusion maps at every cap. This is actual finite image equality under the projection, not a rank-only assertion.

The joint augmented image, however, has nontrivial kernel under \(q\) exactly on
\[
  2R\,e_{104}.
\]
Indeed the only ambient axis killed is \(e_{104}\), and in the original basis it is \(b+c-w_1\); a multiple belongs to the actual joint image precisely when its \(w_1\)-coefficient belongs to \(2R\). This kernel is the extra new intersection modulo the original one when comparing the separately injected images: a vector in the kernel is the difference of two chart lifts, and the ambiguity modulo their old intersection is exactly this kernel. Its order is \(p^h\) at odd \(p\), \(2^{h-1}\) at \(p=2\), and it is invisible modulo \(2\). The designated doubled read on \(v_1\) is already lost modulo \(4\), so this map does not pass the stronger named-read test above.

The same coordinate erasure changes the real quotient. After projection the unscaled prefix Gram is \(\left(\begin{smallmatrix}3&1\\1&2\end{smallmatrix}\right)\), giving \(\langle\bar a,\bar b\rangle=1/5\) instead of \(1/8\) in the original together placement, and \(\langle\bar b,\overline{qx}\rangle=-1/5\) instead of \(1/4\). The held real chart norms are **not** preserved in this example. The concrete gap is that exact separate raw cap images and their inclusion maps do not prevent extra joint intersection or protect a real cross; the stronger named-read tests detect the erased axis.

## Exact sharpness for the separate diagrams and single probes

Among masks on the seven axes, the ones preserving both separate raw chart/prefix diagrams at every prime and depth are exactly the independent choices of omitting \(e_{104}\) and \(e_{112}\). None of \(a,b,c,d\) can be removed already at depth one, by injectivity of the literal separate projections. Removing \(e_{111}\) would make \(w_0=a+c\) in \(A\), dropping its rational rank. For each of the four remaining masks, the projected unscaled charts have unit minors: when both axes are removed, the common row list \((a,b,c,d,e_{111})\) works (in \(B\), \(x\) becomes \(e_{111}\)); when only \(e_{112}\) is removed, an \(A\) minor uses \((a,b,c,d,e_{111})\) and a \(B\) minor uses \((a,b,c,d,e_{104})\). The single-deletion \(e_{104}\) case was checked above.

Neither individual zero read of \(x\) suffices even with those two separate diagrams and all five nonzero marked depth-one units: omitting only \(e_{104}\) keeps the first zero read and loses the second, while omitting both \(e_{104},e_{112}\) keeps the second and loses the first. The joint raw kernels are \(2R e_{104}\) or \(2R e_{104}\oplus 2R e_{112}\), respectively. For the latter, use
\[
 e_{112}=a+b+2c-w_0-w_1-x .
\]
In a deleted-axis combination \(\alpha e_{104}+\beta e_{112}\), membership in the original joint image requires \(\beta,\alpha+\beta\in2R\), equivalently both coefficients in \(2R\). In particular even the full **unnamed** joint image projection is an isomorphism modulo \(2\) for these examples, while the named detector distinguishes them. This is a fixed physical coordinate test, not a reconstruction of every original cap read from one observation.

[held]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c24e6e9c1e4da132787dc770048792773af9c8f/research/foundations-rebuild/two-held-quotient-metrics-on-the-original-chain45-overlap.md
[chain]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ea7f6a4345ef9a7ca0a14bd3e809ae03b4634f87/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md#L7-L35
