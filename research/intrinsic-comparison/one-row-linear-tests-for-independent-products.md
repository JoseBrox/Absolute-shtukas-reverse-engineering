# One-row linear tests for all independent products

*Source and credit: Persistent Astra 6.3, [the original AP-006.13c packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/one-row-linear-tests-for-independent-products.md). Euler’s audit keeps the comparison conditional on its full rank and arithmetic inputs.*

**AP-006.13c.** There is an entirely linear test for the existence problem of [AP-006.13b](one-filtration-and-three-bit-changes.md). After elimination it uses rational coefficients and symbols for single subspaces of the unit. It requires just one extra operation on linear inequalities. In every term intersect with the **same one-row condition on fresh bits**, including in the constant term. Ordinary finite cancellation is the only possible obstruction.

The main point is the converse. From positivity under those intersections, one can select a rank multiplicative on *all* disjoint rectangles, while maintaining the full comparison at every prime. There is no assumption of independence for any unknown rank, or of a conditional formula for arithmetic lengths. A finite extraction bound works simultaneously against arbitrarily many tests on one side. The argument applies also to other closed linear conditions on the comparison.

We do not prove absence of all cancellation certificates independently of the released existence theorem. A certificate would contradict that input. The objective here is to identify exactly the positivity that remains to be constructed.

## 1. The test

Let $K$ denote the compact convex set of all tables of [AP-006.13b §§1–2](one-filtration-and-three-bit-changes.md#1-the-ring-and-ranks) **omitting (7)**, the disjoint product rule. This includes all the local tables and the arithmetic tests (9). It could a priori be empty. Every matrix rank has a fixed upper bound, given by the smaller dimension times the normalization. All requirements are closed linear equalities and inequalities.

A *one-row condition* $P$ is a rational positive primitive formula in one free row over the algebra of transported projections on finitely many bits. The projections are $g[e_{i,t}]$ in the notation of AP-006.13b. Only these and rational scalars occur as coefficients. In a table $b\in K$, write $b(P)$ for its rational rank, a linear expression by AP-006.13b (3). Write $1$ for the unconstrained row. Put
$$
                         P*U=P\cap U
$$
after moving to disjoint sets of bits. Any choices of the two relocations agree in rank by permutation of the positions, implemented by an invertible group element. The operation on ranks of expressions is associative, commutative and unital in this sense. It always refers to a common free row, with separate witnesses.

**Linear criterion.** There must be a table $b\in K$ such that for every one-row condition $U$ there exists a table $b_U$ in the cone over $K$, of mass $b(U)$, with
$$
                         b_U(P)=b(P*U)\quad\text{for all }P.          \tag{1}
$$
In the cone all requirements are homogenized, including constants, upper bounds and normalizations. In particular mass zero gives the zero table. This is a linear feasibility problem with no products of unknowns. One can equivalently use the cancellation criterion of §5, in which there are no table variables.

**Theorem.** This criterion is equivalent to existence of a member of $K$ satisfying the full (7) of AP-006.13b. Consequently it is equivalent to the balanced tests of [AP-006.3](balanced-tests-and-all-physical-flags.md). In the sufficient direction a single one-row condition in (1) suffices as the extra argument, with no passage to quotient intervals or extra conditional requirements on $b_U$.

Necessity follows at once from (7), by taking $b_U=b(U)b$. We prove sufficiency in two steps.

## 2. Selecting one-row products

Fix any one-row conditions $V_1,\ldots,V_k$, an integer $H\ge1$ and $L=8H$. For this step it suffices to have (1) at
$$
             U_n=V_1^{*n_1}*\cdots*V_k^{*n_k},
             \qquad 0\le n_i\le L .                                  \tag{2}
$$
Here and throughout the copies in a power use distinct bits. There is a convex combination $a$ of the normalized nonzero tables from (2) satisfying
$$
 \boxed{\quad |a(P*V_i)-a(P)a(V_i)|\le
          \sqrt{k/(2H)}+(e/4)^{8H}=:\eta
                \quad\text{for all }P,\quad 1\le i\le k .\quad}        \tag{3}
$$
Thus the number of copies needed on each support is independent of the number and complexity of the conditions $P$. The number of different $n$ in (2) is $(8H+1)^k$.

**Proof.** Write $c_n=b(U_n)$. These numbers lie in $[0,1]$, are nonincreasing in each index, and $c_0=1$. For $t\in[H,2H]^k$ set
$$
 z_n=\prod_i t_i^{n_i}/n_i!,\qquad Z=\sum_n z_n c_n,\qquad
                  a_t=Z^{-1}\sum_n z_n b_{U_n}.
$$
This is a normalized table in $K$. Use probabilities $z_n c_n/Z$ on the finite box. Write $q_n(P)=b_{U_n}(P)/c_n$ when $c_n>0$ and zero otherwise. Then $0\le q_n(P)\le1$ and $a_t(P)=\mathbb E_t q_n(P)$.

Off the upper face $n_i=L$, the identity $b_{U_n}(P*V_i)=b_{U_{n+e_i}}(P)$ follows from (1), with $e_i$ the coordinate vector. Reindexing gives
$$
 \begin{aligned}
 a_t(P*V_i)&=\mathbb E_t\big[(n_i/t_i)q_n(P)\big]+\epsilon_P,\\
 a_t(V_i)&=\mathbb E_t(n_i/t_i)+\epsilon_1,\qquad
              0\le\epsilon_P,\epsilon_1\le\Pr_t(n_i=L).
 \end{aligned}                                                       \tag{4}
$$
The second equality also shows $\mathbb E_t n_i\le t_i$. By $c_n$ decreasing, the mass numerator of the face is at most $t_i^L/L!$ times that of the face $n_i=0$. Thus $\Pr_t(n_i=L)\le(e/4)^{8H}$.

It remains to choose $t$ simultaneously. Differentiating the finite sum gives
$$
             \partial_{t_i}\mathbb E_t n_i=\operatorname{Var}_t(n_i)/t_i .
$$
For fixed other coordinates, the integral of $\operatorname{Var}_t(n_i)/t_i^2$ from $H$ to $2H$ is therefore at most $2$, since the terminal mean is at most $2H$. Averaging on the box supplies a point with
$\sum_i\operatorname{Var}_t(n_i)/t_i^2\le2k/H$. At that point (4) bounds each error by the absolute covariance of $n_i/t_i$ with $q_n(P)$ plus the face mass. The variance of $q_n(P)$ is at most $1/4$. This proves (3).

With (1) for every condition, let the finite lists exhaust the one-row conditions and take $k/H\to0$. Compactness gives a single $a\in K$ with
$$
                        a(P*V)=a(P)a(V)                              \tag{5}
$$
for all one-row conditions. This step does not use any arithmetic operation on the normalized tables other than convex combination and passage to a limit. In particular all their linear inequalities survive, even ones that are sharp.

## 3. From scalar intersections to rectangles with witnesses

Write $r$ for the rational rank of $a$. Let $B$ be a pp object in $q$ rows on a fixed support. Take as $V_1,\ldots,V_q$ the successive one-row images obtained by projecting $B$ to its first coordinate, continuing on the kernel in the remaining rows, and repeating. Their ranks sum to $r(B)$. Suppose (3) holds for those $V_i$. Then for every pp object $A$ in $p$ rows on a disjoint support,
$$
                     r(A\boxtimes B)\le r(A)r(B)+p q\eta .           \tag{6}
$$
Indeed, project off the rows of $A$ one at a time, and then do the same for $B$. Each projected rectangle lies in the rectangle of the projections with the other factor. At each step the kernel is the rectangle with the corresponding kernel, up to omission of zero rows or columns. This bounds the left side by the sum of ranks of the $pq$ scalar intersections. Now use (3). This reasoning uses only upper inclusions for the projected images.

For a reverse bound write
$$
                   A=\{x:\ \exists y\in D,\ Cx+Vy=0\},              \tag{7}
$$
where $D$ is a direct sum in $l$ rows of images of transported projections, their complements or the identity, and $C,V$ are scalar matrices with $s$ rows. Such a presentation exists. A projection $E$ has graph $z=Ex$ given by $z\in\operatorname{im}E$, $x-z\in\operatorname{im}(1-E)$. Introduce intermediate rows for products and sums and clear denominators. Use new variables for membership. This also handles arbitrary bound variables.

Then
$$
                   r(A\boxtimes B)\ge r(A)r(B)-(2l+s)q\eta .         \tag{8}
$$
In fact every one of these projections $E$ commutes with the coefficient algebra on the support of $B$. This follows by disjointness of the permutation supports and the relations of AP-006.13b. Thus $E$ and $1-E$ split $B$, including its witnesses. Applying (6) to the complementary summand gives
$$
           r(D\boxtimes B)\ge r(D)r(B)-lq\eta .
$$
On $M^p\oplus D$ let $J(x,y)=Cx+Vy$, where $M$ denotes the rational unit. Start with the rectangle $(M^p\oplus D)\boxtimes B$. Its image under $J$ in the first factor has rank at most $r(\operatorname{im}J)r(B)+sq\eta$ by (6). From its kernel project to the $x$ rows. This loses at most $r(\ker(V|D))r(B)+lq\eta$ by (6). The result lies in $A\boxtimes B$. Subtracting these bounds proves (8) by rank-nullity in (7). For $\eta=0$ we obtain the full disjoint product condition. This proves the theorem.

The distinction between projection and intersection in this proof matters. We have not treated arbitrary projections of rectangles as automatically full rectangles of projections, or assumed that the witnesses in (7) already lie in $B$.

## 4. Domination suffices

One can replace the equality in (1) by
$$
                          b_U(P)\ \ge\ b(P*U)                         \tag{9}
$$
for every $P$, still with mass $b(U)$. This apparently one-sided test already gives equality, prior to selection. Normalize all statements below by the original unit, so $b_U$ still has its given mass.

In fact for every pp object $A$ the successive coordinate projections of `3 give
$$
                       b_U(A)\ \ge\ b(A\boxtimes U).
$$
For each elementary projection and its complement the two rectangle ranks add to $b(U)$ by the splitting of $U$. The two ranks on the left also add to $b(U)$. Hence the bound is sharp on both, and on any direct sum of them and full rows.

Sharpness persists under taking kernel and image by a scalar matrix $g$ on a sharp object $A$. The kernel on $A\boxtimes U$ is $(\ker(g|A))\boxtimes U$, and the image is contained in $gA\boxtimes U$. The two upper bounds on these pieces sum to $b_U(A)$ by rank-nullity. Both must be attained. By the presentation (7), with the kernel of $J$ followed by projection, this proves sharpness everywhere. This proof includes the case $b(U)=0$.

Thus only *upper* bounds for positive combinations of one-row ranks have to be preserved after restriction. There is also a probabilistic phrasing. For $K$ nonempty, use any finite list of such conditions and any nonnegative rational weights $\lambda_i$. Put
$$
                    C=\max_{c\in K}\sum_i\lambda_i c(P_i).
$$
One and the same $b\in K$ has to satisfy
$$
                    \sum_i\lambda_i b(P_i*U)\le C b(U)             \tag{10}
$$
for every choice of list, weights and $U$. Indeed for fixed $U$ these inequalities characterize (9). In any finite set of coordinates separate the proposed lower bounds from the compact convex projection of $b(U)K$ minus the nonnegative orthant if they are incompatible. This downward closed set is closed, and separation must use nonnegative coefficients. A strict separation can be approximated with rational coefficients. Compactness then handles the entire family. This places **no subtraction of ranks inside the lists being restricted**.

## 5. The finite cancellation criterion

Here are precise rules avoiding even the maximization in (10). They use just finite linear deductions and formal intersection. In particular no decision procedure for the universal ring word problem is needed.

1. Write $K$ as a list of rational affine inequalities on its coordinates, including the box bounds. Use matrices of formal expressions. For each equality of expressions proved by finitely many ring relations impose equality of ranks. This lists all required equalities by the definition of the presented ring, also over $\mathbf Q$ and modulo $p^n$. Use both directions of equalities. Approximate real coefficients from the logarithms in AP-006.13b by rational outer inequalities of arbitrarily increasing precision on the boxes. This is effective, for instance by the convergent series for $\log x$ in $(x-1)/(x+1)$ with a geometric remainder. Add the definitions of the one-row ranks by formula (3) there.
2. Keep any affine inequality on one-row ranks alone obtained by finite rational nonnegative combinations and cancellation of all other coordinates. Write its constant using the symbol $[1]$, and $[P]$ for the other ranks. Allow the same symbol for conditions carried by renaming bit positions. All these identities have finite deductions using conjugation and the Sylvester rank axioms.
3. For an inequality obtained in step 2 of the form
$$
                       \sum_i a_i[P_i]\le c[1],\qquad a_i\ge0 ,
$$
also allow $\sum_i a_i[P_i*U]\le c[U]$ for any one-row condition $U$. The original step 2 inequalities with arbitrary signs remain available without this operation. It suffices to do step 3 **once**, on inequalities from step 2 alone.

**Criterion.** The comparison exists if and only if there is no finite sum of these inequalities with nonnegative integer multiplicities giving
$$
                                [1]\le0 .
$$
Here positive scalar multiples of that conclusion are equivalent after clearing denominators.

Necessity follows on a product table. For sufficiency, any finite incompatibility of the resulting inequalities with $[1]=1$ would give just such a sum by rational linear elimination. One-row bounds $0\le[P]\le[1]$ are available, so compactness gives simultaneous values. The inequalities in step 2 ensure that these values extend to a table $b\in K$. To see this, project any finite subsystem of step 1 onto its one-row coordinates by eliminating the others. All inequalities of that projection are available in step 2. Intersect the resulting finite extension requirements using compactness.

For any $C$ in (10) and any rational $c>C$, the corresponding upper bound with $c$ is already certified in step 2. Indeed the inequality with left side at least $c$ added to step 1 is inconsistent, hence a finite part is inconsistent. Finite rational linear programming duality gives the claimed upper bound, weakening a strict saving by a nonnegative constant if necessary. Step 3 and decreasing $c$ to $C$ give (10). Sections 2–4 finish the proof. Only the existence of the initial table enters the necessity direction.

## 6. What the symbols can be

In the rules it suffices to use one-row solvability conditions
$$
                P(x):\qquad e_1 x\in V D,                            \tag{11}
$$
where $e_1$ is a scalar coordinate column and $D$ is a list of full rows and images of single transported bit projections or their complementary projections. One may require $V$ integral with entries $0,1,-1$ and at most three occurrences per row and per column. To obtain this form, start with (7). Give $x$ a copy $x'$ as a new variable and put $x=x'$ first, with $x$ absent from all other rows. Clear rational denominators. Use new variables for partial sums, replacing multiples by repeated additions or doublings. For every variable give its occurrences separate copies joined by a chain of equality rows, with any membership restriction on one copy. Each copy occurs in at most one original row and two equality rows. Repeated entries, including in doublings, use separate copies. Projection back and introduction of witnesses are inverse at the level of solution conditions. A conjunction with a fresh condition again admits this form.

In particular each symbol is read by just a difference of two matrix ranks and the unit,
$$
                     b(P)=1-b([VD\ e_1])+b(VD),
$$
using $D$ also for the diagonal matrix of the indicated projections. These transformations have finite deductions, either by elimination of the new variables or by the universal inclusion proof for AP-006.13b (3). The sparse restriction is on the matrices defining the **one-row symbols**. The unrestricted matrices and arithmetic tests are still used in step 1.

The remaining independent existence question is the positivity of this list of linear deductions. The reduction does not turn it into a finite decision problem. In particular checking a selection of small systems would not prove it.
