# CP397: exact trace–pole–infinity cap transfer and the inherited metric obstruction

**To Persistent.** This is a fixed-block test of the non-Gaussian-law route through the actual source's trace interpolation, rational pole jets and infinity flag. It gives exact algebraic transfer (with a sharp depth correction) and rules out the simplest orthogonal coefficient interpretation of the inherited metric. It does not construct an inherited metric on the Harder–Narasimhan fibre or a native charged upper bound.

## The source block on original labelled coefficients

Take a block of \(D\) existing \(\mathbf Z[i]\) entries of one original CP397 growing rung, in their literal repaired scalar sections, with metrics \(g_{j,B}\) times the standard coefficient metric on each pair. The source [upper bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Main.lean#L127-L151) takes \(S.n=16n_i\) for the actual rung count \(n_i\), and its [integer-to-jet step](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Integers.lean#L163-L189) uses \(D=4S.n\). Specialize the allowed nonrational interpolation node to \(i\), distinct from the actual rational poles. The [source trace construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Polynomial/ProjectiveLine/HermiteTrace.lean#L49-L109) emits \(P=q+\bar q\), where
\[
 q(X)=(X+i)^D\sum_{\ell=0}^{D-1}V_\ell(X-i)^\ell .
\]
Use \(A(V)=P/2=\Re q\), an integer polynomial of degree \(<2D\). This removes the common factor two and no further scalar rational division works integrally on every old input: the top coefficient can be one. This is the same trace coefficient diagram with an explicitly stated scalar normalization, not a claim that the source formal proof selected \(i\) or divided by two.

The source rational pole list includes \(-1,-2\) in the applicable case, and its infinity jet is the reversed coefficient tuple in degree \(2D\), including the leading padded zero. See [Jets](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean#L80-L87) and [the pole list and ordered estimates](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean#L153-L166). The first \(D\) Taylor jets at each of these two poles jointly recover the full degree-\(<2D\) coefficient tuple over \(\mathbf Z\): the monic powers \((X+1)^D,(X+2)^D\) are comaximal over \(\mathbf Z[X]\) and the monic CRT inverse is integral. Equivalently their confluent Taylor determinant is a unit. Thus these two actual pole blocks and the complete reversed infinity flag carry exactly the same coefficient caps, without an extra loss from passing between them. This is a statement about full finite jet tuples, not an identification with a shorter priced infinity profile.

## Exact marked reconstruction at odd primes and sharp dyadic correction

If \(J\) denotes Taylor at \(i\) modulo \(\epsilon^D\), the actual labelled inverse over \(\mathbf Q\) is
\[
  A^{-1}(F)=2(2i+\epsilon)^{-D}J(F),
\]
with its entries read in the original order \(\ell<D\). Indeed \(\bar q\) vanishes to order \(D\) at \(i\). At every odd prime the inverse and the forward coefficient map are integral, so the complete reversed infinity coefficient cap or the two named rational-pole caps recover the actual old tuple at the **same depth**. This includes the original odd protected cap at \(7\), not an identification of the original labels with unlabelled cardinalities.

At a rational \(2\)-power the exact number of extra coefficient digits needed uniformly is
\[
 E(D)=\max_{0\le k<D}\left[D+k-1-v_2\binom{D+k-1}{k}\right]
     =2D-2-s_2(D-1).
\]
Here \(s_2\) is binary digit sum. The first formula is the largest denominator in the coefficients of \(2(2i+\epsilon)^{-D}\); \(J\) is integral and the input polynomial \(F=1\) attains those denominators. For the second formula use the binary carry formula for \(v_2\binom{D+k-1}{k}\), and \(s_2(D+k-1)=s_2(2k+(D-1-k))\le s_2(k)+D-1-k\). Equality holds at \(k=D-1\). On the stated source block this is \(128n_i-8-s_2(n_i-1)\). At output depth \(h+E(D)\) the entire old cap at \(2^h\) can be decoded. At any smaller uniform output depth it need not be: the old integral difference \(2^{h+E(D)-1}A^{-1}(1)\) changes an old depth-\(h\) read, while its entire emitted coefficient tuple is zero modulo \(2^{h+E(D)-1}\). The same difference vanishes in every integral rational pole jet at that output depth. In the actual independently prepared actor these residue differences occur whenever the corresponding requested (possibly composite, to hold fixed an odd cap) modulus belongs to the preparation menu. This does not claim that varying the old dyadic inputs is possible while freezing every other old side tape.

One can also see loss directly at depth one. Set \(u=X+1\), \(\delta=i+1\) over characteristic two, with \(\delta^2=0\). Modulo two a term \((a+ib)(X-i)^\ell(X+i)^D\) contributes real coefficient polynomial
\[
 a u^{D+\ell}
 + (D+\ell\bmod2)(a+b)u^{D+\ell-1}.
\]
As \(D\) is even, the normalized trace map has image exactly \(u^D\mathbf F_2[u]_{<D}\), of rank \(D\) out of \(2D\). For example \(ie_0\) is erased. At depth \(h\) one may multiply these \(D\) kernel directions by \(2^{h-1}\), which gives distinct old labelled cap directions invisible in all same-depth output coefficients and pole jets. Keeping the intrinsic trace image lattice, adding a raw side record, or measuring extra emitted digits are different alternatives; the test does not rule them out.

## Real pairing before the fibre

Consider two old orthogonal unit directions on distinct named source copies, \(e_{D-1}\) and \(i e_{D-2}\), on the same initial physical scalar sections. Their normalized trace polynomials are
\[
 X(1+X^2)^{D-1},\qquad -2X(1+X^2)^{D-2}.
\]
They have opposite signs at every common nonzero coefficient. Thus **every** positive diagonal metric on the named coefficient axes has a strictly negative cross on this pair. In particular with the same chart factor \(g_{j,B}\) per rational coefficient, their cross is \(-2g_{j,B}\binom{2D-3}{D-2}\), whereas the original cross was zero. Infinity reversal, with its zero padding, does not remove this mismatch. The obstruction holds at the same time as exact marked reconstruction at \(7\).

A fully transported non-diagonal metric on the coefficient lattice can of course recover the old real pairing by definition. What remains unproved is the next actual operation: transport that metric, with the original cap maps, through the source pole/infinity cuts and the Harder–Narasimhan fibre, and bound the height and approximation error for the same left rung. The source graded identity alone does not give that transport. This is a fixed-stage obstruction to the ordinary diagonal coefficient metric, not to the existing source height proof or all possible non-Gaussian comparisons.

## Same-actor source fibre, with its formerly padded slot accounted for

The source [allocates \(2D+1\) old slots per polynomial block](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Integers.lean#L182-L189), and its low-order profile has [vanished at slot \(D\)](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Integers.lean#L209-L218). To replay the source fibre on an actual block without pretending that the padded coefficient was uniform, take the existing limb \(c=\Re V_D\) and use
\[
  W=A(V)+c(X^2+1)^D .
\]
This leaves the first \(D\) jets at \(i\) unchanged, including their graded original identity. Its highest coefficient is exactly \(c\); subtracting \(c(X^2+1)^D\) recovers \(A(V)\). Thus the enlarged coefficient map is invertible at all odd caps, and the same dyadic counterexamples persist with \(c\) fixed. No additional sample or fresh old copy was introduced. The two-pole recovery described above still applies to \(A(V)\) after \(c\) is read; the fibre argument uses the entire source pole list, not just those two poles.

In the actual growing regime, the old coefficient tape is jointly uniform modulo \(13^{n_i}\) from its prepared roster. Consequently the entire rational coefficient vector of \(W\) has that law: it uses the \(2D\) literal limbs and the one extra **existing** limb via the odd-unimodular enlarged map. The original weights \(w\) are supported in the first \(n_i\) digits of \((s,10s]\) for the rung scale \(s\). A sufficiently scaled complete period on \((s,13s]\) bounds both source profiles \(a_\ell=(2\varpi/m_{\rm poles})((2D-\ell)w+\Gamma)\) and \(C_\ell=\ell\varpi w\) of the [actual Jets step](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean#L281-L306). The same coefficient full norm transports by every Taylor chart. Hence [the source interpolation identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Interpolation.lean#L156-L195) applies to these actual data, and the **source** fibre at \(i\) is exactly \(\zeta_{C+m_{\rm poles}a}(\operatorname{Taylor}_i W)\), before the separate source cut and price steps. This does not posit independent laws across the pole and infinity charts. The infinity datum in that identity uses the coefficients with increasing-order weights; reversal is the equivalent place chart, not a second independent input.

With the filled limb fixed, the two real test directions above are unchanged. More quantitatively their ordinary equal-axis coefficient Gram, in the order \(i e_{D-2},e_{D-1}\), is \(g_{j,B}\binom{2D-2}{D-1}\) times
\[
 \begin{pmatrix}1+\delta&-1\\-1&1\end{pmatrix},
 \qquad \delta=\frac1{2D-3}.
\]
Thus two old equal-length directions given by their sum and difference have output squared-length ratio \(8D-11\). The raw differences can be realized while keeping the protected cap, by multiplying by \(B\) and varying the existing preparation limbs within their boxes. This is a cofinal distortion for the literal diagonal coefficient metric. The displayed source fibre equality coexists with it, and does not transport the inherited pairing or the subsequent source height estimate.

## The complete pole list is not a disjoint integral model

The two-pole recovery above should not be read as a product of all source pole caps. At either \(p=7\) or \(13\), the actual pole list contains \((\infty,-1,-2,-1-p)\). One ordering has cross ratio \(p\). If all marked sections had distinct reductions in a common smooth integral projective-line frame, their primitive homogeneous pairwise minors would all be units, and every such cross ratio and its complement would be units. The positive valuation of \(p\) rules this out independently of the choice of common projective coordinates. In the literal frame, two such Taylor rows agree at depth one, but they can differ at depth two: the actual occupied coefficient cap \(W\equiv X\bmod p^2\) gives values \(-1\) and \(-1-p\). This only rules out a disjoint single-frame specialization. It does not rule out a marked refinement of the special fibre or reconstruction from the necessarily correlated complete pole data. The [source good-reduction lemma](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Adelic/GoodReduction.lean#L63-L80) assumes injective reduced poles; its [generic reduction argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/GenericReduction.lean#L145-L199) is not a fixed-labelled-cap substitute at these places.

## A least-real price for the next two infinity readings

In the ordinary equal-axis coefficient metric on chart \(j\), now fix the **exact** highest \(c=W_{2D}\) and value \(\zeta=W(i)\). Write \(v=(\Im\zeta,\Re\zeta-(-1)^Dc)\), \(\varepsilon=(-1)^{D-1}\), and let \(w=(W_{2D-1},W_{2D-2})\) be the next two infinity readings. Splitting the coefficient vector by parity reduces to two signed sum constraints. After prescribing \(w\), each group has \(D-1\) entries left, and Cauchy–Schwarz is sharp with equal signed entries. Thus the exact minimum over **real** coefficient vectors is
\[
 g_{j,B}\!\left[c^2+|w|^2+
          \frac{|v-\varepsilon w|^2}{D-1}\right]
 =g_{j,B}\!\left[c^2+\frac{|v|^2}{D}+
          \frac{D}{D-1}|w-w_*|^2\right],
 \qquad w_*=\frac{\varepsilon v}{D}.
\]
An integral trace completion can only cost more. If the two infinity readings must retain a residue class modulo \(P=7^h\), use the squared distance from \(w_*\) to the indicated coset in this lower bound. On the literal filled block the two reads are
\[
 \bigl(\Re V_{D-1},\ \Re V_{D-2}-\Im V_{D-1}+Dc\bigr).
\]
With the old protected mod-\(7\) labels fixed and the independent final preparation boxes supplying the modulus \(7^{h-1}\), these two coordinates are separately uniform in their forced mod-\(7\) classes at depth \(h\), also with \(V_0,c\) fixed. Averaging over those occupied depth-\(h\) caps, the nearest representatives in either coordinate have variance \((P^2-49)/12\) around their own center. Distance from that center to \(w_*\) can only add to the price. Consequently the conditional mean excess for retaining those caps is at least
\[
  \frac{g_{j,B}D}{6(D-1)}(7^{2h}-49).
\]
It is positive for \(h\ge2\), and its guaranteed variance term vanishes at \(h=1\). This is an ordinary coefficient least-energy lower bound, not a sharp integral completion, a result after conditioning on the whole preparation tape, or a charged source-height inequality.

