# IR10 — A height bound with selected prime support

BN-01 and BN-07. Let $a,b,c$ be positive coprime integers with $a+b=c$, and put $H=\log c$ and $W=\log\operatorname{rad}(abc)$. Choose any set $S$ of primes dividing $abc$ and put

$$
U=10+\sum_{p\in S}\log p,\qquad s=|S|,\qquad
L=\sum_{p\mid abc,\ p\notin S}v_p(abc)\log p.
$$

**Theorem IR10.1.** With absolute constants, uniformly in the triple and in $S$,

$$
\log^+\frac{H}{1+L}\ll \frac{U}{\log U}+s\log\log U
\ll \frac{U\log\log U}{\log U}.
\tag{IR10.1}
$$

Here $\log^+x=\max(0,\log x)$. The proof adapts Héctor Pasten's determinant and residue-collision argument in *A bound related to the abc conjecture*, dated 1 December 2026. His Theorem 1.1 uses the full radical and gives $\log\log c\ll W/\log W$. We use his evaluation and height lemmas and the second moment in his arc lemma. A short-block prime selection and a truncation of the exponent rounding allow the omitted support to enter through $L$. The relevant statements and proofs in §§2–5 of the v1 source were checked directly. [Pasten, arXiv:2612.02284v1](https://arxiv.org/html/2612.02284v1)

For comparison, one can also remove the primes outside $S$ into the coefficients of a classical $S$-unit equation. Factor each of $a,b,c$ into a selected part and an omitted part. Divide by $c$ and use the two ratios of omitted parts as coefficients. Their logarithmic heights are at most $L$, and the unknown ratios of selected parts are $S$-units. Győry's estimate is linear in the coefficient-height factor and includes a dependence on the third-largest selected prime. Formula (IR10.1) uses a different dependence on the selected primes. Neither estimate uniformly improves the other. [Győry, Theorem 1, (2.4)](https://arxiv.org/html/1901.11289v1) · [Corrigendum](https://doi.org/10.5486/pmd.2020.9043)

## The evaluation and height lemmas

Fix an integer $m\ge2$, a prime $q$, and integers $v_i\equiv i\pmod m$ for $0\le i<m$. Set $D=(m+1)q$ and $K=D+q$. Give the first variable $x$ weight $q$ and the other variables $y_i$ weight one. Define

$$
\mathcal V=\{(x,y)\in\mathbb Z\times\mathbb Z_{\ge0}^m: |y|\le K,\ 0\le mqx+v\cdot y<K\},
\qquad \mathcal S=\mathcal V\cup(\mathcal V+e_x),
$$

where $|y|=\sum_i y_i$ and $e_x=(1,0,\ldots,0)$.

**Lemma IR10.2 (Pasten, Lemma 2.1).** Evaluation on $\mathcal V$ is injective on the rational polynomials of weighted degree less than $D$.

Let such a nonzero polynomial $P$ vanish on $\mathcal V$. The region with $y\ge0$ and $mqx+v\cdot y\ge0$ is Zariski dense on its integer points. For each fixed integral $y\ge0$ it contains all sufficiently large $x$, and the nonnegative integer grid in $y$ is dense. Clear denominators of $P$ and divide by the largest common power of $q$ in its values on this region. Then all these values are integral and some value is nonzero modulo $q$.

On $\mathbb F_q[u,T_0,\ldots,T_{m-1}]$, define a linear functional on $u^hT^y$ by the value of $P((h-v\cdot y)/(mq),y)$ modulo $q$ when $h\equiv v\cdot y\pmod{mq}$, and by zero otherwise. The functional is nonzero by the normalization. Choose $a_i\ge0$ congruent to $v_i\pmod{mq}$ and put $J=(u^m-1,u^{a_i}T_i-1:0\le i<m)$. On the support of the functional, multiplying a monomial by $(u^m-1)^q=u^{mq}-1$ takes the forward difference in $x$. Multiplication by $u^{a_i}T_i-1$ takes the difference in direction $((a_i-v_i)/(mq),e_i)$, where $e_i$ increments $y_i$. These lower weighted degree by at least $q$ and one, respectively. All shifted evaluation points stay in the integral region. Hence the functional kills $(u^m-1)^{qr}\prod_i(u^{a_i}T_i-1)^{\nu_i}$ times any monomial for $qr+|\nu|\ge D$. Rounding an exponent of $u^m-1$ down to a multiple of $q$ loses at most $q-1$, so the functional kills $J^K$.

The ideal $J$ also has generators $T_0-1$ and $uT_i-T_{i-1}$ with cyclic indices. Both presentations impose $u^m=1$ and $T_i=u^{-i}$. The residues of the $T_i$ span the quotient by $J$. Reducing coefficients in each successive power of $J$ thus spans the quotient by $J^K$ with products of one $T_i$ and fewer than $K$ of the second presentation's generators. The expanded monomials have $h<K$ and $|y|\le K$. The functional also kills these by the assumed vanishing on $\mathcal V$, contradicting its nonzero value.

**Lemma IR10.3 (Pasten, Lemma 3.1).** Assume $|v_i|\le mq/2$. Suppose $z,w_i$ are rational $Q$-units, $Q\ge2$, with $z\ne1$ and $z\equiv1\pmod{Q^q}$. Let $\rho_*,\rho_i$ be positive integer $Q$-units bounded by $e^t$ with $\rho_i w_i\equiv\rho_*\pmod Q$. For $\psi(x,y)=z^xw^y$, and its projective height $h(\psi)$ on $\mathcal S$, one has

$$
\frac{\log Q-t}{2}\le \frac{h(\psi)}D+\frac{t}{m+1}+O(m2^m).
\tag{IR10.3}
$$

A $Q$-unit has numerator and denominator prime to $Q$ after reduction, so the congruences use the localization of $\mathbb Z$ away from primes dividing $Q$. Projective height is the logarithm of the largest absolute value among primitive integer coordinates of the indicated evaluation vector. The inequality is immediate if $t>\log Q$, so assume $0\le t\le\log Q$. Put $n=x+\lceil K/2\rceil$. Our bound on $v_i$ implies $n\ge0$ and $n+|y|=O(D)$ on $\mathcal S$. Write $b_{x,y}=\gamma z^n w^y$ for the primitive integral evaluation coordinates. The rational factor $\gamma$ is a $Q$-unit, since all $z^n w^y$ have valuation zero at each prime dividing $Q$ and the coordinates are primitive. Write $f_i=\rho_iw_i/\rho_*$.

Form integer rows indexed by $(r,\nu)$ with $qr+|\nu|<D$, and by $\beta$ with $|\beta|<D/2$, respectively,

$$
A_{r,\nu}(x,y)=\binom nr\binom y\nu,\qquad
C_\beta(x,y)=b_{x,y}\binom y\beta\rho_*^{K-|y|}\rho^{y-\beta}.
$$

Set the second row to zero unless $y\ge\beta$ coordinatewise. A linear dependence would give $P(x,y)+z^n f^y G(y)=0$ on $\mathcal S$, for polynomials of the indicated weighted degrees. Comparing the columns $x$ and $x+1$ eliminates the second term and yields $P(x+1,y)-zP(x,y)=0$ on $\mathcal V$. By Lemma IR10.2 it vanishes identically, and its top weighted part forces $P=0$ since $z\ne1$. The same lemma gives $G=0$. Each family is a basis of binomial polynomials up to nonzero scalar factors. Thus there is a nonzero square integer minor $\Delta$ using all rows.

On expanding $z^n=(1+(z-1))^n$ and $f^{y-\beta}$, the coefficient of $A_{r,\nu}$ in $C_\beta$ is

$$
\gamma\rho_*^{K-|\beta|}w^\beta\binom\nu\beta(z-1)^r(f-1)^{\nu-\beta}\qquad(\nu\ge\beta).
$$

Its divisibility in the localization is at least $Q^{qr+|\nu|-|\beta|}$. Subtract the terms of weight less than $D$ by row operations on the minor. The remaining $C_\beta$ row is divisible by $Q^{D-|\beta|}$, giving integer divisibility of $\Delta$ by the product of those powers.

Write $N_0,N_1$ for the two row counts. Splitting $\nu=2\beta+\epsilon$ with each $\epsilon_i\in\{0,1\}$ gives $N_0\le(m+1)2^mN_1$. Also $\log(N_0+N_1)=O(D)$ from the number of monomials of ordinary degree at most $D$ in $m+1$ variables. The first rows have entries bounded by $\exp(O(D))$. The second have entries bounded by $2^K\exp(h(\psi)+(K-|\beta|)t)$. Hadamard's inequality and the divisibility give

$$
\sum_\beta(D-|\beta|)(\log Q-t)
\le N_1(h(\psi)+qt)+O((N_0+N_1)D).
$$

Now $D-|\beta|>D/2$ and $q/D=1/(m+1)$. Division proves (IR10.3). [Pasten, §§2–3](https://arxiv.org/html/2612.02284v1)

## Dense arcs and good primes

**Lemma IR10.4 (Pasten, Lemma 4.1).** For $N$ distinct residues $j\in J\pmod A$, $X\ge1$ and $0<\xi<1/4$, all but $O((X+A)/(N\xi^3))$ integers $r\in(X,2X]$ have at least $N\xi$ points $rj/A$ in every arc of radius $\xi$ on $\mathbb R/\mathbb Z$, counted with multiplicity.

Use the exponential sum $T_b(r)=\sum_{j\in J}\exp(2\pi i brj/A)$. Orthogonality over a full period gives $\sum_{r=1}^A|T_b(r)|^2\le AN\gcd(A,b)$, because for fixed $j$ at most $\gcd(A,b)$ residues $k$ satisfy $A\mid b(j-k)$. Periodicity gives $\sum_{X<r\le2X}|T_b(r)|^2\ll (X+A)Nb$ for $b\ge1$.

To detect an arc deficit, use the convolution of the indicator of $[-3\xi/4,3\xi/4]$ with the indicator of $[-\xi/4,\xi/4]$ divided by $\xi/2$, on the circle. It is at most one, supported in $[-\xi,\xi]$ and has mean $3\xi/2$. Its Fourier coefficients satisfy $|\widehat f(b)|\ll\min(\xi,1/(\xi b^2))$ for $b\ne0$ by the two interval integrals. If an arc centered at any $x$ contains fewer than $N\xi$ points, the sum of the translate of this function is short of its mean by at least $N\xi/2$. Absolute convergence of the Fourier series therefore gives $\sum_{b\ge1}|\widehat f(b)||T_b(r)|\gg N\xi$. In the $\ell^2$ norm over $r$ the left side is at most

$$
C\sqrt{(X+A)N}\sum_{b\ge1}|\widehat f(b)|\sqrt b
\ll \sqrt{(X+A)N/\xi}.
$$

Squaring and comparing proves the exceptional-set bound. This uses Pasten's second moment with a supported convolution for the arc test. [Pasten, §4](https://arxiv.org/html/2612.02284v1)

**Lemma IR10.5 (Prime counts in the selection intervals).** Intervals of length $Z\ge3$ contain $O(Z/\log Z)$ primes with an absolute constant, and $\pi(2X)-\pi(X)\gg X/\log X$ for large $X$.

For the first bound put $z_0=\lfloor Z^{1/10}\rfloor$ and let $G_0=\sum_{r\le z_0}\mu(r)^2/\varphi(r)$. Use sieve weights $\lambda_d$ with $y_r=\sum_{r\mid d,\ d\le z_0}\lambda_d/d=\mu(r)/(\varphi(r)G_0)$. Finite Möbius inversion gives $\lambda_1=1$ and $|\lambda_d|\le z_0^2$. The sum over the interval of $(\sum_{d\mid n,d\le z_0}\lambda_d)^2$ bounds the primes above $z_0$. Counting multiples of $[d,e]$ gives a main term

$$
Z\sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}=Z\sum_r\varphi(r)y_r^2=Z/G_0
$$

and error $O(z_0^6)$. The identity uses $\sum_{r\mid(d,e)}\varphi(r)=(d,e)$. The elementary squarefree count from excluding multiples of $p^2$ is bounded below by a positive constant times its argument, since $\sum_{n\ge2}1/n^2\le3/4$. Partial summation gives $G_0\ge\sum_{r\le z_0}\mu(r)^2/r\gg\log z_0$. The error and the primes at most $z_0$ fit the bound.

For the second bound write $\psi(x)=\sum_{p^k\le x}\log p$ and $\theta(x)=\sum_{p\le x}\log p$. The inequality $\psi(2n)-\psi(n)\le\log\binom{2n}{n}\le2n\log2$ follows by prime-power valuations. Iterating with floors gives $\psi(x)\le2x\log2+O(\log^2 x)$. Conversely $\log\binom{2n}{n}\ge2n\log2-O(\log n)$. The primes at most $\sqrt{2n}$ contribute $O(\sqrt n\log n)$, primes in $(2n/3,n]$ contribute zero for large $n$, and the other primes up to $n$ contribute at most $\theta(2n/3)$. It follows that $\theta(2n)-\theta(n)\ge (2/3)n\log2-o(n)$. This gives the asserted lower prime count.

## The selected-support argument

Write $B=H/(1+L)$. Suppose that the first bound of (IR10.1) fails, so there is a sequence with $\log B/(U/\log U+s\log\log U)\to\infty$. Enlarge the auxiliary $U$ to $U+\sqrt{\log B}$ and relabel it $U$. The failure condition still holds. If the original $U\ge\sqrt{\log B}$, the enlargement changes its cost by at most an absolute factor. Otherwise the new cost is $O(\sqrt{\log B}\log\log(3\log B))$, since $s\le U_{\mathrm{original}}/\log 2$. The new $U$ tends to infinity, and $\log U=o(\log B)$. In the proof put $m=\max(2,\lfloor\log U\rfloor)$ and $\mathcal E=U/m$.

Order $a\le b$ and write $z=-a/b=-\prod_{p\mid ab}p^{e_p}$. Let $A=\max_{p\in S,\ p\mid ab}|e_p|$. For large members of the sequence, the selected contribution to $\log b$ is at least $H-\log2-L\ge H/2$, so

$$
H/(2U)\le A\le H/\log2.
$$

Put $d=\lfloor H/(4U)\rfloor$ and let $Q_0=\prod_{p\in S,\ p\mid c}p^{\lfloor v_p(c)/d\rfloor}$. This gives $Q_0^d\mid c$. Rounding down loses at most $dU$, and discarding the other primes costs at most $L$, so $H-L-dU\le d\log Q_0\le H$. In particular $2U\le\log Q_0\le5U$ for large members of the sequence.

### Rounding and a common residue

Put $Y=\lfloor\min(A^{1/4},A/(8m(1+L)))\rfloor$. The lower bound for $A$ and $\log U=o(\log B)$ give $\log Y\gg\log B$. For $1\le j\le Y$, let $f_p(j)$ be a nearest integer to $je_p/A$ and put $\epsilon_p(j)=f_p(j)-je_p/A$. At omitted primes of $ab$ we have $f_p(j)=0$ because $|e_p|\le L/\log2$ and $Y/A\le1/(8m(1+L))$. At selected primes of $ab$, divide $[-1/2,1/2]$ into intervals of width at most $1/m$, assigning endpoints consistently. There are at most $(m+2)^s$ boxes and their logarithmic count is $o(\log Y)$ by the failure condition.

Put $G=\min(\tfrac14\log Y,\tfrac12\log Q_0)$. Group pairs $(j,\rho)$, $1\le j\le Y$ and $1\le\rho\le\lfloor Q_0e^{-G}\rfloor$, by the box and by the residue of $\rho\prod_{p\mid ab}p^{f_p(j)}\pmod{Q_0}$. These residues are defined because $ab$ is prime to $Q_0$. The pigeonhole principle gives a class of at least $Y^{1/2}$ pairs for large sequence members, since $e^{-G}\ge Y^{-1/4}$ and the box count is $Y^{o(1)}$. The indices in this class are distinct, since for fixed $j$ the unit factor is invertible modulo $Q_0$ and $\rho<Q_0$.

Let $g$ be the gcd of their common residue with $Q_0$. It is $\gcd(\rho,Q_0)$ for every selected pair. Divide the correction integers and the modulus by $g$, call the new modulus $Q$, and keep $\rho$ for the new corrections. They are $Q$-units, their products with the same prime monomials are congruent to a common unit modulo $Q$, and $1\le\rho\le Qe^{-G}$. Set $t=\log Q-G\ge0$. Since $Q\mid Q_0$, it follows that $Q\ge2$, $Q^d\mid c$ and $t\le5U$. Moreover $G/\mathcal E\to\infty$ because both $\log Y/\mathcal E\to\infty$ and $\log Q_0/\mathcal E\ge2m$.

### A prime giving all the required arcs

Let $J$ be the selected indices and $N=|J|$. Set $X=d/2$, and partition the integers in $(X,2X]$ into consecutive blocks of length $\lfloor\sqrt X\rfloor$ with at most one final shorter block. Call $q$ bad if some arc of radius $1/(4m)$ contains fewer than two of the points $qj/A$ for $j\in J$. In a block with a bad integer $q$, every integer $r$ in the same block has fewer than two points in the arc of radius $1/(8m)$ at the same center. Indeed the points move a distance at most $\sqrt X Y/A\ll A^{-1/4}=o(1/m)$ because $X\ll A$. And $N/(8m)>2$ on the sequence. Lemma IR10.4 applies since the selected indices are distinct modulo $A$. It bounds the total length of the bad full blocks by $O((X+A)m^3/N)=o(X)$, using $A/X\ll U$ and $N\ge Y^{1/2}$. Lemma IR10.5 then bounds the primes in these blocks by $o(X/\log X)$. The final block contains at most $\sqrt X$ integers, so the dyadic lower bound in Lemma IR10.5 yields a good prime $q$ with $d/2<q\le d$.

Fix a selected index $j_*$. For each $0\le i<m$, the good-prime property lets us take a distinct $j_i$ in the arc of radius $1/(4m)$ about $qj_*/A+i/m$, with $j_i\ne j_*$. The arcs are disjoint, and the arc for $i=0$ contains at least two indexed points. Write $\lambda_i=(j_i-j_*)/A$. We obtain $v_i\equiv i\pmod m$ with $|\lambda_i-v_i/(mq)|\le1/(4mq)$. Since $|\lambda_i|\le Y/A$, we have $|v_i|\le mq/2$ for large members of the sequence. With $w_i=\prod_{p\mid ab}p^{f_p(j_i)-f_p(j_*)}$, the normalized collision gives $\rho_iw_i\equiv\rho_*\pmod Q$. Finally $z-1=-c/b$ and $Q^q\mid c$, so Lemma IR10.3 applies.

### The cost of the omitted primes

On the index set $\mathcal S$ of the height lemma the range of $x+\lambda\cdot y$ is at most

$$
2+2/m+K/(2mq)\le4.
$$

Indeed the strip with $v/(mq)$ in place of $\lambda$ has width $K/(mq)+1=2+2/m$, and the substitution changes each value by at most $K/(4mq)$. The prime exponents of $|z^xw^y|$ are

$$
e_p(x+\lambda\cdot y)+\sum_i y_i\bigl(\epsilon_p(j_i)-\epsilon_p(j_*)\bigr).
$$

For selected primes the differences in the sum belong to an interval of length $1/m$ containing zero. For omitted primes the differences equal $-\lambda_i e_p$ and belong to an interval of length at most $(Y/A)|e_p|$ containing zero. Since $|y|\le K$, allowing unused weight at zero bounds the ranges of these sums by $K/m$ and $K(Y/A)|e_p|$, respectively. Clearing denominators by subtracting the minimum exponent at each prime bounds the projective height by the sum of those ranges weighted by $\log p$. Hence

$$
h(\psi)\le4\log(ab)+\frac{KU}{m}+\frac{KY}{A}L
\le 8H+\frac{K(U+1)}m.
$$

Now $q\asymp H/U$, $K/D=O(1)$ and $t\le5U$, so $h(\psi)/D+t/(m+1)=O(\mathcal E)$. The term $m2^m$ is $o(\mathcal E)$ since $m=\lfloor\log U\rfloor$ eventually. Lemma IR10.3 therefore yields $G/2=O(\mathcal E)$, a contradiction. This proves the first inequality in (IR10.1). For the second, the ordered primes of $S$ satisfy $p_i\ge i+1$, so $U\ge\log((s+1)!)$ and $s\ll U/\log U$. The proof uses elementary estimates with effective constants, which we keep implicit.

## Consequences for selected support

Write $\mathcal G=U/\log U+s\log\log U$ for the original parameters. The theorem gives $H\le(1+L)\exp(C\mathcal G)$ for an absolute $C$.

- For $S=\{p\mid abc:v_p(abc)>H^\theta\}$ with $0<\theta<1$, one has $L\le H^\theta W$. Fix $0<\epsilon<1-\theta$. If $W>H^{1-\theta-\epsilon}$ then $H<W^{1/(1-\theta-\epsilon)}$. Otherwise $L\le H^{1-\epsilon}$ and (IR10.1) gives $\log H\ll_\epsilon\mathcal G$. In particular $0<\theta<1/2$ allows $\epsilon=\theta$ and the exponent $1/(1-2\theta)$ in the polynomial alternative.
- If $L\ll W$ and $U$ is bounded, then $H\ll W$ on that family. More generally, if $L\le W^{1-\epsilon}$ for some fixed $0<\epsilon<1$ and $U\log\log U/\log U=o(\log W)$, the bound would give $H\le W^{1-\epsilon+o(1)}$, which contradicts $W\le3H$ as $W\to\infty$.

### Application to low-dyadic Hodge size

Start with the positive triple defining $H$ and $W$, then use the signed Frey normalization of AHE6 with the same maximum $c$ and the same prime valuations. On the fixed stable field $K$ and $k=1,2,3$, AHE7 equation (5) gives

$$
s(U_E)=-2h_F(E)+\log\operatorname{rad}_{\mathrm{odd}}(abc)+O_K(1),
\qquad h_F(E)\le H/2+O(1).
$$

For the height upper bound one can also scale the raw Frey equation by $x=cX$, $y=c^{3/2}Y$. In the scaled equation the three roots lie in $[-1,1]$. Integrating the area of $dX/(2Y)$ over a fixed disk away from those roots gives a uniform positive lower bound, so the raw invariant differential has area $\gg 1/c$. AHE7's dyadic metric correction is bounded for $k=1,2,3$. [AHE6–7, equation (5) at H06](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/03-stable-frey-cosets-and-galois-dispersion.md)

If the valuations outside the selected set are at most $M\ge1$, then $L\le MW$. With $W-\log\operatorname{rad}_{\mathrm{odd}}(abc)=\log 2$, (IR10.1) yields

$$
s(U_E)\ge -2h_F(E)+\frac{H}{CM}\exp(-C\mathcal G)-O_K(1)
\tag{IR10.6}
$$

for an absolute $C$. Fixed finite exceptional support and bounded outside valuations therefore give a uniform $\delta<2$ in $s(U_E)\ge-\delta h_F(E)-O(1)$ on this restricted family, with constants depending on the support, the outside bound and the fixed stable field.

The qualitative fixed-support conclusion also follows from the classical $S$-adic Subspace Theorem. At infinity use the forms $a,b$. At each selected finite prime use the one of $a,b,a+b$ carrying the valuation and an independent unit form. The product of their absolute values over these places is $\exp(L-H)$. For a fixed set of places there are only finitely many such choices of forms. When $L\le H/2$, the theorem puts the primitive vectors $(a,b)$ in finitely many lines and hence leaves finitely many triples. IR10.6 gives a quantitative dependence on the selected support even when it varies. [Schlickewei, $p$-adic Subspace Theorem](https://doi.org/10.1007/BF01220404)

For BN-01, (IR10.1) supplies an independent height comparison when the omitted log size and selected-support cost are controlled. Relating it to the actual CB100 detector still requires the relation-sensitive cup and its finite and real index bounds. The uniform weak abc estimate and the full fixed or inexpensive-field Milestone 2 remain open. [BN-01 and BN-07](../../BOTTLENECKS.md) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md)
