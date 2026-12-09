# The exact absolute kernel and an all-prime directional inverse

Let $r\ge1$, $T=\operatorname{Sym}^r H_q(1)$ over $\mathbb Q_p$, $q=p^D w$, $w\in\mathbb Z_p^\times$, and use the original intrinsic Hodge coordinates $b_j^H$ and zero-valuation cohomology lattice $L_{q,0}$ of CB69. Define
$$
 b_s=\lfloor s/(p-1)\rfloor,\qquad K_p(s)=b_s+v_p(b_s!).
$$
For $h\ge1$, $0\le j<r$ put
$$
 F_h(j)=\min\left(\left\lfloor r/p^h\right\rfloor,
                    \left\lfloor j/(p^h-1)\right\rfloor\right),\qquad F_h(r)=0 .
$$
For $D\ne0$ write $b=v_p(D)$. Then
$$
 \bigoplus_{j=0}^r p^{K_p(r+1)+E_j}\mathbb Z_p b_j^H\ \subseteq L_{q,0},
 \qquad
 E_j=\begin{cases}
 r+1+F_1(j),& b=0,\\
 \min\{r+1+F_{b+1}(j),\,j+1+F_b(j)\},& b\ge1.
 \end{cases}
$$
For $D=0$, take $E_j=j+1$. In particular the uniform cube at every $D$ has exponent $r+1+\lfloor r/p\rfloor+K_p(r+1)$. For $p^b\mid D$, $b\ge1$, the extra Taylor loss over the diagonal is at most $\lfloor r/p^b\rfloor$. It vanishes when $p^b>r$, with arbitrary unit part. The kernel allowance $K_p(r+1)$ remains. These are sufficient absolute inverse bounds. Exact exceptional-prime cohomology lattices need further information.

## Kernel normalization

For $A=A_{\rm cris}$ and $\tau=\log[\epsilon]$ one has the exact equality
$$
 \mathbb Q_p\cap\tau^{-s} A =p^{-K_p(s)}\mathbb Z_p .
$$
Indeed, the normalized generator for $s=(p-1)b_s+c$, $0\le c<p-1$, is
$\tau^{\{s\}}=\tau^c\gamma_{b_s}(\tau^{p-1}/p)=\tau^s/(p^{b_s}b_s!)$.
For rational $z$ with $z\tau^s\in A$, this product belongs to $\mathrm{Fil}^s A$ because $\tau^s\in\mathrm{Fil}^s A$ and $A/\mathrm{Fil}^s A$ is $p$-torsion-free. It satisfies $\varphi(z\tau^s)=p^s z\tau^s$. The exact absolute sequence identifies this kernel with $\mathbb Z_p\tau^{\{s\}}$, which proves both containments. See Fontaine–Ouyang, *Theory of p-adic Galois representations*, formula (6.2.3) on printed p.126, the proof of Proposition 6.23 on p.127 and Proposition 6.24 on p.128. Colmez–Nizioł explicitly give the same coefficient normalization and the $p^s$-surjectivity used below. [Fontaine–Ouyang](https://www.math.u-psud.fr/~fontaine/galoisrep.pdf#page=132) · [Colmez–Nizioł, §2.4.3](https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf#page=22)

This corrects the kernel step in A101 and in A114's reference to that step. When $s\ge p(p-1)$, the floor $b_s$ alone fails even as an upper bound on this intersection: $\tau^s/(p^{b_s}b_s!)$ is an explicit witness. The same issue affects the corresponding GT24 argument wherever it invokes that normalization. Replacing the floor by $K_p(r+1)$ in proofs based solely on this kernel gives a valid bound. This observation leaves open whether the smaller cohomological exponents could follow from extra cancellation of the actual cocycles. CB69's more conservative $b_s+v_p(s!)$ remains valid, and agrees with $K_2(s)$ when $p=2$.

## Frobenius and divided powers

Use CB69's $X=[p^\flat]-p$, $Y=[w^\flat]/w-1$, with $X,Y\in\ker\theta$ and $\varphi X,\varphi Y\in pA$. In the truncated row $i$ from source $j$, each product of $i-j$ individual logarithms has $m$ valuation-logarithms of degrees $s_1,\ldots,s_m\ge1$ and $l=i-j-m$ unit-logarithms of degrees $t_1,\ldots,t_l\ge1$. With $U=\sum s_\alpha$, $W=\sum t_\beta$ we have $U+W\le i$, $W\ge l$, $U\le j+m$. Its scalar factors apart from integers and signs are
$$
 u_j D^m p^{-U}\prod_\alpha (X^{s_\alpha}/s_\alpha)
                  \prod_\beta (Y^{t_\beta}/t_\beta).
$$
Each divided monomial $X^s/s=(s-1)!\gamma_s(X)$ and its $Y$ counterpart is integral. Thus the product lies in $A$ as soon as $v_p(u_j)+bm\ge U$. This holds for the cube exponents since $U\le r$, and for the diagonal exponents when $b\ge1$ since $U\le j+m$. At $D=0$ only $m=0$ occurs.

After Frobenius the product has $p$-divisibility at least
$$
 v_p(u_j)+bm+W-\sum_\alpha v_p(s_\alpha)-\sum_\beta v_p(t_\beta).
$$
In particular $W-\sum_\beta v_p(t_\beta)\ge l$ since $t-v_p(t)\ge1$. For any $h\ge1$ and $s\ge1$ one has
$$
 [v_p(s)-h+1]_+\le s/p^h,\qquad
 [v_p(s)-h+1]_+\le(s-1)/(p^h-1).
$$
For $s$ of valuation $h+e$, compare with $p^{h+e}$ and use $p^e\ge e+1$. Summing these over the valuation-logarithms costs at most $F_h(j)$ when $j<r$, since $U\le r$ and $U-m\le j$. At $j=r$, only the constant contribution occurs. For the cube take $h=b+1$: the Frobenius lower bound is at least $v_p(u_j)-F_{b+1}(j)\ge r+1$. For $b\ge1$ take $h=b$ instead: the lower bound is at least $v_p(u_j)+m+l-F_b(j)\ge i+1$. For $D=0$ the lower bound $v_p(u_j)+l$ suffices. Each admissible choice therefore gives an integral row representative $h_i$ with $\varphi h_i\in p^{i+1}A$ and prescribed residue modulo $\mathrm{Fil}^{i+1}B_{\rm dR}$.

Apply the absolute $p^{i+1}$-surjectivity of $p^{i+1}-\varphi$ on $\mathrm{Fil}^{i+1}A$ to correct $h_i$ to an integral eigenvector. The CB69 Bloch–Kato construction assembles the eigenvectors divided by $\tau^{i+1}$ and gives a rational cocycle in the Galois-stable coefficient module $T\otimes\tau^{-(r+1)} A$. Clearing precisely the uniform rational intersection allowance $K_p(r+1)$ proves the assertion. This proof uses neither a relative specialization nor a determinant formula outside its small-weight range.

For example, at $p=3,r=26$, CB69's uniform exponent is $61$ while the bound here is $53$. If $27\mid D$, the new diagonal allowance is $18$ in every row, compared with $34$ in CB69. At $p=2,r=12$, $16\mid D$ likewise eliminates its Taylor cost of six powers of two, even though the kernel allowance at two is identical.

**Arithmetic verification.** The accompanying `check_absolute_period_kernel.py` expands the two logarithms over exact rational coefficients for every degree 1 through 18, at primes 2, 3, 5 and 7, with valuation exponent 0 through 4 and with the valuation logarithm absent. It checked the PD-integrality inequality and the Frobenius divisibility inequality on 984,936 individual row coefficients. This verifies the truncated polynomial arithmetic. The period-ring and cohomological implications are the arguments above.
