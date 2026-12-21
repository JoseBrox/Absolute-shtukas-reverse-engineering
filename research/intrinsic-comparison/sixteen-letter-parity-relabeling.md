# A required three-parity comparison on the original sixteen letters

**A test for the full comparison, not a construction of it.** Two triples of parity observations, each using one observation from each of the three product descriptions, have the same pairwise zero-cut ranks. They must have different three-way ranks if the original local comparison is retained under the indicated physical relabelings. A separate finite balanced model fails one of these relabeling tests; this explains why its equivariance under site permutations is not sufficient.

## The physical relabelings

Write $\Omega=\mathbb F_2^4$ and let $P_{ij}=x_i+x_j$ be the parity partition of the two indicated bits. Select one edge from each of $12|34$, $13|24$, $14|23$. Any two selected edges meet, so the eight possibilities are the four three-edge stars and four triangles. Up to permutation of the sites they are
$$
(P_{12},P_{13},P_{14})\quad\text{and}\quad(P_{12},P_{13},P_{23}).
$$
The linear bijection $(x_1,x_1+x_2,x_1+x_3,x_1+x_4)$ sends the star observations to three independent coordinate bits. For the triangle use $(x_1+x_2,x_1+x_3,x_1,x_4)$. Its three observations become the two bits of a **single four-letter factor** and their parity, since $P_{23}=P_{12}+P_{13}$. These are bijections of the original physical words, not permutations of an auxiliary list of flags. All pairs in both triples are two independent bits as partitions; their individual zero-cut rank is $1/2$, their pair intersection rank $1/4$, and their pair sum rank $3/4$ under the original pair comparison.

## The required limiting ranks

Put $H=\log2$. In the [local comparison on a four-letter factor](alphabet-descent.md#2-arithmetic-realization-in-a-chart) the three balanced scores are $\sqrt{H/2}(G+T_i)$ with the same discrete score $\sqrt{2H}\,G$. Conditional on $G=\Phi^{-1}(v)$, the upper cut at threshold $t_i$ has rank
$$
f_i(v)=\Phi\left(\Phi^{-1}(v)-\sqrt{2/H}\,t_i\right),
$$
where $\Phi$ is the standard normal distribution function. By [the conditional rank formula in CP120-S](shift-flags.md#3-tensor-packets-and-the-rank-theorem), the rank of the sum of the three cuts in that conditional scalar row is $\min(1,\sum_i f_i(v))$ over $\mathbb Q$ and every residue field. Integrate over the uniform quantile $v$. At zero thresholds the triangle sum consequently has normalized rank
$$
\int_0^1\min(1,3v)\,dv=5/6,
$$
whereas the star sum in the independently split coordinate bits has rank $1-(1/2)^3=7/8$. The difference is $1/24$ despite pairwise agreement. In the actual target comparisons the normalized image lengths modulo $p^h$ are $5h/6$ and $7h/8$: at each fixed $p,h$ the stage lengths lie between $h$ times the residue rank and $h$ times the rational rank, and the two normalized ranks have the same limit in each target.

### A necessary upper bound from the discrete score alone

There is a stronger constraint on any proposed replacement. Suppose it retains the **same marked discrete quotient** $D$ of the two independent parities of the triangle and the original pair law of $D$ with each of the three balanced observations. Let $A_i$ be the three upper cuts and $Z$ the upper cut of $D$ with lower mass $u$. Quotienting by $Z$ gives
$$
r(A_1+A_2+A_3)
 \le r(Z)+\sum_i \bigl(r(A_i)-r(A_i\cap Z)\bigr)
 = 1-u+\int_0^u\sum_i f_i(v)\,dv .
$$
For finite thresholds, the sum of the conditional ranks increases from zero to three. Choose $u$ where it equals one. This gives exactly the preceding integral as an **upper bound**, even without the CP120-S joint flag realization. At zero, $u=1/3$ and the upper bound is $5/6$. Thus changing only the joint triple law cannot make the triangle behave like the star while retaining these three comparable pair laws on one common $D$. This statement assumes those pair laws; it is not a no-go result for all redesigned local data.

The same quotient estimate gives a criterion for attaining the upper bound. At the optimizing cut, equality requires both the missing part $Z/(Z\cap\sum_i A_i)$ and the kernel of $\bigoplus_i(A_i+Z)/Z\to (\sum_i A_i+Z)/Z$ to have normalized rank zero. The dual elementary estimate inside a high discrete cut gives
$$
r(A_1\cap A_2\cap A_3)\ \ge\ \int_0^1\left(\sum_i f_i(v)-2\right)_+\,dv.
$$
Indeed, bound the codimension of the intersection inside $Z$ by the sum of the three individual codimensions there, then choose $u$ where $\sum_i f_i(u)=2$. At zero the lower bound is $1/6$. Together with the pair ranks and the upper bound $5/6$, it gives a normalized distributivity defect
$$
r\bigl(A_1\cap(A_2+A_3)\bigr)-r\bigl((A_1\cap A_2)+(A_1\cap A_3)\bigr)\ \ge\ 1/12.
$$
For the independent star the corresponding defect is zero. None of these inequalities introduces an independently chosen copy of the discrete quotient.

The upper bound need not be an equality from those pair laws alone. For example, on a rank-two block indexed by $x$ uniformly in $(0,1/2)$, put the three top lines at the two axes and the diagonal. A flag at mass $v$ has zero, its top line or the entire block according as it has passed neither, one or both of the levels $x,1-x$. Each pair splits integrally in opposite orders, so its overlap has the prescribed value $(v+w-1)_+$. With a common independent $G$ and $v=\Phi(G)$, all three comparable pair laws with $D$ are retained, but the sum of the three flags has block-averaged rank $\min(1,2v)$ and total rank $3/4$. This is a local example separating an upper bound from an exact prescribed triple law; it is not a full alphabet model.

## Why the two-level integral model is a different test

The [finite balanced model of CP139](cyclotomic-balanced-bit-atlas.md) uses the bit scores $-1,1$. For the triangle graph on the original labels its top parity sum has 12 unit Smith factors and two factors of two on 16 coordinates. The star graph has 14 unit factors. But the **relabeled** triangle target in that same finite model is the sum of two bit tops and the parity top on their edge. The parity top is contained in the sum of those two coordinate bit tops: in the high-high fiber it is a coordinate, in the middle fiber it is the line spanned by the sum of the two high/low coordinates, and in the low-low fiber it is zero. Thus the target has just 12 unit factors.

At odd primes the finite triangle graph and its target differ by normalized image length $h/8$ modulo $p^h$. At the prime two the graph length is $(14h-2)/16$, while the target length is $12h/16$. They agree at depth one and differ by $(h-1)/8$ thereafter. This does not invalidate the proved site-permutation symmetry of the finite model. It shows why it cannot be used unchanged to infer this nonlinear physical comparison, and why the Gaussian limiting target $5/6$ must not be read off from its 16-coordinate Smith factors.


## A complementary projection must carry its complementary partition

There is another exact test of the same physical operations. In the native chart on sites 1 and 2, let $X$ and $Y$ be the actual positive and negative literal bit-1 cuts in the shared bit lattice, and let $\Pi$ be projection onto $X$ along $Y$. This is a map on the two actual summands, not an arbitrary complement of $X$. Write $P$ for the upper zero cut of parity $P_{12}$. Then the normalized rank of $P\stackrel{\Pi}{\longrightarrow} E/P$ is $1/4$. The same rank holds in every residue field, and the normalized image length modulo $p^a$ is $a/4$ at every fixed depth in the limit.

Here the negative cut is essential. On the two-site factor its signed score is $B_2-D_{12}$, the complementary bit partition minus the discrete score, not a second copy of the positive first color. Condition on the native common center $G$ and write $v=\Phi(G)$. The upper bit and parity cuts have masses $v$ and are opposite colors. The complementary cut has mass $1-v$, from the second coordinate color against center $-G$, and is likewise opposite to parity. Thus the intersections with $P$ have conditional ranks $(2v-1)_+$ and zero respectively. The kernel of the map to $E/P$ is $(P\cap X)+(P\cap Y)$, which gives conditional leakage $v-(2v-1)_+$. Its integral over uniform $v$ is $1/4$. The [shared-bit comparison](common-bit-atlas.md) uses actual complementary coordinate spans and identifies these signed endpoints with their limiting readings. The fixed-depth statement follows by squeezing the image length between $a$ times residue and rational rank.

Under the physical linear change $y_1=x_1$, $y_2=x_1+x_2$, with the other bits fixed, the observed parity becomes the literal second-bit cut. But the complementary partition of the signed original path, generated by $x_2,x_3,x_4$, becomes the partition generated by $y_1+y_2,y_3,y_4$. Its signed score on the first pair is parity minus the discrete score. Thus the transported map is projection onto the first upper bit **along that carried complementary cut**. In the native three-color comparison this merely exchanges the old parity and second coordinate colors, so the leakage remains $1/4$. If one silently replaces the carried complement by the literal lower cut of the first new bit, the resulting projection preserves the now separate second-bit subspace and has zero leakage. This computes a different map. It is not a contradiction to descent for the full marked list. It tests a proposed identification that would make complementary choices independent of physical relabeling, and does not assert an exact finite-stage global automorphism of the atlas.

For a finite illustration, let $X=\langle e_1\rangle$, $Y=\langle e_2\rangle$, and $P=\langle e_1+e_2\rangle$ in $\mathbb Z^2$. The unimodular map $e_1\mapsto-e_1$, $e_2\mapsto e_1+e_2$ fixes $X$ and sends $P$ to $\langle e_2\rangle$. The carried projection is $(a,b)\mapsto(a-b,0)$ and still has a unit leakage. The projection obtained instead by resetting the complementary line to $\langle e_2\rangle$ has none. In particular one cannot drop the complementary name from the transported list and then regard the old projection as determined by the remaining upper cut.

The [exact replay](../../computations/check_sixteen_letter_parity_relabeling.js) checks the physical bijections and all eight triples, with the finite image lengths at primes 2 and 3. The limiting statements use the cited rank theorem or the discrete-quotient inequality, not the finite replay. No unbalanced flag, total arithmetic/real estimate, or full mixed comparison is obtained from this test.
