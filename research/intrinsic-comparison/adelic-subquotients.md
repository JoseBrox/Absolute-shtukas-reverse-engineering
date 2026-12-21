# Gluing measured lattices into an arithmetic category

**AP-004.1 · F0.7a / F0.7b.** Due to the independent Persistent Astra 6.3 researcher. Independently checked as a paper proof. [Original submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/630737d6b6af14c27fdfdac61d70b01ebc12f16c/mailbox/replies/AP-004-objects.md). A proposal for the integral part of an absolute-shtuka theory, with an existence and maximality theorem. It works directly with the submodule and saturation operations inside the proofs of Alpöge, Anonymous and Claude. In particular it applies to the actual mixed-alphabet geometry of [M67195](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67195.lean#L11-L40). It is independent of a choice of ordinary finite approximations. This is a paper proof.

The proposal has two domains. On the **generated** rational objects we allow every closed integral modification of finite total arithmetic length. On the **completed** domain we instead allow every modification of zero generic rank at each prime. The first has finite total modification lengths and the finite signed isogeny index proved below; no independent degree or general price is constructed here. The second keeps the complete rank geometry. Both have true torsion objects, reductions, kernels and quotients. The distinction is important in view of [CP121-C](completion-boundary.md), whose obstruction rules out a common integer annihilator on the completed domain. Compare also the [packet quotient and mass results](packet-torsion-mass-exactness.md). Here the input is a family of measured local systems with primitive lifts.

## 1. Inputs and notation

Let $M$ be the rational one-row object of rank one. On finite powers use a strict additive rank $r$ on submodules, with rank-nullity for rational matrices. Fix a family of one-row steps including zero and full. Write $\mathcal G_m$ for the subobjects of $M^m$ generated from those steps by finite sums, intersections, direct sums and rational matrix images and inverse images. On the completed domain use all the source rational subobjects instead.

At a prime $p$ use the unit $O_p$ and the closed submodules of its finite powers. Length $\ell_p(A:B)$ means length over $A\cap B$. For $B\subseteq A$ we also write $\ell_p(A/B)$. It is strict, can be infinite, adds in chains and satisfies
$$
             \ell_p(gA+B:B)=\ell_p(A:g^{-1}B)
$$
for integer matrices. Write $p^t$ for the source real shift toward smaller lattices. At nonnegative integer $t$ this acts by ordinary powers of $p$ on the indicated submodules. Other primes act invertibly. A **pure** $L\subseteq O_p^m$ has $L\cap p^tO_p^m=p^tL$ for all $t\ge0$. Use the pure primitive lift $\Lambda_p S$ of rank $r(S)$, preserving order, direct sums, meets and constrained inverse images,
$$
  \Lambda_p(S\cap g^{-1}T)=\Lambda_p S\cap g^{-1}\Lambda_p T,
            \qquad g\Lambda_p S\subseteq\Lambda_p(gS).
                                                                    \tag{1}
$$
In the inverse-image formula $g$ is integral. These are precisely the operations in [M03434](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M03434.lean#L13-L32), [M52314](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52314.lean#L15-L55) and [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L26-L54). The zero and full lifts are zero and $O_p^m$ by purity and rank. The source submodule systems have actual underlying modules by [M52415](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52415.lean#L13-L43), and their [lattice systems](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24585.lean#L15-L24) inherit strictness.

We will use
$$
 D_p(g,S)=\ell_p(\Lambda_p(gS):g\Lambda_p S),\qquad
 D(g,S)=\sum_p\log p\,D_p(g,S).
$$
For the generated theorem it suffices to assume finiteness of the sum of successive indices starting at arbitrary direct sums of steps, adding full integer columns and ending at full rank. The source `w626813` supplies this. For the completed theorem no height hypothesis is needed.

## 2. Two local facts

For a closed $A\subseteq O_p^m$ define
$$
 R_p(A)=\ell_p(A:pA)=
       \lim_{n\to\infty}\frac{\ell_p(A:p^nO_p^m)}{n}.
                                                                    \tag{2}
$$
This is the rank of the smallest pure enlargement, the closed supremum of $O_p^m\cap p^{-t}A$ for $t\ge0$. See [M09312, lines 85–116](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09312.lean#L85-L116). There is a direct check of the equality in (2). If $l_n=\ell_p(A:p^nO_p^m)$, the successive differences $l_n-l_{n-1}$ are the lengths of $A$ over $pA+p^nO_p^m$ in the relative-length convention. This follows by shifting $pA$ back one level. The truncation axiom makes these differences increase to $\ell_p(A:pA)$, and $l_n\le mn$. Take Cesàro means. For a pure lift the length at every real depth $t\ge0$ is $t r(S)$ by [M09312](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09312.lean#L21-L23).

Multiplication by $p$ is injective on $O_p^m$. Its kernel there is closed, and its shift to depth one is zero. Shifts on closed objects are invertible by [M38715](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M38715.lean#L20-L34). If $C\subseteq O_p^m$ is closed and $g$ is integral, $gC$ is torsion-free at $p$ also. Hence
$$
   0\longrightarrow (C\cap\ker g)/p(C\cap\ker g)
     \longrightarrow C/pC\longrightarrow gC/pgC\longrightarrow0
$$
is exact. Applying length gives rank-nullity for $R_p$. Length in such sequences follows from the displayed image rule in Section 1 applied to the presenting modules. In particular $R_p$ is modular, by the sum map on a direct sum. Define the rank of $A/B$ by subtraction. A finite length quotient has rank zero by (2). An inclusion of pure submodules of the same rank is equality, by [M09312](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M09312.lean#L63-L73).

For **any** rational object $S$ in the full source system, (1) and rank-nullity give
$$
                       R_p(g\Lambda_p S)=r(gS).                     \tag{3}
$$
Indeed the kernel in the preceding exact sequence is computed before reduction using $\Lambda_p(S\cap\ker g)$. Thus the primitive image is the pure enlargement of the actual image. This is also the stronger image identity built inside [M08215](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M08215.lean#L69-L101) and [M12628](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M12628.lean#L32-L51).

## 3. Finiteness on every generated graph

Here is a short way to pass from the ordered test to all generated diagrams, without first constructing a degree.

**Lemma.** $D(g,S)<\infty$ for every generated $S$ and every integer matrix $g$.

First let $D_0=\bigoplus_i U_i$ be a list of steps. For an integer matrix $C$ consider the unsaturated image $C\Lambda_p D_0$. Its length inside $\Lambda_p(CD_0)$ is at most the sum of the successive lengths on adding the columns $C_iU_i$ from zero. At each step the old quotient surjects onto the contribution of the old defect after the new column is added. Explicitly, with old actual image $A\subseteq L$ and new contribution $V$, the gap from $A+V$ to $L+V$ is at most $\ell_p(L:A)$. The rest is the new successive index. These successive lengths have finite all-prime sum. To see it with only the stated test, use one additional row per column, initialized by $U_i$, with the target rows initialized by zero. Add $(e_i,C_i)$ on the full unit in order. Subtract the processed columns times their new row coordinates in the target block. This integral shear leaves each processed row free and realizes exactly the filtered successive index in the target. Append ordinary coordinate columns if necessary. See [the graph proof](ordered-determinant-and-filtered-columns.md#4-a-graph-construction-for-the-filtered-case).

Every generated $S$ has a presentation $S=B(D_0\cap\ker A)$ for integer matrices $A,B$. Use one variable for each input or intermediate and linear equations for each operation, with full variables when needed. Clear denominators in the equations and use an output projection. This is the linear relation construction behind [M90956](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M90956.lean#L77-L110). Then
$$
                 D_p(g,S)\le D_p\left(\begin{bmatrix}A\\gB\end{bmatrix},D_0\right).
                                                                    \tag{4}
$$
Intersect the target and actual image on the right with the last rows. The target becomes $\Lambda_p(gS)$ by (1), and the actual image becomes $gB(\Lambda_p D_0\cap\ker A)\subseteq g\Lambda_p S$. Intersection cannot increase relative length. This proves (4) and the lemma. It also bounds the diagram explicitly using the ordered test on a single enlarged matrix. Compare the summability clause of [M33392](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean#L45-L52).

## 4. The integral category and maximality

Call a family of quotients negligible for the **generic** comparison if
$$
 \begin{array}{ll}
 \text{generated domain} & \displaystyle\sum_p\log p\,\ell_p(A_p/B_p)<\infty,\\[2mm]
 \text{completed domain} & R_p(A_p)=R_p(B_p)\quad\text{for every }p .
 \end{array}                                                       \tag{5}
$$
Both classes are closed under subquotients and extensions by additivity. We **retain** these quotients as integral objects.

An admissible subobject of $W^m$, where $W=(M,(O_p)_p)$, is a tuple
$$
       X=(S,(L_p)_p),\qquad L_p\subseteq\Lambda_p S,\quad
                       (\Lambda_p S/L_p)_p\text{ satisfies (5)}.      \tag{6}
$$
The local members must be closed. The rational domain is as in Section 1. Inclusions are componentwise. Write $\widetilde S=(S,(\Lambda_p S)_p)$.

**Theorem.** These subobjects are closed under sums, intersections, direct sums, and images and inverse images by integer matrices. Their subquotients with admissible graphs form an abelian category $\mathcal A$. It has a jointly faithful family of exact local realizations, an exact generic functor to the corresponding rational category $\mathcal G$, and
$$
                        \mathcal A/\ker(\mathrm{generic})
                             \ \simeq\ \mathcal G .                  \tag{7}
$$
The kernel consists of the objects with zero rational part, all of which satisfy (5) locally. Formula (6) is the **largest** such system of subobjects on these modules, among systems with the same rational domain and primitive objects, closed under the indicated sums and subquotients, with exact componentwise realization, local closedness, and requirement (5) for every generically zero quotient.

**Closure.** Intersection uses (1) and subadditivity of the two gaps. For $gX$, the gap from $gL_p$ to $g\Lambda_p S$ is bounded by the initial gap. The remainder is finite in total by Section 3, or of zero rank by (3). Sums follow by direct sum and image. An inverse image in $O_p^m$ costs at most the target gap by (1) and the image rule. Direct sums are immediate.

**Graphs.** Use objects $X/U$ with $U\subseteq X$. A morphism $X/U\to Y/V$ is given by the full inverse image of its graph in $X\oplus Y$. This must be admissible, project onto $X$, contain $U\oplus V$ and have vertical kernel exactly $V$. These tests are componentwise. They give a unique representative for a map. Composition is intersection over the intermediate coordinates followed by projection, and sums of maps use the diagonal and addition. The graphs for identities and negatives are admissible. Kernel and image are obtained by imposing output in $V$ and by projecting to $Y$, respectively, then taking the indicated quotients. Cokernels use the latter projection as denominator. The induced coimage-to-image map and its inverse are given by the same relation and its transpose after changing the denominators. These computations prove the abelian assertion, either directly or in the ambient product of module categories. Subobjects of $W^m$ in this category are precisely (6), by taking the image of the graph. The rational graph construction works identically with rational matrices.

All realizations are exact by these formulas. At each prime the local rank of $X/U$ is its rational rank, by (5)–(6). Hence even one local realization detects any nonzero rational image. For an image with zero rational part, the two rational submodules in the presenting quotient coincide. Its local parts are subquotients of the denominator gaps in (6). They satisfy (5), and if every local part vanishes the image is zero. This proves joint faithfulness.

For (7), the generic functor is essentially surjective by lifting numerator and denominator primitively. To lift a rational map between two given objects, take its full rational graph $G\subseteq S_X\oplus S_Y$. Use the subobject
$$
                      \widetilde G\cap (X\oplus Y)
$$
and divide by $U\oplus V$, which it contains by monotonicity of the primitive lift. Its projection to $X/U$ is a generic isomorphism. The two projections give a roof in the quotient with the desired generic map. Conversely a roof with zero generic map has numerator of generically zero image, so is zero in the quotient. This is the usual [Serre localization](https://stacks.math.columbia.edu/tag/02MS) applied to the displayed graphs.

**Maximality.** Suppose a proposed system contains all primitive lifts and such a tuple with rational member $S$. Add it to $\widetilde S$. The quotient by $\widetilde S$ has zero generic part, so the enlarged local member has the same rank as $\Lambda_p S$. Its pure enlargement must equal $\Lambda_p S$ by minimality and strictness for comparable pure objects. Thus $L_p\subseteq\Lambda_p S$. Now the quotient by the proposed tuple inside $\widetilde S$ forces exactly (5). This proves maximality.

## 5. Torsion, reduction and isogeny indices

Here torsion means zero generic part. For $X/U$ with generic denominator $S_U$, its largest torsion subobject is
$$
                         (X\cap\widetilde{S_U})/U .
$$
Any subobject has an admissible inverse image in $X$, and if generically zero that inverse image lies in $\widetilde{S_U}$ by (6). The quotient by the displayed torsion is torsion-free even in the elementwise sense locally, since its local maps into $O_p^m/\Lambda_p S_U$ are injective and purity implies $p$-saturation. In particular (6) distinguishes the actual image of a matrix from its primitive enlargement. Their quotient is a torsion object with lengths exactly $D_p(g,S)$ for the map on $\widetilde S$.

For every $E\in\mathcal A$ there is an Euler identity
$$
              \ell_p(E_p/pE_p)-\ell_p(E_p[p])=r(E).                 \tag{8}
$$
Present $E_p=L/K$. Apply the snake lemma to multiplication by $p$ on $K\to L\to E_p$. Since this scalar is injective on the first two, the finite lengths on the left are subquotient lengths of $K/pK,L/pL$, and (8) follows from (2). The cokernel itself recovers the generic rank when $E$ has saturated denominator. Moreover a nonzero object has nonzero reduction at some prime. Indeed if $L=K+pL$ then $L=K+p^nL$ for every $n$. The truncation identity [M52314](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52314.lean#L25-L33) gives $\ell_p(L:K)=0$, hence $L=K$. Apply joint faithfulness. This also explains why no invisible divisible torsion survives.

Every finite-depth interval in the source is present integrally. At a real depth $h\ge0$, let $U_h$ have full generic rows, local component $p^hO_p^m$ at the selected prime, and full components at all other primes. This is a tuple, not a global scalar when $h$ is nonintegral. Given a closed $p^hO_p^m\subseteq L\subseteq O_p^m$, similarly use $L$ at $p$ and full rows elsewhere. Its cost is at most $mh\log p$. Dividing by $U_h$ gives $L/p^hO_p^m$ as a subobject of $W^m/U_h$, and the same construction recovers all closed relations in the indicated finite powers at that depth. At integer depth $n$, $U_n=p^nW^m$. For $\widetilde S$ the image in this interval is precisely its primitive reduction by purity.

**Integral extension criterion.** Let $f:S/U\to T/V$ be a rational morphism with full graph $G\subseteq S\oplus T$. It extends between $\widetilde S/\widetilde U$ and $\widetilde T/\widetilde V$ if and only if
$$
                         D_p(\pi_1,G)=0\quad\text{for all }p.          \tag{9}
$$
If so, its graph upstairs is $\widetilde G$. Indeed the vertical kernel is $\widetilde V$ by (1), and the domain is full by (9). Conversely any graph lifting $f$ lies inside $\widetilde G$, so surjectivity of its first projection forces (9). Containment and equality of domains and vertical kernels give equality of graphs. This proves uniqueness. Thus a rational isomorphism extends invertibly exactly when both projection defects vanish at every prime.

Call a map an isogeny when its generic map is an isomorphism. On the generated domain its index is
$$
 i_p(u)=\ell_p(\operatorname{coker} u_p)-\ell_p(\ker u_p),\qquad
                   i(u)=\sum_p\log p\,i_p(u).
$$
Both nonnegative series before subtraction are finite. The exact kernel-cokernel sequence gives additivity for composition. For a rational isomorphism between specified integral objects take the difference of indices along a representing roof, numerator minus denominator. Both legs are isogenies and a common refinement cancels the ambiguity. Equivalently compare roofs by taking their fiber product over the domain and restricting to the equalizer of the two target maps. All comparison projections are generically invertible. For primitive presentations this gives
$$
                     i_p(f)=D_p(\pi_2,G)-D_p(\pi_1,G) .              \tag{10}
$$
Both projections from $\widetilde G/(\widetilde U\oplus\widetilde V)$ are injective, by the graph conditions in both directions. By (8) and the unit rule at the other primes, any rational scalar $a\ne0$ satisfies
$$
                  i_p(a\,1_E)=r(E)v_p(a),\qquad i(a\,1_E)=r(E)\log|a|.
$$
These are signed transformation laws on all generated subquotients, including presentations with nontrivial local denominators.

## 6. Intrinsic tensor operations

The geometry has a tensor operation on disjoint supports. For subobjects in finite powers take the intersection of the two conditions on rectangular rows, as in [M17294](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L14-L18). Denote it by $\boxtimes$. The rational rank multiplies on generated objects on disjoint supports. The primitive lifts satisfy
$$
                  \widetilde{S\boxtimes T}
                       =\widetilde S\boxtimes\widetilde T             \tag{11}
$$
by (1) and direct sums. Rectangular intersections also define an admissible subobject for a pair of modified inputs by closure. Associativity and symmetry use row permutations. For example, on three factors either parenthesization requires exactly the three sets of slice conditions. The one full row on empty support is the unit. This is an external product with specified supports, without a proposed internal multiplication of coincident flags.

The rational operation extends to subquotients and their morphisms and is exact on disjoint **generated** supports. Disjointness concerns the whole two diagrams: the presenting objects, both full graphs and their output objects. Disjoint input supports alone do not suffice. To verify this fix $T$ in the second factor. A matrix image satisfies $(g\boxtimes1)(S\boxtimes T)=(gS)\boxtimes T$. Inclusion is automatic and equality follows by rank-nullity since the kernel is $(S\cap\ker g)\boxtimes T$. Sums follow by direct sums, meets by intersection, and inverse images by kernels and projections in the restricted ambient rows. The graph formulas of Section 4 now apply, with the full row replaced by $T$. For the other variable use the transposed rectangle. More explicitly the product of $S/U$ and $T/V$ is
$$
      (S\boxtimes T)/(U\boxtimes T+S\boxtimes V).
$$
For two maps the two orders give the same graph by the rectangular conditions on the input-output arrays. To verify interchange, impose the first graph on slices in one direction and the second on slices in the other, on the four address blocks. This is the rectangle of the two full graphs. Project to one input and its intermediate output, or to one intermediate and the final output. By the matrix-image identity these projections are the graphs of the individual operations before quotienting. The joint input projection is onto by that same identity applied twice. Thus the four-block relation realizes both composites on the whole domain. For subquotients, its bare projection need not be the full upstairs graph. Add the vertical output denominator \(0\oplus(U'\boxtimes T'+S'\boxtimes V')\), where \(U',V'\) are the output denominators, to obtain that full graph. The relation already projects onto the whole numerator; the addition saturates only the representatives of the same quotient output. The product ranks of the subquotients multiply by subtracting ranks and using $(U\boxtimes T)\cap(S\boxtimes V)=U\boxtimes V$.

There is stronger integral information when the second factor uses at most two flags on each of finitely many disjoint blocks, as in [AP-003.2](independent-integral-products.md). For primitive subobjects on these supports,
$$
  D_p(g\boxtimes f,S\boxtimes T)=r(fT)D_p(g,S)+r(gS)D_p(f,T)
$$
and every fixed-depth image is given by the coefficient Smith formula there. For a morphism on the second factor this grid hypothesis is imposed on its full graph and the projected endpoints, not just its input. In particular a rational isomorphism $a:S\to S'$ on the first factor has
$$
           i_p(a\boxtimes 1_T)=r(T)i_p(a)
$$
on the primitive models. Its graph is $G_a\boxtimes T$ up to reordering. Apply (10) separately to the two projections. By (9), extension of a map on either factor between primitive subobjects implies extension after tensoring by the identity on the other, under the same support hypothesis. Composition and the uniqueness in (9) give the integral operation on these morphisms. This also proves the sum formula $i_p(a\boxtimes b)=r(T)i_p(a)+r(S)i_p(b)$ for isomorphisms on the indicated primitive models.


**Why disjointness includes graphs.** Take an actual antipodal half split \(M=U\oplus V\) on a nonempty support \(J\). The elementary pair law makes \(\Lambda_p U\oplus\Lambda_p V=O_p\). The rational map \(a=p\,1_U\oplus1_V\) from \(M\) to \(M\) has endpoints of empty support, but its generated graph uses \(J\). Its primitive graph is the graph of the same local diagonal map: the lifted branch graphs lie in it and project onto all of \(O_p\), and the vertical kernel is zero. Thus \(i_p(a)=1/2\). Taking the second factor \(T=U\) on \(J\), the literal operation \(M\boxtimes U=U\) restricts that diagonal graph to \(p\,1_U\), of index \(1/2\), not the factorized \(1/4\). This is an example of overlapping graph supports and does not contradict the disjoint-support theorem.

**Boundaries.** No tensor functor on the entire abelian category of arbitrary modified lattices and torsion is asserted here. Exactness for rational subquotients uses disjoint supports, and the index factorization has the extra grid hypothesis. No common bound on torsion exponents, no continuity of an all-prime height in rank distance and no choice of archimedean metric are used. The axioms here describe an arithmetic geometry with actual integral modifications. Deriving unrestricted placed-tensor functionals and constructing Frobenius and analytic realizations are separate problems.

**Later extension in the signed word realization.** [AP-007.14a](../foundations-rebuild/the-product-of-arbitrary-integral-modifications.md) starts from the primitive product of AP-007.5c and constructs the external image product on arbitrary local towers. [AP-007.14b](../foundations-rebuild/derived-products-of-integral-relations.md) gives the ordinary and derived products on the generated and completed integral graph categories of that realization. On two quotient objects first Tor measures the difference between the cylinder intersection and the image product. [AP-007.14c](../foundations-rebuild/lengths-and-indices-of-integral-products.md) gives the rank-weighted derived index and the first-Tor correction in the ordinary category. The disjointness of the full graph supports is still required.

The [torsion filtration](torsion-prime-depth-filtration.md) gives exact prime and depth tails, including exhaustion of completed torsion at each fixed reduction. The [finite-depth index estimate](isogeny-index-finite-depth.md) distinguishes the actual kernel and cokernel from the kernel and cokernel visible in a reduced map.

The [reconstruction from prime-power tests](geometry-from-prime-power-tests.md) gives a conditional construction of these additive data and a weighted error bound for recovering a primitive lift. Raw finite kernels and the reductions of stable kernels remain distinct.
