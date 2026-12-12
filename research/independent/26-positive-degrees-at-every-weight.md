# IR24 — Positive arithmetic degrees at every retained weight outside a single exceptional set

BN-01 and BN-06, F0.5c. Let $1\le a\le b$, $a+b=c>32$, be primitive, with all three channels active. Work on the actual indexed CB38–41, CB46–49 and CB98–100 data, with AP63–70 on their stated rational specialization, period and integral-image hypotheses. At weight $k$ use CB98's prescribed reduced boundary evaluation lattice and CB100's original real Deligne norm. Write $\mathcal D_k$ for its degree and $I_k$ for its index in the full scaled dual. Put $h=\log c$ and $K=\lfloor(1+h)^{1/5}\rfloor$. The weights are all original even $4\le k\le K$ for the same triple. [Main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38) · [C39 pin 3a87dff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) · [A32, primitive valuation lattice](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c79e72d0aa6e0c1473897feede7d03ab0b49c654/research/kummer-frobenius/A32/odd-primes.md#when-pnmid-d) · [CB98](../grh-comparison/91-compact-support-and-jet-determinants.md#cb98-the-compact-support-detector-as-an-exact-common-rational-evaluation-line) · [CB100](../grh-comparison/95-real-deligne-compact-support-and-second-digit.md#cb100-a-coefficient-defined-real-metric-on-a-deligne-dual-readout)

Let $d_p=v_p(abc)$, and define the total exponent excess and the log radical of the powerful part by

$$
E=\sum_{p\mid abc}(d_p-1)\log p,\qquad
R=\sum_{d_p\ge2}\log p .
$$

**Theorem on the pinned arithmetic inputs.** Uniformly for every original even $4\le k\le K$,

$$
\log I_k\le 2E-R+O(h^{7/10}\log(2+h)),\qquad
\mathcal D_k\ge \log(ab)-3E+R-O(h^{7/10}\log(2+h)).
\tag{IR24.1}
$$

For sufficiently large $X$ put $H=\log X$. For every $\lambda\ge0$, the number of triples with $X\le c<2X$ and $\mathcal D_k\le-\lambda$ at any such weight is at most

$$
\exp\bigl(O(H^{7/10}\log(2+H))\bigr)
\left(X^{4/3}e^{-\lambda/3}+X^{14/11}e^{-2\lambda/11}\right).
\tag{IR24.2}
$$

In particular every retained weight, including $k=4$, has positive degree outside a single set of at most $X^{4/3+o(1)}$ triples in the height interval. The powers of $X$ and the threshold exponents agree with the IR21 count for a fixed positive fraction of the weights. [IR21](23-abundant-positive-degrees.md)

## 1. One index allowance for all the weights

Use the normalization-exception set $S_k$ of CB47 and IR22, including $p\le k+2$ and the clearing primes. Write $b_{p,k}$ for the order of the surviving direction in the actual zero-valuation quotient and $j_{p,k}$ for the raw cyclotomic order, allowing infinity. At an active prime outside $S_k$ with $p>2d_p$, IR22 gives $b_{p,k}=0$ if $2d_p\le k$. Otherwise its bound is

$$
b_{p,k}\le \min(j_{p,k},2d_p-k-1)+2\le2d_p-3.
$$

This is the actual marked quotient order from the A32 moment basis. Thus in both ranges $b_{p,k}$ is bounded by the local coefficient of $2E-R$, which is zero for $d_p=1$ and $2d_p-3$ for $d_p\ge2$. [IR22, §2](24-index-at-every-weight.md#2-a-constant-error-at-good-primes-above-twice-the-depth)

At the other active primes use CB47.1 in the form $(b_{p,k})_+\le2d'_p+F_{p,k}$, where $d'_p=d_p$ for odd primes and $d'_2=d_2-4$ at an active dyadic place. Since $d'_p\le d_p$, the excess over the coefficient of $2E-R$ is at most $F_{p,k}+3$. At $p\in S_k$ the weighted sum of these allowances is $O(k^2\log(2+k))$ by CB47.2. Outside $S_k$ the remaining exceptional primes satisfy $p\le2d_p$, with $F_{p,k}=O(k)$. They have total log mass $O(\sqrt{1+h}\log(2+h))$. Indeed the primes up to $\sqrt{1+h}$ satisfy the bound by direct counting, and at larger primes $d_p\ge p/2>\sqrt{1+h}/2$, so their log mass is at most $2\sum_p d_p\log p/\sqrt{1+h}\le6h/\sqrt{1+h}$. This gives the weighted allowance $O(k^2\log(2+k)+k\sqrt{1+h}\log(2+h))$ for every weight. [CB47.1–2](../grh-comparison/28-cyclotomic-inverse-mass.md#cb47-all-noncyclotomic-exceptional-allowances-are-summable)

For the actual boundary index, write $Q_p^0=p^{a_p}\mathbb Z_p\bar z$ in the rational generator of CB41 and use $t_{p,k}$ for the marked mixed order of $\bar z$. At active $p$ its contribution is $a_p+t_{p,k}$, with $a_p\le v_p(D_k^{\rm clr})$ and $t_{p,k}\le b_{p,k}+v_p(D_k^{\rm clr}d'_p)$ by the AP69a unit factor and AP70.5. At inactive primes the full evaluation lattice contributes zero to the index. The extra source and mixed costs are $O(k\log(2+k)+\sqrt{1+h})$ as in IR22, using the clearing integer and the least common multiple of the active depths. Since $k\le(1+h)^{1/5}$, the index estimate in (IR24.1) follows. [AP69a at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md#ap69a-normalize-the-actual-marked-kernel-including-at-2) · [AP70.5 at C39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/43-mixed-coefficient-quotient.md#ap70c-exact-active-place-realization-with-the-original-marked-kernel-retained) · [CB49](../grh-comparison/29-mixed-extension-lower-bound-test.md#cb49-exact-order-in-the-full-mixed-integral-image) · [IR20.6](22-degree-and-escaping-contacts.md#2-transfer-to-the-actual-finite-index-and-real-norm)

CB41/43/46 and CB100 give the following degree formula, with the original factor $\|\eta\|$ in the real norm and the actual index $I_k$.

$$
\mathcal D_k=\log R_*-h-\log I_k+O(k\log(2+k+h)+\log(2+h)).
$$

The active radical has $\log R_*=\log\operatorname{rad}(abc)+O(1)$, with the possible loss at $2$, and $\log\operatorname{rad}(abc)=h+\log(ab)-E$. This proves the degree estimate of (IR24.1). All of the allowances are uniform in $k$, so the same arithmetic inequality applies if even one weight is in the degree tail. [CB46](../grh-comparison/27-all-weight-real-rank.md) · [IR20.7](22-degree-and-escaping-contacts.md#2-transfer-to-the-actual-finite-index-and-real-norm)

## 2. A single exceptional count

Fix a dyadic range $B\le a<2B$ with $B\le X$ and place $E$ in a unit interval $[e,e+1)$. Write $L=H^{7/10}\log(2+H)$. With $X/2\le b<2X$, (IR24.1) gives the condition for a triple in the tail

$$
0\le R\le 3e-\log(XB)-\lambda+O(L).
\tag{IR24.3}
$$

For each of $a,b,c$, fix its full powerful part, retaining $p^{d_p}$ for each prime of exponent $d_p\ge2$ in that entry. Their product $D$ satisfies $\log D=E+R$. By the slope separation in IR19, for fixed parts there are $1+O(XB/D)$ primitive triples in the range. Factoring out the weight $e^{-R}$ and summing the three reciprocal-radical weights gives a factor $\exp(O(\sqrt H))$ by (IR19.4). Using (IR24.3) bounds the count in this bin by

$$
\exp(O(L))\left(XB e^{-e}+\exp(3e-\log(XB)-\lambda)\right).
\tag{IR24.4}
$$

Since $R\ge0$, the first term is at most $\exp(O(L))(XB)^{2/3}e^{-\lambda/3}$. [IR19, slope and reciprocal-radical bounds](21-arithmetic-degree-tail.md#2-counting-triples-in-a-degree-tail)

For a second bound, apply the three-pair Hölder inequality with weight $1/\operatorname{rad}(n)$ as in IR19 and IR21. The weighted sum of $(\operatorname{rad}(abc))^{-2/3}$ over primitive triples in the range is at most $\exp(O(\sqrt H))$. In the bin $\operatorname{rad}(abc)=abc\,e^{-E}\ll BX^2e^{-e}$, giving the count

$$
\exp(O(\sqrt H))X^{4/3}B^{2/3}e^{-2e/3}.
\tag{IR24.5}
$$

[FP11, pair weights](first-principles/averages.md) · [IR21, counting argument](23-abundant-positive-degrees.md#2-counting-the-exceptional-triples)

Keep the first term in (IR24.4) and take the minimum of the second term with (IR24.5). Interpolate the latter two terms with shares $2/11$ and $9/11$. The bin exponent cancels:

$$
\frac2{11}(3e-\log(XB)-\lambda)
+\frac9{11}\left(\frac43H+\frac23\log B-\frac23e\right)
=\frac{10}{11}H+\frac4{11}\log B-\frac2{11}\lambda .
$$

The second bound is therefore at most $\exp(O(L))X^{14/11}e^{-2\lambda/11}$, and the first is at most $\exp(O(L))X^{4/3}e^{-\lambda/3}$. There are $O(H)$ dyadic ranges and $O(H)$ exponent bins. Their factor is absorbed by $\exp(O(L))$, proving (IR24.2). The first term dominates for $\lambda\le(2/5)H$.

Integrating (IR24.2) over $\lambda\ge0$ gives

$$
\sum_{\substack{\text{triples}\\X\le c<2X}}
     \max_{\substack{k\ \mathrm{even}\\4\le k\le K}}(-\mathcal D_k)_+
\le X^{4/3}\exp\bigl(O(H^{7/10}\log(2+H))\bigr).
$$

The same bound holds for the sum over all triples and all retained weights of $(-\mathcal D_k)_+$, since multiplication by $O(H^{1/5})$ is absorbed in the error. This gives an aggregate bound on the actual indexed lines. A uniform sublinear lower bound at growing weights and GP remain open. [GP](../../manuscript/16-global-cornerstone.md#gp-the-precise-target)
