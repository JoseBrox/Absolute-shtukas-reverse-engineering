# Local and global ambiguity of paired marks

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/130bc9b5cdb5db2cd125bc216532c2ae641e78e4/research/foundations-rebuild/the-local-and-global-ambiguity-of-paired-marks.md).*

**AP-007.12g.** The marks of a single [two-word OR module](recovering-the-word-metric-from-the-marks.md) determine its integral model from its local forms. For products with separate labelled pairs this statement is sharp. The first failure is at **three pairs**. A modified lattice has every prime-power marked model of the original and the prescribed restrictions to every proper face obtained by fixing a symmetric or antisymmetric factor. It is integral and self-dual for the normalized rational word metric. For three pairs each changed eight-coordinate block is the even lattice $E_8$. No marked integral comparison with the standard product exists.

We compute the entire group of ambiguities and give two ways to remove them. One actual product word can suffice. More generally, if there is a common rational word chart for several matchings and each matching has its own local standard integral comparisons, the ambiguity is supported precisely on the pairs common to all. In the absence of a common pair the full lattice in the common chart is a scalar multiple of the standard one.

## 1. The group of integral forms

Take $q\ge1$ disjoint pairs covering $2q$ slots, with all marks of [AP-007.12f §1](recovering-the-word-metric-from-the-marks.md#1-the-two-word-marks) on each pair, the other slots unrestricted. Each edge and label is named. Write $W$ for the standard word lattice and $G=(C_2)^q$ for the independent flips. With the convention $\Lambda=\mathbf Z[G]$, its integral marked endomorphism ring is $\Lambda$ by the component formula of [AP-007.12h §2](overlapping-pairs-and-their-common-endomorphisms.md#2-necessity). Over $\mathbf Q$, $\mathbf Q_p$ and $\mathbf Z_p$ the corresponding rings are obtained by scalar extension. We are using characteristic zero here, including at the ring $\mathbf Z_2$.

Consider finite free lattices with marks isomorphic to the model over every $\mathbf Z_p$, equivalently with isomorphisms at all prime-power depths. Equivalence of the two conditions follows from compactness as in AP-007.12f. The local hypothesis forces all the individual marks to be primitive, hence they are intersections with their rational spans.

**Theorem.** With the standard object as origin, the set of global marked isomorphism classes identifies with the finite abelian group
$$
          \boxed{\quad
     \prod_{\substack{S\subseteq\{1,\ldots,q\}\\ |S|\ge3}}
          (\mathbf Z/2^{|S|})^\times/\{\pm1\}
       \ \cong\
      \prod_{i=3}^q(\mathbf Z/2^{i-2})^{\binom qi}.
                \quad}                                               \tag{1}
$$
In particular there are respectively $1,1,2,64$ classes at $q=1,2,3,4$.

**Proof.** By the rational linear carry argument in AP-007.12f choose a common rational chart. In this chart each local lattice is $u_p W_p$ for $u_p\in\mathbf Q_p[G]^\times$. The tuple is taken modulo the local units of $\Lambda_p$ and the diagonal action of $\mathbf Q[G]^\times$. We may take the identity away from finitely many places. Conversely each such tuple gives a lattice by intersection in the rational space, with the rational marks intersected with it. For instance bound all modifications between $mW$ and $m^{-1}W$ for a common integer $m$ and prescribe the corresponding primary subgroups of their finite quotient. This gives the asserted localizations.

Diagonalize by the $N=2^q$ sign characters. Index a character by the set of its negative flips. Every character occurs, since a word with different letters on each pair has a free $G$-orbit. In these coordinates the rational algebra splits into $N$ copies of $\mathbf Q$. Rescale each character by a positive rational scalar to make its valuation zero at every finite place. At odd primes the group ring already splits integrally by the character idempotents. Thus a normalized representative is standard at odd places, and at 2 has the form $uW_2$ with $u\in(\mathbf Z_2^\times)^N$. Its ambiguity is exactly
$$
          (\mathbf Z_2^\times)^N/
             \big(\Lambda_2^\times\{\pm1\}^N\big).                    \tag{2}
$$
The signs are the only rational scalars remaining with all valuations zero.

Let $x_i$ be the indicator of a negative sign at $i$, and $x_S=\prod_{i\in S}x_i$. The order $\Lambda_2$ has basis $2^{|S|}x_S$ over $\mathbf Z_2$. Indeed these are the products of the $1-\tau_i$ for the flips $\tau_i$, which give a triangular integral basis. Each unit-valued function on the cube is uniquely a constant unit times
$$
                     \prod_{S\ne\varnothing}
                              (1+(v_S-1)x_S)                         \tag{3}
$$
with $v_S$ odd. Determine the factors successively at the vertices in increasing order of cardinality. The coordinates $v_S$ are multiplicative under multiplication of functions.

Membership in $\Lambda_2^\times$ is equivalent to $v_S\equiv1\bmod 2^{|S|}$ for every nonempty $S$. This suffices by the displayed basis, including for the inverse. For necessity remove the smaller factors successively. On the subcube supported on $S$ the remaining function has constant 1 and differs from it only at the full vertex, forcing this divisibility by the same basis. The signs in (2) give arbitrary signs in (3). This proves (1), since 5 generates the units congruent to 1 modulo 4 at each depth, as follows by successively squaring and taking the 2-adic order of the difference from 1.

## 2. A metric and the ambiguity on faces

In a normalized chart the usual rational word pairing is independent of every remaining choice. In fact any change between normalized charts acts by signs on the character spaces, which are mutually orthogonal for this pairing. On the modified lattice it is integral exactly for the elements of order dividing two in (1). When integral it is unimodular.

To prove this only 2 needs consideration. Since every flip is self-adjoint, the matrix pulled back by $u$ is $u^2$ in word bases. For any rational linear combination of group elements, integrality on $W_2$ is equivalent to integrality of all its coefficients in the group basis, by evaluation on a free orbit. So the condition is $u^2\in\Lambda_2^\times$, the determinant already being a unit. By (3) it says $v_S^2\equiv1\bmod2^{|S|}$ for each $S$. This is equivalent to the class having order at most two, since an odd square cannot be $-1$ modulo 4. In terms of [AP-007.12a](integral-relations-and-their-determinant-lines.md) the relative determinant index here is always zero in the normalized chart, even when the pairing is not integral.

Now **fix** a normalized rational chart. For a face prescribe a nonempty collection of paired factors and choose either the symmetric or the antisymmetric eigenspace on each. Require the lattice intersection with this rational subspace to be exactly the standard intersection, for every such choice. Equivalently one can freeze primitive vectors of the indicated signs in the chosen pair factors. To see the test, it suffices to freeze one pair. Its two standard integral eigenlattices are primitive, and the intersection with either eigenspace in the full tensor is the tensor of that eigenlattice with the unrestricted remaining words. The modification acts there by the restriction of $u$ to the corresponding face of the character cube. So the condition says that every codimension-one restriction belongs to the unit group of the remaining group ring. This also suffices for all smaller faces and, dually, gives the standard images under contraction by primitive integral functionals of the specified signs.

The restrictions with a positive sign give the full congruence in (3) for every proper subset $S$. Removing these factors leaves a single value at the all-negative vertex, and the negative faces now say this value is $1\bmod 2^{q-1}$. Modulo $2^q$ this leaves at most two lattices. For $q\ge3$ there are exactly two even up to marked isomorphism. The second has
$$
          u=1+2^{q-1}e_-,\qquad
           e_-=2^{-q}\prod_{i=1}^q(1-\tau_i).                       \tag{4}
$$
This has order two in (1). Thus imposing all the face conditions together with an integral self-dual metric still does not select the product.

## 3. What the first failure looks like

On a word orbit with a repeated letter inside some pair, $e_-$ acts as zero. A free orbit has size $N$. After changing signs of individual basis elements by the all-negative character on that orbit, (4) acts there by
$$
                         I+\tfrac12\mathbf1\mathbf1^t .
$$
The global lattice on this orbit, standard at odd primes, is
$$
              L'=\langle e_i+\tfrac12\mathbf1\ (1\le i\le N),
                                    \ \mathbf1\rangle_{\mathbf Z}.
$$
Indeed adding $\mathbf1$ does not change the lattice at 2, since $(1+N/2)$ is odd. Over each odd local ring the displayed lattice is the standard one.

Its integral-coordinate part is $D_N=\{z\in\mathbf Z^N:\sum z_i\text{ even}\}$. It contains the differences and sums of distinct unit vectors and has no other integral-coordinate vectors outside $D_N$ by the displayed generators. The other coset consists of $z+\tfrac12\mathbf1$ with $z$ of odd coordinate sum. A sign change on one coordinate identifies this with the usual $D_N^+$ construction, which at $N=8$ gives $E_8$ (see [Conway and Sloane](https://doi.org/10.1007/978-1-4757-6568-7)). Directly, the lattice has covolume one and is even for $8\mid N$, since $(e_i+\tfrac12\mathbf1)^2=2+N/4$ and the Gram entries are integral. In particular it contains no vector of norm one on this orbit.

Before any sign changes, the sum of the standard integral face lattices on the free orbit is exactly $D_N$. The symmetric and antisymmetric pairs of neighbouring vertices of the cube generate all differences along connected paths and all sums of two distinct basis elements. The standard lattice and the modified one thus have this common index-two sublattice there. Marked isomorphisms at every finite depth in §1 concern the edge marks, with the comparison on faces free to change. Requiring a local isomorphism to preserve the positive Gram form is a stronger condition. For example, on the whole marked module such a rational $2$-adic isometry would act by signs on the character spaces and could not realize (4).

By contrast, in any normalized chart **one** basis word with different letters on every pair, actually belonging to the lattice, forces the standard lattice. Evaluating $u^{-1}$ on that word shows $u^{-1}\in\Lambda_2$, a unit by its determinant. This test uses an integral product, beyond the eigenface intersections.

## 4. Overlap in a common rational chart

Let several perfect matchings on the same slots be given, with the standard rational word module and the named marks for every edge. Let $L$ be a full lattice in it with each mark given by intersection. Suppose that for each matching separately and every prime, $L_p$ with that matching's marks is locally isomorphic to the standard module. The local maps may differ between matchings. Let $K$ be the group generated by the flips of the edges common to them all.

**Theorem.** For every $p$ there is $w_p\in\mathbf Q_p[K]^\times$ with
$$
                                L_p=w_p W_p.                         \tag{5}
$$
In particular, when there is no edge common to all matchings, $L$ is a scalar multiple of $W$. This gives one comparison at all primes preserving all named marks. In general (5) is also sufficient. The global ambiguity up to isomorphism preserving all marks is (1) with $q$ the number of common edges, with the trivial group for $q=0$. The rational chart assumption matters. [AP-007.12i](the-three-pairings-and-the-dyadic-obstruction.md) deals with the test of obtaining one in the first three-pairing problem.

**Proof.** By §1 each matching group $H$ provides $L_p=uW_p$ for $u\in\mathbf Q_p[H]^\times$. It suffices to intersect two such conclusions, allowing partial matchings in this induction. Write their groups as $H=K_0\times H_0$ and $G'=K_0\times G_0$ where $K_0$ consists of the common flips. The other edges can overlap in vertices. We use the following integral independence of the permutations
$$
                     g k h,\qquad
             g\in G_0,\quad k\in K_0,\quad h\in H_0.                 \tag{6}
$$
In a linear combination every coefficient is a matrix entry on word vectors. To see it, colour the slots with three available letters, adjacent letters distinct in both matchings. On each alternating cycle use a colouring that does not repeat with period two. This is possible by changing one letter of a two-colouring to the third. Other components are paths, common edges or singletons. Write $x$ for this word. If $gkh x=x$, then $k=1$ and the sets of vertices moved by $g$ and $h$ must be the same, since $hx=g^{-1}x$. Hence the selected edges form whole cycles. On a selected cycle the two neighbours of each slot have equal letters, excluded by construction. Thus $g=h=1$. The matrix entry from $h^{-1}x$ to $gkx$ now isolates the coefficient of $gkh$, by multiplying any competing equality on the two sides. This proves the assertion without needing an alphabet as large as the number of slots.

Suppose $uW_p=vW_p$ with $u$ from $H$ and $v$ from $G'$. Put $B=\mathbf Z_p[K_0]$ and let $I(u)$ be the fractional $B$-module generated by the coefficients of $u$ in the $H_0$ basis over $\mathbf Q_p[K_0]$. Define $I(v)$ and the two inverse versions in the same way. Since $v^{-1}u$ and $u^{-1}v$ are integral, (6) and its reverse give
$$
             I(v^{-1})I(u)\subset B,\qquad I(u^{-1})I(v)\subset B .
$$
On the other hand $I(u^{-1})I(u)$ and $I(v^{-1})I(v)$ both contain $B$ by the constant coefficient of each inverse product. Multiplying and regrouping in the commutative algebra shows that all four inclusions are equalities. Thus $I(u)=I(v)$ and it is invertible.

Here this fractional ideal is principal. At odd $p$ the ring $B$ is a product of copies of $\mathbf Z_p$. At 2 it is local: modulo two the differences of each generator from 1 are commuting square-zero elements generating the augmentation ideal, and every maximal ideal lies over 2 by finiteness. Over a local ring the expression of 1 in the product of the two ideals must have a unit term, giving a generator. Let $w$ generate this common ideal, so the inverse ideals are $w^{-1}B$. Then $u/w$ and its inverse are integral group-ring elements, and likewise $v/w$. Hence $L_p=wW_p$. Iteration proves (5).

Any change from (5) preserves the rational marks of every matching. It transports their lattice intersections because the standard marks are primitive. This proves sufficiency. The common rational endomorphism algebra is exactly $\mathbf Q[K]$, since the separate group algebras intersect this way by (6) and induction. The stabilizer of $W_p$ in this algebra is the unit group of $\mathbf Z_p[K]$, again by evaluation on a free orbit. So the computation of (1) applies to $K$. With $K$ trivial we can write $w_p$ as a scalar and take one rational scalar with all its finite valuations.

This last argument assumes a common rational identification of the labelled marks. It works with no prior normalization of the real metric. Once that identification is made, changing partners so as to leave no fixed edge is enough to eliminate the integral ambiguity found in §3. It does not assert that every additional marked arrow is compatible with the resulting comparison. Paper proof.
