# Two integral generators for the measured comparison

**AP-006.12c.** Let $\Gamma=\langle u,v\mid u^2=v^3=1\rangle$, the modular group. One rank on matrices over $\mathbf Q[\Gamma]$, with compatible lengths over $(\mathbf Z/p^n)[\Gamma]$, suffices to carry the countable comparison. It can include the original marks and their chart arrows. This gives a concrete algebraic target after the [linear rank obstruction](four-letter-linear-rank-inequality-and-local-cost.md). The action here serves to encode the geometry. We do not identify $u,v$ with any previously prescribed geometric operators.

We prove an equivalence with the numerical tests, and an ordered all-prime inequality for **arbitrary matrices in these two operations**. The resulting rational rank is separated by finitely many integer matrices from all finite-dimensional characteristic-zero ranks and all finite von Neumann projection ranks, including limits and mixtures. This requires two generators. For one generator we give a direct approximation argument.

The proof of equivalence and the encoding use no existence input. **Existence of the full physical example** in this note uses the external consistency proof in [AP-006.3](balanced-tests-and-all-physical-flags.md). In particular we have not independently derived the required rank by introducing this group.

## 1. Statement

A Sylvester matrix rank $\rho$ is nonnegative, zero on zero, normalized on the identity of size one, additive on block diagonals, bounded on products by each factor rank, and at least the sum of the diagonal ranks on block triangular matrices. We also use the normalization $\rho(1)=n$ for lengths at depth $n$. An image length with rank-nullity has these properties.

Use $\rho$ over $\mathbf Q[\Gamma]$ and $\rho_{p,n}$ with normalization $n$ over $(\mathbf Z/p^n)[\Gamma]$. All lengths below refer to images. Require
$$
     \rho_{p,n}(p^{n-k}\widetilde A)=\rho_{p,k}(A)
                  \qquad(1\le k\le n)                                 \tag{1}
$$
where the tilde is any lift. For integer group-ring matrices we give an ordered estimate. Take $V$ of size $r$ by $l$, $r_j=\rho(V_{\le j})$ the prefix ranks and $b_i=\sum_{j<i}t_j$, $T=\sum_jt_j$ for integer durations $t_j\ge0$, $T>0$. Put
$$
         \delta_p=\sum_j t_j r_j-
                \rho_{p,T}\big(V\operatorname{diag}(p^{b_i})\big).
$$
Present every entry as a finite sum of integer multiples of words in $u,v$, replacing inverses by positive words. Let $m$ be the sum of the word lengths over all terms of the matrix, with a coefficient counted once regardless of size. Let $s_a$ be the sum of the absolute coefficients on row $a$. Then our construction gives
$$
\begin{aligned}
 \delta_p&\ge0,\\
 \sum_{p\in P}\log p\,\delta_p
   &\le m\log 4+\tfrac12\sum_{a=1}^r\log(1+s_a^2)
                                  +\tfrac{l+r+5m}{2}\log 2 .         \tag{2}
\end{aligned}
$$
Here $P$ is any finite set of primes. The durations may differ at each prime. In particular every integral matrix has its rational rank determined by the depth lengths at any one prime.

For every countable list of elementary names admitting elementary complements in the [prime-power tests](geometry-from-prime-power-tests.md), we construct such ranks. Sections 2–4 give the formula for reading the whole numerical table. For this purpose a complement means that the sum is full and the intersection zero at every depth, in weight. The balanced names have complements by using opposite scores in the same frame at the complementary threshold. At a constant score choose full or zero literally. Other countable physical names and the three chart changes are treated in §5.

Conversely, using the specified words below, impose the following tests on ranks (1)–(2).

1. Use the prescribed corner sizes, and require equality of the normalized readings of each finite matrix calculation on all longer prefixes, as specified in §3.
2. On the recovered names impose elementary depth lengths, the ordered inequality of [AP-006.2 §2](geometry-from-prime-power-tests.md#2-coupling-different-primes) and the additional physical tests of [AP-006.3 §1](balanced-tests-and-all-physical-flags.md#1-binary-input). One can include an elementary complement list. All these conditions on ranks use only matrices and the numerical tests there.

Then the balanced comparison follows. In particular this is a formulation in terms of **one fixed group ring** at each base. The structural equation rules are consequences of matrix rank, as verified below. The sharper ordered test on the named columns is retained in the converse. Estimate (2) by itself does not imply it.

## 2. Integral encoding

We give the formulas for arbitrary endomorphisms $P_1,\ldots,P_d$ of an additive object $M$. They need not commute. The polynomials are integral at 2 and 3. Choose pairwise distinct primes $q_d\ge d+2$ and let $L_d=32q_d$. Work first at fixed $d$ and write $L=L_d$.

Take $L$ copies of $M$ indexed modulo $L$. In formulas $e_j$ denotes coordinate inclusion. Use reflections
$$
         A e_j=e_{-j},\qquad B e_j=e_{-j-1},\qquad AB e_j=e_{j+1}.
$$
Put $s=16$. At sites $s,s+4$ place the identity, and at $r_i=16(i+1)$ place $P_i$. Call the entries $F_j$ at these positive sites. Define
$$
 C e_k=(-1)^k e_k+N e_k,\qquad
 N e_j=e_{j+1} F_j,\qquad N e_{-j}=e_{-j-1} F_j
$$
at the marked sites and their negatives, with $N$ zero elsewhere. The sites are even, all targets odd. Thus $C^2=1$ and $AC=CA$.

Take three sectors of these $L$ copies. Let $u=\operatorname{diag}(A,B,C)$ and $(v x)_j=x_{j+1}$ on sector indices modulo three. In $\mathbf Z[\Gamma]$ put
$$
\begin{gathered}
 a=u,\quad b=vuv^{-1},\quad c=v^{-1}uv,\quad X=ab,\\
 D=X^{-1}(c-X^2 c X^{-2}),\qquad Z=-D X^{-6} D X^6,\\
 E=-Z(X^2-1) Z X^{-1}((bc)^2-1) Z .                                  \tag{3}
\end{gathered}
$$
In the first sector $X$ is the shift by one. There $D$ acts diagonally at $j,j+2$ with entries $F_j,-F_j$ for each positive site $j$. At $-j,-j+2$ it shifts by $-2$ with entries $F_j,-F_j$. All other columns vanish. Consequently $Z$ is exactly the projection onto $s$ in this sector. For a surviving positive path the two contributing columns must differ by 6. The only such pair on the positive side is $s,s+6$, with entries $1,-1$. A path beginning on the negative side would require difference 8 on that side. There is none. The separation of the two sides excludes a mixed path.

On this first sector $Z(X^2-1)Z=-Z$ and $Z X^{-1}((bc)^2-1)Z=Z$. For the latter, $(BC)^2 e_s=-e_s+e_{s+1}$ by substitution. On the other two sectors one of $X^2-1,(bc)^2-1$ vanishes because $CA$ is an involution. Hence $E$ is the projection onto the **single** copy at $s$ in the first sector. This also proves the signs in (3) without any division.

Use all the prefix representations just described. The words
$$
 \boxed{\quad E_d=E X^{L_d} E,\qquad
          Q_{d,i}= E_d X^{s-r_i} D X^{r_i-s} E_d\quad (i\le d)\quad}    \tag{4}
$$
isolate the $d$th representation and read $P_i$ on its selected copy. Indeed $L_j\mid L_d$ holds exactly for $j=d$. In that representation the two shifts in $Q_{d,i}$ move from $s$ to the chosen site and back. The [exact replay](../../computations/check_modular_group_encoding.py) tests (3)–(4) on every column of two examples with noncommuting data.

## 3. Ranks and the ordered estimate

Start from a consistent numerical table and the [generated system](geometry-from-prime-power-tests.md). For an elementary name take $P_i$ to be projection onto it along its complement. At the level of equations $P_i x=y$ means $y$ belongs to the name and $x-y$ to its complement. The two conditions define an honest projection in the system, with the same description at every depth. One can equivalently do the following calculations with graphs of weight-zero vertical kernel and full domain in the equation tables.

Use (3) on the first $d$ operations. Normalize generic ranks and image lengths there by $3L_d$ and average the resulting ranks with weights $2^{-d}$ for $d\ge1$. For a finite list continue with zero entries. This gives Sylvester ranks since the conditions are linear inequalities or equalities. Formula (1) follows from reduction and the identification by multiplication with $p^{n-k}$. In (4) the sizes are
$$
                 \rho(E_d)=\lambda_d=\frac{2^{-d}}{3L_d},
                       \qquad \rho_{p,n}(E_d)=n\lambda_d.              \tag{5}
$$
To read any matrix calculation with names from the first $d$, use the corner unit $E_d$ for scalars and $Q_{d,i}$ for the operations and divide by $\lambda_d$. In particular use images of $Q_{d,i}$ for the marked subgroups. For an image with scalar columns $v_j$ on names $i_j$ take the matrix with columns $v_j Q_{d,i_j}$. Every matrix calculation in this corner gives the same answer when repeated in a longer corner with its own normalization. It is the calculation on the original $M$. These are the prefix agreements in §1.

**Proof of (2).** Fix a prefix representation with $N=3L_d$ copies. Evaluate the matrix by independent chains of letters on the source of each term. Introduce a new full variable per letter output. At each occurrence of a projection in $C$ split the corresponding input coordinate into two fresh variables on the elementary complementary names and impose that their sum is the given input. The first is the projected value. Write the new letter output as the signed coordinate plus the projected value where needed, using ordinary permutation equations elsewhere.

All internal equations belonging to one original column use just that input and its fresh variables. Let their number of rows be $h_i$. The map to those internal rows alone is onto, with a linear section at every depth and generically. Indeed start with zero original input. For each desired residual solve the split equation by the two projections, and then choose the fresh full output to obtain the desired next residual. With all residuals zero the original input is free and the result in the final $rN$ rows is exactly the specified column. The same holds for any prefix by disjointness of internal rows.

Stack the internal and final equations in one scalar matrix $B$ with elementary inputs. Its cumulative generic rank through group $j$ is $\sum_{i\le j}h_i+Nr_j^{(d)}$, where the superscript denotes this normalized prefix representation. At depth $T$ weight the entire variable group $i$ by $p^{b_i}$. Its contribution in its internal rows has length $(T-b_i)h_i$. The section just constructed splits it off, so the kernel over zero internal rows has final image exactly the weighted original image. More explicitly if multiplication by $p^{b_i}$ kills a residual, subtract its section before multiplying. The subtraction is also killed. Hence the internal terms cancel identically in the ordered deficit because
$$
              \sum_j t_j\sum_{i\le j}h_i=\sum_i(T-b_i)h_i.
$$

There are at most $2mN$ internal rows and $(l+3m)N$ input variables. Each internal row has squared norm at most 3. Each of the $N$ copies of final row $a$ has norm at most $s_a$. Append the full coordinate columns on all rows, with zero duration. Apply the ordered test of AP-006.2 using the durations at the ends of the groups and unit determinant prices. The entropy terms are at most $\frac12\log 2$ per column and the determinant is bounded by the product of the diagonal entries of $I+BB^t$. Dividing by $N$ gives (2) uniformly. For separate durations at different primes use (9)–(10) of AP-006.2, which allow exactly this choice. Averaging the representation inequalities proves (2).

## 4. Recovering the equations from ranks

Here are details of the converse so that rank alone is the algebraic input. For the word tests require (5) and
$E_d^2=E_d$, $E_d Q_{d,i} E_d=Q_{d,i}$ in rank, meaning rank zero of the difference, at every base. These relations hold in the construction. Equivalently use $E_dQ_{d,i}$ as image maps throughout and dispense with this condition for bare subgroups. The following calculations use ordinary matrices on the whole group ring, then restrict to the chosen corner.

At depth $n$ write $\beta=\rho_{p,n}$. For a positive primitive formula, namely a system of equations with existential variables, put
$$
 \omega\{x:\ \exists z,\ Mx+Nz=0\}
              =nk-\beta([M\ N])+\beta(N),                             \tag{6}
$$
where $x$ has $k$ entries. Membership in an image is an equation with a new variable. To work on the corner, include membership of each free and bound scalar variable in $\operatorname{im} E_d$. For a marked predicate use $\operatorname{im} E_d Q_{d,i}$. Divide the final value by $\lambda_d$.

For clarity, (6) is monotone for universal inclusions over left modules. Conjoining a second system with new witnesses cannot increase it. In the stacked matrix, the bound for a block triangular matrix keeps the first system with its free columns and adds at least the rank of the new witness columns. If the first implies the second universally, form the left module on formal $x,z$ modulo the rows of the first system. The second system has witnesses there, expressible as linear forms in these generators. Insert those forms by a triangular change in the new variables. The second equations on $x,z$ are now row combinations of the first, removable by row operations. The two ranks then show the conjunction has exactly the first weight. This argument also handles universal inclusions for arbitrary named subgroups on additive modules, since the special subgroups chosen here are instances.

Bounds between zero and $nk$ follow by the usual rank bound on extra columns, obtained by factoring a sum through a block diagonal. Rank-nullity for a matrix $g$ on the free variables follows by stacking $gx=0$ for the kernel, and for the image using $y=gx$ with $x$ moved to the witness columns. The identity on $y$ eliminates the extra block in the total rank. Thus (6) gives
$\omega(A)=\omega(gA)+\omega(A\cap\ker g)$. This proves modularity by applying addition to a product of two predicates. In particular image weights are exactly matrix ranks. All these assertions use only the Sylvester axioms, including invariance under invertible row and column operations by the product bound.

By (1) multiplication by $p^j$ on the whole sort has image of weight $n-j$ and kernel of weight $j$ in one coordinate. The kernel is the image of $p^{n-j}$ in weight by inclusion. The same holds with the appropriate scale factor on the corner and on each named image. Indeed require $\rho_{p,k}(E_d Q_{d,i})=k\lambda_d u_i$ for each depth $k$ (the elementary length test), and use (1) on the same integral word. Hence intersecting those images with the ambient $p^j$ gives their own $p^j$ in weight, first by the kernel rule and then by inclusion.

A formula over depth $k$ pulled back to depth $n$ on the full sort is computed by adding $p^k$ times fresh variables in all its equations. For any matrix $A$ of $a$ rows,
$$
       \rho_{p,n}([\widetilde A\ \ p^k I_a])
                          =(n-k)a+\rho_{p,k}(A).
$$
Apply $p^{n-k}$ to the sum of images. Its kernel is the whole floor $p^k$ in those rows and its image weight is given by (1). In (6) the two floor terms cancel. Thus the pullback adds $(n-k)$ per free variable. For a corner calculation this full pullback lies inside the corner plus the floor and contains the floor. Intersecting with the corner, by modularity, replaces the full floor by the corner floor. It gives the actual corner interpretation modulo $p^k$, since a scalar variable constrained to be in the corner modulo the floor can be replaced there by a corner variable, and in the corner the floor is its own $p^k$ in weight. After normalizing, the added weight is again $n-k$ per variable. This is precisely the quotient test of AP-006.2.

Taking the normalized depth limit of (6) by (2) gives the rational answer on integral equations. Denominators in rational equations can be cleared. Thus the remaining required ordered and physical tests in §1 give the input to AP-006.3. All formulas are read on finite lists, with common values by prefix agreement. This proves the claimed equivalence.

## 5. Original readings, actual changes and restrictions

There are two ways to use the result. For bare existence tests use just the countable balanced names, then the completion in AP-006.3. For an encoding of the **actual** extended system choose any countable list of physical cuts in that completion, including the original signed grids, and include the desired countable family of changes of charts from [AP-006.4a](conditional-maps-on-the-original-marks.md).

Here is why the extra projections can be used without assuming that arbitrary subobjects split. Approximate each chosen score on balanced frames as in AP-006.3. For the thresholds on one score use the same frame and split. Each grid then has elementary complementary steps in that frame. Take a simultaneous ultralimit of the tables including the complements. The old positive and signed readings keep all their previously specified weights, by the rank distance estimates of AP-006.3. For the new complements one only uses compactness of the weights at each fixed test. The numerical tests are closed at fixed prices before taking infima. In particular we do not claim a canonical limit complement on the old object.

For the actual chart maps use the finite enlargements in [AP-006.4b](permutation-arrows-and-arithmetic-volume.md#2-the-finite-enlargement). At each enlargement the arrows are coordinate permutations, and a projected mark on each copy is carried with its complement. At a fixed enlargement the old table with arrows is preserved on adjoining complements, since after writing the permutation matrices all old calculations are scalar equations on the original marks. Equivalently take a limit adding the complements first for each finite enlargement, then the original limit of enlargements. We can put **the permutations themselves** among the $P_i$ in §2. They are allowed as arbitrary endomorphisms. In §3 they enter the output equation as a permuted input coordinate, with no split needed. The row estimates are unchanged, after multiplying all sizes by the order of the finite enlargement and normalizing also by that order. Consequently (1)–(2) pass to the limit including these operations. The old calculations with arrows, even their graphs, are recovered in every corner containing them. Conjugacy of a particular auxiliary complement is required only when it was carried along in the construction.

For instance the equation of a change $g$ on a marked intersection is computed by $y=Q_{d,g}x$ on the corner, with $x$ required to belong to the two image predicates. Through a third chart the same formulas give the same graph by the carried permutation identities. Restriction to a smaller list always uses the same normalized answers. The reconstruction of AP-006.2 therefore identifies the old generated systems over these common formulas. No identification of unrelated ambient sets of elements is needed. The original determinant prices on the named columns and the [metric degree](metric-degree-and-the-ordered-comparison.md) on the original domain retain their hypotheses. We claim (2) on all the new matrices, without assigning zero height or isometry to the two encoding operators.

## 6. A finite separation on the modular group

Include the $13\cdot49$ cuts of [AP-006.12b §2](four-letter-linear-rank-inequality-and-local-cost.md#2-a-fixed-rational-rank-test) in one prefix of length $d$. For each of the thirteen flags use, as the step at threshold $k$, the sum of images
$$
             \sum_{j\ge k}\operatorname{im}(E_d Q_{d,i(j)})
                              \ \subseteq\ \operatorname{im} E_d,
$$
where $i(j)$ is the position of that flag's $j$th cut. The use of all higher steps makes nesting automatic on **arbitrary** substitutions. Read a sum by concatenation and an intersection by subtracting the rank of the concatenation from the two individual ranks. Use (3) of AP-006.12b for the bin scores, multiplying each constant term by the rank of $E_d$ for this unnormalized calculation.

Insert these expressions in (1) of AP-006.12b. The result is a fixed rational linear combination of ranks of integer group-ring matrices. It is nonnegative on every finite-dimensional characteristic-zero substitution and on every substitution in finite von Neumann algebras with projection rank. Indeed there one has genuine flags on the image of $E_d$, using closed ranges in the tracial case. If the image is zero the combination is zero. Otherwise renormalize on it and apply the inequality. The same holds for pointwise limits and mixtures.

On the constructed $\rho$, the expression is strictly below $-0.045\lambda_d$. The steps in the corner are the original cuts, and the rank of their sums and intersections is exact there. Thus this rational rank is **outside the closed convex hull** of those substitution ranks. The same separating matrices work for $\rho_{p,n}/n$ at each prime and depth, using the elementary pair purity from [AP-006.3 §1](balanced-tests-and-all-physical-flags.md#1-binary-input), Test 4. More explicitly, on two elementary steps the sum has length $n$ times its generic rank, and the individual lengths obey the same rule. Those are all the lengths used in the separation.

One can use only matrices **linear** in $1,u,v$. Replace every monomial applied to an input by successive letter equations with fresh variables as in §3, now over the group ring. Stack the equations and the output. The internal square block on fresh variables is triangular with identity diagonal. Invertible elimination leaves the original matrix and an identity of known size. Their ranks add for every Sylvester rank, so arbitrary terms can be replaced by linear pencils and constants. Inverses in the formulas are positive words by the two group relations. The separation even holds against arbitrary substitutions of two operators into the resulting pencils, by using these same positive words in the original polynomials. The substituted $E_d$ need not be idempotent for the nested-image argument.

In particular, forgetting the two finite-order relations by pullback along the free associative algebra on two generators already gives a rank with this finite obstruction. This contrasts with the following elementary boundary.

### One generator

Every normalized Sylvester rank on $\mathbf Q[t]$, or on $\mathbf Q[t,t^{-1}]$, is a pointwise limit of normalized matrix ranks of complex evaluations. In the Laurent case use invertible evaluations.

Indeed Smith reduction leaves only scalar values. For each nonunit irreducible $f$ up to associates put $d_f(j)=1-\rho(f^j)$, $d_f(0)=0$. These numbers increase by the product bound and are concave. For the latter use
$$
 \begin{pmatrix} f^j&f^{j-1}\\ 0&f^j\end{pmatrix}
       \ \sim\ \operatorname{diag}(f^{j-1},f^{j+1})
$$
and the triangular inequality for ranks. For coprime factors the defects add by Smith reduction of their direct sum. Consequently $\sum_f d_f(\infty)\le1$.

Give a complex Jordan block of size $j$ at any one root of $f$ the rank proportion
$$
               j\big(2d_f(j)-d_f(j-1)-d_f(j+1)\big).
$$
The proportions are nonnegative and total $d_f(\infty)$ at $f$, by telescoping the summable decreasing increments. The defect on $f^k$ in such a block is $\min(j,k)/j$, since the root is simple. Summing recovers $d_f(k)$ by the same telescoping. Give any remaining mass to a transcendental scalar. Truncate and approximate the rank proportions by integer block repetitions, including block sizes in the proportions. This gives convergence on every matrix. Thus a single operator cannot carry the separation by matrix ranks alone.

## 7. Scope of the reduction

The construction packages all countably many chosen measurements, including the arithmetic ones, in two integral operations. The cost of evaluating a matrix in those operations has the explicit bound (2). The words (4) and the matrix equalities of §4 distinguish compatibility on the same diagrams from a separate choice of ranks for each finite list. They do not prove an intrinsic existence theorem for a rank meeting the physical conditions. A construction using those matrix tests must yield a rank violating the linear inequality of §6. In particular ordinary choices of finite matrices at the rational point, even followed by trace limits, are insufficient.
