# Gluing overlapping marked receivers on the repaired OR3/K carrier

Use the fixed native entry-11 OR3/K return of [the four-copy repair and dyadic reader calibration](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md). The note is blob 32c9ca52e242797a9fba00cfbda7fa2f2bc97f8d and its signed native checker is blob 984bad3db25c0fa9158bcd861f72a9f73ff74a09. The stable return is the exact form \(H_{\rm fix}\) there, on \(3\cdot25\) OR1, \(6\cdot16\) OR3, and \(5\cdot2\) K coordinates, in that physical order. It retains the real opposite sign \(-N^{\mathsf T}\) on the installed direct blocks. The separately named primary 891287a signed comparison is not used as a substitute for this carrier.

Let \(R_h=\mathbf Z/p^h\mathbf Z\). Let \(F_h\) be the actual primitive return image, free of rank 16. Use the two original probe functionals from the native local OR3 template at each of the six receivers in every copy. Now declare that two or more copies share the **same raw positive 64-coordinate reader** at each receiver in \(I\subseteq\{0,\dots,5\}\). The other raw variables remain separately tagged. This is a different test from just comparing the two old dyadic readouts at a common receiver.

## 1. The actual integral port labels

Write \(f_j=r_j f_3\) for the old signed input read at receiver \(j\), with \(f_3=e_{28}-e_{12}-e_{20}\) in the original zero-based coordinates. At receiver \(0\) give two extra labels \(a=r_0A_{83}/2,\ b=r_0A_{91}/2\) on the **integral stable free lattice**, with \(A_{83},A_{91}\) the actual installed block rows. The relevant exact identities on the integral stable OR3 readers are
\[
  \phi=0,\qquad A_{95}=-2f_3,\qquad B=2f_3,\qquad
  A_{83}=2a,\qquad A_{91}=2b .
\]
In the published stable ordering the rows \(D_4-D_2,\ D_2-D_6,\ -D_2\) give respectively \((f_3,a,b)=(1,0,0),(0,1,0),(0,0,1)\). These display a unit marked triple. No modification of a raw block or its sign is made.

For clarity, the local equation matrices here are the transpose of the actual positive second-head matrix, followed by the positive third-mark annihilators and the unsaturated opposite closure \(C\) of the native code. Their nonzero Smith profiles are \(1^{39}\) on OR1, \(1^{46},2,2\) on OR3, and \(1^{94}\) on K. Thus the finite reader is the product of its specified integral stable lattice with exactly the two top-bit testers in each OR3 channel at \(p=2\). The pinned testers are paired by \(-I_2\) with the two old probes, and annihilate all actual return ports, including \(A_{83},A_{91},A_{95},B\). The integral stable readers annihilate both probes. Extend \(a,b\) to the finite reader by zero on the two tester directions. This is a marked reading on the given lattice, **not division by a nonunit in \(R_h\)**. In particular at two, the original installed port is still \(2a\) or \(2b\), not the half-port. This reading and \(f_j\) reduce in the usual way with depth; the separate top bits are erased by strict direct reduction.

Use the free marked value group
\[
 W=\mathbf Z\{e_{f_0},e_a,e_b,e_{f_1},\dots,e_{f_5}\}.
\]
For \(I\), keep the \(f_j\) axes with \(j\in I\), keeping both \(a,b\) axes only if \(0\in I\); call the resulting coordinate projection \(\pi_I:W\to W_I\). The map to \(W_I\) is onto by the fixed integral witnesses above. A stable reader supported in \(I\) that has zero marked values in \(W_I\) is radical for the actual return: the old arrows use \(f_3,\phi\), and the only added K crosses use the real rows just listed. This assertion is only about a reader **supported in the overlap**, not about the OR1 and K readers.

## 2. A single presentation of all overlap tags

Let \(y=(2,9,-37,17,-7,83)\), in the physical receiver order. The projection of the native integer return kernel to \(W\) is **exactly**
\[
 {\cal L}
   =\left\langle e_b,\quad 7\left(e_a+2\sum_{j=0}^5y_j e_{f_j}\right)\right\rangle.
 \tag{1}
\]
The two vectors are, in the displayed order of \(W\),
\[
 (0,0,1,0,0,0,0,0),\qquad (28,7,0,126,-518,238,-98,1162).
\]
Here (1) is a subgroup of **value vectors of kernel witnesses**, not an equation imposed on a raw reader.

One way to check (1) without enumerating any prime-power module is to take a unimodular column reduction of the pinned integer \(H_{\rm fix}\) to Smith form. It has nonzero profile \(1^{16}\). The last 165 columns of the accumulated column change are an integer kernel basis; left and right kernels agree with the true sign since the form is alternating. Evaluate their literal labels. Each vector satisfies \(a\in7\mathbf Z\) and \(f_j=2y_j a\) for all six \(j\). The two-column matrix of the residual coefficients \((a/7,b)\) has Smith factors \(1,1\), so its image is the full \(\mathbf Z^2\). This proves both containment and attainment in (1). The calculation uses the rows of the actual repair, not another form with the same Smith factors. The replay also checks the 64 direct row-deletion Smith profiles against this presentation. These profiles corroborate it; the signed labelled evaluations and attainment above are what prove (1).

The canonical common return tag for a return \(z\in F_h\) is
\[
 \Theta_{I,h}(z)=[\pi_I(\text{marked values of }r)]
   \in Q_{I,h}:=(W_I\otimes R_h)/\pi_I({\cal L})R_h,
 \qquad \operatorname{return}(r)=z.                              \tag{2}
\]
It is well defined and onto. Indeed the integer return has unit factors, so reduction of the integer kernel gives the finite kernel on the free part at **every** prime and depth, with the old top-bit radicals adjoined at two. The latter vanish on \(W_I\). Equation (1) therefore remains exact as a relation on finite kernel witnesses. Equivalently \(Q_{I,h}\) is \(F_h\) modulo the image of readers having zero raw receiver in \(I\).

Forgetting receiver labels \(J\subset I\) is the literal coordinate projection and carries (1) for \(I\) onto (1) for \(J\). The presentation commutes with reduction of the free return data across depths. It does not identify a directly reduced dyadic tester with a fresh shallow tester.

In particular the integer tag presentations, reduced modulo \(p^h\), are
\[
 Q_I \simeq
 \begin{cases}
 0&I=\varnothing,\\
 \mathbf Z^{|I|}\oplus\mathbf Z/7&0\in I,\\
 \mathbf Z^{|I|-1}\oplus
       \mathbf Z/\bigl(14\gcd_{j\in I}|y_j|\bigr)&0\notin I,\ I\ne\varnothing.
 \end{cases}                                                     \tag{3}
\]
The isomorphisms in (3) are numerical descriptions; (1)–(2) are the labels and transition maps.

## 3. Exact fiber product and a marginal obstruction

For each copy impose the native reader equations and prescribe a return and all twelve old probe values, with no extra conditions on raw witnesses. There exist raw witnesses agreeing on **every raw coordinate at each shared receiver in \(I\)** if and only if

1. their tags in \(Q_{I,h}\) agree, and
2. their two old probe values at each shared receiver agree.

Necessity follows by applying the labels and probes to the literal common receiver. For sufficiency, start with any witnesses of the stated returns and probes. The difference of their shared \(W_I\) values is the projection of a return-kernel witness by (1)–(2), so adjust one witness by the corresponding free kernel element. This changes no probes. The remaining difference on the shared raw receivers has all marked values zero. It also has zero tester contribution, by equality of the probes and the native pairing \(-I_2\). Its extension by zero off the shared receivers is a stable reader supported there and radical, by the port identities in §1. Subtract it to obtain literal equality. The same proof meets any finite number of copies by adjusting each to the first, with no change to off-overlap observations.

Consequently the correct product is over the pair consisting of the return tag and the shared probe slots, not a Cartesian product and not merely the old diagonal on probe pairs. If \(t_p=2\) for \(p=2\) and \(t_p=1\) otherwise, the number of ordered pairs of observed outputs that can share \(I\) is
\[
         \frac{p^{32h}\, t_p^{24-2|I|}}{|Q_{I,h}|}.
\]
All old probes remain independently attainable with each fixed return before imposing the overlap, by the literal native radical witnesses. With both returns fixed to zero and with only the probes at one receiver observed, this recovers the known 4 versus 16 test at 2; the other independent probe slots are not counted in that test. The new tag also tests nonzero returns and partial overlaps.

The joint tag cannot in general be replaced by all its one-receiver marginals. Take \(I=\{1,4\}\). At \(p=5\), the separate tags have orders prime to 5 (\(126,98\)), so impose no condition at any depth. The joint tag has a free coordinate. Take the return of the reader \(D_4\) on receiver 1 alone, whose raw support is
\[
             -e_{19}+e_{26}+e_{28}+e_{29}-e_{35}
                       +e_{42}+e_{46}+e_{47},
\]
and compare it with zero return. Its joint label is \(e_{f_1}\), not a multiple of \(14(9,-7)\) mod \(5^h\); the second coordinate of that relation is a unit. Thus both separate overlaps can be met, but not both on the same pair of witnesses.

At \(p=2\), the same example multiplied by 2 is marginal-compatible at every depth, jointly compatible at depth 1, but not jointly compatible at **any** \(h\ge2\). Indeed both separate tags are mod 2, whereas \(2e_{f_1}\) is not in the span of \((126,-98)\) mod \(2^h\): a multiple with second coordinate zero has coefficient divisible by \(2^{h-1}\), so first coordinate zero too. All four shared dyadic probes in this example are zero. This is a depth-visible obstruction from the true shared return, not a new binary-probe coincidence.

## Exact replay and scope

The companion [`check-overlapping-native-receiver.js`](check-overlapping-native-receiver.js) takes a directory containing the pinned intrinsic-comparison files, e.g. the same directory used by the native four-copy checker. It calls that checker unchanged except for exporting the already built integer form, markings and raw equations after their native checks. An independent Smith reduction certifies (1); a modular row-image calculation checks the actual simultaneous systems, not just their predicted sizes. Exact replay here verified all 64 receiver-deletion profiles, 144 actual joint image dimensions at primes \(2,3,5,7,37,83\) and depths \(1,2,4\), and 36 marginal/joint witness tests at \(2,5\) through depth 6, with the three direct raw equation profiles and the primitive half-port lattice.

This is a fixed-carrier return/observation gluing theorem. Additional raw constraints must allow the kernel and local radical adjustments used above. For example, separately prescribing different half-port \(b\) values at a shared receiver 0 precludes literal equality, even if the original return tags and probes agree. It does not assert an overlap theorem for arbitrary carriers, reconstruct an adelic price, or claim that overlapping actual tensor products are equivalent to separately tagged products.
