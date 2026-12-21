# The valued field of scalar graphs

**AP-007.19a.** At every local component the integral relations construct a complete nonarchimedean valued field containing $\mathbf Q_p$. It comes from graphs in **two** rows on empty original support. Its integral scalars act on all original supports, preserving every named relation at finite depth. We distinguish the values of field elements from the larger possible group of shifts, and the graphs at finite precision from those admitting compatible lifts.

## 1. The finite windows

Fix $x$ in the component space of [AP-007.18b](multiplication-of-integral-indices-and-the-space-of-components.md). Use the systems $\mathcal L_{s,a}(x)$ of [18d](integral-relations-over-the-space-of-components.md) in $a$ rows on original support $s$. We suppress $x$. Use the ordinary identities of integral subgroups with rational equations and witnesses, as in 17e. In a symbolic diagram this includes the universal identities for sums, intersections, images, inverse images and projection of finite systems of such equations. No realization by finite-rank modules is required.

Write $G=G_x$, $O$ for the unit and $P_t=O[-t]$ for $t\in G$, with row powers understood. For $t>0$ denote the interval from $P_t$ to $O$ by the subobjects of $U_t=O/P_t$. Its bottom and top have lengths zero and $t$ in one row. In $a$ rows use $V(L)+at$ for the length of the subobject with pullback $L$ in the interval, with $V$ the total volume. On **empty** original support the one-row interval consists exactly of
$$
                          P_r/P_t\qquad (r\in G,\ 0\le r\le t) .       \tag{1}
$$
This is [18d (3)](integral-relations-over-the-space-of-components.md#2-operations-and-scalars). Its order is total and the displayed subobject has length $t-r$.

Here are conventions justifying calculations with graphs. At integer depth $n$, operations on the interval use pullbacks with the floor adjoined. On a common auxiliary base $H$ the approximating tests are read modulo $p^n H$, after clipping each numerator into the indicated interval. All finite equation operations here are continuous on those pullbacks. A matrix image adds the output floor, a constraint uses a fresh variable in the floor, and projection eliminates witnesses. Direct sums, joins and meets have the bounds of 18d §2. Thus universal subgroup identities pass to the limits. The graph of a matrix on an input, with the output floor as error, has the input length by a shear. Its meet and sum with the horizontal rows give rank-nullity by modularity. The same projection and kernel calculation applies to a relation in the window. Length detects equality in an inclusion. This gives the graph calculus of [AP-006.2 §3](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels). For example composition is intersection on a common middle variable followed by projection, and a relation with full domain and zero vertical kernel is a map. These rules also hold for $t\le n$ by taking the quotient by $P_t/P_n$, imposing or adjoining that subgroup in the same operations. A calculation with representatives below is equivalently a calculation of images of these relations. No lifting of a limiting equality to an exact equality on approximants is used.

## 2. A commutative ring of endomorphisms

Let $R_t$ be the ring of endomorphism graphs of $U_t$ on empty original support. A member $f$ has a pullback $D_f$ between $P_t^2$ and $O^2$ with first projection $O$ and vertical kernel $P_t$. The ring operations are pointwise addition and composition of relations. The identity and rational scalars in $\mathbf Z_{(p)}$ are available by matrix graphs.

Write $\otimes$ for the disjoint product of 18d. The product $D_f\otimes D_h$ is available on empty original support even for two copies of one test. Use the four rows indexed by input or output for each of $f,h$. Its projection onto the input-input row is $O$. Its two projections onto input and one output are the two given graphs. Its projections onto the other two parallel edges are **contained** in the respective graphs since a projected output is contained in $O$. All four assertions follow by commuting projection with product. For the window adjoin $P_t^4$ to the product before taking the quotient. The raw product is only guaranteed to contain $P_{2t}^4$. Adjoining the floor preserves the four edge containments since each edge graph already contains its two-row floor. In the window this gives a common final output for both orders of composition on the full domain. Therefore
$$
                               fh=hf.
$$

There is more. Pad the scalar graph to any support $s$ by the unit there. If $P_t^a\subseteq L\subseteq O^a$ on $s$, the product $L\otimes D_f$ projects onto $L$ on the input rows and into $L$ on the output rows. Each paired row lies in the padded scalar graph. Adjoin the window floor to this product as well; the padded subobjects and all edge graphs already contain their respective floors. Hence applying $f$ in every row preserves the subobject $L/P_t^a$. Applying this also to graphs proves naturality on all maps and subquotients in that window. In particular every scalar preserves the original named relations present there.

For $f\in R_t$ put $w_t(f)=r$ when its image is $P_r/P_t$. By (1) and rank-nullity the kernel is $P_{t-r}/P_t$. The image of $P_s/P_t$ has length $(t-s-r)_+$, by intersection with the kernel. Consequently
$$
 \begin{split}
             w_t(fh)&=\min(t,w_t(f)+w_t(h)),\\
             w_t(f+h)&\ge\min(w_t(f),w_t(h)).
 \end{split}                                                         \tag{2}
$$
In the second line use the sum of the two images. Value zero means an invertible graph by transposition, and value $t$ means the zero map. Thus $R_t$ is local. For $s\le t$ positive in $G$, every graph preserves $P_s/P_t$ and descends to $R_s$, with value truncated to $s$. These reductions are unital ring maps. We have not assumed they are onto.

## 3. Division with a precise loss of accuracy

If $w_t(f)\ge w_t(h)=r<t$, the relation
$$
                                h y=f z
$$
on the input $z$ and output $y$ defines a **unique** map in $R_{t-r}$ after reducing both variables to that depth. Indeed the inclusion of images gives full projection to $z$. The ambiguity in $y$ is precisely $P_{t-r}/P_t$, and this subgroup in the $z$ variable is killed by $f$ as well. This constructs the graph using equations in the given system. The division commutes with reduction to any depth $s$ with $r<s\le t$, producing the map at depth $s-r$ there. The reduced graph is included in the new solution relation and still has full domain, forcing equality after passing to the quotient.

We will also use a special identification with no division choice. For every integer $j\ge0$, multiplication by $p^j$ identifies $U_t$ with $P_j/P_{t+j}$ including the indicated operations on subobjects. This follows by the actual integer shift and its inverse. Thus there is an injective additive operation
$$
          V_j:R_t\longrightarrow R_{t+j},\qquad
             z\longmapsto \big(x\longmapsto p^j z(\bar x)\big),       \tag{3}
$$
where $\bar x$ is the input reduced to depth $t$ and $p^j$ on the right is the identification just described. Its image consists exactly of the maps of value at least $j$. For such a map the kernel contains $P_t/P_{t+j}$, and undoing the shift on the output gives the inverse. This operation is distinct from lifting an arbitrary graph without scaling its output.

## 4. The field

Form the unital ring
$$
                 R=\varprojlim_{n\ge1}R_n .
$$
The integer depths are cofinal in $G_{>0}$, so this is also the ring of systems at all positive depths. For a nonzero $f\in R$, once $f_t\ne0$, its value $w_t(f_t)$ is the same at every larger depth. Call it $w(f)$ and put $w(0)=+\infty$. Then $w$ is a valuation by (2), and $R$ is a domain. The rational scalars have their usual values, since $p^j$ maps the unit onto $P_j$ before adding the floor and prime-to-$p$ integers preserve the unit.

If $w(f)\ge w(h)=r$ with $h\ne0$, solve the division problem of §3 at every $t>r$. The solutions are compatible and define $z\in R$ with $hz=f$. To check the identity at any fixed depth, start with a depth higher by more than $r$ and reduce the defining relation. Hence $R$ is a valuation ring in
$$
                         K=\operatorname{Frac}(R)=R[1/p] .
$$
The last equality follows since $w(p)=1$ is cofinal under integer multiples. The ring is complete because any Cauchy sequence eventually stabilizes at each depth and these stable coordinates are compatible. The field is complete as well by multiplying a bounded sequence by an appropriate power of $p$. This gives a canonical isometric inclusion $\mathbf Q_p\subseteq K$.

The value group $w(K^\times)$ lies in $G$ and contains $\mathbf Z$. At depth $t$ there is an injective homomorphism
$$
                       R/\{f:w(f)\ge t\}\ \hookrightarrow\ R_t .
$$
Surjectivity is the precise question of compatible lifting from that window. In particular completeness of $K$ by itself says nothing about lifting a given finite graph. The construction recovers a field and its integral action. It has not identified every relation on the original positions with a subspace over that field.
