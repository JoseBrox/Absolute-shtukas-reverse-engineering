# IR34 — A simultaneous depth inequality for the actual cyclotomic specializations

BN-06. Keep the parameters $X,K,L,s,m,m',D,D',N,\mathcal E$ of [IR33](35-many-primitive-weights.md), including the disjoint sets of poles, and $P_0=\max(s+1,(4L+2)m)$. Let $\Delta$ be **any** nonzero $D'$-rowed square minor from IR33 §3. It exists over $\mathbb Q$ for all large parameters. It is fixed across all primes and all depths.

Use the actual unsmoothed orders $j^0_{p,k}$ of [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) on its integral Coleman specialization hypotheses, allowing $+\infty$ for a zero class. For each prime $p>P_0$ put

$$
b_p(s;r)=\#\{4\le k\le s:\ k\text{ even},\ j^0_{p,k}<r\}
 \qquad (r\ge1)
$$

and write $T_{p,L}$ for the $(1+\lfloor L/8\rfloor)$th **smallest** such order in the full interval $4\le k\le s$ of even weights. Thus $b_p(s;1)$ is IR33's $b_p(s)$.

**Theorem.** For every $p>P_0$,

$$
\boxed{v_p(\Delta)\ge\sum_{r\ge1}
 \left(D'-r\frac{p-1-2m}{2}
        -N\left(\lfloor r/2\rfloor+1+b_p(s;r)\right)\right)_+ .}
 \tag{16}
$$

In particular

$$
\sum_{P_0<p\le 2X}
        \min\{T_{p,L},2X/p,L\}\log p\ll X\mathcal E,
 \tag{17}
$$

and on the interval where those orders are deep enough to reach the reciprocal weight,

$$
\sum_{\substack{\max(P_0,2X/L)<p\le 2X\\
              T_{p,L}\ge 2X/p}}
             \frac{\log p}{p}\ll \mathcal E .
 \tag{18}
$$

There is no auxiliary-prime hypothesis. Both estimates concern simultaneous depth near the **lower** end of the ordered list. They allow the positive upper fraction of deep weights in [IR26.1](28-prime-order-statistic.md). The latter remains open.

## 1. Compatible interval measures and all unit moments

For $d\in\{3,5,\ldots,2L+1\}$ put

$$
v_d(y)=\lfloor 2dy\rfloor-2\lfloor dy\rfloor-\lfloor2y\rfloor,
                       \qquad 0\le y<1.
$$

This agrees with the interval weight off its endpoints and vanishes at zero. For $Q=p^t$, $0\le a<Q$, assign mass $v_d(a/Q)$ to $a+Q\mathbb Z_p$. These values are compatible. Indeed for any $c$ prime to $p$,

$$
\sum_{b=0}^{p-1}\left\lfloor\frac{c(a+bQ)}{pQ}\right\rfloor
 =\lfloor ca/Q\rfloor+(c-1)(p-1)/2.
$$

This follows by permuting the residues $cb\bmod p$ and the constant terms cancel in the displayed combination defining $v_d$. The masses define a bounded $\mathbb Z_p$-valued measure $\lambda_d$ on $\mathbb Z_p$, odd by reflection. On level $Q$ the only endpoint ever sampled is zero.

For every even $w\ge2$,

$$
\int_{\mathbb Z_p^\times} x^{w-1}\,d\lambda_d(x)
 = (2^{1-w}-2)(1-d^{1-w})(1-p^{w-1})B_w/w.
\tag{19}
$$

To prove it, the full-level sum with the single floor $\lfloor ca/Q\rfloor$ equals

$$
\sum_{a=0}^{Q-1}\lfloor ca/Q\rfloor a^{w-1}=
 \frac1w\left((c-1)B_w(Q)-\sum_{j=1}^{c-1}B_w(\lceil jQ/c\rceil)\right).
$$

As $t\to\infty$ this tends $p$-adically to $(c-c^{1-w})B_w/w$, by writing $\lceil jQ/c\rceil=jQ/c+1-\{jQ/c\}$ and using permutation of residues, reflection and Bernoulli multiplication. Combining $c=2d,d,2$ gives the full moment. Multiples of $p$ contribute $p^{w-1}$ times the preceding full-level sum, proving (19).

For odd $3\le i\le s$ and $k=i-1$, set

$$
M_{d,i}=\int_{\mathbb Z_p^\times} x^{-i}\,d\lambda_d(x).
$$

Then

$$
M_{d,i}=(2^i-2)(1-d^i)G_{p,k},\qquad v_p(G_{p,k})=j^0_{p,k}.
\tag{20}
$$

Indeed take a primitive $a\bmod p$ as in [CB62b](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) and its Coleman measure $\mu_a$. Use (19) and $\int x^w d\mu_a=(a^w-1)(1-p^{w-1})B_w/w$ along $w=(p-1)p^t-k$ with $t\to\infty$. Powers on the units converge uniformly in this congruence, and $a^{-k}-1$ is a unit. Thus $G_{p,k}=\int x^{-k} d\mu_a/(a^{-k}-1)$, with the stated order by the integral Coleman isomorphism on this nontrivial branch. The sign of the multiplier in (20) agrees with (6) at first depth.

## 2. Exact shifted identity with the poles removed locally

For each signed pole term $(x-c)^{-i}$ use the function equal to this value on $x\not\equiv c\bmod p$ and zero otherwise. Extend by linearity in the partial fraction expansion and write $\widetilde F$ for the resulting function for $F=E_{a,r_0}O_{b,l}$. On residue classes avoiding the signed poles it is $F$ itself. At a pole class $c+p\mathbb Z_p$ it is the regular part of the Laurent expansion about $c$, since the pole centers are distinct modulo $p$.

For all matrix labels the identity is

$$
\frac12\int_{\mathbb Z_p}\widetilde F(x)\,d\lambda_d(x)
  = A_{(a,r_0),(b,l,d)}+
 \sum_{\substack{3\le i\le s\\i\text{ odd}}}
      \left(\sum_u c_{u,i}\right) M_{d,i}.
\tag{21}
$$

To verify it, first consider $O_{u,i}$, $1\le u\le m$. By oddness of the measure, half the integral of $\widetilde O_{u,i}$ equals the integral of $(x+u)^{-i}$ cut off where $p\mid x+u$. Shift the level-$Q$ sum by $u$. Its unshifted part is the unit inverse moment, which vanishes for even $i$. There is no wrap contribution since $v_d$ vanishes near each end in intervals of length at least $1/(4L+2)>u/Q$. At a jump $x_0$ in $(0,1)$ the difference is

$$
-h_{d,x_0}\sum_{x_0Q<j<x_0Q+u}j^{-i}.
$$

Every such $j$ is a $p$-unit. In fact $2d(j-x_0Q)$ is a positive integer less than $2du<p$. Modulo $Q$, replace $j^{-i}$ by $(j-x_0Q)^{-i}$. At $x_0$ and $1-x_0$ the jumps agree, and the two lists of positive distances together give all $|j-\{Qx_0\}|<u$, $j\in\mathbb Z$. Folding into $(0,1/2)$ and permuting the jumps by $Q\bmod 2d$ therefore gives exactly the corresponding endpoint sum of IR33 (5) modulo $Q$. This congruence at every $t$ gives equality in the limit. The $i=1$ unit moment cancels by $\sum_u c_{u,1}=0$. This proves (21).

## 3. Matrix factorization modulo $p^r$

For each $r\ge1$ it suffices to express the right-hand matrix $A\bmod p^r$ as a sum of the numbers of outer products in (16), over $\mathbb Z_p/p^r$. In (21) the moment term needs at most $N(1+b_p(s;r))$ outer products by (20) and the repeated column blocks of IR33 (6).

In the integral split off **all** the pole classes $c+p\mathbb Z_p$, $c\in\{\pm1,\ldots,\pm m\}$. On each, the restricted measure is the pushforward of $\lambda_d$ under $z\mapsto c+pz$. To check this at level $Q=p^t$, consider the grid points $j/p^{t-1}$ shifted by $c/Q$ modulo one. A nonzero grid point has distance at least $1/(2d p^{t-1})>|c|/Q$ from every endpoint. At zero the weight stays zero for both signs of the shift. Hence each corresponding mass is unchanged.

At a center $c$ write the ordinary regular part as $\sum_{j\ge0}R_{c,j}(x-c)^j$ with coefficients in $\mathbb Z_p$ since all other poles have unit distance. This includes centers where $F$ was already regular. Each $R_{c,j}$ depends on the row and on $(b,l)$, independently of $d$. The pole classes together therefore contribute

$$
\frac12\sum_{0\le j<r}p^j
        \left(\sum_c R_{c,j}\right) \int_{\mathbb Z_p}z^j\,d\lambda_d(z)
                        \pmod{p^r}.
$$

Only odd $j$ survive, and each summand costs at most $N$ outer products across all $d$.

The zero class needs separate attention. Its measure is also the pushforward by $z\mapsto pz$, by the same grid identity. Since $F$ is regular there, include $c=0$ in the preceding sum with the ordinary Taylor coefficients. This costs no additional outer products.

The remaining classes, paired under negation, number $(p-1-2m)/2$ pairs. The two integrals agree since $F$ and $\lambda_d$ are odd. On a representative $c+p\mathbb Z_p$ expand only $E_{a,r_0}(c+pz)$ through $j=r-1$, the remaining terms being divisible by $p^r$. Each Taylor coefficient times $p^j$ is a row vector of coefficients and the integral of $z^j O_{b,l}(c+pz)$ against the pulled-back restriction is a column vector of coefficients. All factors are integral. Thus at most $r$ outer products per pair suffice.

These factorizations apply to the selected square minor. If a matrix modulo $p^r$ is a sum of $L$ outer products, its image is contained in the span of $L$ vectors, so it has at most $L$ Smith exponents less than $r$. Indeed a submodule of an $L$-generated finite $\mathbb Z_p$-module has at most $L$ generators, by lifting to a submodule of $\mathbb Z_p^L$. Summing the resulting lower bounds on the number of exponents at least $r$ proves (16).

## 4. Summing the depths

For $P_0<p\le 2X$ and

$$
1\le r\le\min\{T_{p,L},\lfloor 2X/p\rfloor,\lfloor L/8\rfloor\},
$$

we have $b_p(s;r)\le\lfloor L/8\rfloor$, including the case of ties. The class term in (16) costs at most $X$ and the remaining loss is at most $D'/4$ for large $L$, since $D'=LN$. Thus the summand is at least $X$ by $D'=(4+o(1))X$. The number of allowed $r$ is at least a constant times $\min(T_{p,L},2X/p,L)$. Summing over the primes and applying the product formula with IR33 (11) gives (17). Restriction gives (18).

For example let $X=\sqrt H$, $K=\lfloor H^{1/5}\rfloor$, and $L=\lfloor H^{1/10-\epsilon}\rfloor$ with $0<\epsilon<1/10$. Then $s=K$, $P_0=o(X/L)$ and (18) applies from $2X/L$ through $2X$ with the right hand side bounded by

$$
O\left(H^{-1/20+\epsilon/2}\sqrt{\log H}
            + H^{-2\epsilon}\log H\right).
$$

This retains the native growth of the weight cutoff. A prime with many shallow weights and also many deep ones can escape the test completely. No bound on a sum weighted only by the deep orders, or on every individual weight, follows from (18).

The [checker](../../computations/CP-IR34/check_high_depth.py) tests the lattice moments via positive-weight interpolation, shifts at prime-power levels and the regularized matrix factorization. See [CP-IR34](../../checkpoints/CP-IR34-simultaneous-depth.md) for the precise ranges.
