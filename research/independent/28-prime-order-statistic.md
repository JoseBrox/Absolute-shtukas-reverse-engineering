# IR26 — A prime criterion for the full-weight mean index

BN-01 and BN-06, F0.5c. Keep the actual all-channel domain and the indexed lattice, period and mixed comparison hypotheses of IR21–23 for primitive positive triples $a+b=c>32$. These inputs apply to the original triples and the concentrated tests below. Write $h=\log c$, $W=\log\operatorname{rad}(abc)$, $d_p=v_p(abc)$, and $K=\lfloor(1+h)^{1/5}\rfloor$. At each even $4\le k\le K$, $I_k$ is the actual CB98 index and $\mathcal D_k$ is the degree in the original CB100 Deligne norm. The criterion below uses only the intrinsic cyclotomic orders of CB62; the relation to these detectors uses the two all-weight comparisons of IR22. [IR21](23-abundant-positive-degrees.md) · [IR22](24-index-at-every-weight.md) · [IR23](25-concentrated-degree-tests.md) · [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md)

For an integer $n\ge4$ let $\mathcal W_n=\{k:4\le k\le n,\ k\text{ even}\}$ and $N(n)=|\mathcal W_n|$. Fix $0<\delta<1/4$. For each prime $p\ge5$, let $Q_p(n,\delta)$ be the $\lceil\delta N(n)\rceil$th largest value in $(j^0_{p,k}:k\in\mathcal W_n)$, retaining multiplicities and allowing infinity. Thus at least $\lceil\delta N(n)\rceil$ weights have order at least $Q_p$, and fewer than $\delta N(n)$ have order strictly greater than $Q_p$. Define

$$
\mathcal P(n,\delta)=\{p\ge5:\log p\le n^4/\delta,\ Q_p(n,\delta)\ge\delta n\}.
$$

**Theorem on the pinned arithmetic inputs.** The following prime criterion, quantified over fixed $\delta$, is equivalent to the uniform mean index bound $\frac1{N(K)}\sum_{k\in\mathcal W_K}\log I_k=o(h)$ on the original domain:

$$
\text{For every }0<\delta<1/4,\qquad
\sum_{p\in\mathcal P(n,\delta)}Q_p(n,\delta)\log p=o(n^5)
\qquad(n\to\infty).
\tag{IR26.1}
$$

This criterion is unchanged if, after testing eligibility for $\mathcal P(n,\delta)$, each $Q_p$ in the sum is capped at $\lfloor n^5/\log p\rfloor$. Either version may be tested along powers of two. The uniform mean negative degree bound $\frac1{N(K)}\sum_{k\in\mathcal W_K}(-\mathcal D_k)_+=o(h)$ is equivalent to (IR26.1) together with $W\ge h-o(h)$ on the original domain. A failure of (IR26.1) yields concentrated triples of the form $(3,C-3,C)$ from the IR23 test family with a positive fraction of weights of linear index loss and a positive fraction of weights of linear negative degree.

## 1. Finite truncation of the prime criterion

For $p\in\mathcal P(n,\delta)$ put

$$
t_p=\min\left(Q_p(n,\delta),\left\lfloor\frac{n^5}{\log p}\right\rfloor\right).
\tag{IR26.2}
$$

If the cap changes any eligible summand, its capped contribution alone is at least $n^5-\log p\ge n^5-n^4/\delta$. Thus if the capped sum is $o(n^5)$, the cap changes no eligible summand for sufficiently large $n$. The reverse implication follows termwise. Eligibility uses the uncapped threshold $Q_p\ge\delta n$, so a floor in (IR26.2) cannot change which primes are tested.

For each finite input one can compute the capped sum by working with intrinsic orders truncated at

$$
\max\left(\lceil\delta n\rceil,\left\lfloor\frac{n^5}{\log p}\right\rfloor\right)
$$

for each prime in the indicated range. This determines both eligibility and the summand. Indeed any such truncation preserves comparisons with thresholds at or below it and commutes with taking the order statistic. CB62 computes each truncated intrinsic order from the finite raw moment test, using

$$
\min(D,j^0_{p,k})=\min(D+e,j_{p,k})-e,\qquad e=v_p(2^k-1).
$$

This also computes the required residue when the untruncated class is zero. One may use rational $\delta$, or any sequence of positive rational $\delta$ tending to zero, since decreasing $\delta$ enlarges the prime range and weakens the rank and order thresholds. The finite computation does not supply an asymptotic estimate. [CB62, finite truncation](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md#cb62b-nontrivial-even-branches-exact-mod-p-obstruction) · [CB53](../grh-comparison/31-coleman-orders-effective-abundance.md#cb53-exact-order-of-the-raw-odd-prime-cyclotomic-moment)

The order threshold also imposes a lower limit on the eligible primes. Put $D=\lceil\delta n\rceil$ and write $a(p)=v_p(h^-(\mathbb Q(\zeta_p)))$. For an eligible prime at least $\lceil\delta N(n)\rceil$ of the truncated orders at cap $D$ equal $D$. The per-prime root count of IR20.4, before using $a(p)\le p$, therefore gives

$$
\delta N(n)D\ll a(p)\left(\frac n{p-1}+1+D\right).
$$

For fixed $\delta$ this implies $a(p)\gg_\delta n$, and hence $p\gg_\delta n$. Thus primes below a tolerance-dependent linear cutoff are excluded uniformly from (IR26.1). [IR20.4](22-degree-and-escaping-contacts.md#1-capped-cyclotomic-orders-on-the-whole-interval) · [CB67 class-number bound](../grh-comparison/41-class-number-anchor-cutoffs.md)

## 2. Sufficiency for the full-weight mean

By IR22 define the nonnegative sum

$$
T_k(x)=\sum_{\substack{p\mid abc\\p\ {\rm odd}}}
            \min(j^0_{p,k},(2d_p-k-1)_+)\log p.
\tag{IR26.3}
$$

The identities $\log I_k=T_k+O(R(h,k))$, $\mathcal D_k=W-h-T_k+O(R(h,k))$ of IR22–23 have uniform mean absolute error $o(h)$ on the full weight interval. Also $R(h,k)=O(h)$ on this interval. In particular it suffices to bound the mean of $T_k$. The prime $3$ contributes zero because every even weight lies on its trivial tame branch. [IR22](24-index-at-every-weight.md) · [IR23.1](25-concentrated-degree-tests.md)

Set $n=K$ for a given original triple, so $h=n^5+O(n^4)$. Fix $0<\tau<1/2$ and take $\delta=\tau^2/10$. For $d_p<\tau n$, the cap in (IR26.3) is positive at at most $d_p$ weights and is always at most $2d_p$. Thus its mean contribution, before multiplication by $\log p$, is at most

$$
\frac{2d_p^2}{N(n)}=O(\tau d_p).
$$

If $d_p\ge\tau n$, the total depth budget $\sum d_p\log p=\log(abc)\le3h$ gives, for large $n$,

$$
\log p\le 3h/d_p\le 4n^4/\tau\le n^4/\delta.
\tag{IR26.4}
$$

For such a prime the exceptional weights with $j^0_{p,k}>Q_p$ have proportion less than $\delta$ and can be charged $2d_p$ each. At all other weights the summand is bounded by $Q_p$. The resulting mean bound is $2\delta d_p+Q_p$. If the prime fails the order threshold, then $Q_p<\delta n\le(\delta/\tau)d_p$. If it meets the threshold, its $Q_p\log p$ term is among those in (IR26.1). Consequently

$$
\frac1{N(n)}\sum_{k\in\mathcal W_n}T_k(x)
\ll (\tau+\delta+\delta/\tau)h
  +\sum_{p\in\mathcal P(n,\delta)}Q_p(n,\delta)\log p.
$$

By (IR26.1) the last term is $o_\tau(h)$ and is independent of the triple. Taking the limiting upper bound after dividing by $h$, then sending $\tau$ to zero, gives the uniform mean $o(h)$, including all weights with infinite intrinsic order. Equation (IR26.4) explains the large-prime range in the criterion. Outside that range, the depth budget places the prime in the small-depth estimate for the chosen tolerance.

## 3. Necessity by one concentrated test

Suppose (IR26.1) fails for some fixed $\delta$. By the capped equivalence, there is a constant $c_0>0$ and an unbounded sequence of $n$ for which the capped sum is at least $2c_0 n^5$. We may take $c_0\le1$. At each such $n$, greedily choose eligible primes until their capped costs reach $c_0n^5$. Each individual cost is at most $n^5$, so the selected set $P$ satisfies

$$
c_0n^5\le\sum_{p\in P}t_p\log p\le(1+c_0)n^5.
\tag{IR26.5}
$$

For every selected prime, eligibility gives both $Q_p\ge\delta n$ and $\lfloor n^5/\log p\rfloor\ge\lfloor\delta n\rfloor$. Hence $t_p\ge\delta n/2$ for large $n$, so $\sum_{p\in P}\log p=O_\delta(n^4)$. Form the single triple

$$
m=5+\left\lceil n^5/\log2\right\rceil,\qquad
C=2^m\prod_{p\in P}p^{n+t_p},\qquad x=(3,C-3,C).
\tag{IR26.6}
$$

As in IR23, the triple is primitive with all three channels active. Each selected prime has full depth $d_p=n+t_p$, since it divides only $C$. Its height is $h=m\log2+n\sum_{p\in P}\log p+\sum_{p\in P}t_p\log p$, so $n^5\le h\ll_\delta n^5$. Consequently $K\ge n$ and $K\asymp_\delta n$. Each exponent at an odd prime dividing $C$ is at least $n$, which is greater than $(\log C)^{1/10}/3$ for large $n$. Thus this is a test from (IR23.2). Also

$$
W-h\le\log3+\log\operatorname{rad} C=O_\delta(n^4).
\tag{IR26.7}
$$

For every $k\in\mathcal W_n$ and $p\in P$, the cap in (IR26.3) is at least $t_p$, since $2(n+t_p)-k-1\ge n+2t_p-1$. There are at least $\lceil\delta N(n)\rceil$ weights in $\mathcal W_n$ with $j^0_{p,k}\ge Q_p\ge t_p$. Therefore interchanging these finite sums and using nonnegativity gives

$$
\sum_{k\in\mathcal W_K}T_k(x)
\ge\sum_{k\in\mathcal W_n}T_k(x)
\ge \delta N(n)\sum_{p\in P}t_p\log p
\ge \delta N(n)c_0 n^5.
\tag{IR26.8}
$$

The qualifying weight subset may differ for every prime. Inequality (IR26.8) uses the sum over all weights and requires no intersection of those subsets. Dividing by $N(K)\asymp_\delta N(n)$ gives a mean of size at least a positive constant times $h$. By IR22, the mean log index is also bounded below by a positive constant times $h$ along these tests. Equations (IR26.7) and (IR26.8), and $(-\mathcal D_k)_+\ge-\mathcal D_k$, give the same conclusion for the mean negative degree. Both individual quantities are $O(h)$ uniformly on the full weight interval, since $T_k\le2\log(abc)\le6h$, $0\le W\le3h$, and the IR22 error is $O(h)$. A nonnegative family bounded above by $C h$ with mean at least $c h$ has at least $c/(2C)$ of its entries at least $c h/2$. This supplies the asserted positive fractions, separately for index and degree. It proves necessity of (IR26.1).

## 4. Dyadic cutoffs and the radical condition

Given a large integer $n$, let $n'$ be the least power of two at least $n$ and put $\delta'=\delta/8$. The weight interval through $n'$ contains the one through $n$, and $N(n')\le2N(n)+O(1)$. Hence for large $n$,

$$
\left\lceil\delta' N(n')\right\rceil\le\left\lceil\delta N(n)\right\rceil,
\qquad Q_p(n',\delta')\ge Q_p(n,\delta).
$$

Both eligibility tests then persist: $\log p\le n^4/\delta\le (n')^4/\delta'$ and $Q_p(n',\delta')\ge\delta n\ge\delta'n'$. The sum in (IR26.1) at $n,\delta$ is therefore bounded above by the sum at $n',\delta'$ (and the same comparison holds with caps). Since $n'<2n$ unless $n$ is itself a power of two, a dyadic $o((n')^5)$ bound for every fixed $\delta'$ implies the full one. The converse is by restriction.

The degree identity in IR22 and nonnegativity of $T_k$ give

$$
(h-W)_+-o(h)\le \frac1{N(K)}\sum_{k\in\mathcal W_K}(-\mathcal D_k)_+
\le (h-W)_++\frac1{N(K)}\sum_{k\in\mathcal W_K}T_k+o(h).
$$

Thus the radical condition and (IR26.1) imply the uniform mean negative degree bound. Conversely that mean bound forces the radical condition, and the negative degree on the tests in (IR26.6) forces (IR26.1). The criterion isolates the uniform index problem in a prime statistic with no quantification over triples. The asymptotic estimate in (IR26.1) and the qualitative radical inequality remain open at this scope.

## 5. A prime criterion for individual growing weights

**Corollary on the same inputs.** The bound $\log I_k=o(h)$ along every sequence with even $k\to\infty$ and $4\le k\le K$ is equivalent to

$$
\text{For every fixed }\delta>0,\qquad
\sum_{\substack{p\ge5\\j^0_{p,k}\ge\delta k}}j^0_{p,k}\log p=o(k^5)
\qquad(k\to\infty,\ k\text{ even}).
\tag{IR26.9}
$$

Here the prime sum is over all primes, in the extended nonnegative sense. The individual negative degree bound $(-\mathcal D_k)_+=o(h)$ along every such sequence is equivalent to (IR26.9) together with $W\ge h-o(h)$ on the original domain.

For sufficiency, in (IR26.3) a prime with positive depth cap has $k<2d_p$. Outside the set in (IR26.9), its order is then $j^0_{p,k}<\delta k\le2\delta d_p$. These terms total $O(\delta h)$ by the depth budget. The remaining terms total $o(k^5)=o(h)$ by (IR26.9) and $k\le K$. The pointwise IR22 error divided by $h$ tends to zero as $k\to\infty$: the first term is $1/k$, and the other terms are uniformly sublinear at the cutoff. Letting $\delta$ tend to zero gives the stated index bound.

For necessity, if (IR26.9) fails for some fixed $\delta$, there are $c_1>0$ and unbounded even $k$ at which one can choose finitely many primes and finite integer depths $\delta k\le t_p\le j^0_{p,k}$ with $S=\sum_p t_p\log p\ge c_1 k^5$. Finite partial sums suffice, and if an order is infinite one can take a sufficiently large finite integer there. No upper bound on the overshoot of $S$ is needed. Use the same concentration construction with

$$
m=5+\left\lceil k^5/\log2\right\rceil,\qquad
C=2^m\prod_p p^{k+t_p},\qquad x=(3,C-3,C).
$$

This triple is primitive with all channels active, and $d_p=k+t_p$ at each selected prime. We have $S\le h\ll_{\delta,c_1} S$ because $\sum_p\log p\le S/(\delta k)$, and $k\le K$ because $h\ge k^5$. At this weight the cap $2d_p-k-1$ is at least $t_p$, giving $T_k\ge S\gg_{\delta,c_1}h$. Also $W-h\le\log3+\log\operatorname{rad} C=O_{\delta,c_1}(h/k)$. The pointwise IR22 error is $o(h)$ along these triples, so they violate both individual bounds. This proves necessity of (IR26.9) for either bound. The radical condition is necessary for the individual degree bound by applying IR22 at the largest retained even weight on any sequence of original triples. Its sufficiency together with (IR26.9) follows from the same degree identity and the proved index comparison.

In particular (IR26.9) would imply that for every fixed $\delta>0$, all sufficiently large even $k$ have $j^0_{p,k}<\delta k$ at every prime with $\log p\ge k^4$. A single prime beyond that scale would contribute at least $\delta k^5$ to (IR26.9). This is a consequence of the proposed criterion, and is not an estimate supplied by the existing local order formulas.
