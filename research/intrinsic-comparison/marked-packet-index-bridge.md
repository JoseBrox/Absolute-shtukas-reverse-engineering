# The packet index on the actual marked scalar maps

**Proved and independently reviewed on independent generated factors of CP121-U / CP121-T.** For a marked integral scalar map, the CP111-D finite charge is the ordinary packet index of its native coimage injection. On a product of two independently generated marks, the two coimage injections tensor to the coimage injection of the literal marked product map. This identifies the finite charge, not the real-valued marked height, and does not address mixed marks that are not such products.

## The same arrow and the same finite charge

At a stage let $E$ be the free packet lattice, $S\subset E_{\mathbb Q}^{u}$ a rational mark, and $g$ an integral scalar matrix. Put $K=\ker(g|_S)$ and $L_S=S\cap E^u$. The actual injection is
$$
c_{g,S}:L_S/L_K\longrightarrow L_{gS},\qquad [x]\longmapsto gx.
$$
Both source and target are free: the rational kernel lattice $L_K$ is primitive, meaning its quotient in $L_S$ is torsion-free. The cokernel is exactly $Q(g,S)=L_{gS}/gL_S$, including the unsaturated image in its denominator. Under the fixed finite-modulus limit, [CP111-D §1](column-degree.md#1-actual-arithmetic-data) gives $D(g,S)=M(Q(g,S))=\delta(c_{g,S})$. It proves this for the fixed layers, not by exchanging the limit with a sum of unbounded stage indices. [CP121-T §§7–8](product-prices.md#7-a-degree-on-mixed-inputs) gives finiteness for the generated family. If the original arrow has a positive-rank kernel, its signed index need not even be defined; the coimage is essential.

## The actual independent-factor product

Take independently presented generated marks $S\subset E_{\mathbb Q}^{u}$ and $T\subset F_{\mathbb Q}^{v}$. Write $S\boxtimes T$ for their tensor subspace with the two sets of row indices paired. It belongs to the native product family of [CP121-U](product-universality.md#4-infinite-depth-and-primitive-operations). In detail, an elementary mark times the entire other factor is an allowed cylinder. Tensoring with an entire rational vector space commutes with direct sums, sums, intersections and the indicated scalar images and preimages. Thus generated expressions can be lifted one at a time to the two cylinders. Intersecting the cylinders inside $E_{\mathbb Q}^{u}\otimes F_{\mathbb Q}^{v}$ gives exactly $S\boxtimes T$.

The primitive lattices of the two marks split inside their free ambient lattices. Extend bases to integral bases of the ambients to get
$$
L_{S\boxtimes T}=L_S\otimes L_T,qquad
L_{gS\boxtimes hT}=L_{gS}\otimes L_{hT}
$$
exactly at each stage. Likewise, splitting the primitive kernel lattices $L_K,L_J$ for $g|_S,h|_T$ shows that the kernel lattice of $(g\otimes h)|_{S\boxtimes T}$ is $L_K\otimes L_T+L_S\otimes L_J$. Quotienting gives the literal equality of arrows
$$
c_{g\otimes h,S\boxtimes T}=c_{g,S}\otimes c_{h,T}
$$
under these identifications, not just equality of their indices. The tensor arrow is the native scalar matrix $g\otimes h$ on the actual product marks. Its image is the tensor of the **unsaturated** images in the stated target, not a tensor of replacement saturated images.

The endpoint lattices are free, so the Tor comparison on these two arrows is zero. Applying the [packet index law](packet-virtual-index.md#the-two-map-product-rule) at the product size gives, prime by prime,
$$
D(g\otimes h,S\boxtimes T)
=r(hT)D(g,S)+r(gS)D(h,T).
$$
The ranks are the normalized **image** ranks. The rule is for mass after taking all fixed depths at each prime, not for individual depth truncations. Deterministic independent-factor stages with common ultrafilter and product sizes suffice. If finite stages are sampled instead, take independent samples from the two factors for the product rule; correlated sampling does not justify multiplying averages.

The same arrow argument identifies a successive column charge $q_v(S)$ with $D((x,t)\mapsto x+vt,S\oplus W)$, with $W=E_{\mathbb Q}$. A tensor of two such folds is a legal marked block scalar map, but need not itself be one successive column. Thus the product rule is not a new identity for every mixed-column sequence.

## A boundary for more general mixed marks

For half-dimensional flags $U\subset E_{\mathbb Q}$ and $V\subset F_{\mathbb Q}$, the allowed three-cell down-set $Z=(U\otimes F_{\mathbb Q})+(E_{\mathbb Q}\otimes V)$ has normalized rank $3/4$. For any product $P\otimes Q$, set $x=r(P),y=r(Q),u=r(P\cap U),v=r(Q\cap V)$. The image of $P\otimes Q$ modulo $Z$ is the product of its two quotient images, of rank $(x-u)(y-v)$. Its rank distance from $Z$ is consequently $3/4-xy+2(x-u)(y-v)$, at least $3/4-xy+2(x-1/2)_+(y-1/2)_+\ge1/4$. The last bound is bilinear on each half-square and follows by checking their corners. Equality holds for the full product. Thus this allowed mixed mark cannot even be approximated in rank by single products; the pure-product result does not cover it.

## A mixed-column control and a height obstruction

Take nested primitive steps $U\subset V$ of normalized ranks $a<b$ and use the actual map $(x,y)\mapsto(x+y,my)$ on $U\oplus V$, with $m\ge2$. Split $V$ into the common part and a primitive complement. Over the common part the scalar block has Smith factors 1 and $m$; the remaining column $(1,m)$ is primitive. Hence the image rank is $a+b$ and the finite charge is $a\log m$. Do the same with a second independent pair of ranks $c<d$ and multiplier $\ell$. Their literal product has finite charge
$$
(c+d)a\log m+(a+b)c\log\ell.
$$
For packet sizes 4 and 4, ranks $(1/4,3/4)$ and $(1/2,3/4)$, and multipliers 2 and 4, the [exact replay](../../computations/check_marked_packet_index_bridge.js) uses non-coordinate unimodular frames and detects the 2-primary truncated lengths 11, 19, 21, 21 at depths 1 through 4, before dividing by 16. The final normalized charge is $21\log2/16$. The early layers are not the sums predicted by a depth-wise product rule.

Finally, the finite index alone does not determine the CP111-D unit-price marked height. In two rows compare $S_0=\{(x,0)\}$ with $S_m=\{(x,mx)\}$ for $m\ge2$. The first projection from each primitive lattice is an integral isomorphism, so both ordinary first-projection arrows have index zero and are identified by an integral shear. The height $h(S_0)$ is zero by normalization and direct sum. The second projection of $S_m$ has the defect $(\mathbb Z/m)^b$ at stage size $b$. The projection cut inequality [CP111-D (4)](column-degree.md#2-a-criterion-with-two-entropy-constants) then gives $h(S_m)\ge\log m$. The forgotten mark matters by an arbitrarily large amount. This does not preclude a future product law using more marked and real data.

The primitive-lattice comparison and its limits were checked independently. The modular replay checks the finite example, not a general height or a Lean certificate.

The [marked-downset refinement](marked-downset-index.md) treats the next non-product case: a downset of two nested native flags. It adds finite charges through the actual primitive quotient cells under rational injectivity, and isolates the correction caused by a graded kernel that does not lift integrally.

The [Euclidean comparison](euclidean-packet-height-boundary.md) tests a concrete real-place candidate. It satisfies the finite-stage projection and graph inequalities, but the native column rule and elementary shift bounds rule it out as the CP111-D height.
