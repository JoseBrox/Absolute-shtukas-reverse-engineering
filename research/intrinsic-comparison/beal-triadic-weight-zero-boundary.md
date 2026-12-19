# The measured order-three Beal fibre at weight zero

**Scope.** This is the actual measured-$B$ branch on the dihedral cover $D$ at $p=3$, $m=v_3(B)=3$, $j=0$. We use the [pinned cube-root lemma](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2494-L2524), the [measured rational case](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2567-L2589), and its [actual paired read](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1600-L1724). It is neither the positive-contact short flag nor the measured-$C$ long branch. The results below are a local exact selected-read calculation, not a reconstruction of the whole Fontaine ring, a replacement height estimate for the full argument, or a proof of Beal.

## Three actual root labels, and when they fit the native coefficients

Use the source conventions $A=B+C$, $r^2=-B/C$, $U^3=(1+r)/(1-r)$, $\zeta=\zeta_3$, $\rho=\zeta-\zeta^2$ with $\rho^2=-3$. The ratio $a=r/\rho^3$ is an unramified unit satisfying $a^2=(B/27)/C$. At the chosen sign write $X=(U-1)/\rho$. Its exact equation is
$$
 X^3-\rho X^2-X=2a/(1-\rho^3a).
$$
The reduction $x^3-x=c$, $c=2\bar a\ne0$, is separable. The cubic deck action on the actual roots gives translation of their residue labels by a unit step in $\mathbb F_3$ (with the stated $\rho$ convention, $U\mapsto\zeta U$ gives $x\mapsto x-1$).

If $(B/27)/C$ is a square modulo three, $c\in\mathbb F_3^\times$. No root is in $\mathbb F_{81}$: taking its trace to $\mathbb F_3$ would give $0=4c=c$. Over $\mathbb F_3$ the cubic has no root and splits over $\mathbb F_{27}$; all three roots differ by $\mathbb F_3$. Thus extending the native coefficient field $\mathbb F_{81}$ needs exactly relative degree three, i.e. $\mathbb F_{3^{12}}$, and simple-root lifting supplies the corresponding unramified addition to the ramified ground order. If the source field has already been enlarged to contain $i$, its residue field contains $\mathbb F_9$ and the intrinsic square-case compositum for these data is $\mathbb F_{3^6}$; that is a different base choice from the native $\mathbb F_{81}$. If the ratio is nonsquare, $c$ lies in $\mathbb F_9$ and $c^3=-c$, so the three roots are exactly $c+\mathbb F_3$ and already lie in $\mathbb F_9\subset\mathbb F_{81}$. These are two different actual rational cases: $(A,B,C)=(1,27,-26)$ is square and $(2,27,-25)$ nonsquare. Both are primitive with $|A|\le\min(|B|,|C|)$. Even the extension type cannot be read from the unchanged integer entries before depth four: $(-4,27,-31)$ and $(23,54,-31)$ are congruent componentwise modulo 27, satisfy the same conditions with exact $m=3$, and have opposite square status. Reduction modulo 81 suffices for the status because $C$ is a unit; it does not select the sign of a root label.

## Cancellation and the actual unramified slope

The weight-zero integral chart uses $s=(\zeta-\zeta^2U)/(1-U)=\zeta^2-X^{-1}$. In the ramified coefficient reduction by $3$, let $\epsilon=\rho\bmod3$ so $\epsilon^2=0$. With the unramified field embedded, the cubic equation gives the exact lift
$$
 X=x-\epsilon x^2,\qquad U=1+\epsilon x,\qquad
 X^{-1}=x^{-1}+\epsilon,\qquad s=1-x^{-1}.
$$
Here $\zeta^2=1+\epsilon$ in that ring. Thus the nilpotent term in the slope cancels, even though it remains in the raw cubic root $U$. The classes $s$ are distinct and outside $\mathbb F_3$.

There is also an exact unramified statement before reduction. Inverting the fractional-linear map gives $U=(s-\zeta)/(s-\zeta^2)$, and substituting in $r=(U^3-1)/(U^3+1)$ gives
$$
                a(2s+1)(s^2+s-2)=s(s+1).
$$
For $z=s-1$ the reduced polynomial is $\bar a z^3+z^2-1=0$ and its derivative is $-z$, a unit at every $z=-1/x$. The actual $s$ is therefore the unique Hensel lift in the unramified coefficient field with that residue. This uses the actual nonzero square-root and cube-root marks, not a generic unramified assumption for all Beal flags.

## Exact selected source read and a finite coefficient comparison

At base frequency $u=3/2$ the actual $D$ slots $u,3u$ have widths $(2,1)$. Weight zero means $T=1$ and the two input coordinates $Y_1,Y_2$ range independently over $A_{\inf}$. The first two evaluations are the value and first coefficient of $Y_1+\widetilde{s}_0Y_2$ in $H_{0,2}$. Because $s$ lies in the unramified coefficient ring $W(k)$, its canonical Witt lift $S$ represents $\widetilde s_0$ there: unramified integral algebraic lift is unique, and $\theta_0 S=s$, $\theta_1 S=\sigma(s)$ for the coefficient Frobenius $\sigma$. Thus the first two pivot minima are both zero, already attained by $Y_1=1,Y_2=0$ and then $Y_1=\xi,Y_2=0$ on the first kernel. Their joint kernel is exactly
$$
                       Y_1=-S Y_2+\xi^2 Z .
$$
Here $Y_2,Z$ are freely integral as in the actual principal-kernel read, with $\xi=3-\langle3\rangle$. Using $\theta_1\xi=-24$, the first upper value on that kernel is
$$
              (s-\sigma(s))\theta_1(Y_2)+576\theta_1(Z).
$$
The coefficient $s-\sigma(s)$ is a unit, since its reduction is $s-s^3\ne0$. All values are integral and $Y_2=1,Z=0$ realizes a unit. The selected three pivot minima are therefore exactly **$(0,0,0)$** for every boundary mark in this case. This is an evaluation on the actual joint lower kernel, not on three unrelated input choices. It says nothing about jointly imposing the other frequencies of the source proof.

For an explicit finite comparison restrict the input to the declared unramified-coefficient expressions $Y_i=\sum_j a_{ij}\xi^j$ with $a_{ij}\in W(k)$ and finite degree. The two lower reads are $a_{10}+sa_{20}$ and $a_{11}+sa_{21}$; the upper read is $\sum_j(-24)^j(\sigma(a_{1j})+s\sigma(a_{2j}))$. Modulo 3 the literal width-two coefficient model $k[\eta]/\eta^2$ retains the full selected read on this class: after untwisting the Frobenius on the upper value, the determinant of its two value rows is $\sigma^{-1}s-s$, a unit. The unmeasured conormal direction remains free. In the nonsquare case the native $O/3\simeq\mathbb F_{81}[\epsilon]/\epsilon^2$ contains the required coefficient field, with the physical nilpotent **different** from the formal conormal $\eta$; the square case requires the stated extension. Coefficientwise Frobenius here is justified on the designated unramified coefficients, not a same-ring absolute lift on the ramified native order.

For this **declared polynomial input class**, at precision $3^h$ exactly the first $\max(2,h)$ degrees of $\xi$ suffice, and are necessary if one only keeps the initial coefficient slots. Terms of higher degree do not affect either lower row and vanish in the upper evaluation modulo $3^h$. For $h>2$, omission of degree $h-1$ loses a true upper value: $Y_1=\xi^{h-1},Y_2=0$ lies on the joint lower kernel but upper evaluation has valuation $h-1$. The first two slots are required by the two lower reads. Thus width two works modulo nine but not modulo 27 on this class, and not as an identification with arbitrary $A_{\inf}$ inputs.

## A compressed finite order and the actual common-slope obstruction

The uncompressed width claim above does not exclude using the older [finite monic receiver](beal-native-monic-witt-core.md). Its declared $M=1,n=1$ core over the unramified coefficients is
$$
 W(k)[Z]/((Z^3-3)^2(Z-3)),\qquad \xi=3-Z^3,
$$
where $Z=\varphi^{-1}\langle3\rangle$. The suborder generated by $\xi$ satisfies $\xi^2(\xi+24)=0$ because $\xi+24=27-Z^3$ is divisible by $3-Z$. This is the exact relation: $1,\xi,\xi^2$ are independent since their polynomial degrees are at most six and the monic defining polynomial has degree seven. Thus the compressed record has three slots over $W(k)$, with lower coefficients $(a,b)$ and upper read $\sigma(a-24b+576c)$. The third first contributes at precision 27. This is compatible with requiring more literal polynomial coefficients if one truncates without using the relation. In fact it is the full common integral receiver on the stated coefficient slice: lower $(a,b)\in W(k)^2$ and upper $v\in W(k)$ are compatible exactly when $v-\sigma(a-24b)\in576W(k)$. Subtract the known lower representative and use divisibility by $\xi^2$ in $A_{\inf}$; $576O_{\mathbb C_3}\cap W(k)=576W(k)$, and the third coefficient gives the converse.

There is an actual common-slope obstruction, not just a missing residue field. To reproduce the source lower slope with conormal value prescribed by $S$ and the source upper slope $s$ on one integral coefficient, any candidate must agree with $S$ modulo $\xi^2$. Its upper value lies in $\sigma(s)+576O_{\mathbb C_3}$, which cannot contain $s$ because the difference is a unit. The same test for multiplication of both desired slopes by $3^h$ first succeeds at $h=2$: at $h=2$ add $\xi^2 Z_0$ to $9S$ with $\theta_1 Z_0=(s-\sigma(s))/64$, available already in the unramified coefficients; at $h<2$ the discrepancy is too shallow. This computes the exact integral common-read cost on these source markings, with their actual conormal normalization. It is not a failure of the original source's construction, which used separate slope representatives at the two widths.

In the nonsquare case even the upper unit alone need not label the three branches. On the fixed $r$ cloud the involution $s\mapsto-1-\sigma(s)$ combines sign inversion with the quadratic unramified conjugation. Here $\sigma^2s=s$. It fixes one branch and interchanges the other two (it inverts the actual order-three deck action $s\mapsto-1-1/s$). The quantity $s-\sigma(s)$ is exactly invariant under the involution, so the two interchanged marks have the same upper coefficient, at all depths, even though their actual $s$ values are distinct. The third upper value differs already modulo three by evaluating the three $\mathbb F_9$ branches. For contrast, in the square case the upper coefficients are distinct even modulo three: on one coset $x+\mathbb F_3$ their values are $-c/(x(x+c))$. Equality for two distinct labels $x,y$ would give $x+y+c=0$, contradicting $x\notin\mathbb F_3$. In the nonsquare case $x=c+j$, $j\in\mathbb F_3$, gives $s-\sigma(s)=2c/(1+j^2)$ in the residue field, with exactly two values. Thus a true retained slope or branch label remains necessary for keeping all three marks in that case.

[Exact controls](../../computations/check_beal_triadic_weight_zero_boundary.py).
