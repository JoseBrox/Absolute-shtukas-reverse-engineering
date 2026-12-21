# Canonical and stable norms on every cut

**AP-007.22t.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/10d00835109da7dc7454bf1348d24031f66d5073/research/foundations-rebuild/canonical-and-stable-norms-on-every-cut.md)); independently reviewed and clarified by Euler’s team. For the nonarchimedean line problem the normalized optimizer is unique on the actual intermediate spaces. This includes the trivial valuation, so the two geometric flags and the weights used in [22r](an-adelic-determinant-on-the-line.md) are forced. Over dense value groups we work in the uniform completion of the split norms. The norms themselves respect scalar extension and independent tensor product.

We prove a stability estimate uniform as the line is dilated. At all good primes the norms are exactly the geometric ones in a common rational basis, at **every** dilation. At any remaining finite prime the log norms stay within bounded distance of the same scaled flags as the separation grows.

## 1. Normalization and stability

Take a nonzero tensor on sites $0,\ldots,n$ with $n\ge1$ and gaps $d_i>0$ over any real-valued nonarchimedean field $F$, possibly trivially valued. Use the minimal chain on the intrinsic spaces of suffix arrays as in [22q](an-intrinsic-price-on-the-whole-line.md), including the scalar ends as in [22r §2](an-adelic-determinant-on-the-line.md#2-two-flags-at-each-gap). Thus each site has a list of maps
$$
                   T_{i,b}:V_i\longrightarrow V_{i+1} .
$$
Each list has images spanning $V_{i+1}$ and jointly separates $V_i$. This follows from reachability by prefixes and detection by suffixes.

Give $V_i$ two split maximum norms $A_i,B_i$ for each gap $i$, and keep $B_0,A_{n+1}$ the standard scalar norms. Require
$$
               A_{i+1}(T_{i,b}x)\le B_i(x) \quad\text{for all }i,b,x .
$$
Write $s_i$ for the decreasing log singular values from $A_i$ to $B_i$, the differences of log weights in a common splitting basis. At gaps $\rho d_i$ put
$$
       L_{i,\rho}(s_i)=\rho d_i\log\sum_z e^{s_i(z)/(\rho d_i)},
       \qquad  P_\rho=\inf\sum_i L_{i,\rho}(s_i).
$$
This is the price by 22q and the two-norm description in 22r §5. Normalize as in [22s §1](the-real-product-and-the-canonical-hilbert-norms.md#1-the-real-problem) by making the sums of exponentials equal across gaps. The scalar changes at interior sites have a unique choice for this normalization, since they change the gap costs by consecutive differences. Use the distance
$$
               d_\infty(A,A')=\sup_{x\ne0}|\log A(x)-\log A'(x)|.
$$

**Theorem.** For any $\rho>0$ a unique normalized minimum exists in the uniform completion. It is split for discrete or trivial valuation. For $\rho\ge1$ and $0\le\epsilon\le\rho$, two feasible normalized systems each costing at most $P_\rho+\epsilon$ satisfy
$$
 \boxed{\quad
   \max_i\max\{d_\infty(A_i,A_i'),d_\infty(B_i,B_i')\}
                         \le C\big(\sqrt{\rho\epsilon}+\epsilon\big).
                  \quad}                                           \tag{1}
$$
The constant can depend on the fixed tensor, valuation and gaps, but is independent of $\rho,\epsilon$. A fixed smaller positive dilation may be absorbed into the original gaps.

## 2. Interpolating two split systems

A pair of split norms admits a common splitting basis by weighted pivot elimination on the identity. Interpolate the log weights linearly in such a basis, separately for each pair of corresponding norms in the two systems. The constraints along this path hold since in those bases they are linear inequalities on log weights. For each gap and every $k$, the top $k$ sum of its log singular values is convex along the path. In fact it is the maximum over $k$-minors of the identity in the two fixed bases of
$$
      \log|\det M_{J,I}|
          +\sum_{j\in J} b_j(t)-\sum_{l\in I} a_l(t),                \tag{2}
$$
where $b_j(t),a_l(t)$ are the varying log weights at the output and input. This follows by scaling to ordinary maximum norms in a Gauss field, or directly by weighted elimination. The entropy variational formula on decreasing probability vectors now gives convexity of the gap cost, as in 22s §2.

For the split-norm proof we allow $\epsilon\le2\rho$; the same bounds below hold with this fixed change of constant. This gives slack when approximating a completed norm whose error is exactly $\rho$. The endpoint lists $s_i$ in (1) are bounded in absolute value by $C_0\rho$. Indeed a fixed feasible system gives $P_\rho=O(\rho)$ as an upper bound. Normalization bounds each largest log stretch from above. Starting from the left scalar end, all prefix vectors have $A_i$ log norms at most $O(\rho)$, using contractivity at each step. Starting from the right, the fixed separating suffix functionals likewise have dual $B_i$ log norms bounded above. Hence relative to fixed bases the $A_i$ norms are bounded above and the $B_i$ norms below by factors $\exp(\pm O(\rho))$. The largest log stretch bound gives the other bounds. The interpolated systems stay within such bounds, since comparison to a fixed norm is preserved by interpolation using (2) at $k=1$ in each direction.

Fix one gap. Use $x,y,z$ for its sorted lists at the two ends and at the midpoint. Set $m=(x+y)/2$ and $L=L_{i,\rho}$. All the following differences are nonnegative, and
$$
       \big((L(x)+L(y))/2-L(m)\big)+\big(L(m)-L(z)\big)\le\epsilon .
$$
Indeed the midpoint is feasible and all other gaps have nonnegative midpoint deficits. Also $z$ is weakly majorized by $m$ by (2). The entries of $\nabla L$ on the relevant box are probabilities bounded below by a uniform positive constant. Its Hessian is their covariance form divided by $\rho d_i$, so it dominates $c/\rho$ times the squared Euclidean norm after subtracting the arithmetic mean. This gives
$$
      \|(x-y)^\circ\|+\|(m-z)^\circ\|\le C_1\sqrt{\rho\epsilon},
$$
where the circle subtracts that mean. For the second term use $\nabla L(z)\cdot(m-z)\ge0$ by the ordering and the partial sum inequalities. The removed means are controlled as well. In fact $|L(x)-L(y)|\le\epsilon$ by normalization, $|L(m)-L(z)|\le\epsilon$, and $L$ is one-Lipschitz in the maximum norm with unit response to a constant addition. Therefore
$$
       \|x-z\|_\infty+\|y-z\|_\infty
                      \le C_2(\sqrt{\rho\epsilon}+\epsilon).         \tag{3}
$$

## 3. Recovering the actual norms

In (2) choose maximizing minors at $t=1/2$ with **nested** row sets and nested column sets for $k=1,\ldots,\dim V_i$. One weighted largest-entry elimination gives such a list. Indeed on clearing the first pivot the remaining entries are bounded by its size in scaled coordinates. Subsequent pivots give the Smith sizes by integral operations, and each determinant on the chosen original rows and columns equals the product of those pivots up to sign and the scaling factors. This proves the claim at all $k$.

For each chosen minor the slope in (2) is bounded in absolute value by a constant times $\sqrt{\rho\epsilon}+\epsilon$. The affine function attains the top sum at the midpoint and is bounded above at the ends by the respective top sums. Use (3) at both ends. Subtract the slope for $k-1$ from that for $k$, starting at zero. This pairs one new output weight change with one new input weight change. We obtain
$$
           d_\infty(B_i,B_i')\le d_\infty(A_i,A_i')
                            +C_3(\sqrt{\rho\epsilon}+\epsilon).      \tag{4}
$$
Here the maximum absolute change of log weights in a common splitting basis is exactly the distance.

At site $i$ the largest feasible $A_{i+1}$ for fixed $B_i$ is the quotient $Q$ by the surjection
$$
       \bigoplus_b(V_i,B_i)\longrightarrow V_{i+1},\qquad
                   (x_b)\longmapsto\sum_b T_{i,b}x_b,
$$
using the maximum sum. It is split and is one-Lipschitz in $B_i$ for the displayed distance by the quotient formula. We use this for $0\le i<n$. Replacing $A_{i+1}$ by $Q$ leaves the other constraints intact and reduces each log singular value on that gap weakly. This monotonicity follows by factoring through a contraction, or by the dimension characterization of singular values in simultaneous splitting bases. The sum of the reductions is the log determinant ratio of $Q$ to $A_{i+1}$, at least $d_\infty(Q,A_{i+1})$ since $Q\ge A_{i+1}$. These new lists also have an $O(\rho)$ bound. Indeed the largest values did not increase and the prefix and suffix argument still applies. By the uniform positive gradient bound in §2 and near optimality,
$$
                  d_\infty(Q,A_{i+1})\le C_4\epsilon .
$$
Starting at $B_0=B'_0$ and alternating this estimate with (4) proves (1) for split norms.

## 4. Completion, field extension and products

The completion consists of uniform limits in log distance of split norms. They are genuine ultrametric norms equivalent to any fixed coordinate norm. We use only this completion. Log singular values are continuous there, since changing either norm by log distance $\delta$ changes each log singular value by at most $\delta$ by the same contraction bound. Constraints extend by continuity. Conversely any feasible family in the completion can be approximated by feasible split ones. First approximate and then slightly enlarge free outgoing norms and shrink free incoming norms, keeping the scalar ends fixed. Normalization is continuous in the gap costs. Hence the infimum is unchanged, and (1) passes to the completion. For fixed gaps any normalized minimizing sequence is Cauchy by (1), proving existence and uniqueness. In the discrete or trivial case the split minimum is already attained by 22q.

In particular the optimum incoming norm is the prefix quotient of §3, and dually the optimum outgoing norm is the maximum of the pullbacks of the following incoming norm over all symbols. The latter follows by replacing the outgoing norm by the smallest feasible one, using joint separation and the same determinant argument. These operations extend continuously from split norms.

Under an isometric field extension a split norm extends by its splitting basis. The result is independent of basis by the matrix inequalities for a norm-preserving change. This operation preserves log distances by simultaneous splitting and hence extends to the completion. Feasibility and the value are preserved. By [22q §7](an-intrinsic-price-on-the-whole-line.md#7-dense-values-and-field-extensions) the larger problem has the same infimum. Thus the optimizer on the larger field is exactly the extended one.

On independent tensors on the same line take the products of the two norms on each gap. A split product adds the log weights in paired bases. It is intrinsic by the same matrix inequalities and extends continuously to completed norms by the triangle inequality for changes in the two factors. The lists of log singular values on a gap add in pairs, so the exponential sums multiply and normalization persists. The price product of 22q proves optimality. For direct sums distinguished at all sites, use maximum sums on the hidden spaces. The lists concatenate and the exponential sums add. The same proof gives the canonical norms on the sum.

At trivial valuation a norm records an increasing flag by log size, including its levels. We have therefore proved that the normalized geometric pair of flags on a gap is intrinsic. In the notation of 22r the flags are $E_i$ with levels $-\ell_i$ and $F_i$ with levels $r_i$. Any common splitting basis gives the same weights on the associated double graded spaces, and these weights multiply under products.

## 5. Uniform comparison to the geometric flags at finite places

Now take $T$ over a number field and fix geometric splitting bases over that field at the gaps, chosen after normalization. At a finite place $v$, let $\widehat A_{i,\rho},\widehat B_{i,\rho}$ be the split norms in these bases with log weights $-\rho\ell_i,\rho r_i$. Denote the actual normalized minimizers at $v$ by $A_{i,\rho},B_{i,\rho}$. Then
$$
   \max_i\max\{d_\infty(A_{i,\rho},\widehat A_{i,\rho}),
              d_\infty(B_{i,\rho},\widehat B_{i,\rho})\}
                     =O_v(1) \qquad(\rho\ge1).                      \tag{5}
$$
At all but finitely many places there is equality of the norms for every $\rho>0$. Indeed by [22r §6](an-adelic-determinant-on-the-line.md#6-the-real-cut-estimate-and-conclusion) the displayed geometric bases give feasible norms of optimal cost there, and these are normalized.

For the bounded assertion we first note that the graded determinant infimum $C_v$ in 22r is attained even for the actual **real** weights. Round to lattice norms as in 22r §4. Use the fixed finite positive combination of rational objectives there, each separately bounded below and taking values on a discrete grid on lattice norms. A bounded sublevel of the combination permits only finitely many lists of these values, so a lattice minimum exists.

Lift one minimizing set of graded norms as in 22r §5. They are fixed norms on the blocks of equal $r_i$ on the outgoing side, and equal $\ell_i$ on the incoming side, multiplied by the respective geometric factors. Thus they lie at bounded log distance from the reference norms. They are feasible for all sufficiently large $\rho$. The cost is
$$
                   \rho H(T)+ C_v(T)+O_v(1/\rho).
$$
Indeed in the exterior calculation of 22r §5 the largest term at every strict break gives the exact answer for large $\rho$ by the ultrametric inequality. The log singular values differ from their geometric lists by $O_v(1)$ and the Taylor remainder is $O_v(1/\rho)$. Each individual gap cost differs from its reference cost by $O_v(1)$, so normalization only costs bounded scalar shifts of the norms.

By 22r (9) the normalized family is within $O_v(1/\rho)$ of optimal. Applying (1) proves (5) for large $\rho$. For a compact range of positive dilations use the sublevel bounds of §2. This also explains why the factor $\sqrt{\rho}$ in the stability estimate is suitable here.

**Scope.** These are paper proofs. The norms are intrinsic to the minimal chain and the given ordered placements. With dense values we assert attainment in the indicated completion. Estimate (5) is a bounded comparison. By itself it does not select a limiting metric on each nontrivial graded piece.
