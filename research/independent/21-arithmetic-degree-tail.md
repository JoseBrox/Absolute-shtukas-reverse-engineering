# IR19 — A degree bound and exceptional count for the weight-four marked line

BN-01, F0.5c. Let $1\le a\le b$, $a+b=c>32$, be primitive, with all three channels active. Work at weight four under the actual indexed lattice, period and mixed comparison hypotheses of CB98–100 and AP63–70. Write $\mathcal D=\widehat{\deg}D_{\rm Deligne}$ for CB100's arithmetic degree, using CB98's prescribed finite boundary lattice and reduced-radical scaling, and CB100's real Deligne norm. Let $I$ be the CB98 index in the full scaled dual. The degree estimate below is for that line, with its original marked relation. [Main pin a26553bc](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/a26553bc902baaeecc984869e18ca43cecc0be38) · [CB98](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/91-compact-support-and-jet-determinants.md#cb98-the-compact-support-detector-as-an-exact-common-rational-evaluation-line) · [CB100](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/95-real-deligne-compact-support-and-second-digit.md#cb100-a-coefficient-defined-real-metric-on-a-deligne-dual-readout) · [C39 pin 3a87dff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/3a87dff68e9fc4bae46e994df17c5521a24142a9) · [AP67 audit of the AP63 period input](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/40-ap63-audit.md)

Put $h=\log c$ and $d_p=v_p(abc)$. Separate the square and higher-power contributions to $\log(abc/\operatorname{rad}(abc))$ as

$$
V=\sum_{d_p=2}\log p,\qquad
U=\sum_{d_p\ge3}(d_p-1)\log p.
$$

**Theorem.** Uniformly on the stated inputs,

$$
\log I\le 3U+O(1),\qquad
\mathcal D\ge\log(ab)-V-4U-O(\log(2+h)).
\tag{IR19.1}
$$

For $X\le c<2X$, $H=\log X$, and $\lambda,t\ge0$, the corresponding exceptional counts are

$$
\begin{aligned}
\#\{\mathcal D\le-\lambda\}
&\le \exp\bigl(O(\sqrt H+\log(2+H))\bigr)
   \left(X^{3/2}e^{-\lambda/4}+X^{38/27}e^{-2\lambda/27}\right),\\
\#\{\log I\ge t\}
&\le \exp\bigl(O(\sqrt H+\log(2+H))\bigr)
   \left(X^2e^{-t/3}+X\right).
\end{aligned}
\tag{IR19.2}
$$

The first term in the degree tail dominates for $\lambda\le(10/19)H$. At $\lambda=0$ the theorem gives positivity outside at most $X^{3/2+o(1)}$ exceptional triples in the height interval.

## 1. The cost of the actual finite index

The active depth $d'_p$ equals $d_p$ at odd $p$ and $d_2-4$ at an active dyadic place. Use $\bar z$ with $f(\bar z)=1$ in the actual rational quotient of CB41, and write $Q_p^0=p^{a_p}\mathbb Z_p\bar z$. By (41.1), $a_p\le v_p(D_4)-v_p(u_0)\le v_p(D_4)$, where $D_4$ is the fixed clearing integer and $u_0\in\{1,3\}$. In particular this upper bound uses the lower lattice inclusion in (41.1). At each active prime the exponent of $I$ is $i_p=a_p+t_p$, where $t_p$ is the order of the image of $\bar z$ in the actual mixed lattice. The local rank theorem ensures this image is nonzero on the pinned period inputs. At the other primes CB98 uses the full evaluation lattice, so their index exponents are zero. [CB41](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/23-weight-four-real-quotient.md#cb41-actual-global-indexed-quotient-matched-real-metric-and-its-local-tate-maps) · [CB98](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/91-compact-support-and-jet-determinants.md)

Let $L_p$ be the actual zero-valuation lattice, and let $b_p$ be the order of $\bar Z$ in the quotient by the saturated marked line $H_p=X_p-r_p Z_p$. AP69a identifies $\bar z$ with a unit multiple of $\bar Z$ there. The unit comes from the nonselected channel and the factor $1-r_p/2$. This works at the active dyadic place with $v_2(r_p)=d'_2+4$. AP70.5 and CB49 compare this quotient to the full mixed lattice obtained by killing both original rows. The inclusion into the lattice enlarged by $(D_4d'_p)^{-1}$ gives

$$
t_p\le b_p+v_p(D_4d'_p).
\tag{IR19.3}
$$

[AP69a](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md#ap69a-normalize-the-actual-marked-kernel-including-at-2) · [AP70.5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/43-mixed-coefficient-quotient.md#ap70c-exact-active-place-realization-with-the-original-marked-kernel-retained) · [CB49](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/29-mixed-extension-lower-bound-test.md#cb49-exact-order-in-the-full-mixed-integral-image)

Take the fixed exceptional set of normalization primes of CB47 at weight four, including $p\le6$ and primes dividing $D_4$. At a good prime outside it, $a_p\le0$, and $b_p=0$ for $d_p=1,2$ by CB39. These depths are prime to $p$, so (IR19.3) gives $i_p=0$. For $d_p\ge3$, (66.2) gives $b_p\le3d_p-3-s_p$, with $s_p=\operatorname{ord}_{L_p}H_p\ge0$. If $p\nmid d_p$, this already bounds $i_p$ by $3(d_p-1)$. If $p\mid d_p$, AP69.3's coordinate estimate and CB69's absolute cube inclusion $p^5\mathbb Z_p^5\subset L_p$ give $\operatorname{ord}_{L_p}X_p\ge d_p-5$. Since $Z_p$ is integral and $v_p(r_p)=d_p$, also $s_p\ge d_p-5$. For $m=v_p(d_p)\ge1$ we have $d_p\ge7^m\ge m+5$, so this is at least $v_p(d_p)$, absorbing the full allowance in (IR19.3). This uses the absolute cube in the original Hodge coordinates. [CB39](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/22-marked-rank-two-arithmetic-quotient.md#cb39-exact-joint-mod-p-detector-and-the-local-quotient-inverse-problem) · [AP65–66](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/39-faithful-marked-quotient.md) · [AP69.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/42-all-active-inverse.md#ap69b-effective-depth-independent-estimate-whenever-the-bottom-is-nonzero) · [CB69](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/44-sharp-absolute-local-lattice.md)

At every active prime in the fixed set, (47.1) bounds $b_p\le2d'_p+O(1)$, including a possibly zero cyclotomic bottom. Thus $i_p\le3d'_p+O(1)$ by (IR19.3). Since $d'_p\le d_p$, this is at most $3(d_p-1)+O(1)$ for $d_p\ge3$, and the case $d_p=1,2$ has bounded cost. Summing with weights $\log p$ gives $\log I\le3U+O(1)$. [CB47.1 and the fixed normalization set](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/28-cyclotomic-inverse-mass.md#cb47-all-noncyclotomic-exceptional-allowances-are-summable)

Finally (41.4) and CB100 give

$$
\mathcal D=\log R_*-h-\log I+O(\log(2+h)).
$$

The error includes the real factor $\log\|\eta\|$. The active radical $R_*$ differs from $\operatorname{rad}(abc)$ by at most a factor of two. Since $\log\operatorname{rad}(abc)=h+\log(ab)-V-U$, the degree estimate in (IR19.1) follows. [Active radical in CB37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/21-all-channel-exterior-switching.md)

## 2. Counting triples in a degree tail

Use $w(n)=1/\operatorname{rad}(n)$ with $w(1)=1$. For $H=\log X$ and $\sigma=H^{-1/2}$,

$$
\sum_{n\le2X} w(n)
\le (2X)^\sigma\prod_p\left(1+\frac1{p(p^\sigma-1)}\right)
\le\exp(O(\sqrt H)).
\tag{IR19.4}
$$

The Euler factor sums all positive powers of $p$. Its logarithm is bounded by $1/(\sigma p\log p)$, and $\sum_p1/(p\log p)<\infty$ by dyadic summation using the elementary prime upper bound of IR10.5. [IR10.5](11-localized-height-bound.md#dense-arcs-and-good-primes)

Fix a dyadic range $A\le a<2A$ with $A\le X$. Here $X/2\le b<2X$. Bin $U,V$ in unit intervals. In a bin write $u,v$ for their lower endpoints. A triple in the degree tail satisfies

$$
v+4u\ge\log(XA)+\lambda-O(\log(2+H)).
\tag{IR19.5}
$$

For a fixed triple of full powerful parts $D_1,D_2,D_3$ (the products of $p^{v_p(n)}$ for $p^2\mid n$ in $n=a,b,c$), write $D=D_1D_2D_3$ and $R=\log\operatorname{rad}(D)$. Distinct primitive pairs $(a,c)$ give distinct slopes $a/c$. The cross determinant between two pairs with these fixed powerful parts is divisible by $D_1$, $D_3$ and, from $c-a=b$, by $D_2$. The parts are pairwise coprime, so successive slopes differ by at least $D/(4X^2)$. Their interval has length $O(A/X)$, giving $1+O(XA/D)$ pairs.

For triples in the bin,

$$
\log D=R+V+U,\qquad
R=V+R_3,\qquad
R_3=\sum_{d_p\ge3}\log p\le U/2.
$$

Since $D\le abc\ll AX^2$, we have $2V+R_3+U\le\log(AX^2)+O(1)$ and therefore $R\le\tfrac32 H-\tfrac14 u+O(1)$. Sum the slope bound with the weight $w(D_1)w(D_2)w(D_3)=e^{-R}$ factored out. By (IR19.4), the count in this bin is at most

$$
\exp(O(\sqrt H))\left(XA e^{-v-u}+e^{3H/2-u/4}\right).
\tag{IR19.6}
$$

From (IR19.5), the first term is at most $(XA)^{3/4} e^{-\lambda/4}\exp(O(\log(2+H)))$.

For a second bound, apply Hölder's inequality to the three pair weights $(w(a)w(b))^{1/3}$, $(w(a)w(c))^{1/3}$ and $(w(b)w(c))^{1/3}$. Each pair determines the third entry. By (IR19.4) the sum of $(w(a)w(b)w(c))^{2/3}$ over the triples is $\exp(O(\sqrt H))$ or less. Primitivity gives $w(a)w(b)w(c)=w(abc)$. In the bin $\operatorname{rad}(abc)\ll AX^2e^{-v-u}$, so the count is at most

$$
\begin{aligned}
\exp(O(\sqrt H))X^{4/3}A^{2/3}e^{-2(v+u)/3}
&\le\exp(O(\sqrt H+\log(2+H)))e^{2H/3+2u-2\lambda/3},
\end{aligned}
\tag{IR19.7}
$$

using (IR19.5). [FP11 pair-weight inequality](first-principles/averages.md)

Combine the first term of (IR19.6) with the smaller of its second term and the bound in (IR19.7). The minimum of the two exponents is at most their convex combination

$$
\tfrac89(\tfrac32 H-\tfrac14u)+
\tfrac19(\tfrac23 H+2u-\tfrac23\lambda)
=\tfrac{38}{27}H-\tfrac{2}{27}\lambda.
$$

There are $O((2+H)^2)$ bins and $O(2+H)$ ranges for $a$. Using $A\le X$ proves the degree tail in (IR19.2). Comparing the two exponents gives the stated crossover.

## 3. Counting triples with large finite index

For this count fix only the three parts consisting of the full prime powers with $d_p\ge3$. Their product $D$ has $\log D=R_3+U$ and $3R_3\le\log D\le3\log(2X)$. Hence $e^{R_3}\le2X$. If $\log I\ge t$, (IR19.1) gives $U\ge t/3-O(1)$. The same slope argument, with the full interval $0<a/c\le1/2$, bounds the number for each choice by $1+O(X^2/D)$. Factor out the weight $e^{-R_3}$ and apply (IR19.4). This gives the second estimate of (IR19.2).

These bounds concern individual indexed degrees and the sizes of their exceptional sets on the stated arithmetic domain. The uniform sublinear lower bound through the exceptional sets and the higher supported comparison remain open.
