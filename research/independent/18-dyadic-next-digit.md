# IR17 — The next dyadic evaluation from projected references

BN-05, F0.5c-A, on the AT-1 fiber $E_{96/215}$ at weight four and coefficient prime two. Use the actual marked integral rows $\eta,H',Z'$ of CB76, and write $w=H'-\eta$. Let $Y$ be an integral lift with pointwise reduction $y_8^*$, as in IR15 and IR16. We use $\alpha_0,\alpha_\Sigma,\delta_1$ for the **new** binary characters obtained by subtracting the IR16 projected references at modulus $64$ and dividing by $32$. They are distinct from the characters used at modulus $32$. In additive Hilbert-symbol notation the local calculation gives

$$
\frac{w(Y)}{32}\equiv
(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2\pmod2.
\tag{IR17.1}
$$

This holds in both marked dyadic orientations. The calculation extracts the dyadic functional of the three global characters. Their values require the global conditions at the other places. [CB76](../grh-comparison/55-actual-marked-evaluation-at-two.md) · [IR15](16-strict-119.md) · [IR16](17-projected-lift.md)

## The local frame and the three projected characters

Write $q_{\rm Tate}=t^2$. The actual half-nome satisfies $t\equiv1002\pmod{1024}$ and $t/2\equiv5^{85}\pmod{512}$. These congruences follow from the finite inversion $215t(\sum_{j\ge0}t^{j(j+1)})^4=6(1+2\sum_{j\ge1}t^{j^2})^4$ at valuation one. The marked sign is $t\equiv2\pmod4$. The residues give $t\equiv10\pmod{32}$ and squareclass $10$. In particular $E$ has the actual Tate shear $2(c_2+85c_5)$ at the needed precision. In the toric-first basis the action has upper triangular matrix with diagonal $(\chi,1)$ and that shear. Conjugation by the swap followed by $\operatorname{diag}(1,s)$, $s=1,3$, gives the two marked lower triangular matrices, normalized by a scalar sign to have $d_g\equiv1\pmod4$. Thus $a_g=\pm1$, and $j=(d_g-1)/4+\chi_2=0$ locally. The actual marked Kummer phase $m=\kappa_{16}(\mu)$ reduces to zero modulo eight locally, and $B=\chi_\mu=0$. [IR15 small-place check](../../computations/CP-IR15/strict_small.py) · [A210 dyadic frames](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md#3-cover-the-actual-local-frames-including-the-marked-sign-at-5)

The reduction (IR16.3) shows that $V=Y|_{G_2}/4$ is an integral cocycle with residual $e_3\chi_{30}=e_3\chi_{-2}$. The fixed lower assignment of IR15 makes $P_0Y,P_4Y,P_\Sigma Y$ divisible by $32$ pointwise locally: the reference squareclasses $(1,1,2)$ are canceled by the local classes of $(1,25585,2)$. In the top-first Tate basis $x,y$, put $V_j=V(x^{4-j}y^j)$ and $V_\Sigma=V((x+y)^4)$. Then $V_0,V_4,V_\Sigma$ are multiples of eight, $V_1,V_2$ are even, and $V_3=\chi_{-2}\bmod2$. In the scale-one orientation put

$$
A_0=V_0/8,\qquad A_\Sigma=V_\Sigma/8,\qquad D_1=V_1/2\qquad\pmod2.
$$

For a pure or odd row, division of the projected difference $P_iY-P_i^*$ by $32$ gives exactly

$$
A_0=j+\alpha_0,\qquad
A_\Sigma=P_\Sigma^*/32+\alpha_\Sigma,\qquad
D_1=-J/2+\delta_1\pmod2,
\tag{IR17.2}
$$

using $Y_0^*=32j$ and $P_1^*=4Y_1^*=-16J$. The frame matrix $B_s=\mathrm{swap}\,\operatorname{diag}(1,s)$ sends the marked vectors $x,y$ to the Tate top and $s$ times the Tate bottom, respectively. Thus the native top and bottom in marked coordinates are $x,s^{-1}y$. The pure-top and divided odd terms give the same quotients modulo two in both scales. For the sum projection, replacing $(x+y)^4$ by $(x+s^{-1}y)^4$ adds $8V_3$ modulo $16$ when $s=3$. The scale-three value of $A_\Sigma$ therefore differs from the marked projection in (IR17.2) by $\chi_{-2}$, which evaluates trivially on $-5$.

The functions $A_0,D_1$ are characters. In the lower triangular frame the inverse action on $x$ is $a_g^{-1}(x-c_gd_g^{-1}y)$ and that on $y$ is $d_g^{-1}y$. In the pure top the coefficient of $V_1$ in the defect is a multiple of eight, hence its product with $V_1$ vanishes modulo $16$. The coefficient of $V_2$ is a multiple of eight as well, and those of $V_3,V_4$ are multiples of $16$. For the odd projection $x^3y$, the diagonal defect and the $V_2$ coefficient are even, and the coefficients of $V_3,V_4$ are divisible by four. This gives additivity after dividing by two on $V_1$. For the sum projection, set $\Lambda_g=(a_g-c_g)/d_g$. Modulo $16$ the only surviving term of the defect is $4(\Lambda_g^3-1)V_3$, because $V_1,V_2$ are even and $V_4$ is a multiple of eight. Since $(\Lambda_g-1)/2=\chi_{-t}(g)\bmod2$, we obtain

$$
\Delta A_\Sigma(g,h)=\chi_{-10}(g)\chi_{-2}(h),\qquad
\Delta f(g,h)=f(gh)-f(g)-f(h).
\tag{IR17.3}
$$

Indeed after the swap $\Lambda_g=(1-2(c_2+85c_5)/s)/\chi(g)$, giving $(\Lambda_g-1)/2=\chi_{-1}(g)+\chi_t(g)$ modulo two. Multiplying the marked elliptic matrix by its normalizing sign has no effect on the ratio.

## The reference row of $\eta$ and the $Z'$ coefficient in $H'$

We perform the cups on $V$ modulo $16$ and divide the results by eight. This gives the pairings on $Y$ divided by $32$. We place the dual cocycle first in the cup, so the primal vector in the second factor is translated by the first group element. At the final binary precision changing the common cup sign leaves the result unchanged.

The AP42a reference row of $\eta$ has coefficient $\binom5{j+1}2^j c_t^{j+1}/5$ in monomial degree $j$, with the Tate twist understood. The coefficient list modulo $16$, before the indicated powers of $c_t$, is $(1,4,8,8,0)$. A141 gives the remaining cyclotomic coefficient even on the pure toric line and the coefficients of the normalized ordinary moments divisible by four. All pure fourth powers contract with $V$ to multiples of eight, since modulo eight their vectors depend only on their residual form $x$, $y$ or $x+y$. These remaining terms do not contribute modulo $16$. The pure toric cyclotomic term is killed by the same divisibility. This uses the actual moment decomposition of AP42a and the restricted A141 normalization. [A140–141 reference and coefficients](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/F0-5c-A27-gauge-traces-mixed-powering.md#a140-exact-cb49-mixed-triple-orders-on-the-high-power-odd-tate-family) · [CB24](../grh-comparison/15-cyclotomic-boundary-integral-lattices.md#cb24-dyadic-cyclotomic-boundary-primitivity-and-an-actual-depth-independent-local-comparison)

For the pure top $x^4$, the terms moved by the cup have factors $4c_g$, $6c_g^2$, $4c_g^3$ and $c_g^4$. After contraction with the corresponding entries of $V$ they vanish modulo $16$. For $4x^3y$ the mixed term in $V_2$ is a multiple of $4c_g V_2$ and the one in $V_3$ of $12c_g^2 V_3$, so both vanish at this precision. The residual group action is trivial on the terms already multiplied by eight. The $8x^2y^2$ term then vanishes since $V_2$ is even, but $8xy^3$ contributes $(\chi_{-2},10)_2=1$. The odd Tate twists multiply the remaining multiples of eight by odd units. Consequently

$$
\eta(V)/8\equiv(A_0,10)_2+(D_1,10)_2+1\pmod2.
\tag{IR17.4}
$$

To audit the normalization of the other row, A113 uses the integral maps $\bar\Psi_l=2^{-4}\Psi_l$ and the signed sums $A_+^*,A_-^*$. At the selected cusp the raw signed difference occurs with the factor $-u_4/2$ in A113, and A136 allows either overall choice of sign. In A136 write $H=X-r_{\rm AP}Z$, $X=\pm(u_4/2)(A_+^*-A_-^*)$, $H'=\pm 2H/u_4$, and $Z'=Z/Q_4$. The coefficient of $Z'$ in $H'$ is therefore $\mp 2r_{\rm AP}Q_4/u_4$, with valuation $5+1-3=3$ on this fiber. The relations are initially in the rational integral image. Torsion differences between integral representatives cup to zero against $V$, since the integral local invariant takes values in $\mathbb Z_2$. [A113 signed maps and order convention](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/F0-5c-A22-all-prime-full-theta-transfer.md#a113-exact-normalized-dyadic-finite-moment-rows) · [A136 normalization and scope](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/F0-5c-A26-marked-full-log-transfer-dyadic-joint.md#a136-exact-dyadic-joint-exterior-orders-beyond-depth-two)

The pure toric part of $Z'$ reduces to $\chi_2 y^4$. By CB24 and A136 its positive correction is an even integral combination of the normalized moments. In particular the $X/2$ contribution in $Z/Q_4$ has coefficient of valuation $v_2((u_4/2)/(2Q_4))=1$. Every one of these moments contracts to a multiple of eight, so those corrections vanish modulo $16$, including the terms with even index and negative sign. It follows that $Z'(V)/8=(V_4/8,2)_2\bmod2$. The coefficient of valuation three multiplying $Z'$ in $H'$ therefore makes no contribution modulo $16$. Thus $H'(V)/8$ can be read from $A_+^*-A_-^*$, with the overall sign immaterial after reduction to a bit. [CB76 mod-eight coefficient audit](../grh-comparison/55-actual-marked-evaluation-at-two.md#exact-image-modulo-eight-from-the-global-modulus-sixteen-group)

## The signed-root transfers at precision sixteen

For an odd $l$ and either sign $\epsilon$, work at root order $n_0=16$. The A113 map sends the root coefficient to $(l x+(s_\epsilon+2j)y)^4$, with $s_+=0$ and $s_-=1$. The moment is the transfer of the Kummer class of $1-\xi_l$ from the field of a chosen root $\xi_l^{n_0}=\epsilon t^l$, with this coefficient. At odd $l$ the valuation $l/n_0$ has denominator $n_0$, so the root field has degree $n_0$ and the norm is the product over all the roots of the defining polynomial. The calculation below is a scalar contraction of this actual transfer. It does not lift the pure-line mod-eight description of CB95 to a vector identity modulo sixteen. [A113](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/F0-5c-A22-all-prime-full-theta-transfer.md#a113-exact-normalized-dyadic-finite-moment-rows) · [CB95 precision and affine-quotient obstruction](../grh-comparison/82-marked-digit-and-truncated-prime-tail.md)

For the positive root at label $j=0$ the vector is $(lx)^4$, whose contraction after translation gives $A_0$ after division by eight. This is a character over $\mathbb Q_2$. The projection formula gives $(A_0,1-t^l)_2$. For $l\ge3$ odd, $1-t^l$ is square, so the positive contribution is $(A_0,-1)_2$ from $l=1$.

For the negative root at label zero, the vector is $(lx+y)^4$. Its scalar contraction divided by eight is

$$
A_\Sigma+\frac{l-1}{2}\chi_{-2}\pmod2.
\tag{IR17.5}
$$

This follows by comparing the odd coefficient $4l$ on $xy^3$ with the coefficient four in $(x+y)^4$. The changes in the other coefficients vanish against $V$ modulo $16$. The formula is unchanged by the primal translation over $L_2=\mathbb Q_2(\sqrt{-t})$. Removing the common scalar sign, the translated odd coefficient is $4l(lc_g+d_g)^3$. Its change, divided by eight, has parity $(c_g+d_g-1)/2=(\Lambda_g-1)/2\bmod2$, which is zero on $G_{L_2}$. The Tate twist is odd and does not change the contracted multiple of eight modulo $16$. The character $A_\Sigma|_{G_{L_2}}$ is additive by (IR17.3).

The compatible negative root of A113 is $\zeta_{2n_0}x_l$ with $x_l=x_1^l$ and $x_1^{n_0}=t$. Put $u_t=i\sqrt t$ with the chosen compatible roots. Then $\xi_l^{n_0/2}=(-1)^{(l-1)/2}u_t^l$, since the chosen sign root contributes a single $i$. The root field contains $L_2$ and has degree $n_0/2$ over it. Hence the intermediate norm of $1-\xi_l$ is $1-(-1)^{(l-1)/2}u_t^l$. For $l\ge5$ this unit is square in $L_2$: with $v_{L_2}(u_t)=1$ and $v_{L_2}(2)=2$, units of depth greater than four are squares by Hensel’s lemma. For $l=3$, the sign in the native norm gives $1+u_t^3$ and its ratio to $1-u_t^3$ is in $1+u_t^5\mathcal O_{L_2}$, since $v_{L_2}(2u_t^3)=5$. Also the extra $\chi_{-2}$ in (IR17.5) pairs with the rational norm $1+t^3$, which is square in $\mathbb Q_2$. Thus the complete negative contribution is

$$
(A_\Sigma|_{G_{L_2}}, P)_{L_2},\qquad P=(1-u_t)(1-u_t^3).
\tag{IR17.6}
$$

The tail vanishes at this binary scalar stage, so the convergent ordinary moments of A113 do not require a separate high-precision pure-line lift.

### The correction to the negative transfer

Choose $u^2=-10$ with $u_t\equiv u\pmod{u^5}$, possible because $t/10\in1+16\mathbb Z_2$ has a square root in $1+8\mathbb Z_2$. Thus $L_2=\mathbb Q_2(u)$. Set $b_*=2+u$, of norm $14$, and use $n$ for the target-indexed square-root sign of this norm pair, with the product of the two roots equal to $\sqrt{14}$. On $G_{L_2}$ it is $\chi_{b_*}$. Its defect is $\Delta n=\chi_{-10}\chi_{14}=\chi_{-10}\chi_{-2}$, since $14/(-2)=-7$ is square. Hence $A_\Sigma+n$ is a character on $G_2$.

Now $P\equiv101+9u\pmod{u^5}$ and $(1+u)^2-b_*=-11+u$. The difference $112+8u$ is divisible by $u^5$, and both quantities are units. Their ratio is square by the same Hensel bound. Since $(1+u)^2-b_*$ is a norm from $L_2(\sqrt{b_*})$, it follows that $(n|_{G_{L_2}},P)_{L_2}=0$. The norm of $P$ to $\mathbb Q_2$ is $(1+t)(1+t^3)$ of squareclass $-5$. Applying the projection formula to (IR17.6) yields the full signed evaluation

$$
H'(V)/8\equiv(A_0,-1)_2+(A_\Sigma+n,-5)_2\pmod2.
\tag{IR17.7}
$$

Changing $u_t$ to its conjugate interchanges the quadratic factors in this calculation. The restriction of $A_\Sigma$ changes by $\chi_{-2}$ under this conjugation, from (IR17.3), and its extra symbol pairs with the norm class $-5$. This bit is zero. Thus both the specified square-root convention and the other convention give the same reading.

## The projected reference on the dyadic Artin words

Locally $j=B=0$ and $m\equiv0\pmod8$. The equality of the projected reference with the prescribed reduction modulo $32$ gives $P_\Sigma^*\equiv0\pmod{32}$ at two, so (IR16.12) also gives $S_8\equiv0\pmod4$. Put $F=(3m^2-m)/2$. The identities (IR16.5), (IR16.10), and (IR16.12) give the reference values

$$
P_1^*/32=-J/2,qquad P_\Sigma^*/32=F/4+S_8/4+J/2+h_{-714,30}\pmod2.
\tag{IR17.8}
$$

Here $P_1=4e_1^t$. These divisions use the specified references before reducing their bits. We next compute the two reference evaluations needed in (IR17.2).

Write $\zeta=\zeta_8$, $\xi=\Lambda_8^{-1}$ and $\mathscr E=\mathbb Q_2(\zeta,\xi)$, where $\xi^8=\lambda$. This field has degree $32$: $\lambda$ has squareclass $10$, absent from the three quadratic subfields of $\mathbb Q_2(\zeta)$, and a nonsquare has order eight modulo eighth powers over that base by Kummer theory. Write $M=M_8$, $R=M_-^2$, $h=R^2$, $r_*=\xi^4$, and $x_*=\xi^2$. Thus $M^8=\mu$, $R^4=1-r_*$, and $h'=M^4/h$. For the eight auxiliary roots $u_k^8=1-\zeta^k\xi$ with $\prod_k u_k=M$, put $U=\prod_{k=0}^7 u_k^k$. Pairing the indices $k$ and $k+4$ gives

$$
U^2=W D_*,\qquad D_*=\prod_{k=0}^3(1+\zeta^k\xi),\qquad
W^2=h'(1+x_*)(1+i x_*),\qquad i=\zeta^2.
$$

Indeed, for $w_k=(u_ku_{k+4})^2$ the paired product is $W=w_1w_2^2w_3^3$. Coherent roots have $(w_1w_3)^2=h'$. Multiplying $u_1,u_0$ by reciprocal eighth roots of unity changes this square by a sign and fixes the product $M$. Once it is fixed, reciprocal fourth-root changes make all four choices of $U$ satisfying $U^4 h=D_*^2M^4(1+x_*)(1+i x_*)$ available. This is the local form of the IR16 phase condition.

The checker verifies approximations for $M,R,U$ by these three equations coefficientwise to $2$-adic valuation at least $16$ in the power basis of integral elements $\zeta^a\xi^b$. This coefficientwise bound implies the same bound in the field. The power equation residuals make all three approximations units. Hensel’s lemma at the first two equations, with derivative valuations three and two, produces roots within $2^{13}$ and $2^{14}$. Substituting these into the last equation changes its residual by terms of valuation at least $15$, so Hensel at the fourth-power equation likewise gives an exact $U$ within $2^{13}$. These error bounds determine the signs below, since the two candidate signs on a unit differ by valuation one.

For a marked local generator $g$, let $c_g^*=\chi(g)\bmod8$ be odd and let $l_g=-\kappa_8(\lambda^{-1})(g)\bmod8$. If $g(u_j)=\zeta^{t_j(g)}u_{c_g^*j+l_g}$, reindexing the weighted product uses the inverse of $c_g^*$ modulo eight, which is $c_g^*$ itself. With $d_j=\lfloor c_g^*(j-l_g)/8\rfloor$, the exact root of unity read by the checker is

$$
\frac{g(U)M^{c_g^*l_g}}{U^{c_g^*}}
\prod_{j=0}^7(1-\zeta^j\xi)^{d_j}
=\zeta^{\sum_j j t_j(g)}.
\tag{IR17.9}
$$

In fact the permuted root exponent at index $j$ is $c_g^*(j-l_g)-8d_j$. The unreduced exponents give $U^{c_g^*}M^{-c_g^*l_g}$, and their removed multiples of eight give the inverse unit factors in the permuted product. Formula (IR17.9) moves those inverse factors to the numerator, retaining factors in the denominator when $d_j<0$. Since $\kappa_8(\mu)=0$ and $S_8=0\bmod4$ locally, the sign is $S_8/4$. The sign for $J/2$ is that of $g(R)/R$ if $\chi_\lambda(g)=0$, and of $R g(R)/M^2$ if $\chi_\lambda(g)=1$, by the target-indexed conjugates. The selected root $M$ is $53\bmod128$ and thus has squareclass $5$. Since $m\equiv0\bmod8$, $F/4=\chi_M\pmod2$.

In the A146 generator order $(-1,0,0),(5,1,0),(1,2,0),(1,0,1)$ of $(\chi,c_2,c_5)$, the two scales give the following tables. [A146](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/934a173aaa329cc77f01643fbdf5803fa9032158/checkpoints/F0-5c-A28-trace-pairing-even-dyadic-weighted-mass.md) · [IR17 checker](../../computations/CP-IR17/check_dyadic.py)

| Scale | $\kappa_8(\lambda^{-1})$ | $S_8/4$ | $J/2$ | $F/4$ |
| --- | --- | --- | --- | --- |
| $1$ | $(2,1,2,5)$ | $(1,0,0,1)$ | $(1,0,0,0)$ | $(0,0,0,1)$ |
| $3$ | $(2,3,6,7)$ | $(1,0,0,1)$ | $(1,0,0,0)$ | $(0,0,0,1)$ |

The Artin word for $-5$ has binary exponents $(1,1,0,0)$, and that for $10$ has $(0,1,0,1)$, by the Hilbert symbols against $-1,2,5$. Thus $(F/4+S_8/4+J/2,-5)_2=0$ and $(J/2,10)_2=0$. The field phases used for these tests suffice for the marked reference readings. Indeed a sign change of $M$ adds $\chi_{-1}$ to $F/4$ and $\chi_\lambda$ to $S_8/4$ through the factor $M^{c_g^*l_g}$. Changing $h$ to $-h$ by replacing $R$ by $iR$ adds $\chi_{-1}+\chi_\lambda$ to $J/2$ and changes the allowed $U$ by an eighth root of unity, which cancels in $g(U)/U^{c_g^*}$. Other sign choices for $R$ have no effect. In either test, the possible total change is $\chi_{-10}$, which is zero on both Artin words in question. This accounts for the remaining local phases of the fixed global root conventions.

It remains to read $h_{-714,30}+n$ on the $-5$ word. Their two norm quotients give the same local defects, since $-714$ has squareclass $-10$ and $30$ has squareclass $-2$. Their sum is a character. The $-5$ word restricts trivially to $L_2$, so the sign is the Kummer evaluation of the product of the two conjugate-pair entries in $L_2$. Choose $c_0^2=357/5$, $c_0\equiv113\pmod{256}$, so that one entry is $6+c_0u$. Write

$$
D_*'=(6+c_0u)(2+u),\qquad T_0^2=2625,\qquad T_0\equiv33\pmod{256}.
$$

These root residues lift by Hensel’s lemma from the congruences modulo $512$. The norm of $D_*'$ is $750\cdot14=4T_0^2$, and the trace is $2(12-10c_0)$. Consequently

$$
D_*'=2(12-10c_0+2T_0)\left(\frac{D_*'}{D_*'+2T_0}\right)^2.
$$

The scalar $2(12-10c_0+2T_0)$ is $968\bmod1024$, so it has rational squareclass $2$. This gives $(h_{-714,30}+n,-5)_2=(2,-5)_2=1$. Changing the selected target in either norm pair adds its norm character, and both $\chi_{30}$ and $\chi_{14}$ vanish on this word. Thus (IR17.8) gives the reference value $1$ for $(P_\Sigma^*/32+n,-5)_2$ in both orientations.

## The dyadic digit

Subtract (IR17.4) from (IR17.7). The pure-top terms combine by the Hilbert-symbol product rule as $(A_0,-10)_2$. Substituting the projected differences gives

$$
\frac{w(Y)}{32}\equiv \ell+(j,-10)_2+(P_\Sigma^*/32+n,-5)_2+(-J/2,10)_2+1\pmod2,
\qquad
\ell=(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2.
$$

Here $j=0$. The negative moment reference and the $8c_t^4xy^3$ term of $\eta$ each contribute $1$, so they cancel in the binary difference. The odd reference contribution $(-J/2,10)_2$ is zero by the $10$ word calculation. This proves (IR17.1).

By IR15, $\eta(Y)\in32\mathbb Z_2$. Subtracting $(\eta(Y)/4)y_1$ with $\eta(y_1)=4$ gives the primitive $\eta$-kernel generator up to a unit. The multiplier is in $8\mathbb Z_2$ and $w(y_1)\in8\mathbb Z_2$, so this does not change $w(Y)$ modulo $64$. Thus the binary $b/4$ reading for this lift is the functional (IR17.1) once the global odd-place systems are evaluated. [IR15 next-digit normalization](16-strict-119.md#5-prescribed-next-digit-tests)

**Reproducibility.** Run `python3 -B computations/CP-IR17/check_dyadic.py` from the repository root. The standard-library checker verifies the exact root equations to the stated coefficientwise precision, the two sign tables with the inverse factors in (IR17.9), the norm and Hilbert-symbol calculations, and $11{,}520$ moment-coefficient checks. [Verifier](../../computations/CP-IR17/check_dyadic.py)
