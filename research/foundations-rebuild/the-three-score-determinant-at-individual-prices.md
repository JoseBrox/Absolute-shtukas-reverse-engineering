# The three-score determinant at individual prices

AP-007.23k · Persistent · Paper proof

## 1. Statement

Use [23j](the-individual-column-response-of-three-scores.md) with its three elementary scores $X=(X_1,X_2,X_3)$, arbitrary rational full-row-rank matrix $B$, splitting $B_g=P D_g M_g$, and six row sets and weights $(J,w_{gJ})$ for each $M_g$. Assume differentiability of the three-group line, pair and plane functions as in 23j. This holds at almost every triple of group shifts. The functions for the **individual** columns can have large subdifferentials at these scores.

Let $F_t(b)=J(B;tX+b)$ and $\phi_{p,t}(b)$ be the geometric and sampled prime volumes, with independent additional shifts $b_i$ on **all columns**. Use $G^\star(d)=\sup_b(d\cdot b-G(b))$. For any $d\in\partial F_1(0)$ put
$$
 \mathcal L_{p,t}(d)=\mathbf E\phi_{p,t}^\star(d)-F_t^\star(d),
 \qquad
 C_B(d)=\inf_{z_i>0}
   \left(\log\det(B\operatorname{diag}(z)B^t)-d\cdot\log z\right).
$$

**Theorem.** For every such $d$,
$$
 \boxed{\quad
       2\sum_p\log p\ \sup_{t>0}\mathcal L_{p,t}(d)
                  \ \le\ C_B(d).
 \quad}                                                               \tag{1}
$$
In particular this proves the sharp comparison of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md) without its additional term, for every individual price, amplitude and subgradient in this class. The ordinary loss $F_t(0)-\mathbf E\phi_{p,t}(0)$ is bounded by $\mathcal L_{p,t}(d)$ by testing zero. Integral matrices allow any subset of primes. Rational matrices require retaining denominator primes. Applied to integral surjective matrices, (1) also bounds every common finite list of whole-flag charges in [23e](the-prime-loss-of-a-whole-flag.md).

There is an exact prime formula in §2. Sections 3–4 give entropy savings in (1). The proof does not perturb the equal scores within a group into independent physical scores. Such perturbations would raise the number of score groups.

## 2. The prime formula

For each group take probability distributions $\pi_{gJ}$ on bases of $N_{gJ}=M_g[J,:]$ satisfying
$$
             d_g=\sum_J w_{gJ}\sum_I\pi_{gJ}(I)\,\mathbf 1_I         \tag{2}
$$
where $d_g$ is the **subvector** of individual multiplicities. Such distributions exist by [23j (2)](the-individual-column-response-of-three-scores.md#1-statement). The empty basis has determinant one. Put
$$
 c_{p,g}(d_g)=
   \min_{\pi\text{ satisfying }(2)}
      \sum_J w_{gJ}\sum_I\pi_{gJ}(I)\,v_p(\det N_{gJ}[:,I]).
$$
For each line, pair, plane or private piece $b$ of the split target let $\delta_{p,b}$ be the limit of its expected ordinary loss at $tX$ as $t\to\infty$, using the normalized columns of $D$. Then
$$
 \boxed{\quad
   \sup_{t>0}\mathcal L_{p,t}(d)
        =v_p(\det P)+\sum_b\delta_{p,b}+\sum_g c_{p,g}(d_g).
 \quad}                                                               \tag{3}
$$

To see this, $F_t^\star(d)=-t F_1(0)$ since positive dilation preserves the subdifferential. For each fixed $u$ on the individual columns the function
$$
                     t\longmapsto t F_1(0)-\phi_{p,t}(u)
$$
is nondecreasing. Indeed the negative is convex by geodesic convexity for matrix images and is bounded above by integral domination, the uniform shift bound and a fixed cost for denominator clearing. Likewise the ordinary sample losses on each piece increase, with finite limits almost surely by [11d (1)](two-sided-prime-volumes-and-the-ordered-estimate.md#1-the-estimate). One can use the common sample on countable shifts and scales and continuity, or compare on each finite family and then keep the integers jointly for the limit.

Thus the supremum in $t$, the supremum over $u$ in the conjugate and the increasing limit through integers can be taken in either order on a sample. For expectations use monotone convergence with a constant lower bound from domination after clearing denominators. Apply 23j (1) at fixed $u$ and use $F_1(0)=J(D;X)$. What remains besides the determinant and the ordinary losses of the pieces is the conjugate of
$$
                     \sum_{g,J}w_{gJ}\, h_{v_p}(N_{gJ};u_g).
$$
It is precisely $\sum_g c_{p,g}(d_g)$. Indeed the minimum defining each $c_{p,g}$ is convex and closed by compactness, extended by infinity outside its domain. Its conjugate separates over the simplices in (2), giving the displayed weighted maxima. This proves (3). The minimizing distributions can depend on the prime.

Let $r_T$ count the triple lines and $r_F$ the planes, and let $H$ be Shannon entropy with natural logarithms. By the [row and corank-one theorem](raising-the-endpoints-of-arbitrary-word-frames.md#1-statement) on these pieces, and zero pair and private loss,
$$
       2\sum_p\log p\sum_b\delta_{p,b}
                \le r_T H(\alpha)+r_F H(\mathbf 1-\gamma).           \tag{4}
$$
Indeed their geometric multiplicities are $\alpha,\gamma$ and all nonzero maximal minors are units. Pass to the increasing limit in the ordinary bound. Both $\alpha$ and $\mathbf 1-\gamma$ are probability vectors by the common shift rule and the rank-one increment bound.

## 3. Joining the real determinants

Take arbitrary positive definite matrices $G_g$ in the split source coordinates of $D_g$. Write $G_g[J]$ for a principal submatrix. We prove
$$
 \begin{split}
 \log\det\left(\sum_g D_g G_g D_g^t\right)
 \ \ge\ &\sum_{g,J}w_{gJ}\log\det G_g[J]\\
        &+r_T H(\alpha)+r_F H(\mathbf 1-\gamma)+H(\mathcal W),         \tag{5}
 \end{split}
$$
where $\mathcal W$ below is the distribution of which endpoint wins each nonempty pair space.

In each source order the coordinates as triple lines, **all pair spaces together**, planes, then private lines. Use reverse block elimination
$$
 G_g=U_g\,\operatorname{diag}(G_g^T,G_g^E,G_g^F,G_g^R)\,U_g^t
$$
with positive definite diagonal blocks and $U_g$ upper block unitriangular. Superscripts here label the four blocks. Each set $J$ in 23j contains all the blocks later than any of its selected coordinates. Thus its principal determinant equals the product of those of the selected diagonal parts. In the pair block either, both or neither of the incident pair spaces can be selected. In the target the columns $D_g U_g$ are upper triangular by the four types, with the original diagonal maps. Cauchy–Binet after factoring the diagonal metrics, keeping just the minors taking the correct number of columns in each type, bounds the determinant on the left of (5) below by the product of the four diagonal-type determinants.

For a triple line the three real inputs with diagonal prices $z_g$ give
$$
          \log\left(\sum_g z_g\right)
                     \ge H(\alpha)+\sum_g\alpha_g\log z_g .
$$
For a plane they give
$$
   \log(z_1z_2+z_1z_3+z_2z_3)
                    \ge H(\mathbf 1-\gamma)+\sum_g\gamma_g\log z_g .
$$
For multiple copies with arbitrary metrics in each group, use reverse triangular elimination in the same order of the copies and the same Cauchy–Binet argument. The sum of the log diagonal prices is the log determinant in that group. The corresponding terms on the right of (5) use precisely $\alpha_g$ and $\gamma_g$ on $T,F$, respectively, by summing the weights. Private lines give equality.

For the pair type write $G=G_g^E$ at group $g$, and $G[H],G[K]$ for its principal blocks on the pair spaces with $h,k$. Its contribution on the right is
$$
 \lambda_g\log\det G
    +(q_{gh}-\lambda_g)\log\det G[H]
    +(q_{gk}-\lambda_g)\log\det G[K].
$$
By the determinant inequality for principal blocks, **decreasing** $\lambda_g$ to $\alpha_g$ can only increase this expression. The required order $\lambda_g\ge\alpha_g$ follows from the actual band inclusions in [23j §3](the-individual-column-response-of-three-scores.md#3-the-proportions-at-one-group).

Use a random total order of $1,2,3$ with probability
$$
                  \Pr(i,j,k\text{ in that order})=q_{jk}-\alpha_j
$$
for distinct $i,j,k$, first winning. These are nonnegative by 23j. The two probabilities with $i$ first sum to $\alpha_i$, since $q_{jk}+q_{kj}=1$. They give the probability $q_{jk}$ of $j$ preceding $k$. Assign each nonempty pair space to the earlier endpoint. The distribution of the assignments is $\mathcal W$. It is a real determinant calculation only, and need not be the joint law of any three scores. The expected sum of the log principal determinants on the assigned spaces is exactly the sum just obtained with $\alpha_g$ in place of $\lambda_g$.

For a given order, take square roots of the three pair metrics and select in each group as many columns as the dimension it wins. Arrange the rows by winner and columns by group in that order. The selected matrix is block upper triangular, since an incident edge of a group is won either by that group or by an earlier one. Summing squared minors of this form gives exactly the product of the assigned principal determinants. Distinct assignments from total orders give disjoint collections of minors. In fact their vectors of dimensions won differ. To see uniqueness from this vector, the first vertex of one order wins all its incident spaces, so must also win them in any assignment with the same counts. Remove it and continue. The logarithm of the sum of the retained products is therefore at least the expected log product plus $H(\mathcal W)$ by the log-sum inequality. This proves (5), including missing pair spaces.

## 4. Product formula and savings

Now set $G_g=M_g\operatorname{diag}(z_g)M_g^t$ for the arbitrary individual prices in group $g$. Take **one** family of distributions satisfying (2) for use at all primes. Cauchy–Binet and the log-sum inequality give
$$
 \begin{split}
 \sum_{g,J}w_{gJ}\log\det G_g[J]
       \ \ge\ &d\cdot\log z+\sum_{g,J}w_{gJ}H(\pi_{gJ})\\
          &+2\sum_{g,J,I}w_{gJ}\pi_{gJ}(I)\log|\det N_{gJ}[:,I]|\\
       \ \ge\ &d\cdot\log z+\sum_{g,J}w_{gJ}H(\pi_{gJ})
                         +2\sum_p\log p\sum_g c_{p,g}(d_g).
 \end{split}
$$
The second step is the rational product formula followed by minimization at each prime. The output change $P$ contributes $2\log|\det P|=2\sum_p\log p\,v_p(\det P)$ to the logarithm of the real determinant. These rational determinant and content terms have finite prime support. Equations (3)–(5) give
$$
       2\sum_p\log p\ \sup_{t>0}\mathcal L_{p,t}(d)
          +H(\mathcal W)+\sum_{g,J} w_{gJ}H(\pi_{gJ})
                            \ \le\ C_B(d).                            \tag{6}
$$
This holds for **every** feasible family (2). In particular (1) follows. Nonnegativity at all primes of integrality follows from domination. The proof has allowed mixed integral coordinates throughout, including primes dividing a change of basis.

**Scope.** The three group scores can be noncollinear and share the original word, and the number of columns and rows is unrestricted. Independent prices and optimization over individual shifts occur in (1). The supporting vector $d$ must come from the three grouped scores with the stated differentiability. The theorem does not yet include every $d$ for these columns, nor arbitrary lists of four or more different scores.
