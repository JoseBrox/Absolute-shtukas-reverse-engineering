# The original positive magnitudes do not align under the zero-cut graphs

**AP-007.25p.** The three original complementary cuts of AP-007.20d agree at zero with the two coordinate axes and the diagonal. Their positive magnitudes cannot all be transported along those same graphs. In the signed reconstruction with synchronous-copy normalization, two elementary positive levels \(s<t<\sqrt3\,s\) already give a quantitative obstruction. The proof uses a true linear sum of two marked copies, not a replacement by sign scores or by conditional quantile flags.

## 1. Statement and normalization

On the original four-letter block take the three bits \(x_1=x,x_2=y,x_3=x+y\) over \(\mathbb F_2\). For each \(i\), let \(U_i(v)\) be the original cut at level \(v\) of the physical path with weights \((1,-1)\) in \((x_i,x_j)\), for either \(j\ne i\). The path and thus all its cuts are independent of this choice, by [AP-007.20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). In each pair's own frame the two scores are opposite centered Gaussians of variance \(\sigma^2=2\log 2\). The same block can be included in the original sixteen-letter stock by adding the two unused bits with weight zero.

Write \(\nu=r\) for generic rank, or \(\nu=w_{p,h}/h\) at one fixed prime \(p\) and depth \(h\ge1\). These are separate calculations; no equality of raw finite lengths with generic ranks is being assumed. The ambient one-row dimension in either calculation is \(1\).

The three cuts \(U_i(0)\) are pairwise complementary. In particular the graph obtained by requiring \(u_i+u_j\in U_k(0)\) for the other label \(k\) defines an isomorphism \(U_i(0)\to U_j(0)\), generically and at every depth. Its sign convention does not affect a subobject. For \(v>0\), its rank or normalized length defect on \(U_i(v)\) with target \(U_j(v)\) is
\[
 \delta_{\nu,ij}(v)
 =\nu(U_i(v))-\nu\big(U_i(v)\cap(U_k(0)+U_j(v))\big).
 \tag{1}
\]
The meet and sum at finite depth here are the actual subobject operations at that depth. The six label orders give the same number: the actual permutations of the four letters induced by \(\mathrm{GL}_2(\mathbb F_2)\) permute the three forms and their entire paths, and preserve the weights of the full equation tests. Denote the common number by \(\delta_\nu(v)\).

For every \(0<s<t<\sqrt3\,s\),
\[
 \boxed{\quad
   \max\{\delta_\nu(s),\delta_\nu(t)\}
   \ \ge\ \frac{[\Phi(t/\sigma)-\Phi(s/\sigma)]^2}{69}.
 \quad}                                                               \tag{2}
\]
Here \(\Phi\) is the standard normal distribution function. In particular the zero set on positive levels has multiplicative spacing at least \(\sqrt3\). Except at a discrete, at most countable set of positive levels, none of the three zero-cut graphs transports the two corresponding magnitude cuts exactly. In §5 we also give a single-level lower bound for every \(s\ge4\sigma\).

### The synchronous-copy identity used in the proof

Work in the signed reconstruction **with** [AP-006.3 §1, Test 2](../intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input). It preserves the whole table, not merely the one- or two-score marginals: duplicating a physical block synchronously in every mark and dividing its weights by the square root of the copy number preserves the weights of the same linear equations, memberships and witness projections. The signed proof is [AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison), where the harmonic arrangement and its common table subsequence are used. [AP-007.11d §6](two-sided-prime-volumes-and-the-ordered-estimate.md#6-ordered-additions-primitive-products-and-the-boundary-of-the-result) allows this normalization for the rebuilt route. We do not assert that every unnormalized word ultrafilter already has it.

For the proof use two actual disjoint marked copies with weights
\[
                       \lambda=\sqrt3/2,\qquad \mu=1/2.
\]
Their signed sums are elementary scores in the product of the original frames. Repeating the first block three times divides its weight by \(\sqrt3\), giving four equal copies, each of weight \(1/2\). Repeating the original single block four times gives the very same list. Test 2 in these two directions identifies all the corresponding tests of (1). In particular the defect computed on the true synchronization \(\lambda X_i^{(1)}+\mu X_i^{(2)}\) equals the original defect at the same level. This argument transports the graph formula with its literal addition and projections. The auxiliary radial bands below are constructed on these **same two actual blocks**; they need not themselves be images of individual one-block tests under synchronous copying.

## 2. Compare the three radial bands without assuming alignment

Use the original zero-cut graph to write the one-block chart as \(A^2\), with the three labelled directions \(\ell_1=e_1,\ell_2=e_2,\ell_3=e_1+e_2\). Put \(U_i(v)=\ell_i A_i(v)\) in that chart. Each \(A_i(v)\) has normalized size \(q(v)=1-\Phi(v/\sigma)\), at the generic point and at every fixed depth. The chart and its inverse are given by the actual complementary projections. At finite depth they are isomorphisms by the exact pairwise complements, and they take primitive towers to primitive towers. For example, the transported tower of \(A_1(v)\) is compatible by the graph formula; its length is \(h q(v)\) at each depth, which gives the primitive lift of its transported generic object by [AP-006.2 §§3–4](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels).

Put \(\epsilon=\max\{\delta_\nu(s),\delta_\nu(t)\}\), and use the normalized distance \(d(X,Y)=\nu(X+Y)-\nu(X\cap Y)\). Formula (1) gives \(d(A_i(v),A_j(v))\le2\epsilon\) at each of the two indicated levels. Define the actual pair-radial cuts and a comparison cut by
\[
 R_{1j}(v)=U_1(v)+U_j(v)\quad(j=2,3),\qquad R_*(v)=A_1(v)^2 .
\]
In each \(1,j\) chart \(R_{1j}(v)\) is precisely the event \(|X_1|\ge v\) in its own opposite pair, including at the finite levels. Also \(R_*(v)=\ell_1A_1(v)+\ell_j A_1(v)\), so
\[
                       d(R_{1j}(v),R_*(v))\le2\epsilon.                 \tag{3}
\]
All these radial cuts are primitive: the actual ones split over their common frame, and the comparison one is the two copies of the transported primitive tower. For \(R=R_{12},R_{13},R_*\) define
\[
 T_R=R(s)\boxtimes R(s),\qquad
 P_R=R(t)\boxtimes R(s)+R(s)\boxtimes R(t).
\]
The two symbols in every product denote the separate marked copies. Use the subscripts \(12,13,*\) on \(T,P\) accordingly. By (3),
\[
 \begin{split}
 d(T_{1j},T_*)&\le4\epsilon,\qquad d(P_{1j},P_*)\le8\epsilon,\\
 d(T_{13},T_{12})&\le8\epsilon,\qquad d(P_{13},P_{12})\le16\epsilon .
 \end{split}                                                          \tag{4}
\]
Here sums and intersections are contractions in each argument of the modular distance. A product with one fixed primitive factor multiplies distances by its normalized rank, at most \(1\). At depth \(h\) this uses both the length and the intersection assertions in [AP-007.5c (1)–(2)](primitive-products-at-every-depth.md#1-statement), so it applies even if the **intersection of the two varying factors** is not a primitive reduction.

The comparison band \(T_*/P_*\) has normalized size
\[
 \gamma=4\,[q(s)-q(t)]^2.
 \tag{5}
\]
In fact it has four coefficient slots, all with the same two-fold product of the \(A_1\) band. This follows by distributing the actual graph basis over both factors. In one slot the size is the product of the two sizes of \(A_1(s)/A_1(t)\); the subtractions in that quotient can equivalently be made by modularity from the four nested primitive products. This gives (5) for both forms of \(\nu\).

## 3. Exact cuts on each actual pair band

In the two-copy system let \(Z_i\) be the actual elementary sum cut at zero and \(H_i\) that at \(s\). In the \(1,j\) pair band, both radii lie in \([s,t)\). The sign of the sum is its first sign, since \(\lambda s>\mu t\). The sum reaches \(s\) precisely on the \(++\) sector: its \(+-\) value is at most \(\lambda t-\mu s<s\), and its \(++\) value is at least \((\lambda+\mu)s>s\). These inequalities are strict for \(t<\sqrt3\,s\). The original signed scores have no mass at the boundaries.

Consequently, for label \(i\) in this pair,
\[
 \begin{split}
 (Z_i\cap T_{1j})+P_{1j}
        &=U_i(s)\boxtimes R_{1j}(s)+P_{1j},\\
 (H_i\cap T_{1j})+P_{1j}
        &=U_i(s)\boxtimes U_i(s)+P_{1j}.
 \end{split}                                                          \tag{6}
\]
Both identities are identities of subobjects in the same actual pair frame, generically and modulo \(p^h\). One may first split that frame into the finite sign and radius cells; on a cell of the band the displayed inequalities decide the cut, and the excluded upper-radius cells lie in \(P_{1j}\). This uses only the one-frame rule of AP-006.3 on the two disjoint copies of a pair, not a joint law of three incompatible frames. The same rule on the **full** \(T_{12}\) shows that its decomposition into the two zero-cut projections \(Z_1,Z_2\) is exact. Each projected size is \(\nu(T_{12})/2\), by sign reversal on both coordinates. Similarly \(\nu(Z_3\cap T_{13})=\nu(T_{13})/2\); the latter equals \(\nu(T_{12})/2\).

Measure the desired degree of transport on the actual pair-\(12\) band using
\[
 B_1=(H_1\cap T_{12})+P_{12},\quad
 B_2=(H_2\cap T_{12})+P_{12},\quad
 B_3=(Z_3\cap T_{12})+P_{12}.
\]
In particular the third lift here uses the **zero** cut, as in the actual graph relation (1), not the third positive cut. Use hats for the following reference lifts on \(T_*/P_*\):
\[
 \begin{aligned}
 \widehat B_i&=\ell_i A_1(s)\boxtimes\ell_i A_1(s)+P_*
                                    &&(i=1,2),\\
 \widehat B_3&=\ell_3 A_1(s)\boxtimes R_*(s)+P_* .
 \end{aligned}
\]
By (6) on \(12\), replacing its literal original factors by the corresponding comparison factors costs at most \(4\epsilon\) and moving the boundary costs at most \(8\epsilon\). This gives \(d(B_i,\widehat B_i)\le12\epsilon\) for \(i=1,2\). For the third label first replace \(T_{12},P_{12}\) by \(T_{13},P_{13}\) in its intersection and lift. By (4) this costs at most \(8\epsilon+16\epsilon\). Now apply (6) on \(13\) and compare the factors and boundary to those in \(\widehat B_3\), at cost at most \(4\epsilon+8\epsilon\). Thus
\[
             d(B_1,\widehat B_1),d(B_2,\widehat B_2)\le12\epsilon,
                     \qquad d(B_3,\widehat B_3)\le36\epsilon .          \tag{7}
\]

For three subobjects set \(D(X,Y,W)=\nu(X)-\nu(X\cap(Y+W))\). It is \(1\)-Lipschitz in each argument: for an inclusion the change in either direction is at most its added dimension, by modularity, and the general case passes through the intersection. In the comparison quotient the three arguments \(\widehat B_1,\widehat B_3,\widehat B_2\) in that order have coefficient positions
\[
 e_1\otimes e_1,\qquad (e_1+e_2)\otimes\mathbb Z^2,\qquad e_2\otimes e_2 .
\]
The first meets the sum of the others in zero. Indeed the diagonal forces equal coefficients in the first physical coordinate pair, and cancellation by the last argument would require a vector on the second-factor \(e_1\) axis to lie on the distinct \(e_2\) axis. These are unit-coordinate equations, so this also proves the same statement over every finite ring. Taking account of the common predecessor \(P_*\) gives \(D(\widehat B_1,\widehat B_3,\widehat B_2)=\gamma/4\). By (7),
\[
                     D(B_1,B_3,B_2)\ge\gamma/4-60\epsilon.             \tag{8}
\]

## 4. Localizing the actual two-copy graph

Use the genuine global \(Z_1\oplus Z_2\) splitting and the third global zero graph \(Z_3\); this graph exists by the exact pairwise complement rule for the elementary synchronized labels. Let \(K\) be the image of \(Z_3\cap T_{12}\) in its first zero coordinate. The exact splitting of \(T_{12}\) under the two projections shows \(K\subseteq Z_1\cap T_{12}\), and this projection is injective on the third graph. Therefore
\[
 \begin{aligned}
 \nu(Z_1\cap T_{12})-\nu(K)
     &=\nu(Z_3\cap T_{13})-\nu(Z_3\cap T_{12})\\
     &\le d(T_{13},T_{12})\le8\epsilon .
 \end{aligned}                                                        \tag{9}
\]
In particular it is not assumed that the global third projection preserves the radial band everywhere.

Take an element of \(H_1\cap T_{12}\) that lies in \(K\) and in the successful domain \(Z_3+H_2\) of the global positive graph comparison. Its **unique actual** completion \(x_3=x_1+x_2\) has \(x_3\in Z_3\cap T_{12}\) by \(K\), and hence \(x_2\in H_2\cap T_{12}\). Passing to the band, this gives a relation in \(B_3+B_2\). Restricting to \(K\) loses at most \(8\epsilon\) by (9). Restricting to the successful global comparisons loses at most \(\delta_\nu(s)\le\epsilon\) by the full synchronous-copy identity for (1). Passing to the grade cannot increase this codimension: adjoining the same \(P_{12}\) to nested subobjects can only shrink their dimension difference. Thus
\[
                     D(B_1,B_3,B_2)\le9\epsilon.                      \tag{10}
\]
Combine (8) and (10) to obtain \(\epsilon\ge\gamma/276\), which is (2). The proof at depth \(h\) used graph isomorphisms and lengths directly in that finite sort. It does not derive (10) there from generic rank or from commuting a nonprimitive intersection with reduction.

## 5. A single level at large positive magnitudes

Take \(t=17s/10\), still \(t<\sqrt3\,s\). Put \(u=s/\sigma\). For \(u\ge4\), the ordinary Gaussian Mills inequalities give
\[
 \frac{q(t)}{q(s)^2}
 \le \frac{\sqrt{2\pi}(u^2+1)^2}{(17/10)u^3}
             \exp(-0.445u^2)< \frac1{100}.
\]
Indeed \(Q(u)=1-\Phi(u)\) is between \(\phi(u)u/(u^2+1)\) and \(\phi(u)/u\), by one integration by parts. The log derivative of the displayed upper bound is at most \(1/u-0.89u<0\) on this range. At \(u=4\) its prefactor is less than \(7\) and the exponential is less than \(1/900\); here \(e^7>900\) follows already from \(e^2>7\) and \(e>2.7\). As \(q(s)\le1/2\), this gives \(q(t)<0.005q(s)\) and hence
\(q(t)<[q(s)-q(t)]^2/69\). The trivial bound \(\delta_\nu(t)\le q(t)\) cannot attain (2). We conclude, for every \(s\ge4\sigma\), that
\[
              \delta_\nu(s)\ \ge\
              \frac{[q(s)-q(17s/10)]^2}{69}>0.                         \tag{11}
\]
This is a fixed-level lower bound at every prime and depth, with the same normalized constant, as well as a generic rank lower bound.

## 6. Exact controls and scope

As separate controls, two finite radial values on each copied slot can be placed on the three native integral lines. Use two residual coordinate axes, and allow their high positions to be swapped independently in the three arms. For each low branch choose a coordinate complement if the other two high axes coincide, and their sum if they differ; this makes all three pairwise opposite filtrations integrally on the finite test. Successive intersections at depth \(h\) can be computed without saturation by taking the preimage lattices containing \(p^h\mathbb Z^D\), using Hermite form for joins and the dual-of-a-sum formula for meets. For the bands with both, one, or neither endpoint cut removing a radial value, the original finite lifts (6), the leakage inequality (10) with its exact whole-graph defect and leakage term, and the nominal quarter calculation were checked exactly. This gave 1,200 finite lift and leakage checks at \((p,h)=(2,1),(2,3),(3,2),(7,1)\), including 12 checks of the exact nominal quarter. These finite controls check the proof algebra; the synchronous-copy identity and Gaussian band masses come from the original rebuilt signed system, not from these controls.

The conclusion rules out a common radial disintegration that identifies the elementary positive cuts by the original zero-cut graphs. In particular, transferring the collective Boolean determinant comparison by assuming those graph identifications preserve the original magnitudes cannot work. It does not rule out a different comparison for true linear sums, or the separately constructed Gaussian flags obtained by changing the magnitude assignment. No finite carrier is identified with a different word length beyond the normalized equality of the stated marked tests.

