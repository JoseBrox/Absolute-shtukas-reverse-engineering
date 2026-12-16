# CP118-V. The variance infimum is positive in characteristics two and three

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-118-small-primes-and-crossings.md) · [Question](flag-balance.md) · [Rank consequences](collective-loss.md)

**Refutation of CP115-B (1) at the symmetric point.** Let $p=2$ or $3$, and let $K$ be any field of characteristic $p$, including an arbitrary extension. Give the three lines in each plane (two axes and the diagonal) opposite scores $\pm w_j$, where $w_j\ge0$ and $\sum_j w_j^2=1$. Add scores in the tensor product. For any auxiliary complete flag let $T_i$ be the three induced scores on its uniformly chosen one-dimensional quotient, with the convention of [CP115-D §2](strict-tail.md). Set
$$
 \rho_p^2=\frac{2(p-1)}{(p+1)\log p},\qquad
 d_p=\sqrt{1-\rho_p^2},\qquad
 c_p=\rho_p-\sqrt8\,d_p .
$$
Then in **every** finite length, with arbitrary unequal weights,
$$
        \|T_1+T_2+T_3\|_2\ge c_p,\qquad
        c_2>0.427,\quad c_3>0.106.                              \tag{1}
$$
In CP115-B take $u_i=1/3$. The variance in that question is at least $I(1/3)^2 c_p^2$, where $I(u)$ is the standard normal density at the upper quantile. By the reverse triangle inequality the lower bound for the norm at a nearby coefficient vector $\lambda$ is at least $t c_p-\sum_i|\lambda_i-t|$ for every $t>0$. This also excludes an open neighborhood. No assertion about a positive infimum in characteristic zero or at all primes follows.

## 1. A single scale modulo powers of a prime

The input we need is this special case of [CP117-F](prime-phases.md). For triangular arrays with squared sum one, maximum tending to zero and nonzero entries on one geometric progression $s p^{\mathbf Z}$ at each stage, the normalized kernel of addition of three cuts at fixed **positive** thresholds $b_i$ tends to
$$
                              F(b_1+b_2+b_3),                  \tag{2}
$$
where $F$ denotes the standard normal upper tail. Indeed along a subsequence the common phase converges. Flat lists of length the nearest integer to $1/s^2$ have the same limiting phase, taking $s$ to be the smallest weight. Now use [CP114-G §2](flat-triples.md). This proof works in any prime characteristic by the representation theory cited in CP117-F.

Here is an **independent elementary proof in the two characteristics used below**. It needs no asymptotic decomposition theorem. Use integral score units $s$, and write $V_a$ for a plane with scores $\pm a$. Let $S_a=\operatorname{Sym}^{p-1} V_a$, with its three induced gradings in the three adapted bases. All statements below use simultaneous flags. Direct sums and tensor products mean union and addition of the lists in each color. In the split additive group of such objects we have
$$
  S_a V_{pa}=S_a\,P_p(V_a),\qquad
  P_2(X)=X^2-2,\qquad P_3(X)=X^3-3X .                           \tag{3}
$$
Here a constant one denotes the trivial line. This formal subtraction may only be used with additive invariants. In particular a kernel dimension of addition at prescribed thresholds is additive for direct sums, even after tensoring throughout with a fixed object.

For $p=2$ use $S_a=V_a$ and the symmetric cube splitting [CP116-X (5)](fourth-cut.md). For $p=3$, $S_a=V_a^2-1$ by the symmetric and alternating projections, and
$$
                    V_a S_a^2\simeq 2V_a S_a\oplus S_a V_{3a}.
$$
The last isomorphism has a small matrix certificate. In the symmetric power of degree $e$ use the monomials $X^{e-j}Y^j$, $j=0,\ldots,e$, in this order. Use lexicographic tensor order and the displayed summand order. In the matrix from right to left put zero at unequal weights. At equal weights, in row-major order, put the following 70 entries over $\mathbf F_3$.

~~~text
1021001011111000110202012010110210220220022200110201202001221000210111
~~~

[Verification](../../computations/CP-118/check.py) constructs this $18$ by $18$ matrix, checks invertibility and commutation with $Y\mapsto Y+X$ on every factor. Equivalently the entries of the shear on a factor are $\binom{j}{i}$ in row $i$, column $j$. The twist has the same shear since the coefficients are in the prime field. The first and second flags are opposite so equality of weights already handles both. The shear takes the second high line to the diagonal. Thus the certificate suffices over every extension. Rearrangement gives (3). These small identities are instances of the Frobenius splitting underlying CP117-F.

Suppose the active weights in units $s$ are $p^i$ with $0\le i\le h$. Tensor once with each $S_{p^j}$ for $0\le j<h$. The total padding range in real units on either side of zero is at most $s(p^h-1)$. Downward substitution of (3) expresses the padded product as an integral linear combination of flat powers of $V_1$. The factor $S_{p^j}$ stays available through **all** substitutions at level $j+1$, since it occurs on both sides. Finally write each $S$ in terms of its plane. All the resulting flat lengths have the same parity as the padded highest weight, since each substitution preserves parity.

Round each threshold in integral units up to its first allowed weight $q_i$ of that parity. On every flat length $m$ in the expression, the unnormalized relation dimension equals the number of weights at least $q_1+q_2+q_3-2$ with multiplicities. Indeed [CP114-G (2)](flat-triples.md) gives this with largest low counts $(m-q_i)/2$. If some $q_i>m$, both sides are zero since the other two thresholds are positive integers and the corresponding pair is direct. This also covers length zero. By additivity the **same equality** holds for the padded object. There is no estimate on a sum of absolute multiplicities.

The unpadded signed score has a standard normal limit by the product of cosines. The padding scores have maximum absolute value tending to zero. Giving them zero instead changes each cut by at most the normalized mass of a vanishing band, and the relation dimension by at most the sum of those changes. The padding with zero scores just repeats the original problem. Rounding and the correction $2s$ also vanish, proving (2).

## 2. Transfer to every auxiliary flag on a single progression

For a fixed finite normalized list on one progression, we claim
$$
                     \|T_1+T_2+T_3\|_2\ge 1.                    \tag{4}
$$
Write the list in integer units $p^i$ and call the squared sum in those units $L$. Repeat the entire template $N$ times and append $\lfloor NL(1-t)/t\rfloor$ ordinary planes of weight one, for fixed $0<t<1$. Normalize globally. The whole list still has a single phase, so the limit for the three equal cuts at one is $F(3)$ by (2). Inactive factors are harmless dimension repetitions.

Apply the auxiliary flag to the $N$ copies separately using [CP115-D (2)](strict-tail.md). The residual thresholds after grading are shifted by a vector tending to a centered Gaussian of covariance $t\operatorname{Cov}(T)$. The remaining flat block has variance tending to $1-t$. If the shifts all have absolute value below $1/2$, the residual thresholds are positive and the relation fraction tends to the tail at their sum divided by $\sqrt{1-t}$, uniformly on this compact box by monotonicity and continuity of (2). Else bound by three. Each shift has variance $t$ in the limiting Gaussian. Integrating the unrestricted tail by Gaussian convolution gives
$$
       F(3)\le F\left(\frac{3}{\sqrt{1-t+t\|T_1+T_2+T_3\|_2^2}}\right)
                           +18F(1/(2\sqrt t)).
$$
The error is $o(t)$. A squared norm strictly below one makes the derivative of the first term at zero strictly negative, impossible. This proves (4). Equality is possible by ordering an axis word basis. In particular Frobenius extends the flat obstruction to lists arbitrarily far from flat.

## 3. Rounding arbitrary weights

For a uniform translate of the lattice $(\log p)\mathbf Z$ in log coordinates round each positive $w_j$ to the unique $v_j$ on this lattice after exponentiation satisfying
$$
                \frac{2}{p+1}\le\frac{v_j}{w_j}<\frac{2p}{p+1}.
$$
Keep zeros fixed. Each ratio separately is log-uniform on that interval, so its first and second moments are **both** $\rho_p^2$. Therefore some common translate gives $\|v-w\|^2\le d_p^2$. Orthogonal projection to the line of $v$ gives for $y=v/\|v\|$ the correlation $\langle w,y\rangle\ge\rho_p$. Moreover $\max y_j\le p\max w_j$. Only a common translate works for (4).

Use the same auxiliary flag for $y$ and $w$. The induced score list of each arm is one-Lipschitz in $L^2$ as a function of the coefficient vector by [CP115-B §6](flag-balance.md). On a segment it is piecewise a fixed permutation of the word scores, continuous at ties, with speed equal to the Euclidean speed. Thus the inner product of the two unit score lists on each arm is at least $\rho_p$.

In the Hilbert direct sum of the three score spaces, divide the triples by $\sqrt3$ to obtain unit vectors $X$ for $w$ and $Y$ for $y$. Let $D$ project orthogonally to the common diagonal. Then $\|DY\|\ge1/3$ by (4), and $\langle X,Y\rangle\ge\rho_p$. The angle to the diagonal can increase by at most $\arccos\rho_p$ on going from $Y$ to $X$, by the unit-sphere triangle inequality applied to $DY/\|DY\|$. Consequently
$$
             \tfrac13\|T_1+T_2+T_3\|_2=\|DX\|
                       \ge \rho_p/3-\sqrt{8}\,d_p/3.
$$
This proves (1). The sign test is $\rho_p^2>8/9$. It succeeds at two and three and fails already at five. We have refuted the all-characteristics strategy, without assuming the harmonic packet has zero rational kernel or that every rank defect costs torsion.
