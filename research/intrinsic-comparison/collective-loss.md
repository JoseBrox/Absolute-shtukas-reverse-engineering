# CP118-R. Collective rank loss survives on every infinitesimal array at two and three

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-118-small-primes-and-crossings.md) · [Single-phase proof](prime-balance.md) · [Conditional formula](harmonic-rank.md)

## 1. Unconditional theorem

Use the tensor product of planes with the three high lines, nonnegative weights of squared sum tending to one and maximum tending to zero. This includes the deterministic harmonic weights and their common random absolute version with convergence in probability. Let $R_p(a)$ denote the kernel dimension of addition of the three steps at fixed finite thresholds $a_1,a_2,a_3$ over characteristic $p$, divided by the packet dimension. Ties are negligible. Write $u_i=F(a_i)$ and $s=\sum_i u_i$, with $F$ the standard normal upper tail. Assume $s\le 1$. Then for $p=2,3$,
$$
            \liminf \mathbf E R_p(a)>(s-1)_+ .                  \tag{1}
$$
In particular the proposed [CP117-R (2)](harmonic-rank.md) conclusion **fails already in scalar dimension one** over both residue fields. The conditional implication there remains valid, with its hypothesis now refuted in those characteristics. At the balanced point $u_i=1/3$ the excess is greater than $0.012$ in characteristic two and greater than $10^{-51}$ in characteristic three. The latter is a very conservative positive bound.

This is a loss relative to dimension counting. Even at two it is **not yet** a proved difference from the rational kernel. Positive loss there too could cancel it exactly. No conclusion that the four-cut price diverges follows.

## 2. Comparing two lists without comparing determinants

Normalize the weights to squared sum one, rescaling the thresholds by a factor tending to one. Round the weights together as in [CP118-V §3](prime-balance.md), obtaining a normalized list on one progression with correlation at least $\rho_p$. Its maximum still tends to zero. Pass to any subsequence on which the correlation converges to $r\in[\rho_p,1]$. In each color's own word basis let $X$ denote the original signed score and $Y$ the rounded score on the **same word**. In the limit these are standard jointly normal with correlation $r$, by the product of cosines on each linear combination. No joint splitting of the three colors is used.

For any $b>0$, start with the rounded triple at $b,b,b$. Intersect each of its three inputs with the original input of that color. Restricting the kernel costs at most the sum of removed dimensions. By CP118-V (2),
$$
       \liminf R_p(a)\ \ge\
                F(3b)-\sum_i \Pr(Y\ge b,\ X<a_i).              \tag{2}
$$
Every removed fraction uses the same bivariate law regardless of characteristic. Bound the error using $Y=rX+\sqrt{1-r^2}Z$ with independent standard $Z$. If $A=\max(0,a_1,a_2,a_3)$ and $b>A$, it is at most $3 F((b-A)/d_p)$, also at $r=1$. Since **$3d_p<1$**, one can take $b$ so large that this is strictly less than $F(3b)$. For example take
$$
          b=\frac{A+d_p}{1-3d_p}+1.
$$
The second argument is then at least $3b+1$, and $F(x+1)\le e^{-x-1/2}F(x)$ for $x\ge0$ by translation of the density. This proves the claimed uniform positive excess. It survives the original averaging, by almost surely converging subsubsequences and boundedness.

At the boundary $s=1$ the same conclusion extends some distance into $s>1$ by continuity, since decreasing a threshold increases the kernel by at most the added fraction and never decreases it. No such claim is made for all $s>1$. For example, an opposite pair already filling the space forces equality with the dimension bound.

## 3. Explicit checks at the balanced point

Write $a=F^{-1}(1/3)$ so $0.430<a<0.431$. For $p=3$ take $b=5$. Here $d_3<0.300$ so $(5-a)/d_3>15.2$. Thus (2) is at least
$$
          F(15)-3F(15.2)\ge (1-3e^{-3}) F(15)>10^{-51}
$$
by $F(x)\ge x\phi(x)/(1+x^2)$ at $x>0$, from integration by parts.

For $p=2$ take $b=a$ and $\theta=\arccos r\le\arccos\rho_2<0.197$. Represent $X,Y$ as projections of the same standard two-dimensional Gaussian on axes making angle $\theta$. At radius at least $a$ the arcs cutting out $X\ge a$ and $Y\ge a$ differ in either direction by angular length at most $\theta$. Below $a$ they are empty. Consequently the right side of (2) is at least
$$
     F(1.293)-\frac{3(0.197)}{2\pi}\exp(-0.430^2/2)>0.012 .
$$
The [certificate](../../computations/CP-118/check.py) encloses these numbers with rational bounds. Both arguments are independent of any proposed variance construction. They share only the single-progression rank identity and the rounding estimate with CP118-V.

## 4. What survives as an arithmetic question

The phase law of [CP117-F](prime-phases.md) gives genuine fixed-prime limits for the harmonic packet. Write $r_p$ for the three-cut limits and $r_0$ for any common rational subsequential mean. For $s\le1$ the pair sums of thresholds are positive. [CP113-T](three-cut-cost.md) identifies the first-depth generator fraction with $r_p-r_0$. Thus $r_0\le\inf_p r_p$. Finiteness of the ordinary price requires
$$
          \sum_p(r_p-r_0)\log p<\infty,
          \qquad r_0=\inf_p r_p=\lim_{p\to\infty}r_p .
$$
Zero price requires equality at every prime and is equivalent to it by fixed-depth truncation. For example, a proof of rational minimality at the balanced point would now imply **positive** price, at least $0.012\log 2$, without any calculation at growing precision. The ordinary entropy allowance could still hold. Conversely a zero-price realization on these labels must keep nonminimal ranks over the rationals. A positive contribution from two small primes would not itself preclude a finite allowance.

Hence in [CP117-D](scalar-descent.md) the next task is to bound the actual **difference** and subsequent lengths in the reduced flags, allowing positive common deficits. The larger subspace minimum for all arrays cannot justify deletion of that remainder.
