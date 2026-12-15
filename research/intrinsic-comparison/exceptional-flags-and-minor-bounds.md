# CP106-E. More cuts, a minor bound, and compatibility through type E6

[Checkpoint](../../checkpoints/CP-106-arithmetic-of-noncommuting-flags.md) · [One chain and two subspaces](arithmetic-of-one-flag-and-two-subspaces.md) · [Column theorems](parity-powers-and-entropy.md)

This note extends CP106-D. A list of three flags has lengths $(p,q,r)$ if the three numbers of steps **strictly between** zero and full are bounded by $p-1,q-1,r-1$ respectively. Pad with repeats when necessary. We retain all three filtrations in a given list simultaneously.

**Results.** On CP105's rational power limit the same replacement strategy gives the prime-weighted column comparisons, finite local tails for fixed templates, elementary entropy bound, degree, reduction and map inequalities on each fixed list of lengths $(2,3,r)$ for $3\le r\le5$. For $r=3$ we obtain compatibility with the earlier one-flag and two-subspace construction on all faces, including for the degree. For $r=4,5$ we give the estimates for the entire indicated list but leave general comparisons between independently constructed faces open. These are simultaneous measurement results on the named diagrams. They do not assert identification with the old tensor lattice.

## 1. A useful sufficient bound in arbitrary dimension

On a rank-$d$ coefficient $\mathbb Z^d$ with its ordinary metric suppose each input filtration admits a unimodular adapted basis whose matrix is totally unimodular, meaning that all square minors have absolute value at most one. A different matrix can be used in each filtration. No total unimodularity of their concatenation is required. Then the ordinary negative log covolume degree divided by $d$ and the actual prime indices obey the map, successive-column and weighted inequalities used in CP106-D.

In fact for **any** $k$ columns of one such matrix, their Euclidean volume is at most $\binom dk^{1/2}$ by Cauchy–Binet. The product of their Gram–Schmidt remainders in the original order is no larger, since removing other earlier vectors can only increase the remainders. Hence with $m=k/d$,
$$
       d^{-1}\sum_{\text{selected}}\log\|\text{remainder}\|
                \le (2d)^{-1}\log\binom dk\le H_{\rm bin}(m)/2.
$$
The last inequality follows by taking the $k$th term in the binomial expansion of $(m+1-m)^d$, with the endpoints immediate. For an initial segment use its primitive lattice, since the basis is unimodular. Apply CP099-D1 and CP099-D2 (4)–(5). Ordinary stability and the exact determinant identity give the map inequalities. This argument has **no dimension factor** in its entropy allowance. A uniform finite set of possible matrices of bounded coefficient size is additionally sufficient for prime and Smith tail control on fixed diagrams, by CP106-D Section 3.

## 2. Passing from the known flag classification to the arithmetic realization

Use Magyar, Weyman and Zelevinsky (MWZ), [*Multiple Flag Varieties of Finite Type*](https://users.math.msu.edu/users/magyarp/papers/FinTypeFlags.pdf), Theorems 2.2, 2.3, 2.4 and 2.9 and Definition 2.8. The relevant Dynkin cases are $E_6,E_7,E_8$. Their classification over an algebraically closed field gives a direct sum of indecomposable flagged coefficients, with each occurring dimension vector giving a unique such type. Each has scalar endomorphisms, as in their Schur indecomposable description. In the three cases here the coefficient dimension is at most six by Theorem 2.4. The integral representatives below are defined over $\mathbb Q$. If the classified decomposition is taken first over $\overline{\mathbb Q}$, isomorphism descends: the vector space of linear maps respecting the flags is defined by rational linear equations and its determinant polynomial is not identically zero, hence is nonzero at some rational point. Equality of flag dimensions then gives an isomorphism over $\mathbb Q$.

In the standard representatives the last two flags are coordinate prefix and suffix flags. The only possible proper step in the first is spanned by zero-one columns. At most two **rows** occur in more than one such column, by Definition 2.8(3) and Theorem 2.9. Its matrix is totally unimodular. In any square minor expand along rows occurring at most once until at most a two-by-two zero-one determinant remains. A full nonzero minor therefore has absolute value one. Extend to a unimodular basis with the missing coordinate columns complementary to that minor. This preserves total unimodularity by expansion. Hence the estimate of Section 1 applies on every classified summand. In particular any pair of filtration steps splits integrally. For a coordinate space and the extra space, the projection of the latter to the complementary coordinates is saturated by the same minor calculation. Lift a basis there and complete inside the coordinate subspace.

If symmetry permutations or alternative orders of the arms are to be retained at a fixed format, use all permitted presentations with equal weights, transporting the labels back. Each has the same rational ranks. Finite averaging preserves the inequalities, gives a symmetric prescription and uses only finitely many local models. This does not imply compatibility with forgetting arbitrary cuts. Section 4 gives a stronger construction for $E_6$.

## 3. Recovering the measures from the actual rational ranks

It is important that multiplicities can be measured by the CP105 tests. Here is a method which does not require the matrix of dimensions of Hom spaces between types to be inverted. Let $T$ be one of the fixed Schur types of dimension $t$ and $E$ the measured object. Regard maps $T\to E$ as $t$-tuples of vectors in $E$. Use one index $i$ for all named subspaces, over all three flags. Put
$$
      H=\{f:f(T_i)\subseteq E_i\ \forall i\}\subseteq E^t,\qquad
      K=\sum_i E_i\otimes T_i^\perp\subseteq E\otimes T^*.
$$
The perpendicular means annihilator in $T^*$. Both are measured by row diagrams, the first by rational inverse images and intersection, the second by column maps and join. Under the trace pairing $K$ is the annihilator of the space of flag maps from $E$ to $T$, by dualizing the individual conditions and taking their sum. Then
$$
            m_T(E)=\dim H-\dim(H\cap K).
$$
Indeed maps factoring through an indecomposable summand $Y\not\simeq T$ cannot give a nonzero composition $T\to Y\to T$. Such a composition would be a nonzero scalar, making $T$ a direct summand of $Y$. On the copies of $T$, the trace pairing is $t$ times the ordinary perfect pairing of the multiplicity vectors. We use this calculation in characteristic zero only. The contribution of the copies therefore equals their number, with all other pairings zero.

Multiplying the rank difference by $t$ gives the normalized mass. In particular the entire mass list is preserved by CP105 replication whenever all the named inputs are transported as there. This includes arbitrary products prior to taking the named cuts. Every rational diagram, all arithmetic data on the chosen integral types, all fixed-template prime-weighted sums and the comparisons of Section 1 can now be averaged exactly as in CP106-D. For fixed lists this gives the same $O(H_n^{-1/2})$ replication error on the finite templates. The prime support and depths are uniformly bounded by finiteness of the matrices being used, even if the original dimension tends to infinity. The number of input rows in a test and the integer maps themselves are held fixed.

For multiple-level weighted tests at finite cuts, the coarsened list encodes the step scores themselves. Integral changes of adapted basis preserve local maxima by triangular minor expansion. As in CP106-D, requiring an independent arithmetic description with the same values after forgetting some named steps is a further assertion.

## 4. A compatible construction on the $(2,3,3)$ domain

Here is a direct refinement handling the first extra cuts. By MWZ Theorem 2.4 the only new coefficient dimension beyond lines and the marked planes of CP106-D is three. The two longer flags in that dimension are complete and opposite. The third arm consists of the line $\mathbb Q(1,1,1)$, or dually the plane with normal $(1,1,1)$. These are the standard models up to coordinate signs. In dimension two use CP106-D with the three primitive lines, regardless of ties. All assignments on line and plane types are as there.

### Integral restriction

In the line case take the flags $e_1<\langle e_1,e_2\rangle$ and $e_3<\langle e_2,e_3\rangle$, denoting a primitive vector by its line. Dropping the extra line leaves the standard coordinate splitting. Dropping any one of the other four cuts leaves a plane
$$
                 P_{ij}=\{x_i=x_j\}
$$
for $ij=12$ or $23$, split off along $e_i$ or $e_j$. For example retaining only $e_1$ of the first flag gives $P_{23}\oplus\mathbb Q e_3$, and retaining only $\langle e_1,e_2\rangle$ gives $P_{12}\oplus\mathbb Q e_2$. Reverse coordinates for the other two cases. Each plane is based by $e_i+e_j$ and the remaining $e_k$. The extra line is the sum of those two generators. All changes of basis are unimodular. Thus every such restriction is the integral direct sum of the standard plane with a standard line. Further restrictions agree by CP106-D. Dualizing gives the hyperplane case, since taking integral annihilators of a split diagram gives the split dual diagram with the reversed flags.

### Agreement of degrees on overlaps

A face degree prescribed on just one arm deletion uses the CP106-D degree for its pieces, with dimension weights. It remains to check that two face prescriptions do not assign different degrees to the same subspace. This matters because the new bases need not be isometric.

In the line model write a row subspace as $S\subseteq X^3$ for $X=\mathbb Q^r$. Splitting along $e_i$ onto $P_{ij}$ is equivalent to invariance of $S$ under the operator whose only nonzero output coordinate is $x_i-x_j$ at $i$. Use the following cases.

1. For the same plane but different complements, the plane part is $S\cap P_{ij}^r$ and the line part is identified with the image of $x_i-x_j$. They are the same in both computations up to signs.
2. For different planes and common complement $e_2$, the two plane parts are identified with the same image in $(x_1,x_3)$. This map takes the plane bases to the same pair and the diagonal to their sum. The line part is $S\cap X e_2$.
3. For the two endpoint complements $e_1,e_3$, the two difference projections split $S$ into the diagonal part and its two pure endpoint parts. On each plane the remaining two directions are a marked pair. CP106-D therefore gives the sum of the same three ordinary row heights divided by three.
4. For complements $e_1$ on $P_{12}$ and $e_2$ on $P_{23}$, the two operators extract $(x_1-x_2)e_1,(x_2-x_3)e_2$. Their product also gives $-(x_2-x_3)e_1$. Thus $S$ splits into the diagonal part, $Y_1 e_1$ and $Y_2 e_2$ with $Y_2\subseteq Y_1$. On $P_{12}$ the plane part is the diagonal and $Y_2(e_1+e_2)$, with the line part $Y_1e_1$. On $P_{23}$ it is the diagonal and $Y_1e_1$, with the line part $Y_2e_2$. The same sum of heights follows. Reversing coordinates treats the last possibility.
5. If $S$ splits by all three coordinates and by one of the shears, write its coordinate parts $Y_i$. Invariance under the difference at $i$ implies $Y_j\subseteq Y_i$. The new pieces are $Y_i$ on the complement, $Y_j$ on $e_i+e_j$ and $Y_k$ on the remaining coordinate. This gives the coordinate prescription.

The dual case follows by annihilators. For a primitive lattice the covolume of the annihilator with the dual metric equals the original covolume in a determinant-one lattice, by completing a primitive basis and using complementary minors. On the marked plane the alternating identification with the dual takes the three lines to their annihilators and the determinant-one metrics to their duals. Finest row splitting is unchanged by taking orthogonal complements. Hence the corrected plane degree also respects this operation.

### Degree on the entire three-dimensional type

On each finest row part of $S$, if any of the face splittings just considered holds, use its prescribed normalized **height** (negative degree). Otherwise use the ordinary height for the orthonormal coordinate basis in dimension three. This gives a nonnegative, row-additive, symmetry-invariant height $f$. It assigns zero to every named step. The preceding cases show it agrees with the specified face degrees. For a block-diagonal space, a coordinate row projection preserves it exactly when it preserves each coefficient part. Thus refining into the finest row parts before applying a face prescription has no effect on that prescription's value.

Let $f_{\rm eucl}$ be the unaltered coordinate height, $b=f_{\rm eucl}-f$, and $c=\log((1+\sqrt5)/2)$. A shear above has log singular values $c,0,-c$ up to order. Changing from its split orthonormal metric costs at most $rc/3$ after normalization. In its plane the CP106-D minimum is no greater than the orthonormal height in the displayed pair. It can decrease that height by at most $rc/2$ in plane normalization, since the other pair changes are unit shears and the reference has smaller log norm. Multiplying by $2/3$ gives
$$
                      -rc/3\le b(S)\le 2rc/3 .
$$
For injection from $r$ rows with $l$ nonempty output rows, $r\le l$, and zero output rows carry no degree. Hence $b(S)-b(gS)\le c(2r+l)/3\le cl$. The slack in the proof of CP106-D is at least $l(\log2-1/(2\mathrm e))>cl$. For projection the loss is at most $rc<r\log2$. These strict numerical inequalities follow for example from $c<0.482$, $\log2>0.693$ and $\mathrm e>2.7$. Thus both map inequalities survive. The comparison inequalities use the ordinary metric of Section 1, so are unaffected by this correction.

**Conclusion.** Every finite measurement on two chains with up to two proper cuts each and a third isolated step admits the indicated arithmetic realization. All its restrictions to fewer named cuts agree, including the corrected degree and prime indices. This statement is about the indicated families of diagrams and their faces. It is not a construction on arbitrary three full chains. In particular the classification used here stops covering arbitrary dimensions at lengths $(3,3,3)$.
