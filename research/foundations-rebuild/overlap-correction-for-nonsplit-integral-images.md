# Comparing overlapped integral images at specified prime depths

**AP-007.25u.1.** Primitive controller splittings may survive a change of chart even when the actual raw image does not split. The correction at finite depth is a filtered quotient of the actual projection incidences. In a finite word realization it is paid **exactly** by one real determinant comparison on the original raw image with a prescribed depth floor. The uncapped covolumes give an upper bound but need not reveal when the loss first appears. Inner fibre intersections and outer projection envelopes can differ greatly even on products of the original clipped affine example.

## 1. Literal inner and outer raw diagrams

Let \(V=\bigoplus_{i=1}^k V_i\) be a primitive controller splitting of the target of an actual raw map \(T\). The target means the primitive grade after dividing by the specified primitive predecessor. Denote the actual raw image by \(L\subset V\); its generic image is all of \(V\). Each \(V_i\) is a named integral summand and \(P_i:V\to V_i\) is its actual projection. Thus the splitting is not inferred just from the ranks of the labels. For instance these are the two primitive controller charts of [AP-007.25t](when-two-actual-refinements-give-the-same-calibration.md) on the true clipped affine grade of [AP-007.25s](conditional-calibration-on-two-original-sites.md).

At a fixed \(p,h\) write \(V_h=V_p/p^hV_p\), and let \(L_h\) be the actual image of the raw witnesses at depth \(h\) in this primitive quotient. The inner and outer subobjects are
\[
 L_h^-=\bigoplus_i(L_h\cap V_{i,h}),\qquad
 L_h^+=\bigoplus_i P_i L_h .
\]
Then \(L_h^-\subseteq L_h\subseteq L_h^+\). Put
\[
 I_{p,h}^{\mathcal{C}}=\ell(L_h/L_h^-),\qquad
 O_{p,h}^{\mathcal{C}}=\ell(L_h^+/L_h)
 \tag{1}
\]
for the controller \(\mathcal{C}\), using \(\ell=\ell_{\mathbb Z_p}\). In a measured sort the same formulas use its normalized weight. Thus the sum of the inner fibre losses is the actual loss of the full map **plus** \(I_{p,h}^{\mathcal{C}}\). The sum of the outer fibre losses is the actual loss **minus** \(O_{p,h}^{\mathcal{C}}\). These compare the same raw map in both directions. In particular a generic split of \(V\) is not sufficient to substitute either sum for its actual loss.

There is an exact finite presentation of the correction. Put \(G_h=V_h/L_h\) and \(M_{i,h}=\operatorname{im}(V_{i,h}\to G_h)\). Then
\[
   0\longrightarrow L_h/L_h^-
      \longrightarrow\bigoplus_i M_{i,h}
      \xrightarrow{\ \sum\ }G_h\longrightarrow0.                      \tag{2}
\]
Indeed a tuple in the kernel can be lifted one coordinate at a time to the prescribed \(V_{i,h}\). Its sum lies in \(L_h\), and changing the lifts changes it by \(L_h^-\). In a common integral chart, if the old controller already splits the raw \(L_h=\bigoplus_j L_{j,h}\), and \(T_{ji}\) are the scalar entries of the change to the new controller, the quotient image for new fibre \(i\) is the image of
\[
      v\longmapsto (T_{ji}v\bmod L_{j,h})_j .
 \tag{3}
\]
Here \(v\) ranges over the **named primitive fibre** on that chart, and each map is interpreted in the old named primitive fibre. Formula (3) follows by writing the one actual change of coordinates, not by solving an independent integral model of a fibre. Its kernel is the literal new raw inner fibre. Thus (2)–(3) retain both the labelled incidences and the valuations of the actual transition entries.

At the integral level put \(G_p=V_p/L_p\). Define the incidence group
\[
  \Gamma_p=\operatorname{im}\!\left(
          L_p\longrightarrow G_p^k,\qquad
                    l\longmapsto (P_i l+L_p)_i\right).
\]
Its kernel is \(\bigoplus_i(L_p\cap V_{i,p})\), and its image lies in the kernel of addition on \(G_p^k\). Then
\[
 \begin{split}
 I_{p,h}^{\mathcal{C}}
   &=\ell\!\left(\Gamma_p/(\Gamma_p\cap(p^hG_p)^k)\right),\\
 O_{p,h}^{\mathcal{C}}
   &=\ell\!\left(\Gamma_p^+/(\Gamma_p^+\cap p^hG_p)\right),
 \qquad
 \Gamma_p^+=\left(\bigoplus_i P_iL_p\right)/L_p\subseteq G_p .
 \end{split}                                                         \tag{4}
\]
For the first identity an element of \(L_p\) dies in \(L_h/L_h^-\) precisely when all of its coordinate projections land in \(L_p+p^hV_p\). The second follows by projecting the integral outer envelope to \(V_h/L_h\). Both filtered lengths are increasing with depth when defined on the same integral images. They stabilize at their full lengths once \(p^hV_p\subseteq L_p\). In general the first line is **not** clipping the intrinsic Smith factors of \(\Gamma_p\): it uses the filtration inherited from \(G_p^k\). This distinguishes fresh finite fibres from reductions of integral fibres.

There is a sharp relation between the two errors at one depth. For \(K_i=L_h\cap V_{i,h}\) and \(A_i=P_iL_h\), set \(B=L_h/L_h^-\). It is a subobject of \(\bigoplus_i A_i/K_i\), surjects on each coordinate, and has no nonzero vector supported in one coordinate: if all other coordinates lie in their \(K_j\), subtract those actual elements of \(L_h\) to see that the remaining one also lies in \(K_i\). Thus deleting any coordinate is injective on \(B\). If \(k\ge2\), these surjections and injections give
\[
        \frac{I_{p,h}^{\mathcal{C}}}{k-1}
           \ \le\ O_{p,h}^{\mathcal{C}}\
           \le\ (k-1) I_{p,h}^{\mathcal{C}}.                            \tag{5}
\]
For \(k=2\) the two errors coincide (the familiar two-coordinate graph description). For many marked cells they need not even have the same size order; §4 gives a sharp native example.

## 2. One transported real determinant pays the exact finite correction

For this real identity take a supplied finite integral word realization, with the **same** positive metric \(H\) on the full primitive grade for the comparisons. Let \(h_H(A)\) mean the log covolume of the indicated actual full lattice in its real span. Do not orthogonalize two different controller charts independently and then reset the metric. Put
\[
  {\cal A}_{\mathcal{C}}
        =\sum_i h_H(V_i)-h_H(V)\ \ge0 .
\]
The sign is the Gram determinant inequality for the primitive direct sum, with each summand measured in its induced metric. The same angle difference occurs for any full lattices in those respective summands, because the indices from changing their bases cancel.

For one integer modulus \(M=\prod_p p^{h_p}\) form the **actual raw image with depth floor**
\[
                L^{[M]}=L+MV\subseteq V .
\]
It is the preimage of the raw image modulo \(M\), not an independently chosen integral witness for each prime. Since every \(V_i\) is primitive with a literal projection, its fresh finite fibre is the reduction modulo \(M V_i\) of \(L^{[M]}\cap V_i\). Its outer fibre is the reduction of \(P_i L^{[M]}\). Exact index and covolume identities, with the same metric throughout, give
\[
 \begin{split}
 \sum_{p\mid M}I_{p,h_p}^{\mathcal{C}}\log p
   &=\sum_i h_H(L^{[M]}\cap V_i)-h_H(L^{[M]})-{\cal A}_{\mathcal{C}},\\
 \sum_{p\mid M}O_{p,h_p}^{\mathcal{C}}\log p
   &=h_H(L^{[M]})-\sum_i h_H(P_iL^{[M]})+{\cal A}_{\mathcal{C}}.
 \end{split}                                                         \tag{6}
\]
For example, the first right side is the log index of
\(\bigoplus_i(L^{[M]}\cap V_i)\) in \(L^{[M]}\). CRT gives its sum over the actual prescribed prime windows. The second is the index of \(L^{[M]}\) in its actual projected envelope. Thus the real determinants with this explicit floor pay the finite-depth error **exactly**, not just the full-order error. In the uncapped finite integral problem one may put \(L\) itself in (6); monotonicity in (4) makes that an upper budget for a capped error.

For a second, possibly noncommuting primitive controller \(\mathcal{D}\), keep the same \(L^{[M]}\) and the same metric. Subtract the first real identities in (6): the **same whole determinant** cancels, leaving the difference of the summed inner-fibre determinants minus the difference of the two primitive angles. This is exactly the difference of the weighted corrections in (1). Subtracting the corrections from the naive inner losses therefore gives an exact transported overlap independent of chart. The outer version is analogous with the opposite sign. These are scalar determinant-line corrections, not an assertion that the raw fibres can always be matched or that their graph splits.

The correction can also be measured on the **same source witnesses**. Let \(Z\) be the actual primitive input after dividing by the primitive kernel of \(T\), with its induced quotient metric. The rational map \(T:Z_{\mathbb{Q}}\to V_{\mathbb{Q}}\) is an isomorphism onto the primitive span and \(T(Z)=L\). Put \(Z_i=Z\cap T_{\mathbb{Q}}^{-1}(V_i)\). These are actual constrained preimages, and \(T Z_i=L\cap V_i\). Their sum has the same index in \(Z\) as the sum of the inner fibres has in \(L\). Defining the source angle by the same formula on these preimage spaces and the primitive saturation of their sum, the uncapped first line of (6) is equally
\[
     \sum_i h(Z_i)-h(Z)-{\cal A}_{\rm source}.
\]
For a capped version one uses the prescribed source lattice \(Z+T_{\mathbb{Q}}^{-1}(MV)\), which maps exactly to \(L^{[M]}\). Thus the correction is not obtained by choosing a separate primewise determinant witness. The whole ordinary real Jacobian alone would not reveal this index: its expression as the difference of target and source log volumes cancels the very same index from both sides.

Equations (1)–(5) use actual finite/primitive objects and do not require a finite real realization. Equation (6) is an independent Euclidean determinant identity when the supplied word realization gives one. It is not a claim that the selected abstract AP-007.20c degree is an independently calibrated absolute Euclidean metric on arbitrary unsplit controllers.

## 3. A finite-depth obstruction to using only the uncapped budget

Use the true trimmed affine grade of AP-007.25s with the same primitive predecessor on both controller cells. Its unscaled selected image is primitive. Take three equally ranked independent marked spectator tiles, so that one can prescribe separate original controller scales on three actual copies of that grade. On each tile use the original controller axes \(e_1,e_2\) and the native alternative \(e_1,e_1+e_2\), with their common symmetric metric transported. At a fixed prime \(p\) compare these two actual assignments of exponents:
\[
 a=(0,1,2) \text{ on }e_1,\qquad
 b_{\rm low}=(1,0,2)\quad\text{or}\quad b_{\rm high}=(0,2,1)
                             \text{ on }e_2 .
\]
On a tile the alternative's first fibre has exponent \(a\), and its diagonal fibre has exponent \(\max(a,b)\), interpreted after clipping at depth \(h\). Both assignments have the very same full Smith list \(0,0,1,1,2,2\), the same two original integral-fibre log volumes, and the same two new integral-fibre log volumes: their exponent totals are \(3,3\) in the old chart and \(3,4\) in the new one. The primitive angles in either chart are held fixed. In both \(\Gamma_p\) is one copy of \(\mathbb{Z}/p\) per unit residual rank, with the same uncapped real budget. Yet in the low assignment the correction is one digit from depth \(1\), whereas in the high assignment it is zero at depth \(1\) and one digit from depth \(2\). The glue is embedded at valuation \(0\) or \(1\), respectively, in \(G_p\). This is an exact obstruction to reading depth from the uncapped determinants, the abstract glue module or the full Smith list alone. The same actual incidences and the actual floor in (6) distinguish the two.

## 4. A native tensor packet with sharp inner/outer separation

Use one actual primitive selected grade from AP-007.25s, identically on the two cells of one independent original controller, and scale it by \(a,b\) on its two original axes. On the alternative native axes \(e_1,e_1+e_2\), the map on their common residual grade has matrix
\[
                          M=\begin{pmatrix}a&-b\\0&b\end{pmatrix}.
\]
One may sign the second axis to implement the comparison as a native isometry for the common symmetric metric: signs have no effect on the lattices or losses. Repeat \(n\) independent copies of these actual selected grade products, not a purported replacement of a true summed cut by its zero chart. At \(p\) put \(\alpha=v_p(a),\beta=v_p(b)\), and let \(K\sim\mathrm{Bin}(n,1/2)\). The full raw image on the original physical words has exponents \(\alpha(n-K)+\beta K\). In the alternative chart:

* The outer envelope's exponent is \(\min(\alpha,\beta)(n-K)+\beta K\). This follows by projecting the actual row of \(M^{\otimes n}\).
* A new axis with \(K\) diagonal letters is supported with unit coefficients on the original words obtained by the corresponding independent choices. Hence its **inner** exponent is \(\alpha(n-K)+\max(\alpha,\beta)K\). At depth \(h\) both expressions are clipped only after they are formed. This direct support test gives the literal fresh finite fibre.

Consequently, dividing by the full primitive grade rank, and assuming \(\alpha>\beta\),
\[
 \begin{split}
 I_{p,h}/r(V)&=\min(h,\alpha n)
           -\mathbb{E}\min(h,\alpha(n-K)+\beta K),\\
 O_{p,h}/r(V)&=\mathbb{E}\min(h,\alpha(n-K)+\beta K)
           -\min(h,\beta n).
 \end{split}                                                         \tag{7}
\]
The uncapped errors both equal \(n(\alpha-\beta)/2\) in this normalization, but the finite curves need not resemble one another. Take \(a=2,b=7\), \(p=2,h=1\). There is a single surviving original all-\(b\) controller word; in the alternative chart it is a vector with a unit in every word coordinate over the common actual residual grade. Thus the inner error per rank is \(2^{-n}\), while the outer error is \(1-2^{-n}\). Their ratio \(2^n-1\) is exactly the largest allowed by (5) for its \(2^n\) marked cells. Taking the other complementary shear instead moves the analogous defect to \(p=7\), without changing the transported metric or the original full lattice determinant.

There is also a limit to reconstruction by intersecting outer envelopes. Give site \(j\) its actual scales \(a_j,b_j\). A crossed native chart at that site preserves one original axis and replaces the other by the third. Its outer envelope in the original axes has scales
\((\gcd(a_j,b_j),b_j)\) if it preserves the first axis, and
\((a_j,\gcd(a_j,b_j))\) if it preserves the second. The global outer envelope on these tensor products is the tensor of those diagonal envelopes. For a selected collection of crossed patterns, their intersection is the original raw image at \(p\) **if and only if** at least one selected pattern preserves the smaller-valuation axis at **every** strict site (ties impose no condition). Sufficiency follows site by site. For necessity take the single original word choosing the larger-valuation axis at every strict site. Each imperfect pattern loses a positive amount on that word, so the maximum of their exponents, which is the exponent of the intersection, is still too small.

For example, with even \(n\), on half the sites take the scales \((p,1)\) and on the other half \((1,p)\). The two uniform crossed patterns do not recover the actual raw lattice. Their intersection has exponent \(\max(D_0,D_1)\) on an original word whose actual exponent is \(D_0+D_1\), where \(D_0,D_1\) are the two independent \(\mathrm{Bin}(n/2,1/2)\) higher-valuation counts. The uncapped missing index is \(n/4-O(\sqrt n)\) per rank. At depth \(h/n\to t\), the normalized capped shortfall tends to \(\min(t,1/2)-\min(t,1/4)\). These are intersections of actual projected envelopes on the same raw selected packets, not independent prime witnesses. The determinant of the prescribed raw floor minus that of the envelope floor in one common metric accounts for precisely the shortfall.

The reference requirement can already be exponential using only the actual primes \(2\) and \(7\). In the original AP-007.25s grade keep its two genuine trimmed mixed-sign labels, of equal positive rank and in disjoint primitive radial cells. On the two original controller axes use scales \((2,7)\) on the first marked label and \((7,2)\) on the second. In the tensor product of \(n\) such grades every one of the \(2^n\) actual label words occurs. For either prime their preferred lower-valuation axis patterns run over all \(2^n\) possibilities, so a single library of crossed references shared by the labels needs all \(2^n\) patterns for exact recovery. This is a restriction on these crossed references; the original split raw chart itself is not forbidden. Even approximate recovery from subexponentially many such references misses \(n/4-o(n)\) per rank at either prime without clipping. In fact on a uniform actual label and controller word, a fixed reference misses independently at each site with probability \(1/4\): the controller word must choose the higher-valuation axis and the reference must preserve the wrong axis. The best member of a subexponential library still misses at least \((1/4-o(1))n\) in mean by the binomial tail bound and a union bound, and any one member gives the reverse mean bound \(n/4\). Again the real determinant of the raw floor versus the intersected envelope floor, not the physical metric by itself, measures what these references missed.

Exact finite controls used actual tensor matrices, Hermite forms for raw reductions and fibre intersections, and the explicit depth floors. They verified 557 inner/outer, inherited-filtration and floor identities, including the two delayed one-digit profiles. The native clipped grades in the statements retain the original AP-007.25s maps; the finite checks do not assert that a tensor of clipped packets is one elementary affine cut.

**Scope.** The exact overlap correction is paid by the determinants of the **incidence-sensitive** raw and fibre loci, with their actual finite floor if a capped correction is wanted. Neither the common covariance, nor the whole Jacobian, nor the uncapped real fibre volumes alone determines its finite-prime distribution. No universal unsplit absolute degree is being asserted.
