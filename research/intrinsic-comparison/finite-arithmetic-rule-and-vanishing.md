# A direct arithmetic rule and bounded polynomial vanishing

15 December 2026 · Main/D, D-018, questions 4–6 · [CP-100](../../checkpoints/CP-100-rank-degree-and-arithmetic-vanishing.md). Proofs below, independent review pending.

**What is obtained.** At depth one the very same finite polynomial rank satisfies both the local tests and the simultaneous arithmetic inequality. The proof extends to mixed depths with a common center per deeper label in each rule. The cutoff can be fixed before the input points, and all sufficiently large primes work. At fixed complexity a prime at most linear in the log-height parameter suffices. There is also a direct proof of bounded vanishing at depth one over the integers and over number fields. In arbitrary depth a controlled polynomial parametrization suffices for vanishing. These are restricted versions and refinements of comparison targets from Alpöge, Anonymous and Claude. We use their definitions. The general existence, vanishing and Diophantine theorems are not inputs. No priority claim or independent kernel verification.

**Sources.** Use the [pinned project-11 directory](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P) with [CP096's provenance limits](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md). Write M followed by digits for the corresponding Lean module. The precise targets are

- [M67108](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M67108.lean#L27-L92) `w877795`, `w903476`, `w123803` and `w731778`, with [M44363](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M44363.lean#L14-L24) `w077423` and `w093809`.
- [M56484](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M56484.lean) `v855993`, `null`, `v285448`, `w763284`. Use M41727 for formal operations, M52671 for leaf count, M36453 for the polynomial spaces, M35199 for reversed lattice operations, M58801 for ordinary lifts, and M13756 for the algebraic closure of the prime field.
- [C51, AP228](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/60e3871f4672cdc74dfb9677a310105dda2a0f1b/research/additive-period-geometry/149-released-witt-vanishing-and-vertical-jet-rank.md) supplies the finite normalization and local predicates. [E39, RA237](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/667179c6f1f67202a30f721655b2b13fca1d8a8c/research/relative-addition-geometry/102-released-witt-frobenius-native-bridge.md) and [CP098-W](../../checkpoints/CP-098-post-release-audit-and-next-tests.md) treat depth maps. The proofs below address the extra arithmetic inequality and the bounded recursion.

## Two elementary facts

For an algebraic integer use the maximum absolute value over its complex embeddings as its house. If a matrix over algebraic integers has $R$ columns and entries of house at most $e^h$, $h\ge0$, its kernel over the fraction field has a spanning set of integral vectors with log house at most $R(h+\log R)$ for $R\ge1$. Choose a maximal nonsingular minor and set each free variable in turn to its determinant, the others to zero. Cramer's rule gives minors of the same size for the remaining entries. The rank-zero case uses unit vectors.

A fixed finite diagram of such matrices, including rational coefficients, kernels, sums, intersections, projections and ranks, reduces correctly outside a finite set of rational primes. Clear denominators and exclude prime divisors of norms of the finitely many nonzero pivots and minors used in the successive calculations. Each basis calculation then reduces, with the same rank, over any residue field and its algebraic closure. Real cutoffs here specify finite sets of monomials before reduction. This argument alone gives no uniformity for a diagram growing with the prime.

## 4. CP100-W. The arithmetic rule at depth one

Let there be at most $c$ variables, all labels of depth one, $k\ge1$, and $E\ge4$ an integer. Retain the source hypotheses of `w731778` and set
$$
 N=k,\qquad \epsilon=1/E,\qquad
 D=\binom{c+k-1}{c},\qquad R=2kD,\qquad J_0=Q=32kER^2 .
$$
Then the conclusion `w123803` holds at these constants. In fact the additive slack $1/k$ in the arithmetic rule can be zero. The height tolerance there can be taken to be $u=8R^2/(kQ)$, which is at most $2\epsilon$. The same proof works with any larger common $J_0=Q$. A larger ambient exponent in the congruence presents no problem when all label depths are one. See the mixed-depth corollary below for a more general statement.

### Setup and normalization

Put $V=\{F:\deg F<N\}$ over the field being used. For a jet atom $t(z,T,a)$ let $W_t$ consist of polynomials in $V$ whose expansion at the point $z$ has only terms $X^\beta$ with $\sum_{i\in T}\beta_i>aN$. For a cut $c(\omega,\gamma)$ keep only terms $\omega\cdot\alpha<\gamma N$ in the original coordinates. Formal join means intersection of polynomial spaces and formal meet means sum. For expressions $A,B$ put
$$
 d(A,B)=\dim W_B-\dim(W_A\cap W_B),\quad
 L(A,B)=d(A,B)/\dim\{F:\deg F<3\epsilon N\}.
$$
Equivalently $d$ is the rank of the image of $W_B$ in $V/W_A$. The denominator is positive and the same for every pair.

Here are the local tests, included to fix the sign and the scale. The triangle inequality and the bound on a meet in the second argument are immediate from dimensions of images and sums. For the upper test take $H$ in every required high-order space at the listed points with selected set $T$ and threshold $b$. For $T'\supseteq T$ and any $\alpha$ with $|\alpha|_{T'}\le aN$, the Hasse derivative (coefficient of $Y^\alpha$ in $H(X+Y)$) has selected order greater than $(b-a-2\epsilon)N$ at those points and degree below $(1+3\epsilon)N$. The vanishing premise gives zero for that derivative at $z$. Consequently the directed length from $t(z,T',a)$ is zero. Negative $a$ gives zero directly. For the lower test, multiplication by the supplied $F$ nonzero at $z$ embeds the space of multipliers of degree below $3\epsilon N$ in the quotient by the high-order jet condition with $a\ge3\epsilon$. Indeed the lowest selected order of a product is the sum of the orders, including when some variables have weight zero. The premise puts every product in the specified polynomial space inside $V$. This proves the lower bound one. This is AP228 at depth one.

Write a rule as in M56484 with point $z$, selected set $T$, threshold $\theta$, weights $\omega$, degree cut $\gamma$ and factors $(i_f,g_f,P_f)$. Put
$$
 \begin{aligned}
 A&=t(z,T,w(z)),& B_f&=t(z,\{i_f\},\theta),\\
 K&=c(\omega,\gamma)\vee\bigvee_f
       (P_f\wedge t(o,\{i_f\},g_f+\theta)),&
 \mu_f&=g_f\log y_{z,i_f}/J .
 \end{aligned}
$$
In particular the first jet threshold is $w(z)$, which need not equal $\theta$. The origin is $o$. Each $K$ has at most $k$ leaves. All points occurring in its jet atoms are small. Our claim is
$$
 \left(\sum_f\mu_f-\gamma-u\right)L(A,K)
 \le\sum_f\mu_f\big(L(A,P_f)+L(A,B_f)\big).                    \tag{1}
$$

### Prime order

Fix $J\ge Q$ and $0\ne M\in\mathbf Z$ with $\log|M|\le kJ$. Choose a prime $q\le\lceil8kJ\rceil\le 2J^{10}$ avoiding $M$ before the point data. The elementary prime estimate below proves that this is possible.

Now fix arbitrary admissible data $y,e$ of M44363. Write $a_i=y_{z,i}/q^{e_{z,i}}$ for the current rule. At small points the exponents are zero, so their coordinates are integers bounded by $\exp(J/Q)$. We have
$$
 \log^+|a_i|\le J/Q,\qquad
 e_{z,i}\log q\le(\tau_i-1/k)J,\qquad
 \omega_i=\tau_i\ \text{or}\ (\omega_i=0,\ y_{z,i}=0).
$$
Use $\log^+0=0$. The $y_{z,i_f}$ are positive, pairwise coprime and prime to $q$. Only these consequences of admissibility are needed. We prove (1) over the rationals first.

### Small witnesses with all decompositions at once

Give every node of the expression tree of $K$ its own polynomial vector in $V$. At a formal join equate the parent to both children. At a formal meet equate it to their sum. Impose the required linear equations at the leaves. There are at most $R$ unknown coefficients. All equations have integer entries bounded by $2^k\exp(kJ/Q)$ by the binomial formula at small points. This homogeneous system projects onto precisely $W_K$ in the root coordinates.

The kernel bound gives integral root generators $F$ **together with integral decompositions for all the factors**, with log absolute coefficients at most
$$
 H=R(2kJ/Q+\log R).
$$
In particular for each factor there is a decomposition
$$
 F=G_f+H_f,\qquad G_f\in W_{P_f},\quad
 X_{i_f}^{\lfloor(g_f+\theta)N\rfloor+1}\mid H_f .
$$
Any empty list is harmless. No claim is needed that these generators form a saturated integral basis.

### A single determinant for all the factors

Set $r=d(A,K)$, $r_f=d(A,P_f)$ and $t_f=d(A,B_f)$. If $r=0$ we are done. Otherwise take $r$ of the root generators and $r$ jet coordinates $\beta$ with $|\beta|_T\le w(z)N$ giving a nonzero minor of their translated coefficient matrix at $a$. Denote its determinant by $\Delta$.

For a nonzero monomial contribution to a jet entry, any coordinate of zero weight and zero value leaves no power in the evaluation. All other remaining exponents use denominators whose combined log is bounded by $\gamma NJ$, since $\omega\cdot\alpha<\gamma N$. These denominators are powers of the **same** $q$. Thus for $b=\lfloor\gamma NJ/\log q\rfloor$ we have $0\ne Z=q^{br}\Delta\in\mathbf Z$. Expansion of the determinant gives
$$
 \log|Z|\le r\big[\gamma NJ+H+\log D+k\log2+kJ/Q+\log r\big]
           \le r(\gamma+u)NJ .                                    \tag{2}
$$
For the last bound use $J/Q\ge1$, $2k\le R$, $r\le D\le R$ and $\log R\le R$.

For fixed $f$, the matrix of the $G_f$ parts has rank at most $r_f$. In the matrix of the $H_f$ parts keep just the rows with $\beta_{i_f}>\theta N$, zeroing the others. This matrix has rank at most $t_f$. Indeed in each translated polynomial keep just these high powers in that coordinate, then translate back. The polynomial still has degree below $N$ and now belongs to $W_{B_f}$, and its selected jets are exactly the stated rows. Thus the original square matrix is a matrix of rank at most $r_f+t_f$ plus a matrix divisible in $\mathbf Z[1/q]$ by
$y_{z,i_f}^{\lceil g_f N\rceil}$.
The divisibility follows termwise by retaining the other rows in the displayed decomposition of $H_f$.

Expand the determinant by columns. At least $(r-r_f-t_f)_+$ columns in each nonzero term come from the divisible matrix. All these entries are integral away from $q$. Coprimality gives
$$
 \log|Z|\ \ge\ NJ\sum_f\mu_f(r-r_f-t_f)_+ .
$$
Compare with (2) and divide by the common multiplier dimension. This proves (1).

### One prime and every representative

For the finitely many rules preserve the ranks just used by simultaneous good reduction of all their finite diagrams. Take any such prime $p>k$ with $p\ge k^3$ avoiding $qM$. For every representative satisfying M44363 `w093809` the depth-one coordinates are exactly the reductions of the rational points, since the congruences imply equality modulo $p$. Thus the ranks and (1) hold for all representatives, with $N^3\le p$. Even for an infinite point-label type only finitely many labels enter the rules. The two local tests hold for every expression by the uniform polynomial proof above. This supplies one length for both predicates in `w123803`. There is no invocation of the intermediate transported function `G.w634623` or assertion of equality with it. The direct proof uses the unmodified final atoms, so the intermediate shrinkage map `w300223` is unnecessary here.

### An explicit prime bound

In the depth-one result one can take
$$
          q\le\lceil 8kJ\rceil,\qquad p\le\lceil 64 k^2 R J\rceil.      \tag{2a}
$$
In particular the bounds are linear in $J$ at fixed complexity. Here $p$ may depend on the point data, as required. For integers $n\ge1024$ a central binomial estimate gives
$$
 \sum_{p\le n}\log p\ge n\log2-\log(n+1)-\sqrt n\log n > n/4 .
$$
Indeed $\binom{n}{\lfloor n/2\rfloor}\ge2^n/(n+1)$ divides $\operatorname{lcm}(1,\ldots,n)$. In the factorial valuation formula each power $p^i\le n$ contributes at most one to the valuation of the binomial coefficient. Only primes at most $\sqrt n$ contribute repeated powers to the lcm, each with extra log at most $\log n$. Divide by $n$ and check the decreasing error terms at 1024 (use $2/3<\log 2<7/10$). This gives the first bound before the data are supplied.

For every required pair $A,B$ build the homogeneous system $C_B$ for $W_B$ on all node variables. The needed directed rank is
$$
 d(A,B)=\operatorname{rank}\begin{pmatrix} C_B\\ J_A\end{pmatrix}
                    -\operatorname{rank} C_B ,
$$
where $J_A$ reads the root's selected jets. There are at most $k$ pairs in total, since $1+2\#\{f\}$ per rule is bounded by the leaf count of $K$. Each matrix has at most $R$ columns. In the matrices involving $a$, clear a common power of $q$ up to $q^{k\max_i e_{z,i}}$ on the relevant equations. Its logarithm is at most $kJ$ since $\tau_i\le1$. All resulting integer entries are bounded by $\exp(3kJ)$ by the binomial estimate and admissibility. For each of the two matrices keep just one nonzero maximal minor, using 1 at rank zero. Their product over all pairs has log absolute value at most
$$
              2kR(3kJ+\log R)\le8k^2RJ .
$$
A prime avoiding it and $q$ preserves the ranks, since larger minors vanish identically. Include $qM$ and $(k^3)!$ among the exclusions. Their extra cost is at most $(k+1)J+k^6\le4k^2RJ$ by the choice of $Q$, $R\ge2k$ and $\log q\le J$. The primorial bound now proves (2a), with $p>k^3$. For example one can test the primes in increasing order against these minors if the finite cutoff and support decisions are provided.

### A two-factor rule with positive left side

Let $k=N=8,c=2,E=16$, $M=1,q=5,m=Q$ as above and $J=6m$. Use two depth-one variables $X,Y$, just the origin as small point, and another point with numerators $(2^m,3^m)$ and exponents $(m,m)$. Set $\omega=\tau=(1/2,1/2)$, $T=\{X,Y\}$, $w(z)=\theta=1/8$, $\gamma=1/4$. The two factors have
$$
 (i_1,g_1,P_1)=(X,3,t(o,\{Y\},1/4)),\qquad
 (i_2,g_2,P_2)=(Y,1/8,t(o,T,1)).
$$
The rule has five leaves, its selected thresholds are at least $2/E$, and the numerator and denominator conditions follow from $2\log 3<9/4$, $\log5<9/4$ and the rational coordinates having absolute value below one. The numerators are coprime. Here $W_{P_1}$ is the strip divisible by $Y^3$, $W_{P_2}=0$ and $W_K$ is the line spanned by $Y^3$ after the strict degree cut below four. The ranks $(r,r_1,r_2,t_1,t_2)$ are $(1,3,0,0,0)$ at every prime above 512. Indeed the constant and first-order jets of $Y^3,XY^3,Y^4$ are independent at this point, and the two factor jet thresholds kill first-order jets. The multiplier dimension is three. Already $\mu_1=(\log2)/2>\gamma+u$. The [checker](../../computations/CP-100/check.py) computes these ranks at three primes by modular exponentiation without expanding the inputs.

### Extension to mixed depths with common centers

**Corollary.** For arbitrary positive label depths in M56484 retain `v855993` and the other hypotheses of `w731778`. In particular every factor label $i_f$ has depth one. Suppose that for each rule and each deeper label $l$ there is at most one point label among the jet atoms selecting $l$ in $A,K,P_f,B_f$. This condition on the rule implies the conclusion `w123803` for all admissible points, with the same $J_0,Q,N,u$ as above. The upper bound for $p$ increases as specified below. More generally the proof works whenever the centers on that deeper label coincide modulo $p^{\mathrm{dep}(l)}$ for the representatives used, for all sufficiently large $p$. For example equality of the rational centers in M44363 suffices since the allowed congruences use $p^n$ with $n\ge\mathrm{dep}(l)$.

To prove it use AP228's normalized length in the **entire** digit space, with the actual dimension of the strict multiplier cut $3\epsilon N$ as denominator. The two local tests hold in all depths by the same argument with Witt translation and weighted Hasse coefficients. More explicitly, in the expansion of a monomial under Witt addition, every tensor term has the same total normalized degree in each label across the two copies as the original. Thus the coefficient of an increment of selected weight $b$ lowers selected order by at most $b$ and does not increase ordinary normalized degree. Translation commutes with taking these Hasse coefficients by associativity of Witt addition. This proves the upper test as above. Translation and its inverse preserve the ambient and multiplier degree cuts. For the lower test the translated witness still has nonzero constant coefficient, and minimum selected weight is additive in the polynomial domain. This proves the multiplier injection. These arguments use actual Witt increment coefficients, including carries.

For the comparison (1) translate the deeper variables by their common centers, independently in each rule. Witt translation preserves every upper degree cut with nonnegative site weights by the same homogeneity, including its inverse. Each selected deep center becomes zero. In a jet that does not select a given label, translation of that label is an invertible coefficient change, so imposes no condition on the choice. Thus every space splits into a direct sum indexed by the monomials in the deeper digits. At any fixed deep monomial the remaining variables have depth one. The ambient degree budget is $N$ minus the weight already spent. The degree and jet tests subtract the weight already spent in the corresponding selected labels. Sums and intersections respect this decomposition.

Apply the determinant proof on each block. It uses at most $D$ columns of monomials per node. The original origin jet of factor $f$ and the threshold in $B_f$ are unchanged because the factor label is shallow. The degree budget for bounding the common denominator is at most $\gamma N$. Empty jet images and negative residual budgets cause no difficulty. Although the deep monomial list varies with $p$, its effect on each shallow matrix is **only a choice among subsets of a fixed finite monomial and jet list**. Preserve ranks over all those finitely many shallow patterns, even ones that never occur. All shallow coefficients are reductions of the same rational data. Consequently the exclusions of primes are still finite. Add the unnormalized inequalities and divide once by the full multiplier dimension. This gives one common length, independent of the translations chosen to prove the individual inequalities.

For a quantitative bound, pad each shallow block by zero constraints on disallowed coefficients. Specify its ambient monomials, the test subset at each leaf, and the jet rows for $A$. There are at most $k+2$ such subsets of at most $D$ positions each, hence at most $2^{4R}$ patterns per pair. Selecting the two minors for each pattern proves the same prime bound (2a) with the upper bound for $p$ replaced by $\lceil 64\cdot 2^{4R} k^2 R J\rceil$.

This extension does not handle different deep centers on the same variable in one rule. Witt translation then mixes these monomial blocks, and the finite list argument no longer follows.

### Why the actual grid cannot simply use one center

I checked [M09895](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M09895.lean#L48-L102), [M71072](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M71072.lean#L53-L104) and [M67705](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M67705.lean#L85-L159). At an active factor in `w055378` the expression $P_f$ contains `w140159`, the join of jets at a whole grid of small points. In `w651953` only the factor labels have depth one. The original variables have depth $n$, are selected in `w692926` at every stage, and at a grid point $g$ have values $g_m$ by `w193424`. Thus with at least one original variable, $n>1$ and grid bound at least one, already the centers 0 and 1 on this coordinate are distinct modulo every prime. Neither a larger prime nor a choice of representatives merges them.

There is even a necessary grid size in the stated interpolation premise [M65210 `w600693`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M65210.lean#L12-L23). For parameter dimension $d\ge1$, depth bound $n\ge1$ and integer $M\ge1$, write $B$ for `w623496` at $(d,n,M)$. This premise forces **$B+1\ge M$**. Otherwise choose a prime $p>B+1$, one selected label of depth $n$, degree bound $e_0=1$, and its input polynomial the first parameter. Take $N=B+1$, $\theta=N/M<1$, $\theta'=0$ and the ordinary lift
$$
             \prod_{i=0}^B \left(X_0^{p^{n-1}}-i\right).
$$
It has normalized degree $N$ and translated order one at every grid point since exactly one factor vanishes in the bottom coordinate there. At first parameter $B+1$ it is a unit at the point, contradicting the interpolation conclusion. In the actual application `w310640` is $\lceil k/\alpha\rceil$ where $\alpha$ is `w004386` with the positive small threshold of M09895, hence at least two for $k\ge1$. This argument limits a proposed simplification of that proof. It does not show that the full arithmetic inequality fails at distinct centers.

## 5. CP100-N. Bounded vanishing over the integers and number fields

**Theorem.** For $k\ge1$ and depth $n=1$, the conclusions of M56484 `v285448` and `w763284` hold with the explicit constants below. In fact all sufficiently large primes work for each fixed input. In the number-field case the proof does not need the additional discriminant lower bound on $J$. No claim of optimal constants.

Write $a$ for the number of arithmetic variables over the integers, and $a=d|\iota|$ for the conjugate variables of a degree-$d$ number field. Let $t$ be the number of factors at a stage (one in the number-field case). Put
$$
 D_0=\binom{a+k}{k},\quad L_0=\binom{a+k^2+k}{k^2+k},\quad
 R_0=(2+t)L_0,\quad C=8R_0^2,\qquad J_0=Q=4k C^{D_0+3}.             \tag{3}
$$
In particular the constants are independent of the number of stages and the number of relation labels. One can replace $D_0$ in the exponent by $\min(s,D_0)$. We give the proof separately from (1) to retain the actual bounded subspace products.

### The common characteristic-zero calculation

Work in a number field $L$ containing the coefficients and point coordinates, using all embeddings for house bounds. Over the integers use $L=\mathbf Q$. Denote the point by $b$ with $|\sigma b_i|\le \exp(\tau_i J)$ at every embedding $\sigma$. Write $P_k$ for ordinary polynomials of degree at most $k$, and $P_{k,\gamma}$ for its subspace supported on $\tau\cdot\alpha\le\gamma$. Let $R$ be spanned by the products of **between 1 and $k$** of the relation polynomials, with repetitions. Each relation vanishes at $b$, has degree at most $k$ and coefficients integral of log house at most $J/Q$.

The stage factors $U_{jf}$ over the integers are the ordinary polynomials $u_{jf}^{g_{jf}}$ in the question of M56484. Their values $m_{jf}$ are pairwise coprime positive integers. In the number-field case take all $d$ embeddings of the input field into its normal closure $L$. Use copies of each relation with its coefficients conjugated and variables in the corresponding block. For the one factor take
$$
 U_j=\left(\prod_{\nu=1}^d X_{u(j),\nu}\right)^{g_j},
 \qquad m_j=\left|\operatorname{Norm}(z_{u(j)})\right|^{g_j}.
$$
The value of $U_j$ is $\pm m_j$. The source gap forces the norm to have absolute value greater than one at every used stage. In either case
$$
 \log\prod_f m_{jf}\ \ge\ (\gamma_j+1/k)J,\qquad \gamma_j\ge0 .
$$
In the recursion below, a product of subspaces is the linear span of products.
$$
 B_0=0,\quad
 Y_j=P_{k,\gamma_j}\cap
       \bigcap_f\big((L U_{jf}+R+B_j)P_k\big),\qquad B_{j+1}=B_j+Y_j.   \tag{4}
$$
For a conjugate product of degree $dg_j$ exceeding $k^2$, the ambient bound $L_0$ in (3) needs attention. In that case $dg_j>k^2$ and the term $U_jP_k$ is supported entirely above $k^2$. The terms $(R+B_j)P_k$ can reach $k^2+k$. For uniformity one may simply **omit** $U_j$ when $dg_j>k^2+k$, since no term there can cancel. When $k^2<dg_j\le k^2+k$, keep only the multiplier monomials of degree at most $k^2+k-dg_j$. Every omitted term is distinct, with support above $k^2+k$, so this truncation is exact. This explains why the same $L_0$ works without a restriction on $d$.

Suppose $B_j$ has a basis over $L$ of integral polynomials vanishing at $b$, with log house bounded by $T$. Choose $T\ge C^2 J/Q$. Such a bound is valid initially. All products defining the relation span and the integer factors have coefficient log house at most $k(J/Q+\log D_0)\le T$, by the elementary product bound on sums of absolute coefficients. The field factors have unit coefficient. Multiplication by an individual monomial does not increase coefficient size.

For each $f$, choose a basis of its product space from the displayed generators times multiplier monomials, using the just-described truncation. Use the integral basis vectors spanning $B_j$ over $L$ for the old part. Give the candidate polynomial in $P_{k,\gamma_j}$ and its representations in all these bases separate unknown coefficients and equate the polynomials. There are at most $R_0$ unknowns regardless of the number of relation generators. The kernel bound supplies generators of $Y_j$ with log house at most $CT$ and simultaneous **integral** representations. Here and below a basis means a basis over the field consisting of integral vectors, with no assertion about generating all integral points.

For such a generator $F$, every $m_{jf}$ divides $F(b)$ in $\mathcal O_L$, since all old vectors and relations vanish. Therefore their product divides it. If $F(b)\ne0$, its absolute norm to $\mathbf Q$ is at least $(\prod_f m_{jf})^{[L:\mathbf Q]}$. In each embedding
$$
 \log|\sigma F(b)|\le \log D_0 +CT+\gamma_j J .
$$
Whenever the dimension increases, there have been fewer than $\min(s,D_0)$ earlier increases, so with $T=C^{2+i}J/Q$ for $i$ earlier increases we get $\log D_0+CT<J/k$ by (3). This contradicts the norm lower bound. If the dimension does not increase, $Y_j\subseteq B_j$ already, so retain the old basis with no height increase. Otherwise choose a basis from the union and multiply $T$ by $C$. This proves vanishing through every stage. An empty factor set cannot occur at a used stage under the gap assumption. With no stages the assertion is immediate.

### Return to the exact residue-field statements

Reduce the finite diagram (4) simultaneously at a good rational prime exceeding $k$ and avoiding the prescribed nonzero integer. At depth one Witt substitution in relations and ordinary lifting in the factors are just ordinary reduction. The defining relation span, both weak cuts, bounded multipliers, joins and intersections therefore reduce to the exact M56484 recursion. Vanishing holds over the full algebraic closure by linearity.

For the additional full Witt ring maps in `w763284`, choose an integral primitive element of the normal closure $L$ and exclude primes dividing its index or polynomial discriminant. Its monic minimal polynomial has a simple root in $\overline{\mathbf F}_p$. Lift this root to $W(\overline{\mathbf F}_p)$ by Newton iteration, since the derivative is a unit. The ring is complete with uniformizer $p$ by [Witt's theorem, Theorem 2.1](https://www.math.nagoya-u.ac.jp/~larsh/papers/004/paper.pdf#page=18). Inverting the index is allowed. This gives a ring map on $\mathcal O_L$. Compose this **one** map with the $d$ embeddings of the original field. Their product on any individual input is its norm, as an identity in the full Witt ring. Their zeroth coordinates give precisely the specializations used in (4). In particular no completely split prime or separate prime for each block is required.

## 6. CP100-P. Arbitrary depth on polynomial parametrizations

We now keep all normalized digit weights, all bounded multipliers and all stages in the integer problem `v285448`. In addition to its hypotheses suppose there are $m$ parameters, integer polynomials $P_i(t_1,\ldots,t_m)$ of ordinary degree at most $h\ge1$ and coefficient log size at most $J/Q$, a point $b\in\mathbf Z^m$, and nonnegative parameter weights $\sigma_l$ with
$$
 z=P(b),\qquad \rho_i(P)=0\ \text{identically for each relation},\qquad
 \log^+|b_l|\le\sigma_l J,\qquad
 \deg_\sigma P_i\le\tau_i .                                        \tag{5}
$$
The zero polynomial satisfies every upper degree bound. The parameters need not be coordinates on the whole variety. An identity parametrization covers the relation-free case. The cost of the constant parametrization $P=z$ may violate the coefficient bound, so (5) is a real restriction.

**Theorem.** For each fixed input satisfying (5), at every positive Witt depth the null spaces in `v285448` vanish after substitution of $P$ into the universal Witt tuple, for every sufficiently large prime. The exclusions can be chosen independently of depth. In particular their evaluations at the indicated integer Witt point are zero. Here is one explicit choice of constants. Write $a$ for the original number of variables and $t$ for the number of factors, and set
$$
 B=\binom{m+h}{h},\quad D=\binom{a+k}{k},\quad
 H=\max(1,t) k^2h,\quad L=\binom{m+H}{m},\quad R=(2+t)L,\quad
 C=1+k+\log D+k\log B .
$$
It suffices to take $J_0=Q$ any integer larger than
$$
 4k\left[R\big(k C+\log R\big)+\log L+1\right].                    \tag{6}
$$
In particular a fixed list of bounded-degree parametrizations is covered once its coefficients meet the size hypothesis.

### The weighted obstruction in the parameter ring

Fix a stage, and put $V_f=u_{jf}(P)^{g_{jf}}$. These are nonzero integer polynomials of degree at most $k^2h$, coefficient log size at most $k C J/Q$ by the product bound and $J/Q\ge1$. Their values at $b$ are the required coprime powers. Let $L_j$ be their least common multiple over $\mathbf Q$, up to scalar. We claim
$$
                         \deg_\sigma L_j>\gamma_j.                \tag{7}
$$
The ordinary cutoff $H$ bounds the ordinary degree of the product and of $L_j$. If (7) fails, there is a polynomial of degree at most $H$ and weight at most $\gamma_j$ divisible by all $V_f$ and nonzero at $b$. Indeed the lcm divides the product, whose value is nonzero. Express divisibility by unknown multipliers of degree at most $H-\deg V_f$. The homogeneous system for the common polynomial and the multipliers has at most $R$ columns. An integral kernel generator must evaluate nontrivially at $b$, and its value is divisible by every $V_f(b)$. Its log size is at most
$$
 \gamma_j J+\log L +R(k C J/Q+\log R)<(\gamma_j+1/k)J
$$
by (6), contradicting the gap. This proves (7).

The same strict inequality holds for the lcm over $\overline{\mathbf F}_p$ outside finitely many primes. Indeed over $\mathbf Q$ the indicated low-weight system admits **no nonzero common polynomial at all** by (7) and additivity of maximal weighted degree in a domain. Preserve its ranks and the ordinary degrees of the $V_f$ by good reduction. The lcm in the residue polynomial ring still divides the product, so the same ordinary cutoff suffices. Apply this to all stages at once.

### Why bounded recursion survives

Put $P_0=p^{n-1}$ for depth $n$ (here $P_0$ denotes a number). Evaluate the original universal coordinates by taking the digits of the integer polynomials $P_i$ evaluated by **Witt ring operations** on the universal parameter tuple. This gives a polynomial homomorphism on the first $n$ digits. It sends a polynomial of normalized $\tau$-weight at most $\gamma$ to one of normalized $\sigma$-weight at most $\gamma$. Indeed the $j$-th Witt sum is homogeneous of raw weight $p^j$, and multiplication is bihomogeneous of raw weights $(p^j,p^j)$ in the two families. These identities follow recursively from the ghost identities over the integral universal ring. A product therefore adds the bounds on the weights per site, a sum takes their maximum, and integer constants cost zero. Divide all raw weights by $P_0$ and use (5).

Every relation digit maps to zero by the polynomial identities in (5), so the entire bounded relation span maps to zero. The first digit of $P_i$ is its ordinary reduction on the bottom variables. By M58801 the lifted factor maps to $\overline V_f(t_{1,0},\ldots,t_{m,0})^{P_0}$. Inductively suppose the old null space maps to zero. The image of each polynomial newly admitted in (4)'s digit version is divisible by **each** such power, since its actual bounded product representation maps into that principal ideal. This implication uses the multiplier cutoff in only one direction. No equality with an unbounded ideal or commutation of arbitrary intersections with substitution is required.

In the full digit polynomial ring the common multiple must be divisible by the $P_0$-th power of the residue lcm. Adjoining the other digits preserves divisibility and lcm of polynomials in the bottom variables, by unique factorization. The bottom weights are $\sigma_l/P_0$, so this power has normalized weight **strictly larger** than $\gamma_j$ by (7). The image also has weight at most $\gamma_j$, forcing zero. Induction and specialization at the integer Witt tuple of $b$ finish the proof. Only the finite ordinary systems for (7) contributed exceptional primes.

**A nonlinear family.** Let $P=(S,T,S^2+T)$, with $\sigma=(1/8,1/8)$ and $\tau=(1/8,1/8,1/4)$. Use the actual relation $Z-X^2-Y$, $b=(2^l,3^l)$, $J=16l\log3$, $k=32$, factors $X,Y$ of powers one, and $\gamma=1/16$. Their combined normalized log is $\log6/(16\log3)>3/32$. The last strict inequality is equivalent to $36>27$. The house of the third coordinate is at most $4^l+3^l\le 3^{4l}$. For sufficiently large $l$ all size hypotheses hold. In fact (7) holds directly in every characteristic, with lcm $ST$ of weight $1/4$. For this particular $\gamma$ the relation itself need not pass the cut. For a version admitting the relation, take both powers to be four and $\gamma=1/4$, with the same $k$. Then the ordinary lift of the relation (its bottom coordinate raised to $p^{n-1}$) lies in the relation span at normalized relation weight one and satisfies both cuts. This is a genuine nonzero example in all depths.

**Scope.** The higher-depth proof uses a polynomial family through the given arithmetic point and can handle nonlinear triangular graphs with small coefficients and appropriate weights. An arbitrary isolated large point need not come with any such family. Higher Witt digits of an integer relation involve the prime itself. The simultaneous fixed-matrix reduction argument in Sections 4 and 5 does not address these growing spaces. Neither a proof of the general higher-depth arithmetic rule nor an independent proof of the released abc target follows. The [checks](../../computations/CP-100/check.py) concern finite examples. All three arguments above are symbolic proofs.
