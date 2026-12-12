# IR29 — Removing poles inside the summation intervals

BN-06. We sharpen [IR28](30-fixed-window.md) to three native weights. The determinant method is due to [Matsusaka](https://arxiv.org/abs/2611.36287v1) and [Bachmann](https://arxiv.org/abs/2612.09531v1). The point of this refinement is an exact cancellation. When the summation intervals reach a pole, subtracting its singular evaluation also removes the regular part that would otherwise be needed at that pole. The determinant then saves rank at primes substantially smaller than the largest endpoint denominator. We vary the multiplicities with the pole.

**Theorem.** Let $G$ be the set of primes $p>11$ for which at least one of $B_{p-5},B_{p-7},B_{p-9}$ is nonzero modulo $p$. Then

$$
 \liminf_{X\to\infty}\frac{\#\{p\le X:p\in G\}}{\pi(X)}
 \ \ge\ \frac{2357}{2683240}>\frac1{1140}.
 \tag{1}
$$

In particular at least one of $Z_{\mathcal A}(5),Z_{\mathcal A}(7),Z_{\mathcal A}(9)$ is nonzero, with $\mathcal A$ as in IR28 §5. On the [CB62.3](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) arithmetic inputs this is a positive lower prime density for $j^0_{p,k}=0$ at some $k\in\{4,6,8\}$. The single weight may depend on $p$. We do not obtain nonvanishing at any prescribed weight.

## 1. Data at a defining prime

Call a prime $p>11$ bad when $p\notin G$. Assume there are arbitrarily large bad primes $q$, since the other case is immediate. Use the jumps and interval function of IR28,

$$
 (x_i)=(1/6,1/5,1/4,1/3,2/5),\qquad
 (h_i)=(1,-3,2,3,-3),\qquad
 v(y)=\sum_{x_i<y} h_i .
$$

Write $d_i=1/x_i$, $S_p=\{1\le t<p:v(t/p)\ne0\}$, $w=3/20$. Then $|S_p|=wp+O(1)$. For every bad $p$ the weighted sums of $t^{-j}$ for $j=3,5,7,9$ vanish modulo $p$ by IR28 §1. The proof there applies verbatim to $s=5$, since $p>11$.

Set

$$
 (c_1,\ldots,c_5)=(1,1,9/10,3/4,2/3),\qquad
 \sigma(y)=\sum_{i=1}^5\mathbf1_{y\le c_i}\quad(0<y\le1),\qquad
 N=\int_0^1\sigma(y)\,dy=259/60 .
$$

For $D=|S_q|$ take the least integer $m$ with $\sum_i\lfloor c_i m\rfloor\ge D$. At each $1\le a\le m$ take multiplicity $s_a=\sigma(a/m)$, then decrease multiplicities by at most four units in total to make $\sum_a s_a=D$, retaining $s_a\ge1$. This is possible for large $q$ because the sum increases by at most five per step and $\sigma\ge2$. Thus $D=Nm+O(1)$ and $q=Nm/w+O(1)>6m$.

Use exactly the $D\times D$ rational matrix $K$ of IR28 (4) with these multiplicities. In particular its entries are computed from products
$F=E_{a,r}O_{b,l}$, where $E$ and $O$ are the even and odd bases of IR28 §2 and $r\le s_a$, $l\le s_b$. In the expansion $F=\sum_{u,k} C_{u,k}O_{u,k}$ the $C_{u,k}$ are the principal coefficients at $-u$. The simple-pole coefficients sum to zero. Since $r+l\le10$, the preceding four odd moments suffice for the reduction at $q$. The evaluation proof in IR28 §2 works for arbitrary positive multiplicities of total $D$. It gives

$$
 \det K\ne0,\qquad \log|\det K|\le C m\log m.
 \tag{2}
$$

## 2. Local denominator removal

Recall the scalings of IR28 §3. For $p>\sqrt{6m}$ put

$$
 I=\{1\le a\le m:a<p-m\},\qquad u_0=|I|,\qquad D_I=\sum_{a\in I}s_a .
$$

Multiply row $(a,r)$ and column $(a,r)$ by $p^r$ for $a\notin I$. Denote this diagonal matrix by $P$. The set $I$ is the initial segment of isolated poles. For $a\in I$ we have $a<p/2$. Exactly one singular evaluation occurs at $a$ for each $x_i<a/p$, with argument $-a+px_i$ and coefficient $-h_i$. Indeed the positive distances $z=|j-x|<a$ divisible by $p$ in IR28 (4) are precisely these $px_i$, with the two fifths possibly permuted. Their jumps coincide. Put

$$
 t_a=\#\{i:x_i<a/p\},\qquad T=\sum_{a\in I} t_a,\qquad
 H=PKP-\sum_{a\in I}\sum_{x_i<a/p}(-h_i)\,
 P E(-a+px_i)\,O(-a+px_i)^t P .
 \tag{3}
$$

Here $E(t),O(t)$ denote columns of all basis values. The proof of IR28 (6) shows that $H$ is integral at $p$. More explicitly, the polar part at $-a$ accounts for the nonintegral terms and the remaining Taylor coefficients at this isolated pole are integral. The other signed poles differ from it by units.

Define

$$
 C_p=\sum_{a\notin I}s_a(s_a+1)
        +2\sum_{a\in I}\sum_{j=1}^{\min(t_a,s_a)}(s_a-j+1).
 \tag{4}
$$

Expansion of the determinant by minors as in IR28 (7) gives

$$
 v_p(\det K)\ \ge\ -C_p+\big(D-T-\operatorname{rank}_{\mathbb F_p}\bar H\big)_+ .
 \tag{5}
$$

In fact at most $T$ of the rank-one terms can be selected. The two evaluation minors in any term use each row or column at most once, so their total denominator cost is bounded by the second sum in (4). The complementary minor of $H$ has size at least $D-T$, giving the rank saving. This argument includes the case $T>D$.

## 3. Cancellation at an isolated pole

For a bad prime $m<p\le q$ define the integer

$$
 B(p)=
 \begin{cases}
 (2m-p+1)/2,&m<p<2m,\\
 \#\{t\in S_p:t>m\},&p>2m.
 \end{cases}
$$

We claim

$$
 \operatorname{rank}_{\mathbb F_p} \bar H
             \le D-D_I+B(p).
 \tag{6}
$$

Only the $D_I$ isolated rows require attention. First suppose both row and column are isolated. For each integer $t\in S_p$ use the constant Laurent coefficient $\operatorname{ct}_t F$ of the reduced function at $t$, an ordinary value when regular. Since $t< p/2$ and $a,b<p/2$, the only possible poles here are $+a,+b$. Reduction of $K$ with its singular **principal parts** omitted gives in this entry

$$
     \sum_{t\in S_p}v(t/p)\operatorname{ct}_t F\pmod p.
 \tag{7}
$$

To see this, write $O_{u,k}=(t+u)^{-k}-(-1)^k(t-u)^{-k}$ in the partial fraction expansion. At $t=u$ omit the term whose denominator vanishes. This is precisely the constant coefficient rule. Shift the two sums as in IR28 §2. Now the shifted range can meet zero, where the term is likewise omitted. It lies strictly between $-p$ and $p$. The unshifted terms vanish after combining coefficients, by the four moment identities and the cancellation for $k=1$. At an endpoint $xp$ the zero terms correspond precisely to the singular distances, since a shifted integer can be a multiple of $p$ only when it is zero. Reflection and interchange of the fifths give (7).

The subtraction in (3) uses the **whole** evaluation. Once its principal part has been used in (7), the extra term modulo $p$ at $-a'$ is

$$
 h_i\operatorname{ct}_{-a'}F=-h_i\operatorname{ct}_{a'}F ,
$$

by oddness. This holds even when $a'$ is absent from the entry. Summed over the singular distances at $a'$ the correction is $-v(a'/p)\operatorname{ct}_{a'}F$. Therefore the isolated block of $\bar H$ is exactly

$$
 \left(\sum_{\substack{t\in S_p\\t>u_0}}
         v(t/p)E_{a,r}(t)O_{b,l}(t)\right)_{a,b\in I}.
 \tag{8}
$$

When $p>2m$ this proves (6).

For $m<p<2m$ consider also a column $(b,l)$ with $b\notin I$. On the isolated rows its reduction in $H$ is a scalar multiple of the restricted column $E(-b)$. Indeed differences of signed row and column poles are units. Terms at isolated poles, after subtracting their singular evaluations, are integral before the additional column factor $p^l$ and vanish after scaling. At $-b$ only the leading coefficient of order $l$ can survive the factor $p^l$ because all singular distances have valuation one. That coefficient is exactly $E_{a,r}(-b)$. The multiplier is independent of the row.

Now $p-m\le b\le m$ and $E(-b)=E(b)$. Up to sign these residues give only $(2m-p+1)/2$ evaluation columns. Every $t$ remaining in (8) belongs to this same range since $t\ge p-m$ and $t<p/2$. The isolated rows thus have rank at most $B(p)$ in the whole matrix. This proves (6).

## 4. The strictly positive excess

All $p\le\sqrt{6m}$ cost $o(m^2)$ in negative valuations weighted by $\log p$, by the coarse least-common-multiple bound of IR28 §3. For the other primes the prime number theorem in (4) gives

$$
 \sum_{p>\sqrt{6m}} C_p\log p \le (U+o(1))m^2,
 \quad
 U=\sum_{i=1}^5\left[
  2i(c_i+c_i^2/2)+\sum_{j=1}^{i}
  \frac{((d_j-1)c_i-1)_+^2}{d_j-1}\right]=\frac{19099}{360}.
 \tag{9}
$$

Indeed the $i$th layer at $a\le c_i m$ costs $2i$ for $p\le m+a$. Its additional cost at isolated primes is two for each $j\le i$ with $m+a<p<d_j a$. Integrating these interval lengths gives the stated expression.

By (2), (5), (6) and the product formula,

$$
 \sum_{\substack{m<p\le q\\p\ {\rm bad}}}
      (D_I-B(p)-T)\log p\le (U+o(1))m^2 .
 \tag{10}
$$

We retain the signed bound even where negative. To evaluate the corresponding sum over **all** primes in the interval, divide by $m^2$ and take $m\to\infty$. The prime number theorem gives the following limits.

* For $D_I$ each index $a$ contributes over $m+a<p\le q$. The limit is $N^2/w-N-A$ with $A=\int_0^1 y\sigma(y)\,dy=\tfrac12\sum c_i^2=13741/7200$.
* For $T$, sum the lengths of $m+a<p<d_i a$ for every $a$. The limit is $\sum_i(d_i-2)^2/(2(d_i-1))=149/40$.
* For $B(p)$, primes below $2m$ give $1/4$. Above $2m$ the count $|S_p|$ gives $N^2/(2w)-2w$. Subtract the part with $t\le m$. The indicator of support has jumps $e_i=(1,0,-1,1,-1)$, so this last part gives $\sum_i e_i(d_i-2)^2/(2d_i)=19/20$ by integrating $2m<p<d_i t$.

These integrations use $q>6m$ and the uniform $o(m)$ error in $\vartheta(y)=y+o(m)$ on bounded multiples of $m$. Rounding and the final deletions contribute $o(m^2)$ throughout. The excess over (9) is

$$
 \Delta=\frac{N^2}{2w}-N-A-\frac{149}{40}
          -\frac14+2w+\frac{19}{20}-U=\frac{2357}{21600}>0 .
$$

Each weight in (10) is at most $D$. Consequently
$\sum_{p\le q,\ p\in G}\log p\ge(\Delta w/N^2-o(1))q$. For general $X$, take the last bad prime up to $X$ and include all primes beyond it as in IR28. The prime number theorem and division by $\log X$ yield (1).

## 5. Checks and scope

The [checker](../../computations/CP-IR29/check_overlap.py) verifies the constants, (8) with the actual moments restored, the mixed columns and the rank bound on finite matrices. [CP-IR29](../../checkpoints/CP-IR29-overlapping-poles.md) gives the ranges and exact output. No actual prime with three simultaneous irregularities is required by these checks.

The theorem only tests whether the order is zero. In particular it does not bound the contribution of the other primes to [IR26](28-prime-order-statistic.md). That problem concerns high orders at many growing weights and allows the support to concentrate on a sparse set of primes.
