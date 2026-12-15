# CP108-D. A degree on all restrictions of three flags with complementary middle steps

15 December 2026 · Main/D · [CP-108](../../checkpoints/CP-108-replication-and-witt-comparison.md) · [Powers](independent-blocks.md) · [Witt and placed comparison](witt-placed-loss.md)

## 1. Scope and reduction

Let $E$ be rational of dimension $2n$. Three descending flags have marked steps $C_i$, pairwise complementary. Add a chain of subspaces **inside** each $C_i$. Allow either

1. arbitrary length in one and at most one extra proper step in each other, or
2. arbitrary lengths in two and no extra step in the third.

There is also a dual statement with all extra steps containing their respective $C_i$. In case 2 the two chains may even lie on **different sides**, as explained below. No genericity or equality of the three cut positions is required. We construct a degree and integral local measurements on every derived rational row diagram. These agree under **all deletions**, including deletion of any or all of the $C_i$. They satisfy the step, injection, cut, successive and finite weighted column inequalities of [CP106-D](arithmetic-of-one-flag-and-two-subspaces.md). Section 5 treats the limiting rank system. This includes the interacting profiles of CP108-R. The bounded pieces have dimension at most four, even for arbitrarily many named cuts.

Identify $E=V\otimes W$ with $V=\mathbb Q^2$ and $C_i=\ell_i\otimes W$, where the $\ell_i$ have primitive generators $e_1,e_2,e_1+e_2$. Indeed $C_3$ is the graph of an isomorphism $C_1\to C_2$ in $C_1\oplus C_2$. Use it to identify both copies of $W$. Every refinement pulls back to a flag on $W$. In case 2 two flags split into lines by successively complementing the smaller rectangles in their intersections. More generally, count the steps inside $C_i$ and the steps containing $C_i$ as two separate chains. The latter pull back through $E/C_i=(V/\ell_i)\otimes W$ to another flag on the same $W$. Whenever there are at most two nonempty chains in total, on any arms and sides, use the same two-flag splitting. The original upper spaces are full inverse images. On each resulting outer plane they are either the corresponding marked line or full. This includes a single arbitrary two-sided refinement with the other two middle marks. In case 1 [CP106-D §2](arithmetic-of-one-flag-and-two-subspaces.md) splits a chain and two subspaces into lines and marked planes over $\mathbb Q$. In the latter the three proper steps have distinct directions $m_i$ on the inner plane. Thus all nonsplit pieces are of two types:

- The ordinary marked plane of CP106-D, allowing repetitions and endpoints.
- The four-space $V\otimes W_0$ with $W_0=\mathbb Q^2$, and the six marks
$$
          L_i=\ell_i\otimes m_i \ \subset\ C_i=\ell_i\otimes W_0,
                 \qquad i=1,2,3.                              \tag{1}
$$
Use the same standard ordered triple on $W_0$ as on $V$. Steps repeated at different thresholds in a summand are one mark there.

Take the standard tensor lattice in (1). Its endomorphisms preserving the six marks are scalars, since preserving the three middle spaces gives $I\otimes A$ and preserving three inner lines makes $A$ scalar. Each arm has a totally unimodular adapted basis. Take the two columns formed by the outer generator times the indicated inner generator and a complementary coordinate vector, then complete by the coordinates on the outer row complementary to a unit pivot of the outer generator. Expand any minor on the completing columns. The remaining matrix is, up to repeats and zeros, part of the two-by-two inner basis. Thus [CP106-E §1](exceptional-flags-and-minor-bounds.md) gives both column comparisons. Each pair of arms splits over the integers by the corresponding two outer generators, with the respective inner bases on their summands. We will correct the degree without changing a single index.

## 2. All deletions and their overlaps

Write heights before dividing by coefficient dimension. On a line use ordinary primitive log covolume of the rational row space. On a marked plane use $h_2$ equal to **twice** the corrected height of CP106-D §4. In particular it is symmetric in the three directions and gives the sum of two line heights on any splitting along a marked pair. Recall that on each finest direct row part it minimizes over the three metrics making a marked pair orthonormal and the reference
$$
       G=3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
A finest row part is a block of the unique finest partition of the row coordinates along which the row subspace splits. The projections preserving it are a Boolean algebra, which proves existence and uniqueness.

For $\{i,j,k\}=\{1,2,3\}$ put $P_i=V\otimes m_i$. The two kinds of single deletion give the following **integral direct sums**, with each remaining mark split:

$$
 \begin{array}{ll}
 F_i\quad\text{omit }L_i: & P_j\oplus P_k,\\[2pt]
 G_i\quad\text{omit }C_i: & P_i\oplus L_j\oplus L_k.
 \end{array}                                                   \tag{2}
$$

For the second use the outer pair $j,k$, and in their two rows the inner pairs $i,j$ and $i,k$. For the first use the inner pair $j,k$. The planes in (2) carry all three outer directions. Any further deletions use the plane and line prescriptions. For a row space $S\subset X\otimes E$, $X=\mathbb Q^r$, which splits under one of (2), assign the sum of the heights of the indicated parts. This covers all diagrams on the deleted list since each row operation respects a common coefficient splitting.

**Overlap lemma.** Any two applicable prescriptions give the same answer on $S$, including when the presentations use different marks. We write $Y\ell$ for $Y\otimes\ell$ in row powers and identify each $P_i$ with $V$ by the chosen inner line. Nonzero scalar choices do not affect subspaces.

- $F_i,F_j$ share $P_k$. Use $S\cap(X\otimes P_k)$ and its image in the quotient by $P_k$. The latter identifies the two remaining planes by the identity on the outer directions up to a scalar.
- $F_i,G_j$ for $i\ne j$ share $P_j$. In the quotient by $P_j$ the two residual lines of $G_j$ give a marked pair in the residual plane of $F_i$. Apply the split plane formula.
- $F_i,G_i$. Choose coordinates on the inner plane along $m_j,m_k$ making $m_i$ the diagonal. In two copies of $X\otimes V$ the $G_i$ presentation is
$$
                 S=\{(u+a,u+b):u\in U,\ a\in Y_j\ell_j,\ b\in Y_k\ell_k\}.
$$
  The $F_i$ splitting puts $(u,0)$ and $(0,u)$ in $S$ for every $u\in U$. Expressing $(u,0)$ as above shows that the $\ell_k$ component of $u$ belongs to both $U$ and $Y_k\ell_k$, and the other component belongs to $Y_j\ell_j$. Hence $U=X_j\ell_j\oplus X_k\ell_k$ with $X_j\subset Y_j,\ X_k\subset Y_k$. The $F_i$ components are $Y_j\ell_j+X_k\ell_k$ and $X_j\ell_j+Y_k\ell_k$. Both prescriptions count the same four ordinary heights.
- $G_i,G_j$. The projection onto $L_i$ in the $G_j$ presentation preserves $S$. On $P_i$ it is the outer projection onto $\ell_i$ along $\ell_k$, as follows by resolving the $\ell_k$ coordinate along $m_j,m_k$. Thus the $G_i$ plane part splits along $\ell_i,\ell_k$. Interchanging $i,j$ gives the other splitting. In either computation three line parts are the intrinsic intersections with $X\otimes L_a$ for $a=1,2,3$. The fourth identifies with the image modulo $L_1+L_2+L_3$. Indeed those three lines are independent and the remaining line maps isomorphically to this quotient by (2). All four heights agree.

This proves the lemma. In the third case the use of the prescribed **plane minimum** is essential. Ordinary covolume can change even on one of the marked lines.

## 3. Height on the four-space and quantitative estimates

Use reference metric $G\otimes G$ and ordinary primitive log covolume $h_0$. On each finest direct row part apply (2) if it splits for any such presentation. Otherwise use $h_0$. Sum the answers and divide by four to obtain $f$. A coordinate row projection commutes with every coefficient projection. Consequently on any split $S$ this procedure gives exactly its prescribed height, since the individual prescriptions are row-additive. It is also row-additive on arbitrary $S$. All named steps have height zero. Nonnegativity follows from the line and plane bounds and stability of $G\otimes G$ on row sums, proved by the irreducible isometry argument of [CP099-D3](parity-powers-and-entropy.md). The degree is $-f$. Simultaneous permutations of colors are integral reference isometries, preserving the prescription.

Here is a uniform calculation of the correction $b=h_0/4-f$. Put $\rho=\log(3)/4<0.275$. For $r$ rows we have
$$
                       -0.216r\le b\le0.275r.                    \tag{3}
$$
It suffices to check a single row part.

For $F_i$, first make the inner pair orthonormal, keeping the outer reference. This changes log volume by at most $2r\rho$ in either direction, since the inner log singular values are $\pm\rho$, each repeated twice per row. Passing from the two outer references to the minima decreases the height by between zero and $2r\rho$ before division. Hence $-r\rho/2\le b\le r\rho$.

For $G_i$ put the minimizing outer metric separately on each finest part of the $P_i$ component, and use orthogonal unit generators on the two residual lines. This gives exactly the prescribed volume of the split lattice. In one row the squared singular values of the basis change to the reference have product one by unimodularity and determinant normalization. Their sum is at most $16/3$. Indeed both residual generators have squared length $4/3$. On $P_i$ the pair choice gives another $8/3$, and the reference choice contributes $4/\sqrt3$. Let $L$ be the sum of the positive log singular values and $k$ the number of these. For $k=1$ or $3$, arithmetic-geometric means give
$$
              L\le \frac{k}{2}\log\frac{16}{3k}<0.864.
$$
For $k=2$ apply arithmetic-geometric means to both pairs, using the product condition. Then $2e^L+2e^{-L}\le16/3$, so $L\le\log((4+\sqrt7)/3)<0.80$. The case $k=0$ is immediate. The negative sum has opposite value. Take exterior powers on the full row sum and divide by four. This proves (3) even when the minimizing metrics vary between rows.

For a coordinate cut with image $A$ and vertical kernel $B$ let $D$ be the sum of the log indices of the actual projected lattice in its saturation, divided by four (equivalently the sum of local lengths with weights $\log p$ divided by four). Removing the kernel before orthogonal projection gives $h_0(A)+h_0(B)+4D\le h_0(S)$. The correction in (3) costs at most $0.491r<r\log 2$.

For an integral injection $g$ of $r$ rows into $l$ nonempty output rows, maximum entry modulus $M$ and $n_j$ nonzeros in row $j$, the Jacobian identity and [CP106-D §4](arithmetic-of-one-flag-and-two-subspaces.md) leave slack at least $l(\log2-1/(2\mathrm e))>0.509l$. Indeed the concave majorant there applied to squared singular values of $g/M$ charges a row with $n_j>0$ at most $n_j/(2\mathrm e)$ for $n_j\le\mathrm e$ and $\frac12\log n_j$ otherwise. Subtract from $\log(1+n_j)$ and use $n_j$ integral. Four copies followed by division by four give the same bound. The correction costs at most $0.275r+0.216l\le0.491l$. Empty rows do not matter. Thus, writing $R(S)=\dim S/4$ and $D(g,S)$ for the corresponding normalized log image index,
$$
 \begin{aligned}
 f(A)+f(B)+D&\le f(S)+r\log 2,\\
 f(gS)+D(g,S)&\le f(S)+R(S)\log M+\sum_j\log(1+n_j).
 \end{aligned}
$$
These are the required bounds. In particular there is no degree cost growing with a replication count.

## 4. Why these are measurements on restrictions

For a fixed finite list take direct sums of the above integral representatives, weighting the normalized heights and local data by their coefficient dimensions. After arbitrary deletions each piece either still displays all of (1), or the surviving diagram decomposes integrally by (2), followed by the ordinary plane rule. A plane retaining only two distinct directions splits along their primitive pair. With only one direction any other marked direction supplies a complement. The assignments on derived spaces agree in each case by Section 2 and CP106-D. The dual case uses annihilators in the integral dual with the dual reference. A saturated lattice and its annihilator have equal covolumes in determinant-one dual metrics by complementary minors. Equivalently define the dual correction using the annihilator of the row space, which preserves finest row partitions and gives (3) again. The same map proof applies. Dual bases remain totally unimodular. On planes the alternating identification gives the same corrected rule on both sides.

For completeness the restricted list determines the answer without knowledge of the decompositions used above. Order the labels and collapse equal steps on each piece. A surviving four-space has dimensions one and two on every arm, or two and three in the dual case. Its labeled model is fixed up to simultaneous changes of the two marked triples, which preserve the prescription. A surviving plane has three directions, all triples equivalent with labels. All other pieces are marked lines. Each has scalar endomorphisms and is indecomposable. For any one of these labeled types $T$, compute
$$
 H_T=\{a:T\to E:\ a(T_i)\subseteq E_i\ \forall i\},\qquad
 K_T=\sum_i E_i\otimes T_i^\perp\subset E\otimes T^* .
$$
Here $i$ runs over the **retained** labels. The multiplicity of $T$ is $\dim H_T-\dim(H_T\cap K_T)$ by [CP106-E §3](exceptional-flags-and-minor-bounds.md). Indeed $K_T$ annihilates the reverse maps under the trace pairing, and composition through any other indecomposable is zero since otherwise a scalar unit would split off $T$. On copies of $T$ the pairing is perfect in characteristic zero. The two dimensions are scalar row tests. Thus all weights on every face are intrinsic to the corresponding rational rank list. This does not require making arbitrary rational isomorphisms integral on the old tensor lattice.

## 5. Limits, including a continuous arm

In CP108-R take the same ultralimit of expectations of these normalized dimension masses as for the rational ranks. Every fixed template, on any number of further refined cuts, uses just a finite list of subspaces in dimensions $1,2,4$ at its finitely many inputs, up to the specified models. Hence only finitely many Smith lists occur for it, even including the kernel and saturation steps. Rank distance zero of two rational expressions in a common list implies equality on every positive-mass type. All assignments therefore descend. Each prime estimate holds before averaging, and the same finite-prime support works throughout. Entropy is concave, and the average of optimizing slopes for fixed scores is a subgradient of the averaged maximum. This gives the two column inequalities on the measured object. The higher weight comparison is in [CP108-W](witt-placed-loss.md).

One can keep the three middle marks throughout refinement. Along exhausting finite lists of rational cuts a four-space either retains its six distinct nontrivial marks on restriction or splits into planes by $F_i$. Planes retaining the middle marks remain planes. Distribute the mass of a split piece in proportion to dimension as in CP106-D §6. These transition probabilities compose because the resulting multiplicities are intrinsic as just proved. On the countable nested system they define a probability law by successive conditional sampling. Almost every path is always a plane or becomes a four-space permanently from some stage. On the final type, each varying arm has at most two nontrivial proper levels and the retained jumps on the finer lists determine the cuts. Finite lists realize their prescribed law by restriction. In the Gaussian application the measured rank distribution has no atom at any fixed real threshold, so choices of limiting jump endpoints do not affect the answer there. More directly, changing one threshold by rank distance $\delta$ affects pieces of joint mass at most $4\delta$, since every nonzero change has normalized dimension at least $1/4$. For each fixed template, all data above therefore extend by rational approximation to real cuts. This proves compatibility on the stated families without asserting continuity of arbitrary unbounded heights on a rank completion.

**Boundary.** The argument depends on actual complementary steps. For example, with three zero steps kept it allows a hundred cuts on one positive arm and one further cut on each other arm. It does not cover arbitrary two-sided refinement, or the general unequal paths of CP107-P. Nor does it prove the full continuum of local scaled lattice axioms. The simultaneous weighted comparison here is for finite scored flags on the specified steps.

## 6. The four-space occurs with positive mass

This check concerns the **uniform one-block law**, independently of the harmonic calculation. It shows that the new correction is needed on actual limiting rank data. In CP107-R take three signed directions of amplitude one and on each use zero and the same $t>0$. At string radius $R$ the common fractions are $1/2$ and $\alpha=(1-t/R)_+/2$. In the inner space put $u=2\alpha$. The dimension mass of (1) at this radius is
$$
                         2(3\min(u,1-u)-1)_+ .
$$
Indeed for rational $\alpha$ take an even ambient dimension clearing denominators. A generic triple of half spaces is pairwise complementary. In its graph coordinates the three subspaces of dimension $\alpha\dim E$ are independent generic choices on the inner space. The elementary three-subspace decomposition gives the displayed plane mass by counting pair intersections, the triple intersection and sum. In detail the plane multiplicity is the sum of the three dimensions less the sum of the three pairwise intersection dimensions, plus the triple intersection dimension, less the dimension of the sum. All four quantities scale linearly on common multiples. Thus the direct decomposition stays generic on every multiple. Dividing the bounded error of the CP107-R Wronskian estimate by that multiple gives exactly its limiting ranks. Approximation by rational fractions works by continuity of each fixed rank formula, including the trace test in Section 4. The mass is positive on $3t/2<R<3t$, of positive Maxwell measure. This proves positivity for this law. The proof of the degree and its replication in the harmonic law does not assume equality of the two one-block laws.
