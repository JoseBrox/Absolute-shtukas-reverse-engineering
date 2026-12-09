# CB78. The dyadic boundary at depths four modulo eight and shorter prescribed-prime progressions

## Proposition 1. The nondivisible unit exponents at depths four modulo eight

Use the actual A136/A146 Tate coefficient, its free integral cohomology image, and its three marked classes. Write $q=t^2$, $t=(-1)^\delta 2^d5^v$, $d\equiv4\pmod8$, $k\ge4$, $4\mid k$, $n=v_2(k)$, $u=v_2(v)\in\{0,1\}$, and $g(d)=\lfloor\log_2(d-1)\rfloor-1$. Put $\epsilon=1$ for powers of two $k$ and zero otherwise. For both signs and every such $v\in\mathbb Z_2$, all five original marked orders are
$$
 (s,b,b_{\rm mix},w_2,w_3)=(d+2,1,1,d+3+\epsilon,d+4+\epsilon)
 \qquad\text{if } n\ge d-u-g(d).
$$
A174 gives these entries at $n\ge d+1$. The argument below proves the stated threshold by using the extra positive-row precision in A181 and estimating the actual coefficients of each translation correction. At $d=4$ the thresholds are four for odd $v$ and three for $v_2(v)=1$. At $d=12$ they are ten and nine respectively. A181 already gives the sharper divisible-$v$ and $8\mid d$ thresholds, the all-weight valuation split on $d\mathbb Z_2$, and the fixed-weight value $b_{\rm mix}=v_2(d)$ in its stated large-depth range. [A174’s full table](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c8b173ac3ff9e8c38e35aa94d2c6738ee4181e2c/checkpoints/F0-5c-A33-all-even-depths.md) · [A181’s root descent and fixed-weight range](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dee753ded025b1ada4a0b45c316da0e57eb9ce28/checkpoints/F0-5c-A33-subthreshold-dyadic.md).

**Finite precision.** Put $d'=d/2^u$, $v'=v/2^u$, $\tilde c=d'c_2+v'c_5$, $z=v'c_5$. In the basis $b_i=(e_0-\delta e_1)^{k-i}e_1^i$ with the common Tate twist understood, take A174’s four generators $(\chi,c_2,\tilde c)=(-1,0,0),(5,1,0),(1,2,0),(1,0,1)$. Write them as $S,F,U,D_5$. Since $v'$ is a unit the same generators apply at $u=0$. The first two act diagonally, $U$ is the identity and $D_5$ translates the top basis vector by $2^{u+1}e_1$. Put $\mathcal U=e_0^k$, $\mathcal V=(e_0+e_1)^k$,
$$
 h=\frac{\log_5(1-t)\mathcal U-\log_5(1+t)\mathcal V}{2^{d-2}v'},\quad
 h_0=2H_0,\qquad M=3-u.
$$
Here $H_0$ and $h_k$ are units. Each interior $h_i$ has the parity of $\binom ki$ since the two shifts are $\delta,\delta+1$, one odd and the other even. The divided relation $\widetilde H=H'/2^{d-2}$ has integral residue $z h\bmod 2^M$. Indeed A181's positive norm gives the required raw precision $d-2+M=d+1-u\le n+1+g(d)$, and all later odd rows vanish at this precision. The coefficient $\rho/2^{d-2}$ of $Z'$ has valuation four. For the other marks A174 gives $Z'=c_2 b_k\bmod8$ and $\eta=2^u\tilde c\mathcal U+Kc_2b_k\bmod4$ with $v_2(K)=1$. In these last two calculations $n\ge3$ suffices for the cyclotomic residue, the positive rows, and A174's sign coboundary. This argument uses improved precision only for the positive signed moments.

**Divisibility tests.** At modulus $J=2^j\le8$ the plane or mixed test after clearing the primitive relation asks for a rational cochain with integral coboundary congruent to
$$
 Cc_2 b_k + A\tilde c\mathcal U - m z h .
$$
The choices below have $v_2(A)=u+1$ and $2^u\mid m$. Conversely for any candidate multiplier, initially the top $D_5$-row gives $A-mh_0=0$ only modulo $2^{\min(j,M+v_2(m))}$. If $v_2(m)<\min(u,j-1)$, the left side has valuation $1+v_2(m)$, contradicting $M\ge2$. Hence $M+v_2(m)\ge j$, by $M+u=3$. The full-precision reduction is therefore necessary for every candidate. In addition to this top equation, $S,F$ force $C\mathbf1_{i=k}+d'mh_i=0\bmod J$ for every even $i$: at $S$ the zero target gives $2x_i\in J\mathbb Z_2$, which kills its $F$-coboundary.

These conditions suffice for the stated choices. At $D_5$ put $r_i=A\mathcal U_i-mh_i$ using the actual coefficients. For $i>0$ these are integral multiples of $2^u\binom ki$. Each odd row thus vanishes modulo $J$. For each nonzero even row $i>0$ add $r_i b_{i-1}/(2^{u+1}(k-i+1))$ to the rational cochain. It is fixed by $S,U$. Its $F$-coboundary has valuation at least $n+1$ from $v_2(5^i-1)=2+v_2(i)$ and $i\binom ki=k\binom{k-1}{i-1}$. The first translation coefficient is $r_i b_i$. A later step $l\ge2$ (hence $i<k$) has coefficient
$$
 r_i2^{(u+1)(l-1)}\binom{k-i}{l-1}/l .
$$
Its valuation is at least $u+n+(u+1)(l-1)-v_2(l-1)-v_2(l)\ge n$. This follows from $(k-i)\binom ki=k\binom{k-1}i$ and $(l-1)\binom{k-i}{l-1}=(k-i)\binom{k-i-1}{l-2}$. All error terms vanish modulo $J$. The $U$ target is twice the diagonal condition and the odd diagonal targets vanish. The initial test for the relation alone at $J=2$ uses odd $m$. Removing $2^u$ from the coefficient estimate leaves bounds $n+1-u$ and $n$, sufficient at this level.

It follows that $\widetilde H$ is divisible by two, and its top $D_5$-row obstructs division by four. Thus $s'=d-1$. If $2Z'-m\widetilde H$ were divisible by four, its top would force $m$ even and the bottom diagonal would require $2+d'mh_k=0\bmod4$, which fails. Hence $b'=0$. The plane test $2\eta-m\widetilde H$ has $A=2^{u+1}$, $C=2K$. Choose $m=2^u/H_0$ at $J=4$ and, for powers of two, at $J=8$. Here $d'm=d/H_0$ has valuation two, the bottom terms cancel modulo eight, and for powers of two only the bottom of $h$ is odd. For nonpowers a successful test modulo eight would force $m=2^u/H_0\bmod4$ by its top; some even interior $h_i$ is odd by a proper binary digit of $k$, contradicting the diagonal equation. The valuation row bounds the plane order by two, hence $c_{\rm pl}=1+\epsilon$.

For a power of two, division of the plane by four now splits the unit valuation row, giving $b'_{\rm mix}=0$. For a nonpower only one mixed increment is possible by valuation. It would require $4Z'-2l\eta-m\widetilde H$ divisible by eight with odd $l$. The top forces $m=-2^u l/H_0\bmod4$, and again the odd interior coefficient violates the necessary diagonal equation. Thus $b'_{\rm mix}=0$ in both cases. Restoring the original factors by A146 gives the displayed five orders. For instance $d=4,v=2,k=8$ gives $(6,1,1,8,9)$. The still lower weight valuations in this nondivisible chamber remain open in general. [A146’s original scalings](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/checkpoints/F0-5c-A28-trace-pairing-even-dyadic-weighted-mass.md).

## Proposition 2. Shorter progressions for prescribed prime depths

Let $m$ be coprime to ten, $H=2\log m\to\infty$, $X=m^2$, $D\to\infty$ integral and $w=H/D$. A177 sets $a=m$, $X\le b\le2X$, $c=a+b$. Its two congruences at 2 and 5 put $b$ in one arithmetic progression with step coprime to $m$ and with $N\asymp e^{2w}$ candidates. They impose deep primes on the $b,c$ channels while the prime powers of $m$ lie on the $a$ channel of every primitive solution. Uniformly for arbitrary $m$ coprime to ten, its asymptotic primitive count and density-one avoidance of extra depth-$D$ primes hold if $w/\log H\to\infty$. Existence of clean primitive choices holds already for $w\ge C\log H$ with one absolute constant $C$. Taking $D=\lfloor H/(C\log H)\rfloor$ yields some such triples with $\log c-\log\operatorname{rad}(abc)\ge-O(\log H+\log\operatorname{rad}(m))$ by A177's radical estimate. To realize prescribed common windows use cutoffs of at least five and $D$ at most their least deep threshold. The sign of this deficit and the unrestricted distinguished cyclotomic mean remain open. The usual weight-band thresholds impose a smaller $D$. [A177–A178 construction and previous progression lengths](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/edf155c50b602d76334b256001b8947c2b9e89ca/checkpoints/F0-5c-A33-prescribed-factors-and-real-cusp.md).

For an auxiliary integer $k$ coprime to $10m$ impose one residue modulo $k$ on the progression parameter. Include $k=1$ for the unrestricted count. Write $V=\phi(m)/m$. Put $Z=H^2$. The primes of $m$ above $Z$ exclude at most $O(N/(kH)+H)$ candidates, since there are $O(H)$ such primes. For the other primes make disjoint blocks $Z^{2^{-i-1}}<p\le Z^{2^{-i}}$, $i\ge0$, stopping just below 2. There are $b_0=O(\log\log H)$ blocks. The sum of prime reciprocals in each block is at most an absolute $C_0$ by partial summation from Chebyshev's $\pi(x)\ll x/\log x$ on $[\sqrt y,y]$. Each independent block's avoiding density $V_i=\prod(1-1/p)$ is therefore bounded below by an absolute positive constant. In particular $V\gg(\log H)^{-C_1}$, and the product of the $V_i$ differs relatively from $V$ by $O(1/H)$.

Fix $J\ge1$. On each block let $I_i$ be the exact avoidance indicator, $U_i$ its even Bonferroni truncation through degree $2(J+i)$, and $L_i$ its next odd truncation. Pointwise $0\le I_i\le U_i$, $D_i=U_i-L_i\ge0$, and
$$
 \prod U_i-\sum_i D_i\prod_{l\ne i}U_l\ \le\ \prod I_i\ \le\ \prod U_i .
$$
For the independent model with excluded-event probabilities $1/p$, $\mathbb E D_i\le C_0^{2(J+i)+1}/(2(J+i)+1)!$. Thus $\prod\mathbb E U_i=\prod V_i(1+O(\sigma_J))$, and the displayed error sum is $O(\sigma_J\prod V_i)$, where $\sigma_J\to0$. This follows by independence of the blocks, their uniform positive lower density, and summing the factorial tails. The constants are absolute for $J$ sufficiently large.

Every divisor in either polynomial product is at most $Z^{\sum_i 2^{-i}(2(J+i)+1)}\le H^{8J+12}$. In any one product each squarefree divisor occurs at most once and has coefficient of absolute value one. For each divisor $e$ the actual count under the additional residue is $N/(ke)+O(1)$ by the Chinese remainder theorem. The progression parameter ranges over $N$ consecutive integers and every sieve prime excludes one residue. Thus each compatible simultaneous residue has count within one of $N/(ke)$, including when $ke>N$. The total endpoint error is $O((b_0+1)H^{O(J+1)})$ uniformly in the starting point, the chosen residue and $k$. With the large-prime exclusions restored the coprime count is
$$
 {N\over k}V(1+O(\sigma_J)+o(1))+O((b_0+1)H^{O(J+1)}).
$$
Here $O(N/(kH))$ is absorbed using the lower bound on $V$.

For $w/\log H\to\infty$, choose $J\to\infty$ with $J\log H=o(w)$. The $k=1$ count is $(1+o(1))NV$. For any auxiliary $p\nmid 10m$ the progression step is invertible modulo $p^D$, so the two conditions $p^D\mid b$ or $p^D\mid c$ prescribe two residue classes. There are at most $(3X)^{1/D}=O(e^w)$ candidate primes. Hence their total error divided by $NV$ is $\exp(-w+O((J+1)\log H+\log\log H))=o(1)$; the main terms cost at most $(2+o(1))\sum_{p\ge3}p^{-D}=o(1)$. For existence at $w\ge C\log H$, first fix $J$ with $O(\sigma_J)<1/4$, then choose absolute $C$ sufficiently large that the same total relative endpoint error tends to zero. A fixed positive proportion of $NV$ remains. In fact the proportion of primitive choices carrying an unprescribed deep prime still tends to zero; only the full asymptotic evaluation of the primitive count is dropped.

## Verification

Run the following command from the repository root.

```sh
python3 -B research/grh-comparison/check_dyadic_weight_thresholds.py
```

The checker reads A32’s original cochain generator and modular solver at its pinned Git revision, verifies the source digest, and uses standard Python. With a checkout containing only main, pass `--a32 /path/to/check_dyadic.py` with that exact file. The depth-four boundary grid covers $k=8,24$ at $u=1$ and $k=16,48$ at $u=0$, both signs, with 44 original-basis primal or dual certificates. At depth twelve and its new thresholds it checks 12 explicit plane witnesses on all four generators and four exhaustive top/diagonal obstructions. These checks use the proved positive-root reduction and the necessary scalar divisibility whenever extra norm digits are unavailable. [Checker](check_dyadic_weight_thresholds.py) · [Pinned A32 dependency](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/computations/A32/check_dyadic.py).

The same script checks the sieve arithmetic on finite progressions. It tests 642 pointwise Bonferroni inequalities, 4,096 squarefree-divisor CRT counts, including composite moduli larger than the interval, and 30 additional prime-power residue conditions on primitive candidates. The uniform error estimate and the sum over all large primes are supplied by Proposition 2.
