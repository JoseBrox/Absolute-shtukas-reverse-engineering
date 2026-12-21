# Derived products of integral relations

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c50657b8db6edcbad0e5f9b82317dba1f1cdba1a/research/foundations-rebuild/derived-products-of-integral-relations.md).*

**AP-007.14b.** The integral category of [AP-004.1](../intrinsic-comparison/adelic-subquotients.md) admits an external tensor product on **all its subquotients** in the geometry of [AP-007.14a](the-product-of-arbitrary-integral-modifications.md). This includes objects with genuine torsion. There is a bounded derived product with a single possible correction for two objects, in degree one. The flat objects are exactly those with no torsion. These statements hold on disjoint supports and need no further local or archimedean input.

The tensor product on subobjects is the operation $\diamond$ of AP-007.14a. The earlier intersection of cylinders $\boxtimes$ also has an exact meaning. For two integral inclusions the difference between intersection of their extensions and product of their subobjects is the first Tor of the two quotients. In particular either subobject being saturated suffices for equality. This extends the primitive case even to local saturations without a specified global rational model.

## 1. Objects and supports

Use the graph category of [AP-006.2 §§3–4](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels) at a prime. Also use the global category of [AP-004.1 §4](../intrinsic-comparison/adelic-subquotients.md#4-the-integral-category-and-maximality) with the following inputs on every finite support.

* The rational subobjects are the generated ones in the signed word realization of [AP-007.5c](primitive-products-at-every-depth.md). On disjoint supports they have the exact external product with multiplying ranks. Their primitive lifts preserve that product at every finite level.
* A subobject of the global unit power is $(S,(A_p)_p)$ with $A_p\subseteq\Lambda_p S$ a tower, and $\sum_p\log p\,\ell_p(\Lambda_p S:A_p)<\infty$.
* One may also take the rank completion of the rational objects and require only $R(A_p)=r(S)$ at each prime. Here we mean the completion of the stated generated rational geometry, without a claim on any ambient larger class. The rational product, matrix operations and primitive identity extend to this completion. Indeed all are continuous in rank distance at fixed arities, by the image and intersection bounds and the product rank rule. The lifts are continuous at every fixed depth by [AP-006.2 §4](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point).

In each case an object is $X/U$ for two such subobjects $U\subseteq X$ of a common unit power. Maps are the full inverse images of their graphs in the numerator coordinates. In the local case take arbitrary tower subobjects. Write $\mathcal A_I$ for the resulting abelian category on support $I$, and $\mathcal F_I$ for the full additive subcategory of subobjects of finite unit powers and their isomorphic copies. Here a unit is one row. We use homological grading.

**Theorem.** For disjoint supports $I,J$ there is an exact functor of derived categories in each variable
$$
      D^b(\mathcal A_I)\times D^b(\mathcal A_J)
         \ \xrightarrow{\ \otimes^{\mathbf L}\ }\ D^b(\mathcal A_{I\cup J}).
$$
It is associative, symmetric with the usual signs, and has as unit the full row on the empty support. For objects $M=X/U,\ N=Y/V$ its homology is
$$
 \begin{split}
       M\otimes N=H_0
         &=\frac{X\diamond Y}{U\diamond Y+X\diamond V},\\
       \operatorname{Tor}_1(M,N)=H_1
         &=\frac{(U\diamond Y)\cap(X\diamond V)}{U\diamond V},
           \qquad H_i=0\quad(i\ne0,1).
 \end{split}                                                         \tag{1}
$$
In the global setting use $\boxtimes$ on the generic part of $\diamond$. Local realization and passage to the generic point commute with the construction. In particular $H_1$ is generically zero and the generic rank of $H_0$ is $r(M)r(N)$.

The ordinary tensor product is symmetric, associative and right exact in each variable. It is exact with one variable fixed precisely when that object is torsion-free. Locally this means multiplication by $p$ is injective. Globally it means injectivity for every $p$, equivalently the absence of nonzero subobjects of generic rank zero. Flatness here concerns the other factors on **all disjoint supports**. The assertions on ordinary functors and on the isomorphisms in (1) include graph morphisms, without a restriction to maps represented by matrices on the numerators.

## 2. A product on subobjects and maps

Use [AP-007.14a (1)–(2)](the-product-of-arbitrary-integral-modifications.md#1-statement) locally. For global numerators $(S,A)$ and $(T,B)$ of arities $a,b$ define the product to have rational member $S\boxtimes T$ and local members $A_p\diamond B_p$. These are contained in the required primitive lifts. The local gap is bounded by
$$
          b\,\ell_p(\Lambda_p S:A_p)+a\,\ell_p(\Lambda_p T:B_p).
$$
Indeed insert $A_p\diamond\Lambda_p T$ in the comparison. The same bound in a window, divided by its depth and passed to the limit, proves zero rank loss in the completed case. The product is therefore an allowed subobject in either domain. The product is associative, symmetric and unital on these objects, by the local theorem and the rational product.

For fixed $Y$ in $\mathcal F_J$, transport a graph $G\subseteq X\oplus X'$ of a map in $\mathcal F_I$ to $G\diamond Y$ with the corresponding row grouping. It projects onto $X\diamond Y$ with zero vertical kernel, by the projection and kernel rules. Composition and addition of maps use direct sums, equations and matrix projections. All these operations are preserved by [AP-007.14a §5](the-product-of-arbitrary-integral-modifications.md#5-a-uniform-estimate-for-passing-to-arbitrary-towers) and the analogous rational rules. Images and kernels of maps between such subobjects are again subobjects, and the same argument transports them. In particular short exact sequences with all terms in $\mathcal F_I$ remain exact.

For interchange let $G,G'$ be two map graphs on the separate supports. Group $G\diamond G'$ in four blocks, with one input or output for each of the two maps. The projection to the two inputs together is surjective, by applying the image rule twice. The projections onto adjacent pairs of blocks are contained in the graphs of the separate operations just constructed. For example, projecting onto input and first output with the second input retained gives $G\diamond Y$ for $Y$ the domain of the second graph. Thus the four-block relation realizes both orders of composition on the entire domain. This proves bifunctoriality. The rearrangements for symmetry, associativity and unit are natural for these graphs and satisfy their coherence identities by the rearrangements of the row indices. This proof is the graph argument of [AP-004.1 §6](../intrinsic-comparison/adelic-subquotients.md#6-intrinsic-tensor-operations) with the integral product in place of the rational one.

## 3. Passing to bounded complexes

We recall why this argument does not need projectives in the graph categories. Every subobject of an object of $\mathcal F_I$ belongs to $\mathcal F_I$, by composition of monomorphisms and the description of subobjects of the unit powers. Every object of $\mathcal A_I$ admits an epimorphism from $\mathcal F_I$, with kernel in $\mathcal F_I$.

Consequently $D^b(\mathcal A_I)$ is obtained by inverting quasi-isomorphisms in the bounded homotopy category of $\mathcal F_I$, with homology taken in $\mathcal A_I$. For details, any bounded complex $C$ admits a termwise epimorphism from a bounded complex $P$ of such subobjects. Choose an epimorphism to each $C_i$, use a copy of the source in degrees $i,i-1$ with identity differential and map by the chosen epimorphism and its composite with the differential. Take the direct sum of these disks. The kernel complex $K$ has terms in $\mathcal F_I$. The cone of $K\to P$ has such terms too and is quasi-isomorphic to $C$ by the projection. To compare morphisms in the localization, use roofs in the homotopy category and replace the middle object of a roof by this resolution. Do the same for any common refinement witnessing equality. Homotopies between maps of the resolving complexes already belong to the full subcategory. This gives the asserted equivalence.

On resolving complexes take the total complex of the product of §2 with the usual sign on the second differential. With a fixed object of $\mathcal F_J$ this preserves acyclic complexes since their cycles are subobjects and the resulting short exact sequences are preserved. For a bounded complex in the second variable use its finite filtration by degrees. Hence the total product preserves quasi-isomorphisms separately, by cones. It descends to the asserted derived functor, with the coherence isomorphisms and exactness of the realizations inherited from the complexes.

Resolve $M,N$ by $[U\to X]$ and $[V\to Y]$ in degrees one and zero. The resulting complex is
$$
      U\diamond V\ \longrightarrow\
       (U\diamond Y)\oplus(X\diamond V)\ \longrightarrow\ X\diamond Y,
$$
where the first map is the difference of the two inclusions up to overall sign, and the second adds. The first map is injective by §2. This gives exactly (1). The long homology sequence proves right exactness and the Tor sequence. Associativity of $H_0$ follows also by taking three such resolutions. Dividing the degree-zero product by the three denominator images gives either iterated ordinary product, since a connective resolution contributes to degree-zero homology only through its degree-zero cokernel. Equivalently apply right exactness to each of the two presentations in succession. The generic functor is exact and the generic product is exact, so its higher homology vanishes.

## 4. Flatness and purity

Work locally and suppose $M=X/U$ has injective multiplication by $p$. Equivalently $U\cap p^k X=p^k U$ for all $k\ge1$. Given $N=Y/V$ put $V_k=V+p^kY$. For
$$
                        A_k=(U\diamond Y)\cap(X\diamond V_k)
$$
we have
$$
 \begin{split}
           p^k A_k
             &\subseteq (U\diamond V_k)\cap p^k(X\diamond V_k)\\
             &=(U\cap p^kX)\diamond V_k=p^k(U\diamond V_k).
 \end{split}
$$
In the first line use $p^kY\subseteq V_k$. In the second use the tower intersection rule in the first variable. Multiplication by $p^k$ is injective on the ambient tower, so $A_k=U\diamond V_k$. The numerator of $H_1$ in (1) is contained in every $A_k$. The intersection of the $U\diamond V_k$ is $U\diamond V$, since the added terms $p^k(U\diamond Y)$ vanish at each fixed level for large $k$. Thus $H_1=0$ for every $N$ and the ordinary product with $M$ is exact by the Tor sequence. Conversely take multiplication by $p$ on the unit on empty support. Exactness implies injectivity of $p$ on $M$.

Globally use the joint faithfulness of the local realizations. Multiplication by $p$ is invertible at all other primes. The equivalence with absence of subobjects of generic rank zero follows from [AP-004.1 §5](../intrinsic-comparison/adelic-subquotients.md#5-torsion-reduction-and-isogeny-indices). Explicitly, a nonzero kernel of $p$ has rank zero. Conversely a subobject $Z/U\subseteq X/U$ of rank zero inherits injectivity at each prime if $M$ does. Thus locally $U_p\cap p^kZ_p=p^kU_p$. The image of $U_p$ in $Z_p/p^kZ_p$ has length $k R(U_p)=kR(Z_p)$ and hence fills the quotient. Therefore $Z_p=U_p+p^kZ_p$ for every $k$, implying $U_p=Z_p$ by reduction to any fixed level. The same proof works locally for a rank-zero subobject.

## 5. The intersection correction

For towers $A\subseteq O^a$, $B\subseteq O^b$, formula (1) gives a natural identification
$$
       \frac{A\boxtimes B}{A\diamond B}
                  \simeq \operatorname{Tor}_1(O^a/A,O^b/B).          \tag{2}
$$
Thus the product is the whole cylinder intersection whenever one input is pure, irrespective of how its generic part was obtained. This holds also at every finite level with a pure tower factor. For example take $A$ pure. Enlarge $B$ by $P_n$. The reduction of $A\boxtimes(B+P_n)$ is exactly $A_n\boxtimes B_n$, since an array with columns in $A_n$ lifts column by column to $A$, and the conditions on the other slices now depend only on the reduction. These lifts use just the surjection to the quotient. Apply (2) to this enlargement and reduce the product, which gives $A_n\diamond_n B_n$ unchanged.

In particular the product of two pure towers is pure by the intersection description. For general inputs,
$$
                 \widehat{A\diamond B}=\widehat A\diamond\widehat B. \tag{3}
$$
The inclusion from left to right follows by purity. Conversely take $A_j=\{x:p^jx\in A\}$ in the first ambient power and define $B_j$ likewise. The reductions of $A_j,B_j$ increase to those of the respective pure hulls by [AP-006.2 §4](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point). Since $p^{2j}(A_j\diamond B_j)\subseteq A\diamond B$, each product lies in its pure hull on the left of (3). Continuity at every fixed level gives the reverse inclusion.

With both inputs $pO$ in one row, (2) gives $pO/p^2O$ for the correction. The derived product of $O/pO$ with itself has a length-one object in degree zero and a length-one object in degree one, just as over a discrete valuation ring. This explains why treating the finite image of a product as the tensor of abstract quotient objects loses information.

These products require disjoint positions. They do not give a multiplication on arbitrary coincident flags. Paper proof.
