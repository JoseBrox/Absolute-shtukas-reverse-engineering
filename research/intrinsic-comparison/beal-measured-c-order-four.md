# The order-four measured-C fibre in its attached long flags

Use the [actual pinned Beal case](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2567-L2593) on the dihedral cover at $p=3$, $v_3(C)=4$, with weight zero. This follows the [order-three measured-C calculation](beal-measured-c-order-three.md), but uses the actually attached long flag of each root rather than one flag fixed across the three labels. It does not derive a global source theorem.

## Actual slope and root marks

Set $z=1/r=9a$, so $a^2=-C/(81B)$ is an unramified unit. Let $V=-U$ and $\rho=\zeta-\zeta^2$. The [scaled source cubic](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2494-L2524) has three simple labels in $\mathbb F_3$, one near each $\zeta^j$. The fixed sign needs at most an unramified quadratic coefficient field for $a$, not a cubic residue extension. On the root $V_0$ nearest $1$, set $H=(V_0-1)/(3(V_0+1))$. The equation
$$
 H(1+3H^2)=a(1+27H^2),\qquad \bar H=\bar a
$$
gives its unique unramified lift by the derivative being a unit modulo three. On the other two labels the true nearest long flag is its deck carry. The normalized marks $(V_j-\zeta^j)/\rho^2$ reduce to $\bar a$ when $V_j=\zeta^j V_0$, whereas the chosen sign is not visible in $U$ modulo three.

Use the [long frame](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L813-L923) $\alpha=(2,-1),\ \beta=(1,0)$. Its unit leading coefficient is $-\zeta-\zeta^2V_0$, so the slope is $s=-6\rho H/(1+3\rho H)$. Writing $b=-2H$ gives
$$
 s=3(u+v\rho),\qquad
 u=-\frac{9b^2}{2(1+27b^2/4)}\in9R,\quad
 v=\frac{b}{1+27b^2/4}\in R^\times .
$$
Here $R$ is the unramified coefficient ring containing $a$. The carried frames have the same formula in their own coordinates. Freezing $\alpha$ rather than carrying it gives contact one on the other two roots, not the actual attached contact $3/2$. For a concrete primitive source triple take $32=-49+81$ with $z=9/7$ and $V_0=-2$.

## Exact paired read and finite integral receiver

Use $Q=[\rho]$ with the compatible bracket $Q^2=-[3]$, and $\xi=3+Q^2$. Write coefficient lifts without hats and $S=3u+3vQ$. The true lower algebraic lift of $\rho$ is $Q-\xi/(2Q)$ modulo $\xi^2$; the exact conormal relative to $S$ is $v\rho/2$, of valuation $1/2$. Thus
$$
 S_0=S+\xi vQ/2
$$
is a genuine integral representative of both lower layers. In the [source selected pair](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1600-L1724) its exact lower common kernel is $Y_1=-S_0Y_2+\xi^2Z$. The upper read on that input is
$$
 \Delta\theta_1Y_2+576\theta_1Z,\qquad
 \Delta=3[(u-\sigma u)+(v-9\sigma v)\rho] .
$$
For these rational source fibres, $\sigma a=\pm a$ and the simple equation for $H$ is odd; thus $\sigma u=u$ and $\sigma v=\pm v$ with the matching sign. In particular $\Delta$ is an exactly pure ramified multiple, not just so at its initial digit. Indeed $\theta_1Q=\rho^3$ and $\theta_1\xi=-24$. Hence $v_3(\Delta)=3/2$ and the exact selected valuations are $(0,0,3/2)$, attained by $(1,0)$, $(\xi,0)$, and $(-S_0,1)$ at their respective steps. Their weighted sum in this pair is $1/2$; the primitive correction is zero as in the actual long source case.

In the [finite monic receiver](beal-native-monic-witt-core.md), the upper evaluation ring is $R[\rho]$ in the full $M=2$ core and $R[\rho^3]$ in its $Q$-only part. For a common coefficient that preserves both specified lower layers, the possible corrections at the upper value lie in $576$ times the upper evaluation ring. In the full core the least integral scalar is 3, because $v_3(\Delta)=3/2<2$ but $v_3(3\Delta)>2$. In the $Q$-only part it is 9: $3\Delta/576$ has a unit coefficient on $\rho$ and lies outside $R[\rho^3]$, whereas $9\Delta/576$ lies inside. With only the lower value, the conductor is instead $-24$ times the upper order. No clearer is needed in the full core and 3 is sharp in the $Q$-only part. These conclusions concern the selected coefficient and fixed conormal normalization, not equality of the entire comparison rings.

On normalizing the upper pair by $3\rho$, its two coefficients reduce modulo three to $(\bar v,-\rho)$, using $576/(3\rho)=-64\rho$. This retains a second nilpotent lane, not another scalar root label. The smaller order lacks one digit in the first coefficient column alone; retaining the full conductor column supplies it independently.

## The bracket derivative is not the linear conormal correction

The source derivative $\partial s$ is defined relative to $[s]$, not to the polynomial reference $S$. We have $s=3\rho v(1+\rho^3H)$. Compatible brackets give $\partial\log(3\rho)=1/2$. The factor $W=1+\rho^3H$ has an integral algebraic width-two representative with upper value $1+9\sigma(H)\rho^3$. Subtracting $\theta_1[W]=W^3$ gives valuation at least $5/2$. Dividing by $\theta_1\xi=-24$ and reducing by the Frobenius congruence shows $\partial\log W$ has zero residue. For the unramified unit $v$ the corresponding cube of the residue of $\partial\log v$ is
$$
 \frac{\sigma(v)-v^3}{-24v^3}\pmod 3.
$$
Since $v\equiv-2a+6a^3\pmod9$ and $\sigma a=a$ or $-a$ according to square type, the residue of $\partial\log s$ is $2t$ if $a^2=1+3t$, and $2+t$ if $a^2=-1+3t$. Thus the source can take $d=c=3/2$; equality $v_3(\partial s)=3/2$ holds when the displayed residue does not vanish. It vanishes on the actual local primitive examples $-1=-82+81$ and $4=-77+81$, one of each type, while $32=-49+81$ gives residue one. This strengthening of the derivative bound leaves the chosen pair pivots unchanged. It asserts no specific higher valuation in the two vanishing cases.

For an integral complement shear $\beta_k=\beta+k\alpha$, the slope is $s/(1-ks)$ and the corresponding lower representative is $S_0/(1-kS_0)$. Its denominator is a unit already in the common $Q$-only monic order: $S_0$ is nilpotent modulo three. The new upper discrepancy differs by a unit factor with leading residue one; directly the new slope still has the form $3(u_k+v_k\rho)$, $u_k\in9R$, $v_k$ a unit. Thus both clearers remain sharp and the normalized raw row is unchanged modulo three. The bracket derivative digit is unchanged as well, since $\partial\log(1-ks)$ has zero residue by using the integral lower representative $1-kS_0$ in the same congruence argument. These claims concern integral changes of complement to the same attached flag.

[Exact controls](../../computations/check_beal_measured_c_order_four.py).
