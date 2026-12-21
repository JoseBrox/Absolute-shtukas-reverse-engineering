# The prime loss of a whole flag

AP-007.23e · Persistent · Paper proof

## 1. Statement

Use the original signed two-ended physical comparison of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), including unrelated recodings and the one-sided specializations. Fix an $m$ by $l$ integer matrix $B$ whose columns generate $\mathbf Z^m$. Take arbitrary signed elementary scores $Z_i$ including real shifts. Constants and ties are allowed. Write $J(Z),\phi_p(Z),f_p(Z)$ for geometric, individual local and expected local total volume, with scalar price $-v_p$. For $t\in\mathbf R$ let
$$
 U_i(t)=\{Z_i\ge t\},\qquad S(t)=\sum_i B_i U_i(t).
$$
These are the actual cuts and images. For a finite strictly decreasing list $t_1>\cdots>t_h$ put $S_j=S(t_j)$, $r_j=r(S_j)$, $S_0=0$ and at $p$ set
$$
 L_j=\Lambda_p S_j,\qquad
 I_j=\sum_i B_i\Lambda_p U_i(t_j)\ \subseteq L_j.
$$
Write a subscript $n$ on a lattice for reduction modulo $p^n$. Use
$$
 \begin{split}
 e_{p,j,n}&=n r_j-w_{p,n}((L_{j-1})_n+(I_j)_n),\\
 e_{p,j}&=\lim_{n\to\infty} e_{p,j,n}
            =\ell_p\big(L_j:(L_{j-1}+I_j)\big).
 \end{split}                                                         \tag{1}
$$
This charge retains the raw image at the new level and allows the **primitive** preceding level. It vanishes when $r_j=r_{j-1}$. These lengths are nonnegative and increasing with depth, by reduction and purity, as in [AP-006.2](../intrinsic-comparison/geometry-from-prime-power-tests.md). The argument below proves finiteness again.

**Theorem.** For each prime,
$$
 \boxed{\quad
  \lim_{T\to\infty}\big(TJ(Z)-f_p(TZ)\big)
      =\sup_{t_1>\cdots>t_h}\ \sum_{j=1}^h e_{p,j}.
 \quad}                                                               \tag{2}
$$
The limit is increasing and the sums on the right increase by refinement. The same formula holds after summing with weights $\log p$ over **any** prime set, with one list of levels on the right for all the primes. Both sides are finite. There is no condition on how many independent rows appear at any one threshold. The one-level formula of [23c](the-entire-prime-loss-of-a-basis-of-cuts.md) corresponds to an isomorphism of cuts at a single level.

Here is an equivalent criterion for the **sharp determinant comparison** on all the original marked tests. With $d\in\partial_\beta J(Z+\beta)|_{\beta=0}$ and
$$
       C_B(d)=\inf_{z_i>0}
           \left(\log\det(B\operatorname{diag}(z)B^t)-d\cdot\log z\right)
$$
it is necessary and sufficient that for every such $B,Z,d$ and every finite level list,
$$
              \boxed{\quad 2\sum_p\log p\sum_j e_{p,j}\le C_B(d).\quad}          \tag{3}
$$
One may equivalently use every finite set of primes and every common finite depth in (3). It even suffices to test scores where the geometric shift function is differentiable. The sufficiency includes
$$
 2\sum_p\log p\
       \big(\mathbf E\phi_p^\star(d)-J^\star(d)\big)
                    \ \le C_B(d)                                     \tag{4}
$$
at **every** $d$ of the column basis polytope. The conjugates here are in additional shifts, for the fixed list $Z$, with the optimization inside the expectation. This equivalence concerns the universal assertions for all lists and shifts. At a particular tie, the unperturbed dilation alone need not see the cost of choosing a specific subgradient.

The theorem identifies the test, leaving the universal bound (3) open. Its inputs are geometric ranks, their cut multiplicities and actual finite image lengths. It no longer asks for a geometric copying estimate on an auxiliary displaced array.

## 2. A finite list with integer gaps

Put positive integers $c_j$ between the levels, with $c_h$ the final gap to the floor. Set $n=\sum c_j$, $b_j=\sum_{i<j}c_i$, $b_{h+1}=n$. Apply to every score the same increasing step function (increasing here allows equality)
$$
          g(x)=\sum_{j=1}^h c_j\,\mathbf 1_{x\ge t_j}.
$$
Allow functions of a single score in its one-frame completion. By the scalar calculation in [11e §5](scalar-disintegration-from-residue-ranks.md#5-matrices-equations-and-nonlinear-scores) the metric is the scalar $L^2$ metric on these inputs and the valuation distance is the $L^1$ distance. The input attached to $g$ lies between $O$ and $O[n]=p^{-n}O$ locally. The notation $J(g), f_p(g)$ in §§2–4 means the volume of the image with these inputs. Then
$$
 \begin{split}
 J(g)&=\sum_j c_j r_j,\\
 f_p(g)&=w_{p,n}(W),\qquad
 W=\sum_j p^{b_j}(I_j)_n .
 \end{split}                                                         \tag{5}
$$
The first equality is the rank integral. In detail the geometric input is the join of the names $U_i(t_j)$ lifted over intervals $[0,n-b_j]$. It is obtained by the ramps below, or the window construction of [1a §§3–4](../intrinsic-comparison/differentiating-homogeneous-volumes.md#3-generators-independent-of-the-window). Nesting then gives the displayed integral on the consecutive bands, exactly as there.

For the second equality the image contains $O^m$ since $B\mathbf Z^l=\mathbf Z^m$. Multiply by $p^n$ and compute length modulo $p^n$. On input $i$ the step is the limit of maxima of zero and the ramps
$$
 \min\{n-b_j,\ R(Z_i-t_j)+n-b_j\}\qquad (R\to\infty).
$$
After multiplication by $p^n$ this is precisely the sum of the $p^{b_j}$ multiples of the clipped names, with the floor added. The names come from $L_{R Z_i}[-Rt_j]\wedge O$. This also implements an upper cut at an atom of a constant score. The window theorem [AP-006.14d §§3–4](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window), as applied in 11d, gives (5) for the actual finite sum. Equivalently convergence in volume follows by the sum of the $L^1$ errors of the ramps. All the operations with several labels here are matrix images in the original comparison.

## 3. Two ways to count the same finite image

We have the bounds
$$
     \sum_j e_{p,j,c_j}\ \le\ J(g)-f_p(g)\
                         \le\ \sum_j e_{p,j,n-b_j}.                 \tag{6}
$$
In particular the exact loss at these levels tends to $\sum_j e_{p,j}$ when all gaps tend to infinity.

For the first inequality filter $W$ by its intersections with $p^{b_j}E_n^m$, where $E_n=O/p^nO$. The $j$-th band injects, after removal of $p^{b_j}$, into
$$
                      (L_{j-1})_{c_j}+(I_j)_{c_j}.
$$
Indeed the later summands of $W$ vanish in the band, the current one has the indicated image, and the sum of all the earlier ones lies in $(L_{j-1})_n$. If the total lies in $p^{b_j}E_n^m$ then this earlier sum does too. Purity puts its divided class in the stated reduction of $L_{j-1}$. This argument allows arbitrary cancellation among earlier summands. Sum the length bounds $c_j r_j-e_{p,j,c_j}$.

For the other inequality add the summands of $W$ in increasing $j$. The earlier sum lies in $(L_{j-1})_n$. Thus the increment is at least the length of the image of the new summand modulo that lattice, namely
$$
        (n-b_j)(r_j-r_{j-1})-e_{p,j,n-b_j}.
$$
In fact the map from depth $n-b_j$ to the last $n-b_j$ layers by multiplication by $p^{b_j}$ pulls $(L_{j-1})_n$ back to $(L_{j-1})_{n-b_j}$, again by purity. Now use $\sum_j(n-b_j)(r_j-r_{j-1})=\sum_j c_j r_j$. This proves (6).

## 4. Recovering every dilation

Consider the cone of increasing Borel functions $g$ on the real line with finite second moments on all the marginals. Allow common constants, of either sign. Applying $g$ separately to the inputs is valid by completion in each frame. We claim that
$$
                        \mathcal D_p(g)=J(g)-f_p(g)
$$
is nonnegative and concave on this cone. In particular
$$
                    \mathcal D_p(g+h)\ge\mathcal D_p(g)              \tag{7}
$$
for $g,h$ in the cone. This last assertion follows because a nonnegative concave function on the whole half-line $t\mapsto g+th$ cannot decrease.

Indeed the geometric calculation is linear on this cone. On finite steps with real gaps use the same geometric windows of (5), taking a common refinement and allowing zero gaps. A constant translation adds $m$ times the translation. Approximate any increasing function by finite increasing steps in the finitely many $L^2$ laws simultaneously, by truncation and rounding. Left-open as well as closed rays are obtained by limits of upper cuts. The input distance estimate of [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses) gives continuity of both volumes. For $f_p$ the segment between two such functions follows a geodesic in each input separately. Thus $f_p$ is convex by [AP-006.14c §4](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs). This proves concavity. Nonnegativity on integer steps is (6), and $\mathcal D_p(0)=0$. Clearing gap denominators and applying concavity gives nonnegativity on rational steps. Continuity finishes the proof. In particular this extension has not assumed integral domination for arbitrary differences of two presentations.

Write $x$ for the identity function. For an integer step $g$ as in §2 take bounded increasing Lipschitz ramps $g_R\to g$ in all the $L^2$ laws. For each fixed $R$, $T x-g_R$ is increasing when $T$ exceeds the Lipschitz constant. Thus
$$
                 \lim_{T\to\infty}\mathcal D_p(Tx)\ge\mathcal D_p(g)
$$
by (7) and continuity. Use (6) with gaps tending to infinity. This proves one direction of (2). For the converse approximate $Tx$ by rational steps up to a common constant. By (7) each such loss is bounded by the loss after clearing denominators by integer dilation. Apply the other half of (6), which is at most the right side of (2). This proves equality.

Inserting more thresholds can only increase the limiting sum in (6). Indeed one can add integer step heights at the new thresholds to any old test, using (7), then let the gaps grow. This proves refinement monotonicity. Thus a common level list suffices for arbitrary finite sets of primes, by taking unions. All charges are nonnegative, so the equality passes to arbitrary prime sets by finite exhaustion. Finiteness of the left side follows from [22i (2)](a-bound-independent-of-the-number-of-columns.md#1-statement) at $z_i=1$ since the error there is bounded in a fixed format. No error term is added to (2).

For a finite-scale version choose $T$ so the intervals $(t_j-c_j/T,t_j)$ are disjoint. Replace each upward jump by the linear ramp of slope $T$ ending at the jump, calling the result $\tilde g$. Then $Tx-\tilde g$ is increasing, and $\tilde g\ge g$. The geometric image volume can only increase. The local image volume increases by at most the sum of input changes. Thus
$$
 TJ(Z)-f_p(TZ)\ \ge\ \sum_j e_{p,j,c_j}
       -\sum_{i,j}\mathbf E\!\left[
           \mathbf1_{Z_i<t_j}\,(c_j-T(t_j-Z_i))_+\right].             \tag{8}
$$
This specifies an actual scale at which a strict finite excess over a proposed price can be tested, using the error sum with the corresponding weights on any fixed finite set of primes.

## 5. Conjugates and ties

Necessity of (3) follows from the sharp ordinary comparison applied to $TZ$, since the shift subgradients at zero are unchanged by positive dilation. Suppose conversely that (3) holds at differentiable shifts. At such a shift included in $Z$ let the gradient be $d$.

The proof of [23c §5](the-entire-prime-loss-of-a-basis-of-cuts.md#5-optimization-at-each-sample) applies with $J(Z)$ in place of its $G$. In fact it uses only the geometric derivative, sample convexity and domination, and finiteness of the ordinary limiting loss. To recall the argument, $\phi_p(TZ+\beta)-TJ(Z)$ decreases in $T$, being convex with an upper bound tending to $d\cdot\beta$. At zero its negative has finite limiting expectation by (2). The pointwise limit is finite everywhere on almost every joint sample by the common shift Lipschitz bound. As a function of $\beta$ the limit is convex and bounded above by $d\cdot\beta$. Subtract that linear form to see that the remainder is constant. Thus
$$
     \mathbf E\phi_p^\star(d)-J^\star(d)
             \ \le\ \lim_{T\to\infty}\big(TJ(Z)-f_p(TZ)\big),
$$
with equality in the limit of the left side formed for the scaled inputs. This gives (4) at these gradients. Additional translations of the original list do not change the conjugate differences.

For completeness, fix a finite set of primes. At any shift $\beta$ and on its subdifferential $F$ the map $d\mapsto J^\star(d)$ is affine, $d\cdot\beta-J(Z+\beta)$. Thus the subset of $F$ satisfying (4) for that set is closed and convex. Indeed each expected local conjugate is convex and lower semicontinuous by Fatou with a lower bound obtained by testing zero, and $C_B$ is concave and upper semicontinuous. The subset contains every limit of gradients at differentiability points approaching $\beta$. Along that sequence the geometric conjugate converges by evaluating it at those supporting shifts, and the same semicontinuity argument applies.

These limits span the subdifferential by closed convex hull. In each direction $v$ take differentiability points at distance $o(s)$ from $\beta+sv$ as $s$ decreases to zero. They exist by almost everywhere differentiability of finite convex functions. The gradients are bounded, and by monotonicity any cluster point maximizes pairing with $v$ over $F$. This proves the assertion by support functions. Finally every relative interior point of the basis polytope belongs to some such subdifferential. Indeed the geometric volume differs by a bounded amount from the support function of that polytope, as in [22b §2](a-uniform-radius-for-the-sharp-mixed-determinant.md#2-a-comparison-with-one-moving-cut), hence its conjugate is finite precisely there including its boundary. Use a relative supporting plane at an interior point. For a boundary point approach along a segment from the relative interior. Convexity and lower semicontinuity give convergence of $J^\star$ along the segment, so the same argument passes the bound to the boundary.

We have proved (4) on finite sets. Local conjugate differences are nonnegative by integral domination. Take finite exhaustion. At any supporting shift the ordinary loss is bounded by the conjugate difference by testing that shift locally. This completes the equivalence. A single tie already explains the qualification in §1. With columns $(1,p)$ and both scores zero, the ordinary loss is zero at every dilation while the local conjugate difference at the second vertex is one.

## 6. Normalization and remaining problem

For an arbitrary full-row-rank rational matrix choose a rational basis of the free abelian group generated by its columns, writing $B=P B_0$ with $B_0\mathbf Z^l=\mathbf Z^m$. Both ordinary and conjugate losses change by $v_p(\det P)$, and $C_B$ changes by $2\log|\det P|$. Thus the full prime comparison reduces exactly to the stated normalization. For an original matrix integral away from a finite set, one may then discard any unneeded primes of integrality by nonnegativity. The right side in (2) is computed for $B_0$ before adding the row term. Arbitrary saturations of intermediate images would change it.

The criterion retains the original $d$ from the geometric shift problem. It does not assert a determinant bound at the multiplicities of any arbitrarily rounded list. The still necessary step is to bound the ordered sum (1) at those geometric multiplicities by the real determinant with **no** additional term. Even the one-level case can detect primes invisible to every scalar minor, as in [23d](a-mixed-prime-invisible-to-every-scalar-minor.md).
