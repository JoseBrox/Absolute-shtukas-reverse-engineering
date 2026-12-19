# A finite box height for the linear budget

**Proved and independently reviewed on standard integral packet stages.** The weighted coordinate $\ell^1$ norm of the primitive annihilator wedge satisfies the CP111-D projection, graph and column inequalities for $\gamma=1$, with the actual raw lattice indices. It fails the $\gamma=2$ budget and does not give the native limiting marked height.

## The finite-stage model

At stage size $b$, let $P(S)$ be the lattice of integral covectors annihilating the rational mark $S$. This lattice is primitive. For positive row prices $t_i$, assign each coordinate covector in row $i$ weight $t_i$; the weight of an exterior coordinate is the product of its coordinate weights. Set
$$
h_1(S;t)=b^{-1}\log\|u_{P(S)}\|_{1,t}
$$
where $u_{P(S)}$ is a primitive top wedge of an integral basis, up to sign. This is a Plücker-norm definition, not an identification with a quotient volume in a Banach norm. Disjoint direct sums multiply the wedge norms. At unit prices the norm is at least one, and scaling all prices gives the prescribed change by normalized codimension.

### Projection with its original index

Write $K=S\cap X$ and $A=\pi_Y S$ for a row split $X\oplus Y$. The projection of $P(S)$ to the dual $X$ rows has kernel $P(A)$ and lies with finite index in $P(K)$. To identify the index, write $S/K$ as the graph of $\phi:A\to X/K$. Its original defect $L_A/\pi_Y L_S$ pairs with the dual projection defect $P(K)/\pi_{X^*}P(S)$ by
$$
(y,\xi)\longmapsto\xi(\phi(y))\pmod {\mathbb Z}.
$$
The left annihilator is exactly the set of integral $y$ with integral graph image modulo $L_K$; the right annihilator is exactly the set of $\xi$ for which $\xi\phi$ is integral on $L_A$. In the latter case the form extends from the primitive lattice $L_A$ to the full $Y$ lattice and supplies the annihilator lift. Thus the finite groups are dual and have the same order. In the exterior expansion of $u_{P(S)}$, the portion of highest $X^*$ degree is the wedge from this projected image times the primitive kernel wedge. Its weighted $\ell^1$ norm is a lower bound for the full norm. This proves the [CP111-D projection inequality](column-degree.md#2-a-criterion-with-two-entropy-constants) with the actual raw defect.

### Column and graph under the linear price budget

For the column $v$ and budget $t_i\ge s_i+a|v_i|$, the dual map $x\mapsto(x,v^{\mathsf T}x)$ is a contraction from weighted coordinate $\ell^1$ at $t$ to weights $(s,a)$. It contracts every exterior coordinate $\ell^1$ norm: each column basis wedge expands with norm at most the product of the column bounds. Its graph of $P(S)$ is primitive. Project this graph to the added dual row. The kernel is $P(S+vW)$, and the index of the projected image in its saturation is the original column index. Indeed the dual map is the transpose of the integral map $v:L_W\to L_{\rm ambient}/L_S$, so the same nonzero Smith factors govern the two torsion defects. The maximal added-row part of the wedge gives the box height of the kernel plus the raw index and at least $d_v(S)\log a$ from the image wedge. This is the finite column inequality for $\gamma=1$.

For the graph of a scalar matrix $g$ on $S$, the annihilator is the literal integral shear $(x,y)\mapsto(x-g^{\mathsf T}y,y)$ of $P(S)\oplus Y^*$. At target prices $(a,t)$, the weighted $\ell^1$ cost of a new output-coordinate column in row $j$ is $t_j+a\sum_i|g_{ji}|$. Exterior contraction with those column bounds gives the upper graph estimate. The projection inequality gives the lower estimate with raw $D(g,S)$ and kernel height at price $a$. That kernel height is at least $(m(S)+r(gS))\log a$ by scaling and nonnegativity at unit prices. This recovers the finite graph rule at $\gamma=1$.

## Boundaries

On the two-row antidiagonal the box height is $\log2$ at unit prices. With the column $(1,1)$, new price $3/4$, and residual prices $1/4$, the finite $\gamma=1$ column lower bound is $\log(3/2)$: the box height passes where the Euclidean height $\tfrac12\log2$ fails. This does not extend to quadratic budgets. Start at zero in three unit-price rows and add $v=(1,1,1)$, with $a=1/\sqrt3$ and all $s_i=\sqrt{2/3}$. The $\gamma=2$ budget holds exactly. The column has zero defect and rank gain one. Its primitive two-coordinate annihilator minors have absolute values 1, so the normalized new box height is $\log(3s_i^2)=\log2$. The column inequality would require $0\ge\log(2/\sqrt3)$. The same prices on the graph of the map from one full row to this diagonal make the quadratic graph inequality fail. More generally the same diagonal in $n$ rows, with $a=n^{-1/\gamma}$ and all $s_i=(1-1/n)^{1/\gamma}$, rules out every fixed $\gamma>1$ uniformly in row count: $n a s_i^{n-1}=n^{1-1/\gamma}(1-1/n)^{(n-1)/\gamma}$ eventually exceeds one. The [exact control](../../computations/check_box_packet_height.js) verifies the elementary comparisons without approximating logarithms.

Finally, coordinate Hodge complement identifies the primitive dual wedge with complementary coordinates of the primitive primal wedge. Thus $h_1\ge h_E$ at every stage and price. The already proved [divergence on allowed CP120-S half cuts](euclidean-packet-height-boundary.md#divergence-on-an-allowed-native-half-cut) applies to the box height as well. In particular these exact finite inequalities do not give the native elementary entropy bound or even a finite real limit on those cuts. They also do not imply rank-class descent. A single negligible rank graph with slope $p^b$ has box height $b^{-1}\log(1+p^b)\to\log p$ while its native fixed-depth charge vanishes. No Lean verification or replacement native height is claimed.

## A correction must see more than the marginal ranks

In two physical rows let $S_0=U\oplus0$ for a native elementary cut $U$ of rank $u$, and add the column $(1,1)$, giving $T=\{(x,y):x-y\in U\}$. Both projections of $T$ are full, with kernel $U$ and zero index. The added column has rank gain one and zero index: every lattice point splits integrally as $(x-y,0)+(y,y)$. For the box wedge, the annihilator of $T$ consists of $(\xi,-\xi)$ with $\xi$ annihilating $U$. In each wedge minor, a coordinate may be taken from either row, and selecting it twice gives a duplicate column and vanishing determinant. For every set of distinct coordinates the absolute determinant is independent of the row choices. Summing the weighted minors gives
$$
h_{\Box}(T;t_1,t_2)=h_{\Box}(U;1)+(1-u)\log(t_1+t_2).
$$

Suppose a price-independent subtraction $C$ respects direct-sum padding by the zero mark and leaves the original projection and linear-budget column rules valid. Projection at unit prices, and the column rule using new-column price $1/2$ and both residual prices $1/2$, give respectively
$$
C(T)\le C(U)+(1-u)\log2,\qquad C(T)\ge C(U)-\log2.
$$
Thus the correction must follow the divergent native cut into a mark whose **two physical marginals are full**. An additive correction depending only on those marginal ranks and normalized to vanish on the full row has $C(T)=0$ and cannot cancel the divergence on $U$. For this last obstruction, even a price-dependent marginal-profile correction vanishes on $T$ at residual prices $(1/2,1/2)$ if it preserves full-state normalization: the two have exactly the same profile. The column rule alone then bounds $C(U;1)$ by $\log2$ using zero-row padding at unit price. Neither argument rules out a correction depending on the marked differences or other internal data.

## A common adapted frame works; choosing one per row need not

On a packet whose elementary marks are all coordinate subspaces in a single adapted integral basis $B$, use $B$ as the frame in **every** physical row. The resulting box height is $h_{\Box}((B^{-1})^{\oplus n}S;t)$. Unimodularity preserves the literal indices, and the same change of basis in each row commutes with every scalar row matrix. The linear-budget rules are therefore retained. Each elementary mark has height zero at unit prices. For any fixed diagram in these marks, partition the common coordinate labels by membership in the finitely many elementary cuts. On each cell all operations are on fixed rational scalar spaces, so the normalized heights and charges are their cell-weighted sums. In particular these have limits when the cell proportions converge, as for a fixed finite set of thresholds in one native color. The finite scalar diagrams also have uniformly bounded defect exponent on each cell, so no mass escapes the fixed-modulus reading in this scope.

This does not extend by giving the two rows different CP120-S color frames. In one local box, let $B_1,B_2$ be two distinct actual color matrices. Their relative matrix $R=B_2^{-1}B_1$ is nonidentity unitriangular and hence not orthogonal. In a tensor of $k$ identical local boxes, using the first frame in one row and the second in the other sends the literal scalar diagonal to the graph of $R^{\otimes k}$. Its unit-price Euclidean height is
$$
\tfrac12\,\mathbb E\log(1+\exp(2(X_1+\cdots+X_k))),
$$
where the independent $X_i$ have the uniform law on logarithms of the local singular values, with multiplicity. Their mean is zero by unimodularity and their variance is positive. For a fixed local box the displayed expression tends to infinity by the central limit theorem: it is at least $\mathbb E(X_1+\cdots+X_k)_+$, and a positive probability of an excursion of order $\sqrt{k}$ gives the claim. Choose successively larger local boxes and phase grids, taking $k$ large enough at each stage. The shift construction allows these relative growth rates, with the prescribed harmonic or equal infinitesimal weights. Box height dominates Euclidean height. But adding the physical column $(1,1)$ to zero with prices $t=(2,2)$, new-column price $1$, and residual prices $(1,1)$ has gain one and index zero. With the linear budget this forces unit-price height at most $2\log2$ for the same diagonal. Thus a per-row adapted frame can violate the column rule even on a literal full scalar line.

A different subtraction, $h_{\Box}(S;t)-h_E(S;1)$ in the original shared coordinates, does control the elementary unit-price value: the ratio of the two wedge norms is at most the square root of the number of coordinates, giving an upper bound $H(u)/2$ on an elementary row of rank $u$. However, for the actual marked graph $S_a=\{(x,ax):x\in U\}$ with integer $a\ge2$ and elementary rank $u>0$, its corrected unit height increases relative to $U$ by
$$
u\log\frac{1+a}{\sqrt{1+a^2}}.
$$
Indeed, the two primal wedge norms gain $(1+a)^{ub}$ and $(1+a^2)^{ub/2}$ respectively by the row choices in the graph minors (primitive dual and primal wedges have the same unit-price norms). The increment is strictly less than the literal projection charge $u\log a$ onto the second row, so this subtraction violates the projection rule. None of these tests provides a height for mixed colors sharing the physical rows.

The [basis-invariant raw index obstruction](cp120-shared-frame-obstruction.md) goes further: on an allowed harmonic sequence with growing auxiliary colors, no shared integral frame can keep the heights of two fixed color cuts bounded, even if the frame is not a named color.
