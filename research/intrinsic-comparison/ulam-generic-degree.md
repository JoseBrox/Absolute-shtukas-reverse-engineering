# CP-S17-G2. A degree agreeing on all faces of the regular three-space

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-generic-degree.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

15 December 2026 · Support · F0.7a / F0.7b · Proof for review

[CP-S17-G](ulam-generic-cuts.md) · [CP106-D §§3–4](arithmetic-of-one-flag-and-two-subspaces.md) · [CP106-E §4](exceptional-flags-and-minor-bounds.md) · [CP107-P §§6–8](six-cuts-by-integral-paths.md)

**Theorem.** On the regular piece of CP-S17-G there is a nonnegative height, additive on external row sums, agreeing with the corrected CP106-E prescription on each five-mark face and on all its derived row spaces. Its negative satisfies the step, injection and cut inequalities of [M33392, lines 45–59](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean#L45-L59). The prime indices are unchanged. This corrects the degree on the equality pieces of CP-S17-G. The degree on the unequal path pieces of CP107-P remains a separate problem.

## 1. Six constant models and their overlaps

Set $K=\mathbb Q(T)$,
$$
 H=\begin{pmatrix}0&1&1\\1&0&1\\1&T&0\end{pmatrix},
 \qquad L_i=K e_i,\qquad H_i=\ker H_{i,*}.
$$
Every coordinate operation below acts identically on all rows. Write $A_j$ for omission of $H_j$ and $B_i$ for omission of $L_i$. In the bases given by the columns of
$$
 P_{A_j}=D_j,\quad P_{B_i}=H^{-1}E_i,\qquad
 (D_1,D_2,D_3)=(\operatorname{diag}(T,1,T),\operatorname{diag}(T,1,1),I),
 \quad (E_1,E_2,E_3)=(\operatorname{diag}(1,1,T),I,\operatorname{diag}(1,T,T))
$$
the retained marks are constant, by substitution. For $A_3$ the standard CP106-E line model has ordered basis $e_1,-u,e_2$, $u=(1,1,-1)$, since $e_3=e_1-u+e_2$. The other line models are the same up to permutations. The hyperplane models are their duals. A space $S$ is *constant on a face* if $P^{-1} S$ is extended from a rational row subspace in that chart. This includes every diagram built on the face by rational row operations. Give such a space the corrected CP106-E height computed in the standard model, with normalization $1/3$.

The following symmetries justify reducing the checks to representatives.

* A simultaneous permutation of the three colors moves the variable edge of the six-cycle of nonzero entries. Multiplying rows and columns by powers of $T$ puts it back, possibly replacing $T$ by $T^{-1}$. Indeed normalize five edges to one along the spanning path, leaving the ratio of the two matching products or its inverse. Diagonal units of this kind and $T\mapsto T^{-1}$ preserve the circle heights in both coordinate systems below and every Gauss valuation. Between constant face models the induced map, up to scalar, is the constant marked permutation. This follows also from rigidity: a map fixing the three axes and the two retained high planes is diagonal with all entries equal by connectedness, and dually for the other model.
* Passing to annihilators in the dual of the high coordinates $Hx$ interchanges the two families. In these coordinates the new matrix is $H^t$, which becomes $H$ by exchanging colors 1 and 2. The two circle heights below interchange by complementary primitive minors. The CP106-E degree respects annihilators by its dual construction and the determinant-one plane duality of CP106-D. On the ambient row spaces use the ordinary coordinate pairing, also for the row index.

For two charts put $M(T)=P_2^{-1}P_1$. If $S$ is constant in both, $M(1)$ takes its first rational model to the second. This is characteristic zero. In particular $\det H(1)=2$ is nonzero and no assertion of an integral isomorphism at the prime two by this specialization is needed. In fact regularity and invertibility at one allow specialization of the inclusion, and the dimensions agree. Hence $M(1)^{-1}M(T)$ preserves the first model. We check its eigenspaces.

1. For $A_3,A_1$ this gives the splitting $K e_2\oplus\langle e_1,e_3\rangle$. These are the line and plane of the common four marks, with the three plane directions $e_1,e_3,e_1-e_3$. Duality covers $B,B$.
2. For $A_3,B_2$ we have $M=H$. Then $M(1)^{-1}M(T)=I+(T-1)P/2$ where $P x=x_2 u$. The splitting is $K u\oplus\langle e_1,e_3\rangle$. Again the plane directions are $e_1,e_3,e_1-e_3$. The line is $H_1\cap H_2$.
3. For $A_3,B_3$ the matrix $M=E_3^{-1}H$ gives eigenvalues $T^{-1},1,(1+T^{-1})/2$ on $e_1,e_2,u$ respectively. These give the coordinate splitting of the two remaining complete flags.

In each case distinct eigenvalues force splitting by the corresponding projections over $K$, and the displayed splittings are rational in the first chart. They are exactly the deletions used in CP106-E §4. In the first two cases $M(1)$ takes the marked plane directions to the same three marked directions in the second chart. A linear isomorphism taking three marked lines to one another is, in the standard bases, a common scalar times a signed integral change permuting that triple. Indeed the images of two lines fix the two columns up to scalar and the third fixes the ratio. This preserves CP106-D on the plane. On a line the individual scalar is immaterial. In the third case the three ordinary row heights agree separately. Thus both prescriptions coincide on **every** space constant in both charts, even without an expression using the common marks.

## 2. The height and its error

Let $f_L$ be the primitive circle height of CP-S17-G §2 in the low coordinates and $f_H(S)=f_L(HS)$. Use
$$
                         f_0=(f_L+f_H)/2.
$$
Both terms obey the same ordinary map bounds with the same Gauss indices: $H$ commutes with row maps and has determinant $1+T$, a unit at every Gauss DVR. When applying $H$ to a primitive wedge, any new common polynomial divisor divides a power of $1+T$ by the adjugate identity. Its mean logarithm is zero. This also applies to the monomial changes after clearing powers of $T$. Thus the following volume computations on the circle use the primitive height.

On each finest direct row part of $S$ use its CP106-E height if constant in any face, and $f_0$ otherwise. Sum over the parts to define $f$. As in CP106-D, the coordinate row projections preserving $S$ form a Boolean algebra, so the finest partition is canonical. A row summand of a constant space is constant in the same model. Additivity of each face prescription therefore gives the stated agreement. This construction is nonnegative, row-additive and invariant under row and color permutations with the indicated transports. Every named step has height zero.

We prove for $r$ rows
$$
                      -0.237r\le b(S)=f_0(S)-f(S)\le0.271r.             \tag{1}
$$
Work on a single finest part where a face is used. It suffices by symmetry to start with $A_3$. If the CP106-E degree uses a four-mark splitting, then the space is constant in the other face as well: the three computations above act by scalars on the summands. We can therefore separate the following cases. For an invertible complex basis matrix, log volume expansion on any subspace is bounded above by the sum of positive log singular values and below by the sum of negative ones, by exterior powers. Add these bounds over rows before dividing by three.

**Unsplit CP106-E prescription or three coordinate lines.** Use the basis $e_1,-u,e_2$. In low coordinates the log singular values are $0,\pm C$ with $C=\operatorname{arsinh}(1/\sqrt2)<0.659$. In high coordinates the columns up to signs are $(0,1,1),(0,0,1+T),(1,0,T)$. Set $x=|1+T|$ on the circle. Unitary changes leave a unit direction and a two-dimensional block with squared singular values of sum $3+x^2$ and product $x^2$. They straddle one. The larger $\lambda_+$ satisfies
$$
 \lambda_+\le 3+x^2-\frac{x^2}{3+x^2}\le3+\frac67 x^2 .
$$
Since the mean log determinant is zero, the mean expansion and contraction bounds have absolute value at most
$$
 C'=\tfrac12\log\frac{33+\sqrt{945}}{14}<0.759 .
$$
Indeed $3+6x^2/7=(33+12\cos\theta)/7$, and factoring as a constant times $|1+z e^{i\theta}|^2$ with $0<z<1$ gives the formula. Thus $|b|\le r(C+C')/6<0.237r$. In the coordinate splitting the ordinary basis height is precisely the sum of the three row heights.

**Two omitted high marks.** Write $S=Y e_2\oplus U$ for $U$ on the plane $e_1,e_3$ as in case 1. Use unnormalized volumes temporarily. The low height exceeds or equals the prescribed one by at most $rc$, $c=\log((1+\sqrt5)/2)<0.482$, by the CP106-D comparison between the orthonormal pair and the minimum. On the plane the high Gram matrix is
$\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)=\sqrt3\,G_0$
with $G_0$ the determinant-one reference in the signed pair. It dominates the ordinary pair metric. In any marked pair its eigenvalues are $1,3$, and against the reference both are $\sqrt3$. Hence the high plane log volume lies between the prescribed plane height and that height plus $r\log\sqrt3$. This works separately on each finest row part of the plane, including when its minimizing metric varies. After removing the plane part, the remaining line expansion per direction lies between $x/\sqrt3$ and $\sqrt2$, by projection onto the orthogonal complement of the entire high plane and by its original length. As $\int\log x=0$ in normalized measure,
$$
             -r\log\sqrt3/6\le b\le r(c+\log\sqrt3+\log\sqrt2)/6 .
$$

**Omit a high and a different low mark.** Now $S=Y u\oplus U$ on the same plane. For $f_L$, projection of the line onto the missing coordinate has length one and the orthonormal plane pair is available. Hence $f_L\ge f$. For the upper bound put the minimizing plane metric on each of its finest parts and make $u$ an orthogonal unit in the source. In each row the target basis is a marked plane pair followed by $u$, or the corresponding reference choice.

* For the ordinary pair the positive log sum is $C$.
* For either other marked pair the squared singular values have polynomial $\lambda^3-6\lambda^2+5\lambda-1$ by the Gram matrix. Its roots are in $(0,1/2),(1/2,1),(1,5.07)$ by substitution.
* For the reference, use the plane directions $(e_1-e_3)/\sqrt2,(e_1+e_3)/\sqrt2$. There is one contracting factor $3^{-1/4}$ and a block $\left(\begin{smallmatrix}3^{1/4}&\sqrt2\\0&1\end{smallmatrix}\right)$ up to signs. The smaller singular value is at most one by projecting the second column off the first (or testing the inverse). The squared Frobenius norm is $3+\sqrt3<5.07$.

Thus $0\le f_L-f\le r\log(5.07)/6<0.271r$. The dual case is again an omitted high and a different low, so the same estimate holds for $f_H$ by annihilators. This proves (1).

## 3. Map inequalities

For an integral row injection $g$ on $r$ rows with $l$ nonempty output rows, $l\ge r$. Empty rows contribute zero. Here is a stronger bound on the slack in either coordinate system. Write $M$ for the largest entry modulus. After dividing by $M$, let $u$ rows have one nonzero entry and let $s$ distinct columns be hit by those rows. Form their input Gram matrix and raise diagonal entries below one to one. The resulting matrix is at least the identity. Its half log determinant is at most $(u-s)(\log2)/2$, since a column hit $m$ times gives a diagonal entry at most $m\le 2^{m-1}$ for $m\ge1$. Add the other nonempty rows one rank-one Gram term at a time. By the determinant lemma and the inverse bound by the identity the half log determinant increases by at most $\tfrac12\log(1+n_j)$ for each row with $n_j$ nonzeros. The final matrix dominates both the full normalized Gram matrix and the identity. By eigenvalue monotonicity its half log determinant bounds the sum of positive log singular values and hence the normalized log expansion on every subspace after taking three copies. Restoring $M$ costs the normalized rank times $\log M$.

Since $s+l-u\ge r$, the unused part of $\sum_j\log(1+n_j)$ is at least
$$
 u\log2+\tfrac12(l-u)\log3-\tfrac12\min(u,l-r)\log2
 \ \ge\ \tfrac12((l-r)\log2+r\log3).
$$
The minimum occurs at $u=l-r$. This pays $b(S)-b(gS)\le0.271r+0.237l$ with room to spare. For a coordinate projection with image $X$ and vertical kernel $Y$ the loss $b(S)-b(X)-b(Y)$ is at most $0.508r<r\log2$. The strict elementary decimal bounds here can be checked using $\log x=2\sum_{j\ge0}z^{2j+1}/(2j+1)$ for $z=(x-1)/(x+1)$, with the tail after $j=24$ bounded by $2|z|^{51}/(51(1-z^2))$.

The column comparisons in CP-S17-G continue to use their original determinant proof. On lines and planes use CP106-D and average the corrected heights with the same dimension masses as for the finite-place data. This gives agreement on proper faces of the equal-dimension model. It makes no identification with the original product lattice, and supplies no correction on general unequal path pieces.
