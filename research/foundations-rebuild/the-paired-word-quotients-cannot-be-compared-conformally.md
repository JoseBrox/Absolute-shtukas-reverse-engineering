# The paired word quotients cannot be compared conformally

**LAW40.** The positive metric recovered by finite word equality suggests a simple canonical comparison law: after quotienting out the literal common domain, the remaining comparison should preserve word angles and lengths up to one scalar. On the primary marked 456-core this law is impossible, even for real determinant-one comparisons. The original prescribed \(W\) row alone forces a squared expansion of at least \(35/2\) in the quotient, whereas conformality with determinant one would require a squared scale \(10^{-1/15}<1\). This is an obstruction to that specific law, not to all metric selection.

## 1. Literal signed metrics and the common quotient

Use the original primary signed word stock of [891287a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/891287a6027f34050f16f63efcb323681b961c0a) and the independently decoded matrices in [UW32](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a76bca00bf1fc7513f5e8ee7e490006047140d8/research/foundations-rebuild/rebuild-joint-uw32.js). The positive word metric is the one read by the parallel finite equality contraction: orthogonal physical blocks, unit scalar tags, and in each five-word graph the augmentation lattice and its true opposite quotient, with the restricted and least-representative Euclidean metrics. The literal word endpoints and marked domains are the supplied primary stock; no canonical identification of them from normalized AP scalar volumes is being asserted.

Write \(P=P_3\) and \(X=X_2\), with rank 456 each, and \(D=P\cap X\), of rank 276. Quotient metrics on \(\bar P=P/D\) and \(\bar X=X/D\) are the least-representative Euclidean metrics. The proposed law is that the induced map \(\bar F:\bar P_{\mathbf R}\to\bar X_{\mathbf R}\) is conformal, with a single squared scale \(c>0\).

Here \(F=Q|_P\) is assumed an integral unit, or a real map with determinant of absolute value one in the given integral endpoint bases. The actual retraction \(Q\) onto \(X\) fixes \(X\) and therefore \(F|_D=1\). Mere preservation of \(D\) would not suffice. The original signed mate data, carries and receiver may be kept throughout; the argument only needs this common-domain identity, the determinant and one prescribed \(W\) row.

Both \(P,X\) are primitive marked sublattices, and \(D\) is primitive in both. For example, an element \(x\in P\) with \(kx\in D\) lies in \(X\) by primitivity of \(X\), hence in \(D\); likewise with the roles exchanged. On each signed graph block a mark is zero, the entire primitive lattice, a primitive edge line or the kernel of that edge evaluation; scalar marks are zero or an actual unit axis. The replay verifies all common basis extensions componentwise, by 960 integral pivot tests. In \(D\)-adapted integral bases the matrix of \(F\) is block triangular with identity on \(D\), so \(|\det\bar F|=1\). For each endpoint, Schur complementation in a \(D\)-adapted **integral** basis gives
\[
  \det G_{\bar P}=\frac{\det G_P}{\det G_D},
  \qquad
  \det G_{\bar X}=\frac{\det G_X}{\det G_D}.
\]
The two occurrences of \(G_D\) are the same metric on the same integral vectors, not just the same rank.

## 2. Word Gram determinants

On the five vertices the positive augmentation Gram in its rooted basis is \(I+\mathbf1\mathbf1^t\) of determinant 5; the opposite quotient Gram is its dual \(I-\tfrac15\mathbf1\mathbf1^t\) of determinant \(1/5\). An edge \(e_v-e_u\) has squared length two. Its annihilator in the negative quotient has Gram determinant \(2/5\): the defining primitive functional has squared dual norm two, and the Gram determinant of its kernel is the full determinant times this squared dual norm. This follows by adding a lift of functional value one to an integral basis of the kernel and taking the resulting Gram Schur complement. Thus a true paired edge and perpendicular contribute \(4/5\). A full positive block contributes 5 with no negative directions; a zero positive block and full negative mate contribute \(1/5\).

On the **positive** half of the 144 actual signed graph blocks the mark counts are:

| Mark | Edge | Full | Zero |
|---|---:|---:|---:|
| \(P_3\) | 54 | 6 | 12 |
| \(X_2\) | 48 | 0 | 24 |

Unit scalar blocks contribute no determinant factors. Consequently
\[
 \det G_P=2^{108}/5^{60},\qquad \det G_X=2^{96}/5^{72}.
\]
The check also computes \(\det G_D=2^{78}3^{12}/5^{66}\), so
\[
 \det G_{\bar P}=2^{30}5^6/3^{12},\qquad
 \det G_{\bar X}=2^{18}/(3^{12}5^6),\qquad
 \frac{\det G_{\bar X}}{\det G_{\bar P}}=10^{-12}.
\]
Since \(\bar F\) is a unit between the rank-180 quotient lattices, conformality would imply \(c^{180}=10^{-12}\), i.e. \(c=10^{-1/15}\). In rational coordinates a rational conformal map would have rational squared scale, by evaluating its norm on a nonzero rational vector; hence it is already excluded over \(\mathbf Q\). The named \(W\) condition gives the stronger real obstruction below.

## 3. The actual prescribed row survives orthogonal quotienting

Use the frozen target of the named \(W\) source \(x=e_{26}^{[0]}\) from the old max-nine named-row extractor, not a repaired second-head graph. Its tag belongs to \(P\) and \(W\) but not \(X\). Its quotient norm squared is exactly one, since this unit scalar axis is orthogonal to \(D\). The prescribed target coefficient \(-1\) at \(e_{21}^{[0]}\) survives in the quotient: that unit scalar lies in \(X\) but not \(P\), hence is orthogonal to \(D\).

Using the whole prescribed target gives more. The nonzero contributions to its squared quotient norm in raw slots \(0,4,6,8,9,11,13\) are
\[
       1,\quad 1,\quad 2,\quad 4,\quad 1,\quad 2,\quad 13/2 .
\]
They sum to \(35/2\). The replay independently obtains the same contributions in two ways. The first takes a Schur complement in the actual common-domain Gram in each physical block. The second uses only shared-word equations: a negative graph common cut imposes equality across the edge forest from the two positive marks. Averaging over each connected component gives the orthogonal projection (the word mean is already zero). Positive graph cuts have the direct edge projection or zero/full projection, and scalar cuts are removed by their literal membership. The forest test also independently replays the common determinant: the six positive edge blocks each contribute two, and the 66 nonzero negative forest blocks have edge discriminants 3 on 12 blocks, 4 on 18 blocks, and 2 on 36 blocks, each divided by five.

Therefore
\[
       \|\bar F(\bar x)\|^2=35/2>10^{-1/15}\|\bar x\|^2.
\]
No real determinant-one conformal quotient comparison satisfies the fixed row. This is invariant under separate uniform rescalings of the endpoint metrics: they multiply the forced ratio and the proposed squared conformal scale by the same factor.

In fact let \(s_1\ge\cdots\ge s_{180}>0\) be the quotient singular values of any lawful comparison. The determinant calculation gives \(\prod_i s_i^2=10^{-12}\), and the fixed row gives \(s_1^2\ge 35/2\). Hence
\[
 \kappa(\bar F)=s_1/s_{180}\ \ge\
       (35/2)^{90/179}\,10^{6/179}>4.55 .
\]
This is a universal lower bound on this fixed primary quotient, not an optimal-condition-number claim and not a statement picking any held signed coefficient. It rules out a natural metric-matching law even after removing all common-domain lift choices, with no change to the named receiver, no held target, and no use of the repaired native second head.

## Replay

Run the supplied checker with the pinned UW32 script and its five original exact inputs. The checker only calls the old frozen target extractor and the static marked stock, and verifies the all-component Gram determinants, both primitive common-domain inclusions and the \(W\) quotient norm.

```sh
node primary-finite-metric-selection-law40.js \
  rebuild-joint-uw32.js \
  sixteen-letter-compatible-outgoing-comparison.js \
  sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js \
  sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js \
  sixteen-letter-eight-donor-small-integral-isomorphism.json \
  sixteen-letter-fixed-W-scalar-obstruction.js
```
