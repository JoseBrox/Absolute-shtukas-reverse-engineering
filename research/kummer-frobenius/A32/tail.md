# Intrinsic cyclotomic orders on a weight band

We use the pinned CB53/62 identification of the actual integral specialization with the Mellin transform of the projected norm-coherent cyclotomic uniformizer, and AP105's exact branch anchor. No nonvanishing hypothesis enters. Write $W=[L,2L]\cap2\mathbb Z$, $p$ an odd prime, and $G_b(s)$ for the unsmoothed transform on the nontrivial even tame branch $b\pmod {p-1}$, oriented as in AP105. Then $j^0_{p,k}=v_p(G_b(k))$ for $k\equiv b$, and $a_b=G_b(-1)=B_{1,\omega^{-b-1}}\ne0$. Put $m_b=v_p(a_b)$. The trivial branch has order zero.

## An exact formula using classical Bernoulli numbers

Choose the least positive even $m\equiv-k\pmod {p-1}$ and put $d=(k+m)/(p-1)$. For positive even $n\equiv m\pmod {p-1}$ set $E_n=(1-p^{n-1})B_n/n$. These rational numbers are $p$-integral, including at $p\mid n$. Indeed, CB62 computes the moment of the smoothing $(\sigma_u-1)z$ for an integer $u$ primitive mod $p$ as $(u^n-1)E_n$. The moment of the unsmoothed bounded branch measure is therefore $E_n$, since $u^n-1$ is a unit.

For every $r\ge1$,
\[
G_b(k)\equiv \sum_{i=0}^{r-1}(-1)^i
 {d+i-1\choose i}{d+r-1\choose r-1-i}
 E_{m+i(p-1)}\pmod {p^r}.
\]
In fact $x^{-k}=x^m(x^{p-1})^{-d}$ on $\mathbb Z_p^\times$, where $x^{p-1}-1\in p\mathbb Z_p$. Truncate the binomial expansion of $(1+Y)^{-d}$ before $Y^r$ and integrate against the bounded branch measure. In terms of $z=1+Y$, the coefficient of $z^i$ in this Taylor polynomial is the coefficient displayed above. This also follows by the degree-$(r-1)$ Lagrange formula at $-d$ on the nodes $0,\ldots,r-1$, applied to the polynomials ${X\choose t}$, $0\le t<r$. No loss of precision or division by a possible zero smoothing occurs. In particular at $p>2L+1$ the formula is $\sum_{j=1}^r(-1)^{j-1}{r\choose j}E_{j(p-1)-k}$. Its vanishing mod $p^r$ is equivalent to $j^0_{p,k}\ge r$, including a zero class.

The same test has a classical higher-irregular-pair formulation. If $p>2L+1$, set $m=p-1-k$ and $N_r=(p-1)p^{r-1}-k$. Euler's theorem on units makes $x^{N_r}\equiv x^{-k}\pmod {p^r}$, and the factor $1-p^{N_r-1}$ is a unit. Thus $j^0_{p,k}\ge r$ exactly when $p^r\mid B_{N_r}/N_r$ in $\mathbb Z_p$. For $r\ge2$ the canonical even index $N_r\in[2,\varphi(p^r)-2]$ has higher-irregular digits $(m,p-1,\ldots,p-1)$, since $N_r=m+(p-1)(p^{r-1}-1)$. This requires no nonsingularity of the Bernoulli branch. In the standard terminology of Kellner, the remaining large-prime high-order count is precisely the count of these terminal-digit strings with $m$ in the actual translated band. The stencil tests them using indices only through $r(p-1)-k$. [Kellner, Definition 2.11](https://arxiv.org/abs/math/0409223)

For $p=37$, $k=4+36t$, the first two residues $G_4(4)/37\equiv17$ and $[G_4(40)-G_4(4)]/37\equiv16\pmod{37}$ determine the complete lifting law on this branch. As a series in $t$, $G_4(4+36t)/37$ has all terms of degree at least two divisible by 37 by the coefficient estimate $v_p(c_n)\ge n-v_p(n!)$ for $G_4(4+36t)$. Its linear coefficient is 16 modulo 37. Thus the series has a unique simple root in $\mathbb Z_{37}$, and its difference at two arguments has valuation equal to their distance valuation by factoring the difference of powers. In particular at depth $r\ge1$ the occupied weights are precisely one residue $t\pmod{37^{r-1}}$. Arbitrarily high exact finite intrinsic orders occur at positive integer weights on this actual branch, since each residue has 36 immediate subresidues missing the next level. The least positive representatives for layers one through nine are $4,1048,11704,750964,11692012,2170725484,49601992072,973263499312,79576857765436$; their actual orders are respectively 1 through 9. This does not decide whether the root itself represents a positive integer or invalidate a density-one bound.

## Optimal joint truncated-order bound from the exact anchors

Change the integral Iwasawa coordinate to $T=(1+p)^{-s-1}-1$. This is an automorphism of the formal disc centered at its maximal ideal since the usual coordinate $Y=(1+p)^{-s}-1$ has $1+T=(1+Y)/(1+p)$. The bounded branch transform is some $F\in\mathbb Z_p[[T]]$ with $F(0)=a_b$. For $k\in W_b$ set $t_k=(1+p)^{-k-1}-1$ and $c_k=v_p(t_k)=1+v_p(k+1)$. We have $v_p(t_i-t_j)=1+v_p(i-j)$.

Suppose $L<p(p-1)$, which includes all primes beyond AP105's $B=L/\log^2 L$ for large $L$. The members of one branch then have distinct residues mod $p$. Hence $v_p(t_i-t_j)=1$ there, and at most one $c_k>1$. Let $n_b=|W_b|$ and
\[
s_b=\max\{|S|:S\subset W_b,\ \sum_{k\in S}c_k\le m_b\}.
\]
For every nonnegative integer cap $D$ the following is an actual upper bound and the **exact supremum** among all bounded branch measures with the same exact anchor:
\[
\sum_{k\in W_b}\min(j^0_{p,k},D)
\le n_b\min(m_b,D)+s_b(D-m_b)_+.
\]
The same extremal measure attains equality simultaneously for every $D$ and every layer count.

To prove this, fix $r\ge1$ and $S\subset W_b$ of cardinality $t>0$. Vanishing mod $p^r$ at all nodes in $S$ is possible for some such $F$ if and only if
\[
 m_b\ge\min\{r,\ \sum_{k\in S}c_k\}.
\]
List the nodes as $u_0,\ldots,u_{t-1}$ and put $P_j(T)=\prod_{i<j}(T-u_i)$. Successive division by monic linear factors at nodes in $p\mathbb Z_p$ gives $F=\sum_{j<t}z_jP_j+P_tR$ with integral coefficients and integral bounded remainder. Since $v_p(P_j(u_h))=j$ for $j\le h<t$, induction from $h=0$ gives $v_p(z_j)\ge(r-j)_+$. At zero $v_p(P_j(0))\ge j$, so all the Newton terms are in $p^r\mathbb Z_p$, while $v_p(P_t(0))=\sum_S c_k$. This proves necessity. For sufficiency use the constant $a_b$ if $m_b\ge r$, or $a_b P_t(T)/P_t(0)$ if $m_b\ge\sum_S c_k$.

For $r>m_b$ there can now be at most $s_b$ members at depth $r$; for $r\le m_b$ the cardinality is bounded by $n_b$. Sum the layers. To attain all these bounds, take the normalized product polynomial for a cheapest $s_b$-member subset. Every selected value is zero. When there are unselected nodes, the chosen nodes can all have $c_k=1$ because at most one node is expensive and it can be placed last. Hence each unselected value has valuation exactly $m_b$. The empty and full choices are allowed. The ordinary tame idempotents of the group algebra are integral and orthogonal, so the choices on the finitely many branches can be realized simultaneously as a bounded measure. They preserve all specified anchor values, all branch anchor budgets and the usual logarithmic Taylor bounds for bounded measures. They need not preserve the other interpolating Bernoulli moments or arise from the prescribed Coleman system.

The exact same upper bound for the mean contribution above layer $q$ is obtained by subtracting the extremal formula at $\min(q,D)$ from that at $D$. This follows by the layerwise majorization just proved; subtraction of unrelated upper bounds would be invalid. The bound is effective using the finite generalized Bernoulli anchors. In particular if $r\ge\max_b n_b$, then the total actual number of weights of order at least $r$ is at most $\sum_b m_b=H_p$. When $p>2L+1$, each occupied branch has one member and $c_k=1$. Exactly the occupied irregular branches can all have arbitrarily large orders in models with the same exact anchors, and the occupied regular branches have order zero in every such model. Thus occupancy of ordinary irregular branches is the precise worst case of the anchor-only approach, even if exact anchor values are known. Applying this bound to arbitrary triples still requires controlling their actual depth-weighted occupancy or using further arithmetic of the specified Coleman measure. The unrestricted tail remains open.

## A finite precision extension to arbitrary bands

For any finite list of distinct nodes in $p\mathbb Z_p$, greedily choose $u_j$ from the remaining nodes to minimize $e_j=v_p(P_j(u_j))$ with $P_0=1$; put $d_j=v_p(P_j(0))$. The exact ideal of attainable anchor values among bounded series vanishing mod $p^r$ at all $t$ nodes is generated by $p^C$, where
\[
 C=\min\bigl(d_t,\ \min_{0\le j<t}\{d_j+(r-e_j)_+\}\bigr).
\]
Indeed $v_p(P_j(u_h))\ge e_j$ at every later node. In the Newton expansion the vanishing conditions are therefore equivalent to $z_j\in p^{(r-e_j)_+}\mathbb Z_p$, by sequential evaluation. Each permitted coefficient and the constant part of the remainder can be freely chosen, so their evaluations at zero generate precisely the displayed ideal. This computes the full anchor obstruction for a specified subset even when the weights collide modulo $p$.

If all exact masses on the wild quotient $\Gamma/\Gamma^{p^e}$ of the measure in the $T$-coordinate are fixed, the differences of allowed transforms form the ideal $((1+T)^{p^e}-1)$ in $\mathbb Z_p[[T]]$. This follows directly by the presentation of the group ring of the finite cyclic quotient and monic distinguished division. Hence specialization at a single $k$ has precisely the ambiguity $p^{e+1+v_p(k+1)}\mathbb Z_p$ by lifting the exponent. On pairwise distinct tame branches these ambiguities are independently realizable. This identifies exactly what a fixed level of finite mass data determines about a deep test at such a set of weights.

## The actual second layer in the first tame period

For $p\ge5$ and even $2\le k\le p-5$, the following further test uses a single ordinary reciprocal power sum:
\[
 \frac1p\sum_{a=1}^{p-1}a^{-k}\equiv -kG_b(k)\pmod {p^2}.
\]
Set $N=(p-1)p^2-k$ and replace $a^{-k}$ by $a^N$ modulo $p^3$. Faulhaber's formula at $p$ has terms $p^i\binom N{i-1}B_{N+1-i}/i$. The first is $pB_N$. The second vanishes by parity. The third is divisible by $p^3$ since $p-1$ does not divide $N-2$. For $i\ge4$ the Bernoulli denominator bound $v_p(B_j)\ge-1$ and $i-v_p(i)-1\ge3$ apply. Thus the sum is $pB_N$ modulo $p^3$. Because $N\equiv -k\pmod {p^2}$ and bounded Mellin moments agree at $N$ and $-k$ mod $p^2$, $B_N\equiv-kG_b(k)\pmod {p^2}$, as claimed. At the excluded $k=p-3$, the complementary index $2$ is regular.

A complete calculation gave $j^0_{p,k}\le1$ for every odd prime $p\le10,000$ and every even $2\le k<p-1$. There are 2,866,355 such pairs and exactly 631 with order one, on 497 irregular primes. Hence the deep contribution above the first layer vanishes for all triples in the range $2L+1<p\le10,000$. This concerns the *first positive representative* of each branch; the $p=37$ lifting calculation illustrates the behavior in later periods.

The script finite_large_prime.py enumerates the mod-$p$ Bernoulli indices by formally inverting $(e^x-1)/x$ through degree $p-3$. Exact integer coefficient packing and multiplication use a radix larger than every convolution coefficient. For each irregular index it tests the compressed Mazur sum mod $p^2$ by splitting residues $b_0+pj$ into intervals of fixed floor and summing $1$ and $j$ explicitly. The independent script cross_finite.py compared every mod-$p$ index through $p=2,000$ against the exact reduced Bernoulli numerators, then used the rational two-term stencil at all 155 irregular cases there. cross_harmonic.py uses the reciprocal-sum congruence for a second check of the order test in the full range.

For a second, data-driven criterion write $s=p^{-1}\sum_{a\le(p-1)/2}a^{m-1}$ and $t=p^{-1}\sum_{a\le(p-1)/2}a^{p+m-2}$ at an irregular index $m$. If $2^m\not\equiv1\pmod p$, let $\theta=2^{1-m}-2\pmod p$, a unit. The half-interval Faulhaber identity gives
\[
 s\equiv\theta E_m/p,\qquad t\equiv\theta E_{m+p-1}/p\pmod p.
\]
Indeed, for $n=m,m+p-1$, expand $[B_n((p+1)/2)-B_n]/n$ at $1/2$. The constant is $(2^{1-n}-2)B_n/n$, and the linear term vanishes by parity. The quadratic term is $p^2$-integral since $p-1\nmid n-2$ at irregular $m$; all higher terms vanish mod $p^2$ by the Bernoulli denominator bound, since $n$ is a $p$-unit in both cases. Both $E_n$ vanish mod $p$ and $2^{1-n}$ is the same mod $p$ at both nodes. The two-term stencil now gives the actual first higher-layer condition $(d+1)s-dt=0\pmod p$, for $d=(k+m)/(p-1)$. In the first tame period this reduces to $2s-t=0\pmod p$.

Buhler's published example at $p=32,012,327$ lists all seven irregular indices and each pair of half-sum residues. In the published order, the values of $2s-t\bmod p$ are 17,569,565; 22,684,286; 1,021,952; 29,306,846; 24,370,271; 7,499,058; 19,215,219. The seven residues of $2^m$ are 22,690,595; 22,041,441; 1,821,542; 12,932,072; 15,792,652; 5,553,113; 736,048. Thus $j^0\le1$ at every positive even $k<p-1$ for this prime, and the seven corresponding weights have order one. All seven differences $t-s$ are units. Their least positive second-layer weights, in the same order, are 176959773435264, 231403102670558, 985858363046126, 219984239229456, 730477594875998, 122287474126870 and 518973044714518. They are obtained by taking the least positive representative of $d=s/(t-s)\pmod p$ and forming $k=d(p-1)-m$. Thus every even $2\le k<122287474126870$ has order at most one at this prime, and the endpoint has order at least two. The complete set of second-layer weights consists of these seven congruence classes modulo $p(p-1)$. This uses the published data at this prime. The full archive was not processed. [Buhler's data definitions and example](https://people.reed.edu/~jpb/bernoulli/)

## Verification

The cross-check in test_stencil.py compares exact rational Bernoulli stencils against the independently implemented Mazur residue sums of A31 at 2,544 triples $(p,k,r)$, $1\le r\le4$, for the 15 primes listed in the script and the nontrivial even weights through $2p+24$. It checks the full residue after multiplying the unsmoothed stencil by $1-c^{-k}$, where $c$ is chosen with unit smoothing. The nine representatives were independently checked with A31's evaluator at two further $37$-adic digits. test_anchor.py enumerates the attainable anchor residues of all polynomial functions on the specified nodes modulo the five prime powers $3^2,3^3,3^4,5^2,5^3$; 950 node configurations agreed with the exact ideal formula. These finite checks complement the proofs. No estimate for arbitrary triples, assignment of a mock measure to an actual cohomology class, or assertion about the global marked detector follows.
