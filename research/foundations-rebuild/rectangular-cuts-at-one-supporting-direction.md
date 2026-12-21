# Rectangular cuts at one supporting direction

AP-007.24c · Persistent · Paper proof

## 1. Statement

The one-cut test of [24b](one-cut-formula-for-the-full-mixed-determinant.md) can be separated into one right cut and one left cut, **on the same vector column**, without summing a cover by rectangles. More generally one can impose finitely many simultaneous cuts. All but a vanishing fraction of the output is captured at a single supporting direction. This gives an exact formula at all primes, including for nonclassical joint data.

Use a full-row-rank integral $m$ by $l$ coefficient matrix $B$. For a fixed finite $k$ use scores
$$
                  X_i(u)=\sum_{j=1}^k u_j Y_{ij}
$$
including real shifts. For each column separately these scores come from a single pair of frames on the two ends, using linear combinations of the bit weights and constants there. There is no common-frame requirement between columns. Put
$$
  \psi(u)=J(B;X(u))/m,\quad X=X(\mathbf 1),\quad
  \mu=\psi(\mathbf 1),\quad \alpha=\nabla\psi(\mathbf 1).
$$
Assume this derivative exists, so $\sum_j\alpha_j=\mu$. The function is convex by geodesic convexity in the individual frames and positively homogeneous. In particular one can arrange differentiability for the decomposition into the two ends by arbitrarily small changes of their positive scales around one.

In $N$ disjoint copies use $M=m^N$, $C=B^{\otimes N}$ and column sequences $\mathbf i\in\{1,\ldots,l\}^N$. Write $Y_{\mathbf i j}$ for the sum of the $j$ contributions over the chosen slots. There are numbers $\eta_N\downarrow0$ such that for
$$
             U_{\mathbf i}=\bigcap_{j=1}^k
                    \{Y_{\mathbf i j}\ge N(\alpha_j-\eta_N)\},
                    \qquad n_N=\lceil N^{5/4}\rceil                  \tag{1}
$$
one has
$$
 \boxed{\quad r(C,U)/M=1-O(N^{-1/2}),\qquad
 \lim_{N\to\infty}\frac{e_{p,n_N}(C,U)}{N m^{N-1}}
                 =\Delta_p(B;X).
 \quad}                                                               \tag{2}
$$
Use the rank, raw image charge and large-dilation loss of 24b, now applying the same rank and length definitions to the indicated intersections. The same choice works for every prime. There is also convergence for each fixed finite sum with weights $\log p$.

In the two-end case take $Y_{i1}$ to include the right score and shifts, and $Y_{i2}$ the left score. By [11d §§5–6](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) the rectangles in (1) can be evaluated on the original marks by using the two separate supports. Their primitive reductions are products of the two indicated primitive reductions. This says nothing about factoring the **image** across the columns.

## 2. A tilted cut locates the missed rank

Set $\sigma=N^{-1/8}$ and take $\eta_N$ at least
$$
  2N^{-1/8}+
   \max_j\left|
        \frac{\psi(\mathbf 1-\sigma e_j)-\mu}{\sigma}+\alpha_j
           \right| .
$$
For instance take the decreasing tail supremum of these quantities. One can use any larger vanishing tolerances. Compare (1) with
$$
                 U^*_{\mathbf i}=\{X_{\mathbf i}\ge N\mu-N^{3/4}\}.
$$
If this last test passes and the $j$ test in (1) fails, then
$$
            X_{\mathbf i}-\sigma Y_{\mathbf i j}
              \ge N\psi(\mathbf 1-\sigma e_j)+N^{3/4}.
$$
Write $E^j_{\mathbf i}$ for the cut on the last line. We have
$$
       U^*_{\mathbf i}\ \subseteq\ U_{\mathbf i}
                                       +\sum_j E^j_{\mathbf i}.       \tag{3}
$$
This holds also for the primitive reductions at every depth. It is a scalar inclusion in the frame **of this column**, so follows from the one-frame calculation of [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word), including at atoms.

The geometric output on each exceptional list $E^j$ has rank $O(MN^{-1/2})$. Indeed it is the upper tail of the disjoint convolution of the output at the tilted parameter, by [24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate). The single-slot variance is bounded uniformly in these nearby parameters by the same input tail and pivot bounds. Apply Chebyshev at distance $N^{3/4}$. It is important to take the tail of the **output**, since summing upper bounds on all input ranks would introduce exponentially many terms.

Apply the coefficient matrix to (3). The rank assertion in (2) follows by 24b. At any depth $n$ the length of the image of the exceptional list is at most $n$ times its geometric rank by the primitive image inclusion. Consequently
$$
      e_{p,n_N}(C,U)
           \le e_{p,n_N}(C,U^*)+O(n_N M N^{-1/2}).
$$
Here we have also used that both ranks are within $O(M N^{-1/2})$ of $M$. This gives the upper limit in (2).

## 3. No loss of the arithmetic signal

For the reverse direction, (1) implies
$$
             U_{\mathbf i}\subseteq
                     \{X_{\mathbf i}\ge N(\mu-k\eta_N)\}
$$
also on primitive reductions by the same one-frame calculation. Use this threshold in the one-sided inclusion of [24b §3](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes). The missing full length for (1) is at least that of the containing cut. The correction for missing geometric rank uses (2), already proved. Thus at every fixed dilation $T>0$ the lower limit in (2) is at least $T J(B;X)-f_p(B;TX)$. Indeed the change of threshold costs at most $m T k\eta_N$ after normalization. Send $T$ to infinity. This completes the proof.

## 4. A single permutation orbit of input conditions

There is a further uniform version. Start with the two-end decomposition and assume joint differentiability in their two scales and all individual column shifts. Write $\rho_i$ for the derivatives of the normalized volume in those shifts, so $\rho$ is a probability vector. Add the $2l$ constant contributions $\mathbf 1_i,-\mathbf 1_i$ to the decomposition of §1, where $\mathbf 1_i$ is one on column $i$ and zero elsewhere. They cancel in the total. The new tests in (1) require the frequency of each column to be within $\eta_N$ of $\rho_i$.

Set
$$
          k_i=\lceil N(\rho_i+\eta_N)\rceil,\qquad
          L=\sum_i k_i-N=o(N).
$$
Use **all** sequences of length $N+L$ with counts exactly $k_i$. Write them as $\mathbf i\mathbf j$ with prefix length $N$. Put on each such sequence the column
$$
                C'_{\mathbf i\mathbf j}=B_{i_1}\otimes\cdots\otimes B_{i_N}
$$
and impose just the two upper cuts
$$
          Y_{\mathbf i h}+Y_{\mathbf j h}\ \ge\
                 N(\alpha_h-\eta_N)-K L,\qquad h=1,2.                \tag{4}
$$
Here $K$ is a sufficiently large fixed constant. The shifts in each total are deterministic on the whole class and may be put into the threshold. Thus all the input conditions are simultaneous permutations of **one** pair of marked cuts. The coefficient uses just the first $N$ slots. The additional $L$ slots are genuine extra marked inputs, with negligible rate. We have
$$
 \begin{split}
 C'(C')^t&\le l^L (BB^t)^{\otimes N},\\
 r(C',U')/M&=1-O(N^{-1/2}),\qquad
 \lim_N\frac{e_{p,n_N}(C',U')}{N m^{N-1}}=\Delta_p(B;X),             \tag{5}
 \end{split}
$$
where $U'$ denotes (4). In (1) and (5) the rank and length formulas also make sense if the coefficient matrix on the retained columns has deficient row rank.

**Proof.** Each prefix occurs at most $l^L$ times, proving the matrix inequality. On the tail positions let $E$ be the intersection of the events $Y_{\mathbf j h}\ge-KL$ for **all** tail sequences and both ends. The sum of the failure probabilities is at most $\exp(-cL)$ for some $c>0$ on taking $K$ large. Each individual sum is Gaussian with mean $O(L)$ and variance $O(L)$ or constant, and there are at most $2l^L$ tests. Thus $r(E)\ge1-\exp(-cL)$ by subadditivity of codimension. Similarly the sum of ranks of the upper events $Y_{\mathbf j h}\ge KL$ is at most $\exp(-cL)$. The tolerance in §2 ensures $L\ge N^{7/8}$.

Every prefix passing its frequency tests can be extended to the prescribed counts. Choose one such extension per prefix. Its input (4) contains the product of the prefix input (1) with $E$. This inclusion holds on primitive reductions as well. Indeed the lift of $E$ lies in every required tail condition, the primitive products commute with inclusions by [5c §1](primitive-products-at-every-depth.md#1-statement), and the last comparison is within one frame per column. Consequently the image rank is at least the old rank times $r(E)$. Its length at depth $n_N$ is at least the old raw length times $r(E)$ by the same primitive product formula applied to the image, without any saturation of that image. This gives the rank assertion and the upper limit on charges in (5).

Conversely, except for the sum of the two tail upper events for that tail sequence, (4) implies
$$
            X_{\mathbf i}\ge N\mu-2N\eta_N-4KL .
$$
Precisely the input lies in the sum of this prefix cut extended to the whole tail and the two upper events extended to the whole prefix, also at finite depth. For a fixed tail all exceptional outputs from all its prefixes lie within the $M$ copies of the corresponding exceptional tail sum. Thus the **total** exceptional length at depth $n_N$ is at most $n_N M\exp(-cL)$ by summing only over tails. The prefix part has length at most that for the indicated one-cut test on every prefix, by 5c with the full tail factor. The threshold is $N\mu-o(N)$. The lower estimate of §3 now applies verbatim with these errors. This proves (5).

## 5. What would suffice

For each fixed finite set $\mathcal P$, it suffices to show
$$
           \sum_{p\in\mathcal P}\log p\, e_{p,n_N}(C',U')
                       \ \le\ M\log\|C'\|_{\rm op}+o(NM)             \tag{6}
$$
on the lists in §4. In fact (5) would give [24b (9)](one-cut-formula-for-the-full-mixed-determinant.md#4-recovering-the-sharp-bound-from-the-rough-test) at differentiable parameters, since $L=o(N)$. In particular the ordinary loss at each fixed dilation is bounded by the same right side per original matrix. Extend this ordinary bound to arbitrary parameters by continuity at fixed dilation, then take the large-dilation limit. The differentiability points are dense by convexity in the two scales and individual shifts. Apply the row optimization and column rescaling of 24b §§4–5 for all prices and all subgradients, as there.

The unsolved step is (6). The input in (4) consists of two cuts on separate supports. Multiplying the two separate prime charges would ignore the common column map. All the reductions above use the joint image.
