# Prime modifications of the weighted determinant line

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/97face8d8b2da3e0e289dd6554d962e6fb58ea81/research/foundations-rebuild/prime-modifications-of-the-weighted-determinant-line.md).*

**AP-007.13b.** The [primitive determinant line](the-determinant-line-at-fixed-column-multiplicities.md) is defined before any measured labels are put on the inputs. We prove that the labelled starting volumes modify this line by **nonnegative local amounts**, with total cost at most its height. At fixed column multiplicities one may optimize the input shifts separately for **every local realization**, then average. The estimate holds simultaneously at all multiplicities in the basis polytope, including every tied subgradient and every boundary face.

This gives a stronger form of the [adelic determinant estimate](prime-volumes-on-the-full-word-space.md#1-scalar-comparison). The strength is the order of the operations. In general an expectation of separate suprema can exceed a supremum after averaging. We also obtain an exact inverse formula recovering the local volumes from these modifications, conditional on the geometric volume. The construction of the geometric and prime realizations is still used. The result does not assert uniqueness of those realizations.

## 1. Statement

Use the positive physical readings on the full word space of [AP-007.3b](gaussian-physical-registers.md#3-physical-readings) and [4b](prime-volumes-on-the-full-word-space.md), with one common choice of word limit. Take the laws and slice comparison of [AP-007.8d](construction-of-the-joint-prime-prices.md) and [8e](signed-contractions-and-the-starting-volumes.md) over a number field $K$. Write $d=[K:\mathbf Q]$. At a finite place $v$ over $p$ use
$$
     n_v=[K_v:\mathbf Q_p]/d,\qquad
     \nu_v=v_{\mathfrak p}/e_v,\qquad
     l_v=n_v\log p,\qquad l_v\nu_v=(\log N\mathfrak p)\,v_{\mathfrak p}/d
$$
with ramification index $e_v$. Thus $\nu_v(p)=1$. This convention lets us keep the scale $1/\log p$ on extension. For embeddings $\sigma:K\to\mathbf C$ use weight $1/d$, counting conjugates.

For a full row rank $m$ by $n$ matrix $B$ and labels $X=(X_i)$ write $J(\beta)$ for the geometric volume at shifts $\beta\in\mathbf R^n$. At $v$ let $\phi(\beta)$ denote a random **limiting** volume in the joint realization of §2. Its mean is the local volume $f_v(\beta)$. For any such function $F$ set
$$
                  F^\star(a)=\sup_{\gamma\in\mathbf R^n}
                                   (a\cdot\gamma-F(\gamma)).
$$
The star in this note is the convex conjugate in shifts. It will be distinguished from the finite Gauss construction.

Use the basis polytope $P_B$, local content and height of [AP-007.13a (1)–(2)](the-determinant-line-at-fixed-column-multiplicities.md#1-data). Put $c_v=c_{\mathfrak p}/e_v$. For $a\in P_B$ define
$$
 \begin{split}
       D_v(\phi;B,X,a)&=\phi^\star(a)-J^\star(a),\\
       E_v(\phi;B,X,a)&=D_v(\phi;B,X,a)-c_v(B,a).
 \end{split}                                                         \tag{1}
$$

**Theorem.** These functions of $a$ are finite and continuous on the entire polytope. On each support of local realizations the following hold.
$$
  \boxed{\quad E_v(\phi;B,X,a)\ge0,\qquad
          \sum_{v\text{ finite}} l_v\,\mathbf E_v E_v(\phi;B,X,a)
                                                       \le h(B,a).\quad} \tag{2}
$$
In the second comparison take one system of the laws at all places. The first is pointwise. The modification $E_v$ is unchanged by invertible row operations over $K$ and by any nonzero column scalings over $K$, with the labels held fixed. No integrality assumption on $B$ is needed for (2).

For rational $a$ the right side is the negative degree per copy in AP-007.13a. With the convention there, decreasing the normalized log norms at the finite places by the amounts $\log p\,\mathbf E_v E_v$ raises the degree toward zero without exceeding it. More explicitly use the factors $\exp(-N\log p\,\mathbf E_v E_v)$ at a permitted order $N$. The factors are real and summable in normalized log, so this is a limit of finite changes of norm. We do not claim these real changes are themselves finite-index lattice inclusions. The content subtracted in (1), by contrast, comes from actual primitive integral lattices.

**Recovery.** For every realization,
$$
  \phi(\beta)=\max_{a\in P_B}
           \{a\cdot\beta-J^\star(a)-c_v(B,a)-E_v(\phi;B,X,a)\}.       \tag{3}
$$
For the averaged volume define $E_v^{\rm av}$ by replacing $\phi$ with $f_v$ in (1). Then
$$
            0\le E_v^{\rm av}\le\mathbf E_v E_v ,
$$
and (3) recovers $f_v$ using $E_v^{\rm av}$. Thus the averaged functions also give a system of nonnegative modifications satisfying (2).

## 2. Retaining local samples

Here are the exact limiting conventions and the extension of the matrix argument to $K$. At word length $r$, word dimension $D$, and hub height $h_0$, use the array and the normalization of AP-007.4b (1). For a tensor price $\Pi$ write
$$
      V_\Pi(B;\beta)=m\big(\operatorname{Gauss}_\Pi(T_r)
                                                     -h_0\log(mD)\big).
$$
Use $H$ and $P_{v,1/\log p}$ on the same arrays. The latter has scalar value $-\nu_v$ and is sampled with the same law at all word inputs in a test. Retain all integer heights jointly, and both hub orientations if desired, as in [AP-007.5c §2](primitive-products-at-every-depth.md#2-at-a-single-local-functional).

More precisely take weak limits on every finite list along the same word ultrafilter. Each coordinate stays in a compact interval for the fixed place and fixed test by the identity and pivot bounds of [AP-007.4b §2](prime-volumes-on-the-full-word-space.md#2-limits-and-matrix-operations). The finite distributions are consistent, so give one measure on the product of those intervals. Equivalently extend the positive functional on continuous cylinder functions by uniform approximation. All limiting equalities and weak inequalities on finitely many coordinates hold on its support when the errors tend to zero uniformly in the sample. At every such point take the ordinary limit of each coordinate as $h_0\to\infty$ by hub monotonicity. This defines the random functions $\phi$. They are bounded uniformly on each test, so their means are exactly the iterated limits of the means. This avoids an exchange of an ultralimit with a sample integral. Inequalities on these functions that are closed conditions on finitely many limit coordinates also hold throughout the support of their limiting joint law.

For reference, the matrix facts needed below are
$$
 \begin{split}
   J_{AB}(\beta)&=J_B(\beta),&
   \phi_{AB}(\beta)&=\phi_B(\beta)-\nu_v(\det A),\\
   J_{B\operatorname{diag}(s)}(\beta)&=J_B(\beta),&
   \phi_{B\operatorname{diag}(s)}(\beta)&=\phi_B(\beta-\nu_v(s)).
 \end{split}                                                         \tag{4}
$$
The row matrix is invertible over $K$. The second identity in each row concerns the same sample on both matrices. The functions are convex, monotone and $m$-Lipschitz in the maximum norm, by the finite Gauss formula as a supremum of affine functions with nonnegative slopes adding to $m$. On an identity the answer is the sum of shifts. For integral $B$ we have $\phi_B\le J_B$.

Indeed the finite estimates of AP-007.4b §§2–3 use invertible geometric row operations and local operations integral at the chosen place, together with the scalar valuation. At $v$ one diagonalizes a row map over the discrete valuation ring inside $K$ by taking a minimum-valuation pivot, clearing its row and column and iterating, after clearing denominators if needed. The two invertible operations have cost zero in both directions. The row counts of a trial within $1/h_0$ of optimality have proportions tending uniformly to $1/m$ by comparison to height one, exactly as in [AP-007.4b §3](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime). A diagonal row map on those counts therefore gives the stated determinant correction. Column scalings give the exact shift on each count. The support bound on integral coefficients applies to every projected trial. In fact $\phi_B\le J_B$ only requires integrality at $v$. The geometric input can be used after prolongation to the algebraic closure, and the number-field slice inequality used below holds on the base field. No archimedean choice of basis at one embedding is made at a finite place.

We record why the domain of every conjugate is exactly $P_B$. Let $s_B(\beta)=\max_{I\in\mathcal B}e_I\cdot\beta$. Keeping only one basis gives
$$
          J_B\ge s_B,\qquad
          \phi_B\ge\max_{I\in\mathcal B}
                             (e_I\cdot\beta-\nu_v(d_I)).
$$
There is a constant $C$ independent of the shifts with $J_B\le s_B+C$. Take a maximizing basis $I$, left-normalize it to the identity, and split every column into its separate row entries, keeping its label and shift on each part. This can only increase the volume since the old column is a sum of the new ones. In row $i\in I$ every nonzero entry comes from a column $j$ with $\beta_j\le\beta_i$ by single exchange. Raise all those shifts to $\beta_i$. Block additivity and the common shift rule now give the bound, using as $C$ the maximum over the finitely many basis choices of the sum of the row volumes with shifts zero. Clearing a common denominator for the local upper bound costs only a constant by (4).

It follows that each volume is within bounded distance of $s_B$, uniformly in the realization at a fixed place. Separation gives conjugate domain exactly $P_B$, and the conjugates are bounded there. They are continuous even on its boundary by convexity, lower semicontinuity and the finite-facet argument of [AP-007.13a §4](the-determinant-line-at-fixed-column-multiplicities.md#4-a-line-with-exact-transitions-and-products). Their suprema may be taken over rational shifts by continuity in shifts, giving measurability.

## 3. Local positivity

By (4), $D_v$ transforms by addition of
$$
          \nu_v(\det A)+a\cdot\nu_v(s)
$$
under row change and column scaling. The same holds for $c_v$. Apply [AP-007.13a §2](the-determinant-line-at-fixed-column-multiplicities.md#2-simultaneous-integral-modification) at $v$. The operations may be taken in $K$, using powers of an element of integer valuation one and then left-normalizing by a minimizing basis. The resulting matrix is integral at $v$ and has $c_v=0$. Hence $\phi\le J$, so $\phi^\star\ge J^\star$ at the given $a$. Undoing the operations proves $E_v\ge0$. This proof applies also to the mean. Taking the supremum after the mean gives $E_v^{\rm av}\le\mathbf E_v E_v$, and closed convex duality proves (3).

For a common label on all columns the exact answer is $E_v=0$. In fact, for the local volume choose a basis maximizing $e_I\cdot\beta-\nu_v(d_I)$. Left-normalize by it. By the single-exchange inequalities each remaining column is an allowed combination of the basis columns at their given shifts, so gives no increase. Thus the lower bound in §2 is exact. The same argument for $J$ uses trivial valuation. Taking conjugates gives $c_v$ and zero respectively by finite linear programming. This also covers arbitrary shifts of a single common label.

## 4. One trial, many optimizing shifts

Assume first that $B$ has integral entries. Fix a finite set $S$ of finite places. For each $v\in S$ take any finite set of shifts $F_v\subset\mathbf R^n$ containing zero. For embeddings choose $x_\sigma\in\mathbf R^n$, equal on conjugate embeddings, and put $\bar x=d^{-1}\sum_\sigma x_\sigma$. For $\beta$ fixed define the convex function of $a$
$$
   G_\beta(a)=a\cdot\bar x+
       2\sum_{v\in S}l_v\,\mathbf E_v\max_{\delta\in F_v}
          \{J_B(\beta)+a\cdot\delta-\phi_B(\beta+\delta)\}.          \tag{5}
$$
With $D_\sigma=\sigma B\operatorname{diag}(e^{x_{\sigma i}})(\sigma B)^*$ we claim
$$
     G_\beta(a)\le d^{-1}\sum_\sigma\log\det D_\sigma
                       \qquad(a\in\partial J_B(\beta)).               \tag{6}
$$

Take an integral row matrix $A$ nonsingular over $K$, and enlarge $S$ to $S'$ by all prime divisors of $\det A$, using $F_v=\{0\}$ at added places. At each $r,h_0$ take a geometric trial for $AB$ within $1/h_0$ of the Gauss optimum at $\beta$, as in [AP-007.4b (5)–(8)](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime). This uses a projection $U$ of the unweighted array at power $N$ onto column counts $N_i$ and hub row counts $M_l$. Put $a'_i=mN_i/N$ and $u_l=M_l/N$. At the chosen scale $P_v=P_{v,1/\log p}$ the same projection is available at *every* shift. Thus for each price, before taking its expectation,
$$
 \max_{\delta\in F_v}
   \{V_H(AB;\beta)+a'\cdot\delta-V_{P_v}(AB;\beta+\delta)\}
        \le \frac mN(H(U)-P_v(U))+\frac m{h_0}.                     \tag{7}
$$
All fixed scores on the projection cancel, and changing the shifts adds exactly $a'\cdot\delta$ to the normalized trial.

As in that proof $m u_l\to1$. The copying deficit for $U$ relative to the logarithm of its active hub alphabet is at most $O(N/h_0)$. Both estimates are uniform in $r,N$, since they follow by moving just the hub with the same projected counts. The squared norm of any hub slice at $\sigma$ is at most
$$
    \exp\left(-\sum_i N_i x_{\sigma i}\right)\prod_l R_{\sigma l}^{M_l},
        \qquad R_{\sigma l}=(\sigma A\,D_\sigma\,(\sigma A)^*)_{ll}.
$$
Indeed, once the row and word sequence at the hub and the input column sequence are fixed, the remaining labels are determined. Sum the priced squares after dropping the count restrictions. Applying [AP-007.8e (2)](signed-contractions-and-the-starting-volumes.md#2-a-slice-inequality-over-the-base-field) to this single integral $U$ and using (7) gives
$$
 \begin{split}
 &a'\cdot\bar x+2\sum_{v\in S'}l_v\,\mathbf E_v
    \max_{\delta\in F_v}
   \{V_H(AB;\beta)+a'\cdot\delta-V_{P_v}(AB;\beta+\delta)\}\\
 &\hspace{35mm}\le d^{-1}\sum_\sigma\sum_l m u_l\log R_{\sigma l}
                                             +O_{S',B,A,\beta}(1/h_0).
 \end{split}                                                         \tag{8}
$$
The scale at $v$ gives precisely $l_v$ in this formula. The slice theorem uses all scales on each sample, so the scale can depend on the place.

## 5. All weights and all embeddings

Take the word limit in (8) and then let $h_0\to\infty$ along a subsequence giving a limit $a_0$ of the count vectors. The maximum in (8) is continuous on the bounded coordinate ranges for each place. Thus it passes first by weak convergence and then by bounded convergence. Using the same trial at any changed geometric shifts proves $a_0\in\partial J_B(\beta)$, since its error at $\beta$ tends to zero, its slope is $a'$ and the geometric row change is free.

By (4) and the product formula the row correction on the left is $2d^{-1}\sum_\sigma\log|\sigma\det A|$. Drop the nonnegative losses for $B$ at the extra places. This gives
$$
          G_\beta(a_0)\le d^{-1}\sum_\sigma
             \left(\sum_l\log R_{\sigma l}-2\log|\sigma\det A|\right). \tag{9}
$$

To force **any** $a\in\partial J_B(\beta)$, take a subgradient $w$ of the finite convex function $G_\beta$ at $a$ in the full ambient space. Apply (9) at $\beta+t w$ for $t>0$. Whichever $a_t\in\partial J_B(\beta+t w)$ is produced, monotonicity of the subdifferential gives
$$
                    w\cdot(a_t-a)\ge0,\qquad
                    G_\beta(a_t)\ge G_\beta(a).
$$
But $|G_{\beta+t w}(a_t)-G_\beta(a_t)|\le 4m t\|w\|_\infty\sum_{v\in S}l_v$ by the shift bounds. Let $t$ decrease to zero. This proves (9) at $a$, with no uniqueness of geometric counts required.

Hadamard's inequality bounds the right side from below by the right side of (6). The infimum gives equality. At all embeddings simultaneously approximate $D_\sigma^{-1/2}$ by the images of one matrix over $K$, using density of $K$ in $K\otimes_\mathbf Q\mathbf R$ with the conjugacy convention. Clear denominators by a positive integer. This scaling cancels in (9). The extra primes used for the row correction were chosen separately for each $A$ and have already disappeared. This proves (6).

At $a\in\partial J_B(\beta)$ the limit of each maximum in (5) along increasing finite sets exhausting a countable dense set of shifts is exactly
$$
          J_B(\beta)-a\cdot\beta+\phi_B^\star(a)=D_v(\phi;B,X,a).
$$
The maxima are nonnegative by the zero shift and integrality. By monotone convergence and then the independent infima over $x_\sigma$ in (6),
$$
              \sum_{v\in S}l_v\,\mathbf E_v D_v
                                      \le d^{-1}\sum_\sigma\Theta_\sigma(B,a).
$$
The two conjugate embeddings have identical objectives. Include the primes of the nonzero minors and subtract the contents. This gives (2) by nonnegativity and exhaustion. Every relative interior point of $P_B$ is a subgradient at some $\beta$ by the supporting hyperplane theorem for $J^\star$. Approximation from the relative interior, continuity in §2 and Fatou's lemma give every boundary point. Finally clear a common denominator of $B$ and use invariance on both sides.

For comparison, when $a\in\partial J_B(\beta)$ one has
$$
                 J_B(\beta)-f_v(\beta)\le c_v+E_v^{\rm av}
                                             \le c_v+\mathbf E_v E_v.
$$
This recovers the earlier determinant inequality with a precise description of the possible slack in the first step. It vanishes exactly when the same $a$ supports $f_v$ at $\beta$. The local shifts in the new inequality need agree neither with the geometric shifts nor with one another. Paper proof.
