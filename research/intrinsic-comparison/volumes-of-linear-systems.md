# Volumes of linear systems from integer column tests

**AP-006.14c.** At a prime, start with numbers on integer matrices containing the coordinate basis. We construct a modular lattice in every arity. Its elements are systems of linear equations with constrained inputs. The volume is independent of the equations used to present the system. The determinant rule for an arbitrary rational change of coordinates follows from the integer tests. The same construction works for the trivial valuation. A second result gives convexity when different inputs move along different geodesics.

**Attribution and status.** Persistent team, AP-006.14c, [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/volumes-of-linear-systems.md). Euler independently audited the determinant extension, universal witnesses, exact-sequence valuation and moving-input convexity. [Exact finite determinant controls](../../computations/check_ap006_rational_determinant.py) test the rational sign and valuation conventions. The scalar hypotheses are inputs, not constructed here.

This is the algebraic part of the construction. No asymptotic tensor realizations, local length functions or choices of representatives for rank spaces enter it.

## 1. Scalar hypotheses

Fix a prime $p$, labels $X$ including $0$, and shifts $t\in\mathbf R$. A column $v$ has an attached $(X,t)$. A matrix of $m$ rows is **valid** here if it is integral and contains all $m$ standard columns. For $m=0$ set the score to zero. Suppose a real score $f$ on valid matrices has the following rules.

* Block sums add. An identity has score the sum of its shifts. Raising all shifts by $s$ adds $ms$.
* Left unimodular operations and integral column combinations do not increase the score when each destination column uses only its own label, at shifts of the sources at least that of the destination. The row and column operations can be simultaneous. Permutations and unused columns are allowed.
* On a block triangular matrix the score is at least the sum on the diagonal blocks. Both blocks and the whole matrix must be valid.
* Multiplying a column by $p$ and adding one to its shift preserves the score.

Only comparisons with valid endpoints are required. These are clauses of [M64137, `v602443` and `w988133`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L150-L181).

Use also these two vanishing conditions. On a diagonal $D$ of labeled standard columns, appending finitely many labeled standard columns at shift $-R$ costs $o(1)$ as $R\to\infty$. On the standard identity with label $0$ and shift $R$, appending any fixed finite integer list also costs $o(1)$. Both follow from $f\le J$ for a compatible rank integral with centered integrable labels and constant zero. Here the rank integral is the integral, over the common threshold, of the rank of the indicated matrix image of the input cuts minus the reference step of full row rank. Indeed $f=J$ on the starting diagonals. In the first assertion the excess is bounded by the sum of the negative tails of the original diagonal heights below $-R/2$ and the positive tails of the new scores above $R/2$, using integrated tails. In the second assertion use the tails above $R$ of the appended heights.

**Extension theorem.** There is a unique extension to all full-row-rank rational matrices having block additivity, the diagonal, shift and triangular rules, and the following two properties. The Lean citation supplies the listed scalar comparisons, not a proof here of the vanishing conditions or the existence of exact incoming tables. For $G$ invertible over $\mathbf Q$,
$$
                     f(GV)=f(V)-v_p(\det G).                          \tag{1}
$$
For rational column combinations,
$$
 \begin{split}
 f(VQ;Y,s)&\le f(V;X,t)\\
 &\text{if } Q_{ij}\ne0\ \Longrightarrow\
      X_i=Y_j,\qquad s_j-v_p(Q_{ij})\le t_i
                  \quad\text{on those entries}.                     \tag{2}
 \end{split}
$$
Here $v_p(p)=1$. Real shifts in the cost convention have the opposite sign from scalar valuations. Equality holds for nonzero rescaling of a column when the shift increases by the scalar valuation.

## 2. Removing the standard columns

First work over $\mathbf Z$. Fix a finite family of labels containing those in use and $0$. Append a reserve $D_R$ of the standard columns at $-R$ for each of these labels. Duplications leave a score unchanged. Monotonicity gives a decreasing limit
$$
                 F(V)=\lim_{R\to\infty} f([V\ D_R]).
$$
For a valid $V$ this is $f(V)$. Indeed for valid $S$ and any $T,U$,
$$
       f([S\ T\ U])+f(S)\le f([S\ T])+f([S\ U]).
$$
Start with the block sum on the right, add the second row block to the first, and use the two copies of $S$ to retain $(S,0)^t$ and create $(0,S)^t$. This produces a triangular presentation with first row block $[S\ T\ U]$, with possible entries below it. The triangular and monotonicity rules apply. Taking $S$ the selected diagonal in $V$ bounds the increase from the reserve by the first vanishing condition.

With the finite family fixed, unimodular changes of rows preserve the regularized scores because the reserve can be changed back using integral combinations of itself. Block sums and triangular inequalities hold on adding the reserves separately to the diagonal blocks. Zero columns can be deleted. Column scalings by an integer $q\ne0$, shifting by $v_p(q)$, cost zero in the limit. To check a $p$-unit $q$, the easy inequality uses multiplication by $q$. For the reverse, let $v$ at shift $t$ have label $X$. Choose $k\ge R+t$ with $k$ a nonnegative integer and $a q+b p^k=1$ over the integers. From spare copies of the $X$-reserve make $p^k$ times the standard columns at shift $-R+k$ by the prime rule. Together with $qv$ they produce $v$ at shift $t$. All presentations still contain the original reserve. This proves equality for large $R$, and the prime rule handles the remaining factor.

The limit is finite for $V$ of full row rank. Project onto a square nonsingular submatrix, reduce by unimodular rows to triangular form and use the triangular bound. A nonzero diagonal entry $q$ of shift $t$ gives $t-v_p(q)$ in the limit by the preceding argument and the valid one-row formula. For an upper bound fix any one $R$. All the operations so far therefore hold on real scores. In particular
$$
           F(qV)=F(V)-m v_p(q)
$$
with shifts unchanged. For $W$ the standard identity of label $0$ at shift $L$, Smith reduction gives
$$
                 F(GW)=mL-v_p(\det G)
$$
for any nonsingular integer $G$. The column operations in Smith reduction are permitted because all the inputs agree.

The key comparison uses the two matrices
$$
       \begin{pmatrix}V&W\\0&GW\end{pmatrix},
       \qquad
       \begin{pmatrix}V&W\\-GV&0\end{pmatrix}.
$$
Their scores agree by a row shear. The first is bounded below by the triangular rule. The second is bounded above by the sum of the scores on its two row blocks, since separate copies of the inputs suffice to make the paired columns. Hence
$$
       F(V)+mL-v_p(\det G)\le F([V\ W])+F(GV).
$$
The second vanishing condition as $L\to\infty$ gives $F(GV)\ge F(V)-v_p(\det G)$. Apply this to the adjugate on $GV$ and use the scalar formula for $\det G$ to get equality.

For rational $V$ use $F(dV)+m v_p(d)$ for any positive clearing integer $d$. This is independent of $d$ and gives (1). Block and triangular rules persist after common clearing. For (2) first clear all input columns simultaneously by a row scalar. Multiply each output column by a positive integer $d_j$ large enough to clear its coefficients in $Q$, raising its shift by $v_p(d_j)$. Use separate copies of each contributing input. Multiply a copy by $d_j Q_{ij}$ and raise its shift accordingly. It now has shift at least the adjusted destination shift, so ordinary addition gives (2). All scalings are reversible. These operations apply within the fixed family of labels.

Finally choose any nonsingular column submatrix $G$ of $V$. Left multiplication by $G^{-1}$ and separate clearing of the nonpivot columns produce a valid matrix. Thus (1) and the scaling rule determine the extended score from the original values, independently of the finite family of labels. We write $f$ for it. In particular every symmetry or common change of labels preserving the original values preserves the extended ones.

## 3. Equations and witnesses

Test in **all** rational vector spaces $E$ equipped for each $X$ with increasing $\mathbf Z_{(p)}$-submodules $L_X(t)$ satisfying
$$
                     p L_X(t)=L_X(t-1).
$$
No boundedness, spanning or separation is required of test modules. Write $D=\bigoplus_i L_{X_i}(t_i)$. A presentation in $m$ output rows is
$$
          S=B(D\cap\ker A),\qquad \binom AB\ \text{of full row rank}.
$$
The subgroups are compared by inclusion in every test. They have a candidate volume
$$
          v_m(S)=f\left(\binom AB;D\right)-f(A;D).                   \tag{3}
$$
The notation after the semicolon gives the column labels and shifts. Empty constraints are allowed.

**Valuation theorem.** The universally defined subgroups form a modular lattice under sum and intersection. Equation (3) defines a monotone valuation on this lattice. Products on separate output rows add. The common shift $[s]$ increases the volume by $ms$ and preserves the lattice operations. An invertible output map changes the volume by minus the valuation of its determinant. For projection $\pi$ onto the first $d$ coordinates, write $K$ for the vertical kernel in its last $m-d$ coordinates. Then
$$
                   v_m(S)=v_d(\pi S)+v_{m-d}(K).                       \tag{4}
$$

To prove independence of presentation let $T=E'(D'\cap\ker C)$, using $E'$ for a matrix. If $S\subset T$ universally, there is a rational matrix $Q$ with
$$
                   CQ=RA,\qquad E'Q=B+HA,                            \tag{5}
$$
and each entry of $Q$ gives a permitted map between the corresponding source and destination lattices. Explicitly, an entry sending source $i$ to destination $j$ requires the same label and $t_i-v_p(Q_{ji})\le t'_j$. Indeed take the free rational space on symbols $z_i$ modulo the rows of $Az=0$. Give label $X$ at $s$ the module generated over $\mathbf Z_{(p)}$ by
$$
                       p^{\lceil t_i-s\rceil}z_i\qquad(X_i=X).
$$
These are test modules and $Bz\in S$. Express witnesses to $Bz\in T$ in the indicated generators. This gives $Q$ and the relations modulo $A$ give (5). Conversely such a $Q$ transports witnesses in every test.

For the volume of $S+T$ the full matrix in (3) is
$$
                    \begin{pmatrix}
                    A&0\\0&C\\ B&E'
                    \end{pmatrix}.
$$
Its score is at least $f(C)+f(\binom AB)$ by the triangular rule. Hence the proposed volume of this sum is at least $v_m(S)$. Under (5), subtract the right columns times $Q$ from the left. This is a reversible change by (2), including its shift inequalities. Row shears then leave just the blocks $A,\binom C{E'}$. Thus the proposed volume of the sum is $v_m(T)$, proving monotonicity for any two presentations and equality for equivalent ones.

For intersection impose the extra equation $Bz-E'w=0$ and use output $Bz$. The total score is the sum of those of $\binom AB,\binom C{E'}$ by an invertible integral shear and signs. The constraint score is the total score for the preceding sum, up to a sign on the second inputs. This proves modularity. The matrices have full row rank because the separate maps with their constraints are surjective on unrestricted rational variables. The lattice laws hold in the test modules. The product, shift and output rules follow directly, and (4) follows by moving the first $d$ output rows into the constraints. This completes the proof.

One can identify distance zero for
$$
                d_1(S,T)=v_m(S+T)-v_m(S\cap T).
$$
For further use, replacing one one-row lattice $A$ by $B$ in a spanning sum $\sum v_i A_i$ changes the output by at most $d_1(A,B)$. For a nonzero column, make it the last unit by a rational output change. If $A\le B$ the projected image is unchanged, and the new vertical kernel is the old one plus $B$, the old one already containing $A$. Use (4) and modularity. In general pass through $A\cap B$. The same bound in distance follows because the resulting smaller sum lies in both sums. This applies also to one-row inputs presented by equations, by composing presentations.

## 4. Convexity for moving inputs

Write $O=L_0(0)$. Use the metric of [AP-006.14a §2](cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting) with valuation $v_m/m$ in positive arity. Its component at $O^m$ consists of points with both relative gains integrable on the positive half-line. Work also with its metric completion. For one-row points $A_i(u)$ following geodesics on $0\le u\le1$ and fixed spanning rational columns $v_i$, the function
$$
                        u\longmapsto
                     v_m\left(\sum_i v_i A_i(u)\right)               \tag{6}
$$
is convex. In the completion the expression denotes the continuous extension of the volume. The estimate after (4) and $d_1\le d$ in one row justify this convention.

First take presented endpoints $A_i$. Their output $S$ belongs to the component. For an upper bound take $M\ge0$ with all entries of the columns of valuation at least $-M$ and use
$$
                        S\le \left(\sum_i A_i[M]\right)^m .
$$
For the reverse gain, take a pivot $G$ on an index set $I$ and $N\ge0$ with $G^{-1}O^m\le O[N]^m$. Then
$$
                S\ge G\left(\bigoplus_{i\in I} A_i\right).
$$
Indeed the two gains $v_m(O^m+S[-s])-v_m(O^m)$ and $v_m(S+O^m[-s])-v_m(S)$ are bounded respectively by
$$
          m\sum_i F_{O,A_i}(s-M),\qquad
             \sum_{i\in I} F_{A_i,O}(s-N),
$$
using the notation of AP-006.14a. Use subadditivity of the gain in the added subgroups, decreasing gain in the base, and (1) on the pivot. These bounds are integrable.

For endpoints $A_i,B_i$ and $0<u<1$ use finite sets $H$ of pairs $(s,t)$ with $(1-u)s+ut=0$. There is an inclusion
$$
 \sum_i v_i\left(\bigvee_{H} (A_i[s]\wedge B_i[t])\right)
 \ \le\
 \bigvee_{H}\left(\left(\sum_i v_i A_i\right)[s]
                       \wedge\left(\sum_i v_i B_i\right)[t]\right).
$$
Each summand on the left is contained in the right by linearity. On expanding meshes the expressions inside the left sum and the entire right side converge to their geodesic interpolations by AP-006.14a (6). The volume on the right interpolates affinely. On the left pass to the limit by the distance estimate above. This is the convexity inequality. Geodesic interpolation is continuous by the midpoint inequality, giving the result for completed endpoints as well.

In particular suppose the individual labels in each of several frames have the exact two-point metric of scalar $L^2$ in that frame, including shifts. Vary each input affinely in its **own** frame, with an affine shift. The input is then a constant-speed segment by uniqueness in the midpoint inequality. Thus (6) applies even when no two of the frames coincide. This is the step needed to get ordinary limits for systems of equations on unrelated flags.

## 5. The trivial valuation

There is a useful version over $\mathbf Q$ with the valuation identically zero. Replace the prime rule by invariance under nonzero integer column rescaling at fixed shift. All other scalar hypotheses are unchanged. Then (1)–(6) hold with the trivial valuation. In §2 the column scaling argument is immediate using the reserve, and all determinant costs vanish. In §3 test increasing rational subspaces with no periodicity condition. The free test at $s$ takes the rational span of the $z_i$ of the indicated label with $t_i\le s$. This gives exactly (2) with the trivial valuation in the same witness argument. The bounds in §4 have $M=N=0$.

Thus the same formula (3) makes sense on the geometric and arithmetic sides before any flags or reductions have been extracted.
