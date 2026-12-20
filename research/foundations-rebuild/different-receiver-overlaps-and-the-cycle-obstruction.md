# Edgewise overlap does not determine simultaneous OR3/K gluing

Work on the fixed native entry-11 OR3/K repaired return, not the separate primary 891287a carrier or a cycle of physical chart changes. The numerical source is [the signed four-copy repair](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c0f393b98f966e9a48aa042d21852684ad008264/research/intrinsic-comparison/sixteen-letter-max11-k-prime-seven-four-copy-repair.md), note blob 32c9ca52e242797a9fba00cfbda7fa2f2bc97f8d, checker blob 984bad3db25c0fa9158bcd861f72a9f73ff74a09. Use the actual 181-dimensional stable form \(H_{\rm fix}\) with the true opposite signed arrows. The companion checker verifies the needed marked kernel directly from that source. This note allows different shared raw receivers on different edges of a pattern, extending the case where every copy shares one common subset.

## 1. Data and criterion

Fix \(R_h=\mathbf Z/p^h\mathbf Z\). Let \(m\) copies have specified returns \(z_c\) in the actual free rank-16 image and specified old probe readings, two at each of the six OR3 receivers. A sharing declaration for receiver \(j\) means equality of the identical raw positive 64-coordinate reader in the declared copies. Take its equivalence classes and a tree in each class, oriented arbitrarily. This makes one multigraph on the copies with an edge labelled \(j\) for each tree edge. Different labels may give parallel edges. Write \(d_j\) for the number of edges of label \(j\). There is no assumption that the receiver graphs coincide.

Choose any independent witness for each specified return and probes. Record \(f_{c,j}\), the literal old \(f_3\) read at receiver \(j\), and at receiver 0 the two stable half-port marks \(a_c,b_c\) of the [native overlap analysis](gluing-overlapping-marked-receivers.md). These halves are literal \(R_h\)-linear readings on the specified free lattice extended by zero on the two native dyadic radicals; they are not division of output values by two in \(R_h\). The installed rows remain \(2a,2b\). The exact image of the return kernel in the mark coordinates, ordered \((f_0,a,b,f_1,\ldots,f_5)\), is
\[
  \langle e_b,\; 7(e_a+2\sum_{j=0}^5y_j e_{f_j})\rangle R_h,
       \qquad y=(2,9,-37,17,-7,83).
\]
The two probes vanish on the free stable lattice and pair by \(-I_2\) with the native top-bit testers at \(p=2\). The top bits are radical and vanish at odd primes. The checker verifies that the raw local equation matrices have nonzero Smith profiles \(1^{39}\), \(1^{46},2,2\), \(1^{94}\) on OR1, OR3, K respectively, and that the integer return has unit factors. Thus there are no other finite kernel directions to include.

The initial witnessed outputs can be glued if and only if all of the following hold.

1. The two old probe values agree on each edge at its shared receiver. At a receiver-0 edge, \(f_0-4a\) also agrees.
2. On an oriented edge \(e=(c,d)\) labelled \(j\ne0\), put \(w_e=14y_j\), \(\Delta_e=f_{d,j}-f_{c,j}\). On an edge labelled 0, put \(w_e=7\), \(\Delta_e=a_d-a_c\). Let \(s_e=\min(h,v_p(w_e))\) and \(\ell_e=h-s_e\). Require \(\Delta_e\in p^{s_e}R_h\). If \(\ell_e=0\), this means only \(\Delta_e=0\); it imposes **no** equation on the gauge. Otherwise the unit-normalized residue
\[
                 \xi_e=(w_e/p^{s_e})^{-1}(\Delta_e/p^{s_e})
                       \quad\text{in }\mathbf Z/p^{\ell_e}
\]
must have signed sum zero around each cycle, computed modulo \(p^{\min_{e\in\mathrm{cycle}}\ell_e}\). Cycles containing length-zero edges add no condition.

Indeed each copy can adjust only by \(b_c\mapsto b_c+s_c\) and \((a_c,f_{c,j})\mapsto(a_c+7t_c,f_{c,j}+14y_jt_c)\) on these marks. The \(b\)'s can always be equalized inside their receiver-0 classes. After the invariant \(f_0-4a\) check, all other equations are \(w_e(t_c-t_d)=\Delta_e\). The cycle rule is necessary by telescoping. For sufficiency, take a **maximum-weight spanning forest**, with lengths \(\ell_e\) as weights, on the positive-length edges. Construct it by processing edges in decreasing length, keeping an edge exactly when it joins different current components. Choose a root value on each component, and lift each prescribed tree-edge difference to \(R_h\) while propagating root values. A non-tree edge of length \(\ell\) has a tree path whose every length is at least \(\ell\); its fundamental cycle therefore tests it at precisely its own length. The resulting potentials solve every equation. Changing independent starting witnesses shifts the edge data by a weighted coboundary and leaves the criterion unchanged.

Realize each gauge change by a native return kernel element. Now for each receiver class all its marked values and probes agree. A residual raw difference with zero such data lies in the local free stable lattice (the two probes detect all native dyadic radicals), and extended by zero off that receiver it is radical. This follows from the actual signed ports: for receivers \(j>0\) the local return contribution only sees \(f_3\), and receiver 0 also sees its two \(A\)-rows; the other restrictions are \(\phi=0,\ A_{95}=-2f_3,\ B=2f_3\) on this lattice. Adjust each class to its first raw witness by these supported radicals. Distinct receiver groups are disjoint as physical variables, so these last adjustments do not disturb other classes. This proves literal raw equality, not just equality of numerical output classes.

## 2. Exact number of valid outputs

Put \(D=2d_0+\sum_{j>0}d_j\). For \(1\le l\le h\), let \(c_l\) count connected components, including isolated copies, on edges of length at least \(l\). Then the actual joined return image has log-size to base \(p\)
\[
                     16hm-hD+hm-\sum_{l=1}^h c_l .
\]
To see this, on all copies the independent difference map from the full stable mark values to \(R_h^D\) is onto: each per-label graph was chosen to be a tree within a class; at label 0 use the two independent coordinates \(a,f_0-4a\). The allowable difference module is the weighted incidence image, in the coordinates other than \(f_0-4a\), which is required to be zero. The kernel of \(R_h^m\) mapping to this incidence image has one null digit per component at each level: differences vanish modulo \(p^{\ell_e}\) on each edge. Hence its size is \(p^{\sum_l c_l}\). The test on the full mark space is invariant under the independently allowed return kernels, so the same index is obtained in the actual return image. If all twelve old probes per copy are retained, multiply the count by \(t_p^{12m-2\sum_j d_j}\), where \(t_p=2\) at \(p=2\) and \(1\) otherwise. This accounts only for equality inside actual classes: it does not identify a fresh shallow tester with a directly reduced deeper bit.

## 3. A literal three-copy obstruction, with the shallow dyadic and 7-adic boundaries

Use three copies \(A,B,C\). Share receiver 1 on \(AB\), receiver 2 on \(BC\), and receiver 4 on \(CA\). The weights are \(126,-518,-98\) respectively, with those orientations. In the native OR3 lattice, take the published stable row \(D_4\), with literal raw coordinates
\[
              -e_{19}+e_{26}+e_{28}+e_{29}-e_{35}
                       +e_{42}+e_{46}+e_{47}.
\]
It has \(f_3=1\) and both probes zero. Take only the first copy's receiver-1 reader to be a multiple of \(D_4\), with every other initial reader zero. Its specified return is the actual signed return of that row.

* At \(p=5\), take multiple \(1\). All edges individually glue, but the cyclic sum has the nonzero term \(-126^{-1}\), so all three fail together at every depth.
* At \(p=2\), take multiple \(2\). Every single edge is admissible; the triangle is admissible at depth 1, but fails at every depth \(h\ge2\) with nonzero normalized term \(-63^{-1}\) and cycle length \(h-1\).
* At \(p=7\), take multiple \(7\). The first two edge valuations are \(1\), the last is \(2\). Hence the cycle first appears at depth 3. At \(h\ge3\) it fails: its normalized sum is \(-18^{-1}\) at length \(h-2\).

An actual integral kernel lift of \(7(e_a+2\sum y_je_{f_j})\), expressed in zero-based stable coordinates of the pinned 181 form, is
\[
 k_g=-54e_{28}+54e_{34}+1210e_{53}-1210e_{59}
      -21e_{77}+28e_{79}-7e_{81}+126e_{95}-518e_{111}
              +238e_{127}-98e_{143}+1162e_{159}.
\]
The replay checks \(H_{\rm fix}k_g=0\) literally. In receiver 1 it has only \(126D_4\), and in receiver 4 only \(-98D_4\). Thus at \(p=7,h=2\), actual witnesses are \(A=7D_4^{(1)}+5k_g\) and \(B=C=0\) modulo 49: the two shared positive 64-coordinate readers of \(A\) have coefficients \(637\) and \(-490\), both divisible by 49. All probes remain zero. More generally, replacing the initial \(7D_4^{(1)}\) by \(7^{h-1}D_4^{(1)}\) succeeds for all \(h\ge3\): choose \(t_A=-18^{-1}7^{h-2}\bmod7^{h-1}\), so the lower-length \(CA\) edge is exact even when the higher-length \(AB\) difference is nonzero at its own length. This verifies why the minimum cycle length, not the maximum, is the correct precision.

The joint index over just the separate edge constraints for this triangle is \(5^h\) at 5, \(2^{\max(h-1,0)}\) at 2, and \(7^{\max(h-2,0)}\) at 7. These agree with the exact count formula and the literal examples.

## Exact controls and scope

The standalone [`check-actual-cyclic-native-overlap.js`](check-actual-cyclic-native-overlap.js) accepts the directory of the pinned intrinsic-comparison source files. It exports the already built form and raw markings from the native checker after upstream checks and re-verifies their signed forms, raw Smith profiles, tester splitting and projected return kernel. The later cyclic replay checks modular row-membership on the **integrally projected signed native form** (16 output coordinates by unimodular column operations), identifying the actual stable input coefficients for each shared class. It is not a brute-force simultaneous integration of all literal 64-coordinate equations. The equivalence to those equations follows from the independent raw Smith, tester and supported-radical proof above. The sparse \(k_g\) and depth-2 7-adic witnesses are also checked in their actual native rows.

The cyclic controls verify 2,600 actual return-membership cases over 3- and 4-copy patterns (922 compatible, 1,678 incompatible), 100 joint modular image indices, 54 hostile single-edge checks, and four successful cases at the shorter 7-adic cycle boundary. This is a fixed-carrier higher consistency criterion, with no assertion about physical chart permutations or arbitrary carriers.
