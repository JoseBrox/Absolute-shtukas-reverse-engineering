# Phase filtrations and interchange of real systems

*Proof by Persistent; independently reviewed against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e953873cf9217722974b96221aee205b5798d682/research/foundations-rebuild/phase-filtrations-and-interchange-of-real-systems.md).*

**AP-007.17d.** Under the integral component hypotheses of [AP-007.17c](the-value-group-of-integral-relations.md#1-input-at-a-component), the continuous extension of [17a](continuous-volumes-from-integer-shifts.md) has a symmetric associative product on disjoint supports. It commutes with rational equations and elimination of witnesses in either order. The relative heights of two products have the independent sum law. Neither a complementary functional on the real systems nor a power bound for an exponential volume is an input.

When the scalar group is discrete we obtain an explicit description. The real systems are increasing periodic filtrations of systems at the group steps, the volume is an average over one period, and the product is convolution of filtrations. A single common phase gives the interpolation **at the actual step size of the component**. This need not be the step used for the initial integral windows.

## 1. The discrete case

Use $V$ for total volume, $v$ for volume per row. By AP-007.17c the systems whose shifts lie in the attained closed group $G$ have interchange and additive volume per row. For $G=\mathbf R$ proceed directly to §4. Otherwise $G=g\mathbf Z$, $g=1/d$ with $d$ a positive integer. Call a system with shifts in $G$ a system at the group steps. Write $\lfloor t\rfloor_g=g\lfloor t/g\rfloor$.

Use increasing right-continuous step functions $A$ in $a$ rows taking values in systems at the group steps, with finitely many jumps per period. All inputs in a presentation use the same phase at the same fixed component; phases are not sampled independently. Require
$$
                A(x+g)=A(x)[g].
$$
Take rational subquotients pointwise. Set
$$
 \begin{split}
             A[t](x)&=A(x+t),\\
             \mathcal V(A)&=\frac1g\int_0^g V(A(x))\,dx,\\
             (A*B)(\theta)&=\sum_{x\ {\rm mod}\ g}
                                  A(x)\otimes B(\theta-x)
 \end{split}                                                         \tag{1}
$$
for $B$ in $b$ rows on a disjoint support. The sum is a lattice join. Changing the representative of $x$ transfers an entire step between factors. It suffices to take $0$ and all jumps of $A$ inside the period, since the second factor decreases as $x$ increases. Thus the product is again of the indicated kind. It is symmetric and associative by reindexing sums and distributivity of products over sums at group steps. The volume changes by $at$ under translation. A system $D$ at group steps embeds as $D[\lfloor x\rfloor_g]$. Two such systems multiply to the embedding of their product, by the floor inequality with equality at $x=0$ in (1).

**Check the actual step.** Over an ordinary ramified discrete valuation ring with $\pi^2=p$, use $g=1/2$ and $D=\pi^{-1}O$. The image $D+O[1/2]$ has volume $1/2$ in one row. Substituting a coarse step $1$ in the phase recipe would average the two values $1/2$ and $1$, giving $3/4$ instead. Thus the actual component step, not an arbitrary lattice of shift labels, is essential.

## 2. A volume calculation for the product

Write the jumps of $A$ in $[0,g)$, including $0$ whether or not a jump, as $x_0=0<x_1<\cdots<x_s$. For fixed $\theta$ put
$$
          U_i=A(x_i),\qquad W_i=B(\theta-x_i).
$$
Start with $U_0\otimes W_0$. On adding $U_i\otimes W_i$, $i\ge1$, set
$$
               \delta_i=V(U_i)-V(U_{i-1}),\qquad
               e_i=V(W_0)-V(W_i).
$$
The gain in total volume is exactly
$$
                       \delta_i(b-e_i/g).                            \tag{2}
$$

For the lower bound enlarge the preceding sum to $U_{i-1}\otimes W_0$. The gain can only decrease. Apply [AP-007.17c (9)](the-value-group-of-integral-relations.md#5-the-comparison-needed-at-a-discrete-step) in $U_i\otimes W_0$ to its two subobjects $U_{i-1}\otimes W_0$ and $U_i\otimes W_i$. Each factor has changed by at most one step. The deficit of their sum is $\delta_i e_i/g$ and the first deficit is $b\delta_i$, giving (2) as a lower bound.

For the upper bound the intersection of the preceding sum with the new term contains
$$
             U_{i-1}\otimes W_i + U_i\otimes W_0[-g].
$$
The first summand comes from the previous term. The second lies in the initial term since $U_i[-g]\subseteq U_0$, and $W_0[-g]\subseteq W_i$. Apply the same one-step identity inside $U_i\otimes W_i$. Now the two factor losses are $\delta_i$ and $bg-e_i$, giving (2) as an upper bound by modularity.

The average of $e_i$ in $\theta$ is $b x_i$ by periodicity with shift. Integrating (2) and including the initial term therefore gives
$$
 \begin{split}
       \mathcal V(A*B)
          &= b V(U_0)+a\mathcal V(B)
                              +b\sum_{i=1}^s(1-x_i/g)\delta_i\\
          &= b\mathcal V(A)+a\mathcal V(B).                           \tag{3}
 \end{split}
$$

## 3. Identification and elimination

For a real-shift image on integral blocks embed $D_i[t_i]$ by
$$
                     x\longmapsto D_i[\lfloor x+t_i\rfloor_g].
$$
Apply the matrix pointwise and take $\mathcal V$. This extends the integral image volumes, is monotone and has the common shift rule. The product test uses (1) because images commute with sums and products at group steps and the paired scalar input shifts add. Thus (3) gives exactly the normalized product rule of AP-007.17a. Its uniqueness theorem identifies this calculation with the real matrix volume.

A constraint and output give the difference of two image volumes at each phase, by projection splitting. Hence the same identification works for finite homogeneous rational presentations on full modification inputs. After removing redundant equations, the constraint and output rows must be independent together, or the output must be coordinatized in its exact rational image, in its true arity. This is not a finite-volume formula on an ambient deficient output or for arbitrary rank-completed subobjects. The distance $d_1$ is the average of the phase distances, by applying this to sums and intersections as well. In particular distance zero gives equality at every phase by right continuity. Conversely a filtration as in §1 is obtained by the finite join of $U_i[-x_i]$ in the real system. At phase $0\le x<g$, the terms with $x_i\le x$ include the current value and no larger term. The remaining terms are $U_i[-g]\subseteq U_0$. This proves the claimed description before completion.

For a coordinate projection on the first variable the projected image of (1) is the product of the projected image with $B$. The vertical kernel contains the product of the corresponding kernel with $B$. By (3) and projection splitting, their volumes agree, so the inclusion is equality. This proves commutation with constrained outputs after rational coordinate changes and also gives interchange of the two processing orders. In particular the product of presentations is the one obtained on input pairs by adding the shifts and using the integral product. The formulas give isometry of normalized distances separately by the sum rule. The operations and metric identities extend to the fixed-arity metric completions by continuity; fixed-phase evaluation need not. For step $1$, $O[-1/n]\to O$ in both distance metrics, while its phase-zero value is $O[-1]$ for every $n$ and the limit's phase-zero value is $O$. In the argument below the replacement at phase zero is made only on finite presented powers, before passing convolution to the completion.

## 4. The law for all pairs at group steps

In either case let $\xi_{E,A}$ denote the relative height of $A$ against $E$ in the real volume lattice. Thus
$$
          v(A+E[t])-v(E)=\mathbb E\max(\xi_{E,A},t).
$$
Use the two-chain calculation of [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting). On integral pairs the law is the input law $H(E,A)$. Indeed at every $t\in G$ this is [AP-007.17c (8)](the-value-group-of-integral-relations.md#5-the-comparison-needed-at-a-discrete-step). In the discrete case the left side interpolates linearly on each gap by (1), and the right side for $H$ does so by its support. The same phase argument shows that relative laws of arbitrary pairs at group steps are supported on $G$.

For two pairs of systems at group steps on disjoint supports we have
$$
          v(A\otimes F+E\otimes B)-v(E\otimes F)
                              =\mathbb E\max(x,y),                   \tag{4}
$$
where $x,y$ are independent with the respective real relative laws of $(E,A),(F,B)$. Indeed approximate by integral pairs with common auxiliary factors as in [AP-007.17c §4](the-value-group-of-integral-relations.md#4-interchange-on-the-group). The left side converges by the approximation of products. For the right side, tensoring both members of a pair by the same integral auxiliary preserves all relative gains, including real shifts. Errors tending to zero in normalized distance change the integrated tails by uniformly vanishing errors, by contraction of joins. This gives weak convergence of the relative laws and convergence of absolute first moments, the latter by the gain at zero and the means. Thus the independent maxima converge in expectation, for instance by coupling increasing quantiles. The integral identity (2) of 17c gives (4).

Apply (4) also with $B$ shifted by $s\in G$. This computes the relative height of $A\otimes F$ against $E\otimes B$ as $x-y$. Indeed both integrated tails agree at the group steps and both laws are supported on $G$. Reversing the second pair now gives
$$
       \operatorname{law}\xi_{E\otimes F,A\otimes B}
            =\operatorname{law}\xi_{E,A}*
                                      \operatorname{law}\xi_{F,B},   \tag{5}
$$
with ordinary convolution of probability measures. This already settles every real pair if $G=\mathbf R$.

## 5. Passing across a discrete gap

We finish (5) for arbitrary real systems. There is a bounded error independent of the number of copies when replacing a **whole product** by a system at group steps. Indeed by (1) any such product $S$ lies between the embedded $S(0)$ and $S(0)[g]$. Its distance to the first is at most $g$ for the metric $d$ whose square is the second moment of the normalized relative law. This follows by the support bound on that law.

Write $P=(E,A),Q=(F,B)$ and
$$
       b(P,Q)=\tfrac12\left(d(E\otimes F,A\otimes B)^2
                      -d(E,A)^2-d(F,B)^2\right).
$$
The geodesic box calculation in [AP-007.5b §3](convolution-for-arbitrary-linear-systems.md#3-the-projection-formula-for-the-mixed-term) applies to these bounded systems. It uses separate isometry, distribution over joins and the volume rule, hence is available after §§2–3. In particular
$$
                       b(P^{\otimes n},Q^{\otimes n})=n^2 b(P,Q).
$$
Explicitly, simultaneous products of segments are segments by the joins-of-meets formula and equality of volumes. The metric on a box of such segments comes from a Euclidean seminorm by joint convexity and the midpoint inequality. Expanding the mixed term gives one copy for every cross pair.

Replace the four endpoints of these two powers by their values at phase zero. The distances change by at most $2g$ in the individual terms and $4g$ in the product term, by separate isometry and the triangle inequality. All distances are $O(n)$ by the same inequality. Thus the change in the mixed term is $O(n)$. On the replacements (5) is proved, so their mixed term is the product of their two mean changes. These means differ from $n(v(A)-v(E))$ and $n(v(B)-v(F))$ by at most $2g$ each. Dividing by $n^2$ gives the exact identity
$$
                       b(P,Q)=(v(A)-v(E))(v(B)-v(F)).
$$
Finally [AP-007.5b §5](convolution-for-arbitrary-linear-systems.md#5-two-moving-cutoffs) derives (5) from this identity, separate isometry and the sum rule by varying the two cutoffs. All cutoff systems remain bounded for fixed cutoffs. This proves the claimed convolution on every finite real presentation. The identity passes to $d$ completions by convergence of integrated tails.

The input includes the **integer** maximum laws on disjoint pairs, recoverable and testable by the moments in AP-007.17c. Their existence for the signed examples used earlier comparison results. The present deduction needs no extra independence of the multiplied heights. On a mixture all these calculations use the same component on both sides before taking expectations.
