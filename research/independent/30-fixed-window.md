# IR28 — Positive lower prime density in a fixed window of unsmoothed orders

BN-06, IR26. The argument adapts the rational pole matrices of [H. Bachmann, arXiv:2612.09531v1, §§2–4](https://arxiv.org/html/2612.09531v1), following [T. Matsusaka, arXiv:2611.36287v1](https://arxiv.org/html/2611.36287v1). Bachmann's cubic test corresponds to $k=2$, outside the original weight interval. Here a combination of endpoints cancels that test. Estimating the denominators of the determinant by singular evaluations makes a shorter window possible. The other inputs are the prime number theorem, elementary Bernoulli polynomial identities, and [CB62.3](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) for the comparison with the actual orders. Write $B_n$ for the Bernoulli number with the convention $B_1=-1/2$. All density statements below use natural prime counting.

**Theorem.** For $s\ge7$ let $G_s$ consist of primes $p>2s+1$ for which at least one of the numbers $B_{p-5},B_{p-7},\ldots,B_{p-(2s-1)}$ is nonzero modulo $p$. Equivalently, on the arithmetic inputs of CB62, $j^0_{p,k}=0$ at some even $4\le k\le 2s-2$. Then

$$
\liminf_{X\to\infty}\frac{\#\{p\le X:p\in G_7\}}{\pi(X)}
\ \ge\ \frac{29}{4900}.
\tag{1}
$$

In particular at least one of $4,6,8,10,12$ occurs with upper prime density at least $29/24500$. Also

$$
\lim_{s\to\infty}\liminf_{X\to\infty}
\frac{\#\{p\le X:p\in G_s\}}{\pi(X)}\ \ge\ 1-\frac3{\sqrt{20}} .
\tag{2}
$$

All these statements involve the first digit. They do not bound the number of large orders at one prime on a growing band.

## 1. Three intervals

Set $w=3/20$. For $0<y<1$ put

$$
v(y)=\mathbf1_{(1/6,1/5)}(y)-2\mathbf1_{(1/5,1/4)}(y)+3\mathbf1_{(1/3,2/5)}(y).
$$

The jumps $h_x$ at $x=1/6,1/5,1/4,1/3,2/5$ are $1,-3,2,3,-3$ respectively. For primes $p>5$ the support $S_p=\{1\le t<p:v(t/p)\ne0\}$ has size $wp+O(1)$. Call $p>2s+1$ bad when $p\notin G_s$. For every bad prime and odd $3\le i\le 2s-1$,

$$
\sum_{t\in S_p}v(t/p)t^{-i}\equiv0\pmod p.
\tag{3}
$$

Indeed, use $t^{p-1-i}$ and the power sum formula at $\lfloor xp\rfloor$, with even index $n=p-i\in[2,p-3]$. Summing the interval endpoints gives

$$
-\frac1n\sum_x h_x B_n(\{px\})\pmod p .
$$

Here $\{y\}$ denotes the fractional part. All coefficients are $p$-integral by the Bernoulli recurrence. Reflection $B_n(1-y)=B_n(y)$ and the equal jumps at the two fifths representatives give the same sum with $x$ in place of $\{px\}$. By the distribution formula $\sum_{j=0}^{d-1}B_n(j/d)=d^{1-n}B_n$, the factors multiplying $B_n$ in $B_n(1/6),B_n(1/5)+B_n(2/5),B_n(1/4),B_n(1/3)$ reduce to

$$
\frac{6^i-3^i-2^i+1}2,\quad\frac{5^i-1}2,\quad
\frac{4^i-2^i}2,\quad\frac{3^i-1}2.
$$

For $i=3$ the weighted sum is $91-3\cdot62+2\cdot28+3\cdot13=0$. For $i\ge5$ badness gives (3).

## 2. A determinant nonzero at its defining prime

Fix $s\ge7$ and an arbitrarily large bad prime $q$. If there are only finitely many bad primes both assertions are immediate. Put $D=|S_q|$, $m=\lceil D/s\rceil$, $s_a=s$ for $1\le a<m$ and $s_m=D-s(m-1)$. Then $D=sm+O_s(1)$ and $q=sm/w+O_s(1)>6m$. For a row $(a,r)$ and a column $(b,l)$, with $1\le r\le s_a$ and $1\le l\le s_b$, use

$$
E_{a,r}(t)=(t+a)^{-r}+(-1)^r(t-a)^{-r},\qquad
O_{b,l}(t)=(t+b)^{-l}-(-1)^l(t-b)^{-l}.
$$

Every product $F=E_{a,r}O_{b,l}$ is odd and has a unique expansion $F=\sum_{u,i} c_{u,i} O_{u,i}$ with $u\in\{a,b\}$, $1\le i\le r+l$. The coefficients are those of the principal parts at $-u$. Its decay gives $\sum_u c_{u,1}=0$. Define a rational $D\times D$ matrix $K$ by

$$
K_{(a,r),(b,l)}=-\sum_{u,i} c_{u,i}\sum_x h_x
       \sum_{j\in\mathbb Z,\ |j-x|<u}|j-x|^{-i}.
\tag{4}
$$

For every bad $p>6m$,

$$
K\equiv\sum_{t\in S_p}v(t/p)\,E(t)O(t)^T\pmod p,
\tag{5}
$$

where $E(t),O(t)$ are the two columns of function values. Indeed shifts $t\mapsto t\pm u$ give the unshifted contribution $(1-(-1)^i)\sum_{t\in S_p}v(t/p)t^{-i}$. This vanishes after summation by (3) and the simple-pole cancellation. At an endpoint $xp$ the upper-end change from the positive shift consists of $xp<n<xp+u$ with coefficient $1$, and the negative shift gives $xp-u<n<xp$ with coefficient $(-1)^i$. Modulo $p$ these terms equal $|n-xp|^{-i}$. Their sum uses the inner sum of (4) at $\{xp\}$, equal after summing endpoints to that at $x$ by the change $j\mapsto 1-j$ under reflection and the equal fifths jumps. The net sign for an endpoint is $-h_x$. This proves (5). The same proof applies to any prefix with $a,b\le u_0$ when $6u_0<p$.

At $p=q$ both square evaluation matrices in (5) are invertible. A relation gives an even or an odd function vanishing on $S_q$ and on $-S_q$, hence on $2D$ distinct points. Its numerator after multiplication by $\prod_a(t^2-a^2)^{s_a}$ has degree less than $2D$. It is zero and all coefficients vanish by the principal parts. The support values $1,-2,3$ are units. Thus $\det K\ne0$. At the real place all entries are $O_s(m)$ by (4), since distinct signed poles have distance at least one and $|j-x|\ge1/6$. Consequently $\log|\det K|\le O_s(m\log m)$.

## 3. Large denominator primes contribute through evaluations

We work directly with the rational determinant. Below $v_p(p)=1$. Write $L(H)=\operatorname{lcm}(1,\ldots,H)$. A coarse bound is that multiplying row $(a,r)$ by $L(\max(m+a,6a))^r$ and the analogous column by $L(\max(m+b,6b))^l$ clears each entry. For two distinct signed poles with difference $d$, the coefficient of order $i$ at the row pole is an integer times $d^{-(r+l-i)}$ with $i\le r$. The row supplies $i$ powers for the corresponding endpoint denominators and $r-i$ powers for $d$, and the column supplies $l$ powers for $d$. For a coincident pole the two factors supply the whole order. This proves the coarse bound. In particular primes $p\le\sqrt{6m}$ cost $O_s(m^{3/2}\log m)=o_s(m^2)$ in the negative valuations times $\log p$.

For $p>\sqrt{6m}$ first scale the row by $p^r$ if $p\le m+a$, and the column analogously. Call $a$ isolated at $p$ if $p>m+a$. At a nonisolated pole these scalings suffice by the same coefficient argument, since all endpoint denominators and pole differences are at most $6m<p^2$. If a difference is divisible by $p$ both indices are nonisolated. At an isolated pole $-a$ the only possible negative terms are those with $z=|j-x|<a$ and $v_p(z)=1$. For each such term

$$
\sum_i c_{a,i}z^{-i}\equiv E_{a',r}(-a+z)O_{b',l}(-a+z)
                  \pmod{\mathbb Z_p}
\tag{6}
$$

for the entry with functions indexed by $a',b'$. Indeed the entire regular part at $-a$ has integral Taylor coefficients because every other signed pole is separated by a $p$-unit. This also applies if $a$ is absent from the entry. Multiplying by the row and column scalings preserves (6). Thus the scaled matrix is a $p$-integral matrix plus the rank-one matrices of these evaluations multiplied by $-h_x$.

For each isolated $a$, let $t_a$ be the number of such terms. In the determinant expansion selecting $e_a$ evaluations there can cost at most $2\sum_{j=0}^{\min(e_a,s)-1}(s-j)$ in negative valuation. To see it, expand the determinant of the sum of an integral matrix and rank-one matrices by minors. A term selecting a subset of evaluations is a product of an integral complementary minor and two minors of the corresponding evaluation columns. Each column at $a$ is integral outside the rows indexed by $a$ and has valuation at least $-r$ in row $(a,r)$. Distinct rows in the minor allow use of each $r$ at most once. Apply this argument to both minors. In particular the total extra cost is at most

$$
2\sum_{a\text{ isolated}}\sum_{j=0}^{\min(t_a,s)-1}(s-j).
\tag{7}
$$

For large $m$ the isolated primes satisfy $p>m+a\ge 2a$ and $p>5$. Each reduced endpoint denominator $d$ gives $|dj-dx|=v p$ with $1\le v<d/2$ coprime to $d$. For $d=3,4,6$ only $v=1$ occurs, with one sign possible. For $d=5$ each of $v=1,2$ has one of the two signs at exactly one of the endpoints $1/5,2/5$. Hence

$$
t_a=\#\{d\in\mathcal B:p<da\},\qquad
 \mathcal B=(6,5,4,3,5/2)
\tag{8}
$$

in the displayed decreasing order.

The row and column scalings cost at most $s(s+1)\sum_{a\le m}\vartheta(m+a)$ in weighted valuations. For the $j$th term $d_j$ in (8), numbered from zero, the primes charged by (7) satisfy $m+a<p<d_j a$. By the prime number theorem the sum of the negative allowances just derived is at most $(U_s+o_s(1))m^2$, where

$$
U_s=\frac32s(s+1)+\sum_{j=0}^4(s-j)\frac{(d_j-2)^2}{d_j-1}.
\tag{9}
$$

Here $2\int_0^1((d_j-1)y-1)_+\,dy=(d_j-2)^2/(d_j-1)$. The use of $s$ for the last, possibly smaller group only enlarges the bound.

## 4. Simultaneous rank savings and prime density

At a bad prime $p>6m$, (5) gives $v_p(\det K)\ge D-wp-O(1)$ by rank reduction. At bad primes $4m<p<6m$ one can add a saving to the negative allowance (7). Write $R=\sum_a t_a$, so $R=m-p/6+(m-p/5)_++O(1)$ by (8). All indices are isolated here. If $H$ is the integral remainder after removing the $R$ evaluations in (6), the leading block of $K$ through $a\le\lfloor p/6\rfloor$ is integral and has rank at most $wp+O(1)$ modulo $p$ by the restricted form of (5). Subtracting the evaluations changes this block by an integral matrix of rational rank at most $R$, hence of rank at most $R$ modulo $p$. Adding back the remaining rows and columns gives

$$
\operatorname{rank}_{\mathbb F_p}(H\bmod p)
 \le wp+R+2s(m-p/6)+O_s(1).
$$

In every term of the minors expansion for (7), the complementary minor of $H$ has size at least $D-R$, hence valuation at least $D-R-\operatorname{rank}(H\bmod p)$. The resulting additional saving in $v_p(\det K)$ is $m f_s(p/m)-O_s(1)$ with

$$
f_s(x)=
 \begin{cases}
 (s/3-w)x-s-2(1-x/6+(1-x/5)_+), &4\le x\le6,\\
 s-wx, &6\le x\le s/w,\\
 0, &\text{otherwise}.
 \end{cases}
$$

The two formulas agree at 6 and the function is nonnegative for $s\ge7$. By the product formula for the nonzero rational determinant,

$$
m\sum_{p\text{ bad}} f_s(p/m)\log p\le(U_s+o_s(1))m^2 .
\tag{10}
$$

For $s=7$, $U_7=1936/15$. The integral of $f_7$ on $[4,6]$ is $209/30$, and on $[6,7/w]$ it is $3721/30$. Their sum exceeds $U_7$ by $29/15$. Applying the prime number theorem to the full sum and using $f_7\le7$ gives

$$
\sum_{p\le q,\ p\in G_7}\log p\ge (29/105-o(1))m
       =(29/4900-o(1))q.
$$

The replacement of $sm/w$ by $q$ costs $O_s(\log m)$ in the prime sums. This applies at every sufficiently large bad $q$. For general $X$ use the largest bad prime $q\le X$. Every subsequent prime to $X$ is good, and the prime number theorem gives the same lower proportion. This proves (1).

For (2), discard the part $4\le p/m<6$ in (10). With $B(X)=\sum_{p\le X,\ p\text{ bad}}\log p$ and $q$ bad, put $b=B(q)-B(6m)$. Among all subsets of primes up to $q$ of log mass $b$, the weighted cost $\sum (q-p)\log p$ is at least $b^2/2-o(q^2)$. Indeed integrate over $0\le u\le b$ the bound $b-(\vartheta(q)-\vartheta(q-u))\ge b-u-o(q)$ for the mass below $q-u$, truncating the integration at $q$ if needed. Therefore $w b^2/2\le (U_s+o_s(1))m^2$. Since $B(6m)\le6m+o(m)$ and $q=sm/w+O_s(1)$,

$$
\limsup_{X\to\infty}\frac{B(X)}X
 \le \frac{6w+\sqrt{2wU_s}}s .
$$

Again it is enough to take bad $q$ since $B(X)$ is constant until the next bad prime. The right side tends to $\sqrt{3w}=3/\sqrt{20}$ as $s$ grows. The lower bounds for the log masses of good primes imply the corresponding lower bounds for counting primes by dividing by $\log X$ and using the prime number theorem.

The comparison uses $p>2s+1$, so $k<p-1$ and the tame branch is nontrivial. The assertions control the existence of a single primitive weight in a fixed window on a positive proportion of primes. They do not ensure many such weights at any one prime, or the weighted tail required in IR26.1 or AP129.

## 5. Arithmetic scope and finite checks

In the notation of Matsusaka, Theorem 1.1 and §1, let
$\mathcal A=(\prod_p\mathbb F_p)/(\bigoplus_p\mathbb F_p)$ and
$Z_{\mathcal A}(i)=(B_{p-i}/i\bmod p)_p$, omitting the finite initial range. Formula (1) implies that at least one of $Z_{\mathcal A}(5),Z_{\mathcal A}(7),Z_{\mathcal A}(9),Z_{\mathcal A}(11),Z_{\mathcal A}(13)$ is nonzero. This is a disjunction, with no specified first nonvanishing index.

The [exact checker](../../computations/CP-IR28/check_window.py) includes the omitted moment terms when checking (5) at arbitrary small primes. Thus its verification of the full-rank evaluation matrices does not assume the simultaneous irregularities exist. See [CP-IR28](../../checkpoints/CP-IR28-fixed-window.md) for the ranges and output.
