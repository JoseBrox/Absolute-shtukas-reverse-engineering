# IR11 — One-leg concentration and a restricted height bound

BN-01 and BN-07. Let $a\le b$ be positive coprime integers with $a+b=c$. Write $H=\log c$, $L=\log H$, and $W=\log\operatorname{rad}(abc)$. We work with $H$ sufficiently large and absorb the finitely many smaller triples in the constants. Choose any leg $n\in\{a,b,c\}$. Write $x,y$ for the other two legs with signs chosen so $z=-x/y$ satisfies $z-1=\pm n/y$. For $n=c,b,a$ one may take $(x,y)=(a,b),(-c,a),(-c,b)$ respectively. In every case $\max(|x|,|y|)\ge c/2$ and $z\ne1$. Put

$$
t_n=\#\{p\mid xy:v_p(|xy|)>\sqrt H\},\qquad
Q_n(T)=\prod_{p\mid n}p^{\lfloor v_p(n)T/H\rfloor}\quad(10\le T\le H).
$$

**Theorem IR11.1.** There is an absolute constant $C$ such that, if $L\ge C(1+t_n)\log(2+W)$, then for every real $10\le T\le H$,

$$
\min\{L,\log Q_n(T)\}\le C\frac{T}{\log T}.
\tag{IR11.1}
$$

For $L\ge C'\sqrt{W\log(2+W)}$ with $C'$ sufficiently large, this holds simultaneously for all three legs and all $T$ in the stated range. If in addition $T/\log T\le L/(2C)$, the power mass in any one leg at exponents at least $H/T$ satisfies

$$
\sum_{\substack{p\mid n\\ v_p(n)\ge H/T}}v_p(n)\log p
\le \frac{2CH}{\log T}.
\tag{IR11.2}
$$

**Corollary IR11.2.** Fix $0<\kappa\le1$. If a subset $S$ of the prime divisors of one leg $n$ carries $\sum_{p\in S}v_p(n)\log p\ge\kappa H$, put $V=10+\sum_{p\in S}\log p$. Then

$$
L\ll_\kappa (1+t_n)\log(2+W)+\frac V{\log V},\qquad
L\ll_\kappa \sqrt{W\log(2+W)}+\frac V{\log V}.
\tag{IR11.3}
$$

In particular the second bound holds with an absolute constant and $V=10+\min(\log\operatorname{rad}(b),\log\operatorname{rad}(c))$. This gives a restricted improvement over the general 2026 bound $L\ll W/\log W$ along families with $V=o(W)$. The proof refines the rounding cells in Pasten's determinant argument, while using his evaluation, height and arc lemmas. [Pasten, *A bound related to the abc conjecture*, Theorem 1.1 and §§2–5](https://arxiv.org/html/2612.02284v1) · [IR10.2–3](11-localized-height-bound.md#the-evaluation-and-height-lemmas) · [IR10.4](11-localized-height-bound.md#dense-arcs-and-good-primes)

## The modulus and coordinate-dependent rounding

We use the published product bound of Pasten, *Shimura curves and the abc conjecture*, J. Number Theory 254 (2024), 214–335. Theorems 1.10 and 16.7 in the checked v4 text give $\prod_{p\mid abc}v_p(abc)\ll\operatorname{rad}(abc)^3$ on taking the exponent tolerance $1/3$. Thus

$$
\sum_{p\mid abc}\log v_p(abc)\le3W+O(1),\qquad t_n\ll W/L.
\tag{IR11.4}
$$

Let $\alpha$ list the primes dividing $xy$, and write $|z|=\alpha^e$. The nonzero signed exponents $e_p$ have absolute values $v_p(|xy|)$ since the two legs are coprime. For $A=\max_p|e_p|$,

$$
\frac{H}{2W}\le A\le\frac H{\log2}
$$

for large $H$. The lower estimate follows from $\log\max(|x|,|y|)\ge H-\log2$ and $\sum_{p\mid xy}\log p\le W$. By (IR11.4), $\log A\le 3W+O(1)$, so $L=O(1+W)$. The bound for $t_n$ follows because each counted prime contributes more than $L/2$ to the sum in (IR11.4). [Published article](https://doi.org/10.1016/j.jnt.2023.07.002) · [Checked v4, Theorems 1.10 and 16.7](https://arxiv.org/html/1705.09251v4)

Suppose (IR11.1) fails for every absolute constant $C$. Choose a sequence of counterexamples and corresponding $T$ with

$$
\frac{L}{(1+t_n)\log(2+W)}\longrightarrow\infty,\qquad
\frac{\min(L,\log Q_n(T))}{T/\log T}\longrightarrow\infty.
\tag{IR11.5}
$$

Set $Q_0=Q_n(T)$, $d=\lfloor H/T\rfloor$, $m=\max(2,\lfloor\log T\rfloor)$, and $Y=\lfloor H^{1/4}\rfloor$. We have $Q_0^d\mid n$ and $\log Q_0\le T$ directly from its exponents. The second limit forces $T\to\infty$ because its ratio is at most $\log T$. It gives $T/\log T=o(L)$, hence $T\le L^2$ eventually by monotonicity of $u/\log u$. Therefore $\log T=O(\log(2+W))=o(L)$, $\log W=o(L)$, and $d\sim H/T$.

For $1\le j\le Y$, round $(j/A)e$ coordinatewise to a nearest integer vector $f(j)$ with fixed tie convention, and let $p(j)=f(j)-(j/A)e$. If $|e_p|\le\sqrt H$, then $|j e_p/A|\le2W H^{-1/4}=o(1)$, so that coordinate rounds to zero. On these coordinates, the sum of the error ranges weighted by $\log p$ is at most $2W^2 H^{-1/4}=o(1/m)$. On each of the $t_n$ larger coordinates partition $[-1/2,1/2]$ into intervals of width at most $1/(m(1+W))$, assigning endpoints consistently. If $B$ denotes the number of occupied boxes, then

$$
\log B\le t_n\log\bigl(m(1+W)+2\bigr)=o(L).
$$

Here $\log m=O(\log(2+W))$ and the first limit in (IR11.5) gives the final bound. In any one box the weighted sum of the ranges of the rounding errors over the large coordinates is at most $W/(m(1+W))\le1/m$. Thus the total weighted error range in any box is at most $(1+o(1))/m$.

## The collision class and the slopes

Put $G=\min((\log Y)/4,(\log Q_0)/2)$ and $M_0=\lfloor Q_0e^{-G}\rfloor$. By (IR11.5), $G/(T/m)\to\infty$. The pairs $(j,\rho)$, with $1\le j\le Y$ and $1\le\rho\le M_0$, are grouped by their rounding box and by the residue of $\rho\alpha^{f(j)}$ modulo $Q_0$. These residues are defined because every prime in $\alpha$ is coprime to $n$. As $M_0\asymp Q_0 e^{-G}$, one class contains $N\gg Ye^{-G}/B\gg Y^{3/4}/B$ pairs. Their $j$ are distinct since $M_0<Q_0$. Denote their index set by $J$. Eventually $N\ge\sqrt Y$, because $\log B=o(L)$ and $\log Y\sim L/4$.

If the common residue is $u\pmod{Q_0}$, then $g=\gcd(u,Q_0)=\gcd(\rho,Q_0)$ for each pair in the class. Divide the correction integers and $Q_0$ by $g$ and write $Q=Q_0/g$, retaining $\rho$ for the normalized integers. The resulting products are congruent to a common $Q$-unit, the correction integers are $Q$-units, $Q^d\mid n$, and

$$
1\le\rho\le Qe^{-G},\qquad Q\ge e^G>1.
$$

Use the height-lemma parameter $t_{\rm corr}=1+\log Q-G>0$, so $t_{\rm corr}\le1+T$. [Pasten, §5.2](https://arxiv.org/html/2612.02284v1#S5.SS2)

The selected $j$ are distinct modulo $A$ because $Y<A$ for large members of the sequence. Apply the arc lemma IR10.4 with $X=d/2$ and radius $1/(4m)$. The number of exceptional integers in $(d/2,d]$, relative to $d/\log d$, is

$$
O\left(\frac{(1+A/d)m^3\log d}{N}\right)=o(1).
$$

Indeed $1+A/d=O(1+T)$, $m=O(\log T)$, and $N\ge\sqrt Y$. The prime number theorem in the dyadic interval supplies a good prime $q$ with $d/2<q\le d$. This selection uses the direct integer exceptional-set bound in Pasten's Lemma 4.1.

Fix a reference selected pair $(j_*,\rho_*)$. For $0\le i<m$ choose a selected pair $(j_i,\rho_i)$ in the arc of radius $1/(4m)$ about $qj_*/A+i/m$ modulo one. The arcs are disjoint and each has at least $N/(4m)$ points. Set

$$
\lambda_i=\frac{j_i-j_*}{A},\qquad \delta_i=p(j_i)-p(j_*),\qquad
w_i=\alpha^{f(j_i)-f(j_*)}.
$$

The arc condition gives an integer $v_i\equiv i\pmod m$ with $|\lambda_i-v_i/(mq)|\le1/(4mq)$. Since $|\lambda_i|\le Y/A=o(1)$, we have $|v_i|\le mq/2$ eventually. The collision gives $\rho_i w_i\equiv\rho_*\pmod Q$, and $Q^q\mid n$ gives $z\equiv1\pmod{Q^q}$. Thus the signed rational $z$ and the $w_i$ meet the hypotheses of IR10.3. [Pasten, Lemmas 3.1 and 4.1](https://arxiv.org/html/2612.02284v1) · [IR10.3](11-localized-height-bound.md#the-evaluation-and-height-lemmas) · [IR10.4–5](11-localized-height-bound.md#dense-arcs-and-good-primes)

## The height of the strip

Put $D=(m+1)q$ and $K=D+q$. Write $(r,\mathbf y)$ for a point of the sloped strip $\mathcal V$ in IR10.2, or its union $\mathcal S$ with the unit translate in the first coordinate. On $\mathcal S$ one has $\mathbf y\ge0$, $|\mathbf y|\le K$, and $0\le r+v\cdot\mathbf y/(mq)<2+2/m$. Therefore the range of $r+\lambda\cdot\mathbf y$ is at most

$$
2+2/m+K/(2mq)\le4.
$$

The exponent of $p$ in $|\psi(r,\mathbf y)|=|z^r w^{\mathbf y}|$ is

$$
e_p(r+\lambda\cdot\mathbf y)+\sum_i y_i\delta_{i,p}.
$$

For each coordinate $p$, take the interval spanned by the errors at that coordinate for $j\in J$, including the reference. Subtract the reference error, so the resulting interval contains every $\delta_{i,p}$ and zero. Dividing the second sum by $K$ therefore gives a convex combination of those errors and zero. Its range is bounded by the width of the same interval. Clearing denominators using the minimum exponent in every coordinate gives primitive projective coordinates. Their height is at most the sum of exponent ranges weighted by $\log p$, giving

$$
h_{\mathcal S}(\psi)\le4\log|xy|+\frac{K(1+o(1))}{m}\le8H+\frac{K(1+o(1))}{m}.
$$

Since $q\asymp H/T$ and $K/D=O(1)$, this gives $h_{\mathcal S}(\psi)/D=O(T/m)$. Also $t_{\rm corr}/(m+1)=O(T/m)$ and $m2^m=o(T/m)$ by $m=\lfloor\log T\rfloor$ eventually. The height inequality IR10.3 gives $(G-1)/2=O(T/m)$, contradicting $G/(T/m)\to\infty$. This proves (IR11.1). [Pasten, §5.4](https://arxiv.org/html/2612.02284v1#S5.SS4) · [IR10.3](11-localized-height-bound.md#the-evaluation-and-height-lemmas)

## Concentration and the resulting height bound

By (IR11.4), $(1+t_n)\log(2+W)\ll\log(2+W)+W\log(2+W)/L$. Thus $L\ge C'\sqrt{W\log(2+W)}$ implies the hypothesis of (IR11.1) for every leg when $C'$ is large enough. If also $T/\log T\le L/(2C)$, (IR11.1) gives $\log Q_n(T)\le CT/\log T$. For $v_p(n)T/H\ge1$ the floor is at least half the argument. Summing this inequality over those primes gives (IR11.2).

Now suppose $\sum_{p\in S}v_p(n)\log p\ge\kappa H$. Take

$$
T=\max\left(\frac{8V}{\kappa},\exp\left(\frac{4C}{\kappa}\right)\right).
$$

If $T>H$, then $L<\log T\ll_\kappa V/\log V$. Otherwise $10\le T\le H$ and the selected primes alone give

$$
\log Q_n(T)\ge\frac{T}{H}\sum_{p\in S}v_p(n)\log p-\sum_{p\in S}\log p
\ge\kappa T-V\ge\frac78\kappa T.
$$

Our choice of $T$ gives $CT/\log T\le\kappa T/4$. Thus when the hypothesis of (IR11.1) holds, its minimum must be attained by $L$, and $L\le CT/\log T\ll_\kappa V/\log V$. When the hypothesis fails we have the first bound of (IR11.3) directly. For the second bound, apply the same argument under $L\ge C'\sqrt{W\log(2+W)}$ and use that threshold when it fails. Finally, either of $b,c$ can supply $\kappa=1/2$ by taking the full prime support, since $b\ge c/2$.

## Comparison with previous bounds

Along $V=o(W)$, both terms in the second bound of (IR11.3) are $o(W/\log W)$. For the term $V/\log V$, split at $V=\sqrt W$ and use $\log V\ge(\log W)/2$ on the upper range. This gives the stated improvement relative to the general 2026 estimate on those families.

Pasten's 2024 Theorem 1.4(2) gives $L\le\log q+O(\sqrt{W\log W})$ with $q=\min\{P^+(a),P^+(b),P^+(c)\}$, using $P^+(1)=1$. The support costs give complementary estimates. For a single large prime $p$, the new support term has size $\log p/\log\log p$. For a support consisting of all primes up to $X$, the log greatest prime is $O(\log X)$ and the new term is of order $X/\log X$. The least greatest prime can also occur on the smaller leg $a$. The applicable comparison on a given family depends on its supports and, for the subset version, their carried power mass. [Pasten, *The largest prime factor of $n^2+1$ and improvements on subexponential ABC*, Invent. Math. 236 (2024), 373–385, Theorem 1.4(2)](https://doi.org/10.1007/s00222-024-01244-6) · [Checked statement, arXiv:2312.03566v1](https://arxiv.org/html/2312.03566v1)

**Status.** Proved here on the cited unconditional inputs, with independent review pending. IR10 controls the height relative to the omitted power mass for arbitrary selected support. IR11 controls large valuations in individual legs and yields an additive height bound when a small support carries a fixed fraction of one leg's power mass. A uniform linear radical-height inequality and the project's marked comparison and Hodge size estimates remain open. [IR10](11-localized-height-bound.md) · [Master plan](../../MASTER_PLAN.md)
