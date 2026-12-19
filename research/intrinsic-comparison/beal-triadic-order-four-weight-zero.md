# The next measured triadic Beal fibre at weight zero

Keep the same pinned source and the actual measured-$B$ branch on $D$ as in the [order-three boundary comparison](beal-triadic-weight-zero-boundary.md), but take $v_3(B)=4$. The source again uses weight zero and its paired $(2,1)$ frequency interval, now with positive short contact $c=1/2$; see [d8a, L2567–2588](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2567-L2588). This is a calculation of the selected local read, not a global Beal or gain theorem.

## The actual slope is a ramified first digit

Take $r=9a$ with $a^2=-B/(81C)$ an unramified unit (at most quadratic over the unramified base). For the root $U_0$ nearest the short flag at one, put
$$
 H=(U_0-1)/(3(U_0+1)),\qquad
                  H(1+3H^2)=a(1+27H^2).
$$
The equation follows by substituting $U_0=(1+3H)/(1-3H)$ into the cubic relation of $D$. It has a unique unramified Hensel lift with $\bar H=\bar a$ because the reduction is linear. The other two marked points are obtained by $U_j=\zeta^jU_0$, and their short bases are transported by the actual unimodular matrix $J=\bigl(\begin{smallmatrix}0&-1\\1&-1\end{smallmatrix}\bigr)$ of the normalized row. Explicitly the carried short bases are $(0,1)J^j,(1,0)J^j$. On the actual scaled variable $T=(U-1)/\rho$ the equation is $T^3-\rho T^2-T=2\rho a/(1-\rho^4a)$. Reducing modulo 3 gives $T=x+\epsilon(\bar a-x^2)$ for $x\in\mathbb F_3$, so $U=1+\epsilon x$ separates the three deck labels but not the sign of $a$. The extra half-layer $(U_j-\zeta^j)/\rho^2\bmod\rho=\bar a$ retains the sign, as does the carried slope's pure ramified digit. With the carried short bases the calculation below is identical; this does not assert equality with the slopes in a frozen basis.

In the short basis the slope is (write $b=2H$)
$$
 s=\frac{b\rho}{1-b\rho/2}=u+v\rho,qquad
 u=-\frac{3b^2}{2(1+3b^2/4)},\qquad v=\frac{b}{1+3b^2/4}.
$$
Thus $u\in3W(k)$, $v$ is a unit, and the true slope modulo three is the nonzero pure ramified digit $\bar v\epsilon$, with $\epsilon=\rho\bmod3$. This is precisely where order four differs from the unramified slope at order three. The two sign clouds remain distinct in this marked short read. All the quantities use the chosen ray of $r$; reducing the original triple alone does not choose that mark. For example $(-2,81,-83)$ and $(79,162,-83)$ are primitive rational $D$ triples with $|A|\le\min(|B|,|C|)$, exact $v_3(B)=4$ and the same reduction modulo 81, but opposite square status for the unit defining $a$. Depth five determines that status, not the sign or the starting deck label. Either status needs at most an unramified quadratic coefficient extension, unlike the order-three square-type cloud.

## Exact selected source pivots

Write $Q=\langle\rho\rangle$ with compatible square $Q^2=-\langle3\rangle$ and $\xi=3+Q^2$. The lower two-width algebraic representative of the slope is $S+\xi E$ with
$$
 S=\widehat u+\widehat v Q,\qquad
 E=\frac{\widehat v Q}{2\langle3\rangle}.
$$
Here hats are unramified Witt coefficients; this expression means the algebraic representative modulo $\xi^2$ in the localized receiver. Indeed solving the square-root lift of $\rho^2=-3$ gives first coefficient $-1/(2\rho)$, so $\theta_0 E=-v/(2\rho)$ has valuation $-1/2$. Consequently the first pivot is zero and the second on the first kernel has exact valuation $-1/2$. It is a fractional conormal coefficient, not an ordinary integral residue slot.

The first kernel has $Y_1=-S Y_2+\xi y$. Its second equation is $\theta_0 y+\theta_0(E)\theta_0Y_2=0$. Since $E^{-1}=-2Q/\widehat v$ is integral, the joint lower kernel is parametrized by
$$
            Y_2=(2Q/\widehat v)y+\xi t
$$
with $y,t$ freely integral. Put $\Delta=s-\theta_1 S$, of valuation $1/2$ since $\theta_1 S=\sigma u+\sigma v\,\rho^3$ has valuation at least one. With $\theta_1\xi=-24$, the actual upper value on that kernel is
$$
       (-24+2\rho^3\Delta/\sigma v)\theta_1y
                            -24\Delta\theta_1t .
$$
The two coefficients have valuations one and $3/2$, respectively. Choosing $y=1,t=0$ attains the first, so the exact three pivots of this paired test are **$(0,-1/2,1)$**. They even have witnesses in the $Q$-coefficient suborder. In the source weighting the paired contribution is $-1/2+1/3=-1/6$; this calculation is on the isolated selected columns with their common lower kernel. It is not a statement about simultaneous lower kernels at all frequencies. After dividing this actual upper row by 3, its two coefficients reduce modulo 3 to $1$ and $\bar v\epsilon$; in the smaller order the reductions of $\theta_1y,\theta_1t$ are unramified constants, as $\theta_1 Q=\rho^3$ is zero modulo 3. Thus dropping the $t$ label loses a real ramified digit already at precision nine even though the first upper pivot is unchanged. For the concrete control below the normalized row is $(1,-\epsilon)$ modulo three. The two coefficients divided by 3 form an $R$-basis of $R[\rho]$: their matrix on the unramified and ramified coefficient digits is invertible modulo three. Taking constant $y,t$ already attains the full image $3R[\rho]$ for the selected upper read from the smaller common order.

A particularly concrete actual local control is $(A,B,C)=(32,81,-49)$ with $r=9/7$, $U_0=-2$, $H=1$ and $s=(\rho-3)/2$. Here $\Delta=2\rho$ and the two upper coefficients simplify to $48,-48\rho$. The example is a primitive rational $D$ fibre at this place, not claimed to satisfy the global power hypotheses.

## Two different integral coefficient receivers

The genuine [CP216 monic receiver](beal-native-monic-witt-core.md) at the needed root grade is
$$
 C=R[X]/((X^6-3)^2(X^2-3)),\quad R=W(k),\quad
 \xi=3-X^6,\quad Q=\widehat i X^3,
$$
where $i$ is the chosen unramified square root of $-1$. At the upper slot $\theta_1 X=\sqrt3$, $\theta_1 Q=\rho^3$ and $\theta_1\xi=-24$. The full upper coefficient order is $R[\rho]$. The smaller suborder generated by $Q$ has equation $(Q^2+3)^2(Q^2+27)=0$ and upper order $R[\rho^3]=R+3\rho R$. Its lower order still contains the stated lower slot. The common lower kernel is the monic $\xi^2$ factor in either comparison. Thus the respective upper correction ideals are $576R[\rho]$ and $576R[\rho^3]$.

To match the same scaled slope $3^hs$ in both source slots with its prescribed conormal, $h=0$ already fails lower integrality. For $h\ge1$ a genuine integral representative of the lower part is
$$
       L_h=3^hS+3^{h-1}\xi\widehat v Q/2.
$$
Its upper evaluation is $3^h(\sigma u-3\sigma v\rho^3)$. The upper discrepancy has valuation $h+1/2$, with ramified coefficient $v-9\sigma v$ a unit. Therefore the exact first integer power clearer is **9** in the full order (also in the full integral source), but **27** in the smaller $Q$-order: at $h=2$ the correction divided by 576 is integral with a unit $\rho$ coefficient, unavailable in $R+3\rho R$. Multiplying by three puts that coefficient in $3\rho R$. In the explicit $s=(\rho-3)/2$ control the missing correction at $h=2$ is $-\rho/16$.

The order missing one digit can be repaired without importing all root grades. Inside $C$ add the single $R$-module lane generated by $\xi^2(-\widehat iX)$ to the smaller order. It vanishes in the lower slot and has upper value $576\rho$. This is exactly the suborder of $C$ whose lower slot is in the old smaller order, by subtracting an old representative and applying the full common-lower-kernel rule. Its rank is unchanged and its quotient over the smaller order is one $R/3$ digit. The $9s$ correction is a unit multiple of this missing digit; any intermediate coefficient algebra carrying that correction must keep the entire digit. This distinguishes a minimal supported repair from assuming the source coefficient Frobenius fixes the physical ramified digit.

For comparison use the *same inherited root multiplier* $X^k$, not a scalar $3^h$. For $k<3$ the lower conormal is not integral, since $\theta_0(X)^k$ has valuation $k/6$. For $k\ge3$ an integral lower representative is
$$
     X^kS-\xi\widehat v X^{k-3}/(2\widehat i).
$$
At the upper slot, after removing $\theta_1(X)^k$, the discrepancy is
$s-[\sigma u+(5/9)\sigma v\rho^3]$, of valuation $-1/2$. Thus the full upper conductor condition requires $k/2-1/2\ge2$: the exact first inherited root power is $X^5$. The order-three integral slope in the [preceding comparison](beal-triadic-weight-zero-boundary.md) has unit discrepancy and needs $X^4$ in this same chart. These root-power statements use the marked inherited generator and do not assign a single homogeneous degree to the whole slope.

[Exact controls](../../computations/check_beal_triadic_order_four_weight_zero.py).
