# Selection by the second-order determinant

**AP-007.22u.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4c96cff760e4ce1a30a40d4b99f5690b40d67d5/research/foundations-rebuild/selection-by-the-second-order-determinant.md)); independently reviewed and clarified by Euler’s team. At every finite place the line system selects a **unique** normalized realization of its first-order determinant by minimizing a weighted variance. This is the second-order coefficient of the price. After removing the geometric growth the actual intermediate norms converge to this realization. At infinity the same assertions hold if the first-order problem is attained.

We also prove a stronger conclusion at finite places. For all sufficiently large separations the actual norms split exactly along the respective geometric flags in any **fixed** geometric splitting. The remaining norms on the graded pieces can still depend on the separation.

## 1. The variance test

Take a tensor over a number field with ordered positions as in [22r](an-adelic-determinant-on-the-line.md). Use the minimal chain on its actual spaces $V_i$ and gaps $d_i>0$ with $w=\sum_i d_i$. At infinity one may use any grouping of symbols into operators from [22s](the-real-product-and-the-canonical-hilbert-norms.md). Use $P_\rho$ for the price at the chosen place $v$ with gaps $\rho d_i$, $H$ for the geometric value at gaps $d_i$, and $C_v$ for the first-order term, with the sign convention
$$
                        P_\rho=\rho H+C_v+o(1).
$$
All norms below are split at finite places and Hilbert at infinity.

Let $E_i,F_i$ denote the two canonical increasing geometric filtrations of [22t](canonical-and-stable-norms-on-every-cut.md), with levels $a=-\ell_i$ and $b=r_i$ respectively. On the common graded space
$$
 V_{i,a,b}=\frac{E_{i,\le a}\cap F_{i,\le b}}
  {(E_{i,<a}\cap F_{i,\le b})+(E_{i,\le a}\cap F_{i,<b})}
$$
use $u=b-a$ and probability **per dimension** $p_i=\exp(u/d_i)/D$, with $D=\exp(H/w)$. The filtrations can be applied in either order to give this space. On the scalar ends take level zero.

A graded system $Z$ consists of norms $\mathsf A_{i,a}$ on the $E_i$ graded pieces and $\mathsf B_{i,b}$ on the $F_i$ graded pieces. Require the maps at each site from grade $b$ on the outgoing side to grade $a=b$ on the next incoming side to be contractions, with the given symbol convention and standard scalar ends. These are precisely the tight transitions of 22r (3). On $V_{i,a,b}$ compare the norms induced **after the second filtration**, from $\mathsf A$ to $\mathsf B$. Concatenate the log singular values on all these spaces at gap $i$ to a list $\xi_i$. Put
$$
       m_i=p_i\cdot\xi_i,\qquad M(Z)=\sum_i m_i,\qquad
       V(Z)=\sum_i\frac{\operatorname{Var}_{p_i}(\xi_i)}{2d_i}.
                                                                    \tag{1}
$$
By determinant additivity $M$ is exactly the sum in 22r (6), so $C_v=\inf_Z M(Z)$. Normalize by making $m_i/d_i$ constant, using equal rescalings at the two ends of each interior transition. This changes neither $M$ nor $V$.

**Theorem.** Suppose $C_v$ is attained. This holds at every finite place by 22t §5. Then
$$
 \boxed{\quad
     \lim_{\rho\to\infty}\rho(P_\rho-\rho H-C_v)
                    =\min_{M(Z)=C_v} V(Z).
       \quad}                                                       \tag{2}
$$
There is exactly one normalized minimizing $Z_*$ in (2). Write $A_{i,\rho},B_{i,\rho}$ for the normalized actual minimizers of 22s and 22t. In any fixed common geometric splitting, they are at log distance $o(1)$ from
$$
       \bigoplus_a e^{\rho a}\mathsf A_{*,i,a},
               \qquad
       \bigoplus_b e^{\rho b}\mathsf B_{*,i,b} .                    \tag{3}
$$
Here the sums are orthogonal or maximum sums and the factors multiply norms. The distance is the supremum of the absolute difference of log norms on nonzero vectors. Both the selected metrics and the value in (2) respect products, as specified in §6.

## 2. Stability also holds at infinity

We use the following estimate for normalized feasible chains of cost at most $P_\rho+\epsilon$, with $\rho\ge1$ and $0\le\epsilon\le\rho$. The distances of their gap norms to the corresponding optimum are bounded by
$$
                       C(\sqrt{\rho\epsilon}+\epsilon).              \tag{4}
$$
This is [22t (1)](canonical-and-stable-norms-on-every-cut.md#1-normalization-and-stability) at a finite place. Here is a proof in the Hilbert case. Denote the bound without its constant by $\delta$.

Join the optimum to the competing chain by the Gram matrix paths of 22s §2. All log singular values on all gaps stay in $[-C_0\rho,C_0\rho]$ by the prefix and suffix bounds in 22s §2 with the normalized cost bound, as in 22t §2. The top partial sums of log singular values are convex along the paths. Thus on each gap the endpoint lists differ in maximum norm by $O(\delta)$, by the midpoint argument of 22t §2 through (3). We give the additional argument needed to control the norms themselves.

On one gap write the paths of the input and output Gram matrices in initial orthonormal coordinates as $\exp(2tK),\exp(2tL)$ respectively. The log singular values $s(t)$ are those of
$$
                        \exp(tL)\,S\,\exp(-tK),
$$
where $S$ denotes the identity map in the initial coordinates. For the Hilbert–Schmidt norm one has
$$
 \frac{d^2}{dt^2}\tfrac12\sum_j s_j(t)^2
                  \ \ge\ (\|L\|_{\rm HS}-\|K\|_{\rm HS})^2 .        \tag{5}
$$
For clarity, let $Y$ be the displayed matrix at $t$. The first derivative is
$$
   \tfrac12\operatorname{tr}\big(L\log(YY^*)-K\log(Y^*Y)\big).
$$
Differentiate using $Y'=LY-YK$, in singular bases at this $t$. The divided difference of $\log$ on $e^{2s_j},e^{2s_k}$ gives the following sum over ordered pairs $j,k$, with $z=s_j-s_k$,
$$
  \sum_{j,k}\left[
     z\coth z\, (|L_{jk}|^2+|K_{jk}|^2)
       -2\frac{z}{\sinh z}\operatorname{Re}(\overline{L_{jk}}K_{jk})
             \right].
$$
The two coefficients take value one at zero. Since $z\coth z\ge1$ and $0<z/\sinh z\le1$, Cauchy–Schwarz proves (5). Subtracting the scalar means of $L,K$ gives the same assertion with $s$ centered by its mean.

On the displayed box of lists the gap function $L_{\rho d}(s)=\rho d\log\sum_j\exp(s_j/(\rho d))$ remains convex and symmetric after subtracting
$$
                       \frac{c}{2\rho}\|s^\circ\|^2
$$
for a small fixed $c>0$, by the Hessian estimate in 22t §2. Here the circle means centering. Its modified gradient has decreasing entries on decreasing lists, and the total log singular sum is affine along the path. Thus the modified function is convex along the path too, by the top partial sum inequalities. The midpoint deficit of the original gap function is at most $\epsilon$. Apply centered (5) to get
$$
           \big|\|L^\circ\|_{\rm HS}-\|K^\circ\|_{\rm HS}\big|
                                   \le C_1\sqrt{\rho\epsilon}.
$$
The difference of the scalar means of $L,K$ is $O(\delta)$ by the endpoint list estimate and the determinant. Consequently
$$
                      \|L\|_{\rm HS}\le\|K\|_{\rm HS}+O(\delta).      \tag{6}
$$

To propagate across a transition use the contacts of [22s (3)](the-real-product-and-the-canonical-hilbert-norms.md#3-contacts-of-the-operators). Write $U$ for the log Gram change on its input and $W$ on its output, in the respective optimum coordinates. Use $Q,Q'$ for the corresponding trace-one matrices in that formula. They have eigenvalues bounded below uniformly by the log singular bounds. Pairing the final feasible inequalities with the initial contacts gives
$$
                 \operatorname{tr} Q'e^W\le\operatorname{tr} Qe^U .
$$
Also $0\le\operatorname{tr} Q U-\operatorname{tr} Q' W\le 2\epsilon$ by the derivative argument of 22s §3. Indeed the quantities are individually nonnegative and their sum is twice the initial directional derivative, at most $2\epsilon$ by convexity. Hence
$$
       \operatorname{tr} Q'(e^W-I-W)
            \le \operatorname{tr} Q(e^U-I-U)+2\epsilon .
$$
If $\|U\|_{\rm HS}=O(\delta)$ and $\delta\le1$, this gives $\|W\|_{\rm HS}=O(\delta)$, since $e^x-1-x$ tends to infinity at either end and is comparable to $x^2$ on bounded intervals. For $\delta\ge1$ the first trace inequality bounds the largest eigenvalue of $W$ above by $O(1+\|U\|_{\rm HS})$. The weighted trace lower bound then bounds its smallest eigenvalue below by $-O(1+\|U\|_{\rm HS}+\epsilon)$. This gives the same conclusion. Starting at the scalar input and alternating with (6) proves (4).

## 3. Lifting a graded system

Define the size $R(Z)$ to be the maximum log distance of all its norms from the respective coordinate norms in fixed geometric bases. Lift $Z$ as in (3), with $Z$ in place of $Z_*$. We record the precise comparison for $R(Z)=o(\rho)$, allowing $Z$ to vary. All exponentially small errors below are zero at a finite place for sufficiently large $\rho$.

The lifted maps are contractive up to an exponentially small error. Indeed each nontight block is suppressed by $\exp(-c\rho+O(R(Z)))$ for a fixed positive gap $c$, and the tight ones act between corresponding orthogonal blocks. As in 22r §5 one can ensure feasibility with exponentially small changes of the free log norms. For a gap the sorted log stretches, up to exponentially small error, are the sorted list
$$
                          \rho u+\xi_i.                             \tag{7}
$$
This assertion includes the individual values within a repeated level $u$.

Here are details. In fixed bases write the map as $M[\rho u]N^{-1}$ as in 22r §5, using norm matrices block diagonal by $b$ for $M$ and by $a$ for $N$. Brackets denote diagonal log sizes. At finite places one may use formal score scalars, chosen multiplicatively on the finitely generated group of log sizes in the fixed comparison. In particular equal $u$ levels use the same scalar before the leading exterior block is extracted. All fixed-coordinate maps $M,N$ and their inverses have log norms $O(R(Z))$. In the $k$th exterior power take the level $u_0$ where the list of the largest $k$ scores stops. Write $J$ for the indices strictly above it, $L$ for the whole equal level, and $l=k-|J|$. The maximal diagonal part in this exterior power uses all indices of $J$ and any $l$ indices of $L$. Other diagonal terms are smaller by an exponential factor, still so after the two changes of norms. For example, the norm of the leading operator is bounded below by the largest diagonal size times $\exp(-O(R(Z)))$ using the two inverse bounds.

After removing the common leading scalar the operator on that part is the identity from a quotient determinant space with its $N$ norm to a subspace determinant space with its $M$ norm. More explicitly its intermediate coordinates are
$$
        \det J\otimes\bigwedge^l L ,
$$
using coordinate spaces for the sets. On the output side the norm here is the determinant norm on $J$ times the exterior norm on $(J+L)/J$ for $M$. On the input side it is the quotient norm obtained by projecting onto these exterior coordinates. This is the determinant norm on $J$ modulo all the other coordinates, times the exterior norm on $L$ modulo the levels strictly below $u_0$, for $N$. To verify the latter assertion, use the dual exterior coordinates. Their norm is the restriction on the span of the wedges containing all the $J$ covectors and $l$ of the $L$ covectors. Split off the $J$ covectors orthogonally and dualize. Equivalently, on either side take an adapted orthogonal basis in the indicated flag and wedge it.

For $M$ the high-first filtration by $u$ within each $b$ includes low $a$ first. For $N$ the low-first filtration within each $a$ includes low $b$ first. Thus the determinant ratio for $J$ is the product of all singular values on the higher double graded spaces, and on $L$ we take the $l$ largest singular values of the orthogonal sum of the double graded maps. This gives exactly the partial sum specified by (7). The estimate on the omitted terms proves (7) for all $k$ by subtraction.

In particular for a fixed feasible $Z$ the cost of the lift is
$$
                  \rho H+ M(Z)+V(Z)/\rho+O_Z(\rho^{-2}),            \tag{8}
$$
by Taylor expansion of the soft maxima. Indeed each gap subtracts its geometric term to leave
$$
            \rho d_i\log\sum_z p_i(z)e^{\xi_i(z)/(\rho d_i)}
$$
up to the exponentially small errors. If $Z$ is normalized by §1, the lift needs only $O_Z(1/\rho)$ scalar changes for exact normalization.

## 4. Extracting a graded system

From a feasible chain at separation $\rho$ take
$$
     \mathsf A_{i,a}=e^{-\rho a}\operatorname{gr}^E_a A_i,
            \qquad
     \mathsf B_{i,b}=e^{-\rho b}\operatorname{gr}^F_b B_i .           \tag{9}
$$
This gives a feasible $Z$ as in 22r §5. Assume $R(Z)=o(\rho)$. On every gap the actual descending list of log stretches majorizes the sorted list (7), with equality of the total sums.

To prove this, choose coordinates on the double graded pieces simultaneously splitting the two induced norms there. At infinity use simultaneous orthogonal bases. Order the coordinates within each equal pair to realize the desired order of their log ratios. Lift these bases in a common splitting of the two flags. In these coordinates use the exchange argument of [22r (8)](an-adelic-determinant-on-the-line.md#4-finiteness-and-an-order-inequality), now with weights $1$ on the $k$ largest members of (7) and $0$ elsewhere. To check the sign, the pairs whose order changes between the two lexicographic filtrations have strictly different $u$. In going from $F,E$ order to $E,F$ order a coordinate moves earlier past one with strictly smaller $u$. The $o(\rho)$ bounds on $\xi$ preserve this comparison in (7). Thus the weighted determinant inequality has the same direction. Once in common order the triangular minor bound gives the sum of the $k$ largest actual log stretches. Before the exchange the chosen diagonal ratios are precisely (7), by the successive quotient construction. This proves the claim, including ties, since the total sums are determinant ratios.

Consequently the cost of the original chain is at least
$$
                \rho H+\sum_i \rho d_i
                         \log\sum_z p_i(z)e^{\xi_i(z)/(\rho d_i)}.   \tag{10}
$$
For the actual optimizer at a finite place, when (9) stays bounded, its lift in §3 is therefore also optimal for all large $\rho$. Each lifted gap cost is at most the corresponding old one, so equality holds on every gap and normalization is unchanged. By 22t the two systems coincide. This proves exact splitting as soon as boundedness is known.

## 5. Selection

Suppose now that some graded system realizes $C_v$. Normalize it and use (8). Since $P_\rho\ge\rho H+C_v$ by 22r (9), this gives a competitor within $O(1/\rho)$ of optimal. Stability (4) shows that the normalized optimizer stays at **bounded** log distance from this lift. Thus the extracted systems $Z_\rho$ of (9) stay bounded. Over a finite extension of $\mathbf Q_p$ the bounded split norms form a relatively compact family. For instance represent them by bases adapted to their unit balls, scaling the basis vectors so their log weights belong to a fixed interval of one valuation step. The basis matrices and inverses are bounded, so subsequences of the matrices and weights converge, giving convergence of norms in log distance. In the Hilbert case this compactness is immediate.

Using (10) and the uniform expansion for bounded lists we have
$$
   \rho(P_\rho-\rho H-C_v)
            \ge \rho(M(Z_\rho)-C_v)+V(Z_\rho)+O(1/\rho).             \tag{11}
$$
By (8) the limit superior is at most $V(Z)$ for **every** $Z$ with $M(Z)=C_v$. Thus $M(Z_\rho)\to C_v$, and any cluster point realizes $C_v$ and the minimum variance by (11). The induced norms on all fixed subquotients and their log singular values are continuous in log distance. This proves (2). The cluster points are normalized as well. On each gap the nonnegative difference in the majorization bound tends to zero, since the sum of the differences does. Its first-order contribution therefore satisfies $m_i(Z_\rho)\to d_i C_v/w$ by normalization of the actual optimizer.

For any normalized minimizer of (2) its feasible lift, after normalization, is within $o(1/\rho)$ of optimal by (8) and (2). Apply (4) to get distance $o(1)$ from the actual optimizer. This proves (3). Taking (9) proves that the minimizer is unique and the whole family of extracted systems converges to it. The finite-place assertion of §4 now applies.

## 6. Products and arithmetic meaning

At a fixed place suppose both factors satisfy the attainment hypothesis. For the product the two geometric filtrations use sums of their respective levels and tensor products of the filtration steps. This follows from the norm product in 22t. On an individual associated grade for a summed level there is a canonical direct sum over pairs of levels giving that sum. For the actual norm at each separation the induced norm on this sum is the orthogonal or maximum sum of the tensor products. Indeed take in each factor a basis orthogonal for the actual norm and adapted to the corresponding geometric filtration, and tensor the bases. The actual norm products are given by 22s and 22t. The scalar corrections in (9) multiply.

It follows that the extracted product systems converge to this same product of the selected norms. Their $M$ value in the limit equals $C_v(T)+C_v(T')=C_v(T\otimes T')$, either by the weights or by the comparison in §5 applied to the bounded product lifts. Thus the product also satisfies attainment and this limit is its selected system. The minimum variance adds by (2). Scalar extension at finite places and real to complex extension preserve the selection by (9) and the corresponding facts at finite separation.

Over a number field all but finitely many of the finite-place selected norms are the standard ones in fixed rational graded bases by 22t §5. Thus when attainment holds at infinity we obtain actual adelic normed spaces on the graded pieces. On the double graded spaces the weighted log determinant of the comparison from the first norms to the second gives the height (4) of [22s](the-real-product-and-the-canonical-hilbert-norms.md#6-the-adelic-height-and-an-ordinary-determinant), by (1). The degree convention reverses the sign.

**Scope.** These are paper proofs. The finite-place results here are for number fields and their local completions. No assumption of the existence of limiting metrics at infinity enters the finite-place proof. At infinity the theorem requires attainment of the graded determinant. The real determinant value and its product law in 22s hold regardless of attainment.
