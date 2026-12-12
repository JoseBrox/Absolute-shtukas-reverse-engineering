# IR23 — A sparse test family for marked degree bounds

BN-01 and BN-06, F0.5c. Keep the actual all-channel domain of IR21 and IR22 for both the original and the test triples. In particular use the original indexed integral-image, period, and mixed comparison hypotheses, the CB98 reduced boundary lattice, and CB100's original real Deligne norm. Let $x=(a,b,c)$ be a positive primitive triple, with $a\le b$ and $a+b=c$. Write $h=\log c$, $W=\log\operatorname{rad}(abc)$, and $d_p=v_p(abc)$. Let $\mathcal W(x)$ be the set of all even $4\le k\le K=\lfloor(1+h)^{1/5}\rfloor$ and let $N=|\mathcal W(x)|$. We work at sufficiently large $h$, so $N\asymp K$. At each weight $\mathcal D_k$ is the actual CB100 degree and $I_k$ is the CB98 finite index in the full scaled dual. [IR21](23-abundant-positive-degrees.md) · [IR22](24-index-at-every-weight.md)

Write $j^0_{p,k}$ for the intrinsic cyclotomic order of CB62; it is zero on the trivial tame branch and may be infinite on other branches. The per-weight input from IR22 is

$$
\begin{aligned}
T_k(x)&=\sum_{\substack{p\mid abc\\p\ {\rm odd}}}
  \min\bigl(j^0_{p,k},(2d_p-k-1)_+\bigr)\log p,\\
\log I_k(x)&=T_k(x)+O(R(h,k)),\\
\mathcal D_k(x)&=W-h-T_k(x)+O(R(h,k)),
\end{aligned}
\tag{IR23.1}
$$

where $u_+=\max(u,0)$ and

$$
R(h,k)=h/k+k\sqrt{1+h}\log(2+h)+k^2\log(2+k)
       +\sqrt{1+h}+k\log(2+k+h).
$$

All caps are finite, including at a vanishing cyclotomic class. This estimate uses the actual local intrinsic order, with the original finite index and real norm charged. [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) · [IR22 checkpoint](../../checkpoints/CP-IR22-index-at-every-weight.md)

**Theorem on these inputs.** Define the test family $\mathcal T$ by

$$
\mathcal T=\{(3,C-3,C):32\mid C,\ 3\nmid C,
     \ v_p(C)\ge (\log C)^{1/10}/3\ \text{for every odd }p\mid C\}.
\tag{IR23.2}
$$

For every sufficiently large original $x$ there is a single test $x^*\in\mathcal T$ with height $h\le h^*\le4h+O(1)$ and weight interval containing $\mathcal W(x)$. For every original $k\ge2\sqrt K$,

$$
\begin{aligned}
\log I_k(x) &\le \log I_k(x^*)+O(h^{9/10}),\\
\log I_k(x) &\le (-\mathcal D_k(x^*))_++O(h^{9/10}),\\
\mathcal D_k(x) &\ge W-h-(-\mathcal D_k(x^*))_+-O(h^{9/10}).
\end{aligned}
\tag{IR23.3}
$$

There are at most $\exp(O(H^{9/10}))$ tests with $H\le\log C<2H$. Consequently the uniform full-weight mean index bound $o(h)$ on the original domain is equivalent to the same mean index bound on the test family alone. The uniform full-weight mean negative degree bound $o(h)$ on the original domain is equivalent to the conjunction of $W\ge h-o(h)$ on the original domain and the mean negative degree bound $o(h^*)$ on the test family alone. These equivalences concern the common all-channel domain stated above, with the IR22 inputs on the originals and the tests.

## 1. One test for all the designated weights

Put

$$
m=5+\left\lceil h/\log2\right\rceil,\qquad
C=2^m\prod_{\substack{p\mid abc,\ p\ge5\\d_p\ge\sqrt K}}p^{d_p},\qquad
x^*=(3,C-3,C).
\tag{IR23.4}
$$

The triple is primitive since $3\nmid C$. Its three channels are active: the first at $3$, the third at $2$ since $v_2(C)\ge5$, and the second at an odd divisor of $C-3>1$. The odd factors of $C$ are exactly the indicated factors of the original triple. The exponent of a retained odd prime in $x^*$ is exactly $d_p$, since that prime also cannot divide $3$ or $C-3$. Moreover $m\log2=h+O(1)$ from above, and the added prime-power product has logarithm at most $\log(abc)\le3h$. Thus

$$
h\le h^*:=\log C\le4h+O(1),\qquad K^*\ge K,\qquad K^*\asymp K.
$$

For large $h$, $\sqrt K\ge(h^*)^{1/10}/3$, so the test belongs to (IR23.2).

If $k\ge2\sqrt K$ and an odd prime contributes a positive term to $T_k(x)$, then $2d_p>k+1$ and $d_p\ge\sqrt K$. Also $p\ne3$, because all even weights are on the trivial tame branch at $3$. Each such term therefore occurs with exactly the same exponent and the same weight in $T_k(x^*)$. The remaining terms of $T_k(x^*)$ are nonnegative. It follows that

$$
T_k(x)\le T_k(x^*)\qquad(k\in\mathcal W(x),\ k\ge2\sqrt K).
\tag{IR23.5}
$$

The test in (IR23.4) is chosen before looking at any individual weight or intrinsic order. For (IR23.1) at both heights and these weights, $h/k$ and $h^*/k$ are $O(h^{9/10})$; the remaining terms are $O(h^{7/10}\log(2+h)+h^{2/5}\log(2+h)+\sqrt{1+h})$. Thus all the errors in (IR23.1) on this range are $O(h^{9/10})$. The first line of (IR23.3) follows by (IR23.5). For the second, the test satisfies

$$
W^*-h^*=\log\operatorname{rad}(3(C-3)C)-\log C\le\log3+\log\operatorname{rad} C=O(h^{9/10}),
\tag{IR23.6}
$$

where the last estimate follows from the minimum exponent at an odd prime in (IR23.2). Hence $T_k(x^*)\le(-\mathcal D_k(x^*))_++O(h^{9/10})$ by (IR23.1). Applying (IR23.1) to the original degree now also proves the third line of (IR23.3).

## 2. How many test triples occur

More generally, suppose the exponents at odd primes dividing $C$ are all at least $\eta(\log C)^\beta$, where $\eta>0$ and $0<\beta<1$ are fixed. In the shell $H\le\log C<2H$ the odd radical has logarithm at most $2\eta^{-1}H^{1-\beta}$. It follows that there are at most $\exp(O_\eta(H^{1-\beta}))$ choices of odd radical. For any one of them with $s$ prime factors, its product is at least $(s+1)!$, because the $j$th prime factor is at least $j+1$. The logarithmic radical bound and the factorial estimate give $s=O_{\eta,\beta}(H^{1-\beta}/\log H)$. For each of these primes there are $O(H)$ possible exponents, and there are also $O(H)$ choices of the exponent of two. The exponent count is therefore $\exp(O_{\eta,\beta}(H^{1-\beta}))$. Multiplying the radical and exponent counts proves the asserted shell count at $\beta=1/10$, $\eta=1/3$. It also proves the analogous count at $\beta=1/5$ used below. The restrictions $32\mid C$ and $3\nmid C$ can only reduce the count.

## 3. Quantitative mean and deletion transfers

For an original or a test triple $y$ put

$$
\mathsf I(y)=\frac1{|\mathcal W(y)|}\sum_{k\in\mathcal W(y)}\log I_k(y),\qquad
\mathsf A(y)=\frac1{|\mathcal W(y)|}\sum_{k\in\mathcal W(y)}(-\mathcal D_k(y))_+.
$$

On the original small-weight range $4\le k<2\sqrt K$ we have $\log I_k(x),(-\mathcal D_k(x))_+=O(h)$. In fact $T_k(x)\le2\log(abc)\le6h$, $0\le W\le3h$, and $R(h,k)=O(h)$ on the full weight interval. There are $O(\sqrt K)$ small weights, so their contribution to each normalized mean is $O(h/\sqrt K)=O(h^{9/10})$. Put $N^*=|\mathcal W(x^*)|$. Summing (IR23.3) on the other original weights and using nonnegativity of the test costs gives

$$
\begin{aligned}
\mathsf I(x)&\le \frac{N^*}{N}\mathsf I(x^*)+O(h^{9/10}),\\
\mathsf I(x)&\le \frac{N^*}{N}\mathsf A(x^*)+O(h^{9/10}),\\
\mathsf A(x)&\le (h-W)_++\frac{N^*}{N}\mathsf A(x^*)+O(h^{9/10}).
\end{aligned}
\tag{IR23.7}
$$

Here $N^*/N=O(1)$. The corresponding inequalities for unnormalized sums are obtained by multiplying by $N$, with error $O(Nh^{9/10})$. The mean assertions are on scale $h$ per weight.

For the converse radical implication, $T_k(x)\ge0$ in (IR23.1) gives $(-\mathcal D_k(x))_+\ge(h-W)_+-O(R(h,k))$. On all but $O(\sqrt K)$ original weights the error is $O(h^{9/10})$. Since $(h-W)_+\le h$, averaging gives $(h-W)_+\le\mathsf A(x)+O(h^{9/10})$. Thus a uniform $\mathsf A(x)=o(h)$ implies $W\ge h-o(h)$, and it implies the same negative degree mean bound on the test subfamily by restriction. The sufficiency follows from (IR23.7) and the uniform comparability of both heights and cutoff sizes. The mean index equivalence follows from the first line of (IR23.7), with the reverse implication given by restriction to the tests. This uses no radical hypothesis.

The same proof gives a weight-by-weight deletion bound. For $u\ge0$ let $B^*(u)$ count test weights with $(-\mathcal D_k(x^*))_+>u$. There is an absolute constant $C_0$ on the pinned inputs such that each of the following original sets has cardinality at most $B^*(u)+O(\sqrt K)$:

$$
\begin{aligned}
&\{k\in\mathcal W(x):\log I_k(x)>u+C_0h^{9/10}\},\\
&\{k\in\mathcal W(x):\mathcal D_k(x)<W-h-u-C_0h^{9/10}\}.
\end{aligned}
\tag{IR23.8}
$$

For the first set one may instead take $B^*(u)$ to count test weights with $\log I_k(x^*)>u$. In each bound only test weights that also belong to $\mathcal W(x)$ can cause an exception above the small-weight cutoff. Thus a test deletion of $o(N^*)$ gives a deletion of $o(N)$ on the original, and a test deletion of at most $\delta N^*$ gives at most $\delta N^*+O(\sqrt K)$ original exceptions. A threshold $\epsilon h^*$ transfers to at most $(4+o(1))\epsilon h+O(h^{9/10})$ in the index, and to the corresponding deduction from $W-h$ in the degree. Each transfer uses the single test (IR23.4); there is no union of exceptional weight sets across different tests.

## 4. A smaller test family with a fixed fractional weight cutoff

For any fixed $0<\tau<1/2$, keep in (IR23.4) the factors with $d_p\ge\tau K$ in place of $d_p\ge\sqrt K$. The same height comparison holds. For large $h$ this gives a test from the family with every exponent at an odd prime dividing $C$ at least $(\tau/3)(\log C)^{1/5}$. By the count in §2 this family has at most $\exp(O_\tau(H^{4/5}))$ elements in the shell. Its radical-height difference satisfies $(W^*-h^*)_+=O_\tau(h^{4/5})$. The comparison $T_k(x)\le T_k(x^*)$ holds for every original $k\ge2\tau K$ since a positive cap then requires $d_p>\tau K$. For these weights the error from (IR23.1) is $O_\tau(h^{4/5})$, giving (IR23.3) with that error and (IR23.8) with an additional deletion of at most $\tau K+O(1)$ small weights.

For the means the small-weight contribution is at most $O(\tau h)+O(h^{4/5})$, with the constant of $\tau h$ independent of $\tau$. Thus (IR23.7) holds in this variant with error $O(\tau h)+O_\tau(h^{4/5})$. If the appropriate test mean is $o(h^*)$ for every fixed $\tau>0$ in these families, first take the limiting upper bound for $h\to\infty$ at fixed $\tau$ and then let $\tau\to0$. This recovers the original uniform mean conclusion. The necessity is again by restriction. For the degree equivalence the radical condition on the originals is still required.

The reduction concerns the original CB100 family and its actual degree and index. The test-family mean bounds and the qualitative radical inequality remain open at the stated scope. No unrestricted degree or radical inequality is inferred.
