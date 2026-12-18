# Simultaneous restriction of CP216 graph kernels and a sharp Beal conormal Tor defect

The marked objects are the six actual rank-eight plus-graph marks in [CP216, commit 33f7e1b9, lines 51–59](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/33f7e1b9490a9b7a0e16cdb7a03aa44124da72ee/research/intrinsic-comparison/beal-native-monic-witt-core.md#L51-L59), in its actual shared finite order inside the [Beal receiver construction, d8a83e95, raw 1432–1462 and 1483–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1432-L1510). This is a statement about finite inherited coordinate graphs, their presentation kernels, and an explicit additional receiver-conormal operator; it does not assert transport for arbitrary Gaussian cuts or add a term to the Beal proof.

## 1. Simultaneous transport as named presentations, without a common adapted basis

For each physical pair \(ij\) keep the named free module on its eight unordered edges \(\{x,x+\mathbf e_i+\mathbf e_j\}\), \(x\in\mathbf F_2^4\). For any subset of colors let \(F\) be their direct sum, and send its edge basis to \(e_x+e_{x+\mathbf e_i+\mathbf e_j}\) in \(V\). For a coordinate subset \(U\), project the **target** to \(V_U\) and keep the **same** free source \(F\), including an edge whose two endpoints disappear. An edge crossing the boundary becomes a unary pin; a wholly invisible edge becomes a zero column. Keep edge-color inclusions, coordinate projections and ring base change as three separate maps: they commute on the marked presentations, and projections for nested \(U\) compose literally. In particular a single-cell deletion projects each of the six individual marks to a still primitive rank-eight mark (one edge of each color becomes a pin). This system does not require a basis simultaneously adapted to the six overlapping images. Replacing the presentation by independently chosen bases of the images would forget this restriction map on the source and its syzygies.

For any chosen colors and projected cells, integer forest elimination gives units, 2's and zeros, with one 2 per unpinned nonbipartite surviving component. This standard elimination only serves here to identify kernel transport: if \(A:F\to V_U\) is such a presentation and \(R\to S\) is a coefficient restriction with 2 regular on both \(R,S\), then
\[
                  (\ker_R A)\otimes_R S \;\xrightarrow{\sim}\; \ker_S(A_S).
\]
The actual shared monic CP216 coefficient orders, and their restrictions to any subset of slots or by lowering a slot order, are finite free over the base unramified \(O\), hence meet this hypothesis. Strictly inherited monic root refinements are flat and preserve the comparison and the degree-zero graph maps. Over any \(S\), Fitting ideals always base-change. If only \(R\) is 2-regular, the exact excess of the actual specialized kernel over its inherited image is \(\operatorname{Ann}_S(2)\) per such unpinned odd component, not a modification of the reduced Fitting ideals. Equivalently it is \(\operatorname{Tor}_1^R(\operatorname{coker}A,S)\), from the free two-term presentation. This describes exactly what is new after specialization. For reduction modulo \(2^h\) of a monic \(O\)-free \(S_0\) at \(p=2\), it is \(2^{h-1}S_0/2^hS_0\cong S_0/2S_0\) per component.

## 2. The six-color graph and literal deletion of one cell

The full graph has two components, the two total parities, each a \(K_8\) minus its antipodal perfect matching: the six differences are the six nonzero weight-two even vectors. Each has 24 edges and a triangle through every vertex. Thus \(A:R^{48}\to R^{16}\) has 14 unit diagonal entries, two 2's, and 32 free kernel coordinates when \(R\) is 2-regular. Delete a physical cell \(v\) by the displayed projection \(A'=\pi_v A\); its parity component is now pinned, while the other is unchanged. There are 14 unit diagonal entries, one 2, and 33 free kernel coordinates.

There is an explicit comparison on the *same* source, stronger than rank counts. Choose a triangle through \(v\), and put \(z_v=[v,a]+[v,b]-[a,b]\) in its edge source. Then \(A z_v=2e_v\). Choose \(z_w\) similarly in the other parity component. Over the characteristic-zero monic \(R\) put \(K=\ker_R A\). Forest elimination anchored at \(v,w\) gives free source summands for the 14 unit pivots, \(Rz_v\), \(Rz_w\), and \(K\). Indeed on each component one can take two incident edges of the chosen triangle as part of the spanning tree, leaving the third as the primitive non-tree column for this pivot. On any coefficient restriction \(S\) these splittings give
\[
\begin{aligned}
 \ker(A_S)&=K_S\oplus\operatorname{Ann}_S(2)z_v
                    \oplus\operatorname{Ann}_S(2)z_w,\\
 \ker(A'_S)&=K_S\oplus S z_v\oplus\operatorname{Ann}_S(2)z_w,
\end{aligned}
\]
where \(K_S=K\otimes_R S\). Thus the unpinned Tor direction of the removed-cell component becomes an inherited whole kernel direction, and the **additional** kernel produced by physical projection over \(S\) is \(S/\operatorname{Ann}_S(2)\cong 2S\). In characteristic two this additional kernel is zero; the component already contributed that direction before deleting the cell. In characteristic zero it is a free line. General coordinate deletion pins every surviving fragment of each original component touched but not wholly removed: a retained connected fragment must meet the boundary along an edge on an original path to a deleted cell. For each hit connected component with \(q\ge1\) deleted vertices, the new kernel modulo the old kernel identifies with its image intersection in the deleted-coordinate span. This is \(S^{q-1}\) in a bipartite component (alternating total zero), and \(S^{q-1}\oplus 2S\) in a nonbipartite component (alternating total in \(2S\)). This argument also allows an entirely deleted component. It uses literal column projection, not induced-edge deletion.

## 3. A characteristic-zero conormal obstruction in an actual shared order

At \(p=2\) use the actual CP216 monic order with receiver indices 0 and 1, orders \(1,2\), and \(M=1\) in its notation. Its ring is
\[
 R=\mathbf Z_2[X]/(G F^2),\quad G=X^2-2,\quad F=X-2=-\xi_1,\qquad
 S=R/(F^2)=\mathbf Z_2[\epsilon]/(\epsilon^2),\quad F\mapsto\epsilon .
\]
Here \(R/(F^2)\) means the quotient by the ideal generated by the displayed class. In actual Beal terms this drops slot 0 but retains the order-two receiver at 1; both rings are 2-regular. The same construction at base degree zero uses variable \(Y=X^\lambda\) and strictly inherits to any chosen common monic root refinement. Keep all six actual marks, but now take the **composite** \(F A\), multiplying the target by the marked conormal generator. This is an extra named operator, not a claim that the primitive graph marks lost the positive transport of §1. It is available internally before any quotient.

Exactly \(\operatorname{Ann}_R(F)=(GF)\), by cancellation of \(F\) in \(\mathbf Z_2[X]\). In \(S\), \(GF\) becomes \(2\epsilon\), but \(\operatorname{Ann}_S(\epsilon)=(\epsilon)\). The inherited and actual kernel differ by one \(\mathbf F_2\) on every nonzero graph diagonal (2 regular, so 2 does not change the annihilator). Thus the excess for \(FA\) across \(R\to S\) is \(\mathbf F_2^{16}\); across the same coefficient deletion after one physical cell has been projected away, the excess for \(FA'\) is \(\mathbf F_2^{15}\). These are exact module quotients killed by \(2,\epsilon\). On the explicit direction \(z_v\), the excess representative \(\epsilon z_v\) is not inherited before the physical projection, since the inherited multiples there are \(2\epsilon z_v\). After deleting \(v\), \(z_v\) itself already belongs to the integral kernel, making its excess disappear. The other parity's \(z_w\) retains its defect.

All Fitting ideals nonetheless restrict exactly: \(I_k(F A)=F^kI_k(A)\) and likewise for \(A'\); for the two specialized matrices \(I_1=(\epsilon)\) and every \(I_k\) with \(k\ge2\) is zero. In this statement the indexed Fitting ideals of the two cokernels are indexed with their own target ranks, 16 and 15; the comparison is at the same exterior degree \(k\). The specialized determinantal ideals do not see the displayed different kernel excess. The distinction holds before any further reduction mod 2.

**Exact general conductor.** In the CP216 monic \(O[X]\) notation, keep an order-two receiver \(j\) and use \(F=f_j=X^{d_j}-p\) as the extra conormal operator. Write \(G_{\rm keep},G_{\rm drop}\) for the products of all other kept and dropped receiver factors with their powers. For
\[
 R=O[X]/(F^2G_{\rm keep}G_{\rm drop}),\qquad
 S=O[X]/(F^2G_{\rm keep}),
\]
the annihilators before and after deletion are \((F G_{\rm keep}G_{\rm drop})\) and \((F G_{\rm keep})\). Cancelling \(F G_{\rm keep}\) in the polynomial ring shows their quotient in \(S\) is precisely \(O[X]/(F,G_{\rm drop})\). In the retained Eisenstein DVR \(O[x_j]\) this is the quotient by a uniformizer to exponent
\[
 d_j\left(\sum_{i<j,\ i\ {\rm dropped}} r_i+
               \sum_{i>j,\ i\ {\rm dropped}} r_i p^{\,j-i}\right).
\]
Indeed the value of \(f_i(x_j)\) is 1 for \(i<j\) and \(p^{j-i}\) for \(i>j\); in the latter case the two summands have distinct values. This gives the exact torsion for each nonzero diagonal of the graph map times \(F\) at characteristic-zero monic orders. It adds as a length on nested deletions. Making the same construction in a graded strictly inherited root chart base changes these modules, not necessarily their numerical length normalization. This is distinct from the plain graph defect on reduction mod 2 and from the full Beal weighted pivot sum.

## 4. Which finite-precision kernel was inherited?

Let \(S_h=S/2^hS\), \(R_h=R/2^hR\), \(h\ge1\), in §3. A literal expanded calculation distinguishes three operations. Write \(t=F\) in \(R\); its relation is \(t^4+4t^3+2t^2=0\). Multiplication by \(t\) in the ordered basis \(1,t,t^2,t^3\) sends
\[
       (a,b,c,d)\ \longmapsto\ (0,a,b-2d,c-4d).
\]
In \(S_h\), \(\operatorname{Ann}(\epsilon)=\epsilon S_h\) and \(\operatorname{Ann}(2\epsilon)=\epsilon S_h+2^{h-1}(\mathbf Z/2^h)\). The image of the **pristine characteristic-zero** kernel of either source diagonal \(F\) or \(2F\) in \(S_h\) is \(2\epsilon S_h\). Therefore each unit graph diagonal contributes one factor of order 2 and each 2 graph diagonal contributes a group of order 4 to that kernel excess. The latter is two copies of \(\mathbf F_2\), killed by \(\epsilon\), for \(h\ge2\); at \(h=1\) it is the full dual-number module \(\mathbf F_2[\epsilon]/(\epsilon^2)\), with its genuine nilpotent action. The total \(\mathbf F_2\)-dimensions across \(R\to S_h\) are \(18\) for \(FA\), \(16\) for \(FA'\).

If instead the actual kernels are first formed over \(R_h\) and only then transported to \(S_h\), their images in a unit diagonal are still \(2\epsilon S_h\). For \(2F\) the expanded formula gives images \(2^{h-1}(\mathbf Z/2^h) + (2,2^{h-1})\epsilon S_h\), where the second coefficient ideal is inside \(\mathbf Z/2^h\). The remaining excess is one \(\mathbf F_2\) for each of the 2-diagonals when \(h\ge2\), and zero in those directions when \(h=1\). The resulting dimensions are \(16,15\) for \(h\ge2\), and \(14,14\) for \(h=1\). Free zero-diagonal kernel coordinates transport without excess in both comparisons. This demonstrates why a finite read must record which exact kernel was inherited; the Fitting base-change statements are unchanged.

[Exact checker](../../computations/check_beal_cp216_graph_kernel_restriction.py).
