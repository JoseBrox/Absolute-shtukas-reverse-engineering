# CP115-A. Uniform modulus ranges from the strict gap

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-115-strict-harmonic-gap.md) · [Proof of the gap](strict-tail.md) · [Rational certificate](../../computations/CP-115/check.py)

For the original harmonic geometry, use one cut per balanced arm on one common packet as in [CP113-T](three-cut-cost.md). The **ordinary** successive price test [CP111-R (3)](replicated-degree.md) holds as follows, without coefficient bounds.

| Domain | Certified simultaneous range |
| --- | --- |
| Three differently colored rows, all thresholds | $\log M\le 19.5$, in particular every $M\le294\,000\,000$ |
| High case with arbitrary repetitions | Same range |
| Arbitrary repetitions, all thresholds | Every $M\le25$ |
| Three differently colored rows, all three upper cutoffs one standard deviation | $\log M\le1130$ |
| Arbitrary repetitions at those same cutoffs | $\log M\le282$ |

These are single composite-modulus budgets. The strict improvement of the first logarithmic constant to $19.5$ uses CP115-D. For comparison, simply using the old reflection tail and subtracting the elementary rational lower bound gives a ratio below $19.5$ at three equal row ranks $1/3$. The full all-prime inequality on these harmonic triples is open.

## 1. Generator budget

Use low standardized cutoffs $a_i$, after dualization if necessary, with all pair sums positive. Write $u_i=F(a_i)$, $s=\sum a_i$, $q=\sum u_i$, $H$ for binary entropy in nats and
$$
      B=\inf_{0<t<1} B_t(a),\qquad G=B-(q-1)_+ .
$$
Here $B_t$ is [CP115-D (1)](strict-tail.md). In particular $B\le F(s)$. By that theorem and the rational relation bound from dimension alone,
$$
     \limsup\mathbb E\,g(T)/b \le G.
$$
We will prove
$$
    0\le G<1/10,\qquad
    19.5\,G\le\sum_i H(u_i),\qquad
    3.25\,G\le\min_i H(u_i).                                   \tag{1}
$$
All elementary numerical inequalities in §§1–3 are bounded by rational intervals in the accompanying certificate. No numerical optimization is assumed.

Put $z=F^{-1}$ and $x_0=z(1/3)$, $s_0=3x_0$. With each pair sum positive, averaging any pair of cutoffs cannot increase the sum of their tails. Indeed the derivative of $F(c+y)+F(c-y)$ in $y\ge0$ is nonnegative when $c>0$. Repeatedly average the extreme pair to get $q\ge3F(s/3)$. Therefore
$$
     G\le F(s)-[3F(s/3)-1]_+\le F(s_0)<0.1.
$$
The middle expression increases up to $s_0$ and decreases thereafter by differentiation. Since $|a_i|<s$ we have $\min(u_i,1-u_i)\ge F(s)\ge G$. Concavity gives $H(u_i)\ge H(G)\ge 10H(1/10)G>3.25G$ for $G>0$.

## 2. Three nonnegative cutoffs

Put $C=9/4$, $d=\log2-C/\phi(x_0)$ and $H_0=H(1/3)$. For $0<u\le1/2$,
$$
        H(u)\ge H_0+d(u-1/3)-C(z(u)-x_0).                     \tag{2}
$$
To verify this tangent bound, the sign of the second derivative of $H+Cz$ is the sign of $C x u(1-u)/\phi(x)^2-1$ where $x=z(u)$. The ratio $xF(x)(1-F(x))/\phi(x)^2$ increases strictly with $x>0$. Its log derivative exceeds $1/x+2x-\phi(x)/F(x)>0$ by the lower Mills bound $F(x)>\phi(x)x/(1+x^2)$, obtained by integration by parts. The second derivative is positive at $1/3$. Thus the difference from the tangent is nonnegative on the convex part, and its minimum on the remaining concave part is at an endpoint. Check (2) at $1/2$ to finish.

Let $K=19.5$. For $s\le0.5$, the first bound of §1 gives $G<0.008$ and each $u_i\ge F(0.5)>0.30$. For $s\ge1.8$, $\sum H(u_i)\ge 2(\log2)q\ge6(\log2)F(s/3)>K F(s)$. Check the last comparison at $1.8$ and use the increase of $F(s/3)/F(s)$, since the Gaussian hazard $\phi/F$ is increasing (differentiate and use $xF(x)<\phi(x)$ for $x>0$).

In the remaining interval define
$$
        D(s)=3H_0-C(s-s_0)-K F(s).
$$
By (2) the margin $\sum H(u_i)-KG$ is at least
$$
        D(s)+d(q-1)+K(q-1)_+ + K(F(s)-B).                      \tag{3}
$$
Here $-5.50<d<-5.49$, so the middle two terms together are nonnegative. On $[s_0,1.8]$ the function $D$ is concave, with $D(s_0)>-0.0044$ and both $D(1.32),D(1.8)>0$. For $0.5\le s\le s_0$ we have $q-1\ge\phi(x_0)(s_0-s)$ by the preceding averaging inequality. Therefore the first three terms in (3) are at least
$$
      D(s_0)+[C+(K+d)\phi(x_0)-K\phi(0.5)]\,(s_0-s)
       \ >\ -0.0044+0.45(s_0-s).
$$
This suffices outside $1.26<s<1.32$, and the shortfall anywhere left is at most $0.0044$.

If a pair sum $m$ in the remaining region is at most $0.5$, then
$$
 q\ge 2F(m/2)+F(1.32-m)\ge2F(0.25)+F(0.82)>1.008
$$
by differentiation. To use this on the left of $s_0$, note that $D$ is increasing from $1.26$ to $1.32$ and $D(1.26)>-0.05$. Hence $(K+d)(q-1)$ more than pays the possible shortfall on that whole interval.

Finally suppose all pair sums exceed $0.5$. Use CP115-D with $t=0.02$. We have $0.16<\lambda<0.17$, $\sqrt{vt}<0.16$ and $s/\sqrt{1-\lambda t}<1.33$. The gain in the first term over the old tail is at least
$$
          1.26\,(0.16)(0.02)\phi(1.33)/2>0.00033 .
$$
The total correction for the three pairs is at most
$$
     \frac{3(0.16)\phi(3.125)}{(3.125)^2\sqrt{2\pi(0.98)}}<0.000061
$$
by $\phi(x)-xF(x)\le\phi(x)/x^2$ for $x>0$. Thus $K(F(s)-B)>0.0044$ in (3), proving the claim.

## 3. One negative cutoff

There can be only one. Use the older bound $G_0=F(s)-(q-1)_+$. For $q>1$ increase the largest cutoff until $q=1$. This decreases its entropy and increases $G_0$ since $\phi(a_i)\ge\phi(s)$. The other two probabilities sum to less than one by the pair-sum condition. For $q<1$ decrease the negative cutoff until $q=1$. This decreases its entropy and increases $G_0$ as well. The final pair sums stay positive since the third probability is positive. Thus we need only check the simplex with probabilities $(1-p,py,p(1-y))$, $0<p\le1/2$, $0<y\le1/2$.

Now $s=z(py)+z(p(1-y))-z(p)$. Log concavity of $F$ by the hazard calculation gives $F(s)\le p y(1-y)$ by adding the two nonnegative increments from $z(p)$. The entropy sum is at least $2H(p)$ by concavity. If $p\le0.2$ use $8H(0.2)/0.2>K$ and the decrease of $H(p)/p$. If $y\le0.15$ use $4\log 2/(0.15\cdot0.85)>K$.

On the remaining rectangle the entropy sum increases in both $p$ and $y$. So does $F(s)$. For the latter, $z$ is convex decreasing on $(0,1/2]$, and
$$
 \partial_p s=y z'(py)+(1-y)z'(p(1-y))-z'(p)\le0 .
$$
For each of the $6\cdot7=42$ rectangles of side $1/20$, use the entropy at the lower corner and the Gaussian tail at the upper corner. [The rational check](../../computations/CP-115/check.py) proves the resulting ratio exceeds $19.5$ in every case. This finishes (1).

## 4. A smaller multiplicity for repeated low rows

Use the notation of [CP113-T §§2–3](three-cut-cost.md). For $n$ initial rows of three colors, after completion and removal of dependent scalar columns let $V_i$ be the prefix span in the row index space and $W_j$ the coordinate space of color $j$. For a low triple let $k$ count the positions where $v_i\in V_{i-1}+W_j$ for every $j$. We sharpen [CP114-R (4)](reflected-cuts.md) to
$$
             X_M\le X_{\rm sp}+(n+k)g(T)\log M.                \tag{4}
$$
Here $X_M$ is total truncated log index and $X_{\rm sp}$ the full log index in the split problem.

At a prime $p$ use the local splitting proved in CP114-R §3. Only a summand of rank $3d$, $d=\dim_{\mathbf F_p}T/pT$, changes. It is the rational direct sum of three single-color blocks of dimension $d$ with a possibly larger ambient lattice $L$. In rational coordinates the state after $i$ columns has components $(V_i+W_j)\otimes E_j$ on the three blocks $E_j$. Call a color active at a position if its scalar span increases. Let $h_i$ be the number of active colors. The primitive quotient of the new state by the preceding state on this summand is free of rank $h_i d$.

If $h_i>0$, project onto one active block $j$, using the **projected** lattice $P_j L$ there. The primitive quotient maps to the corresponding single-block primitive quotient, of rank $d$. It need not surject. Its image does contain the projected column, which has full rank there since the block is active and $L$ projects onto $P_j L$. Thus on dividing by the column the image is a subgroup of the single-block index group. The kernel is a quotient of the rank $(h_i-1)d$ kernel before dividing, since the denominator maps onto its projected denominator. The single-block index order agrees with its split value, as a scalar map repeated $d$ times is independent of the chosen block lattice. At depth $v_p(M)$ the truncated length of the actual index is bounded by the full split length plus $(h_i-1)d\,v_p(M)$. If $h_i=0$ the charge is zero.

Since $\sum h_i=2n$ and exactly $k$ positions have no active color, $\sum(h_i-1)_+=n+k$. Summing over primes proves (4). The sharper CP113-T (3) still applies without repetitions and in the high case, and the zero-excess result when $k=0$ is retained.

## 5. Paying for the columns

In the high case and for three differently colored rows use CP113-T (3) and $k\le\min n_i$ where $n_i$ are the color counts. Then $kG\log M$ is paid by $\sum n_iH(u_i)$ for $\log M\le19.5$ by (1). For arbitrary low repetitions use (4). Each group of three, one of each color, pays $19.5G$ and each remaining row pays $3.25G$. Taking $k$ such groups gives at least $(n+k)3.25G$. This covers $M\le25$. The split part uses no starting entropy by [CP113-G §2](moving-arms.md). The argument is pointwise in the conditional limiting Gaussian thresholds and extends by averaging and entropy concavity to independent shifts in the uniform ranges. Negating the high thresholds complements the probabilities and preserves entropy. Split and boundary regions use CP113-G directly.

For the special cutoffs $a_i=1$ use $t=0.24$. Then the first term of CP115-D (1) is below $F(3.059)$ and the correction is below $3(0.555)\phi(3.6)/(3.6^2\sqrt{2\pi(0.76)})$. Their sum is below $0.00116$, while $H(F(1))>0.437$. This suffices for $\log M\le1130$ on three differently colored rows. Since $k\le n/3$, (4) gives $\log M\le282$ with any repetitions. Nothing here bounds a growing prime sum by taking $M$ to infinity in the same budget.
