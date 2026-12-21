# A projected band for any number of scores

AP-007.24a · Persistent · Paper proof

## 1. One system for every competitor

Take a full-row-rank reference matrix $D=[D_g]_{g=1}^k$ over $\mathbf Q$, each $D_g$ having $s_g$ independent columns. A whole group carries one elementary signed score $X_g$ including its shift in the original [two-ended geometry](two-sided-prime-volumes-and-the-ordered-estimate.md). A new presentation is
$$
                  B_g=P D_g M_g
$$
with $P$ an invertible rational output change and each $M_g$ of full row rank $s_g$. Thus the column spans before the common output change are fixed. Within each group allow arbitrary additional individual shifts $b_g$. Let $\nu$ be the trivial valuation or $v_p$, and $V_\nu$ the corresponding total volume on a geometric or joint local sample. Write $J$ for geometric volume. Take the derivatives
$$
    d_g^0=\partial_{\beta_g} J(D;X+\beta)\big|_{\beta=0}
$$
where $\beta$ is a vector of **group** shifts. Assume this function is differentiable at zero, a full-measure condition on group shifts. This is the only differentiability assumption.

Here is a construction in $s_g$ rows with all other groups retained. Choose output coordinates in which $D_g$ is a coordinate inclusion. Write the other columns as $\binom{C}{R}$, projecting by $R$ off the $g$ coordinates. For $A=tX_g$ put
$$
 \begin{split}
 Y_t&=\{Cx:Rx=0,\ x_i\in tX_{h(i)},\ h(i)\ne g\},\\
 K_{t,L}&=(Y_t\vee A[-L]^{s_g})\wedge A[L]^{s_g},\\
 W_t(M,b)&=M\bigoplus_i A[b_i].
 \end{split}                                                          \tag{1}
$$
The first line denotes constraints, with the **same witnesses** in both maps. Add the floor before taking a volume, so that no value on a deficient target is required. Here and below a score used as a lattice denotes its one-row realization at the indicated place. Choose $L$ large enough to put $W_t(M,b)$ and $W_t(I,0)$ between the displayed floor and ceiling. Entries and a fixed nonsingular pivot suffice, independently of $t$.

Define the response
$$
     H_{\nu,g}(M,b)=
     \lim_{t\to\infty}
     \left[v(W_t(M,b)\vee K_{t,L})-
                   v(A^{s_g}\vee K_{t,L})\right].                    \tag{2}
$$
Here $v$ is total volume in the band coordinates. This expression uses a single ordered pair of maps $(R,C)$ for all competitors, even if their number is unbounded across tests.

**Theorem.** These limits exist, independently of the permissible width and coordinate complement. For arbitrary simultaneous changes in all groups,
$$
 \boxed{\quad
   \lim_{t\to\infty}\big[V_\nu(B;tX+b)-V_\nu(D;tX)\big]
       =-\nu(\det P)+\sum_g H_{\nu,g}(M_g,b_g).
 \quad}                                                               \tag{3}
$$
This holds geometrically, on the expected prime volumes, and almost surely along the integers for each fixed countable calculation on the joint samples. On samples one may take all $b$ simultaneously for the fixed matrices by continuity.

In particular the remaining competitors can always be condensed into (1) without a simultaneous scalar law. Only the **group modifications** have decoupled. Computing the terms by separating competitors inside $Y_t$ would generally give a different answer.

## 2. Stability with respect to the other groups

First hold every other group at its reference presentation. By the projection identity of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses), the projected volume cancels in a change on the $g$ coordinates. For the two vertical kernels use exactly $Y_t$ in (1). By modularity, since the two candidate inputs contain the floor and are below the ceiling, the difference of the two full volumes is the bracket in (2). In particular it is independent of the permissible width and the coordinate choice already at finite $t$.

For any fixed replacement in any groups, let $F_t$ denote the resulting volume without the output change. Then
$$
                       F_t-tJ(D;X)
$$
is nonincreasing with finite limit, almost surely on integer scales in the sampled case. Indeed common zero additional shifts leave the geometric volume $tJ(D;X)$ unchanged since the column spans are unchanged. Extra shifts have bounded cost. After clearing denominators the volume is bounded above by its geometric value. Convexity on the ray then gives monotonicity. The uniform mean bound of [11d (1)](two-sided-prime-volumes-and-the-ordered-estimate.md#1-the-estimate) and monotone convergence give finiteness also on samples. This proves existence in (2).

In any of these presentations the change of volume when **all** the other groups receive the same further shift $c$ tends to
$$
                              c\sum_{h\ne g}d_h^0 .                   \tag{4}
$$
In fact vary that common shift by $t x$ and divide the whole function by $t$. At every fixed $x$ it converges to the corresponding group-shifted geometric function, by the preceding estimates. Bounded additional column shifts disappear in the division. Take secants between zero and $c/t$ and bracket them by secants to fixed small distances on either side. Differentiability gives (4). It suffices to do this with a countable dense set of bracketing points.

To compare in arbitrary backgrounds use an intermediate floor on group $g$, presented by $D_g$ with shifts $-L$. For either candidate input its gain above that floor decreases as the other inputs are enlarged. This follows by modularity in the band, or by submodularity of successive additions. The actual other inputs in their reference coordinates are between the reference inputs shifted by $\pm c_0$ for some fixed $c_0$, since each other coefficient matrix is surjective with bounded additional shifts. By (4) applied to the candidate and the floor, both extreme gains have the same limit as the unshifted reference gain. Squeeze and subtract the two gains. This proves that a single group change contributes (2) also with the other groups modified. Change all groups successively and apply the determinant rule to $P$. This proves (3). All assertions in additional shifts pass from a countable dense set by the uniform Lipschitz bound.

## 3. Individual multiplicities and prime charges

The functions $b\mapsto H_{\nu,g}(M,b)$ are finite convex. At the trivial valuation the response is positively homogeneous, being the directional derivative at the grouped scores. Let $Q_g(M)$ be the compact convex set whose support function is $H_{0,g}(M,\cdot)$. In fact this is a polymatroid base. Put $\rho(I)=H_{0,g}(M,\mathbf 1_I)$. The response is submodular in the coordinatewise order on $b$, since an image at the maximum is the join and the image at the minimum lies in the meet. It is also increasing, sublinear, and translation by $c\mathbf 1$ adds $c d_g^0$. The last assertion follows by group differentiability. Thus
$$
 H(b)+H(c\mathbf 1)
      =H(b\wedge c\mathbf 1)+H(b\vee c\mathbf 1).
$$
One inequality is submodularity, the other subadditivity and translation. Splitting at consecutive levels proves the sorted-coordinate interpolation formula. Equivalently
$$
 Q_g(M)=\{u\ge0:\ u(I)\le\rho(I)\text{ for all }I,\quad
                                 \textstyle\sum_i u_i=d_g^0\}.
$$
Indeed testing the indicators and constant vectors is necessary, and the interpolation formula gives sufficiency. Each $\rho(I)$ is at most the ordinary rank of the columns in $I$ by the whole matrix basis polytope. By (3)
$$
            \partial_b J(B;X+b)\big|_{b=0}
                           =\prod_g Q_g(M_g).                         \tag{5}
$$
For an individual supporting vector $d=(d_{gi})$ in (5), write $\phi_{p,t}$ and $J_t$ for the functions on individual additional shifts at $tX$, and $\Delta_p(D;X)$ for the limiting ordinary loss on the reference. Then
$$
 \boxed{\quad
   \sup_{t>0}(\mathbf E\phi_{p,t}^\star(d)-J_t^\star(d))
       =\Delta_p(D;X)+v_p(\det P)
                              +\sum_g\mathbf E H_{p,g}^\star(M_g,d_g).
 \quad}                                                               \tag{6}
$$
The stars take convex conjugates only in the additional shifts. For (6) use $J_t^\star(d)=-tJ(D;X)$, and move the increasing limit of $tJ(D;X)-\phi_{p,t}(b)$ through the supremum over $b$. This is an interchange of suprema, followed by monotone convergence with a fixed lower bound. Now use (3). At a sample the term on the reference is the limiting ordinary sample loss. Each response conjugate is bounded below by the value at zero additional shifts with sign reversed. These bounds are integrable by §2. The left side is finite by [23e §5](the-prime-loss-of-a-whole-flag.md#5-conjugates-and-ties) at differentiable shifts and its argument on subgradients, using the bounded-error estimate of 11d, or by the uniform conjugate estimate of [22i](a-bound-independent-of-the-number-of-columns.md#1-statement).

## 4. A finite identity on the four-score control

Apply the same elimination to [Euler's four-score control](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81fff512ff49b7cacd3bdc00e71d755adfd134aa/research/foundations-rebuild/a-four-score-obstruction-to-pairwise-kernel-payment.md), with columns $e_1,e_2,e_1+e_2,e_1+8e_2$ and the specified cuts $U,B_t,V,W$ at a level $t\ge-1$. Use either the rational geometry or a fixed depth $n$ at any prime, in the latter case denoting the primitive reductions of the cuts by the same symbols. In both cases $U\cap V=0$ in length, by the pair chart. Write $w$ for rank or finite length, $D=U+V$, and $\pi$ for projection modulo $W$.

In the first row the image is $D+W$. Its exact vertical kernel in the second row is $B_t+K$ with
$$
     K=\{8u+7v:\ u\in U,\ v\in V,\ u+v\in W\}.
$$
The equations in this formula are solved **in the chosen finite sort** for the depth calculation. In particular a generic kernel has not first been lifted. Direct subtraction of $7(u+v)$ gives
$$
        \pi K=\pi U\cap\pi V,\qquad
        K\cap W=8(U\cap W)+7(V\cap W)=:K_0.                         \tag{7}
$$
For the first equality, two representatives agreeing up to sign modulo $W$ give exactly the required witnesses. Neither assertion divides by $2$ or $7$. Put
$$
             \Theta_n=w(\pi U\cap\pi V)
$$
at depth $n$, with $\Theta$ the corresponding rational rank. Then
$$
 \begin{split}
 \Theta_n&=n\Theta+
   \big(n\,r(U+V+W)-w(U+V+W)\big),\\
 w(B_t+K)-w(B_t+K_0)&\ge \Theta_n-w(\pi B_t).
 \end{split}                                                          \tag{8}
$$
In the first line the $r$ on the right refers to the original rational cuts. Indeed by modularity $\Theta_n=w(U+W)+w(V+W)-w(W)-w(U+V+W)$. The pair joins are primitive. For the second line project modulo $W$, using $K_0\subset W$. Since $w(\pi B_t)=n\,r(\pi B_t)$ by the pair calculation, the positive rational lower bounds in Euler's control survive at every depth multiplied by $n$, with a possible **additional** positive term as displayed.

More precisely let $L$ be the entire two-row image. The charge of the first row in (8) cancels from the total length. One has
$$
 \begin{split}
 w(L)
  ={}&w(U+W)+w(V+W)-w(W)+w(K_0)\\
    &+w\big(\pi B_t/(\pi B_t\cap\pi U\cap\pi V)\big)\\
    &+w\big(((B_t+K)\cap W)/K_0\big).
 \end{split}                                                          \tag{9}
$$
Indeed $w(D+W)+w(K)=w(D+W)+\Theta_n+w(K_0)$, and the last two lines split the gain of adding $B_t$ to $K$ by projection modulo $W$. As $U,V$ are disjoint, $w(K_0)$ itself is
$$
             (n-v_p(8))_+\,r(U\cap W)+(n-v_p(7))_+\,r(V\cap W)
$$
by the primitive pair intersections. Thus the two coefficient costs remain distinct. The last line of (9) still uses common witnesses with the direct input, and is not determined here by pair ranks. These identities are for the physical cuts, including both levels of the control. No small finite word approximation is used.

The identity (6) isolates the group responses, while [24b](one-cut-formula-for-the-full-mixed-determinant.md) gives a uniform single-image test also for the reference loss. Neither identity proves the real upper estimate in that test.
