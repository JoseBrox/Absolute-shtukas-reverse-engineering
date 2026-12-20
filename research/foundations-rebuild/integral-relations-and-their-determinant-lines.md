# Integral relations and their determinant lines

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5a124131ff8ae62c271fd9b0b2c4bbec79d641b7/research/foundations-rebuild/integral-relations-and-their-determinant-lines.md).*

**AP-007.12a.** Start with finite sets, spans and **reversal of the spans**. Use equations on their integral linear combinations, allowing shared variables, quotients and changes of lattice. On these presentations we can recover a real volume from finite modifications. More precisely, for a lattice $L$ in a presented space $P$ there are two lattices in its dual. One is the ordinary dual. The other comes from reversal. Their relative index, with a factor of one half, is the degree. This fixes the real volume without specifying a real norm for each new space.

The construction gives a determinant line, exact composition through witnesses, a correction for saturation, and a product rule with the higher torsion terms. All of these hold **at each prime**. A finite list of modifications also recovers the full singular value polynomial of a map. Neither a tensor price nor an asymptotic comparison inequality enters the construction.

The algebra here uses classical [determinant lines](https://stacks.math.columbia.edu/tag/0FJI), Gram determinants, the coarea identity and the Künneth formula. The purpose is to isolate a possible starting object, specify exactly what forces its metric, and give tests for comparison with the measured theory. The finite presentations and their reversals are essential. The construction alone gives no descent of this degree to all measured objects.

## 1. What the words supply

An arrow from a finite set $X$ to a finite set $Y$ is a span $X\leftarrow T\to Y$, up to bijection of $T$ over the two sets. Compose by fibre product over the middle set. Add by disjoint union of the middle sets and take the group completion of each additive monoid. The result is the integer matrix category in word coordinates. In fact the fibres over $X\times Y$ give independent nonnegative counts, the singleton spans give the matrix units, and a fibre product multiplies matrices. The endomorphisms of the one-point set are $\mathbf Z$. Reversal gives transpose. Disjoint union of objects gives direct sum and Cartesian product gives the tensor product, including the interchange on maps. Thus both integer linear algebra and the based multilinear operations come from this datum.

Write $W_X=\mathbf Z[X]$. The pairing between two points of $X$ obtained by reversing one point and composing with the other is their equality indicator. Equivalently, on the function algebra of the set it is
$$
                     (u,v)\longmapsto\operatorname{Tr}(m_{uv}),
$$
where $m$ denotes multiplication of functions. Both descriptions are integral. The pairing is positive definite over the ordered field $\mathbf Q$, since the square of a vector is a sum of squares. A separate signed pairing between two marked objects can be retained as an arrow. It need not be positive and will not be substituted for this pairing.

Take rational systems of equations on finite direct sums of word spaces. Use
$$
               P=K/J,\qquad J\subset K\subset W_{X,\mathbf Q}.
$$
Allow a full lattice $L\subset P$ given by integral equations, images, or any finite change of lattice (also allowing denominators). A subquotient retains its presentation. The linear dual of $P$ is presented by $P^\vee=J^\perp/K^\perp$ via the word pairing. The subspace
$$
                           H=K\cap J^\perp
$$
maps isomorphically to both quotients. The map between them is written $b_P:P\to P^\vee$. These assertions follow from $K=J\oplus H$ and $J^\perp=H\oplus K^\perp$. Both decompositions are over $\mathbf Q$ and use only the equality equations and orthogonality to the specified vectors. Use the actual image lattice in $P$. Replacing it by a larger lattice of representatives in $H$ can change the answer.

Iterate this construction for subquotients. If a quotient is formed in stages, its final representative is orthogonal to the entire discarded space. This follows by splitting the discarded space into the first kernel and its orthogonal complement inside the full kernel. Thus flattening a nested subquotient agrees with the one-step presentation. Products use $H\otimes H'$ inside the word product and have $b_{P\otimes P'}=b_P\otimes b_{P'}$. For example, for two quotients the kernel in $K\otimes K'$ is $J\otimes K'+K\otimes J'$, whose complement is exactly $H\otimes H'$.

**Real uniqueness.** Require the point to have norm one, reversal to give adjoints on word maps, subspaces to have the restricted form, and quotient duals to have the restricted dual form. These requirements force the real scalar product to be the one induced by $b_P$. Indeed use the adjoint requirement on pairs of point maps first. It fixes the entire word matrix. On quotients, duality gives exactly the least-representative norm on $H$. This is an existence and uniqueness statement for the specified operations. It does not impose that a map obtained by eliminating a witness be an isometry.

Without reversal or equivalent extra data one encounters a basic obstruction. No positive form on a rank-two free lattice is invariant under every integral automorphism, since all $e_1+n e_2$ would have the same norm. Retaining all additive equations with their solution modules up to simultaneous change of coordinates cannot select a positive form in that sense. In the construction above a change of presentation transports the reversal as well. If it does not, agreement must be tested.

## 2. A degree forced by integral modifications

For two full lattices $U,V$ in the same rational space use
$$
       [U:V]_p=\ell_p(U/(U\cap V))-\ell_p(V/(U\cap V)),
$$
where $\ell_p$ is the length of the $p$-primary part. Equivalently use any common full sublattice in place of the intersection. This gives the cocycle identity for three lattices. The dual lattice $L^\vee$ consists of the functionals integral on $L$. Put
$$
 \boxed{\quad \deg_p(P,L)=-\tfrac12 [L^\vee:b_P L]_p,\qquad
          \deg(P,L)=\sum_p\deg_p(P,L)\log p .\quad}                \tag{1}
$$
This compares actual submodules. All nonzero terms have finite support. Positive length on a finite module is counted with positive sign. For a finitely generated group $M$ with its rational part presented as above use
$$
   \deg_p M=\ell_p(M_{\rm tor})+\deg_p(M_{\mathbf Q},M/M_{\rm tor}).
$$

**Rigidity.** On free lattices (1) is the unique rule with the following three properties.

* Passing from $L$ to a finite-index sublattice $L'$ decreases the degree at $p$ by $\ell_p(L/L')$.
* Passing to the presented dual with lattice $L^\vee$ negates the degree.
* The identification $b_P$ with the reversed presentation, carrying $L$ to $b_P L$, preserves the degree.

Indeed the first property compares $L^\vee$ and $b_P L$ in the same space. The other two give opposite values there, forcing (1). In a lattice basis the matrix of $b_P$ is a positive symmetric rational matrix $B_P$, and
$$
                [L^\vee:b_P L]_p=v_p(\det B_P).
$$
Clear denominators and diagonalize the inclusion, subtracting the cost of the clearing. In the dual basis the reversed pairing has inverse matrix. A lattice change by $C$ multiplies the determinant by $(\det C)^2$. These observations prove all three properties. More generally the value is invariant under every integral identification preserving the indicated pairings.

The line is $\det L=\bigwedge^{\operatorname{rk}L}L$, with the pairing induced by $b_P$, including the usual trivial line in rank zero. For any generator $\omega$,
$$
             -\deg(P,L)=\log\|\omega\|
                       =\tfrac12\log\det B_P .                    \tag{2}
$$
Indeed the product of $p^{v_p(\det B_P)}$ is the positive rational number $\det B_P$. Hence the real determinant norm is recovered from the finite modifications, with the normalization fixed on the point. In positive rank even the metric can be tested using degrees on the lines through basis vectors and their pairwise sums, by polarization. All line lattices here are generated by the indicated vectors. This is a finite test for metric descent between **two** presentations of a lattice with a proposed identification.

For an unweighted word lattice $W$ and $L\subset W$, let $\bar L$ be its saturation. A useful form of (1) is
$$
  -2\deg_p(L)=2\ell_p(\bar L/L)
             +\ell_p\big(W/(\bar L+\bar L^\perp)\big).             \tag{3}
$$
The integral orthogonal is taken in $W$. Every integral functional on the primitive $\bar L$ extends to $W$, so $W/\bar L^\perp=\bar L^\vee$ under equality. Then use the modification formula. In particular a primitive subspace can have nonzero height. The second summand is exactly the finite cost of splitting it from its perpendicular.

For the comparison with [AP-007.8e](signed-contractions-and-the-starting-volumes.md), an integral array $T$ in word coordinates is one vector of the Cartesian product. For $T\ne0$, the line lattice $\mathbf ZT$ has $-\deg=\log\|T\|_{\rm F}$, including the content of $T$. Thus the real coefficient term used there is forced at this level. The based legs and equality operations still matter, as in the [finite parallel comparison](reading-a-finite-word-metric-by-parallel-equality.md).

## 3. Recovering map norms and composing relations

Let $u:P\to Q$ be rational. Define $u^\dagger=b_P^{-1}u^\vee b_Q$ and
$$
      D_u(z)=\det(1+z u^\dagger u),\quad
      j_p(u)=\tfrac12 v_p([z^r]D_u),\quad r=\operatorname{rk}u .
$$
For rank zero the coefficient is one. The polynomial and in particular $j_p$ need no real input. For $z=0,1,\ldots,\dim P$ compare the lattices
$$
                   b_P L,\qquad (b_P+z u^\vee b_Q u)L
$$
inside $P^\vee$. The relative indices in this order are $v_p(D_u(z))$. The positive rational evaluations recovered by the product formula determine the polynomial by interpolation. Over the reals the roots determine the nonzero singular values, with multiplicity, since the factors are $1+z s_i^2$. In particular
$$
                  \sum_p j_p(u)\log p=\log\prod_{i=1}^r s_i .       \tag{4}
$$
This operation uses the graph with its fixed source and target presentations. An unpointed terminal change of basis is a different test.

For $u:L\to M$ integral, let $K=\ker u$ and $I=uL$ have their restricted presentations. The exact coarea identity is
$$
              \deg_p L=\deg_p K+\deg_p I+j_p(u).                   \tag{5}
$$
To check it, extend a basis of $K$ by lifts of a basis of $I$. The Gram determinant on the lifts after projection off the kernel equals $\det B_L/\det B_K$. The induced map from the orthogonal complement of the kernel to its image has squared determinant ratio $\det B_I\det B_K/\det B_L$. It is precisely $[z^r]D_u$, by diagonalizing the real positive operator on that complement. This is an equality of rational numbers, so it holds after taking every valuation. Formula (5) follows. If $I$ is replaced by its saturation, its degree increases by the length of the lost quotient. Also
$$
               \deg_p M=\deg_p I+\deg_p(M/I)                       \tag{6}
$$
for the quotient presentation. Indeed this holds first on the saturation by a basis extension and orthogonal projection. The torsion term in $M/I$ then gives exactly (6).

**Shared witnesses.** An integral relation between two presented lattices is a submodule of their direct sum, with both projections. Given relations $R_i\subset X_{i-1}\oplus X_i$ for $1\le i\le s$, form
$$
     d:\bigoplus_i R_i\longrightarrow\bigoplus_{i=1}^{s-1} X_i
$$
by the differences of adjacent copies of each middle variable. Write $P_0=\ker d$, $Q_1=\operatorname{coker}d$ and $e:P_0\to X_0\oplus X_s$ for the outside projection. Use the actual image $T=eP_0$ and put $E=\ker e$. Thus the quantified variables have to agree integrally. The matching space $P_0$ uses the restricted direct sum pairing, including **both** occurrences of every shared variable.

There is a determinant identification over $\mathbf Q$, up to the conventional ordering sign,
$$
  \bigotimes_i \det R_i\otimes\left(\bigotimes_{i=1}^{s-1}\det X_i\right)^{-1}
       \simeq \det E\otimes\det T\otimes(\det Q_{1,\mathbf Q})^{-1}.
$$
Here and below take rationalizations in a rational line identification. This follows by the two kernel-image sequences and the cokernel sequence of $d$. For integral lattices with their pairings, including any torsion on the right, the precise formula is
$$
 \boxed{\quad
  \deg_p T=\sum_i\deg_p R_i-\sum_{i=1}^{s-1}\deg_p X_i
          +\deg_p Q_1-\deg_p E-j_p(d)-j_p(e).
 \quad}                                                             \tag{7}
$$
Apply (5) to $d,e$ and (6) to $\operatorname{im}d$. If the desired result is $\bar T$ add $\ell_p(\bar T/T)$ on the right. The image term, witness kernel, unsolved equations and two map terms are distinct even at finite rank.

This proves consistency under elimination. In a parenthesized composite always keep each raw image as a relation in the two surviving variables. Its elements have precisely the required integral witnesses, so every final image is $T$ in the same outside word space. Formula (7) for any successive elimination must therefore add to the simultaneous formula at every prime. If a middle image is saturated and then used for a further equation, new witnesses can enter. A correction at the final output alone need not describe that operation. For example, the relations $y=2x$, $y=3z$ give $3\mid x$. Projecting the second relation to $y$ and saturating it before testing the first loses this condition. The [integral linking computation](../intrinsic-comparison/CP-S-Struct-integral-self-dual-relations.md) exhibits the role of the actual middle lattice for self-dual relations.

For instance take $y=2x$ and $y=4z$ on three word lines. The two graph determinants are $5,17$. The matching image has index two, the matching kernel has generator $(2,4,4,1)$, and the reported image has generator $(2,1)$. The squared Jacobians are $148/85$ and $5/37$. Thus the output Gram determinant is $85\cdot(148/85)\cdot(5/37)/2^2=5$. The contributions at 17 and 37 disappear at their respective places and the factor of four is canceled by the finite cokernel.

The same proof applies to a single system of equations on a lattice of unknowns with a map to reported variables. Take $d$ to be the equations and $e$ the restriction of the reporting map to their kernel. In particular any two systems giving the same output lattice in the same rational presentation have the same corrected degree, regardless of the choice of hidden variables.

## 4. Complexes and independent products

Take a bounded cochain complex $C$ of presented finite free lattices. Present the rational cohomology by the kernel modulo the image and keep **integral** cohomology including torsion. Set
$$
     \chi_p(C)=\sum_i(-1)^i\deg_p H^i(C),\qquad
     r(C)=\sum_i(-1)^i\operatorname{rk} H^i(C).
$$
Writing $Z^i=\ker d^i$ and $B^{i+1}=\operatorname{im}d^i$, (5) and (6) give
$$
             \chi_p(C)=\sum_i(-1)^i
                         \big(\deg_p C^i-j_p(d^i)\big).             \tag{8}
$$
The terms $\deg_p B^i$ cancel. This is the norm and lattice correction between the two descriptions of the rational determinant of cohomology. For example, the complex of multiplication by a positive integer $a$ from degree $-1$ to degree zero on the point has $\chi_p=v_p(a)$.

For the ordinary total tensor complex, with the direct sum of the product presentations,
$$
         \boxed{\quad
           \chi_p(C\otimes D)=r(C)\chi_p(D)+r(D)\chi_p(C).
         \quad}                                                      \tag{9}
$$
Here is a verification including the metric on the free part. Over $\mathbf Q$, decompose each degree into boundaries, the orthogonal representatives of cohomology, and the perpendicular to the cycles. The differential is an isomorphism from the third summand to the next boundary space. In the total tensor the products of the cohomology representatives are cycles orthogonal to boundaries, and all other summands are acyclic by the two-term splittings. This gives the isometric rational Künneth map.

Over $\mathbf Z$, the Künneth sequence for complexes of free modules splits as groups, with the canonical tensor inclusion and a $\operatorname{Tor}_1$ term one degree lower than the sum of input cohomological degrees. One can check this by choosing Smith bases for $B^i\subset Z^i$ and lifts of a basis of $B^{i+1}$ in $C^i$. This splits the complex integrally into free one-term summands and two-term scalar maps. Two finite cyclic factors of orders $a,b$ contribute $\mathbf Z/\gcd(a,b)$ in both adjacent degrees. Their lengths cancel. A finite factor with a free factor contributes its length times the free rank with the indicated sign. On free quotients the canonical tensor map is an integral isomorphism. Its Gram determinants obey the usual product rule, which completes (9).

These formulas distinguish tensoring relations with their equations retained from multiplying just the numerical ranks of their visible images. The cohomological degree is invariant when the induced maps on cohomology preserve the lattices and their rational pairings. An arbitrary abstract quasi-isomorphism need not preserve the metric.

## 5. The dyadic quartet on the original words

Use the four actual pole marks from [the OR3 comparison](a-labelled-bridge-at-two-and-seven.md#2-why-coordinate-cuts-alone-cannot-work). In the eight-word lattice $V$ put $a=e_2+e_3,\ b=e_4+e_5,\ c=e_6+e_7$. The four columns are
$$
                 e_0,\quad e_0-a-c,\quad e_0-a-b,\quad e_0-b-c.
$$
Write $L$ for their span. Its saturation $S=\langle e_0,a,b,c\rangle$ has Gram determinant eight by word equality. The four columns have determinant of magnitude two in $S$, so $V/L=\mathbf Z^4\oplus\mathbf Z/2$. In particular $-\deg_2 L=5/2$ and $-\deg_2 S=3/2$.

For $k\ge1$ take the sum $T_k\subset V^{\otimes k}$ of the $k$ terms with $L$ in one slot and $V$ in the rest. The visible quotient is $(V/L)^{\otimes k}$. Its free rank is $4^k$ and it has $5^k-4^k$ order-two summands. Its free metric is the product of the quotient metrics on $V/S$, by orthogonal projection. Consequently
$$
 \begin{split}
      -\deg_2\bar T_k &= \tfrac32 k 4^{k-1},\\
      -\deg_2 T_k     &= \tfrac32 k 4^{k-1}+5^k-4^k,\\
      \chi_2\big([L\to V]^{\otimes k}\big)&=\tfrac52 k4^{k-1}.
 \end{split}                                                         \tag{10}
$$
In the last line $V$ is in degree zero. All three expressions vanish at the other primes with the corresponding subscript. For the actual two-word OR join the three numbers are **12, 21 and 20**. The first is the splitting cost in (3) after division by two. The second includes the nine extra dyadic factors, and the third retains also the negative contribution of $\operatorname{Tor}_1(\mathbf Z/2,\mathbf Z/2)$.

More explicitly for $j>0$ the number of copies of $\mathbf Z/2$ in degree $-j$ of this tensor complex is
$$
                \sum_{s=j+1}^k\binom{k}{s}4^{k-s}\binom{s-1}{j}.
$$
Choose $s$ finite summands after the integral two-term splitting. The tensor of $s$ copies of multiplication by two is the Koszul complex of $(2,\ldots,2)$, integrally equivalent by subtraction to that of $(2,0,\ldots,0)$. This proves the count. The witness correction already changes the exponential growth in (10).

The [exact replay](check-integral-relation-degrees.py) checks (7) for 77 pairs of graph slopes including $(2,4)$, the signed torsion counts for $1\le k\le19$, and the Gram determinants and Smith factors for the literal quartet and its two-word join. Run it with Python 3 and SymPy.

## 6. Scope

The ordinary free degree here is the negative log covolume. For example, on a rank-$m$ row lattice given by independent integer rows of $B$ it is $-\tfrac12\log\det(BB^t)$. The image lattice and its primitive closure must still be distinguished. Replacing the point blocks by repeated word coordinates or rationally scaled coordinates gives rational weights. A specified real limiting metric requires control of those weights and of the limit.

Equations (1)–(9) explain how the finite-place and real terms can come from the same **reversible** integral presentation. They apply to the individual finite presentations, not automatically to their limits in a rank distance. In particular we have not deduced that an abstract measured flag carries such a reversal, that all prime sums commute with dimension normalization, or that a normalized terminal scalar determines its original word points. Those are additional descent questions. Paper proof.
