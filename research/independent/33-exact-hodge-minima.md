# IR31 — Exact Hodge minima in short intervals of Frey parameters

BN-07. In [IR30](32-cubic-hodge-obstruction.md) a particular integral lift sufficed for an upper bound on the minimum. Here we prove that the lift is the **unique minimizing lift** on many curves, and compute the minimum to leading order. One variant also determines the entire conductor. We use only the semistable comparison and conventions of IR30. The short-interval estimates are proved below.

## 1. Statement

Let $D=3^n$ with $n$ even, and let $K_0$ be a sufficiently large absolute constant. At each of the two scales

$$
 X=K_0 D^\theta,\qquad \theta=3/13,\ 6/13
$$

there are $\gg X$ integers $g\in[X,2X]$ giving semistable Frey curves of pairwise distinct $j$-invariants as follows. Put

$$
 A=(D-g)/2,\quad B=(D+g)/2,\quad C=(D^2+3g^2)/4,\qquad
 L=B^3,\quad R=A^3,\quad H=L+R=DC .
$$

Take the curve $y^2=x(x+L)(x-R)$ of IR30. The chosen $g$ have $A/8$ and $B$ odd and squarefree, and $\gcd(D,g)=1$. On the actual truncated ordinary extension the raw coefficient $m_0=gAB$ gives the unique minimizing lift, with

$$
 \boxed{e^{s(U_E)}=\kappa g/D+O((g/D)^3)},\qquad
 s(U_E)=-\frac{2(1-\theta)}3 h_F(E)+O(1),
 \tag{1}
$$

where $\kappa=(3f'(1/2)-1)/(2w(1/2))>0$ is as in IR30. The two coefficients in (1) are $20/39$ and $14/39$. At $\theta=6/13$ the selected $g$ also have $C/3$ squarefree and the conductor is exactly

$$
 N=ABC/4\asymp H^{4/3}.
 \tag{2}
$$

At both scales one can require at least $\tfrac12\log\log D$ distinct prime divisors in each of $L,R,H$. The dyadic valuation of $R$ is nine. The prime three has depth $n+1$ in $H$. These are compact real shapes. In particular (2) exhibits the failure of sharp Hodge separation even for curves with conductor well above the target height scale.

## 2. A short-interval estimate

We give details of the exponential-sum input, using the classical van der Corput second and third derivative arguments. Throughout this section $Z\to\infty$ and $c$ is one of $2,4$.

**Lemma.** Put $Y=K Z^{3/13}$ with fixed $K\ge1$. The number of pairs of positive integers $q,b$ with

$$
 q>Y\sqrt{\log Z},\qquad |c b q^2-Z|\le 12Y^2
 \tag{3}
$$

is at most $C_0 Z^{3/13}+o_K(Y)$, with $C_0$ independent of $K$. The same estimate holds for $Y=K Z^{6/13}$ if the right hand side of the inequality in (3) is replaced by $12Y$.

For the last assertion one can count $b\ll Z/Y^2$ directly. For each such $b$ the interval for $q$ has length $O(Y/\sqrt{bZ})=o_K(1)$. The number of choices is $O_K(Z^{1/13})=o_K(Y)$.

For the first assertion the part $q\ge Z^{2/5}$ is $O(Z^{1/5})$. Indeed $b\ll Z^{1/5}$ and each interval now has length $O(Y^2/\sqrt{bZ})=o_K(1)$. Below this cutoff split into dyadic intervals $Q\le q<2Q$ starting at $Y\sqrt{\log Z}$. Each $q$ has at most one possible $b$, and it satisfies

$$
 \|F(q)\|_{\mathbb R/\mathbb Z}\le \eta,\qquad
 F(t)=Z/(ct^2),\qquad \eta=12 Y^2/Q^2 .
$$

Let $e(x)=\exp(2\pi i x)$ and $S_h=\sum_{Q\le q<2Q} e(h F(q))$. For integral $J$ with $1\le J\le1/(2\eta)$ the count is

$$
 \ll Q/J+J^{-1}\sum_{h=1}^J |S_h|.
 \tag{4}
$$

Indeed $J^{-1}|\sum_{0\le j<J}e(jx)|^2$ is at least $4J/\pi^2$ for $\|x\|\le1/(2J)$.

Here are the two estimates we use:

$$
 |S_h|\ll (hZ)^{1/2}/Q+Q^2(hZ)^{-1/2},\qquad
 |S_h|\ll (hZ)^{1/6}Q^{1/6}+Q^{4/3}(hZ)^{-1/6}.
 \tag{5}
$$

For the first, the second derivative has size comparable to $\lambda=hZ/Q^4$. On any interval of length at most $Q$ where $|F_0''|\asymp\lambda$, one has the bound $O(Q\sqrt\lambda+\lambda^{-1/2})$ for the sum with phase $F_0$. For $\lambda$ small, remove the intervals where $F_0'$ is within $\sqrt\lambda$ of an integer. There are $O(1+Q\lambda)$ of them by monotonicity and each costs $O(\lambda^{-1/2})$ terms. On each remaining interval the first derivative estimate is $O(\lambda^{-1/2})$. To see this, discard at most two endpoints and telescope $e(F_0(j+1))-e(F_0(j))$ with coefficients $1/(e(F_0(j+1)-F_0(j))-1)$. Their supremum and total variation are $O(\lambda^{-1/2})$, since the phase increments vary monotonically in one unit interval at distance at least $\sqrt\lambda$ from the ends. For larger $\lambda$ the trivial bound suffices.

For the second estimate take $\lambda=hZ/Q^5$. If $\lambda\ge1$ it is immediate. Otherwise set $V=\lceil\lambda^{-1/3}\rceil$, which is at most $Q$ for large $Z$ in the range considered, since $Q^2\ll Z^{4/5}$. Cauchy–Schwarz on the average of $V$ translates of the sum, with summands extended by zero, gives

$$
 |S_h|^2\ll Q^2/V+(Q/V)\sum_{j=1}^{V-1}
 \left|\sum_{Q\le q<2Q-j} e(h(F(q+j)-F(q)))\right|.
$$

The differenced phase has second derivative comparable in absolute value to $j\lambda$. Inserting the preceding estimate and summing the powers of $j$ gives $O(Q^2\lambda^{1/3}+Q\lambda^{-1/3})$ for the square, proving (5).

For $Q\le Z^{4/13}$ take $J$ to be the integer part of $\min((Q^5/Z)^{1/7},1/(2\eta))$, using the third derivative bound. For $Z^{4/13}<Q\le Z^{2/5}$ take the same minimum with $(Q^4/Z)^{1/3}$ and use the second derivative bound. Both choices tend to infinity. In the first range (4) is at most a constant times

$$
 Z^{1/7}Q^{2/7}+Z^{-1/7}Q^{17/14}
       +Y^2/Q+ Z^{-1/6}Y^{1/3}Q .
$$

In the second range it is at most a constant times

$$
 Z^{1/3}Q^{-1/3}+Z^{-1/3}Q^{4/3}
       +Y^2/Q+ QY Z^{-1/2}.
$$

In each expression the last two terms cover the cap on $J$. Summing geometrically, the terms independent of $Y$ contribute $O(Z^{3/13})$, with the first two powers in the first range equal to $Z^{3/13}$ at the transition. The caps cost $O(Y/\sqrt{\log Z})+o_K(Y)$. This proves the lemma.

## 3. Squarefree conditions

Impose $g\equiv D-16\bmod32$ and $3\nmid g$. Then $v_2(A)=3$, $B\equiv1\bmod4$, $v_3(C)=1$ and $A,B,C$ are pairwise coprime. The three integers $A/8,B,C/3$ are prime to six. At the smaller scale sieve $A/8,B$ for squarefreeness, and at the larger scale sieve all three.

At $p\ge5$ at most four residue classes modulo $p^2$ are excluded. The two linear roots are distinct and the quadratic, if used, has only simple roots modulo $p$, disjoint from them. For any fixed cutoff $P$ the Chinese remainder theorem thus leaves at least

$$
 \left(\frac1{48}\prod_{p\ge5}(1-4/p^2)\right)X+O_P(1)
$$

candidates after sieving through $P$. The constant in parentheses is positive. Primes $P<p\le X\sqrt{\log D}$ remove $O(X/P)+o(X)$ candidates by the same root counts and the elementary prime counting bound $\pi(x)\ll x/\log x$. For the remaining primes use (3):

* For $A/8,B$ use $Z=D$, $c=2$, $Y=X$, since a divisor $q^2$ of $A$ or $B$ gives $2bq^2=D\pm g$. Either sign costs at most one $g$ per pair.
* For $C/3$ at the larger scale take $Z=D^2$, $c=4$, $Y=X$, as $4bq^2=D^2+3g^2$. The change from $\sqrt{\log D}$ to $\sqrt{\log Z}$ in the cutoff costs only $o(X)$ by the preceding elementary count.

Thus the loss beyond the elementary cutoff is at most an absolute constant times $X/K_0+o_{K_0}(X)$. Taking $P$ and $K_0$ sufficiently large and fixed gives $\gg X$ choices.

## 4. A lower bound for the radical of $C$ at the smaller scale

Here $X=K_0D^\theta$ with $\theta=3/13$. We prove that, apart from $o(X)$ values of $g$ under consideration, $\operatorname{rad}(C)> X D^\eta$ for some absolute $\eta>0$. This part uses just counting.

Write $C=\prod_{j\ge1} a_j^j$ with squarefree, pairwise coprime $a_j$. For any fixed radical $r\le D^3$, the number of exponent assignments for products at most $D^3$ is $D^{o(1)}$ uniformly. Indeed $\omega(r)=O(\log D/\log\log D)$ by the factorial bound, and the number is at most $\binom{\lfloor 3\log_2 D\rfloor}{\omega(r)}$ by counting positive exponents of bounded sum. This disposes of radicals below $D^{\theta/2}$.

Fix an integer $J>12/\theta$. The product of $a_j$ for $j>J$ is at most $D^{3/J}$. Hence if the radical is at least $D^{\theta/2}$, there is some $j\le J$ with $a_j\ge D^\beta$, $\beta=\theta/(4J)$. If also $\operatorname{rad}(C)\le X D^{\beta/2}$, then the radical of the remaining factors is at most $X D^{-\beta/2}$. There are at most $X D^{-\beta/2+o(1)}$ choices for these factors at each fixed $j$. For any one choice, $a_j$ is determined if it exists. In fact $4C$ lies between $D^2$ and $D^2+12X^2$, so the interval of possible $a_j$ has length $O(X^2 D^{-2}\cdot X D^{\beta/2})=o(1)$ by the mean value theorem. The positive $g$ is then determined. This proves the assertion with $\eta=\beta/2$.

## 5. Supports and the actual minimum

Apart from $o(X)$ integers $g$ in $[X,2X]$, each of $A,B,C$ on the indicated congruence classes has at least $\tfrac12\log\log D$ prime divisors. For clarity apply the following count to the integer polynomials $D-g,D+g,D^2+3g^2$ before imposing the congruence classes. Count divisibility by primes $5\le p\le X^{1/4}$. The root counts modulo $p$ are one for the linear forms and $1+\chi_{-3}(p)$ for the quadratic. Each mean is $\log\log X+O(1)$. The elementary harmonic prime estimate used here follows by taking logarithms of the Euler products of $\zeta(s)$ and $L(s,\chi_{-3})$ at $s=1+1/\log(X^{1/4})$. The latter tends to a strictly positive value by pairing $1/(3j+1)-1/(3j+2)$. In both cases $\pi(y)\ll y/\log y$ and partial summation bound the cost of replacing $p^{-s}$ by $p^{-1}$ up to $X^{1/4}$ and discarding the tail by $O(1)$. The variance is $O(\log\log X)$ by the Chinese remainder theorem for distinct primes, since the total counting error over pairs is $O(X^{1/2}/X)$. Chebyshev's inequality gives the assertion.

The checks in IR30 §§1–2 hold with $g=B-A$ and $z=g/D$. In particular $m_0=L-BC=gAB$ is divisible by eight and meets all odd-prime requirements. The specified size is the right hand side of (1). The actual conductor is $N=\operatorname{rad}(ABC)=AB\operatorname{rad}(C)/4$. At the larger scale this gives (2). The possible values of $u/H$ are spaced by

$$
 \frac{4N}{H}=\frac{AB\operatorname{rad}(C)}{DC}
                    \asymp \frac{\operatorname{rad}(C)}{D}.
$$

At either scale this is larger than twice the distance from the prescribed shadow to $f(t)$ for all sufficiently large $D$, by §4 or (2). Hence the displayed lift is the unique minimizer. Since $h_F(E)=\tfrac32\log D+O(1)$, (1) follows. Finally $t=L/H$ is strictly increasing with $g>0$ and exceeds $1/2$. The function $256(1-t+t^2)^3/(t^2(1-t)^2)$ is strictly increasing there, as is seen by writing it in terms of $t(1-t)$. This proves distinctness.

The only Hodge input is the semistable comparison used in IR30. [CP-IR31](../../checkpoints/CP-IR31-exact-hodge-minima.md) records finite verification and limitations. The exact minima do not disprove a lower bound with exponent $2/3$ or larger.
