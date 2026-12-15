# CP106-D. Arithmetic of a replicated flag and two additional subspaces

[Checkpoint](../../checkpoints/CP-106-arithmetic-of-noncommuting-flags.md) · [CP105-R/D](four-letter-filtrations.md) · [Old lattice counterexamples](replicated-boolean-torsion.md) · [Earlier column estimates](parity-powers-and-entropy.md)

## 1. Scope and answer

**Theorem.** In the characteristic-zero rank construction of CP105-R/D take an arbitrary chain of steps $F$ and two further subspaces $A,B$ of the same coefficient. The steps may already be formed on products, with arbitrarily many factors carrying all three orientations. Keep the chain and the two subspaces as the named inputs, together with the zero and full objects. Allow every finite diagram made from them using joins, intersections, external row sums, images and inverse images by rational row matrices, including all kernels. There is a replacement integral structure on this generated system with the following properties.

1. Every rational rank and rational incidence of these diagrams agrees with the original rank model. The replacement uses genuine saturated lattices and integral row maps. Normalized local lengths, all their prime-weighted sums for fixed templates, elementary reductions and an additive degree are well defined. On elementary steps the degree is **zero**. It is nonpositive on all generated spaces, satisfies the injection and cut inequalities of M33392, and is invariant under reindexing and the named symmetries.
2. There is a common bound for prime support and Smith exponents in any fixed integral template. It is independent of the number of copies, of the chain length, and of the cuts. Hence there is uniform integrability for the actual indices of this new realization. Every power identity of CP105-R/D on these rational inputs transfers to the arithmetic quantities for the corresponding diagrams, at all primes together.
3. The successive-column inequality holds with one weight matrix for the sum over all primes. The weighted comparison holds for groups whose filtration steps are among these named inputs, including arbitrary shifts. For instance one can take a full filtration and two two-level filtrations. Restriction to a sublist of cuts gives the same arithmetic data on diagrams in the retained language. A single real-indexed flag and two fixed steps are allowed, with no bound on the number of times the same inputs may be reused.

A named subspace may itself be the result of a calculation in a larger rational model. The theorem preserves it as a subspace, without automatically preserving the integral calculation that produced it. In particular it applies to **any three elementary steps** at arbitrary thresholds. It changes the lattice before measuring the local defects. It is not a bound for the old tensor lattice. Three whole filtrations with many cuts on each, simultaneous independent tensor presentations of arbitrary enlarged diagrams, and the entire action mixing different blocks are still outside this theorem.

The decomposition used here is the classical type $D$ case of the finite-type classification of multiple flags. See Magyar, Weyman and Zelevinsky, [*Multiple Flag Varieties of Finite Type*, Theorems 2.2–2.9](https://users.math.msu.edu/users/magyarp/papers/FinTypeFlags.pdf). We include an elementary version over arbitrary fields, explicit multiplicities from diagram ranks and the arithmetic argument. The target inequalities come from [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L24-L72), [M33392](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean#L45-L59) and M64137 as specified in CP099-D. We use no existence theorem for an arithmetic rank system or degree from that source.

## 2. Splitting the diagram before assigning an integral cost

First use one finite-dimensional coefficient $E$ over any field and write
$$
          0=F_0\subseteq F_1\subseteq\cdots\subseteq F_s=E,
                       \qquad A,B\subseteq E.
$$
Only the following summands are needed.

- A line, with each of $A,B$ full or zero, and one jump of $F$.
- A plane, with $A=\langle e_1\rangle$, $B=\langle e_2\rangle$, and $F$ jumping from zero to $\langle e_1+e_2\rangle$ at $i$, and from there to the plane at $j>i$.

Put $T=A+B$ and $I=A\cap B$. Split off a complement to $T$ adapted to $F$ by lifting a filtered basis of $E/T$. Next split off $I$ in $T$ using a basis adapted to $F\cap T$ and $I$. Since $A$ and $B$ contain $I$, any such section respects both inverse images. On the quotient we have complementary spaces $U=A/I$, $V=B/I$ and the induced flag $G_i=((F_i\cap T)+I)/I$. For each $i$ put
$$
 P_i=\mathrm{pr}_U G_i,\quad R_i=G_i\cap U,\qquad
 Q_i=\mathrm{pr}_V G_i,\quad S_i=G_i\cap V .
$$
Choose a common basis of the flags $P,R$ on $U$. Such a basis follows by taking complements in $P_i\cap R_j$ to the sum of the two previous intersections and inducting on $i+j$. Each basis vector $x$ has first indices $i,j$ for $P,R$ with $i\le j$. For $i=j$ it gives a line in $U$. Otherwise choose $(x,y)\in G_i$. Then $y\in Q_i\cap S_j$, since $(x,0)\in G_j$.

Here are the details ensuring all the chosen partners work together. For each $l$ the relation $G_l$ identifies $P_l/R_l$ with $Q_l/S_l$. These isomorphisms commute with the successive inclusion-induced maps of quotients. The partners of precisely the active vectors $i\le l<j$ form a basis modulo $S_l$. To see that the partners dying at $j$ are independent in $S_j/S_{j-1}$, use the basis at $l=j-1$ and the kernel of the map to $Q_j/S_j$. Complete them to a basis of $S_j/S_{j-1}$. These extra vectors give the remaining pure $V$ lines. Thus $S_l$ is spanned by the partners already dead and the extra lines born by $l$, and $Q_l$ is obtained by adding the active partners. This proves the claimed decomposition, including all ties and zero-dimensional cases.

**Multiplicities require no choice of basis.** For $a\le b$ put
$$
             d(a,b)=\dim P_a-\dim(P_a\cap R_b).
$$
It is the number of pairs born by $a$ and dying strictly after $b$. The number of planes of type $(i,j)$, $i<j$, is
$$
       d(i,j-1)-d(i-1,j-1)-d(i,j)+d(i-1,j).
$$
The line counts follow from the increments of $F$ on $E/T$, on $I$, on $R$ and on $S$, subtracting the deaths from the last two. All these dimensions are rational lattice expressions in the original diagram. For example $P_a$ is represented modulo $I$ by $A\cap ((F_a\cap T)+B)$, and $R_b$ by $(F_b\cap A)+I$. This also proves invariance under every rational comparison preserving the finitely many indicated ranks.

## 3. Realization on the completed rank object

At each finite stage and sample of CP105, replace the line and plane summands by the indicated integral models. Equivalently pull their direct sum lattice back through a rational isomorphism of the entire marked configuration. Such an isomorphism need not be integral in the previous tensor basis. For each summand type $\alpha$ of dimension $d_\alpha\in\{1,2\}$ let
$$
       \mu_\alpha=\lim_{\mathcal U}
          \mathbb E\frac{d_\alpha m_\alpha}{\dim E}
$$
where $m_\alpha$ is its multiplicity and the ultrafilter is the one used for the rational ranks. There are finitely many types at each fixed finite set of cuts. The preceding formulas establish existence, nonnegativity, sum one and invariance under the CP105 power comparisons. Crucially these are **masses in the rational model**. We do not import the possibly different decomposition of the old characteristic-$p$ tensor.

Evaluate a diagram on the standard summands. In each summand use dimension divided by $d_\alpha$, then average with $\mu_\alpha$. Every operation in Section 1 commutes with the common direct sum, including rational inverse images under a row map tensored with the identity. Thus the rational ranks agree exactly. If two expressions represent the same rational subspace up to rank distance zero then in each positive-mass type their symmetric difference has dimension zero. They agree there as subspaces. Consequently the lattice, image comparisons, reductions and degree of Section 4 are defined on the represented spaces, not merely on their expressions.

For a rational subspace $S$ in a row object on type $\alpha$ use
$$
 L(S)=S\cap(\mathbb Z^{d_\alpha})^r,\quad
 L_p(S)=L(S)\otimes\mathbb Z_p,\quad
 \overline S_p=L(S)\otimes\mathbb F_p .
$$
Saturation makes the last space a subspace of the ambient reduction. Extension to $\overline{\mathbb F}_p$ is harmless. For an integral row map $t$, intersection with inverse image commutes with the local assignment by taking the defining integral points. There is an inclusion $tL_p(S)\subseteq L_p(tS)$ with finite quotient. The dimension lost by the image after reduction is the number of positive local Smith exponents and is at most their sum. Scalar multiplication by $q\ne0$ shifts by $v_p(q)$ on these local lattices. The construction respects row sums, and every two named steps have a common unimodular basis in each type. Their join is therefore exact over the local integers. No blanket exactness under all maps is asserted.

For any fixed finite diagram template the lattice data at its input positions range over finitely many actual choices in rank at most two, irrespective of how long a larger flag is. Therefore the output inclusions have a common finite list of Smith forms. This proves both uniform tail assertions, also before taking the limit in the **replacement** lattices. For example one can compute a uniform bound by enumerating the choices in $\{0,\mathbb Z e_1,\mathbb Z e_2,\mathbb Z(e_1+e_2),\mathbb Z^2\}$, computing all saturated intersections and integer maps in the template, and taking the product of the nonzero invariant factors. The resulting integer bounds the contributing primes and controls their depths. At any fixed modulus the relative lengths are ordinary lengths on free coefficient spaces. Arbitrary repetitions of the same summands only change their masses.

Forgetting a cut leaves a plane of the same form if its intermediate line is still marked and both anchors remain. Otherwise it splits into lines by a unimodular basis using the retained directions. The same holds for forgetting an anchor. Section 2 identifies the new multiplicities uniquely. Hence the local row operations, individual Smith lengths, reductions and supported rank calculations agree on restriction. On a triple of isolated steps the choice of which arm is called the chain is also immaterial, since every permutation of the three lines is realized integrally, up to harmless signs. This gives compatibility on common **named** subdiagrams. It does not identify a newly imposed primitive lattice on an arbitrary derived subspace with an independently chosen marking in every other diagram.

## 4. A degree compatible with forgetting cuts

An ordinary determinant degree for the plane suffices for bounds on a fixed list but need not agree with the split degree after unmarking a line. The following correction is useful.

On a line take the standard Euclidean metric. On a plane take the determinant-one reference Gram matrix
$$
             G_0=3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
Include three more determinant-one metrics, one for each pair of the marked primitive generators, making that pair orthonormal. Put $f_G(S)=d_\alpha^{-1}\log\operatorname{vol}_G L(S)$, using orthogonal row sums. Write $f_0$ for the reference. These heights are nonnegative. For $G_0$ every nonzero primitive line has length at least $(4/3)^{1/4}$, and the plane has covolume one. For each other metric this is the usual unit lattice. Stability on row sums follows by projecting off a row and inducting on the kernel, since projection after removing the kernel cannot increase volume and the image is contained in its saturation.

Decompose $S$ along its finest partition of the row coordinates for which it is a direct sum of its restrictions. This partition exists because the diagonal coordinate projections preserving $S$ form a Boolean algebra, closed under composition and complement. On each part $C$ take the minimum over the available metrics and put
$$
       f_*(S)=\sum_C\min_G f_G(S_C),\qquad
       \deg S=-\sum_\alpha\mu_\alpha f_{*,\alpha}(S_\alpha).
$$
In this formula the first operation is on each coefficient type separately. The finest partition makes this prescription additive under external row sums, even if different summands prefer different metrics. The metrics form a permutation-invariant set under the three-line symmetry. All elementary steps have zero degree since a primitive marked generator can be made a unit. Thus the bound by negative binary entropy holds automatically.

**Agreement with the split prescription.** If the diagram uses at most two lines in a plane, every resulting $S$ has form $X\otimes u+Y\otimes v$ for the retained unimodular pair $u,v$. A missing second line can be chosen arbitrarily among the other two. The lattice splits integrally. For every available metric the volume is at least the product of the ordinary primitive volumes of $X,Y$. Indeed after taking orthonormal bases in the two row spans, the cross Gram matrix is the inner product of $u,v$ times a rectangular contraction. If $x=\dim X\ge y=\dim Y$, the remaining squared determinant factor is at least
$$
        \|u\|^{2(x-y)}
            \big(\|u\|^2\|v\|^2-\langle u,v\rangle^2\big)^y\ge1.
$$
The other ordering is symmetric. Equality is attained by the metric making this pair orthonormal. The same proof applies on every row part. Therefore $f_*$ gives exactly the weighted degree after the plane has been split, including on derived diagrams.

**Uniform correction.** On a plane each alternate metric has log singular values $\pm\rho$ relative to the reference, with $\rho=(\log3)/4$, by computing for $e_1,e_2$ and using symmetry. Thus in $r$ rows every volume changes in either direction by log at most $r\rho$ before division by two. With $b=f_0-f_*$ this proves
$$
                0\le b(S)\le r(\log 3)/8.
$$
This small uniform correction is independent of all replication counts.

**Map inequalities.** Let $D(t,S)$ be the sum of $\log p$ times the normalized local image lengths in Section 3 on one type. For a projection to a block of rows with rational image $X$ and vertical kernel $Y$, removing the kernel before projection gives
$$
               f_0(S)\ge f_0(X)+f_0(Y)+D(\mathrm{pr},S).
$$
The correction costs at most $r(\log 3)/8<r\log 2$. For injection by an integral row matrix $g$ of maximum absolute entry $M$ and with $n_j$ nonzeros in output row $j$, the exact determinant identity is
$$
 f_0(gS)-f_0(S)=d_\alpha^{-1}\log J_g(S)-D(g,S).
$$
Here $J_g$ is the Euclidean Jacobian on the indicated real subspace. By the argument of [CP100-D](mixed-parity-and-capped-degree.md), for $r$ input rows,
$$
 d_\alpha^{-1}\log J_g(S)\le
 r(S)\log M+\sum_j \log(1+n_j)-r\big(\log2-1/(2\mathrm e)\big).
$$
For clarity, divide by $M$, discard negative log singular values, and majorize $\tfrac12\log^+ x$ for squared singular values by the concave function equal to $x/(2\mathrm e)$ up to $\mathrm e$ and $\tfrac12\log x$ thereafter. The diagonal of $gg^t/M^2$ consists of convex combinations of its eigenvalues by an orthogonal matrix squared entrywise. Jensen bounds the sum by the same function on $n_j$. Each positive integer $n_j$ leaves at least $\log2-1/(2\mathrm e)$ of room and at least $r$ are positive. Empty input is immediate.

Since $\log3/8<\log2-1/(2\mathrm e)$, these estimates imply, after averaging and using the same letters for averaged indices and ranks,
$$
 \begin{aligned}
 \deg(gS)&\ge\deg S+D(g,S)-r(S)\log M-\sum_j\log(1+n_j),\\
 \deg X+\deg Y&\ge\deg S+D(\mathrm{pr},S)-r\log2 .
 \end{aligned}
$$
Thus the correction preserves both inequalities of the source interface. The loss is paid within existing slack. No divergent product height is used.

## 5. All-prime comparisons on these objects

Use [CP099-D1 and D2](parity-powers-and-entropy.md) on the standard summands with their **reference** metric. This is a separate argument from the corrected degree and preserves actual integer determinants. Write
$$
     C(B,w)=\sum_{j,i} w_{ji}\log(|B_{ji}|/w_{ji})
$$
on nonnegative weights supported on the nonzero entries, with zeros omitted.

For successive columns start at the external row sum of named steps $U_j$, then add the full coefficient columns $v_i E$ and assume the terminal space is full. Put $B=[I\mid v]$. There is one supported $w$ with row sums one, identity-column sums the $r(U_j)$ and other column sums the successive rank increments, such that
$$
 \sum_{p,i}\log p\ \ell_p
      \big(L_p(S_i)/(L_p(S_{i-1})+v_iL_p(E))\big)
           \le C(B,w).
$$
Here and below local lengths are divided by coefficient dimension and averaged over types. Indeed on a line all initial heights vanish. On a plane a nontrivial initial line costs only $\lambda_0/2$, $\lambda_0=(\log(4/3))/4$, versus binary entropy $\log2$. All kernel heights are nonnegative. Thus CP099-D1 applies separately on every type. Average the witnesses and use concavity of $C$. No sum over prime tails is taken before justification.

For the weighted version let $B$ be an integral full-row-rank matrix with unit columns available as in CP099-D2. Use filtrations split in each type with named steps. For each column choose an adapted unimodular basis with scores $\lambda_{ia}$ including the common shift of the group. With $D_I$ the full integer minor on a basis $I$, put
$$
 J=d_\alpha^{-1}\max_I\sum_I\lambda_{ia},\qquad
 \Delta_p=d_\alpha^{-1}\max_I(\sum_I\lambda_{ia}-v_p(D_I)).
$$
The rank integral is $J$ by greedy selection. There is a common supported $w$ with row sums one and column sums a subgradient of the averaged $J$ in the column shifts, such that
$$
               \sum_p(\log p)\,\mathbb E_\mu(J-\Delta_p)\le C(B,w).
$$
In a plane the two ordered log Gram–Schmidt remainders for a marked line are $\lambda_0,-\lambda_0$. With equal scores one may refine by any marked line. For every greedy selection the cost per group is at most half the binary entropy of its selected mass, since that mass is $0,1/2$ or $1$. Thus CP099-D2 (4)–(5) gives the result, again by averaging. A different adapted unimodular basis at a tie gives the same local maximum by the two integral minor expansions. In particular these maxima survive forgetting unused marks and splitting a plane where the retained flags permit it. The comparison witnesses need not be unique.

Fixed row data and fixed numbers of groups give only finitely many possible basis determinants in these formulas, independently of the real scores. The estimates are uniform in the thresholds and group shifts. This includes any number of repeated groups using the **same** chain and two anchors. It does not turn three multi-level filtrations into two-level ones.

## 6. A continuous chain, changes of threshold and replication

Use $F_t$ increasing in the parameter by negating the usual descending score cutoff. For a finite sublist of parameters, Section 2 gives the joint distribution of the type and the chain jumps, with each plane carrying twice its multiplicity in the normalized mass. When one forgets all intermediate cuts of a plane the plane splits into two lines. One must not treat this as the projection of two real endpoints while insisting it remain a marked plane. The following construction resolves the issue.

Take a nested exhausting list of rational cuts, include the two endpoints, and diagonalize each line pair that has ceased to be marked using its two anchors. At each refinement, the masses on the finer types push to the coarser types by this rule, using equal probabilities on the two lines when a plane disappears. These statements follow already at each finite stage by the decomposition. A plane which is visible at any finite level persists as a plane at every finer level. A path of types therefore either remains a line or from some first level onward is a plane with two jump locations determined by the nested cuts. The consistent finite probability laws define a probability on paths, for example by consecutive sampling from the ratios of the finite masses. The rational cuts for a scalar jump determine its location in the extended real line and the two plane jumps are separated by a visible intermediate cut. Finitely many prescribed endpoint conventions can also be retained. For continuous proper rank distributions the probability of jumps at any specified real value or an infinite endpoint is zero, by the rank increments. Deterministic jumps are assigned using their given convention. In particular all Gaussian cases at issue are covered.

For diagrams calculated using only a finite number of rational cuts, the conditional splitting on earlier line types preserves every rank, index and corrected degree by Sections 3–4. Thus evaluating on the final lines and planes gives exactly the finite prescriptions. For arbitrary real Gaussian cuts use monotone rational approximation. A change of a named input by rank distance $\delta$ changes its underlying standard subspace only on types of total mass at most $2\delta$ in a joint realization. Each fixed finite diagram has only finitely many possible integral outputs. The expected lengths, total indices, degrees and incidences thus converge. In a finite row size one can also complete the generated spaces in rank distance. They are measurable fields of subspaces on the final lines and planes, since rank distance is equivalent to probability of disagreement there. The degree and all-prime finiteness statements here concern generated finite diagrams and the specified filtrations. A sequence of row maps with unbounded coefficients on increasingly rare events need not give an integrable degree on every member of a metric completion.

For an unbounded chain score in the weighted theorem truncate the scores at $\pm R$ and use a finite grid. On each final type the flag has at most two nontrivial jumps counting multiplicity. For a change of scores preserving the order, the change in either maximum is bounded by the sum of absolute changes over all positions divided by coefficient dimension. This gives convergence in expectation by the Gaussian first moments. Only a fixed finite set of primes contributes, and compactness of the supported weight polytope preserves the subgradient inequalities and the simultaneous bound.

**Quantitative replication.** For any fixed diagram in the domain, each type mass is a fixed linear combination of expected normalized ranks of finite lattice expressions. Thus CP105-R/D Section 8 gives $O(H_n^{-1/2})$ error for each mass in a finite list under the prescribed replication. The same holds for any of the fixed local lengths, their **entire** prime-weighted sum and the corrected degree, by finite support on the type list. For varying scores use the preceding truncation argument to obtain equality in the limit. No upper bound on the number of active elementary factors or the number of orientations per factor is used in this argument.

**Independent split contexts.** A list of additional independent factors with a common unimodular splitting may shift the cuts on each word, retaining the given nesting on that word. Apply the construction conditionally and average over the split word. The same prime and depth bounds persist. In particular independent scalar Gaussian factors and arbitrary disjoint two-orientation factors with jointly split readings can be adjoined this way. For disjoint factors with separate generated diagrams the row-and-column intersection in a common word is the ordinary external product, giving multiplicativity of rank and the usual product rule for primitive lattices with the split coefficient. This argument by itself says nothing about simultaneous changes of multiple nonsplit factors.

## 7. A quantitative proof that a noncommuting part survives

For three isolated inputs $U,V,W$ the number of planes divided by the total dimension is
$$
       \tau=r(U\cap(V+W))-r((U\cap V)+(U\cap W)).
$$
Indeed the expression is zero on each line and is one half on each standard plane. Thus the mass of planes is $2\tau$. On a plane the two line generators of any distinct pair are a basis, yet no basis simultaneously splits all three.

Consider the three balanced CP105 flags at threshold zero with common positive scale. Before averaging, condition on the common scalar center and the absolute Gaussian differences in the $n$ copies. All three steps have the same rank fraction $u$. In a splitting of any pair their variable scores are opposite and have the same deterministic center. Thus pair intersections have fraction $(2u-1)_+$ almost surely. When $u\le1/2$ the three pairwise intersections vanish. Their join has rank at most one, so $\tau\ge(3u-1)_+$. For $u\ge1/2$ take annihilators: the plane count is invariant under duality, and the same argument applies with $1-u$. Hence
$$
                    \tau\ge(3\min(u,1-u)-1)_+.
$$
For harmonic weights the conditional rank $u$ tends in law to the uniform distribution on $[0,1]$. Here is a justification. Divide by the common single-block amplitude. The scalar center is a standard normal $G$ independent of the $Z_l$. Conditional on $Z_l$, the rank variable is the tail at $-G$ of $\sum_l w_l^{(n)}|Z_l|\epsilon_l$ with uniform independent signs. Its conditional variance tends to one in probability since the variance of $\sum_l w_l^2 Z_l^2$ is $2\sum_l w_l^4\to0$. Also the largest summand tends to zero in probability by the fourth moment bound $3\sum_l w_l^4$. On any subsequence take a further almost surely converging subsequence of both bounds. The products of cosines converge to $\exp(-t^2/2)$ by Taylor expansion of the log, so the conditional distributions converge to the standard normal, uniformly in the cutoff by continuity of its distribution. Consequently $u-\Phi(G)$ tends to zero in probability, where $\Phi$ is the standard normal distribution function. This proves the assertion.

It follows that the **limiting mass of genuine planes is at least**
$$
                 4\int_{1/3}^{1/2}(3u-1)\,du=\frac16 .
$$
No characteristic-zero re-labeling by one common diagonal basis can reproduce even this particular arithmetic subsystem.

**An actual arithmetic signal.** An index supported only on the planes can be exhibited by a rational lattice expression. Form
$$
          P=(U\cap(V+W))\,,\qquad Q=(U\cap V)+(U\cap W)\subseteq P.
$$
For an integer $m\ge2$ compare $L(P)$ with $L(Q)+mL(P)$. On line types the quotient is zero. On plane types it is exactly $\mathbb Z/m$. The normalized log index is $\tau\log m$, hence at least $(\log m)/12$ on this example. This distinguishes the arithmetic of the noncommuting part from setting all local defects equal to zero.

## 8. Boundary of the result

This construction is a simultaneous arithmetic model on the generated one-flag and two-subspace domain. Its basic representation-theoretic input is classical. Its use here is to recover arithmetic from the distribution of low-dimensional **rational diagrams** in the power limit. It does not give a new bound on the determinant of the discarded integral tensor basis, and does not preserve all old reductions. The two constructions have different local defects already in dimension 32, as [CP106-T](replicated-boolean-torsion.md) demonstrates. If the underlying integral tensor presentation is required as a mark, this is a replacement, not a transfer theorem for that mark.

The main compatibility problem is to choose arithmetic data on larger systems so that restriction to previously measured diagrams is coherent. A rank calculation for a single list does not justify choosing separate, incompatible lattices at every threshold in three simultaneous chains. [CP106-E](exceptional-flags-and-minor-bounds.md) treats more cuts, including compatible restrictions through type $E_6$. Even small additional arms can introduce new indecomposables, and three flags of length three already lie outside the finite Dynkin cases. [CP106-G](six-cuts-and-the-arithmetic-obstruction.md) and [CP106-B](six-row-boolean-certificate.md) exhibit genuine obstructions to the unrestricted samplewise extension. The full arithmetic system of M32461 and M33392 remains open here.
