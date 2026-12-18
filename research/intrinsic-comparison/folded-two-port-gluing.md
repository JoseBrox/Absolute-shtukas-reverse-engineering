# Gluing two projection ports instead of one equivariant splitting

This is a linear extension of the common pure diagram of the [four signed folded charts](folded-all-six-transition-gluing.md). It distinguishes an upper flag, a chart-dependent retraction, and a low section. The dyadic obstruction for one invariant splitting persists, but it does not obstruct a minimal integral **bundle of both named upper ports** or quotient-only supported restrictions. There is a separate free-rank failure if arbitrary mixed restrictions of all three pure rays are demanded.

## 1. Minimal two-port bundle, integral at 2

Keep the actual middle plane \(W=Aa\oplus Ab\) over any coefficient ring \(A\), with its three named pure rays \(H_0=Aa,H_1=Ab,H_2=A(-a-b)\). The ordered ray pair \((i,j)\) has a primitive actual projection \(q_{i|j}:W\to H_i\) along \(H_j\). For the signed anchor fold \(T(a_0,b_0)=(-a_0+b_0,b_0)\), the two possible upper reads of \(H_0\), in its oriented basis \(a\), are
\[
              q_0(a_0,b_0)=a_0,\qquad q_1(a_0,b_0)=a_0-b_0 .
\]
Both are native chart projections, and signed fold acts on these reads by \((q_0,q_1)\mapsto(-q_1,-q_0)\). In particular
\[
 R:W\xrightarrow{\ \sim\ }H_0\oplus H_0,\qquad
        (a_0,b_0)\longmapsto(a_0,a_0-b_0)
\]
is integral unimodular, after arbitrary coefficient base change. The anchor inclusion maps to the diagonal, and the actual quotient \(W/H_0\) is the read difference \(u-v\). Thus the exact sequence is equivariant **without** a common equivariant splitting. The \(+1\) eigensection would need \(u=-v\), with difference \(2u\), explaining why the eigenline Smith 2 is not a price of this doubled register. The old upper lattice alone cannot serve: a stable read module containing \(q_0\) must contain its conjugate \(q_1\), and these already generate the full dual \(W^\vee\). No additional denominator or stationary pre-selected extra coordinate is required.

This has a canonical version over all three rays. For every unordered pair of other ray choices \(\{j,k\}\) at \(H_i\), use the pair \((q_{i|j},q_{i|k})\) with its two components tagged by their complements. Since \(v_i+v_j+v_k=0\) for the original oriented ray vectors, writing \(x=a_0v_i+b_0v_j\) gives reads \(a_0v_i,(a_0-b_0)v_i\) exactly. Hence the map to the two tagged copies of \(H_i\) is primitive and the difference descends to an isomorphism from \(W/H_i\) (up to the dictated sign from exchanging the tags). In either the original or sign-twisted \(S_3\) lift, transport sends the ordered chart projection to the corresponding ordered chart projection by conjugation. This is equivariance of the **named collection** of six projections, not commutativity of the two idempotents with the same image. In particular it supplies primitive projections/cut restrictions in any chosen two-ray chart while storing both possible old reads on the common pure space.

For both disjoint pairs the tensor of the two-port maps is a primitive isomorphism to four tagged upper observations; the actual four rows form a free basis, so retaining them all needs rank four. The folded actions are the tensor of the signed component swaps, including their signs. The whole-pair exchange sends the first order of factors to the second in the usual way. There is no dyadic \(2\)- or \(4\)-factor here; those factors measure eigencomplement choices, which this diagram never picks. The redundant three-ray **source** quotient and its obstruction to a common invariant section at \(3\) are separate (they concern choosing preimages of ray presentations, not the actual two projection reads). One can keep that quotient as a presented module and use the above flags/ports on the quotient.

## 2. Which sections are unnecessary

The upper inclusion \(H_i\hookrightarrow W\) and lower quotient \(W\to W/H_i\) commute with every actual relabeling and fold, with the evident transported targets. No low section \(W/H_i\to W\) is needed to define them. For both blocks, keeping successive actual upper submodules or quotienting out the specified upper submodule on the other block gives the expected tensor rectangle. For instance
\[
\begin{split}
 (H_i\otimes W_B)\cap(W_A\otimes H_j)&=H_i\otimes H_j,\\
 (H_i\otimes W_B)/(H_i\otimes H_j)&=H_i\otimes(W_B/H_j),\\
 (W_A\otimes W_B)/(H_i\otimes W_B+W_A\otimes H_j)
                         &=(W_A/H_i)\otimes(W_B/H_j).
\end{split}
\]
All the indicated exact sequences are split as scalar modules in any actual local two-ray chart; no chosen section is asserted fixed by the fold. For a pure filtered mark involving the two factors, one can take a paired basis for its flag and the chosen ray in each factor. On the tensor basis the pure comparisons and rectangle operations are then exact, including any actual spectator register on which all supported marks are inert. This proves the corresponding supported restriction diagram, with no requirement of a simultaneous split of an unused graph or unsupported mark. Omitting **only** the low section while still demanding the upper retraction as one stationary map is not sufficient: its kernel would still be an invariant complement, the same dyadic impossibility. One must keep the upper inclusion with quotient only, or keep the old upper retractions with their chart tags as in §1.

## 3. No universal mixed restriction replacing selected two-ray charts

The preceding primitive bundle does not make arbitrary upper-intersection and lower-quotient operations commute if an unused third ray is treated as a supported mark. For actual submodules \(F,I,J\) in a common module and quotient \(\pi:W\to W/J\), the exact natural defect is
\[
 \frac{\pi F\cap\pi I}{\pi(F\cap I)}
 \ \simeq\
 \frac{J\cap(F+I)}{(J\cap F)+(J\cap I)} .
\]
Indeed write \(z=f+i\) in the right numerator, and send it to \(\pi f=-\pi i\) in the left quotient. Changing this decomposition changes the result only by the image of \(F\cap I\). It is onto by lifting a common quotient class, and its kernel is exactly the two intersections displayed on the right: subtract an element of \(F\cap I\) lifting \(\pi f\). No base prime, semisimplicity or splitting assumption enters this module identity.

On the actual pure middle triangle take \(F=H_k,\ I=H_i,\ J=H_j\) with all three distinct. Every pair of these rays is an integral basis of the middle plane, also after every scalar base change. Thus \(F\cap I=0\), whereas the two quotient images each equal the whole \(W/J\), so the defect is one **free** register row. This cannot be removed by inverting 2 or 3, omitting sections, or adding observation ports while keeping the given restriction arrows. On a chosen chart using just two rays, its Boolean span \(\{0,H_i,H_j,W\}\) splits in their common basis and this defect vanishes. It likewise vanishes on the supported distinct-factor operations of §2. Consequently the exact gluing object is a family of actual two-ray ports and supported restriction diagrams; it is not a universal commuting restriction for all previously named pure cuts in arbitrary orders. A retained unsupported third flag must carry its ordered restriction or keep the displayed defect.

The [exact checker](../../computations/check_folded_two_port_gluing.py) verifies the actual matrices of every ordered-ray projection under both lifts, the determinant-one two-port and tensor reads, and the rank-one pure mixed-restriction failure. This result does not claim that all nonpure singleton aliases, external physical graph colors, or their arithmetic base changes acquire commuting restrictions.


## 4. Classify stable read lattices under the admitted ports

A useful general consequence is that the **actual six retractions** generate the entire middle matrix algebra over any coefficient ring \(A\). The two first-coordinate projections \(q_{0|1},q_{0|2}\) differ by the unit off-diagonal \(-E_{12}\), and the second-coordinate counterparts differ by \(-E_{21}\); the two literal diagonal projections are \(E_{11},E_{22}\). Thus the generated algebra is \(\operatorname{Mat}_2(A)\), not just its rational span or a 2-saturated approximation. In the two-fold tensor, keeping the operations on either factor gives all \(\operatorname{Mat}_4(A)\) on the double middle.

Let \(K\) be any coefficient/register module, and \(L_0\subset W^\vee\otimes K\) any initially declared \(A\)-submodule of row reads. If \(N\subset K\) is the submodule generated by the two actual coordinate-register projections of \(L_0\), the smallest read module stable under all these actual ports is exactly \(W^\vee\otimes N\). Each matrix unit isolates one projected register value and copies it to either row coordinate; no other register value is introduced. The identical proof on the double middle uses its four coordinate projections. When the actual extreme-grade projections of the pure joint are also admitted, the formula applies separately to the extreme and middle blocks and, by tensoring, to the nine blocks of two disjoint physical pairs. In particular any full nonempty old CP216 matching read on a sixteen-word lane has a unit in the coordinate projection of every word (each word is a matched endpoint), so this **full admitted pure-port** closure is the entire dual word lattice, without division at any prime. This is a read-module classification under genuinely available projections, not a claim that the pure group alone generates these projections, or that adding reads changes the noncommuting mixed-restriction arrows of §3.


## 5. Exact supported tensor complexes and the remaining extension class

One can express the supported quotient diagram without any convention for low sections by the functorial complex
\[
0\longrightarrow H_i\otimes H_j
 \xrightarrow{(1,-1)}
 (H_i\otimes W_B)\oplus(W_A\otimes H_j)
 \xrightarrow{+} W_A\otimes W_B
 \longrightarrow (W_A/H_i)\otimes(W_B/H_j)\longrightarrow0 .
\]
The inclusions on the first maps are the actual named upper rays. In a pair-adapted basis this is exact on every cutoff of a supported pure product flag: on each tensor basis row the complex is either the indicated unit inclusion/cancellation or the single quotient row. Thus it survives arbitrary coefficient base change and transports by the chart cocycle. The same statement for independent supported spectator factors follows by tensoring the corresponding free exact sequences. For a third ray in the restricted factor one must instead record the exact free defect of §3; merely replacing maps by quotients does not restore cutoff exactness.

The distinction between one stationary retraction and two changing ports is intrinsic. If an enlarged ambient functor contains the old \(W\) equivariantly and still admits a single equivariant retraction onto the **original** anchor \(H_i\) restricting to its identity, restriction to \(W\) would give the forbidden retraction. No such enlargement removes the dyadic term. The two-port construction instead enlarges the output to its regular \(C_2\)-register with the anchor diagonal, not a common retraction to the old anchor. In the original two-row exact sequence, with diagonal anchor \(T a=-a\) and low quotient fixed, choosing any low lift \(b\) gives \(T b=b+c a\); changing it by \(d a\) replaces \(c\) by \(c-2d\). Thus the actual signed fold \(c=1\) represents the nonzero class \(1\) modulo \(2\) in this elementary extension description. Both the low section and invariant upper retraction fail for that same exact reason; neither is required by the supported tensor complex.
