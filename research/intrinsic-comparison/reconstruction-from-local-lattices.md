# Reconstruction from local lattices, and invariance under weighted copies

**AP-004.2 · F0.7a / F0.7b.** A reconstruction principle for [the arithmetic category](adelic-subquotients.md). It suggests taking marked local lattices and a common generic rank as basic data. The numerical column scores are then measurable volumes of actual objects. Conversely, in the mixed-alphabet construction of Alpöge, Anonymous and Claude the scores determine the marked systems up to unique isomorphism on their generated sorts. This paper argument also lifts a simultaneous power identity to **all integral precisions** for arbitrary nonnegative replication weights.

We concern ourselves with admissible subobjects, relations, lengths and shifts. No assertion of uniqueness is made for underlying sets of vectors, for extra residue-field enrichments, for the choice of a global degree or for arbitrary solutions of the existence theorems.

## 1. Starting with local objects

Use at each prime $p$ a closed measured lattice system with unit $O_p$ as in [M52314](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52314.lean#L15-L55), with its scalar rule `v001542`. Mark pure subobjects $E_{p,i}\subseteq O_p$ by common names $i$, including the full and zero marks. Use $R_p$ of [AP-004.1, Section 2](adelic-subquotients.md#2-two-local-facts). A single type of compatibility test suffices to define a common rational geometry. Require
$$
          R_p\left(\sum_j B_j E_{p,i_j}\right)
              \quad\text{independent of }p                            \tag{1}
$$
for every integer matrix $B$ and list of marks, allowing repetitions. Here $B_j$ denotes the $j$th column. This is a rank test after saturation. Unsaturated lengths may differ.

**Reconstruction lemma.** Condition (1) gives a common generated rational geometry with uniquely prescribed pure lifts at every prime. Its subobject operations are determined by the tests. For the arithmetic category on this domain assume in addition the finite ordered test in AP-004.1. No tensor functional is required as input to either construction.

**Proof.** At $p$ take subquotients of closed subobjects of $O_p^n$ with closed graphs as in AP-004.1. They form an abelian category by the same graph proof. Divide by the Serre subcategory of $R_p$-rank zero. Rank is additive by (2) of AP-004.1 and rank-nullity. The quotient has faithful rank and is rational linear since every nonzero integer acts invertibly there. Indeed scalar multiplication by $p$ has rank-zero kernel and cokernel, by the presentation by two torsion-free subobjects and reduction modulo $p$.

In the quotient each subobject of the unit power has a pure representative. For a subobject given by a roof take the image of its numerator in the power and then the pure enlargement. This changes rank by zero. Two pure representatives of the same subobject have an intersection of the same rank, hence agree by strictness for comparable pure objects. Here we used that the quotient is exact and that an intersection of pure objects is pure. Thus the rational operations are realized by pure intersections and by saturation of images and sums. A constrained inverse image of a pure object inside a pure object is pure, by the depth condition and commutation of shifts with integer maps. These are exactly the operations (1) of AP-004.1.

At any prime, write a generated expression as $B(D\cap\ker A)$ in the quotient, where $D$ is a list of the marks in separate coordinates and $A,B$ are integral. Take the difference of the two tests
$$
                R_p\left(\begin{bmatrix}A\\B\end{bmatrix}D\right)
                              -R_p(AD).                              \tag{2}
$$
Rank-nullity for the first projection says this is its rank. The normal form follows by recording the witnesses and linear equations for each operation, clearing denominators. In particular intersections, inclusions, and equality of any two expressions are detected by the tests. The generated lattices of rational subobjects and their relation categories agree canonically across primes. This is the common rational geometry. One can work in the rational quotient at any one prime for the generic component in the graph proof of AP-004.1. That proof uses only subobjects, sums, inverse images, images, rank-nullity and exactness of relations. In particular it works internally to an abelian category. This proves the lemma.

In a source realization, (1) is the comparison proved in [M12870, `w111144`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M12870.lean#L29-L35). The passage from ranks of column images to the lift on the dense family of linear relations is visible in [M08215](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M08215.lean#L69-L101). Density supplies the completed rational lattice. The lemma isolates the local input and removes the need to supply a rational system in advance on the generated domain.

## 2. How the mixed-alphabet proof obtains the marks

Now work in the particular power-invariant model [M02596](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M02596.lean#L16-L25), with the local systems chosen as in [M53721](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53721.lean#L19-L45). For a path $x$ write $U_p(x)$ for the local finite-volume lattice of [M21843](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M21843.lean#L19-L46), with $U_p(0)=O_p$. Write $p^t$ for the real shift shrinking at positive $t$. If $B$ has $m$ rows and contains each identity column, the local score is
$$
 \Delta_p(B,x,\beta)=\operatorname{vol}_p
                 \left(\sum_j B_j p^{-\beta_j}U_p(x_j)\right),        \tag{3}
$$
where volume is length over $O_p^m$ minus the reverse length. Here is why the construction has two kinds of objects $U_p(x)$ and $E_{p,x,b}$.

* The column rules yield finite-depth ranks by appending unit columns at height $-t$ and adding $mt$ to (3). This is [M48067, `v301926`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48067.lean#L23-L33). The realization used by [M70853](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M70853.lean#L19-L25) passes through [M47425](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M47425.lean#L16-L21) and [M58714](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58714.lean#L20-L32), removing that depth cut by convergence of volumes. The lattice $U_p(x)$ contains the whole filtration in shifted form.
* The exact two-column equality $\Delta_p=J$ for unit coefficients is [M12870](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M12870.lean#L18-L28). In the proof [M11166](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M11166.lean#L228-L275), compare opposite corners of the cube of $n^2$ independent choices of two paths. The global diagonal distance scales by $n$. An additive error bounded independently of the paths disappears after rescaling the integral of the two-direction positive parts. The local squared-distance inequality comparing diagonals with edges forces the reverse integral bound. Continuity and pointwise domination then force equality. This step uses negative curvature in the metric sense of the CAT(0) inequality, without a common simultaneous eigenbasis.
* The pure lift of the elementary rational step $F(x)_{\ge b}$ is the closed infimum
$$
              E_{p,x,b}=\bigwedge_{\lambda>0}
                       \left(O_p\cap p^{\lambda b}U_p(\lambda x)\right).
                                                                    \tag{4}
$$
Here $\lambda x$ denotes dilation of the path, and the infimum is taken in the closed system. By [M60130](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M60130.lean#L24-L50) the approximants decrease, their capped lengths converge at every fixed depth, and the result is pure of the Gaussian tail rank. Conversely [M60130, `w807556`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M60130.lean#L71-L94) gives the closed supremum
$$
                         U_p(x)=\bigvee_b p^{-b}E_{p,x,b}.            \tag{5}
$$
The inclusion into $U_p(x)$ is immediate from the infimum. Integrating the ranks of the pure levels gives the same volume as that lattice, and strictness gives equality.
* To get (1) from these marks, [M94333](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M94333.lean#L27-L49) compares the integral of the saturated local ranks with $J$, by dilation and bounded column loss. The proof [appends a row identity at a variable cut](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M94333.lean#L91-L147). It then knows the integrals of the desired profiles on every interval. Bounds on a one-sided change by sums of the individual tail changes remove the almost-everywhere ambiguity, even at zero.

This is why the rational and integral comparisons work on the same labels. In particular using only a single unshifted reduction of $U_p(x)$ would omit the dilation in (4).

## 3. What one prime knows

**Theorem.** In this model, all scores (3) at **one** prime determine the entire generated rational geometry, its rank completion and the closed measured local system at that prime. The comparison is an isometry of the sorted subobject lattices respecting the distinguished marks, integral matrix operations, real shifts, all primitive lifts and all relative lengths. The isomorphism with these properties is unique. All prime profiles together therefore determine both categories of AP-004.1, with their index laws.

A restricted form is useful. Take two lists or families of names containing zero and closed under positive dilation, matched compatibly with these two operations. If (3) agrees for all presentations in the names at a given prime, that equality induces the same comparison on the **subsystems generated by those names**. One may use a common indexing set that maps noninjectively to the two lists. A relation between names is detected by the distances. The restricted conclusion concerns generated objects and their closures, without a claim about all modifications using outside marks.

**Rational part.** For $s=(B,x,\beta)$ put $\lambda s=(B,\lambda x,\lambda\beta)$. The source bound [M11166, `w909660`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M11166.lean#L191-L198) and homogeneity give
$$
                  J(s)=\lim_{\lambda\to\infty}
                                   \lambda^{-1}\Delta_p(\lambda s).  \tag{6}
$$
Indeed $0\le \lambda J(s)-\Delta_p(\lambda s)\le C_B/\log p$ with $C_B=\sum_j\log\sum_i |B_{ji}|$ by the row variational bound. In [AP-003.1](ordered-determinant-and-filtered-columns.md) one can use $\tfrac12\log\det(BB^t)$ instead. For arbitrary columns $v$ and step levels $b_i$ put
$$
             R(t)=r\left(\sum_i v_i F(x_i)_{\ge b_i+t}\right).
$$
Append the row identity with zero paths and common shift $d$, keeping shifts $-b_i$ on $v$, and call the resulting geometric score $j(d)$. By [M17294](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L26-L32),
$$
                 j(d)=md+\int_d^\infty R(t)\,dt,\qquad
                 R(d)=m-j'_-(d).                                    \tag{7}
$$
The **left** derivative is essential. The rank profile is left continuous by the individual steps and the sum bound on changes. Use (2) for all rational relations. Inclusion and rank distances follow. For the full family the source has rank density [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L26-L29), so completion is unique.

**Local finite-volume lattices.** Use as generators the shifts of $U_p(x)$, including the shifts of the unit. Make words by direct sum, split-surjective integer image and $A\cap g^{-1}B$. They stay in the finite-volume lattice sort $\mathcal L$ by [M24585](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24585.lean#L15-L43). For any split-surjective integer matrix $V$ and generator list $D$, the volume of $VD$ follows from (3). Append an identity at $-n$, compute the volume of $VD+p^nO^m$ and let $n\to\infty$. The difference tends to zero by [the tails axiom](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52314.lean#L30-L33).

The finite difference formula [M90956, `w124104`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M90956.lean#L273-L283) gives every word volume. A word can be written $B(D\cap\ker A)$ with both $[A;B]$ and $A$ split surjective on the ambient rows. The notation $[A;B]$ means vertical stacking. For a constrained preimage combine two presentations with outputs $B_1,B_2$ by adding the equation $gB_1-B_2=0$ and keeping $B_1$ as output. The new combined ambient map splits because $B_2$ can realize the new equation after $B_1$ is specified. Direct sums and split projections preserve the property. The volume is
$$
          \operatorname{vol}_p([A;B]D)-\operatorname{vol}_p(AD).
$$
This uses the kernel and projection volume identity, without taking a difference of infinite lengths. Thus both directed distances between words are known by subtracting the volume of the intersection, as in [M90956](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M90956.lean#L284-L301).

Factor by distance zero and complete for the sum of directed distances. This gives the closed metric span of the words, denoted $\mathcal L_X$ for a family of names $X$. For all marks it is $\mathcal L$ by [the generation clause](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M21843.lean#L19-L26) and [M90956](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M90956.lean#L268-L270). For completeness, from a Cauchy sequence take a subsequence with summable successive distances. Finite tail meets differ from the first term of that tail by at most the tail sum. The decreasing completeness axiom gives the infinite tail meet, and the increasing axiom applied to these meets gives the limit. The lattice sort is closed by [M24585](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24585.lean#L27-L33). The operations extend continuously by the relative image rule and modularity. Shifts preserve distance and commute with these operations. This determines $\mathcal L_X$ with the operations on it.

**Closed objects.** Put $P_t=p^tO^m$ and $A^{[t]}=A+P_t$. The closed subsystem is
$$
      \mathcal C_X=\{A\in\mathcal C:A^{[n]}\in\mathcal L_X
                                               \text{ for every }n\in\mathbb N\}.
$$
Recover it by taking compatible towers of words in the completed lattice sort,
$$
            L_n=L_{n+1}+P_n,\qquad
       \ell_p(A:B)=\sup_n\ell_p(A^{[n]}:B^{[n]}).                     \tag{8}
$$
This is exactly the limit and relative-length axiom of [M52314](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52314.lean#L22-L33), using the sum formula for relative length. Strictness gives uniqueness and detects the order. The inclusion of the lattice sort itself is given by the same caps. Real caps at $t$ are computed from any integer cap at $n\ge t$. Thus shifting a tower by $s$ uses the cap at $n-s$ followed by shifting. Sums and direct sums are immediate. For integral $g$, use
$$
            (gA)^{[n]}=g(A^{[n]})+P_n .
$$
The expression on the right is a split image of a direct sum. The zero object has tower $P_n$.

For $A\cap g^{-1}B$ take the decreasing sequence of lattices $A^{[n]}\cap g^{-1}(B^{[n]})$. Its closed infimum is the desired one, since being a lower bound amounts to being below $A$ with image below $B$, by (8). Each fixed cap converges in lattice distance to the cap of that infimum by [M38715, `w281191`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M38715.lean#L181-L185). Use a step function of the real parameter for a discrete chain. The same argument with [`w999017`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M38715.lean#L186-L190) handles increasing chains bounded above in the ambient system. In particular for $A\subseteq O^m$ the increasing sequence $O^m\cap p^{-n}A$ recovers the pure enlargement inside the subsystem. This verifies closure and functoriality even where the uncapped distance is infinite.

Equation (4) now recovers the primitive marks. Intersections and pure enlargements recover the generated lifts by Section 1. At each fixed positive depth $t$ the map $S\mapsto(\Lambda_p S)^{[t]}$ is $t$-Lipschitz from rank distance to lattice distance. Indeed it preserves order and scales differences of ranks of comparable objects by $t$, by purity. Compare both inputs with their intersection. This gives the lifts on the rank completion using (8). The reconstruction of both categories on the indicated sorts follows by their graph descriptions. In the reverse direction, (5) recovers the generators from the marks and the shifts. For this supremum one may take rational levels increasing to each real level from below, since shifts are continuous on each capped pure object. Finite joins then form a countable increasing exhaustion bounded by $U_p(x)$. Thus this recovery also takes place in the subsystem. All the extensions from words, caps and ranks are forced, proving uniqueness and compatibility with composition and restriction.

## 4. Arbitrary weights and countably many copies

Take finitely many disjoint source blocks $I_j$. In each choose a path $x_j$ supported on it. Work simultaneously for **all** such tuples. Match the path $\sum_j x_j$ with
$$
                \sum_{j,k} w_{jk}\,g_{jk}x_j,\qquad
            w_{jk}\ge0,\qquad \sum_k w_{jk}^2=1\quad(\text{each }j), \tag{9}
$$
where additions denote disjoint path sums, coefficients denote dilation and each $g_{jk}$ takes the indicated block to a fresh copy. Use the allowed moves of [M73749](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M73749.lean#L228-L241) and mutually disjoint target blocks. Omit zero terms. We first take finite lists. Blocks left untouched can be included with one term of weight one and the identity move.

**Weighted-copy theorem.** In the power-invariant realization, (9) induces an isomorphism as in Section 3 on the subsystems generated by these names, simultaneously at every prime and on the common rational geometry. In particular it preserves the entire unsaturated image of a matrix in the sense of marked subobjects, its gap inside the primitive image at every depth, and every isogeny index on the generated arithmetic category. It commutes with the internal product on disjoint blocks. Countable lists work as well, interpreting the target in the completed systems.

**Proof for finite lists.** The identity of scores for equal weights $1/\sqrt{q_j}$ is precisely `w275510` for all primes in [M02596](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M02596.lean#L16-L25). The move respects zero and dilation by [M73749](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M73749.lean#L248-L272). Suppose each positive squared weight in a block is $a_{jk}/N_j$ with $a_{jk}$ integral. Apply the same identity to the target, making $a_{jk}$ copies of its $(j,k)$ term. The resulting weight is $1/\sqrt{N_j}$. Composing the allowed moves yields exactly an equal-copy presentation of the source. Regrouping and distributing positive dilations use [the path sum laws](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M73749.lean#L123-L158). This proves equality for all rational squares.

For passage to real weights one needs continuity of the scores. For any two labels, in the two-flag law of $F(x),F(y)$ let $X,Y$ denote the two coordinates. Then
$$
 \ell_p(U_p(x):U_p(y))
       =\Delta_p([1,1],(x,y),0)
       =J([1,1],(x,y),0)
       =\mathbb E(X-Y)_+
       \le \operatorname{dist}(F(x),F(y)).                          \tag{10}
$$
The first two equalities are [M70853](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M70853.lean#L26-L38) and [M12870](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M12870.lean#L18-L28). The last equality integrates the upper-step union rank, using centering as in [M01327](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M01327.lean#L21-L27). The bound is Cauchy–Schwarz. For (3) the increase of volume is at most the sum of input directed distances in the corresponding direction, by direct sum and contraction under image. The shifts are fixed. By [M35644](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L22-L41) and [M69452](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69452.lean#L175-L185), the squared flag distance between two choices $w,w'$ in (9) for one tuple is
$$
             \sum_{j,k}(w_{jk}-w'_{jk})^2\,\|F(x_j)\|_2^2 .          \tag{11}
$$
Indeed the pair on a given block comes from two dilations of the same centered flag. Pair laws convolve across blocks. Approximate the squared weights in the product of simplices. Equality of all scores follows. Apply Section 3 **after** taking limits. In particular there is no assumption of rank continuity for an unbounded total index.

**Countable lists.** There are enough disjoint blocks by [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L16-L27). Truncate and renormalize in each block. By (10)–(11) the local lattice names converge in $\mathcal L$, independently of the approximation. The rational cuts at every fixed level converge in rank distance. In detail the rank distance of two such cuts at $b$ equals the probability of disagreement for the two coordinates of the pair law. This is bounded by
$$
       \Pr(|X-b|\le\epsilon)+\epsilon^{-2}\mathbb E|X-Y|^2 .
$$
The marginal has the same centered Gaussian law at every truncation, by normalized weights and disjointness. For positive variance let the approximations converge and then $\epsilon$ decrease to zero. At zero variance both cuts are identical even at zero. Rank completeness and the Lipschitz bound on capped lifts give the limits, also for every generated expression by rank contraction in each argument of the operations.

For clarity, the limiting isomorphism on finite-volume lattices follows directly by completing words in the limiting names. Every word distance is the source distance, by continuity and the finite result. Extend by (8). On rational expressions take the analogous isometry by rank limits. These isometries match primitive lifts. Indeed the isometries for the finite approximations converge on each lattice word, hence on its closure by the triangle inequality. Apply this to each cap of a primitive lift, and use the capped Lipschitz bound on the rational side. This avoids interchanging a dilation infimum with a limit of paths. It also shows that the image consists of the subsystem generated with these limiting names. No assertion that a countable sum is a finite path is needed.

Finally, products on separate supports are given by intersections of rectangular row and column conditions, so compatibility follows from the construction. Iterating the operation multiplies weights along each branch. The resulting comparison agrees with the single refinement by uniqueness, first for finite lists and then by square summability. This proves the theorem.

## 5. A countable determining family of small linear tests

In the mixed-alphabet model it is enough in (3) at a prime to use paths with rational jump locations, rational shifts and matrices containing the identity with entries in $\{0,1,-1\}$, **at most four** nonzeros per row and **at most three** per column. There is no bound on the number of rows. These data are countable, up to reindexing. All comparisons in Section 3 on the full model already follow from this family.

First, the support sets and finite partitions are countable in total. Indeed each positive-time partition factors through the selected finite coordinates and at nonpositive times the partition is recovered from one on those coordinates by meeting with equality off the block. The finite-range, monotone and left continuity conditions are [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L16-L43) and [the path axioms](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L61-L72). Keep the ordered chain of values and move each jump by at most $\epsilon$ to a rational location, preserving signs, order and any jump at zero. The two paths are compatible in the sense of [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L86-L96). Their inverse entropy profiles differ by at most $\epsilon$ almost everywhere, since the nonempty upper sets in the definition of the inverse have the same endpoints up to those displacements. By [the chain covariance rule](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L43-L47), their squared flag distance is bounded by $\epsilon^2$ times the entropy of the full block. Use (10) to pass to limits. Changing a shift by $\delta$ changes a single input by lattice distance $|\delta|$, by the unit-row volume rule and comparability. Thus real shifts are recovered as well.

For the matrix reduction, put $D=\bigoplus_j p^{-\beta_j}U_p(x_j)$ and write the target as $BD$ in $m$ rows. Record the successive definitions of $a$ auxiliary variables $y$ by copying, negating and adding the input variables $x$ and already defined variables. Use a fresh variable for each use beyond two, organized in a binary tree of copies. Use distinct arguments in a binary addition, and distinct final output variables. We can compute any integer matrix this way, using a zero equation for zero if necessary. In matrix form the equations are $Ly=Px$, the outputs $Ry$, with $L$ unit lower triangular and $R$ selecting the outputs. Thus $B=RL^{-1}P$. Test
$
          \begin{bmatrix}-P&L\\0&R\end{bmatrix}
$
with input $D\oplus p^{-N}O^a$ and append an identity in all $a+m$ rows at height $-N$ (lattice $p^NO^{a+m}$), for positive integers $N$. The definition of each variable uses at most two arguments, so gives at most three entries before appending the identity. Each variable is used at most twice, counting selection as a use. This gives both sparsity bounds.

The test volume minus $aN$ tends to $\operatorname{vol}_p(BD)$. To see this, replace $D$ temporarily by $D_N=D\cap p^{-N}O^n$, with $n$ the input count. The change in test volume is at most $\ell_p(D:p^{-N}O^n)=o(1)$ by the tails axiom. Subtract $RL^{-1}$ times the first block of rows from the last. This is unimodular, preserving volume and the appended summand. The first output now ranges freely over $p^{-N}O^a$ for every input in $D_N$, since $L$ is unimodular. The remaining output is exactly $BD_N+p^NO^m$. Its volume differs from that of $BD+p^NO^m$ by at most the same tail bound. Finally $BD$ is a finite-volume lattice because $B$ contains an identity, so the last cap can be removed. This calculation uses both tails. A uniform bound on the exponents of all the original lattices would be unnecessary.

Consequently even the numerical input to the reconstruction can be read using only local linear equations of bounded arity. The assertion is one of determination and gives no computable modulus for all the limits.

**Scope.** The argument uses the particular power and generation clauses of the mixed-alphabet proof. It need not hold for arbitrary enlargements of a solution of `v746865`. The category transported by (9) uses local modifications in the specified subsystems. An arithmetic degree involving a chosen archimedean metric has an additional invariance problem, even when every individual finite-place index is unchanged.
