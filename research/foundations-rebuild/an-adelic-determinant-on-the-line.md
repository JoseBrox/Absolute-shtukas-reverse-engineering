# An adelic determinant on the line

**AP-007.22r.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a64271854bff0e78266b29c2c0ed2653191a53e/research/foundations-rebuild/an-adelic-determinant-on-the-line.md)); independently reviewed and clarified by Euler’s team. We derive the simultaneous arithmetic comparison on the line from integral chains. We compute **every** first-order prime loss by a finite-dimensional optimization on graded spaces, with no derivative left in the formula. The same spaces carry a real determinant comparison. Its proof uses the slopes of ordinary adelic vector spaces. It does not import the starting plane, the simultaneous comparison theorem, or the choice of a prime law.

A crucial feature is the order of the two flags on each intermediate space. The determinant at one end uses restriction first, the other uses quotient first. Their difference is controlled by one list of singular values.

## 1. Statement

Let $T\ne0$ be a tensor over a number field $K$ on ordered sites $0,\ldots,n$, $n\ge1$, with gaps $d_i>0$. Use the ordinary absolute values, $|p|_v=p^{-1}$ over $p$, and weights $n_v=[K_v:\mathbf Q_v]/[K:\mathbf Q]$. Let $H$ be the [intrinsic line price](an-intrinsic-price-on-the-whole-line.md) for the trivial valuation at these gaps. At $v$ finite write $\Pi_{v,\rho}$ for that price at gaps $\rho d_i$ using $\log|\cdot|_v$ on scalars. Define
$$
     \Delta_v=\lim_{\rho\to\infty}
                    \big(\rho H(T)-\Pi_{v,\rho}(T)\big).
$$
We shall prove existence and a formula in §5. It is the first-order loss on scaling the scalar log value down by $1/\rho$. It can have either sign for a tensor with denominators.

Take an optimal geometric chain as in [22q §§1–4](an-intrinsic-price-on-the-whole-line.md#1-chains-and-the-two-optimizations) over $K$. With $u_i=\ell_i+r_i$ on gap $i$ define
$$
            p_i(z)=\frac{\exp(u_i(z)/d_i)}
                           {\sum_x\exp(u_i(x)/d_i)}.
$$
This probability vector has as many entries as the rank of the cut there. For one gap take it uniform on the rank. At an infinite place let $s_{i,v,j}$ be the decreasing list of **logarithms** of nonzero singular values of the matrix of $T$ across cut $i$, with standard Euclidean or Hermitian metrics. Put $F_v(T)$ equal to the Euclidean norm of all its entries.

**Theorem.** For any independently chosen $\rho_v>0$,
$$
 \begin{split}
 \sum_{v\text{ finite}} n_v
          \big(\rho_v H(T)-\Pi_{v,\rho_v}(T)\big)
 &\le\sum_{v\text{ finite}} n_v\Delta_v\\
 &\le\sum_{v\mid\infty} n_v\, C_v(T)\\
 &\le\sum_{v\mid\infty} n_v
            \min_{1\le i\le n}\sum_j p_i^\downarrow(j)s_{i,v,j}\\
 &\le\sum_{v\mid\infty} n_v\log F_v(T)
                        -\tfrac12\max_i H_{\rm Sh}(p_i).
 \end{split}                                                       \tag{1}
$$
Here $H_{\rm Sh}$ is Shannon entropy. The finite terms vanish outside a fixed finite set independent of the scales. Each $C_v$ in (1) is the determinant optimization in §3, using the individual symbol maps. We prove that it is intrinsic by (9). In particular the left side involves no choice of a favorable local sample. Every price satisfying the three laws on the line gives these same values.

One can also group symbols into operators at the infinite places. The comparison through the second inequality still holds for each such grouping. The last two bounds use the individual symbol convention.

## 2. Two flags at each gap

Use the minimal chain and include the endpoint maps, so that each site $i$ has a list
$$
                  T_{i,b}:V_i\longrightarrow V_{i+1}
                           \qquad(0\le i\le n).
$$
Here $V_0=V_{n+1}=K$. A tensor entry is the product along the indicated path from scalar to scalar. The outermost lists span the first gap and separate the last. We keep the original physical symbols $b$ even if their coordinates are dependent. In the geometric chain take $\ell_1=r_n=0$ as in 22q, with $r_0=\ell_{n+1}=0$ and unit masses on the two scalar spaces. For one gap take all scores zero. In the given bases,
$$
             (T_{i,b})_{yx}\ne0
                     \quad\Longrightarrow\quad
                    r_i(x)+\ell_{i+1}(y)\ge0.                       \tag{2}
$$

On $V_i$ let $F_i$ include low $r_i$ first, and $E_i$ include high $\ell_i$ first, in whole equal-score blocks. Use the indicated coordinate subspaces. For each transition and each occurring $s$ there are induced maps
$$
         X_{i,b,s}: U_s=\operatorname{gr}^{F_i}_{r_i=s} V_i
            \longrightarrow
              W_s=\operatorname{gr}^{E_{i+1}}_{\ell_{i+1}=-s}V_{i+1}.
                                                                    \tag{3}
$$
This follows from (2) by restriction and quotient. They are the matrices of the tight entries. On $U_s$ the second flag $E_i$ includes high $p_i$ first. On $W_s$ the second flag $F_{i+1}$ includes low $p_{i+1}$ first.

Suppress $i,s$ temporarily. Write the positive distinct weights on $U_s$ as $a_1>\cdots>a_g$, with $a_{g+1}=0$. Put $\delta a_j=a_j-a_{j+1}$ and $U_j^+$ equal to the subspace of weight at least $a_j$. For the analogous $b_1'>\cdots>b_h'$ on $W_s$, write $W_j^+$ for the **quotient** by the subspace of weights below $b_j'$, with quotient map $\pi_j$. The subspace inequalities of 22q (7) say
$$
       \sum_j\delta a_j\,\dim(L\cap U_j^+)
          \ \le\
       \sum_j\delta b_j'\,\dim\pi_j\Big(\sum_b X_{i,b,s}L\Big)
                        \qquad(L\subseteq U_s).                    \tag{4}
$$
Indeed in trivial valuation the matching classes in 22q are the individual values $s,-s$. Divide by the common exponential sum there. The total weighted dimensions on the two sides are equal for each $s$, since the inequalities for the whole input, summed over $s$, fit between total masses one and one. Empty classes can be ignored. At the two end transitions (4) follows directly from spanning and separation. This includes the one-gap case.

In particular $\sum_z p_i(z)r_i(z)+\sum_z p_{i+1}(z)\ell_{i+1}(z)=0$ for every transition. Applying the soft maximum identity at the optimizer gives
$$
                           H(T)=\sum_i d_i H_{\rm Sh}(p_i).          \tag{5}
$$
These are the same weights that will enter both the prime and real determinants.

## 3. A determinant problem at each place

Use split maximum norms with arbitrary positive real weights at a finite place and Hilbert norms at infinity. For a norm $A$, write $l(A)$ for the log norm of the determinant of the indicated coordinate basis. At infinity this is half the log Gram determinant. At a finite place use the exterior maximum norm in a splitting basis, multiplying the weights in that basis. Determinants add through a subspace and its quotient in compatible bases with induced norms. At a finite place a basis splitting a norm and adapted to a given flag can be obtained by largest weighted pivot elimination. For one vector, project along it onto the coordinate complement to a largest weighted component. The line and complement are orthogonal for the maximum norm by the pivot bound. Continue in the quotient. In particular these determinant statements also hold for nonintegral weights.

For each (3) put a norm $B$ on $U_s$ and $A$ on $W_s$ for which every $X_{i,b,s}$ is a contraction. Use the fixed standard norm on a scalar end of the chain. For labelled bases of subspaces and quotients use the corresponding coordinates. The contribution of (3) is
$$
      c(B,A)=
         \sum_j\delta a_j\,l(B|U_j^+)
                  -\sum_j\delta b_j'\,l(A\text{ on } W_j^+).         \tag{6}
$$
The second term uses quotient norms. Equivalently take successive graded log determinants on the two flags of §2, weighted by the individual $p$. Define $C_v(T)$ as the infimum of the **sum** of (6) over all transitions and classes. The norms in different problems are independent. In particular the norm coming to a gap and the one leaving it have no compatibility constraint here.

An allowed stronger norm condition at infinity takes the symbol $b$ as a triple $(j,\alpha,\beta)$ and requires contraction of each block operator
$$
             \left(X_{i,(j,\alpha,\beta),s}\right)_{\beta,\alpha}
                       : U_s^{\oplus m}\longrightarrow W_s^{\oplus n'}
$$
for the respective numbers $m,n'$ of columns and rows, with Hilbert sums. The individual condition corresponds to one by one blocks. Every operator contraction implies all its entry conditions. The same convention can be used on the original $T_{i,b}$. At a finite place these conditions are equivalent under maximum norms.

**Adelic inequality.** For any such choices,
$$
                       \sum_v n_v C_v(T)\ \ge\ 0 ,                 \tag{7}
$$
with finite values and only finitely many nonzero finite-place terms.

First take any feasible norms, standard in the displayed bases outside finitely many places. Such choices exist by scaling, since at each arrow there is at most one fixed end. For any one space in this system define the degree of a $K$-subspace $L$ by
$$
               \deg L=-\sum_v n_v\,l(L_v)
$$
using any rational basis over $K$ and the induced norms. This is independent of basis by the product formula. For each real $x$ take the largest subspace $P_x$ maximizing $\deg L-x\dim L$. Here are the needed elementary slope facts.

* A maximum exists. In a fixed dimension minus degree differs by a bounded amount from ordinary projective height in exterior coordinates, so Northcott finiteness applies over the fixed number field. Degree is supermodular by the contraction $L/(L\cap M)\to(L+M)/M$ and determinant additivity. Thus maximizers are closed under sum.
* Every everywhere contractive $K$-map takes $P_x$ into the corresponding $Q_x$ for the target. In fact for the subspace $L$ of $P_x$ mapping into $Q_x$, the quotient $P_x/L$ has degree at least $x$ times its dimension by maximality. It injects contractively into the target modulo $Q_x$, so its image has at least that degree. Enlarging $Q_x$ by the image cannot lower the objective, proving the assertion.
* The maximum as a function of $x$ is the upper envelope of finitely many affine functions, one per dimension. Its derivative away from breakpoints is $-\dim P_x$. At large positive $x$ the maximum is zero, and at large negative $x$ it equals the full degree minus $x$ times the dimension.

Apply these facts on $U_j^+$ and $W_j^+$ for (6), and write $P_{j,x},Q_{j,x}$ for the maximizers there. Every composite from an input subspace through an $X_{i,b,s}$ to an output quotient is contractive. Take $L=\sum_j P_{j,x}\subseteq U_s$ in (4). It follows that
$$
           \sum_j\delta a_j\,\dim P_{j,x}
             \le\sum_j\delta b_j'\,\dim Q_{j,x}.
$$
Integrate using the third fact and the equality of weighted dimensions. The weighted input degrees are at most the weighted output degrees. This is exactly nonnegativity of the adelic sum of (6).

Consequently all local infima are finite by varying one place while fixing feasible norms at the others. We detail finiteness of the support next.

## 4. Finiteness and an order inequality

For fixed flags, (4) and equality of the weighted dimensions involve only finitely many distinct integer dimension lists. The differences $\delta a_j,\delta b_j'$ thus lie in a rational polyhedral cone. Decompose them as a finite positive combination of rational lists in this cone. Zero differences are allowed. The slope proof works for each rational list separately.

At a finite place and for one rational list, the infimum of (6) may be taken on lattice norms. Indeed round all log norms by the same nondecreasing function
$$
      z\longmapsto g\lfloor z/g+\theta\rfloor,\qquad
                   0\le\theta<1,\quad g=-\log|\pi_v|_v ,
$$
for a uniformizer $\pi_v$. This respects translation by $g\mathbf Z$, fixes the scalar unit norm in log coordinates and preserves contraction. It rounds every split norm by rounding its basis weights, because it preserves finite maxima. In flag-adapted splitting bases it rounds the induced subspace and quotient weights as well. Averaging over $\theta$ preserves the objective. For lattice norms (6) lies in $(g/N)\mathbf Z$ for a fixed denominator $N$. The infimum is finite by §3, so is attained. Outside finitely many places standard norms are feasible and give zero. Each negative optimum costs at least $n_v g/N\ge\log 2/(N[K:\mathbf Q])$ after weighting. There can be only finitely many by the adelic inequality applied to arbitrary finite changes. This proves the support assertion for rational lists. For the original weights the infimum is at least the same positive combination of the rational infima, and is at most zero outside the standard exceptions. This proves finite support, and now taking near-minimizers at the finitely many relevant places proves (7).

We record a local inequality that will identify these determinants with prices. On a gap $i$ suppose $A_i,B_i$ are two norms on all of $V_i$. Write $\sigma_i$ for the decreasing log singular values of the identity from $A_i$ to $B_i$. At a finite place these are the differences in log weights in a common splitting basis, obtainable by largest weighted pivot elimination on the identity matrix. Let $b_{F,E}$ denote the list of successive log determinant contributions of $B_i$ by first taking $F_i$, then $E_i$ in each graded part. Define $a_{E,F}$ from $A_i$ in the other order. We identify both lists by the same coordinate labels. One can refine equal pairs in a fixed order. Only sums within equal pairs matter. Then
$$
             p_i\cdot(b_{F,E}-a_{E,F})
                          \le p_i^\downarrow\cdot\sigma_i .         \tag{8}
$$

To see this, order the basis first by increasing $r_i$, then decreasing $\ell_i$, and next consider the order first by decreasing $\ell_i$, then increasing $r_i$. They compute the two indicated lists by successive quotients. In going from the first order to the second by adjacent inversion swaps, each swapped-in coordinate has **larger** $\ell_i$ and **larger** $r_i$ than the one it passes. Thus it has larger $p_i$. For either norm its own log contribution increases weakly, since fewer coordinates have been divided out, and the sum of the two contributions is unchanged. Hence the weighted sum for $B_i$ can only increase if we use the second order for both.

In that common order use adapted orthogonal or split bases for the two norms, triangular with unit diagonal relative to the ordered coordinates. The identity map is triangular and the log absolute diagonal entries in unit coordinates are the differences of the two contribution lists. In the nonarchimedean case one can use formal score scalars as in 22p §2. For every subset of diagonal entries their product is a minor, so the sum of the $k$ largest log sizes is at most the sum of the $k$ largest log singular values. Rearrangement and summation by parts prove (8).

## 5. Identifying the first-order term

At each place use the minimal original chain. Put norms $A_i,B_i$ on each gap and require each $T_{i,b}$ to be a contraction from $B_i$ to $A_{i+1}$, or impose the operator version of §3. Use the fixed standard scalar ends. Set
$$
     \mathcal P_{v,\rho}
        =\inf\sum_i L_{\rho d_i}(\sigma_i),\qquad
     L_D(z)=D\log\sum_j\exp(z_j/D).
$$
At finite places this equals $\Pi_{v,\rho}$. Indeed simultaneous splitting on each gap gives log weights $-\ell_i',r_i'$ on the two norms, hence exactly the enlarged chain bounds of 22q (2) with these primed scores. Conversely those bounds give feasible norms. This uses the enlarged minimum only on the same minimal dimensions, including endpoint maps. One-gap equality is the Smith formula.

We prove at **every** place
$$
    \boxed{\quad \mathcal P_{v,\rho}-\rho H(T)\ge C_v(T),\qquad
       \lim_{\rho\to\infty}(\mathcal P_{v,\rho}-\rho H(T))=C_v(T).
                \quad}                                             \tag{9}
$$
In particular $\Delta_v=-C_v(T)$ at finite places.

For the lower bound pass the original contracted maps to (3) by subquotients. This remains contractive, including in the operator convention. Summing (6) on these induced norms gives exactly the sum of the left sides of (8) over gaps, since determinant norms add through the flags. At each gap the soft maximum dominates
$$
                 \rho d_i H_{\rm Sh}(p_i)+p_i^\downarrow\cdot\sigma_i .
$$
Apply (8) and (5). This proves the first inequality.

For the converse take any feasible norms in §3. On $V_i$ form $B_i^0$ by the orthogonal sum over $r_i$ of the input norms of (3), using the coordinate splitting. Form $A_i^0$ by the orthogonal sum over $\ell_i$ of the preceding output norms. Use maximum sums at finite places. Multiply the summands of $B_i^0$ by $\exp(\rho r_i)$ and those of $A_i^0$ by $\exp(-\rho\ell_i)$ to obtain new norms. In these norms the tight blocks of a transition remain contractions and pair different input blocks with different output blocks. Every other nonzero block has its operator norm decreased by an exponentially small factor by (2). Thus the maps are contractive for large $\rho$ at a finite place. At an infinite place their operator norms are at most $1+o(1)$, including for grouped symbols. Increasing the outgoing norms $B_i$ and decreasing the incoming norms $A_i$ by factors $1+o(1)$ and their reciprocals suffices, keeping the scalar ends unchanged. This costs $o(1)$ in the objective.

Here is the determinant calculation for a gap, omitting $i$. Represent the norms $B^0,A^0$ by invertible matrices $M,N$ respectively into standard normed coordinates. These are block diagonal by $r,\ell$ respectively, with score scalars allowed as above. The matrix computing the new singular values, before the negligible adjustments, is
$$
                     M\, [\rho u]\,N^{-1},
$$
where the bracket is diagonal of the indicated log sizes. This follows by commuting each scaling with its own block map. Thus the sorted log singular values equal $\rho u^\downarrow+O(1)$ entrywise by the fixed map and inverse bounds. For a strict break after the $k$th largest $u$, let $J$ be the set of those first $k$ indices. In the $k$th exterior power there is a unique largest diagonal term, separated exponentially from the rest. Hence the sum of the first $k$ log singular values is
$$
     \rho\sum_{j\in J} u(j)
        + l(B^0|J)-l(A^0\text{ on the quotient by }J^c)+o(1).
$$
Indeed the leading matrix is rank one, with column the exterior product of the selected columns of $M$ and row the exterior product of the corresponding rows of $N^{-1}$. The latter gives the dual quotient determinant. This argument includes the full determinant.

Within each $r$ the set $J$ includes the **highest** $\ell$ levels. Within each $\ell$ its complement includes the **lowest** $r$ levels. Thus the correction in this display is exactly the partial sum of $b_{F,E}-a_{E,F}$ from the chosen norms. All coordinates with equal $u$ have the same weight $p$. Taylor expansion of $L_{\rho d}$ around $\rho u^\downarrow$ on bounded perturbations therefore gives
$$
       L_{\rho d}(\sigma)=
             \rho L_d(u)+p\cdot(b_{F,E}-a_{E,F})+o(1).
$$
The second derivative is $O(1/\rho)$ for fixed $d$. Sum and take the infimum over the chosen norms. This proves (9). In particular $C_v$ does not depend on the choice of the optimal geometric chain. For the infinite-place assertion one uses uniqueness of a minimal chain up to basis change, immediate by identifying every gap with its space of suffix arrays as in 22q §1.

## 6. The real cut estimate and conclusion

For any feasible original chain of norms we have proved
$$
                        C_v(T)\le\sum_i p_i^\downarrow\cdot\sigma_i .
                                                                    \tag{10}
$$
At an infinite place use individual symbol maps. Fix a gap $k$. Give $V_k$ the quotient norm $A_k$ from the prefix map onto it, and the subspace norm $B_k$ from its suffix map, with standard Hilbert norms on all physical coordinates. Use the prefix quotient norm for **both** norms on every earlier gap and the suffix subspace norm for both on every later gap.

Each transition is contractive in the stated sense. On the prefix side append one fixed symbol to a minimal norm lift. On the suffix side project the array onto the given symbol. This includes the two transitions adjacent to $k$. All log stretches off $k$ vanish. At $k$ the cut matrix factors as a coisometry, the change from $A_k$ to $B_k$, and an isometry. Its nonzero log singular values are precisely $\sigma_k$. This proves the third bound of (1). The last follows by evaluating the variational lower bound on
$$
                       \log F_v(T)=\tfrac12\log\sum_j e^{2s_{k,v,j}}
$$
at $p_k^\downarrow$ and choosing a gap of maximal entropy.

The first two bounds of (1) follow from (9) and (7). For completeness, outside a finite set the geometric presentation itself has integral entries on all transitions. Use its bases and multiply its scores by $\rho_v$. This gives $\Pi_{v,\rho_v}\le\rho_v H(T)$ for all scales at once. Since $C_v=0$ outside another finite set, (9) gives equality there. This finishes the proof.

For a **single cut** of rank $m$ the finite determinant is $C_v=m^{-1}$ times the log maximum absolute $m$-minor. The real cut bound is $m^{-1}$ times the log product of the nonzero singular values. For a square invertible matrix the two sums in the first-order comparison therefore coincide by the product formula. Even for a long chain the finite first-order terms add exactly under independent tensor products on the same line, by (9) and the product law of 22q.

**Scope.** These are paper proofs. The determinant comparison is for arbitrary chains and uses the same original transition maps throughout. The geometric weight data come from one optimal chain at the stated gaps. The real optimization here is on the physical symbols of the given tensor, or on their chosen operator groupings. This proof asserts no analogous slope decomposition for arbitrary placements in the plane.
