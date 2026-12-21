# Three collinear sites from determinants

**AP-007.22p.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b10629c6fafb3e6f097fa88cefb55f72c85f2a2b/research/foundations-rebuild/three-collinear-sites-from-determinants.md)); independently reviewed and clarified by Euler’s team. On a line the prices of **all three-site tensors** are forced. We give an intrinsic formula using only two integral bases, real weights and the entries in those bases. The dual formula uses just matrices obtained by contracting the middle site. It works also over discretely valued fields, including those with finite residue characteristic. It does not assign that field-valued price to matrices specified only modulo a prime power. No uniqueness of a plane price is required.

The proof extracts a subspace inequality at a minimizing pair of bases. Its two sides use different flags. A family of auxiliary wires with exponentially varying multiplicities turns this inequality into simultaneous determinant tests. This gives a way to compute observations between a column and a row even when the observation is an arbitrary vector, or the whole system has no preferred columns.

## 1. Two formulas

Let $F$ have the trivial valuation or a real discrete valuation $\lambda$, with ring $O$ and residue field $k$. The sign of a scalar price is $-\lambda$. Put three sites $A,B,C$ in that order on a line, at distances $d,e>0$ between successive sites. Set $w=d+e$. Use a price $\Pi$ with the product, integral restriction and width direct-sum laws of [8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed). For trivial valuation this includes the geometric price. We need only these three sites, with trivial factors allowed.

Take a nonzero tensor, written as matrices $T_b:A^*\to C$ indexed by a basis at $B$. Remove unused endpoint dimensions by integral invertible operations. This is possible by extending bases of the saturated supports. Write $a=\dim A$, $c=\dim C$ after removal.

Vary the integral bases at $A,C$, i.e. use invertible changes over $O$ with inverse over $O$. In those bases take real weights $u_i,v_j$ satisfying
$$
          -\lambda((T_b)_{ji})\le u_i+v_j \qquad\text{for all }b,j,i .
$$
Zero entries impose no condition. Write $L_d(u)=d\log\sum_i\exp(u_i/d)$.

**Theorem.** One has
$$
 \boxed{\qquad \Pi(T)=\min\{L_d(u)+L_e(v)\} .\qquad}                 \tag{1}
$$
In particular the bound by two wires meeting at the middle site, optimized with weights and endpoint bases, is sharp.

For the other formula take nonempty finite lists $\alpha,\beta$, with lengths $m,n$, and arbitrary integral $n$ by $m$ matrices $M_b$. Form
$$
                       Z=\sum_b T_b\otimes M_b .
$$
Give its columns $(i,l)$ scores $\alpha_l$, its rows $(j,r)$ scores $\beta_r$. For each $q$ up to its rank let the sum of the first $q$ numbers $s_1,\ldots,s_q$ be the maximum, over $q$-row and $q$-column minors, of the scores of the selected rows and columns minus the valuation of the determinant. Use empty sum zero. These numbers are decreasing in the weak sense. Then
$$
 \boxed{\qquad \Pi(T)=
      \sup\{L_w(s)-L_d(\alpha)-L_e(\beta)\} .\qquad}                \tag{2}
$$
Zero matrices can be ignored. In fact equality between the two optimizations holds over the indicated fields without assuming existence of any price. Both use the ground field itself.

Here and below the same results apply to the Gauss readings of [22c §2](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#2-generic-maximization-and-the-gauss-extension) with discrete or trivial value group. For real scores obtained by continuous extension we spell out a limit rule in §7. This price statement uses a compatible extending Gauss price where available, including the constructions of 22c; it does not assert such an extension for every given field and price.

## 2. Elementary bounds

For a two-site matrix at distance $w$ the price is $L_w$ of the log Smith values, i.e. the negatives of the valuations of the nonzero Smith entries. Indeed integral invertibles preserve price, and a diagonal is a direct sum. This formula on matrices works independently over every real-valued nonarchimedean field. A largest entry in absolute value clears its row and column by integral operations, giving diagonalization by induction. The top partial sums of log Smith values are the maximum log absolute minors by Cauchy–Binet. In particular integral restriction cannot raise any such sum, so it cannot raise $L_w$. To see this latter implication, partial sums bound the sums of positive parts above every threshold by taking a maximum over the number of terms. Integrate with density $w^{-2}\exp(x/w)$ in the threshold $x$ to compare the sums of exponentials. Products add in log price by diagonalization, and the sum of the exponentials of price divided by $w$ bounds the corresponding quantity for an ordinary sum of matrices by restricting their direct sum.

The numbers $s$ in (2) are just the log Smith values after multiplying rows and columns by the indicated log sizes. For this calculation alone use indeterminates with those log sizes in a Gauss field. The minimum-of-valuations rule is multiplicative by choosing the lexicographically first minimizing terms. Each minor is multiplied by a single monomial. **No extension of the three-site price is needed.**

For the upper bound in (1), split a power $T^{\otimes N}$ in the given bases by the counts at each endpoint. At empirical distributions $p,q$ at $A,C$ there are at most $\exp(NH(p)),\exp(NH(q))$ respective words, with $H$ Shannon entropy. A wire from each endpoint to the middle supplies all these indices. The map at the middle uses the coefficients of the block, each of log size at most $N(pu+qv)$. One can divide by a largest coefficient to make it integral. Thus the price per slot is at most
$$
          dH(p)+eH(q)+pu+qv\le L_d(u)+L_e(v).
$$
There are polynomially many blocks. Adding them costs at most $w$ times the log block count by restriction of a direct sum. Divide by $N$ and pass to the limit.

For each trial of (2) split a power of its scored matrix by counts on the two **auxiliary** indices. On one block with distributions $p,q$, the score contributes $N(p\alpha+q\beta)$. The unscored matrix is a restriction of $T^{\otimes N}$ supplied with the two wires of word sizes at most $\exp(NH(p)),\exp(NH(q))$. Contract at $B$ by the entries of the $M_b$ in each position. The resulting two-site price in the ground field is unchanged by passing to the Gauss field. The same polynomial block bound there gives
$$
                 L_w(s)\le \Pi(T)+L_d(\alpha)+L_e(\beta).
$$
Even without $\Pi$, splitting instead by **both** original and auxiliary endpoint counts bounds $L_w(s)$ by the sum of all four $L$ terms in (1),(2). Indeed entries have log size bounded by the four scores added, and rank is bounded by the smaller of the two word counts. The log rank times $w$ is bounded by $d$ times the log left count plus $e$ times the log right count. This proves weak duality.

The minimum in (1) exists. Normalize $\max u=0$. On a bounded objective sublevel, $\max v$ is bounded above. In every endpoint basis each input coordinate has some coefficient with log size bounded below by a uniform constant, and likewise at the output. For example, the input flattening has a left inverse over $F$ of fixed finite entry bound, and an integral basis vector has maximum absolute coordinate one. The other basis change preserves this maximum norm. Thus all scores are bounded below as well. In these bounds we can ignore entries below a fixed log size. Only finitely many constraint arrays occur by discreteness or triviality, since all entries also have a uniform upper bound. Minimize on the resulting finite union of compact sets.

## 3. The subspace inequality at a minimum

Choose a minimizer. By opposite translations arrange
$$
          \sum_i e^{u_i/d}=\sum_j e^{v_j/e}=D .
$$
Thus the objective is $w\log D$. Order each endpoint by decreasing score. Retain the **tight** entries, those with $-\lambda((T_b)_{ji})=u_i+v_j$. Reduce each after dividing by the power of a fixed uniformizer of that valuation. Use zero elsewhere. With trivial valuation just retain the tight entries. Denote the resulting matrices over $k$ by $R_b:k^a\to k^c$.

For a subspace $W\subset k^a$ put $Y=R(W)=\sum_b R_b W$. Measure $W$ by intersections with the high input spaces and $Y$ by projections to the high output spaces. More precisely, for each distinct $x_i=u_i/d$, let $m_x(W)$ be the increase in $\dim(W\cap A_{\ge x})$ when including score $x$ after all strictly higher scores. Here $A_{\ge x}$ denotes the space spanned by input coordinates with $x_i\ge x$. For $y_j=v_j/e$ use the increases $n_y(Y)$ in $\dim\operatorname{pr}_{C_{\ge y}} Y$. Then
$$
       \mu(W):=\sum_x e^x m_x(W)
               \ \le\ \nu(Y):=\sum_y e^y n_y(Y).                    \tag{3}
$$

To prove this, first work within one class of the $u_i$ modulo the value group, paired with the same class of $-v_j$. The maps $R_b$ have no cross terms between classes. In this class use upper block triangular changes on the input domain and lower block triangular changes on the output space, with blocks for equal weights. They let us assume $W,Y$ are coordinate spaces on sets $I,J$ with multiplicities $m_x,n_y$. Indeed an adapted basis of $W$ has pivots at the **last** nonzero blocks, and for $Y$ one uses the **first** nonzero blocks. Extend the pivot bases within each block and complete triangularly.

We verify that these changes are allowed at the minimum. For the input columns an upper block triangular matrix $U$ on the right of $R_b$ lifts to an integral invertible column operation on $T_b$. In position $(i',i)$ of the operation multiply a lift of $U_{i'i}$ by the uniformizer to valuation $u_{i'}-u_i\ge0$ on its allowed entries. This difference is in the value group. For the left, lower block triangular operation in position $(j,j')$, likewise use valuation $v_{j'}-v_j\ge0$. With trivial valuation the blocks within a class have equal weight. The new entries satisfy the same bounds, and their tight reductions are the transformed matrices. Use the changes taking the coordinate input subspace to $W$ and $Y$ to the coordinate output subspace.

Now decrease $u_i$ on $I$ by a small positive amount and increase $v_j$ on $J$ by the same amount. There are no tight entries from $I$ to the complement of $J$, so feasibility persists. The right derivative of the objective is $(\nu(Y)-\mu(W))/D$. This proves (3) within a class.

For general $W$ take its successive subquotients along a flag of sums of whole classes, and do the same for $Y$. The maps induced by $R_b$ take each input subquotient into the corresponding output subquotient. Replacing $W$ by the direct sum of its subquotients can only increase every high intersection dimension, by filtering the intersection. Replacing $Y$ in this way can only decrease each high projection dimension, by the same argument on its kernel. The weighted sums are positive combinations of those dimensions. Adding the class inequalities proves (3).

## 4. Simultaneous rank tests

Fix $0<\eta<1$. Put $h_i=\lfloor x_i/\eta\rfloor$, $k_j=\lfloor y_j/\eta\rfloor$. For $-N\le l\le N$ give the left auxiliary wire
$$
                 M_l'=\lceil P e^{-l\eta}\rceil
$$
coordinates of score $d l\eta$, and the right wire
$$
                 N_l'=\lceil P e^{2\eta} e^{-l\eta}\rceil
$$
coordinates of score $e l\eta$. The same letter $l$ ranges independently on the two sides. Here $N$ will grow and $P$ can be taken arbitrarily large after fixing $N$.

Assign each input coordinate $(i,l)$ level $h_i+l$, and each output coordinate $(j,l)$ level $k_j+l$, retaining all the replicas. Let $D_q,E_q$ be the coordinate spaces at levels at least $q$ on the two sides. There is a fixed integer $L$ depending on the scores and $\eta$, independent of $N,P$, with the following property. For $N>L$ and all sufficiently large $P$ there are matrices $\bar M_b$ over $k$ such that
$$
  \operatorname{pr}_{E_q}\left(\sum_b R_b\otimes\bar M_b\right)
                    \bigg|_{D_q}\ \text{is injective}
       \quad(-N+L\le q\le N-L).                                    \tag{4}
$$
In (4) the matrices $\bar M_b$ have the full right and left auxiliary sizes as row and column counts.

Here is the size estimate. A vector in $D_q$ has one $k^a$ component for each left auxiliary coordinate. If their span is $W$, such vectors with components in $W$ have available dimension
$$
     A_q(W)=\sum_x m_x(W)
                    \sum_{l\ge q-\lfloor x/\eta\rfloor} M_l' .
$$
For such a fixed vector spanning $W$, the dimension of the possible projected outputs as the matrices vary is
$$
     B_q(W)=\sum_y n_y(R(W))
                    \sum_{l\ge q-\lfloor y/\eta\rfloor} N_l' .
$$
Indeed each right auxiliary coordinate has its own independent row of coefficients, giving precisely the corresponding projection of $R(W)$. All inner sums stop at $N$ and start no lower than $-N$.

Choose $L$ larger than all absolute rounded scores. With $K=P e^{-q\eta}/(1-e^{-\eta})$, geometric summation gives
$$
 \begin{split}
 A_q(W)&\le K\mu(W)+a(2N+1),\\
 B_q(W)&\ge K e^{2\eta}
       \left(e^{-\eta}\nu(R(W))-c e^{-(L+1)\eta}\right).
 \end{split}
$$
For the second inequality the omitted upper tail starts at $N+1$ and $N+1-q\ge L+1$. For $W\ne0$, $\mu(W)\ge\min_i e^{x_i}>0$. By (3), increasing $L$ once if necessary, the gap $B_q(W)-A_q(W)$ tends uniformly to positive infinity with $P$ at fixed $N$.

If $k$ is finite, choose the matrix entries independently uniformly. A fixed nonzero vector spanning $W$ has probability $|k|^{-B_q(W)}$ of going to zero in the projection. Sum over at most $|k|^{A_q(W)}$ vectors for this $W$, then over the fixed finite list of subspaces and thresholds. This proves (4).

If $k$ is infinite, first take algebraically independent matrix entries, say $J_0$ of them. A nonzero kernel vector could be taken over the rational function field in these entries. The inequalities used above hold for its $W$ over that field as well. Indeed one can specialize a basis of $W$ preserving all the finitely many ranks involved by avoiding finitely many vanishing denominators and minors over the infinite field. The space $W$ can be described using at most $a^2$ parameters, and the vector using at most $A_q(W)$ more by linear algebra. Given the vector, the entries satisfy $B_q(W)$ independent linear conditions. Hence their transcendence degree is at most
$$
                 a^2+A_q(W)+J_0-B_q(W)<J_0 ,
$$
a contradiction. Specialize the entries preserving one witnessing minor for each $q$. This proves (4) in both cases.

## 5. Recovering the full price

Lift the matrices in (4) integrally and use them in (2), with the chosen auxiliary scores. Work in the minimizing endpoint bases. These basis changes preserve the scored Smith values because the auxiliary scores are constant on the original indices.

Retain the input levels $b$ in $[-N+L,N-L]$. Let $r_b$ be the count at level $b$, so
$$
                  r_b=\sum_i M'_{b-h_i}.
$$
At each retained threshold $q$, take all retained columns of level at least $q$. By (4) they are independent in the reduced matrix on the rows of level at least $q$. Among those rows choose a basis greedily from high to low. At every higher retained threshold $q'$ it contains at least $\sum_{b\ge q'}r_b$ rows of level at least $q'$, by applying (4) to that smaller column set. All sums over $b$ here are over the retained range.

This nonzero minor over $k$ guarantees a minor of $Z$ whose log size is the sum of the $u_i,v_j$ on the selected coordinates, with repetitions. Indeed in the determinant every product has log size at most that sum. The terms achieving it use only tight entries and their normalized sum reduces to the minor in (4) with the chosen rows and columns. If several $b$-slices of the original tensor contribute to an entry, the same calculation first adds their tight reductions. The existence of a tight product puts the total in the value group even for fractional endpoint scores.

Including the auxiliary scores yields
$$
          \sum_{\rho=1}^{\sum_{b\ge q}r_b} s_\rho
                     \ \ge\ w\eta\sum_{b\ge q} b\,r_b .
$$
The left score of each column at level $b$ is at least $d b\eta$ after including $u_i$. On the right the greedy counts give at least the sum with $e$ in place of $d$. This proves the inequality. Concavity of partial sums of sorted numbers gives the same comparison between the displayed breakpoints. The exponential comparison of §2 now gives
$$
    \sum_\rho e^{s_\rho/w}
       \ge\sum_b r_b e^{b\eta}
       \ge (2N-2L+1) P e^{-\eta}D .
$$
Meanwhile the sums of exponentials on the two auxiliary wires, divided by $(2N+1)P$, tend to $1,e^{2\eta}$ as $P\to\infty$ at fixed $N$. Thus the supremum in (2) is at least
$$
      w\log D-w\eta-2e\eta+
                  w\log\frac{2N-2L+1}{2N+1}.
$$
Let $N\to\infty$ and then $\eta\downarrow0$. This proves (1) and (2) by the elementary bounds. Notice that (4) was needed at many thresholds for the **same** contraction. Just matching one rank, or just matching the largest determinant, need not control a finite distance price.

## 6. A general observation between a column and the row

Put $d=t$ and $e=h-t$, and take the hub limit $h\to\infty$ at $C$. Its rank is $c$. Let $P$ vary over integral bases at $C$ and $v$ over real weights on those coordinates. Form the flattening with rows $i$ and columns $(b,j)$ in this basis. Write $\sigma_i(P,v)$ for its log Smith values with column scores $-v_j$, using all nonzero values with multiplicity. Then
$$
 \boxed{\quad
   \lim_{h\to\infty}c\big(\Pi(T)-h\log c\big)
       =\min_{P,v}
         \left\{\sum_j v_j+
                ct\log\left(\frac1c\sum_i e^{\sigma_i(P,v)/t}\right)
         \right\}.\quad}                                            \tag{5}
$$
In particular this is a minimization on **one** space of integral bases.

For fixed $P,v$ the smallest $L_t(u)$ over input bases is $L_t(\sigma)$. One direction follows by bounding minors. For attainment take a largest entry after scoring the columns, clear its column by integral row operations, and clear its row by column operations integral in the scored coordinates. Induct. To be explicit, multiply the columns by formal scalars of the given log sizes. In any cleared column the scalar cancels in row ratios. After clearing a pivot row the remaining columns are still ground columns times their original scalars, by subtraction of the pivot column times the corresponding entry ratio. Thus all row operations are over $O$. Undoing all column operations on the scored diagonal cannot raise the maximum absolute entry in any given row. This supplies the required input basis and weights.

After subtracting the hub term, the second soft maximum with its uniform term removed decreases to the average of $v$. Interchange the two infima to obtain (5). To see attainment, normalize $\min v=0$. Some coefficient on a zero-weight row has log size bounded below uniformly, by full support at $C$. Thus $\sigma_1$ has a uniform lower bound, and bounded objective bounds all $v$. One can equivalently minimize with the input basis and $u$ retained. In these bounds $\max u$ is bounded above and the full support at $A$ bounds $\min u$ below. Apply the finite constraint argument of §2.

For example, consider columns $B_i$ spanning $C$, with an arbitrary nonzero observation vector $z_i$ at distance $t$, and a column shift $\gamma_i$ at zero. Use $T=\sum_i e_i\otimes z_i\otimes B_i$ with each summand multiplied by its score variable. In (5) the $\sigma_i$ are exactly the log Smith values of the matrix with columns
$$
                         z_i\otimes P^{-1} B_i
$$
with column scores $\gamma_i$ and row scores $-v_j$ on the $C$ component. Here the index $i$ of the singular values runs only to the rank of this matrix. One may use the **original** ring $O$ for $P$, even with real $\gamma_i$. We give the justification next.

## 7. Endpoint scores over the ground field

More generally fix scores $\gamma_i,\delta_j$ on the two original endpoints. Realize them by scalar multipliers of those log sizes in a Gauss extension with a price extending the given one. Equivalently use any such field and price, since the formulas below depend only on the scores. Keep the unscored tensor over the original trivially or discretely valued field.

Allow ground endpoint changes on $A$ preserving the norm with log value
$$
                  \max_i\{-\lambda(x_i)+\gamma_i\}
$$
and similarly on $C$ with $\delta$. These are exactly the operations integral in both directions after conjugation by the score diagonals. In the matrix notation $T_b:A^*\to C$, an endpoint basis change on $A$ acts by its transpose as a right matrix multiplier. Remove zero coordinates after such changes, retaining the scores on the remaining coordinates. Full support can always be reached this way. In the scored endpoint flattening choose a largest weighted entry and clear its column, as in §6, now allowing row scores too. Stripping the row scalars from these operations gives ground changes preserving the indicated norm. A pivot column has only its pivot entry, so the remaining columns may have their pivot row cleared by column operations without changing any entries in the remaining rows. Induction isolates the support by the row changes alone.

Formula (1) holds using these ground changes and the constraint
$$
            -\lambda((T_b)_{ji})+\gamma_i+\delta_j\le u_i+v_j.       \tag{6}
$$
For (2) add the original endpoint scores to the corresponding rows and columns in computing $s$. Both auxiliary lists and their costs are unchanged. Here are the details ensuring descent to the ground changes.

* The bounds of §2 apply in the scored field. For the minimum use the same compactness argument. Each coefficient log size now belongs to a fixed translate of the ground group for its index pair, and uniform bounds hold using the full-support flattenings in the scored field.
* In §3 the classes are $u_i-\gamma_i$ and $-v_j+\delta_j$ modulo the ground value group. Normalize tight entries using the **ground** valuation. In the right column change use valuation $(u_{i'}-\gamma_{i'})-(u_i-\gamma_i)$, which is available in the ground field and gives valuation $u_{i'}-u_i\ge0$ after conjugation in the scored tensor. In the left row change use $(v_{j'}-\delta_{j'})-(v_j-\delta_j)$, giving $v_{j'}-v_j\ge0$ after conjugation. Both inverses are allowed by block triangularity and the invertible diagonal blocks in scored coordinates. This proves exactly (3) with the original $u,v$ and reductions over $k$.
* Sections 4 and 5 now work verbatim on the ground reductions. The full determinant in scored coordinates carries a common product of row and column factors, so the same ground minor certifies the required size. Matrices $M_b$ can still be taken over the ground ring. The changes of basis used on the contraction act integrally in both directions at the original scores.

This proves (6) and its dual assertion. Applying the same scored pivot argument in §6 gives (5) with the stated ground bases at $C$ for the column example. If the columns at zero have dependencies, one may equivalently use the full list and all the **nonzero** Smith entries. The discarded zero rows after weighted elimination have no effect on these entries for any choice at $C$.

For Gauss scores on other parts of a tensor, in the setting of compatible extending prices from 22c a separate limit rule suffices. Approximate the weights by weights commensurable with the discrete group, or by rational weights in the trivial case. Apply (1) over the resulting discrete Gauss fields to a fixed rational-function tensor. The resulting prices converge by [22c §2](simultaneous-comparison-at-fixed-polynomial-multiplicities.md#2-generic-maximization-and-the-gauss-extension). For a fixed polynomial this continuity is uniform in the site distances for changes of the weights alone, by the degree bound on the slopes per slot in 22c (3). Clearing denominators gives the same conclusion for fractions. Thus one may also pass through (5) for a fixed rational-function tensor of unchanged rank. We make no discreteness assumption on the scores in (6).

## 8. The purely geometric answer

In trivial valuation without scores the minimum can be read from a single filtration. Starting with the entire matrix space, choose the largest nonzero input subspace $W$ minimizing
$$
                       \frac{\dim\sum_b T_b W}{\dim W}.
$$
Record its dimensions $a_1,c_1$ on the two sides and pass to the quotient by $W,\sum_b T_bW$. Repeat until finished, writing the dimensions of the successive pieces as $a_l,c_l$.

These choices exist and are unique. Image dimension is submodular on subspaces by inclusion on intersections and equality on sums. Subtract the minimum ratio times dimension and take sums of minimizers. In the quotient any ratio less than or equal to the preceding minimum would violate either minimality or largest dimension by taking preimages. Full support gives positive dimensions on the first piece and exhaustion on both sides. Thus the slopes $c_l/a_l$ strictly increase.

Then
$$
 \boxed{\quad \Pi(T)=w\log\sum_l a_l^{d/w}c_l^{e/w},
        \qquad
        \lim_{h\to\infty} c(\Pi(T)-h\log c)
                   =t\sum_l c_l\log(a_l/c_l).\quad}                  \tag{7}
$$
In the second formula use $d=t,e=h-t$. To prove the first, take adapted bases and on piece $l$ set
$$
            u_l=(de/w)\log(c_l/a_l),\qquad v_l=-u_l .
$$
Each input piece maps into its own and earlier output pieces, so (1) gives the upper bound. Only the diagonal pieces are tight. On each, every subspace has image dimension at least $c_l/a_l$ times its dimension. This gives (3) on the piece since $e^{u_l/d}/e^{v_l/e}=c_l/a_l$. Add by the class argument of §3. Also the two sums of exponentials agree. Sections 4 and 5 give the reverse bound. The limit follows by differentiation at $t/h=0$.

For a **single row** with arbitrary nonzero observation vectors, (5) with no scores in trivial valuation gives $t$ times the log dimension of their span. For $a=1$ with $c>1$ independent directions supplied by the middle slices the limit in (7) is $-tc\log c$. For distinct column symbols and a row of ones with scores, (5) gives $t\log\sum_i e^{\gamma_i/t}$, as in [22m §3](vertical-labels-and-failure-of-interchange.md#3-constant-physical-inputs).

**Scope.** These are paper proofs. The formulas determine the three-site laws before averaging and use determinant witnesses of unbounded auxiliary size. They do not assert independence of arbitrary observations, or a price formula for sites off the line. In particular the obstruction of 22m §5 still applies.
