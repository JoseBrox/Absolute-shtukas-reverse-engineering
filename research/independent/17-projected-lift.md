# IR16 — A projected lift of the prescribed mod-eight class

BN-05, F0.5c-A, on the AT-1 fiber $E_{96/215}$ at weight four and coefficient prime two. Keep the actual marked basis and use $D(g)=\operatorname{Sym}^4(g^{-1})^t$ on the dual lattice $L$. Put $G=G_{\mathbb Q,S}$ with $S=\{2,3,5,7,17,43,\infty\}$, $\lambda=96/215$, and $\mu=119/215$. By IR15 the continuous A244 reference $y_8^*$ lifts integrally. We choose an integral representative $Y$ whose reduction is pointwise $y_8^*$, by adjusting an integral lift by a lifted coefficient coboundary. [IR1](01-marked-normalization.md) · [IR2](02-quadratic-transfer.md) · [IR15](16-strict-119.md)

**Theorem on the pinned arithmetic inputs.** The five marked projection defects of $Y$ modulo $64$ admit the explicit continuous scalar primitives below, with the prescribed reduction modulo $32$. Each projected difference from the actual integral lift is thus $32$ times a global binary character. The same primitives construct a genuine continuous $L/16$-valued cocycle above $y_8^*$. Its difference from the reduction of $Y$ is supported in two binary coordinate characters.

## 1. Coordinates and defect laws

Write $g=(a_g,b_g;c_g,d_g)$ and $\chi(g)=\det g$. In this note put

$$
A=\chi_\lambda=c_g/2\bmod2,\quad B=\chi_\mu=b_g/2\bmod2,\quad
C=\chi_{-1},\quad t=\chi_{30},\quad \vartheta=C+A+B=\chi_{-714}.
$$

Write $j=(d_g-1)/4+\chi_2\bmod2$ for the transfer sign in IR2a and $a_0=(a_g^2-1)/8\bmod2$. In expressions with mixed coefficients take the binary values in $\{0,1\}$. Use $\Delta f(g,h)=f(gh)-f(g)-f(h)$ for scalar functions. A matrix multiplication gives $\Delta j=A(g)B(h)$ modulo two. Expanding $(\det g)^2$ modulo $16$ gives $a_0=j+AB$ modulo two. In particular,

$$
\Delta(jB)=a_0(g)B(h)+B(g)j(h)+A(g)B(h),\qquad
\Delta(jB+j)=a_0(g)B(h)+B(g)j(h)\pmod2.
\tag{IR16.1}
$$

Use $m=\kappa_{16}(\mu)$ with a root whose square is IR2's $M_8$, $\ell=\kappa_8(\lambda^{-1})$ for $\Lambda_8$, and $J$ the target-indexed quartic exponent at $1-r$ using $M_-^2$, with $M_\pm$ from IR2. Then $m\bmod2=B$, $\ell\bmod2=A$, $J\bmod2=j$, and the target indices give

$$
\Delta J(g,h)=(\chi(g)-1)J(h)+\chi(g)A(g)(m(h)-2J(h))\pmod4.
\tag{IR16.2}
$$

In fact if $g$ interchanges the conjugates, the exponent on $h$ in the minus target becomes the plus exponent $m(h)-J(h)$. The IR2a transfer writes the specified reference in coordinate order $0,1,2,3,4$ as

$$
y_8^*=(0,4j,4j,m+4t,4B)\pmod8.
\tag{IR16.3}
$$

Use the row projections $P_0=e_0^t$, $P_4=e_4^t$, $P_\Sigma=(1,4,6,4,1)$, $P_1=4e_1^t$, and $P_3=4e_3^t$. Each row $P_i(D(g)-1)$ is divisible by eight, as in IR1, so $\Delta(P_iY)(g,h)$ modulo $64$ is the contraction of this row with (IR16.3) at $h$. For the unscaled odd rows $e_1^t,e_3^t$ the contraction is determined modulo $16$ since $D(g)\equiv1\bmod2$. The prescribed five projections modulo $32$ from IR15, in row order $(0,4,\Sigma,1,3)$, are

$$
(P_iY)_i=p+16(0,B,\chi_2,\chi_2,\chi_{15}),
\tag{IR16.4}
$$

where $p$ is A243's reference compiled in IR1. [IR1 projection verifier](../../computations/CP-IR01/check_a45.py)

## 2. Four coordinate projections

For a binary norm pair $N(\alpha)=v w^2$ in $\mathbb Q(\sqrt u)$, choose square roots of $\alpha$ and its conjugate whose product is $w\sqrt v$. The target-indexed sign at one of the conjugates, denoted $h_{u,v}$, satisfies $\Delta h_{u,v}=\chi_u(g)\chi_v(h)$ modulo two. Indeed the signs at the two targets sum to $\chi_v$, and switching the target adds this sum. Use $h_{15}=h_{25585,15}$ from $160+\sqrt{25585}$, since $160^2-25585=15$ and $\chi_{25585}=B$. Use $h_{30}=h_{-714,30}$ from $6+\sqrt{-714}$, since $6^2+714=30\cdot5^2$. Both norm pairs are units away from $S$, so the square roots define continuous signs on $G$. [A239 norm-pair arithmetic](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md)

Define reference coordinates at the following precisions:

$$
\begin{aligned}
Y_0^*&=32j &&\pmod{64},\\
Y_1^*&=-4J &&\pmod{16},\\
Y_3^*&=m+4\kappa_4(30)+8jB &&\pmod{16},\\
Y_4^*&=-4m^2+32(jB+j+\chi_2 B+h_{15}) &&\pmod{64}.
\end{aligned}
\tag{IR16.5}
$$

Here the quartic root for $30$ is any fixed one. The expansion of the unscaled first odd row gives

$$
e_1^t(D(g)-1)y_8^*(h)=4(\chi(g)-1)j(h)+8A(g)j(h)-4\chi(g)A(g)m(h)\pmod{16}.
$$

This is $\Delta(-4J)$ by (IR16.2). The third row gives

$$
\begin{aligned}
e_3^t(D(g)-1)y_8^*(h)={}&(\chi(g)-1)(m(h)+4t(h))\\
&+8\bigl(a_0(g)B(h)+B(g)j(h)+A(g)B(h)\bigr)\pmod{16}.
\end{aligned}
$$

This is $\Delta Y_3^*$ by the Kummer law and (IR16.1). For $P_0$, the terms $-4d_g^3c_g\cdot4j(h)$ and $6d_g^2c_g^2\cdot4j(h)$ cancel modulo $64$. The $-4d_gc_g^3m(h)$ term leaves $32A(g)B(h)$, which equals $\Delta Y_0^*$.

For $P_4$ expansion gives

$$
P_4(D(g)-1)y_8^*(h)=-4b_ga_g^3(m(h)+4t(h))+32B(g)j(h)\pmod{64}.
\tag{IR16.6}
$$

The marked eighth-root phase satisfies

$$
a_gb_g/2-\chi(g)m(g)\equiv4a_0(g)\pmod8.
\tag{IR16.7}
$$

This uses the marked root ratios at $2857$ from IR2. Modulo $64$, the Kummer law gives $\Delta(-4m^2)=-8\chi(g)m(g)m(h)-32\chi_2(g)B(h)$. Adding the differential of the $32$-multiple in (IR16.5) cancels the last term and leaves the additional terms $32(a_0(g)B(h)+B(g)j(h)+B(g)t(h))$, since $\chi_2+\chi_{15}=t$. With (IR16.7) and $a_g^3\equiv a_g\bmod8$, these give (IR16.6).

The scaled odd projections agree with (IR16.4) modulo $32$ by (IR16.3). The pure first and last coordinates agree as well. In these two slots the references and (IR16.4) have the same defect modulo $32$, and equality on the five marked generators follows from $Y_0^*\equiv0$ and $Y_4^*\equiv-4m^2\bmod32$. Both reduced pure formulas factor through the actual marked mod-$32$ group.

## 3. The projection at $(x+y)^4$

Set $R_0=(\chi-1)/2=\kappa_8(-1)\bmod8$, using $\zeta_{16}$ as the eighth root of $-1$, and $\ell_A=(\ell-A)/2\bmod2$. In this section write $\{u,v\}$ for the ordered scalar cup modulo eight with evaluation $\kappa_8(u)(g)\chi(g)\kappa_8(v)(h)$. Formulae involving $4$ times binary cups use the inclusion into $\mathbb Z/8$.

The sum row is obtained by expanding $(d_g-b_g,a_g-c_g)$ as the coordinates of the transformed linear form, with the factor $\chi(g)^{-4}$. It gives

$$
P_\Sigma(D(g)-1)y_8^*(h)=8\bigl(L(g)m(h)+4\vartheta(g)(j(h)+t(h))\bigr)\pmod{64},
\qquad
L(g)=\frac{(d_g-b_g)(a_g-c_g)^3-1}{2}\pmod8.
\tag{IR16.8}
$$

In the actual marked mod-$16$ image the root phases obey

$$
L=\chi(-3R_0-\ell-m)+4(a_0+\ell_A+C)\pmod8.
\tag{IR16.9}
$$

This identity and (IR16.7) are finite tests on the $2{,}048$ marked matrices, using both IR2 eighth-root ratios. The factors $\ell_A$ and $a_0$ are computed before reducing the halves. The five defect formulas themselves depend only on $g\bmod16$: in the three pure projections the coefficient of $y_3$ contains the binomial factor four, and the other nonzero coordinates of (IR16.3) contain a factor four. In the two scaled odd projections the row already contains that factor.

Let $S_8$ be IR2c's Steinberg primitive for $(\lambda,\mu)$ on $G$, with $\xi=\Lambda_8^{-1}$ and auxiliary roots $u_i^8=1-\zeta_8^i\xi$, $\prod_i u_i=M_8$. Each $1-\zeta_8^i\xi$ is integral away from $S$ and their product is the unit $\mu$, so the induced root computations are unramified outside $S$. Thus $\Delta S_8=-\{\lambda^{-1},\mu\}$. Its parity is

$$
S_8=j+B\pmod2.
\tag{IR16.10}
$$

To see this parity, the fourth powers of the products of the even-indexed and odd-indexed $u_i$ have squares $1-r$ and $1+r$, respectively. They are the corresponding IR2 roots $h,h'$ up to a common sign, because their product is $M_8^4$. The permutation of indices shifts parity by $A$, so the sum of odd-index transformation exponents is $B+j+AB$ modulo two. The product term in the Steinberg primitive contributes $AB$. This proves (IR16.10) for the normalized auxiliary roots.

Set $\Psi=(J+S_8-B)/2\bmod2$, defined by (IR16.10). The binary carry is $\Delta B=-2B(g)B(h)$ modulo four, so (IR16.2) and $\Delta S_8=-\chi\ell m(h)$ give

$$
\Delta\Psi=\ell_A(g)B(h)+(C(g)+A(g))j(h)+B(g)B(h)\pmod2.
\tag{IR16.11}
$$

After subtracting $4\Delta(\Psi+jB+j)$ from the right side of (IR16.8) divided by eight, (IR16.9) leaves

$$
\{-1,\mu\}-\{\lambda^{-1},\mu\}+3\{\mu,\mu\}+4\chi_{-714}(g)\chi_{30}(h)\pmod8.
$$

The quadratic term follows from $\chi_{(-1)\lambda\mu}=\chi_{-714}$. The term $-\{\lambda^{-1},\mu\}$ is $\Delta S_8$. Also

$$
\Delta\left(\frac{3m^2-m}{2}\right)=\{-1,\mu\}+3\{\mu,\mu\}\pmod8.
$$

Indeed the cross term is $3\chi m(g)m(h)$. The remaining term is $\bigl(3(\chi^2-1)m(h)^2-(\chi-1)m(h)\bigr)/2$, equal to $\chi R_0m(h)$ modulo eight since $m(h)^2\equiv m(h)\bmod2$ and $\chi^2-1$ is divisible by eight. The function uses $m$ modulo $16$ before division. We obtain the primitive

$$
P_\Sigma^*=8\left(\frac{3m^2-m}{2}+S_8+4(\Psi+jB+j+h_{30})\right)\pmod{64}.
\tag{IR16.12}
$$

## 4. The marked reduction of the Steinberg primitive

Formula (IR16.12) agrees with (IR16.4) modulo $32$ using the marked phases, without an unspecified character correction. To show this, the mod-four projection of $S_8$ can be read in the actual 16-division field. Use the points and isogeny chains of IR2a. In the following formulas put

$$
x=f_0(A_8)=\xi^2,\qquad y=f_1(B_8)=M_8^2,\qquad
h=i f_1(A_8),\qquad h'=y^2/h.
$$

Thus $x^2=r$, $h^2=1-r$ and $(h')^2=1+r$. For $i_0=0,1,2,3$, set $w_{i_0}=(u_{i_0}u_{i_0+4})^2$. Then $w_{i_0}^4=1-i^{i_0}x$ and $\prod w_{i_0}=y$. Choose the phase with $(w_1w_3)^2=h'$ by shifting $u_1,u_0$ by reciprocal eighth roots of unity. This preserves $\prod u_i$. The element $W=w_1w_2^2w_3^3$ then satisfies $W^2=h'(1+x)(1+ix)$. A further reciprocal shift by squares of eighth roots can choose its sign without altering these conditions.

For an elliptic point $Q$ write

$$
f_\lambda(Q)=\frac{(x(Q)-\lambda)^2-\lambda(\lambda-1)}{2y(Q)}.
$$

The doubling formula gives $f_\lambda(A_{16})^2=x(A_8)-\lambda$. At $A_8$ its value is $-xh$: the two squares agree by doubling and the sign is read at $2857$, where $x=2852$, $h=2443$ and $f_\lambda(A_8)=787$. In the marked halving formula for $x(A_8)$ the three roots at $A_4$ are $x,-ih,-xh$, up to simultaneous change of sign, which leaves the pairwise products unchanged. Adding these products to $r$ gives $x(A_8)-\lambda=x(1-h)(-x-i)h$. Consequently a choice of $W$ is

$$
W=\frac{y\zeta_8(1+x-h)(1+ix) f_\lambda(A_{16})}
{\sqrt2\,\xi(1-h)h h'}.
\tag{IR16.13}
$$

To check this, square the expression using $(1+x-h)^2=2(1+x)(1-h)$, $y^2=hh'$, $\xi^2=x$ and $(1+ix)(1-ix)=(h')^2$. It has the required square, and its sign is fixed by the reciprocal phase shift just described. This specifies $W$ in the actual 16-division field.

For the explicit readout, let $u=-\ell(g)\bmod4$ and write $g(w_j)=i^{s_j(g)}w_{\chi(g)j+u\bmod4}$. The root products combine the original index-$j$ and index-$(j+4)$ exponents, so

$$
S_8(g)\equiv\chi(g)\sum_{j=0}^3 j s_j(g)+u\,m(g)\pmod4.
$$

To obtain the weighted sum from the action on (IR16.13), put $n_k=\chi(g)(k-u)$ with any fixed integer representative of $\chi(g)$ modulo eight. Then

$$
i^{\sum_j j s_j(g)}=
\frac{g(W)}{W^{\chi(g)}y^{-\chi(g)u}\prod_{k=0}^3(1-i^k x)^{-\lfloor n_k/4\rfloor}}.
\tag{IR16.14}
$$

Indeed, the exponent at index $k$ in the permuted product reduces to $n_k\bmod4$. All these root ratios can be read at $2857$. In the generator order $(1,0,2,1),(31,0,0,1),(5,0,0,1),(1,0,0,5),(1,2,0,1)$ the values of $S_8\bmod4$ are $(0,0,1,0,3)$. Reducing (IR16.12) after division by eight gives $((3m^2-m)/2+S_8)\bmod4$, whose generator values are $(0,0,3,0,0)$. They match $p_\Sigma/8+2\chi_2\bmod4$. The checker compares this agreement at all $32{,}768$ matrices of the marked mod-$32$ image, and verifies the mod-four Steinberg law on the mod-$16$ image using the five generators. [IR16 checker](../../computations/CP-IR16/check_projected.py)

## 5. The continuous mod-sixteen reference

Use (IR16.5) and define $Y_2^*\bmod16$ by

$$
6Y_2^*=P_\Sigma^*-Y_0^*-Y_4^*-4Y_1^*-4Y_3^*\pmod{32}.
\tag{IR16.15}
$$

The right side is even by the matching mod-$32$ projections. Multiplication by six maps $\mathbb Z/16$ bijectively to the even residues modulo $32$, so the definition is unique. By the same projection identities $Y_0^*,Y_2^*,Y_4^*$ agree with the corresponding coordinates of $Y$ modulo $16$. Each difference $Y_i-Y_i^*$ for $i=1,3$ is divisible by eight and has additive differential zero modulo $16$, by the exact row identities above and the common mod-eight reduction. Thus

$$
Y\bmod16=Y^*+8(e_1\epsilon_1+e_3\epsilon_3)
$$

for continuous binary characters $\epsilon_1,\epsilon_3$. The binary coefficient inclusion is equivariant, since $D$ is trivial modulo two. Hence $Y^*$ is itself a continuous cocycle, with pointwise reduction $y_8^*$. Its integral lifting criterion is $e_1\epsilon_1+e_3\epsilon_3\in I_\infty$, the mod-two image of the actual integral cohomology. This follows by naturality of the integral coefficient boundary under inclusion of $L/2$ by multiplication by eight into $L/16$.

Similarly, each actual projection differs from its reference $P_i^*$ by $32$ times a binary character modulo $64$, since it has the same scalar defect as the reference and agrees modulo $32$. In these statements use $P_i^*=4Y_i^*$ for $i=1,3$ and $P_i^*=Y_i^*$ for $i=0,4$. The result constructs a projected reference and an actual mod-$16$ cocycle. It leaves the next two marked scalar digits and integral liftability of this particular mod-$16$ reference as separate tests.
