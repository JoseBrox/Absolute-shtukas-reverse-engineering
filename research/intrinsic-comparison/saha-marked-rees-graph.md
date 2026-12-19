# A finite Rees reading of a marked integral graph

This is a finite comparison prompted by [Saha's reading note](saha-adelic-height-note-audit.md), especially p. 4, and the [pinned Sernau local pairing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L279-L292). It generalizes the ordinary single-depth check of the note to separately marked input and output depths, with an actual native word matrix. It does not construct an integral form of the source Gaussian model or identify its limiting height with a finite receiver.

## The exact marked degree gain

Let $O$ be a discrete valuation ring with uniformizer $\pi$, fraction field $K$, and normalized valuation $v(\pi)=1$. Take an ordinary integral matrix $M:O^s\to O^r$ in **labelled** bases. Its rational graph $\Gamma_M$ in $K^s\oplus K^r$ has old intersection lattice given by $x\in O^s$. Move the ambient lattice by the diagonal Rees weights $\mathbf n=(n_j)$ on the source and $\mathbf m=(m_i)$ on the target, with all weights nonnegative integers. The new graph points are those with
$$
 x_j\in\pi^{-n_j}O,\qquad (Mx)_i\in\pi^{-m_i}O .
$$
Let $P_{\mathbf n,\mathbf m}$ be the lattice of such $x$, and put $J_M(\mathbf n,\mathbf m)=\ell_O(P_{\mathbf n,\mathbf m}/O^s)$. This is precisely the finite relative length on the indicator of the graph under the given moving lattice, before dividing by the ambient coefficient rank if the application requires normalized dimension, and before multiplying by the prime's logarithmic norm.

The matrix
$$
 T=\begin{bmatrix}\operatorname{diag}(\pi^{n_j})\\
                   \operatorname{diag}(\pi^{m_i})M\end{bmatrix}
$$
has full column rank and $P_{\mathbf n,\mathbf m}=T^{-1}(O^{s+r})$. Integral Smith reduction of $T$ identifies this finite enlargement with the saturation quotient of its image. In particular its length is the valuation of the top determinantal divisor of $T$. Expanding along selected top coordinate rows gives the following label-sensitive formula:
$$
 J_M(\mathbf n,\mathbf m)=
 \min_{\substack{R\subseteq[1,r],\ C\subseteq[1,s]\\|R|=|C|}}
 \left(v(\det M_{R,C})+\sum_{j\notin C}n_j+\sum_{i\in R}m_i\right).
$$
Here $v(0)=+\infty$ and the empty minor is one. The empty minor ensures the minimum is finite, including for the zero matrix; if $s=0$ the gain is zero. This argument uses no choice of compatible Smith bases for unequal depths. It retains the labelled finite subgroup as well: for $N\ge \max(\mathbf n,\mathbf m)$ substitute $x=\pi^{-N}y$ and solve the displayed linear conditions on $y$ modulo $\pi^N$. The integer length alone does not recover the residue maps.

For a fixed finite set of rational primes, choose one integer stack by replacing each $\pi^{n_j}$ and $\pi^{m_i}$ by the product of the prescribed powers of the corresponding rational primes. The factors from other primes are row units locally. Outside this set the top diagonal block is a unit. Thus these are simultaneous readings of one integral matrix, not a prime-dependent change of the underlying chart.

The same computation for an actual rational subspace $A$ uses a primitive basis matrix $B$ of $A\cap O^s$ and the stack $[\operatorname{diag}(\pi^{\mathbf n})B;\operatorname{diag}(\pi^{\mathbf m})MB]$. Its full minors now have size $\dim A$. Integral saturation identifies their loss with the enlargement of the actual graph on $A$; it does not determine the action on the rest of $K^s$. At zero weights the stacked image is primitive because the source block is $B$. Substituting a nonprimitive generator, for example $B=(\pi)$ on a line, would instead charge an artificial unit of length before any move.

With all source depths equal to $n$ and all output weights equal to $m$, Smith reduction of $M$ now respects the scalar depth lattices. If its positive-rank Smith valuations are $a_i$, counted including zeros, then
$$
 J_M(n\mathbf1,m\mathbf1)=n\dim_K\ker M+\sum_i\min(n,m+a_i).
$$
Subtracting $n\dim_K\ker M$ at $m=0$ gives precisely the ordinary uniform truncated index. This subtraction is an equality of lengths (or normalized first derivatives), not a subtraction of two logarithmic losses at arbitrary positive scale. At a rational prime in the ordinary $\mathbb Q$ setting, apply the [two-site Smith derivative of OpenAI's matrix formula](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/paper.pdf) to the **stacked matrix $T$**, not $M$: for $s>0$ the derivative multiplied by $s$ gives $(\log p)J_M$. This is the same scalar-to-length step as [CP108](witt-placed-loss.md), now on the actual matrix for both families of depth marks.

## What unequal depths remember

There is a second, useful reading: to select a labelled submatrix $M_{R,C}$, permit source depth $N$ on exactly $C$ and output depth $N$ off $R$, with the other weights zero. The only possible nonintegral source coordinates then lie in $C$. Writing their fractional parts as $\pi^{-N}z$ gives the exact kernel of $M_{R,C}$ modulo $\pi^N$, with the labels still on the selected coordinates. The length is $\sum_{i=1}^{|C|}\min(N,a_i(M_{R,C}))$, counting invisible source directions as $a_i=+\infty$. Consecutive differences recover the entire labelled Smith list of each selected submatrix, not only its determinant valuation when square. This does not recover the residue transition maps from their lengths.

The complete function $J_M$ recovers the valuations of **every labelled square minor**, including which are zero. To test $M_{R,C}$, give weight zero to the bottom rows $R$ and the top rows indexed by the complement of $C$, and weight $h$ to the others. The particular stack minor has no additive price; every other top minor pays at least $h$. As $h$ tends to infinity the gain converges to $v(\det M_{R,C})$, or diverges if that minor vanishes. Conversely the labelled minor valuations determine the whole function. This is data richer than ordinary Smith exponents, but not the complete marked receiver. For example, two unit-valued column entries of $(1,1)^t$ and $(1,2)^t$ over $\mathbb Z_3$ have identical index functions, but the graph residues over $\mathbb F_3$ differ as fixed labelled lines.

## The actual clipped image is a subtraction of three graph readings

For a rational input space $A\subseteq K^s$ and its actual image $MA$, write $L_X=X\cap O^d$ in the relevant ambient dimension, $I=L_{MA}$. Let $S=\bigoplus_j\pi^{a_j}O$ and $U=\bigoplus_i\pi^{b_i}O$ be *smaller* coordinate lattices for the source and output, respectively. Their literal marked comparison is
$$
 E= (I+U)/(M(A\cap S)+U).
$$
For an integral move let $b(1_X,E')$ mean the signed local pairing on the indicator filtration, i.e. $-\ell(L_X/(X\cap E'))$ for a smaller lattice $E'$. There is an exact sequence
$$
 \frac{\Gamma_{M|A}\cap(S\oplus O^r)}{\Gamma_{M|A}\cap(S\oplus U)}
 \longrightarrow \frac{I}{I\cap U}\longrightarrow E\longrightarrow 0
$$
with the first arrow injective, by target projection. Also the first numerator has index in the old graph equal to $\ell(L_A/(A\cap S))$. Consequently
$$
 \ell(E)=b(1_{\Gamma_{M|A}},S\oplus U)-b(1_A,S)-b(1_{MA},U).
$$
The last term uses the saturated target $I$, not the raw image. This is a finite identity with the named source, target and graph in their actual ambient spaces. It does not assert that three unrelated coordinate moves can be inserted as one homogeneous local term in the abstract model. For full $A$ and uniform output truncation with the source unchanged, $E$ is the usual clipped saturation defect.

For full $A$ and full-row-rank $M$, $I=O^r$; the exact length of $E$ is the least valuation of a top minor of the augmented matrix $[M\,\mathrm{diag}(\pi^{\mathbf a})\mid\mathrm{diag}(\pi^{\mathbf b})]$. This follows by the same Smith argument. Compare this with the stacked matrix for graph enlargement: the same inputs can give different numerical lengths unless the stated source and target contributions are included.

## An actual carried and frozen distinction

Use [CP403's actual upper four-word square](upper-four-word-cycle-prime.md) on $01,12,23,30$, with rows $y_i=d_i x_i+x_{i+1}$ and $d=(2,2,2,1)$. Here $x_i$ is the actual integral source aggregate at site $i$, realizable on one ordered tag per origin as in CP403; it is not assumed to be a newly visible singleton. Carry by the physical permutation $(12)$. In both arrays, the unchanged unordered word $12$ has two entries, with weights $2$ and $1$ swapped between the named source sites $1$ and $2$. At $p=2$, allow source $1$ to move by depth $n\ge1$, keep the other sources integral, require output $12$ integral, and give every other output weight at least $n$. On the original graph the enlargement has length one; on the carried graph **with the old source name frozen** its length is zero, because that coefficient is now a unit. Carry the cap to source $2$ instead and length one is restored. The equal-cap Smith laws are the same in both arrays, since the whole labelled matrix was merely permuted. The distinction is on a named existing matrix, not a basis change chosen to diagonalize the caps.

At $p=7$ and unshifted target, the uniform nonzero effect is one layer. The unique nonzero mod-seven kernel direction has all source coordinates nonzero. Thus raising all four source caps to at least one displays the layer, but keeping any one source integral removes it even if the other three caps are raised arbitrarily. This agrees with the actual old Smith list $(1,1,1,7)$ and locates the common lift that the scalar depth forgets.

For a second, strictly positive cutoff control on the same square, cap sources $(x_0,x_1)$ at depth two and $(x_2,x_3)$ at depth one. Cap two output words at depth two and the other two at depth one. After removing the common $\pi$ factor, the extra target loss is two minus the residue rank of the two depth-two output rows against columns $(2,3)$. Those four row fragments in physical order are $(0,0),(1,0),(2,1),(0,1)$. For the high words $(12,23)$ the total marked length is four at every prime, while $(23,30)$ gives five at $2$ and four at $3$ and $7$. This uses the same $M$ and the same multiset of strictly positive source and target caps. In particular even a good prime for the unweighted determinant can detect a marked proper minor.

For that same $M$, all proper nonzero minors are powers of two up to sign, and every three-row, three-column minor is nonzero (unit matching along the path left after deleting a row and a column). At an odd prime the only exceptional term of the augmented determinant minimum is the full $M$ term, with valuation $\sum a_j+v(7)$. A proper term has price at least $\sum a_j+d(\min b_i-\max a_j)$, where $d$ is the number of omitted source columns, and the one-column omission with maximal $a_j$ and one-row omission with minimal $b_i$ is attainable. Thus, relative to the same unit-minor profile with $v(7)=0$, the extra prime-seven term is exactly
$$
     \min\{v(7),(\min_i b_i-\max_j a_j)_+\}.
$$
At $7$ itself the extra digit is visible if and only if **every output depth exceeds every source depth**. This criterion is for the full marked relation on the named positive square with its four source and target axes, not a scalar observation on arbitrary charts.

Conversely, no family of scalar output-only caps identifies the labelled residue image by itself. The actual positive patterns $d=(2,2,2,1)$ and $d'=(1,2,2,2)$ on the same word order have identical output-only capped lengths at every prime and every vector of caps: zero off $7$, and $\min(1,\min b_i)$ at $7$, by the same formula with $a_j=0$. But $y=(0,0,1,1)$ is a column of the first image, and its residue fails the second image whenever all four output depths are positive at $7$. In the second image the exact modular row is $(-8,4,-2,1)$, giving $-1$ on that vector. One must carry the actual marked correspondence rather than extrapolate from scalar heights.

## A direct marked lift criterion on the odd-prime square

The length calculation does not specify which readings lift. On the same cyclic $M$, take an odd-prime DVR and prescribe source $x_i$ modulo $\pi^{a_i}$ and target $y_i$ modulo $\pi^{b_i}$. Cut one edge $m$ of minimum cap $b_*=b_m$ and root the remaining path at $r=m+1$ cyclically. Use target representatives and set $\alpha_r=1,\ \beta_r=0$. Along the other three edges set $\alpha_{i+1}=-d_i\alpha_i$, $\beta_{i+1}=y_i-d_i\beta_i$. All $\alpha_i$ are units. Writing $x_i=\alpha_i v_i+\beta_i$ turns those three congruences into equality of the adjacent $v_i$'s at their specified depths. Through depth $b_*$ they are all equal. The omitted equation is therefore $-7v_r\equiv y_m-d_m\beta_m\pmod{\pi^{b_*}}$. It imposes a divisibility test by $\pi^{\min(b_*,v(7))}$ and, when $b_*>v(7)$, an additional anchor for $v_r$ through depth $b_*-v(7)$.

Include the source anchors obtained from the specified $x_i$ by the same affine substitutions. A lift exists exactly when the divisibility test holds and every two anchors agree at the minimum of their two depths and the depths of the path edges between them. To prove sufficiency, choose one digit at a time in each connected component of the path remaining at that digit; the components only refine, and the retained anchors agree there. This is a label-preserving decoder for this actual square, not a consequence of knowing the cardinality of its image. At the dyadic prime the coefficients $2$ are not all units, so use the graph constraints instead of this path normalization.

These are ordinary finite lattices on the actual word records. On a fixed graph, bounded valuations contribute vanishing normalized slope under simultaneous growth of all factorial-scale depth parameters with the same signs; for moving graphs the rate of the labelled minor valuations matters. The source supplies a cone and limit comparison; this finite calculation gives a concrete compatibility target, not a proof that the project realizes that cone.

[Exact controls](../../computations/check_saha_marked_rees_graph.py).
