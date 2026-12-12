# IR21 — Positive arithmetic degrees on a fixed fraction of the original weights

BN-01 and BN-06, F0.5c. Let $1\le a\le b$, $a+b=c>32$, be primitive, with all three channels active. Work in the all-channel domain of the actual indexed CB38–41, CB47/49 and CB98–100 data, with AP63–70 on their named rational specialization, period and integral-image hypotheses at every even weight under consideration. Use the actual CB98 reduced boundary evaluation lattice and the original CB100 Deligne norm with CB46's all-even-weight regulator rank. At weight $k$ write $I_k$ for the index of the actual finite boundary lattice in the full scaled dual and $\mathcal D_k=\widehat{\deg}D_{\rm Deligne,k}$ for the degree. Put $h=\log c$ and $K=\lfloor(1+h)^{1/5}\rfloor$, the AP20 cutoff in use here. All weights refer to the same triple. [Main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38) · [C39 pin 3a87dff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) · [CB98](../grh-comparison/91-compact-support-and-jet-determinants.md#cb98-the-compact-support-detector-as-an-exact-common-rational-evaluation-line) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#cb100-a-coefficient-defined-real-metric-on-a-deligne-dual-readout) · [CP-IR19](../../checkpoints/CP-IR19-arithmetic-degree-tail.md)

**Theorem on the pinned arithmetic inputs.** For every fixed $\epsilon>0$ there is $\delta=\delta(\epsilon)>0$ with the following property. For sufficiently large $X$ and uniformly in $\lambda\ge0$, the number of triples with $X\le c<2X$ for which fewer than $\delta K$ even weights $4\le k\le K$ satisfy $\mathcal D_k>-\lambda$ is at most

$$
O_\epsilon\left(X^\epsilon\left(X^{4/3}e^{-\lambda/3}+X^{14/11}e^{-2\lambda/11}\right)\right).
\tag{IR21.1}
$$

In particular, outside $O_\epsilon(X^{4/3+\epsilon})$ exceptional triples in the shell, at least $\delta K$ original weights have positive degree. These weights can all be taken within a single band chosen from the depths of that triple.

## 1. The degree bound on a common weight band

Write $d_p=v_p(abc)$, and let $d'_p=d_p$ for active odd primes, $d'_2=d_2-4$ when two is active, and $d'_p=0$ at inactive primes. Thus $\sum_p d'_p\log p\le3h$. Fix a small tolerance $\rho>0$. Choose integers $A\ge2$ and $N\ge1$ large in terms of $\rho$ and put $q=2A+2$. As in CB58.2, take $L_0$ to be the largest even integer at most $K/(2q^{N-1})$. For large $h$, $L_0\ge K/(4q^{N-1})$. Put $L_j=q^jL_0$ for $0\le j<N$. The depth windows $L_j/2<d'_p<AL_j$ are disjoint, since the next lower endpoint is $(A+1)L_j$. There is a window of total weighted depth at most $3h/N$. Choose its scale $L$ and the even weight band $L\le k\le2L$. Then $L\gg_\rho K$, $2L\le K$, and the band has $L/2+O(1)$ weights. Depths equal to $AL$ are included in the deep prime range. [CB58.2](../grh-comparison/34-weighted-abundance-mixed-saturation.md#abundance-at-a-prescribed-epsilon-height-tolerance)

The index here is the one controlled by CB66.1. To see the connection, use the common rational quotient generator $\bar z$ of CB41, normalized by $f(\bar z)=1$. At an active prime write the source lattice as $Q_p^0=p^{a_p}\mathbf Z_p\bar z$, and let $t_{p,k}$ be the least exponent putting the image of $\bar z$ in the actual marked mixed lattice. The local index is $a_p+t_{p,k}\ge0$. At an inactive prime CB98 uses the full evaluation lattice, so its contribution to $\log I_k$ is zero. The lower inclusion of CB41.1 gives $a_p\le v_p(D_k^{\rm clr})$ for the AP20 clearing integer $D_k^{\rm clr}$. AP69a identifies $\bar z$ with a unit multiple of the marked $Z$ class modulo the saturated kernel in the zero-valuation lattice, including at the active dyadic place. If $b_{p,k}$ is the order in that quotient, AP70.5 and CB49 give $t_{p,k}\le b_{p,k}+v_p(D_k^{\rm clr}d'_p)$, as in IR19.3. CB47.4 includes both the source-lattice errors and this mixed saturation allowance. In particular its inverse budget $B^-_{k,\mathrm{act,mix}}$ bounds the actual $\log I_k$ from above. [CB41](../grh-comparison/23-weight-four-real-quotient.md#cb41-actual-global-indexed-quotient-matched-real-metric-and-its-local-tate-maps) · [CB47.4](../grh-comparison/28-cyclotomic-inverse-mass.md#a-simultaneous-weight-band-with-one-residual-mass) · [CB49](../grh-comparison/29-mixed-extension-lower-bound-test.md#cb49-exact-order-in-the-full-mixed-integral-image) · [AP69a at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md#ap69a-normalize-the-actual-marked-kernel-including-at-2) · [AP70.5 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/43-mixed-coefficient-quotient.md#ap70c-exact-active-place-realization-with-the-original-marked-kernel-retained)

Apply the deep-only CB66.1 bound to the chosen band. Its ordinary cost is at most

$$
C\left(h/N+h/A+A k^2\log(2+k)+\log(2+h)+\sqrt{1+h}\right)
\le \rho h+o_\rho(h),
$$

by taking $A,N$ sufficiently large. Its remaining term is twice the truncated intrinsic cyclotomic order summed over active odd primes of depth $d'_p\ge AL$. This bound retains the CB47 allowances at exceptional normalization primes, the finite mixed-image lcm and source sandwiches, and the original reduced layer. It already charges the elementary factor $v_p(2^k-1)$ by its total $O(k)$, using CB62's exact unsmoothing. A zero bottom is included with its full truncated depth. [CB66.1](../grh-comparison/39-nonmatching-and-deep-residual.md#cb66-only-deep-active-primes-need-remain-in-the-cyclotomic-inverse-residual) · [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md)

Set $Y=\lfloor\sqrt L\rfloor$. AP105.5 on the same full band bounds the sum, over its weights, of the truncated raw orders at active odd primes $p\le Y$, weighted by $\log p$, by

$$
O(L^2+LY+Y^2)+\sum_{p\le Y}\min(n,2a(p))d'_p\log p,
$$

where $n=L/2+O(1)$ is the band size and $a(p)=v_p(h^-(\mathbb Q(\zeta_p)))\le p$ is the class-number anchor allowance. The bound includes the elementary factor. Hence the mean is $O(L+Y+Y^2/L+hY/L)=o_\rho(h)$. The raw orders dominate the intrinsic orders. Markov's inequality shows that all but $o_\rho(K)$ weights of this band have truncated intrinsic orders up to $Y$ totaling at most $\rho h$. This selects one set of weights using the summed mass on each weight. [AP105.5 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/58-class-number-averaging-and-marked-lifting.md#ap105c-sharper-root-removal-mean-and-simultaneous-summed-budget)

Call a prime deep for the rest of the proof if it is active and odd, $p>Y$, and $d'_p\ge AL$. Define the two excesses

$$
U=\sum_{p\,\mathrm{deep}}(d_p-1)\log p,\qquad
V=\sum_{\substack{p\,\mathrm{not\ deep}\\d_p>0}}(d_p-1)\log p.
$$

The log radical of the deep support is at most $3h/(AL)=o_\rho(h)$, since $d_p=d'_p$ there. The deep part of CB66.1 is therefore at most $2U+o_\rho(h)$, even if every retained deep term is charged its full depth. In all, there are at least $\delta K$ weights in the chosen band, with $\delta>0$ depending only on $\rho$, on which

$$
\log I_k\le 2U+O(\rho h)+o_\rho(h).
\tag{IR21.2}
$$

For example, after the deletion one can use $\delta=1/(16q^{N-1})$ for sufficiently large $h$.

The real comparison uses the full rank of the three actual regulator rows from CB46. The matched CB41/43/46 covolume gives $\log R_*-h+O(k\log(2+k+h)+\log(2+h))$, with the clearing and source heights included. Formula CB100.3 includes the actual factor $-\log\|\eta\|$, which is $O(k\log(2+k+h))$ by the AP24 normalization of the real log row. The total real and forward comparison error is $o(h)$ at the cutoff. The active radical $R_*$ differs from $\operatorname{rad}(abc)$ by at most a factor of two. Thus, writing $W=\log\operatorname{rad}(abc)$, the degree is bounded on these same weights by

$$
\mathcal D_k\ge W-h-2U-O(\rho h)-o_\rho(h).
\tag{IR21.3}
$$

The subtraction of $\log I_k$ uses the actual finite lattice in this metric. [CB43](../grh-comparison/24-growing-weight-real-rank.md) · [CB46](../grh-comparison/27-all-weight-real-rank.md) · [CB100.3](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#2-the-real-metric-obtained-from-the-dual-coefficient)

Since $W=h+\log(ab)-U-V$, any triple with fewer than $\delta K$ weights of degree greater than $-\lambda$ satisfies

$$
V+3U\ge\log(ab)+\lambda-O(\rho h)-o_\rho(h).
\tag{IR21.4}
$$

This criterion can be tested using the one band selected for each triple. No common choice of band across the shell is required for the count.

## 2. Counting the exceptional triples

Let $H=\log X$ and use a dyadic range $B\le a<2B$ with $B\le X$, so that $b\asymp X$. Place $U,V$ in unit intervals with lower endpoints $u,v$. These bins are defined by the pair $(U,V)$ and can contain triples with different selected bands. Equation (IR21.4) implies

$$
v+3u\ge\log(XB)+\lambda-O(\rho H)-o_\rho(H).
\tag{IR21.5}
$$

Write $D_1,D_2,D_3$ for the products of the full prime powers with exponent at least two in $a,b,c$, respectively, let $D=D_1D_2D_3$, and set $R=\log\operatorname{rad}(D)$. Fixing the three parts $D_i$ makes the separation of two distinct primitive slopes $a/c$ at least $D/(4X^2)$, because the cross determinant is nonzero and divisible by each of the pairwise coprime $D_i$. The slopes lie in an interval of length $O(B/X)$, so there are at most $1+O(XB/D)$ pairs for these fixed parts. All deep primes occur in $D$. Their log radical $R_{\rm deep}$ is $o_\rho(H)$, and the log radical of the remaining primes of $D$ is at most $V$, since $d_p-1\ge1$ on that support. Consequently

$$
\log D=R+V+U\ge 2R+U-o_\rho(H).
$$

The upper bound $D\le abc\ll BX^2$ gives $R\le 3H/2-u/2+o_\rho(H)$. Let $w(m)=1/\operatorname{rad}(m)$ with $w(1)=1$. The sum $\sum_{m\le2X}w(m)$ is $\exp(O(\sqrt H))$ by the Euler product of IR19.4. Since $w(D_1)w(D_2)w(D_3)=e^{-R}$, summing the slope count after factoring out this weight gives a bin count at most

$$
\exp(o_\rho(H))\left(XB e^{-u-v}+e^{3H/2-u/2}\right).
\tag{IR21.6}
$$

The first term is at most $(XB)^{2/3}e^{-\lambda/3}$ up to a factor $\exp(O(\rho H)+o_\rho(H))$, since $u+v\ge(v+3u)/3$. This is at most $X^{4/3}e^{-\lambda/3}$ times that factor. [IR19 powerful-part count](21-arithmetic-degree-tail.md#2-counting-triples-in-a-degree-tail)

For an independent upper bound on the same bin, apply the three-pair Hölder estimate of IR19. Each pair of entries determines the triple, so the sum of $(w(a)w(b)w(c))^{2/3}$ is at most $\exp(O(\sqrt H))$. By primitivity $w(a)w(b)w(c)=w(abc)$, and the radical bound in the bin is $\operatorname{rad}(abc)\ll BX^2e^{-u-v}$. This gives the bin bound

$$
\exp(O(\sqrt H))X^{4/3}B^{2/3}e^{-2(u+v)/3}
\le \exp\left(2H/3+4u/3-2\lambda/3+O(\rho H)+o_\rho(H)\right),
\tag{IR21.7}
$$

where the inequality follows from (IR21.5) and $u+v=(v+3u)-2u$. To combine (IR21.6) and (IR21.7), keep the first term of (IR21.6) and bound the smaller of its second term and (IR21.7) by the geometric interpolation with shares $8/11,3/11$. The exponent is

$$
\frac8{11}\left(\frac32 H-\frac u2\right)
+\frac3{11}\left(\frac23H+\frac{4u}3-\frac{2\lambda}3\right)
=\frac{14}{11}H-\frac2{11}\lambda.
$$

Here $\min(A+B,C)\le A+\min(B,C)$ for nonnegative $A,B,C$. There are $O((2+H)^2)$ bins and $O(2+H)$ ranges, since $0\le U,V\le3h$. Choose $\rho$ sufficiently small in terms of $\epsilon$, then absorb the remaining $o_\rho(H)$ terms and the polynomial number of bins into $X^\epsilon$. None of these errors depends on $\lambda$. This proves (IR21.1) and the stated abundance at $\lambda=0$.

The result counts exceptions on the pinned all-channel domain. A uniform lower estimate on those exceptional triples and the global supported comparison remain open. The abundance is a count of individual degrees in one band, with the original finite indices and real norm charged on each weight. A bound for the sum of unnormalized costs over the band is a separate question.
