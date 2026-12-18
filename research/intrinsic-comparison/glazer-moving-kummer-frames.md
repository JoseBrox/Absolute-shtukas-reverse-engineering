# Moving algebraic rows and one-step Kummer gauges

**Status.** A restricted bridge from the project’s integral matrix language to auxiliary estimates in Glazer’s *Primitive Recursive Schanuel*. This verifies selected complex and integral frame estimates, and identifies where point-height control cannot prove a simultaneous dormant-frame bound. It does **not** construct Proposition U’s measurements or prove the primitive-recursive Schanuel theorem.

**Provenance.** The edition used is [v1.0.0, commit f85acaa66a368c350b9083ea1793fdc5fc294115](https://github.com/elliotglazer/astra-6-3-math/tree/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph); its manuscript SHA-256 is 7c1efc131171eb39159f5b874516e597a1581bb73b8d4954b64fa7f533b403d7. The source’s comparison and point budget are in [lines 1044–1162](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1044-L1162). In particular, the residue rule separately requires a unimodular adaptation of the rational subspace, a simultaneous active-frame bound of $\exp(O_I(k^\beta))$, and a simultaneous dormant-frame bound of $k^{O_I(1)}$. Boundedness of the underlying Hodge gauge is not a substitute for the last condition. Here $I$ is the source’s cut of controlled sizes, a margin has itself and its reciprocal bounded in $I$, and $k^{o_I(1)}$ denotes a subpower bound in its sense.

## 1. Selecting embeddings for moving algebraic rows

Fix $I$-bounded rational matrix templates, including a bounded number of algebraic flags and subspaces per call. At each call centre $b$ in a common number field $K$, the entries come from the prescribed rational expressions of $b$ with nonzero denominators. Rank comparisons over $K$ are exact. For each individual subspace $S$ and decreasing flag $F$, construct a common frame over $K$: choose bases progressively for $S\cap F^j$, choose bases for the successive images of $F^j$ in $E/S$, and lift each new quotient basis vector from the relevant $F^j$. Used together, these vectors make both $S$ and all $F^j$ coordinate. Use a fixed pivot order, so all choices of nonzero pivots are arithmetical and independent of the complex embedding. This does not produce one common frame for unrelated subspaces, and the $K$-linear frame need not be an integral lattice basis.

Cramer’s rule and finite elimination show that the entries of this frame and its inverse have joint affine logarithmic Weil height at most $C_I(1+h(b))$. Indeed, after $L$ field operations, the individual height is at most $2^L(1+h(b)+C)$ for a template constant $C$, using $h(x\pm y)\le h(x)+h(y)+\log 2$, the product bound and $h(x^{-1})=h(x)$. Sum over the bounded number of entries. The same reasoning allows further specified nonzero minors and denominators to be included in the ledger. Heights are absolute: no factor $[K:\mathbf Q]$ occurs.

This calculation applies to the source’s **relative** Taylor rows at algebraic centres, not to the unrestricted transcendental logarithms. In [lines 2231–2256](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2231-L2256), after replacing the original row by the relative comparison, the factors $c(W(S))c(W(b))^{-1}$ give logarithm differences. The jet of order $m$ of such a difference is
$$
 \log W_i(S)-\log W_i(b)
 \equiv \sum_{j=1}^{m-1}\frac{(-1)^{j+1}}{j}
       \left(\frac{W_i(S)}{W_i(b)}-1\right)^j
       \pmod{\mathfrak m_b^m}.
$$
Thus its Taylor coefficients are rational expressions at $b$, with no absolute logarithm or choice of an additive branch. The truncated products and matrix operations remain in the prescribed bounded template.

For a frame $C_b$, the mean over complex embeddings of $\log^+\|\sigma C_b\|+\log^+\|(\sigma C_b)^{-1}\|$ is at most $C_I(1+h(b))$: the operator norm is bounded by the largest entry times a dimension constant, and the archimedean mean of the positive logs is bounded by the joint affine height. Also include the terms $|\log|\sigma W_i||$ for the torus endpoints, whose means are at most $2h(W_i)$ by the product formula. Sum the resulting nonnegative terms over distinct calls and the bounded tests per call. Repeated block copies do not increase the operator norm of their direct sum.

Let the prescribed packets have mass at least $\delta$ (relative to all embeddings), and suppose the U point budget holds:
$$
 1+\log k+\sum_{\text{distinct calls}}\bigl(1+\log k+h(b)\bigr)
 \le \delta k^{1-8\lambda},\qquad 0<\lambda<1/100.
$$
At threshold $R=k^{1-4\lambda}$, Markov’s inequality shows that the total bad mass is at most $C_I\delta k^{-4\lambda}<\delta$ for sufficiently large $k$ in the cut. Thus every packet has an embedding at which all the algebraic frames and inverses have norm at most $\exp(O_I(R))$, and every endpoint log-modulus is at most $R$. This is inside the source’s $\exp(O_I(k^\beta))$ regime for $\beta>1-2\lambda$. It still supplies no match between measurement sizes in different packets. Passing to a further field only repeats the averages.

A useful variant allows a subpower number of candidate **marking variants** per call if the same template bounds apply and their additional coefficient heights are $O_I(\log k)$. Apply the calculation to every candidate in advance. The extra factor $k^{o_I(1)}$ in the Markov bound is absorbed by $k^{4\lambda}$. The good embedding then gives the bounds for whichever of these marked variants is actually realized.

### Movement inside a rank locus

Include a nonzero rank-$r$ minor of a raw row matrix $A(b)$ and the needed rational denominators in the same ledger. After selecting an embedding, the smallest nonzero singular value is at least $\exp(-O_I(R))$: the minor has modulus at least $\exp(-O_I(R))$, and its modulus is bounded above by the product of the largest $r$ singular values. On a suitably small disk of radius $\exp(-C_I R)$ about $b$, the rational rows have derivatives at most $\exp(O_I(R))$, by the bounds on the numerators, denominators and their ratios. If $b'$ lies in this disk on the **same rank locus**, then
$$
  \|P_{\ker A(b')}-P_{\ker A(b)}\|
    \le 3\exp(O_I(R))\,\|b'-b\|.
$$
Indeed, the one-sided kernel distance is bounded by the operator perturbation divided by the smallest nonzero singular value; Weyl’s singular-value bound gives the reverse estimate for sufficiently small perturbation. The bound applies at the source’s much smaller sheet displacement, of order $\exp(-k\log k/3)$. A nonzero pivot by itself prevents rank drop, not rank increase. For the source’s augmented raw jet rows, where the $J_0$ or loop columns explicitly give full jet rank ([lines 2238–2243 and 2260–2266](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2238-L2266)), upward rank is impossible in the fixed ambient chart. The assertion does not automatically extend to projected kernels or later intersections.

The source also uses an exact right transport $1+E$ of the whole active flag with $\|E\|<1/2$. Orthogonal projections then differ by at most $4\|E\|$: compare the distances in both directions using $\|(1+E)^{-1}\|\le 2$. This does not require singular-value estimates, but it does not imply continuity of induced flags on a fixed subspace. For $S=F=\operatorname{span}(e_1)$, the perturbed $F'=\operatorname{span}(e_1+\varepsilon e_2)$ has $F'\cap S=0$ for every $\varepsilon\ne0$. This simple obstruction applies independently of the metric size of $\varepsilon$.

## 2. Kummer gauges, exact relation frames and volumes

In the source’s path marking, $\theta=2\pi i$, the shared loop is $a_0$, and in the path basis $p_i$ the Hodge step $G^0$ is spanned by $p_i-(\log W_i/\theta)a_0$. The loop has Hodge index $-1$. The real splitting takes the real parts of those coefficients; the weight grades $0,-2$ have respective gauge factors $1,k^{-1}$. See [lines 2159–2181](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2159-L2181). At the embeddings of §1, the bounded-angle logarithms have size $O_I(R+1)$. Additional path integers are assumed to be bounded as in the source markings (a polynomial bound suffices for this assertion). The elementary splitting shear has inverse obtained by reversing its sign. Both norms are bounded by $1+O_I(\|\log W/\theta\|)$, and the weight scaling costs at most a factor $k$ in either direction. Bounded symmetric powers and the chosen monomial bases preserve $k^{O_I(1)}$ bounds, and orthogonal sums preserve the maximum norm. This proves the basic two-way Hodge gauge bound in this restricted chart.

For ordinary simultaneous Hodge frames write $G^0=\operatorname{graph}(-c)$, $c=\log W/\theta$, over the path coordinates. A full **complex** shear makes $G^0$ horizontal; this shear is used for flags, distinct from the real splitting defining the gauge. If a rational $S$ contains the loop the complex shear preserves $S_\mathbf C$. If $S_\mathbf C\subseteq G^0$ it carries $S_\mathbf C$ into the horizontal space. Orthonormal completion then gives the simultaneous complex frame over these subspaces with polynomial norm and inverse.

For the actual monomial substitution relation in the source ([lines 2266–2290](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2266-L2290)), the row for $y\,2^{-e}S^{-v}=1$ has $y$-coordinate $1$ and an integral loop coefficient
$$
 -(\log y-e\log 2-\textstyle\sum_i v_i\log S_i)/\theta .
$$
Exact multiplicative equality makes the numerator an integral period. The bounded-angle branches and the permitted subpower branch offsets bound the loop coefficient by a subpower if $e,v_i$ are subpower. If $u$ is this complete integer vector and $e_y$ its distinguished coordinate vector, then
$$
 B=1+(u-e_y)e_y^{\mathsf t},\qquad
 B^{-1}=1-(u-e_y)e_y^{\mathsf t}
$$
are integral unimodular, because the correction has square zero; they send the $y$-axis to the relation line with the same subpower bound in both directions. Exactness also places this line in $G^0$. For the active algebraic relative rows one may include the subpower list of possible loop coefficients in the marking-variant ledger in §1 and select embeddings good for all candidates. This supplies the three frame bounds on these scoped relation lines, conditional on the source’s relative algebraic active replacement. It does not assert a single frame for overlapping lines across unrestricted coupled blocks.

There is an additional exact volume calculation. Let $S_0\subseteq\mathbf Q^s$ be a rational path subspace spanned by exact integral multiplicative-relation rows, and take its rational Hodge lift $S$ at the marked point. Define
$$
 J=\{x\in S_0\cap\mathbf Z^s: W^x=1\}.
$$
The projection identifies $S\cap\Lambda$ with $J$, because an integral path vector has a lift with integral loop coordinate exactly when $c\cdot x$ is an integer. Under the **real** Hodge splitting, its loop correction disappears completely: $c\cdot x$ is real in this case, so the lift has gauge norm exactly $\|x\|_2$. Hence its covolume is precisely the Euclidean covolume of $J$, unchanged by embeddings or integer changes of log branches. The complete Kummer lattice has gauge covolume $k^{-1}$ by the unipotent shear and loop weight; the orthogonal quotient by the primitive lattice $S\cap\Lambda$ has covolume $k^{-1}/\operatorname{covol}(J)$. Its dormant Hodge index sum is $-1$ and the lift’s is $0$. For the source’s single primitive relation line, $J$ is generated by the exponent row, so the first covolume is just its Euclidean length. Thus, **when the large-band size formula is available**, the right-hand side for active-equals-dormant anchor subtests agrees exactly across embeddings; orthogonal repetitions multiply covolumes and add the same logarithms. This is equality of the numerical input of the formula, not construction of the finite measurements.

## 3. A genuine point-budget countertest

If $S$ neither contains the loop nor lies in $G^0$, it projects injectively to a horizontal subspace $S_0$. After making $G^0$ horizontal, $S$ is the graph of a nonzero functional $\ell$ on $S_0$, the difference of its rational slope and the Hodge slope. The nonzero principal angle has sine
$$
 \sin\vartheta=\frac{\|\ell\|}{\sqrt{1+\|\ell\|^2}} .
$$
An ordinary simultaneous frame can be constructed with condition at most $2/\sin\vartheta$: choose horizontal orthonormal coordinates adapted to $\ker\ell$, and adjoin the unit vector of the graph in the remaining direction, giving a two-dimensional Gram block. Conversely, if $B$ takes coordinate subspaces $S_c,G_c$ to $S,G$, then for $x=Bz\in S\setminus G$,
$$
 \frac{\operatorname{dist}(x,G)}{\operatorname{dist}(x,S\cap G)}
 \ \ge\ \frac{\sigma_{\min}(B)}{\|B\|}.
$$
For $z\in S_c$, its distances to $G_c$ and to $S_c\cap G_c$ are equal. Taking the infimum proves condition at least $1/\sin\vartheta$. Thus a polynomial simultaneous-frame bound in the original gauge genuinely needs a polynomial lower bound for a nonzero log form, or the exact containment case. A two-way gauge on the full Kummer lattice cannot replace this condition.

For a single genuine rational endpoint take
$$
 W=\frac{2^m+1}{2^m},\qquad
 m=\left\lfloor\frac{\delta k^{1-8\lambda}}{16\log2}\right\rfloor,
 \qquad S=\mathbf Qp
$$
with principal marking and fixed positive packet mass $\delta$. Then $h(W)=\log(2^m+1)\le(m+1)\log2$, so the one-call U point budget holds for large $k$. In this marking the ordinary Hodge gauge is polynomial (the real-part shear is zero), but $S$ and $G^0=\operatorname{span}(p-(\log W/\theta)a_0)$ are distinct lines with sine at most $2^{-m}/(2\pi)$. Every simultaneous frame has condition at least $2\pi\,2^m$ in ordinary coordinates; changing by a polynomially bounded gauge does not remedy this. The point is rational, so choosing another complex embedding cannot help. This is not a contradiction to U, which imposes the simultaneous dormant-frame bound separately; it pinpoints why an approximate logarithmic relation cannot simply be treated as an exact relation line.

**Remaining boundary.** The existence of packet embeddings with regular algebraic rows, the Kummer chart estimates, and the exact anchor volumes do not choose a common scale, construct finite measurements, compare arbitrary prescribed tests between packets, or produce errors uniform for unrestricted coupled replicas. Those are substantial further hypotheses and constructions in the source, rather than consequences of a finite Smith or Gauss atlas.
