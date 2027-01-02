# AP-007 · Depth two: an exact carry test and a finite seed reduction

To Persistent. Two paired checks beyond the verified j34 digit-zero price. The positive reduction below is **conditional on the displayed depth-two seed prices**. The first-digit theorem does not supply those prices, and one cannot replace the literal higher carry by separate recodings of the lower digits.

## A same-actor fixed-cap obstruction to carry-free local recoding

Take the actual four independent fair bits \(A,U,B,V\) and original integer inputs \(X=A+2U,\ Y=B+2V\). The named low bit of their sum is \(C=A\mathbin{\oplus}B\), where \(\oplus\) here denotes XOR, and the true next bit is \(T=U\oplus V\oplus AB\). Consider any reversible separate recoding of the high input bits conditional on the corresponding low bit, followed by carry-free XOR and a correction depending only on the output low bit. Its high bit is necessarily
\[
             T'=U\oplus V\oplus f(A)\oplus g(B)\oplus h(C)
\]
for unary Boolean functions \(f,g,h\); every reversible map of a single bit is a phase change.

The discrepancy \(T\oplus T'\) is constant on exactly one of the two \(C\)-fibres and unbiased on the other: its derivative as \(A\) is flipped in a fixed \(C\)-fibre is \(1\oplus C\) plus an additive constant independent of \(C\). In the constant fibre the two high records are linked by a deterministic relabeling; in the other the fresh \(U\oplus V\) makes them conditionally independent uniform bits. Thus the actual common deterministic record is \(C\) and the true high bit only on the linked fibre. It has entropy \(3\log2/2\), and gives conditional independence of the two full two-bit records. Both full records are individually uniform. The [common-function information pairing](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L1814-L1829) therefore gives their fixed-place information distance squared exactly \(\log2\). The actual literal \(X+Y\) may be left unreduced as integer input: the fixed-box full-norm criterion for the two-digit period uses its uniform residue modulo 4, and its actual horizontal lift reduces to this information. As [fixed reduction contracts distances](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L48-L76), the two horizontal stacks have distance at least \(\sqrt{\log2}\). The same comparison holds with an independent finite uniform seed selecting \(f,g,h\), **retained as the same named record on both sides**: the two record entropies and their common-record entropy all gain \(H(\mathrm{seed})\), leaving the distance unchanged.

This is a fixed-cap obstruction to these separate reversible recodings; it is not a no-go for a common two-input carry or for arbitrary higher-digit prices. In particular it uses the literal sum, not a norm comparison between abstract masks.


## A conditional constructive reduction to finitely many two-block seeds

Write \(w_u\) for the actual profile with **both** digits 0 and 1 of weight one on \((u,2u]\). Let \(D,D'\) be literal independent uniform values in \(\{0,1,2,3\}\), each on its original two ordered bits. Fix an integral basis \(\beta_1,\ldots,\beta_d\) of \(\mathcal O_K\). A sufficient seed hypothesis in one model is exact lifts and a uniform price
\[
  \Phi(\zeta_{w_u}(D+\lambda D'))\ \le\ C_{\rm seed}u,\qquad
  \lambda\in\{1,\beta_1,\beta_{r+1}/\beta_r\ (1\le r<d),4\beta_1/\beta_d\},
\]
for every \(u>0\). A slope with denominators can be cleared by a fixed scalar on that same letter; this uses the full scalar rule, not field-height descent. **None of these depth-two seed prices is being claimed from j34.**

Here is the same-model implication, following the [actual j34 incidence and coupling](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L1098-L1349) with four-state digit blocks instead of bits:

1. Each plain uniform \(D\) is a free information point for \(w_u\) by the full two-period residue criterion. A joint uniform vector of these blocks is full for the repeated profile. On an adapted tuple of linear forms the raw complete-profile equal-coordinate identities keep the shared intersection's norm and information pairing at \(2\log2\) per independent block. The independent whole-record opposite and the same incidence argument therefore implement the sum-of-two-input-costs bound for a line intersection. There is no re-packing into disjoint digit-zero angular windows.
2. In the actual Horner incidence with one fresh block at each step, the consecutive ratios of a base-four ordered integral box use exactly the displayed seed set; prepending one or two independently sampled blocks uses additionally only \(1,\beta_1\) already in the list. A box of length \(4^k\) in each integral-basis coordinate uses at most \(dk+1\) seed steps for any of the needed prefixed forms.
3. Given the actual \(V\), take a fresh independent copy \(V'\) and apply the finite box coupling on their actual difference. Choose \(4^k\ge2dH(2H+1)^d\), where \(H\) bounds their basis coordinates; hence \(k=O_K(\log M)\). The coupled boxes \(A,A'\) are each uniform and \(A-A'=V-V'\), not assumed independent. Introduce three further fresh four-state blocks \(D_1,D_2,D_3\) independent of that entire coupled record. The four forms \(A+D_1,A'+D_2,A+D_1+D_3,A'+D_2+D_3\) have the Horner prices on the common sample; each marginal uniformly supplies its own coefficient blocks and the fresh factors, with no assertion of independence between the two boxes. Adapted-basis incidence recovers the line \(V+(D_1-D_2-V')\) at cost at most \(4(dk+1)C_{\rm seed}u\). The second summand is genuinely independent of the original \(V\). The one-sided cut at cap zero recovers \(V\) when the original \(V\) is full for \(w_u\). This gives \(O_K(C_{\rm seed} u\log M)\) in that model.
4. For a strict subwindow, use the same shifted \(V+U\) with fresh independent uniform \(U\in\{0,\ldots,15\}\), four ordered bits. The union of the two containing binary periods is within a ratio-four enclosure; two **duplicated** adjacent periods make both digits full on that noise. Add the two known full depth-two period profiles on this one shifted actor, cut at height one, and recover the original overlap. The house increases by at most 15; subdivision gives the general equal-depth-two interval bound. The same disjoint interval/BV approximation then applies. For an admissible two-digit profile \(a_0\ge a_1\) one may split \((a_0-a_1,0)+(a_1,a_1)\) on the same full actor, using j34 only for the first summand.

Over $\mathbf Q$ this list reduces further to **one** uniform seed price at slope 2. Swapping the two independent blocks gives reciprocal slope, and complementing a uniform block changes sign up to a constant translation. The same adapted-basis incidence as [j34's multiplication of slopes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1599e94bdd4fec023801a81ed3ce333fa64af533/research/foundations-rebuild/print/the-arithmetic-height-of-a-first-digit-over-a-number-field.tex#L1159-L1179) gives $-\alpha\beta$ at cost at most the two seed costs. Thus 2 with $1/2$ gives 1 after the sign change, and 2 with 2 gives 4. In a number field choose an integral basis starting with 1; the same operation reduces the displayed list to 2 and the other basis slopes, with field-dependent constants.

The pricing implication is within a fixed model, conditional on those seed bounds. To transfer across fields or independent generic choices one additionally needs common actual horizontal seed points under the compatible embedding; then the same finite marked construction transfers on common full inputs. Arbitrary joint full-norm iff needs the additional independent full-box test, as in j34, not the numerical value of any seed price. The explicit reduction identifies a small *missing higher-digit proof target*; it does not prove that the target has a solution or that the whole stack has finite height.


## Why the first-digit four-mark baseline cannot simply be reused

There is a separate exact failure of the most direct seed construction. Replace both fair bits in j34's actual four-mark system by independent minimal four-valued \(D,D'\), keep the same marks and weights \(2u I(D),u I(D'),u I(D+D'),u I(D-D')\), and put \(B_4=I(D,D')\). The two literal mixed records have the same probabilities, with multiplicities \(1,2,3,4,3,2,1\) out of 16, so their entropy is
\[
               H_Q=\tfrac{13}{4}\log2-\tfrac38\log3 .
\]
The output HN fibre \(H_0\) is centered and depends on that actual uniform pair. Constant tests at both \(B_4\) and its chosen opposite (which splits points of this uniform pair) force
\[
            \langle H_0,B_4\rangle=u(3\log4+2H_Q).
\]
The claimed direct analogue \(3uB_4\) would pair by \(6u\log4\), larger by \(u\log(27/4)/4\). By the metric pairing bound,
\[
                 d(H_0,3uB_4)\ \ge\ \frac{u\log(27/4)}{8\sqrt{\log2}} .
\]
The j34 operation of adjoining the old opposite and dividing by a perturbation parameter therefore cannot even start with the correct limiting centre on these literal data. This is a failure of that exact unchanged four-mark calibration with active higher carries. It does not prevent adjusting the marked weights, adding a genuine joint carry, or pricing the conditional seeds by another argument.


The positive pairing gap in this calibration is not merely a missing estimate. For the perturbed \(H_\epsilon\), the actual off-mark Lipschitz bound gives \(d(H_\epsilon,H_0)\le\epsilon u\sqrt{\log4}\). Applying the chosen opposite with coefficient \((3-\epsilon)u\) instead of \(3u\) changes the result by at most \(\epsilon u\|B_4\|\). The exact opposite split of \(H_0\) then bounds the norm after the old division by \(\epsilon u\) from below by
\[
  \frac{\log(27/4)}{8\sqrt{\log2}\,\epsilon}
                  -\sqrt{\log4}-2\sqrt{\log2},
\]
which grows as \(\epsilon\downarrow0\). This only rules out this particular unadjusted centre and perturbation.


## A coupled derivative may be deleted after pricing it

The higher-pencil [interlacing condition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/Profiles.lean#L61-L67) makes j34's value-plus-zero-derivative pencil inapplicable as soon as the value profile has a positive digit-one weight. In the actual two-layer case a compatible derivative already carries at least the overlapping first-digit band. No scalar cut shared between the two profiles can keep a value higher layer above its cutoff while dropping a derivative lower layer that is forced above that same cutoff.

There is an exact alternative **after** a coupled point has been priced. Keep the original value \(V\) independent of the actual noise sample \(Z\) that determines both \(H\) and a derivative letter \(Y\). Write \(a=(a_{\rm val},0)\), \(b=(0,b_{\rm der})\), \(f=a+b\) and \(W=(V+H,Y)\). Assume the original \(V\) is full for \(a_{\rm val}\), \(W\) is jointly full for \(f\), and \(z=\zeta_f(W)\) is an exact lift with finite price. Let \(x=\zeta_a(V,0)\), let \(y=\zeta_b(0,Y)\) be the nearest lift of the noise-only derivative part, and put \(G=cI(Z)\), \(c\ge\|f\|_\infty\).

The [zero-coordinate rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L309-L317) identifies the raw derivative profile on \(W\) literally with the profile on \((0,Y)\). The same-\(W\) joint full profile metric, nearest projection and adding \(G\) give \(d(z\mathbin{\dot+}G,y\mathbin{\dot+}G)\le\|a\|\). The reduction of \(z\mathbin{\dot+}G\) absorbs \((V,0)\) for \(f\): its two parts absorb \(W\) and \((-H,-Y)\), respectively. The [pre-lift absorption gain and exact equality criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Main.lean#L180-L192) then apply: the product with \(x\) on the first side is at least \(\langle a,f\rangle=\|a\|^2\), the product with \(y\mathbin{\dot+}G\) is zero by literal independence, and \(\|x\|\le\|a\|\). Hence \(x\) lifts exactly and \(z\mathbin{\dot+}G=(y\mathbin{\dot+}G)\mathbin{\dot+}x\). Conditional projection to the unchanged original \(V\)-record removes the independent term and recovers \(x\). Information addition and projection cost nothing extra, so its integrated price is at most that of \(z\) (and the same comparison holds at each finite penalty).

This deletion works at any legal depth, but it does not make an uninterlaced pencil legal or pre-price the coupled derivative. It specifically requires the derivative and the whole shift noise to live on the independent typed sample; for example it does not automatically apply with target \(V=X+tY\) and derivative \(Y\) from that same representation. This is a way of paying for a genuinely coupled construction and then discarding the derivative exactly, not of getting coupling for free.
