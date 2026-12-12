# IR13 — Complementary cyclic tensor criterion

BS / BN-01. A tensor with vanishing marginals inside a cyclic sum class gives a divisibility estimate for a contraction of common-residue labels. A valuation gap at one word can certify nonvanishing, and repeated restrictions give a stronger obstruction that does not require the coefficient at that word to be a local unit. The constructions below describe which tensor conditions are available over $\mathbb Q$, over $\mathbb Z$ for most words, and modulo a prime. The remaining height problem is to meet the arithmetic and size conditions at the same designated word.

## The contraction and its divisibility

Take integers $Q,N\ge2$ with $\gcd(Q,N)=1$. Let $\mathcal P$ be a finite set of primes prime to $Q$, let $e=(e_p)_{p\in\mathcal P}\in\mathbb Z^{\mathcal P}$, and suppose $z=\pm\prod_p p^{e_p}\equiv1\pmod{Q^q}$ for an integer $q\ge1$. Congruences of rational numbers are in the localization of $\mathbb Z$ away from primes dividing $Q$. For a nonempty label set $J\subset\mathbb Z/N\mathbb Z$, take the representatives $0,\ldots,N-1$. Suppose the labels are

$$
w_j=\rho_j\prod_{p\in\mathcal P}p^{f_{jp}},\qquad
f_j\in\mathbb Z^{\mathcal P},\qquad
0<|\rho_j|\le Qe^{-G},\qquad w_j\equiv u\pmod Q\quad(j\in J),
$$

where $\rho_j\in\mathbb Z$, $G\in\mathbb R$, and $u$ is a unit modulo $Q$. Define the adjusted exponent and its total width by

$$
\delta_{jp}=f_{jp}-\frac{j}{N}e_p,\qquad
E=\sum_{p\in\mathcal P}\left(\max_{j\in J}\delta_{jp}-\min_{j\in J}\delta_{jp}\right)\log p.
$$

Let $1\le r\le k\le q$. A word $\mathbf j=(j_1,\ldots,j_k)$ is ordered. Fix an integer $s$ and let $C$ be an integer array supported on the words with $\sum_{h=1}^k j_h\equiv s\pmod N$. Say that its $r$-slot marginals vanish if, for every set $S$ of $r$ slots and every fixed tuple outside $S$, the sum of $C_{\mathbf j}$ over the entries in $S$ is zero. Entries outside the indicated sum class are zero in these sums. Write

$$
\mathcal C(C)=\sum_{\mathbf j}C_{\mathbf j}\prod_{h=1}^k w_{j_h}\,z^{-(\sum_hj_h-s)/N},\qquad
\|C\|_1=\sum_{\mathbf j}|C_{\mathbf j}|.
$$

**Proposition IR13.1.** If the marginals vanish and $\mathcal C(C)\ne0$, then

$$
k(G-E)\le(r-1)\log Q+\log\|C\|_1.
\tag{IR13.1}
$$

Choose an integer lift of $u$. In the localization used for congruences, $z^{-(\sum_h j_h-s)/N}\equiv1\pmod{Q^q}$, also when the exponent is negative. Expand $\prod_h w_{j_h}$ using $w_j=u+(w_j-u)$. Each term with at most $k-r$ factors $w_j-u$ depends on at most $k-r$ slots, so summing over any $r$ unused slots kills it by the marginal condition. Every other term is divisible by $Q^{k-r+1}$, and $k-r+1\le q$. Thus $\mathcal C(C)$ is divisible by $Q^{k-r+1}$ in the localization.

The exponent of $p$ in each normalized monomial, before the factors $\rho_j$, is

$$
\sum_h f_{j_hp}-\frac{\sum_h j_h-s}{N}e_p
=\sum_h\delta_{j_hp}+\frac{s}{N}e_p\in\mathbb Z.
$$

For each $p$ divide out the minimum of these exponents among words with $C_{\mathbf j}\ne0$. All remaining monomials are integral, and their exponent widths are at most $k(\max_J\delta_{jp}-\min_J\delta_{jp})$. The common rational factor removed is a $Q$-unit. The resulting integer retains divisibility by $Q^{k-r+1}$ and has absolute value at most $\|C\|_1Q^k\exp(-kG+kE)$. If it is nonzero, its absolute value is at least $Q^{k-r+1}$, proving (IR13.1).

For example, for positive coprime $a,b$ with $a+b=c$, take $z=-a/b$ and $Q^q\mid c$. A prime $p$ may be used for a nonvanishing test even if it is outside $\mathcal P$, with $\delta_{jp}=0$ at such a prime. Suppose $s\equiv ki\pmod N$ for $i\in J$ and $v_p(\rho_j)+\delta_{jp}$ is uniquely minimized at $j=i$. If $C_{i^k}$ is prime to $p$, its term is the unique term of least $p$-adic valuation, so $\mathcal C(C)\ne0$.

### A valuation gap without a unit coefficient

**Proposition IR13.2.** Suppose $C\ne0$, $s\equiv ki\pmod N$, and for some prime $p$ and $\gamma>0$,

$$
v_p(\rho_j)+\delta_{jp}-v_p(\rho_i)-\delta_{ip}\ge\gamma\qquad(j\ne i).
$$

Let $1\le m\le k-r+1$. If $(k-m+1)(G-E)>(r-1)\log Q+\log\|C\|_1$, then

$$
p^{\lceil m\gamma\rceil}\mid C_{i^k}.
\tag{IR13.2}
$$

In particular $C_{i^k}=0$ if $m\gamma\log p>\log\|C\|_1$.

Fix any $t<m$ slots to $i$. The restricted array on $k-t$ slots still has vanishing $r$-slot marginals. Its sum class is $s-ti$ and its norm is at most $\|C\|_1$. The hypothesis implies $G-E>0$ and makes (IR13.1) impossible for this restriction if its contraction is nonzero. Thus every such restricted contraction vanishes. The original weights on its words differ from those of the restricted contraction only by the common factor $w_i^t$.

Form the polynomial $F(Y)$ by inserting $Y$ for each occurrence of $i$ in the original contraction and dividing all coefficients by $w_i^k z^{-(ki-s)/N}$. The coefficient of $Y^k$ is $C_{i^k}$. The $t$th derivative at one divided by $t!$ is the sum of the normalized restrictions with exactly $t$ prescribed slots. Hence $F$ has a zero at one of order at least $m$. In the reverse polynomial $X^k F(1/X)$, the coefficient of $X^d$ has $p$-adic valuation at least $\lceil d\gamma\rceil$: every contributing word differs from $i^k$ at $d$ slots, and the valuation changes by the sum of those $d$ label gaps. This polynomial belongs to $\mathbb Z_{(p)}[X]$ and is divisible by $(X-1)^m$ there by monic division. Reducing modulo $p^{\lceil m\gamma\rceil}$ leaves a polynomial of degree less than $m$ divisible by the same monic polynomial. It is zero, so its constant coefficient $C_{i^k}$ is zero modulo that power. This proves (IR13.2).

One way to impose a gap of one is to require an auxiliary prime $\ell\nmid Q\prod_{p\in\mathcal P}p$ that divides every $\rho_j$ for $j\ne i$ and does not divide $\rho_i$. Then the claimed divisibility is by $\ell^m$. This is an extra condition on the available labels. The restriction proof also works for slot-specific weights and designated labels if each slot satisfies the same bounds on the labels, width, and valuation gap, and the designated word belongs to the specified sum class.

## A rational tensor at a designated word

Write $L=|J|$, $M=\binom{k}{r}$, and let $\zeta$ be a primitive $N$th root of unity. Put

$$
\mu=\max_{a\ne0\bmod N}\left|\frac1L\sum_{j\in J}\zeta^{aj}\right|,
\qquad g=1-M(\mu+N\mu^r).
$$

**Proposition IR13.3.** Suppose $g>0$ and $MN/L^r<g$. For any $i\in J$ there is a rational array $C$ in the sum class $ki$, with vanishing $r$-slot marginals and $C_{i^k}>0$, such that

$$
\frac{\|C\|_2}{C_{i^k}}\le\left(1-\frac{MN}{gL^r}\right)^{-1/2}.
\tag{IR13.3}
$$

In $\mathbb C^J$ let $\chi_a(j)=\zeta^{aj}/\sqrt L$. For an $r$-slot set $S$, let $P_{S,a}$ be the orthogonal projection onto $\chi_a^{\otimes S}$ in those slots and the identity elsewhere. Put $H_S=\sum_a P_{S,a}$ and $H=\sum_S H_S$. Fourier inversion on the cyclic partial sum shows that $\ker H$ consists of arrays for which, for every fixed tuple outside $S$, the sums over the $S$-entries vanish separately for each residue of their sum. These are precisely the marginal equations on each sum class. They are rational linear equations and their kernel is the direct sum of its restrictions to the sum classes.

We claim $H^2\ge gH$. In the expansion of $H^2$, the diagonal projection terms give $H$. Terms for disjoint slot sets or the same character are products of commuting projections, so have nonnegative quadratic forms. To bound the others, take $S,T$ with overlap of size $l>0$, characters $a\ne b$, and a vector $v$. The inner product $\langle P_{S,a}v,P_{T,b}v\rangle$ contracts the overlapping slots by a factor at most $\mu^l$ in absolute value. The remaining factors are bounded by the product of the norms obtained by projecting $P_{S,a}v$ onto $\chi_b$ in $T\setminus S$ and $P_{T,b}v$ onto $\chi_a$ in $S\setminus T$. This follows by writing the slots as $S\cap T$, $S\setminus T$, $T\setminus S$, and their complement, and applying Cauchy–Schwarz after taking the indicated contractions. For either $(r-l)$-fold family of character tensors the sum of the projections has norm at most $1+(N-1)\mu^{r-l}$, since its Gram matrix has diagonal one and off-diagonal entries bounded by $\mu^{r-l}$. If $l=r$, the empty tensor gives the bound $N$. Applying Cauchy–Schwarz to the sum over $a,b$ therefore bounds the absolute contribution of all $a\ne b$ for these $S,T$ by

$$
\mu^l\bigl(1+(N-1)\mu^{r-l}\bigr)
\sqrt{\langle v,H_Sv\rangle\langle v,H_Tv\rangle}
\le (\mu+N\mu^r)\sqrt{\langle v,H_Sv\rangle\langle v,H_Tv\rangle}.
$$

Summing over the ordered pairs of slot sets uses $(\sum_S\sqrt{\langle v,H_Sv\rangle})^2\le M\langle v,Hv\rangle$. This proves $H^2\ge gH$, so every positive eigenvalue of $H$ is at least $g$.

Let $e_{i^k}$ be the coordinate vector and let $C$ be its orthogonal projection onto $\ker H$. The projection remains in the specified sum class and is rational, since the defining linear equations are rational. Each projection term has diagonal $L^{-r}$ at $i^k$, so

$$
\|e_{i^k}-C\|_2^2\le\frac{\langle e_{i^k},He_{i^k}\rangle}{g}
=\frac{MN}{gL^r}.
$$

As $C_{i^k}=\langle e_{i^k},C\rangle=\|C\|_2^2$, this proves (IR13.3). The ratio estimate leaves the denominator of $C$ and the cost of clearing it into integers unspecified.

There is a direct tension with narrow exponent masks. If for some $p$ with $e_p\not\equiv0\pmod N$ the values $\delta_{jp}$ lie in an interval of width $\epsilon<1/2$, then $\zeta^{e_pj}=\exp(-2\pi i\delta_{jp})$ for $\zeta=\exp(2\pi i/N)$. These points lie on an arc of angle $2\pi\epsilon$, so their average has absolute value at least $\cos(\pi\epsilon)$. Hence $\mu\ge\cos(\pi\epsilon)$, placing the coherence hypothesis beyond the reach of sufficiently narrow masks.

## Integer tensors for most words

**Proposition IR13.4.** For an integer $B\ge1$, put $R_0=N\binom{k}{r}L^{k-r}$ and $T_B=R_0\log(1+BL^r)/\log(B+1)$. For all but at most $\lfloor T_B\rfloor$ words $\omega\in J^k$, there is an integer array $C$ supported in the sum class of $\omega$, with the required zero marginals, $C_\omega\ne0$, $\|C\|_\infty\le B$, and support of size at most $1+\lfloor T_B\rfloor$. In particular $\|C\|_1\le B(1+\lfloor T_B\rfloor)$.

Use the integer matrix of all marginal equations on the full word set. A row is specified by the $r$ free slots, the fixed exterior tuple, and a residue for the sum in the free slots. Thus there are at most $R_0$ rows, each with at most $L^r$ ones. Suppose there are more than $\lfloor T_B\rfloor$ exceptional words and choose $1+\lfloor T_B\rfloor$ of them. Vectors supported there with entries in $\{0,\ldots,B\}$ give more than $(1+BL^r)^{R_0}$ choices. Every row of a matrix image takes at most $1+BL^r$ values. Thus two vectors have the same image, and their difference is a nonzero kernel tensor with the stated support and norm bounds. Its restriction to the sum class of any nonzero coordinate remains in the kernel, since a fixed row only sees one sum class. This contradicts that coordinate being exceptional and proves the result. The count alone may place the valuation-extremal word in the exceptional set.

## A finite-field certificate for every mask

**Proposition IR13.5.** Suppose $N$ is prime and $r(L-1)>N-1$. Over $\mathbb F_N$, put $c_j=\bigl(\prod_{l\in J,\,l\ne j}(j-l)\bigr)^{-1}$. On any sum class $s$, the array

$$
C_{\mathbf j}=\mathbf 1_{\sum_h j_h=s}\prod_h c_{j_h}
$$

has zero $r$-slot marginals and is nonzero at every word of that class.

The coefficient of degree $L-1$ in the Lagrange interpolation polynomial for $X^d$ gives $\sum_j c_j j^d=0$ for $d<L-1$. With the exterior slots fixed, the indicator of the prescribed sum in the free slots is $1-(\sum_{h\in S}j_h-\nu)^{N-1}$ for the appropriate residue $\nu$. Every monomial in this polynomial has degree less than $L-1$ in some free slot, since its total degree is at most $N-1<r(L-1)$. The weighted sum vanishes by the one-slot identity. All $c_j$ are nonzero, so every supported entry is nonzero. This is a certificate in characteristic $N$. Lifting it to a suitably short exact integer tensor is a separate problem.

## An integer tensor on a subgroup coset

**Corollary IR13.6.** Suppose $J$ contains $i+U$ for a subgroup $U\subset\mathbb Z/N\mathbb Z$ of order $2\le d\le q$, and $i$ is the unique valuation minimum on that coset at some prime as in IR13.1. Then $d(G-E)\le\log Q+\log(d!)$. One can use the width of the coset alone in this inequality.

Take $k=d$, with slots indexed by $h\in U$. For each permutation $\pi$ of $U$, give the word with $h$th label $i+h-\pi(h)$ coefficient $\operatorname{sgn}(\pi)$ and extend the array by zero. Every such word lies in the sum class $di$, and each label determines the assigned column $\pi(h)$ in its row. Thus distinct permutations give distinct words, $C_{i^d}=1$, and $\|C\|_1=d!$. For any two free slots, the other labels specify their assigned columns. If they can be completed, the two completions exchange the two remaining columns and have opposite signs. The ordered two-slot marginals therefore vanish. The diagonal is a unique minimum with unit coefficient, so IR13.1 with $r=2$ proves the assertion. This gives an integral certificate on the indicated structured masks.

## Comparison with the independent height argument

Pasten’s weighted evaluation and determinant argument also begins with a deep congruence for $z$ and common residues for small multiples of rational labels. In IR10 that method yields a selected-support height bound by proving independence of two families of evaluation rows and estimating a nonzero minor. Here vanishing of tensor marginals gives high divisibility of a specific cyclic contraction, with a different nonvanishing problem and no appeal to that determinant estimate. In particular, IR13.3 controls a rational coefficient ratio at the designated word, IR13.4 gives integer shortness outside an exceptional set of words, and IR13.5 gives a characteristic-$N$ witness for that word. The missing step is a simultaneously short integer tensor at an arithmetically useful word for a sufficiently favorable common-residue mask. The uniform height estimate and a comparison to the actual CB100 detector remain open. [IR10 and Pasten’s height method](11-localized-height-bound.md) · [Pasten, arXiv:2612.02284v1, §§2–5](https://arxiv.org/html/2612.02284v1) · [BN-01](../../BOTTLENECKS.md) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md)
