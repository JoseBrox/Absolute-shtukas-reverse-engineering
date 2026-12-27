# Pair data close the three-mark coarea test on the tagged CHAIN45 units

**Absolute Shtukas · Original marked lattices.** Proof and replay by the Astra 6.2 Ultra cut-descent worker, independently verified by the real-polar worker.

Are there two actual tag placements of three compiled unit marks whose one- and two-mark quotient determinants agree, but whose three-mark determinant changes? On the fixed receiver-0 unit family of CHAIN45, with the original canonical prefix copied on every tag, the answer is no for a fixed mark roster. The same holds even if the mark roster is allowed to vary, provided the ordered, zero-padded singleton squared quotient lengths are matched through the entire canonical prefix chain. The restriction to that tagged family is essential.

## 1. The actual unit family and prefix maps

Use the [original CHAIN45 compiler][chain]. On receiver 0 the first two compiled columns are \(v_0=2P_1,v_1=2P_2\), followed by \(v_j=f_j\) for \(2\le j<48\), where \(f_0,\dots,f_{47}\) are the original primitive frame vectors in that block. Here *unit column* means compiled scale one, not Euclidean norm one. These 46 columns are the chosen basis of the kernel of evaluation on the old tester vectors inside the primitive annihilator of the stable rows. In particular every such column is silent on both the original dyadic and the original seven-primary tester families. They are actual compiler columns, not arbitrary vectors in a substitute Gram space.

Use the same finite auxiliary tag product as in the [two-mark comparison][pair]. Each tag retains one entire original array and the same original ordered prefix \(L_i=\sum_{j<i}\mathbb Zv_j\). Write \(W_i=(L_i)_{\mathbb R}\) in receiver 0 and \(\pi_i\) for its orthogonal quotient in the original word equality metric. On two distinct tags the old coefficient spaces are independent orthogonal copies. Only receiver-0 prefixes are needed: every mark considered has already entered by \(i=48\), so no comparison of metrics on different assembled receiver blocks is required.

Choose three distinct actual compiled scale-one columns, retaining their three names in order. A tag placement pre-adjoins each chosen column to its assigned physical tag before the unchanged canonical steps. If \(j<i\), its original column has already entered and that pre-adjunction is redundant. If \(j\ge i\), it independently adds a scale-one coordinate of the fixed primitive frame. Thus the original finite tester values and primitive-prefix arithmetic do not change under these placements. Between placements of the same roster, total generic ranks and total absolute prime-cap lengths agree at every prefix and every prime and depth, since the total number of still-unentered unit axes agrees. This is not a claim that the early per-tag full kernels are equal.

## 2. Why a cycle cannot change

For pre-adjoined marks that have not yet entered, let \(g_{ab}(i)=\langle \pi_i v_a,\pi_i v_b\rangle\) in one copy. If the assigned tags are \(\tau_a,\tau_b\), the actual quotient Gram entry is
\[
 G_{ab}(i)=\mathbf 1_{\tau_a=\tau_b}g_{ab}(i)
 \qquad(a\ne b);
\]
the diagonal is the original \(g_{aa}(i)\). This is an identity of the carried physical prefix maps and the independent labelled copies, not a reconstruction from a proposed metric.

The ordered singleton and pair determinants give \(G_{ab}(i)^2=G_{aa}(i)G_{bb}(i)-\det G_{\{a,b\}}(i)\). For fixed original columns, each off-diagonal entry is either zero or its **one fixed signed value** \(g_{ab}(i)\). If that signed value is zero, the placement on that pair is immaterial. If it is nonzero, the recovered square determines whether the entry is present. Hence matching pair data force the same entire live Gram matrix, not just its unoriented edge magnitudes. In particular there is no independent sign choice for a nonzero triangle. Even if an orientation sign is allowed for each added line independently, it just conjugates the Gram matrix by a diagonal sign matrix and leaves the cycle product unchanged.

If instead the compared configurations start with different choices among the same compiled unit family, matching **whole ordered singleton squared quotient lengths**, including the zeros after entry, first identifies each mark. This is not the coarea correction of a live singleton with empty determinant convention \(1\). The squared quotient length of \(v_j\) is strictly positive in every prefix \(i\le j\), by exact independence of the original compiled columns, and zero in every prefix \(i\ge j+1\). This unique birth identifies \(j\) in the fixed compiler. At no point do we infer the identity of two different chosen columns from diagonals at one isolated prefix. After matching their births, the preceding cross argument applies.

The squared covolume of an enlarged prefix divided by the squared covolume of its old prefix is the determinant of its live projected Gram, by the original integral generators and orthogonal quotient. Use the empty determinant \(1\) when no marks remain. The ratio of these corrections at successive prefixes gives the squared ordered coarea correction. It follows that matching the ordered singleton and pair data along the fixed chain force the same ordered joint coarea in this family.

## 3. A literal nonzero-cycle control

The actual compiled points are \(v_{12}=e_{95}\), \(v_3=e_{102}\), and \(v_2=e_{103}\) in zero-based global coordinates. Keep them in that order. At prefix \(i=2\), the original two columns are
\[
 2(e_{95}+e_{103}-e_{111}),\qquad 2(e_{102}+e_{103}-e_{104}).
\]
Using the original word dots and quotienting by this actual prefix, the Gram of the three points in a single tag is
\[
 \frac18\begin{pmatrix}5&1&-2\\1&5&-2\\-2&-2&4\end{pmatrix}.
\]
Thus this example has a genuine nonzero crossed triangle: its product of signed off-diagonal entries is \(1/128\). The actual placements on two tags, with the columns labelled \(a,b,c\) in the fixed order above, give the following squared Gram determinants. Interchanging both tag values gives the same row of the table, not a new sign operation.

| Placement | \(ab\) | \(ac\) | \(bc\) | \(abc\) |
|---|---:|---:|---:|---:|
| All together | \(3/8\) | \(1/4\) | \(1/4\) | \(1/8\) |
| \(a\) on the other tag | \(25/64\) | \(5/16\) | \(1/4\) | \(5/32\) |
| \(b\) on the other tag | \(25/64\) | \(1/4\) | \(5/16\) | \(5/32\) |
| \(c\) on the other tag | \(3/8\) | \(5/16\) | \(5/16\) | \(3/16\) |

All singleton diagonals here are \(5/8,5/8,1/2\), but no table row with different joint determinant has the same ordered pair data. The [exact replay][replay] checks the full extracted receiver compiler, its 46 silent unit columns, and all eight literal tag allocations. It uses ordinary integer Gram determinants on the original raw coordinates and checks 384 actual finite cap lengths at \(2,7\). The [expected output][receipt] records the results. This does not claim that arbitrary inner products admit no sign-cycle ambiguity, nor infer a real metric from the prime testers in the full chart or in a supplied Lean model.

[chain]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf021d6e346b4248b2e3e91bc2ca3f2be8f56cf/research/foundations-rebuild/a-native-column-chain-for-the-Alpoge-comparison45.md#L7-L35
[pair]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf021d6e346b4248b2e3e91bc2ca3f2be8f56cf/research/foundations-rebuild/one-crossed-reading-for-joint-coarea-on-the-original-469-word-chain.md
[replay]: ../../computations/support/check-chain45-three-mark-control.js
[receipt]: ../../computations/support/check-chain45-three-mark-control-output.txt
