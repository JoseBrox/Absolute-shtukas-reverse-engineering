# Literal spectator triads do not admit the naive two-level outer parity extension

The [literal coordinate-carry star](literal-flat-spectator-star.md) is closed under its 87 specified marks. Here is an exact obstruction to widening it by a specific natural class of parity flags. This is **not** a no-go for arbitrary parity geometries: it assumes two-level outer parity scores, spectator-wise reduction, and the unchanged independent \(D\)-slot comparison.

## 1. Two-level parity is forced to be a middle graph

On two literal sign coordinates \(z,w\), take a centered unit parity score \(P_{zw}\) with the two values \(\pm1\) equally frequent. Require zero covariance with each sign bit separately and covariance 1 with their full joint \(B_z+B_w\), as for the native parity partition. Require that its flag reduce the fixed other-coordinate spectator slots. Work first without spectators, in rank \(n\); let \(K\) be its upper half. The full joint has upper cuts \(A=V_{++}\) and \(A+M\), where \(M=V_{+-}\oplus V_{-+}\), with jumps 2. Thus
\[
 \langle P_{zw},B_z+B_w\rangle
 =\frac4n\bigl(\dim(K\cap A)+\dim(K\cap(A+M))-n/2\bigr).
\]
Equality to 1 saturates both elementary dimension maxima, so \(K\) contains all of \(A\) and is contained in \(A+M\). The separate bit covariances being zero imply that it meets each bit upper half in exactly \(A\). Consequently its middle quotient intersects neither mixed coordinate block, and is the graph of an invertible map \(V_{+-}\to V_{-+}\). These arguments also force the result in every spectator slot: the global saturated containments/intersection exclusions are inherited slotwise, and each resulting middle graph has rank at most the common mixed-slot rank with their sum attaining the maximum. No specific slope is required.

Use the literal-star \(C_i^\sigma=N_i+\sigma D_i\). For this test confine the \(D_i\)-completion to the all-outer-minus state (the reserved triads lie in all-outer-plus). This keeps the original \(D\) moments and all primitive shears: on the unreserved rows of one state complete its missing Gram by finitely many opposite score pairs, or by independent centered scalar axes supported there. In particular the \(D_i\) are all zero on the mixed outer Hamming slices where the parity graphs act. More generally the same comparison below applies if those \(D\) readings split independently with the two parity grids and contribute the old zero. The all-plus rows are high for every outer parity, and all-minus rows low; the original star shear preserves these flags. The outer parity on the other two bits is independent in covariance of the given split, so its carry is forced to be the actual score convolution by the usual norm/comparable test.

## 2. A strict equal-table failure

Write the four physical bits \((x,y,z,w)\), and use the same bias \(\sigma\) at the common bit \(x\). Compare the two pairs of marks
\[
 \begin{array}{ll}
 A=(C(x,y;\sigma), B_z), & B=(C(x,y;\sigma),B_w),\\[2mm]
 A'=(C(x,y;\sigma),P_{zw}), & B'=(C(x,z;\sigma),P_{yw}).
 \end{array}
\]
Their two-way tables are equal up to row and column permutations. On the fine side, the first pair has two blocks indexed by the common reported \(y\). For the second pair the blocks are indexed by the shared parity \(y\oplus(z\oplus w)=z\oplus(y\oplus w)\). Within either block both other binary reports run independently with multiplicity one. On the merged side both pairs give an independent pair of binary reports with multiplicity two. These statements refer to physical words, not to scores.

The actual covariance for \(A,B\) is \(3/2\): the same base split plus two distinct independent coordinate bits. For \(A',B'\), the common-bit score contributes 1, the \(D\) contributions give zero, and the remaining comparison is that of \(\tfrac12B_y+P_{zw}\) and \(\tfrac12B_z+P_{yw}\). These are actual carries: the untouched spectator bit splits with the parity graph. Their grades \(3/2,1/2,-1/2,-3/2\) each occupy twice one word-slot rank. For the three proper upper cuts the matrix of intersection ranks on the eight outer bit slots (set the rank of one slot to one) is
\[
                      \begin{pmatrix}
                          1 & 1 & 2\\
                          1 & 2 & 3\\
                          2 & 3 & 5
                      \end{pmatrix}.
\]
To audit it, split into outer Hamming weights. Weight zero contributes none, weight three contributes one to every entry. In weight one each flag has its middle graph across two vertices of a three-slot union (the two graphs use different pairs sharing one vertex). The high cut is empty, and only the two largest proper cuts meet, in a graph of rank one parametrized by the shared vertex. In weight two the two high graphs again have different pairs; the actual midpoint cuts add the complementary full vertex, and the largest cuts include the three slots. This gives contribution \(\bigl(\begin{smallmatrix}0&0&1\\0&1&2\\1&2&3\end{smallmatrix}\bigr)\). All intersections follow solely from invertibility of the graph maps, not from choosing equal slopes. Adding contributions gives the displayed matrix. The grade jumps are one, so the covariance is \(20/8-(\tfrac14+\tfrac12+\tfrac34)^2=1/4\).

Hence the pair of equal tables is unequal in covariance: \(A,B\) give \(3/2\), whereas \(A',B'\) give \(5/4\). The failure is already over the generic rank field. With the explicit unit graph line \(e_{+-}+e_{-+}\) all pair ranks here are primitive at every prime (in each Hamming slice the two possible graph edges form a forest). The [exact checker](../../computations/check_outer_parity_extension.py) verifies the table and rank matrix independently. Changing to arbitrary multi-level parity scores, not reducing spectator slots, or allowing parity to interact with the shared \(D\) geometry is outside this obstruction.


## 3. Actual two-level parity is already forced, even without an own-joint splitting assumption

Assume merely an **actual** centered unit rank flag \(P\), the literal independent two-level bits \(B_a,B_b\), and the three native comparisons \(\langle P,B_a\rangle=\langle P,B_b\rangle=0,\ \langle P,B_a+B_b\rangle=1\). No splitting of \(P\) over the full two-bit grade slots is assumed at this point. Let \(A,B\) be the bit upper halves, with intersection \(V_{++}\) of rank \(n/4\). For an arbitrary upper step \(K\) of \(P\) define
\[
 a=\dim(K\cap V_{++}),\quad
 b=\dim(K\cap A)-a,\quad c=\dim(K\cap B)-a,\quad
 m=\dim(K\cap(A+B)).
\]
Set \(D=m-a-b-c\ge0\) and \(e=\dim K-m\ge0\). The image of \(K\cap(A+B)\) modulo \(V_{++}\) has dimension \(b+c+D\) and meets the two mixed coordinate blocks in dimensions \(b,c\). Its two projections therefore have dimensions \(b+D,c+D\), each at most \(n/4\). If \(k=\dim K\), then
\[
    a-e+D\le k,\qquad a-e+D\le n-k
\]
by \(k=a+b+c+D+e\), \(2a+b+c+2D\le n\), respectively.

Layer cake for the linear objective on comparisons gives
\[
 \langle P,B_a+B_b\rangle-\tfrac12(\langle P,B_a\rangle+\langle P,B_b\rangle)
     =\frac1n\sum_K\Delta P_K(a-e+D).
\]
For example the first term's contribution at \(K\) is \(2(a+m-k)/n\), and the other two combine to \((2a+b+c-k)/n\). The displayed objective is at most \(n^{-1}\sum_K\Delta P_K\min(k,n-k)\). This is the ordinary covariance of the sorted grades of \(P\) against the balanced two-level score \((+1)^{n/2},(-1)^{n/2}\) in an adapted basis, so is at most \(\|P\|=1\). Native comparisons make the left side exactly 1. Equality in ordinary Cauchy on the sorted grid makes the grades of \(P\) **literally** those balanced two grades. Now §1 forces its upper half to contain \(V_{++}\), lie in \(V_{++}\oplus M\), and induce a graph in the middle. Thus neither allowing arbitrarily many grades nor allowing a priori mixing of the own full-joint slots extends the relevant parity choice. To apply §2 as written one still needs actual reduction over the other spectator axes and the stated handling of \(D\). This proof uses literal two-level bit inputs; it does not prove the same rigidity for a separate multilevel replacement of the *bit flags themselves*.

The layer-cake bound also has a direct stability statement with literal fixed two-level input bits: if the three \(P\)-comparisons and its squared norm approach their target values, its own sorted score array is \(L^2\)-close to a balanced two-level array. Indeed the sorted-array covariance in the proof is between the comparison objective, tending to 1, and \(\|P\|\), also tending to 1. This is a quantitative **marginal** rigidity; a stable parity-carried comparison obstruction would additionally need to control the graph positions and the stipulated spectator reductions.
