# IR20 — Marked degrees and excess contact at growing primes

BN-01 and BN-06, F0.5c. Let $1\le a\le b$, $a+b=c>32$, be primitive, with all three channels active. Work on the actual indexed lattice, period and mixed comparison inputs of CB39/41/46–49 and CB98/100, with AP63–70 on the named fixed-fiber rational specialization, ordinary-period, and integral-image hypotheses. The all-weight real estimate uses the original AP24 normalization and CB46 regulator rank. For each even $4\le k\le K=\lfloor(1+h)^{1/5}\rfloor$, $h=\log c$, let $\mathcal D_k$ be the degree of the actual CB100 Deligne line with CB98's prescribed reduced boundary evaluation lattice. Write $I_k$ for its actual finite index and $N$ for the number of these weights. The estimates use the same triple and all the weights in this range. [CB98](../grh-comparison/91-compact-support-and-jet-determinants.md#cb98-the-compact-support-detector-as-an-exact-common-rational-evaluation-line) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#cb100-a-coefficient-defined-real-metric-on-a-deligne-dual-readout) · [IR19](21-arithmetic-degree-tail.md)

Write $d_p=v_p(abc)$, $W=\log\operatorname{rad}(abc)$ and, for a set of primes $S$ and $Y\ge3$, put

$$
L_S=\sum_{p\notin S}d_p\log p,\qquad
E_{\mathrm{out}}(S)=\sum_{\substack{p\notin S\\d_p>0}}(d_p-1)\log p,\qquad
E_{>Y}=E_{\mathrm{out}}(\{p:p\le Y\}).
$$

Use $x_+=\max(x,0)$. For sufficiently large $h$ and $3\le Y\le K$, set

$$
\mathcal E(h,K,Y)=K^2\log(2+K)+\sqrt{1+h}+\frac{hY}{K}.
$$

**Theorem on the stated inputs.** On the full weight interval,

$$
\begin{aligned}
\frac1N\sum_k\log I_k
 &\le 3E_{>Y}+O(\mathcal E(h,K,Y)),\\
\frac1N\sum_k(-\mathcal D_k)_+
 &\le (h-L_S)_++E_{\mathrm{out}}(S)+3E_{>Y}+O(\mathcal E(h,K,Y))
\end{aligned}
\tag{IR20.1}
$$

for every finite prime set $S$, with constants uniform in $S,Y$ and the triple. In particular, if a family of triples satisfies

$$
\lim_{Y\to\infty}\limsup_{h\to\infty}\frac{E_{>Y}}h=0,
\tag{IR20.2}
$$

its mean negative degree is $o(h)$ and its mean degree is at least $-o(h)$. There is an effective version for growing $S$: on $X\le c<2X$, $H=\log X$, and $\lambda\ge5$, there are at most

$$
(1+CH/\lambda)^{3|S|+1}
\tag{IR20.3}
$$

primitive triples with $L_S<h-\lambda$, for an absolute $C$ and $X$ sufficiently large. On each other triple on the stated detector domain, the second line of (IR20.1) holds with $(h-L_S)_+$ replaced by $\lambda$.

## 1. Capped cyclotomic orders on the whole interval

At each active prime let $d'_p$ be the corrected Tate depth, and put $d'_p=0$ at the inactive primes. Thus $d'_p=d_p$ for active odd $p$, and $d'_2=d_2-4$ at an active dyadic place. We have $\sum_p d'_p\log p\le3h$. Let $j_{p,k}$ be the raw cyclotomic order of CB47–48 in its actual integral Tate image, with $j_{p,k}=\infty$ for a zero class and $j_{2,k}=0$ as in AP48a/CB24.

Use the exact unsmoothing identity of CB62, $j_{p,k}=v_p(2^k-1)+j^0_{p,k}$ at odd $p$. The intrinsic order $j^0$ vanishes on the trivial tame branch. On each nontrivial even branch $b$ modulo $p-1$, CB67 and AP105a–b give the actual integral specialization order as

$$
j^0_{p,k}=\mu_b+\sum_{i=1}^{D_b}v_p(k-\beta_{b,i}).
$$

Here $\mu_b$ is the constant Gauss order and the $\beta_{b,i}$ are the integral algebraic roots, counted with multiplicity, of the restricted Weierstrass polynomial on that branch. The class-number anchor estimates give $\sum_b\mu_b\le a(p)$ and $\sum_bD_b\le2a(p)$ with $a(p)=v_p(h^-(\mathbb Q(\zeta_p)))\le p$. This uses the integral Coleman moment and its relative class-number anchor. The raw smoothing factor is counted once; the trivial-branch saturation in CB53 is already included by CB62. [CB53](../grh-comparison/31-coleman-orders-effective-abundance.md#cb53-exact-order-of-the-raw-odd-prime-cyclotomic-moment) · [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md) · [CB67](../grh-comparison/41-class-number-anchor-cutoffs.md) · [AP105.1–3 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/58-class-number-averaging-and-marked-lifting.md)

Apply the capped average in AP105.4–6 to the full interval instead of a selected band. The weights on a branch form one progression of step $p-1$, with at most $K/(p-1)+1$ members. For clarity, for each root $\beta$ the capped distance sum on that branch is bounded by counting the positive integer levels $r=1,\ldots,d'_p$ of the ceiling of $v_p(k-\beta)$. The level $r$ forces $v_p(k-\beta)\ge r-1$; if it meets the branch, it lies in one congruence class of step $(p-1)p^{r-1}$. Thus the capped sum per root is $O(K/(p-1)+d'_p)$, even for an integral weight equal to the root. Subadditivity of the cap and the aggregate bounds on $\mu_b,D_b$ give

$$
\sum_k\min(j^0_{p,k},d'_p)
\ll a(p)\left(\frac K{p-1}+1+d'_p\right).
\tag{IR20.4}
$$

This is the AP105 local average with the full-depth allowance for every exceptional weight still present. No removal or nonvanishing hypothesis at positive weights is used. [AP105.4–6 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/58-class-number-averaging-and-marked-lifting.md#ap105c-sharper-root-removal-mean-and-simultaneous-summed-budget)

For the elementary term, $\sum_{p\ {\rm odd}}v_p(2^k-1)\log p\le k\log2$ by integer factorization. Sum (IR20.4) weighted by $\log p$ over active odd $p\le Y$, using $a(p)\le p$, Chebyshev's bound $\sum_{p\le Y}\log p=O(Y)$, and the total depth bound. Dividing by $N\asymp K$ yields

$$
\frac1N\sum_k\sum_{p\le Y}\min(j_{p,k},d'_p)\log p
\ll K+Y+Y^2/K+hY/K.
\tag{IR20.5}
$$

The same full set of weights is used at each prime, including the ones charged their full depth. AP77 supplies a separate explicit congruence subband with prescribed small-prime raw orders. The full-interval estimate here uses the integral Coleman specialization and the AP105 capped-depth average, so it requires no ordinary-point identification of the growing-weight raw order. [AP77 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/46-small-prime-band-dual-detector.md)

## 2. Transfer to the actual finite index and real norm

To distinguish the degree from the clearing denominator, write $D_k^{\rm clr}$ for AP20's clearing integer $D_k$. Use CB41's rational basis $\bar z$ with $f(\bar z)=1$. At an active prime write $Q^0_p=p^{a_p}\mathbb Z_p\bar z$ and let $t_{p,k}$ be the order of its localization in the actual mixed image. The exponent in CB98's reduced boundary index is $a_p+t_{p,k}\ge0$. At an inactive prime CB98 uses the full evaluation lattice, so its index contribution is zero. By the lower inclusion of (41.1), $a_p\le v_p(D_k^{\rm clr})$. The marked-quotient normalization of AP69a identifies the image of $\bar z$ with a unit multiple of $\bar Z$ in the quotient by the saturated marked line $H_p=X_p-r_p Z_p$. The factor $1-r_p/2$ and the nonselected channel integer are units, including at the active dyadic place with $v_2(r_p)=d'_2+4$. Denote the order in the zero-valuation quotient by $b_{p,k}$. Then (70.5) and CB49 give

$$
t_{p,k}\le b_{p,k}+v_p(D_k^{\rm clr}d'_p).
$$

Sum over active primes. The $(D_k^{\rm clr}d'_p)$ enlargement is charged even when the exact cyclic correction is smaller. AP70.5 gives $\log\operatorname{lcm}_{p\,\mathrm{active}}d'_p=O(\sqrt{1+h})$, and $\log D_k^{\rm clr}=O(k\log(2+k))$. Thus

$$
\log I_k\le \sum_{p\,\mathrm{active}}(b_{p,k})_+\log p
             +O(k\log(2+k)+\sqrt{1+h}).
\tag{IR20.6}
$$

The source order and mixed saturation are separate terms in this estimate. [CB41](../grh-comparison/23-weight-four-real-quotient.md#cb41-actual-global-indexed-quotient-matched-real-metric-and-its-local-tate-maps) · [AP69a at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md#ap69a-normalize-the-actual-marked-kernel-including-at-2) · [AP70.5 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/43-mixed-coefficient-quotient.md#ap70c-exact-active-place-realization-with-the-original-marked-kernel-retained) · [CB49](../grh-comparison/29-mixed-extension-lower-bound-test.md#cb49-exact-order-in-the-full-mixed-integral-image)

Use the sets $S_k$ from CB47.2, containing $p\le k+2$ and the weight-normalization and clearing primes. The bound for the local arithmetic order is $(b_{p,k})_+\le F_{p,k}+2\min(j_{p,k},d'_p)$, with $\sum_{p\in S_k}F_{p,k}\log p=O(k^2\log(2+k))$ and $F_{p,k}=O(k)$ outside $S_k$. For $p\le Y$, sum the latter allowances by Chebyshev for primes outside $S_k$, giving $O(kY)$ in addition to the charged $S_k$ allowances. Average the capped part by (IR20.5).

For $p>Y$ outside $S_k$, AP66.2 gives $0\le b_{p,k}\le3(d_p-1)$: the good-normalization $s$ of that estimate is nonnegative, and the nonbottom minor gives the estimate also for a vanishing cyclotomic bottom. The factor involving the global source $G_*$ is a separate comparison allowance, and is not required for this bound on the local zero-valuation order. In particular primes of depth one cost zero in this term. For $p>Y$ in $S_k$, use $2\min(j_{p,k},d'_p)\le 2(d_p-1)+2$ and charge the extra $2\log p$ to the sum over $S_k$. Thus all the terms above $Y$ besides the stated allowances are bounded by $3E_{>Y}$. This proves the first line of (IR20.1), since $3\le Y\le K$ absorbs $KY$, $K+Y+Y^2/K$ and the fixed comparison errors into $\mathcal E$. [CB47](../grh-comparison/28-cyclotomic-inverse-mass.md#cb47-all-noncyclotomic-exceptional-allowances-are-summable) · [AP65–66 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/39-faithful-marked-quotient.md#ap66a-good-normalization-inverse-bounds)

For the real step, use the actual CB100 norm on the Hodge dual of the two-top extension. CB46 gives the full rank of the three original regulator vectors for every even $k\ge4$. Hence the Hilbert quotient at infinity is positive and the CB100 dual norm differs from the CB98 dual quotient norm by the actual factor $\|\eta\|$. Its logarithm is bounded in absolute value by $O(k\log(2+k+h))$ by the AP24 central term and the fixed normalization in CB100. The matched CB41/43/46 real and finite comparison gives $\log\operatorname{covol} M_k=\log R_*-h+O(k\log(2+k+h)+\log D_k^{\rm clr}+\log G_*)$, with $\log G_*=O(\log(2+h))$. With the actual factor $-\log\|\eta\|$ and actual finite index $-\log I_k$ included, CB100 therefore gives

$$
\mathcal D_k=\log R_*-h-\log I_k+O(k\log(2+k+h)+\log(2+h)).
\tag{IR20.7}
$$

Here the active radical satisfies $W-\log R_*\in\{0,\log2\}$. Since $W\ge L_S-E_{\rm out}(S)$, taking negative parts in (IR20.7) and averaging gives the second line of (IR20.1). This uses the original common finite-real indexed line and its subspace and quotient norms. [CB43](../grh-comparison/24-growing-weight-real-rank.md) · [CB46](../grh-comparison/27-all-weight-real-rank.md) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#2-the-real-metric-obtained-from-the-dual-coefficient)

## 3. Tightness and an effective count on each shell

For a fixed finite set $T$, the $S$-adic Subspace Theorem gives $L_T\ge h-o_T(h)$ on primitive triples. To see the required cutoff, take the forms $a,b$ at infinity and at each $p\in T$ take the leg carrying the valuation together with an independent unit form. The product of all values is $\exp(L_T-h)$. For any fixed $\delta>0$, the inequality $L_T\le(1-\delta)h$ puts the vectors $(a,b)$ in finitely many proper linear subspaces, on each of which only finitely many primitive positive vectors occur. There are finitely many choices of forms for $T$. This is the fixed-support argument of IR10 with arbitrary fixed $\delta$. [IR10](11-localized-height-bound.md#application-to-low-dyadic-hodge-size) · [Schlickewei, *p*-adic Subspace Theorem](https://doi.org/10.1007/BF01220404)

In (IR20.1) take $S=\{p:p\le Y\}$ with $Y$ fixed. The resulting mean negative part divided by $h$ is at most $4E_{>Y}/h+o_Y(1)$. Send $h$ to infinity and then $Y$ to infinity. This proves the assertion under (IR20.2), including all weights whose raw period vanishes. In particular for each triple in that family some detector has degree at least $-o(h)$, and for each fixed $\epsilon>0$ the fraction with degree below $-\epsilon h$ tends to zero. Conversely, if the mean negative degree is at least $\epsilon h$ along a sequence, then along that sequence the normalized excess beyond every fixed $Y$ has lower limit at least $\epsilon/4$. This is a necessary condition on a sequence exhibiting a linear mean deficit.

For the effective count, let $X\le c<2X$, $H=\log X$ and let $S$ have size $s$. Assign to a triple the vector in $\mathbf R^{3s+1}$ with three entries for each $p\in S$, namely the valuations of $a,b,c$ multiplied by $\log p$, and last entry $r=\log(c/a)$. These are nonnegative, with at most one nonzero entry in each prime block. Its $\ell^1$ norm is

$$
\log(abc)-L_S+r=3h+\log(b/c)-L_S\le 3(H+\log2).
$$

For a triple with $L_S<h-\lambda$, the norm is greater than $2H+\lambda-\log2$, since $b/c\ge1/2$. For two distinct primitive triples the cross determinant $ac'-a'c$ is nonzero: a reduced rational number $a/c$ determines the triple. At each $p\in S$ the common valuation in a shared leg divides the determinant. This is immediate in the $a$ and $c$ legs; for the $b$ leg use $ac'-a'c=cb'-bc'$. Multiplying the common powers therefore bounds the sum of the coordinate minima in the prime blocks by

$$
\log|ac'-a'c|\le 2H+\log4-\min(r,r').
$$

The last coordinate restores at most $\min(r,r')$. Two vectors from bad triples thus have $\ell^1$ distance greater than $2\lambda-6\log2\ge\lambda$ for $\lambda\ge5$. Disjoint $\ell^1$ balls of radius $\lambda/2$ about these vectors lie in the ball of radius $3(H+\log2)+\lambda/2$. The volume ratio gives (IR20.3), which is a count of individual triples, even if a triplet of prime profiles occurs many times.

For example, take $S=\{p\le Y\}$, $Y=\lfloor K_X/\log(2+K_X)\rfloor$ with $K_X=\lfloor(1+H)^{1/5}\rfloor$, and $\lambda=H/\log(2+H)$ for large $H$. There are at most $\exp(O(Y\log\log(3+H)))$ exceptions in the shell. On each remaining triple on the detector domain,

$$
\frac1N\sum_k(-\mathcal D_k)_+\le 4E_{>Y}+O(h/\log(2+h)).
$$

The tail term remains the actual excess beyond the chosen cutoff. The exception count and all displayed errors in this effective version are separate from the qualitative Subspace Theorem deduction.

## 4. A fixed-weight consequence and scope

There is also a weight-four conclusion on a more restricted family. Suppose a fixed finite $T$ satisfies $E_{\mathrm{out}}(T)=o(h)$ and the raw fixed orders $j_{p,4}$ at the odd primes of $T$ are finite. On $T$, use CB47 to cap the order by the fixed raw values and charge AP70.5. Outside $T$, use the depth-excess estimate of IR19, with its finite normalization set and the mixed saturation included. The resulting $\log I_4$ is $o(h)$, and the fixed-support Subspace Theorem bound gives $W\ge h-o(h)$. Thus the individual actual weight-four detector has $\mathcal D_4\ge-o(h)$ on this family. No such fixed-weight nonvanishing is needed for the all-weight estimate. [IR19, finite index](21-arithmetic-degree-tail.md#1-the-cost-of-the-actual-finite-index)

The upper bounds above are for the index and degree of the actual arithmetic detector with the two original marked connecting classes, the reduced finite scaling, and the coefficient-defined real norm. They use the actual local image-lattice comparison and do not provide a new comparison of higher supported coefficients. The remaining degree problem on unrestricted triples includes excess contact whose prime support escapes every fixed cutoff. No unrestricted tail estimate and no promotion of BN-01 or BN-06 is claimed. Independent review remains open.
