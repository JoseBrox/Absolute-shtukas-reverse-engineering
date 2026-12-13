# IR33 — Many primitive cyclotomic weights at almost every prime

BN-06. For $p>K+1$ write

$$
b_p(K)=\#\{4\le k\le K:\ k\text{ even},\ B_{p-1-k}\not\equiv0\bmod p\}.
$$

By [CB62.3](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) this counts $j^0_{p,k}=0$ at the original even weights. The Bernoulli bounds below are unconditional. They adapt the determinant method of [Matsusaka](https://arxiv.org/abs/2611.36287v1) and the rational pole matrices of [Bachmann, §§2–4](https://arxiv.org/html/2612.09531v1). See [IR28](30-fixed-window.md) and [IR29](31-overlapping-poles.md) for the fixed windows. The key steps here are disjoint row and column poles, many interval weights on the columns, and **full column rank over the rationals** by simultaneous interpolation and a difference equation. The last step works independently of the Bernoulli values at every prime.

**Theorem.** Suppose $K=K(X)$ is integral, $K\to\infty$ and $K\le X-2$. Let $L=L(X)\to\infty$ be an integer with $L^2\le K$ and $L^3\le X$. Put

$$
\mathcal E=\sqrt{\frac{\log(2L)}{L}}+
             \left(\frac{L^2}K+\frac{L^3}X\right)\log(2L).
$$

Then with an absolute constant,

$$
\boxed{\quad\sum_{\substack{X\le p\le2X\\ b_p(K)\le L/8}}
                     \log p\ \ll X\mathcal E .\quad}
 \tag{1}
$$

In fact the estimate holds on a longer interval given in §5. It is interesting when $\mathcal E$ is small.

* If $B=o(\min(\sqrt{K/\log K},(X/\log X)^{1/3}))$, then $b_p(K)>B$ at all but $o(X/\log X)$ primes of the interval. Take $L$ tending to infinity between $8B$ and the scale inside the minimum, with ratio to that scale tending to zero.
* For $K\asymp X^\gamma$, $0<\gamma<1$, put $\sigma=\min(\gamma/2,1/3)$. Fix $0<\epsilon<\sigma$. The number of primes with $b_p(K)\le (2X)^{\sigma-\epsilon}$ is $O(X^{1-c})$ for some $c>0$. Indeed take $L=\lceil 8(2X)^{\sigma-\epsilon}\rceil$ and use (1), with for example $c=\min((\sigma-\epsilon)/2,2\epsilon)$. Consequently the primes with $b_p(\lfloor p^\gamma\rfloor)\le p^{\sigma-\epsilon}$ have convergent reciprocal sum, by dyadic summation with $K=\lfloor X^\gamma\rfloor$.
* At $X\asymp\sqrt H$, $K\asymp H^{1/5}$ this supplies at least $H^{1/10-\epsilon}$ primitive positions on the original weight interval for all but $O(X^{1-c_\epsilon})$ primes in $[X,2X]$ for every fixed sufficiently small $\epsilon>0$. The positions may vary across primes. In particular this still permits many high orders at the same prime, as well as concentration of the support on exceptional primes.

## 1. Parameters and interval weights

Take

$$
s=\min(K,\lfloor X/L\rfloor),\qquad n=\lceil 8X/s\rceil,\qquad
 D=ns,\qquad Z=\lceil\sqrt{L\log(2L)}\rceil,
$$

$$
m'=\lceil n/Z\rceil,\quad m=m'+n,\qquad
 h=\left\lfloor D/(2Lm')\right\rfloor,\quad N=hm',\quad D'=LN .
 \tag{2}
$$

Then $s\ge L^2$, $n\ge8L$, $D=(8+o(1))X$, $m\asymp n$, $m'\asymp n/Z$, $h\asymp sZ/L=o(s)$, and $D'=(4+o(1))X$. We have $(4L+2)m=o(X)$.

Use the $L$ odd numbers $d=3,5,\ldots,2L+1$. Off its endpoints the weight on $0<y<1/2$ is

$$
v_d(y)=\mathbf1_{\{dy\}>1/2}
$$

where braces denote fractional part. Its odd reflection about $1/2$ on the full unit interval is given by

$$
v_d(y)=\lfloor 2dy\rfloor-2\lfloor dy\rfloor-\lfloor 2y\rfloor .
 \tag{3}
$$

The jumps $h_{d,x}$ on the first half are $(-1)^{j+1}$ at $x=j/(2d)$ for $1\le j<d$. Since $d$ is odd, $v_d$ vanishes near $1/2$. For any prime $p>4L+2$, multiplication by $p$ modulo $2d$ up to sign permutes these endpoints with their jumps. In particular the folded fractional parts $\min(\{px\},1-\{px\})$ yield the same list with the same weights.

## 2. A rectangular rational matrix

Use the row labels $(a,r)$ with $m'<a\le m$, $1\le r\le s$ and the column labels $(b,l,d)$ with $1\le b\le m'$, $1\le l\le h$ and the above $d$. Thus there are $D$ rows and $D'$ columns. Use the parity bases

$$
E_{a,r}(t)=(t+a)^{-r}+(-1)^r(t-a)^{-r},\qquad
 O_{b,l}(t)=(t+b)^{-l}-(-1)^l(t-b)^{-l}.
 \tag{4}
$$

Expand $E_{a,r}O_{b,l}=\sum_{u,i} c_{u,i} O_{u,i}$ by the principal parts at $-u$, where $u\in\{a,b\}$. Oddness determines the positive poles. The two sets of centers are disjoint, so $1\le i\le s$ for large parameters. The sum $\sum_u c_{u,1}$ vanishes by decay at infinity. Form the rational matrix

$$
A_{(a,r),(b,l,d)}=-\sum_{u,i} c_{u,i}\sum_{0<x<1/2} h_{d,x}
                 \sum_{j\in\mathbb Z,\ |j-x|<u}|j-x|^{-i}.
 \tag{5}
$$

Only jump points contribute. Put $P_0=\max(s+1,(4L+2)m)$, and $T_p=\{1\le t<p/2:v_d(t/p)\ne0\text{ for some }d\}$. For every prime $p>P_0$ all entries are $p$-integral. Shifting the partial fractions as in Bachmann's Lemma 2 gives the identity modulo $p$

$$
A_{(a,r),(b,l,d)}
 =\sum_{t\in T_p}v_d(t/p) E_{a,r}(t)O_{b,l}(t)
      -2\sum_{\substack{3\le i\le s\\i\text{ odd}}}
           \left(\sum_u c_{u,i}\right) H_{p,d,i},
\qquad
 H_{p,d,i}=\sum_{t\in T_p}v_d(t/p)t^{-i}.
 \tag{6}
$$

Indeed shifting by $\pm u$ contributes at each endpoint $xp$ the upper and lower terms with $|j-xp|<u$, which modulo $p$ combine to $|j-xp|^{-i}$ weighted by $-h_{d,x}$. Folding the fractional parts and permuting the jumps gives (5). The unshifted interval sum has multiplier $1-(-1)^i$ and its simple-pole term cancels. All shifts stay strictly between $0$ and $p$ since the first $1/(4L+2)$ is inactive.

For odd $3\le i\le s$, Faulhaber's formula at $w=p-i$ gives $H_{p,d,i}\equiv-\sum_x h_{d,x}B_w(\{px\})/w$. The index $w$ is even with $2\le w\le p-3$, so reflection and permutation replace $\{px\}$ by $x$. Doubling by reflection and using (3) and $\sum_{j=0}^{e-1}B_w(j/e)=e^{1-w}B_w$ gives

$$
2 H_{p,d,i}\equiv (2^i-2)(1-d^i) B_w/w\pmod p.
$$

For each odd $i$ the matrix $(\sum_u c_{u,i})$ is the same in every column block $d$. Multiplication by $H_{p,d,i}$ in that block therefore gives rank at most $N$ across all blocks together. At most $1+b_p(s)$ indices contribute, the extra one allowing $i=3$. Hence

$$
\operatorname{rank}_{\mathbb F_p}(A\bmod p)
                  \le (p-1)/2+(1+b_p(s))N .
 \tag{7}
$$

## 3. Rational rank by interpolation of the pole expansions

We prove a criterion that does not require the asymptotic choice (2). Take positive integers $n,s,m',h,L$ and the same pole sets and weights, with $m=m'+n$ and $N=hm'$. If

$$
2(n-L)s>2(L+1)(N-1)+2L^2(L+1),
 \tag{8}
$$

then (5) has full column rank over $\mathbb Q$. In particular this holds in (2). Indeed the left side is at least $7D/4$, while the right side is at most $(1+1/L)D+2L^2(L+1)$ and $L^3\le X\le D/8$.

**Local rational functions.** For $a\ge1$ put

$$
G_{a,d}(t)=\sum_x h_{d,x}\sum_{j=0}^{a-1}
 \left(\frac1{t-j-x}+\frac1{t-j-1+x}\right).
$$

Set $G_{0,d}=0$ and $G_{-a,d}(t)=G_{a,d}(-t)$. The function $G_{a,d}$ is regular at the integer $a$. Its coefficient of $(t-a)^{i-1}$ for $a>0$ is
$(-1)^{i-1}\sum_x h_{d,x}\sum_{|j-x|<a}|j-x|^{-i}$. Also for all integers $a$,

$$
G_{a+1,d}(t+1)-G_{a,d}(t)
      =R_d(t)=\sum_x h_{d,x}
                 \left(\frac1{t+x}+\frac1{t+1-x}\right).
 \tag{9}
$$

The formula at negative indices follows from $R_d(-t-1)=-R_d(t)$. No nonzero rational linear combination of the $R_d$ can be $H(t+1)-H(t)$ for a rational function $H$. Indeed all their poles lie strictly between $-1$ and zero. Among the $d$ with nonzero coefficient take the largest. Its pole at $-1/(2d)$ has nonzero residue and occurs in no smaller index. The sum of residues on every orbit modulo integer translation is zero for a rational difference, by telescoping over the finite set of poles.

**Interpolation.** Write

$$
P(z)=\prod_{a=m'+1}^m(z-a^2)^s,\qquad
 Q(z)=\prod_{b=1}^{m'}(z-b^2)^h.
$$

The row space of rational functions is all $U(t^2)/P(t^2)$ with $\deg U<D=ns$, and the column space for one $d$ is all $t V_d(t^2)/Q(t^2)$ with $\deg V_d<N$. This follows from parity, decay at infinity and independence of the principal parts. An entry of (5) is the negative sum over $a>0$ of the residues of $G_{a,d}(t) E_{a',r}(t)O_{b,l}(t)\,dt$ at $t=a$. Indeed $O_{a,i}$ has coefficient $(-1)^{i+1}$ at its positive pole, cancelling the sign in the Taylor coefficient above.

Suppose the columns have a dependence, given by $V_d$ not all zero. Interpolate the local expressions $\sum_d V_d(t^2)G_{a,d}(t)$ at $t=a$, $1\le a\le m$, to the multiplicities of the roots of $P Q$. There is a unique polynomial $W(z)$ of degree less than $D+N$ representing these jets in $z=t^2$, by the Chinese remainder theorem since $2a\ne0$. At negative centers the corresponding identities follow by reflection. For every $U$ of degree less than $D$ the dependence says that the sum of the finite residues of

$$
\frac{U(z)W(z)}{P(z)Q(z)}\,dz
$$

is zero, using $dz=2t\,dt$. Consequently $\deg W<N$ if $W\ne0$. Otherwise choose $U=z^{D+N-1-\deg W}$ to give nonzero residue at infinity. We have therefore obtained

$$
\sum_d V_d(t^2)G_{a,d}(t)=W(t^2)+O((t-a)^s),
                 \qquad m'<|a|\le m .
 \tag{10}
$$

**Elimination by translates.** Take a basis $V_1^*,\ldots,V_r^*$ of the rational span of the $V_d$, so $1\le r\le L$. Regroup the left side of (10) as $\sum_j V_j^*(t^2)G_{a,j}^*(t)$. The starred functions are constant linear combinations of the original ones. Their coefficient vectors are independent because the $V_d$ span the basis. In particular every corresponding right side $R_j^*$ in (9) is a nonzero combination to which the residue obstruction applies.

Consider the square matrix with rows indexed by $i=0,\ldots,r$. Its first $r$ entries in row $i$ are $V_j^*((t+i)^2)$. The last entry is

$$
W((t+i)^2)-
   \sum_{j=1}^r V_j^*((t+i)^2)\sum_{b=0}^{i-1}R_j^*(t+b).
$$

Its determinant is nonzero. In fact the first $r$ columns restricted to any $r$ consecutive rows are invertible over $\mathbb Q(t)$. For independent polynomials take a constant change of basis giving distinct degrees and difference the consecutive rows to forward differences of orders $0,\ldots,r-1$. The leading determinant coefficient is the product of leading coefficients times the Vandermonde of the degrees, since the leading factors are falling factorials. If the full determinant vanished, rational functions $H_j(t)$ would express the last column in terms of the first $r$ on all rows. Comparing rows $1,\ldots,r$ with rows $0,\ldots,r-1$ shifted by one gives

$$
H_j(t+1)-H_j(t)=R_j^*(t)
$$

for every $j$ by invertibility. This contradicts (9).

Only the last column has poles. Clearing it requires degree at most $2r\sum_d (d-1)=2rL(L+1)$, since each $R_d$ has $2(d-1)$ simple poles and there are at most $r$ translates. These denominators are nonzero at every integer. The resulting nonzero polynomial determinant has degree at most $2(r+1)(N-1)+2rL(L+1)$. At every integer $a$ such that $a,a+1,\ldots,a+r$ are all in one signed row interval, (9)–(10) express the last column as the first $r$ times the vector of germs $G_{a,j}^*(t)$ modulo $(t-a)^s$. The polynomial has at least $2(n-r)s$ zeros with multiplicity. This contradicts (8) and proves full column rank.

## 4. Denominators at all primes

Fix any nonzero $D'$-rowed square minor $\Delta$ using the full set of columns. We will prove

$$
\log^+ |\Delta|+\sum_p(-v_p(\Delta))_+\log p
             \ll X^2\mathcal E .
 \tag{11}
$$

The partial fraction coefficients are bounded by $2^{O(s)}$ by the binomial theorem and unit minimum spacing. At each endpoint $|j-x|\ge1/(4L+2)$. The logarithm of the maximum entry, with a lower cutoff of $1$, is $O(s\log(2L)+\log(mL))$. The determinant expansion gives $\log^+|\Delta|\ll X^2(\log(2L)/n+\log(2X)/X)$, within (11).

For each row center $a$ and column center $b$ put

$$
L_a=\operatorname{lcm}(a-m',\ldots,a+m'),\qquad
 M_b=\operatorname{lcm}(1,\ldots,m+b).
$$

The centers are disjoint, so $a-m'>0$. Multiplying row $(a,r)$ by $L_a^r$ and column $(b,l,d)$ by $M_b^l$ covers every pole difference $a\pm b$ at both ends. We have

$$
\log L_a\ll m'\log(2Z),\qquad \log M_b\ll m.
\tag{12}
$$

Indeed the least common multiple of $w$ consecutive positive integers ending at $A$ divides $\binom Aw\operatorname{lcm}(1,\ldots,w)$. For each prime the numerator interval has at least $\lfloor w/p^j\rfloor$ multiples of $p^j$, and at least one whenever $p^j$ divides the least common multiple. This proves divisibility one layer at a time. Use $w=2m'+1$, $A=a+m'$, $\binom Aw\le(eA/w)^w$ and $\log \operatorname{lcm}(1,\ldots,w)\ll w$. Thus the total cost of the scalings on this minor is

$$
O(Ds m'\log(2Z)+Dh m)\ll X^2\left(\frac{\log(2Z)}Z+\frac ZL\right).
$$

Fix **any** prime $p$. Set $e_a=v_p(L_a)$ and $f_b=v_p(M_b)$. For the valuation argument we may drop the unit factors in the scalings. At a row pole $-a$ the principal part used in (5) is precisely the negative-degree part of

$$
z^{-r} O_{b,l}(-a+z)
\tag{13}
$$

expanded in powers of $z$. In particular the opposite signed row pole at $+a$ is absent, even if $p$ divides $2a$. The coefficient of degree $j\ge0$ in $p^{l f_b}O_{b,l}(-a+z)$ has valuation at least $-j e_a$, because each of $a-b,a+b$ has valuation at most both $e_a$ and $f_b$. This estimate is termwise before adding the two signed terms.

At a node $z=|j-x|<a$ with $v_p(z)\le e_a$ the scaled negative part of (13) is therefore integral. If $v_p(z)> e_a$, the series converges and the terms of nonnegative total degree in the scaled (13) are integral. Thus at such a node the scaled principal part equals the value of the scaled (13) modulo $\mathbb Z_p$. For fixed $a,d,x,z$ with this property, its entire contribution, up to an integral matrix, is an outer product with row vector of coefficients supported on the center $a$ and values $p^{r e_a}z^{-r}$. On the column side the coefficients are $-h_{d,x}p^{l f_b}O_{b,l}(-a+z)$ on block $d$ and zero elsewhere. They are integral. This outer product has entries of valuation at least $-s(v_p(z)-e_a)$.

At a column pole $-b$ the negative part instead comes from $z^{-l}E_{a,r}(-b+z)$. The same proof interchanges $e_a,f_b$ and shows that a node with $v_p(z)\le f_b$ costs nothing extra. A node with $v_p(z)>f_b$ contributes an outer product of minimum valuation at least $-h(v_p(z)-f_b)$, supported on the columns at $b,d$. These arguments apply also when signed poles at distinct centers coincide modulo $p$, since every cross difference was included in (12). They use no separation between two row centers or two column centers.

In the determinant expansion of an integral matrix plus a sum of outer products, each individual outer product is used at most once in a nonzero term by column multilinearity. Thus writing $g_u=e_u$ for $u>m'$ and $g_u=f_u$ for $u\le m'$, the extra cost at $p$ is bounded by

$$
s\sum_{u=1}^m\sum_{d\in\{3,5,\ldots,2L+1\}}\sum_{1\le j<2d u}
                     (v_p(j/(2d))-g_u)_+ .
\tag{14}
$$

Indeed for a fixed $u,d$ the nodes in (5) form a subset of this grid, without repetition since $0<x<1/2$, and $h\le s$.

For every prime $p$ we have $g_u\ge\lfloor\log_p m'\rfloor$, by the length of the interval defining each least common multiple. Also $v_p(j/(2d))\le v_p(j)$. Thus for fixed $u,d$ the weighted sum of the inner counts in (14) over all primes is at most

$$
\sum_{m'<p^j\le 2du}\left\lfloor\frac{2du}{p^j}\right\rfloor\log p
     \ll du\left(1+\log^+(2du/m')\right)\ll du\log(2L).
$$

The estimate follows by partial summation from $\sum_{p^j\le y}\log p=O(y)$ and $m/m'\ll Z\ll\sqrt{L\log(2L)}$. Consequently all the extra costs are $O(sL^2m^2\log(2L))\ll X^2L^2\log(2L)/s$. This proves (11).

## 5. Counting the exceptional primes

For $P_0<p\le2X$ and $b_p(s)\le L/8$, the rank bound (7) gives

$$
v_p(\Delta)\ \ge\ D'-(p-1)/2-(1+L/8)N \ \ge\ X
$$

for large parameters, since $D'=LN=(4+o(1))X$. Indeed all entries are $p$-integral and a rank deficiency of $a$ modulo $p$ contributes at least $a$ to the determinant valuation. By the product formula (11) bounds the sum of all positive contributions $v_p(\Delta)\log p$. Thus

$$
\sum_{\substack{P_0<p\le 2X\\ b_p(s)\le L/8}}\log p
             \ll X\mathcal E .
 \tag{15}
$$

On $[X,2X]$ we have $b_p(s)\le b_p(K)$. This proves (1).

The [checker](../../computations/CP-IR33/check_disjoint.py) tests the local rational identities, full column ranks, first moments, shifted evaluations and denominator allowances. [CP-IR33](../../checkpoints/CP-IR33-many-primitive-weights.md) gives exact ranges and output. These finite checks complement the rank and prime-counting proofs. There is no assumption of simultaneous irregularity at an auxiliary prime.
