# IR2 — Quadratic transfer for the prescribed mod-eight boundary

BN-05, F0.5c-A, on the [AT-1 fiber](../benchmarks/marked-comparison-atlas.md) $E_{96/215}$ at weight four and coefficient prime two. Write $\lambda=96/215$, $\mu=1-\lambda=119/215$, $S=\{2,3,5,7,17,43,\infty\}$ and $G=G_{\mathbb Q,S}$. As in [IR1](01-marked-normalization.md), use $L=(\operatorname{Sym}^4T_2E)^*$, $T=L^*(1)$, the primal action $\rho(g)=\chi(g)\operatorname{Sym}^4(g)$ and the dual action $D(g)=\operatorname{Sym}^4(g^{-1})^t$, where $\chi=\det$ is the cyclotomic character. Write $e_i$ for the dual monomial indexed by $i$, starting at zero. Write $g=(a_g,b_g;c_g,d_g)$ for the marked elliptic matrix, with $a_g$ odd, $b_g,c_g$ even and $d_g=1\bmod4$. The scalar $d$ is the marked scalar of A211. We use A44's normalization and A45's identification $d/2\bmod2=\langle\delta_8(y_8^*),x_{714}\rangle$, where $y_8^*$ is A244's specified mod-eight cocycle and $x_{714}$ is the actual strict order-16 primal class. [A210–211 at A36](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md) · [CB93 at main](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a26553bc902baaeecc984869e18ca43cecc0be38/research/grh-comparison/79-exact-stable-rank-and-coupled-tail.md) · [A44](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bd7a3fe31397eece725adf5ec09abcc1f6fed639/checkpoints/CP-A44-prescribed-single-column-digits.md) · [A45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/CP-A45-next-b-digit-and-reference-boundary.md)

For a parameter $a$ with a specified $m$-th root and primitive $m$-th root of unity, denote the continuous Kummer cocycle by $\kappa_m(a)$, with exponent given by $g(a^{1/m})/a^{1/m}$. For $m=2$ write $\chi_a=\kappa_2(a)$. Define $\delta_m$ by the integral coefficient sequence with inclusion multiplication by $m$. In what follows write $r=x(A_4)$, $s=x(B_4)-1$, $K=\mathbb Q(r)$, $H=G_{K,S_K}\subset G$, where $S_K$ is the set of places above $S$, and $z=1-r$. Thus $r^2=\lambda$, $s^2=\mu$ and $(1+r)z=\mu$. Both factors are $S_K$-units, since they are integral away from $S_K$ and their product is a unit there.

## IR2a. Transfer of the A244 reference cocycle

**Theorem on the pinned arithmetic inputs.** Choose the eighth root $M_8$ of $\mu$ specified below. In the corresponding continuous cochain model for corestriction, the A244 reference satisfies

$$
y_8^*=
\operatorname{Cor}_{K/\mathbb Q}\bigl(e_3\kappa_8(1+r)\bigr)
+4\bigl(e_3\chi_{30}+e_4\chi_\mu\bigr).
\tag{IR2.1}
$$

Here $e_3$ on $H$ is an invariant coefficient in $T^*/8$, paired with the Kummer coefficient $\mu_8$ to give $L/8$. The two terms with coefficient $4$ are included from $L/2$.

**The marked eighth root.** Use A43's good reduction at $2857$, with $A_8=(231,2726)$, $B_8=(262,2508)$, $i$ reducing to $896$ and $\zeta_8$ reducing to $1133$. Here $\sqrt2=\zeta_8+\zeta_8^{-1}$. Choose the compatible halves $A_{16},B_{16}$ by the marked halving formula. Let

$$
f_0(P)=\frac{x(P)^2-\lambda}{2y(P)},\qquad
f_1(P)=\frac{(x(P)-1)^2-\mu}{2y(P)}.
$$

Use the cyclic chain through $B_{16}$ with $X=x-1$ and

$$
X_1(P)=\frac{(X(P)-s)^2}{X(P)},\quad
a_1=1+s^2+6s,\quad b_1=4s(1+s)^2.
$$

The quotient of $y^2=X(X^2+(1+\mu)X+\mu)$ at $X=0$, translated at the image of $B_4$, has the displayed coefficients $a_1,b_1$. Its point with abscissa $X_1(B_8)$ has order four and doubles to the new nonidentity two-torsion point with abscissa zero, so $X_1(B_8)^2=b_1$. Put $w=X_1(B_8)/(2(1+s))$. Then $w^2=s$ and $2X_1(B_8)+a_1=(1+w)^4$. The two square roots $w$ and $f_1(B_8)$ agree in the marked reduction, where both are $1813$, so they agree in characteristic zero.

The second quotient, translated at the two-torsion point with abscissa $(1+w)^4$, sends $B_{16}$ to a point of order four. Its double is the nonidentity two-torsion point with abscissa zero. Since $a_1=\frac{(1+w)^4+(1-w)^4}{2}$ and $b_1=X_1(B_8)^2$, the two nonzero roots of the quotient before translation are $R=2X_1(B_8)+a_1=(1+w)^4$ and $a_1-2X_1(B_8)=(1-w)^4$. The coefficient of the linear term in the translated cubic is $R(R-(1-w)^4)=8w(1+w^2)R$. This is the squared abscissa of the image of $B_{16}$. Therefore

$$
V=\frac{X_1(B_{16})+a_1+b_1/X_1(B_{16})-(1+w)^4}{2(1+w)^2},
\qquad
M_8=\frac{V}{\sqrt2\, f_0(B_8)}
$$

satisfy $V^2=2w(1+w^2)$ and $M_8^2=w=f_1(B_8)$, since $f_0(B_8)^2=x(B_4)=1+s$. This specifies the root in the actual 16-division field. The eighth-root ratios are read in characteristic $2857$ because reduction there is injective on the eighth roots of unity. [A43 normalization and the complementary $\lambda^{-1}$ isogeny chain](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md)

**The transfer calculation.** The third row of $\rho(g)-1$ satisfies

$$
\frac{e_3^t\rho(g)-e_3^t}{4}\equiv
\chi_\lambda(g)(e_1^t+e_2^t)\pmod2,\qquad
\chi_\lambda(g)=c_g/2\bmod2.
\tag{IR2.2}
$$

This follows by expanding the five symmetric-power columns. Since $H=\ker\chi_\lambda$, its action fixes $e_3$ in $T^*/8$. The inverse transpose gives the same order-two defect in (IR2.2), because $\rho(g)\equiv1\bmod2$. The two translated coefficients, indexed by $1+r$ and $1-r$, are thus $e_+=e_3$ and $e_-=e_3+4(e_1+e_2)$.

Set $h_-=i f_1(A_8)$ and $h_+=s/h_-$. They square to $1-r$ and $1+r$ respectively, and their product is $s=M_8^4$. Choose eighth roots $M_\pm$ with $M_\pm^4=h_\pm$ and $M_+M_-=M_8$. For example, choose $M_+$ with $M_+^4=h_+$ and take $M_-=M_8/M_+$. For a label $\epsilon\in\{+,-\}$ let $g^{-1}\epsilon$ denote its permutation by the action on the two conjugates. Define

$$
\zeta_8^{\kappa_\epsilon(g)}
=\frac{g(M_{g^{-1}\epsilon})}{M_\epsilon},
\qquad
(-1)^{j(g)}=\frac{g(h_{g^{-1}(-)})}{h_-}.
$$

The two target-indexed Kummer cocycles form a cocycle with induced coefficients, including the cyclotomic action. The equivariant map from the induced coefficient takes $\kappa_\epsilon$ to $e_\epsilon\kappa_\epsilon$. This realizes corestriction on classes, since the $+$ coordinate on $H$ is $\kappa_8(1+r)$. In this model the continuous transferred representative is

$$
e_+\kappa_+(g)+e_-\kappa_-(g)
=e_3\kappa_8(\mu)(g)+4(e_1+e_2)j(g),
\tag{IR2.3}
$$

using $\kappa_++\kappa_-=\kappa_8(\mu)$ and $\kappa_-\equiv j\bmod2$. In particular the formula factors through the actual elliptic quotient modulo $32$.

To compare (IR2.3) with A244, the only non-elliptic character in $y_8^*-4(e_3\chi_{30}+e_4\chi_\mu)$ cancels, since $\chi_{15}+\chi_{30}=\chi_2$. The two sides are cocycles on the actual mod-32 quotient and are determined by the values on the five A243 generators. The exponents below are obtained by acting on the marked points and evaluating the two indicated root ratios at $2857$. The last column also follows directly from A244's generator values, by adding $4(e_1\chi_2+e_3\chi_2+e_4\chi_\mu)$.

| Marked matrix $(a,b,c,d)$ | $\kappa_8(\mu)$ | $j$ | Both sides in the basis $(e_0,\ldots,e_4)$ modulo eight |
|---|---:|---:|---|
| $(1,0,2,1)$ | 0 | 0 | $(0,0,0,0,0)$ |
| $(31,0,0,1)$ | 0 | 0 | $(0,0,0,0,0)$ |
| $(5,0,0,1)$ | 4 | 1 | $(0,4,4,4,0)$ |
| $(1,0,0,5)$ | 0 | 0 | $(0,0,0,0,0)$ |
| $(1,2,0,1)$ | 1 | 0 | $(0,0,0,1,0)$ |

This proves (IR2.1) for the specified representatives, and thus also in continuous cohomology.

**An equivalent Artin argument with four rational primes.** Put $a=5/12$ and

$$
y'=(1+r)\left(\frac{1-ar}{1+ar}\right)^{10}5^{-20}.
\tag{IR2.4}
$$

The factors $1\pm ar$ are integral away from $S_K$, with common norm $1-a^2\lambda=119/129$. Thus $y'$ is an $S_K$-unit. The ratio $y'/(1+r)$ is the square of $\bigl((1-ar)/(1+ar)\bigr)^5 5^{-10}$, whose norm is $5^{-20}$. By (IR2.2), $2e_3$ is invariant over $\mathbb Q$ modulo eight. The projection formula for corestriction shows that replacing $1+r$ by $y'$ in (IR2.1) changes the transferred class by $2e_3\kappa_8(5^{-20})=0$ in cohomology.

At two use the valuation with $v_2(2)=1$. In $K_2$ one has $v_2(r)=5/2$. Write $(1+r)(1-ar)^{20}=x_{20}+y_{20}r$, computed in $\mathbb Q[r]/(r^2-\lambda)$ by

$$
(x_0,y_0)=(1,1),\qquad (x_{i+1},y_{i+1})=(x_i-a\lambda y_i,\ y_i-ax_i).
$$

For $t=(1-a^2\lambda)^{10}5^{20}$ this gives $y'=(x_{20}+y_{20}r)/t$. The rational recurrence gives $v_2(x_{20}/t-1)=9$ and $v_2(y_{20}/t)=4$, hence $v_2(y'-1)=13/2$. Dividing $\log y'$ by $32$ gives valuation $3/2>1$, so $\exp(\log y'/32)$ gives a $32$nd root in $K_2$. At three, $v_3(r)=1/2$ and $v_3(ar)=-1/2$. Hence $(1-ar)/(1+ar)$ reduces to $-1$, and $y'$ is a principal unit, so $32$nd powering is invertible on its principal-unit group. At each real place $|r|<1$, so $y'>0$ and has a $32$nd root there. Thus for an order-dividing-$32$ local character the Artin evaluations at $y'$ can be restricted to places above $5,7,17,43$.

## IR2b. A scalar cup over the quadratic field

Use the strict cocycle $X=2\beta$ modulo $32$ from the zero-based witness $W[3]$ of A210 and A43. Use A43's eighth root $\Lambda_8$ of $\lambda^{-1}$ and the root $M_8$ above for the Kummer coordinates of $\lambda^{-1}$ and $\mu$, respectively, extending both to $32$nd roots. A43's good-prime exclusion of case $2$ selects case $3$ in the marked sign convention $(-,+)$. This uses the actual global pullback and the actual local trivializations of A210. The following calculations use $X$ as a continuous cocycle, with $x_{714}$ denoting its cohomology class. [A43, §2.1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md#21-eliminate-the-wrong-long-witness-and-determine-its-character) · [A210 witness arrays as of A45](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/computations/CP-A41/scalar.py)

Set $u=-r$ and $\nu=2^6 5^4/u$. Choose $\Lambda_{16}$ with $\Lambda_{16}^2=\Lambda_8$ from the same $32$nd root. Then $\Lambda_{16}^8=r^{-1}$, and $u^{1/8}=(\zeta_{16}\Lambda_{16})^{-1}$. Use this root to normalize $\kappa_8(\nu)$ along with the specified roots of $2$ and $5$. If $k_\lambda,k_2,k_5$ are the A210 Kummer exponents for $\lambda^{-1},2,5$, the cocycle on $H$ is

$$
\kappa_8(\nu)=\frac{k_\lambda}{2}+6k_2+4k_5+\frac{\chi-1}{2}\pmod8.
\tag{IR2.5}
$$

Here $k_\lambda$ and $\chi$ are read modulo $16$ before division, and $k_\lambda$ is even on $H$. This is an identity of root ratios. In particular its two halves are determined by the specified finite roots.

Define $t'(g)=(e_3^t\rho(g)-e_3^t)/8$ on $H$, an integral right row cocycle by (IR2.2), and

$$
c(g,h)=t'(g)X(h)\pmod{32}.
$$

For $m=2,8$, write $\{a,b\}_m$ for the scalar **cup cochain** $\kappa_m(a)(g)\chi(g)\kappa_m(b)(h)$ on $H$ with the roots specified here. The tensor-square cyclotomic action is trivial at both precisions, since $\chi^2=1\bmod8$. Use the root $M_8h_-$ for $\mu z^4$. Then $c$ is pointwise divisible by four and

$$
\frac{c}{4}
=\{\mu z^4,\nu\}_8
+4\{u,42\}_2+4\{z,2z\}_2
\quad\text{in }C^2(H,\mathbb Z/8).
\tag{IR2.6}
$$

**Computation of (IR2.6).** On $H$, $c_g\equiv0\bmod4$, and A210's residual gives $X_4\in4(\mathbb Z/32)$. The action on A230's lattice $W$ with this restriction has

$$
(\rho(g)X)_4=\chi(g)X_4,\qquad
(\rho(g)X)_2=X_2,\qquad
(\rho(g)X)_3=X_3\pmod{32}.
$$

For row four, the off-diagonal entries contain powers of $c_g$ and vanish after contraction with $W$, while $d_g^4\equiv1\bmod8$. For rows two and three the off-diagonal contractions vanish since $c_g\equiv0\bmod4$, $b_g$ is even, $X_0$ is even, $X_4$ is divisible by four and the three middle entries are divisible by sixteen. The diagonal coefficients are odd. Thus $X_4/4$ is a cocycle with coefficients in $\mu_8$, and $X_2/16,X_3/16$ are binary characters. Their exact values are

$$
X_4/4=\kappa_8(\nu),\qquad X_2/16=\chi_{42},\qquad
X_3/16=\chi_{2z}.
\tag{IR2.7}
$$

For (IR2.7), use the index-two subgroup of the A210 finite model with the two radical coordinates refined to their actual eighth-root exponents. The nine matrix generators are the square of $(1,0,2,1)$, the four other generators of the mod-$32$ group, and their conjugates by $(1,0,2,1)$. Choose the lifts with the actual $\kappa_8(\lambda^{-1}),\kappa_8(\mu)$ listed below, $k_2=\chi_2$, and the $3,5,7$ coordinates zero. The remaining generators are the identity-matrix translations of steps $(2,8,8,1,1,1)$ in the parameter order $(2,\lambda^{-1},\mu,3,5,7)$. The lift values from $W[3]$ are as follows.

| Matrix $(a,b,c,d)$ | $(\kappa_8(\lambda^{-1}),\kappa_8(\mu))$ | $(X_4/4,X_2/16,X_3/16)$ |
|---|---|---|
| $(1,0,4,1)$ | $(2,0)$ | $(1,0,0)$ |
| $(31,0,0,1)$ | $(2,0)$ | $(0,0,0)$ |
| $(5,0,0,1)$ | $(4,4)$ | $(2,1,0)$ |
| $(1,0,0,5)$ | $(0,0)$ | $(0,1,1)$ |
| $(1,2,0,1)$ | $(0,1)$ | $(0,0,0)$ |
| $(31,0,28,1)$ | $(4,0)$ | $(1,0,0)$ |
| $(5,0,8,1)$ | $(0,4)$ | $(0,1,0)$ |
| $(1,0,24,5)$ | $(4,0)$ | $(2,1,1)$ |
| $(29,2,24,5)$ | $(0,1)$ | $(0,0,1)$ |

The translation values of the last column, in the same parameter order, are $(4,0,0),(4,0,0),(0,0,0),(0,1,0),(4,0,0),(0,1,0)$. Formula (IR2.5) gives the first entry in every case, and the second entry is $k_2+k_3+k_7\bmod2$. The sign of $\sqrt z=h_-$ on $H$ is $\chi_z=\chi_2+(d_g-1)/4\bmod2$, by evaluation on the marked mod-$16$ image below. Therefore the third entry is $\chi_{2z}=(d_g-1)/4\bmod2$. The right sides define cocycles on the refined finite model, so these checks give the desired identities by pullback.

For the row contraction expand the third row of $\rho(g)$ with $g=(a,b;c_g,d_g)$ on $H$. The zeroth entry of $t'$ is divisible by $32$, and the first is even. The second entry reduces to $c_g/4\bmod2$, since $t'_2=\chi c_g d_g(ad_g+bc_g)/4$. This is $\chi_u$ by the root of $u$ in (IR2.5) and the A210 quartic formula for $k_\lambda$. The third entry satisfies

$$
t'_3=
\frac{a^2d_g^4+2abc_gd_g^3-3b^2c_g^2d_g^2-1}{8}
\equiv\frac{a^2-1}{8}
\equiv \chi_z\pmod2.
$$

The last equivalence uses $\chi_2=((\det g)^2-1)/8\bmod2$, $bc_g\equiv0\bmod8$ and $d_g=1\bmod4$. The fourth entry is $B'(g)=\chi(g)(b/2)d_g^3$ modulo eight. On the $1{,}024$ marked mod-$16$ matrices with $c_g=0\bmod4$, action on $h_-=i f_1(A_8)$ and $M_8$ gives

$$
\frac{g(h_-)}{h_-}=(-1)^{\chi_2(g)+(d_g-1)/4},
\qquad
\chi(g)B'(g)=\kappa_8(\mu)(g)+4\chi_z(g)\pmod8.
$$

These are finite root-ratio tests in the same marked good reduction as IR2a. In the first identity an eighth-division point suffices. In the second one applies the displayed $B_{16}$ chain to its image. Together with (IR2.7) the identities give

$$
\frac{t'(g)X(h)}4=B'(g)\kappa_8(\nu)(h)
+4\bigl(\chi_u(g)\chi_{42}(h)+\chi_z(g)\chi_{2z}(h)\bigr)\pmod8.
$$

The first term is the cup for $\kappa_8(\mu z^4)=\kappa_8(\mu)+4\chi_z$. This proves (IR2.6), including the scalar coefficient and both binary corrections. The division is on the subgroup $4(\mathbb Z/32)$ of pointwise values, so it preserves the scalar cocycle identity.

**The order-32 Artin formula.** Use the continuous scalar primitive $F:H\to\mathbb Z/32$ of [IR2c](03-quadratic-primitive.md), with $dF=-c$. For each $w\in S_K$ above $v\in S$, let $v_w$ be the restriction of the A210 local trivialization $v_v$ to the corresponding decomposition group, transported by the chosen embedding. Thus $X(g)=(\rho(g)-1)v_w$ on $G_{K_w}$. Define local characters by

$$
q_w(g)=F(g)-t'(g)v_w\pmod{32}.
\tag{IR2.8}
$$

Indeed the right row law $t'(gh)=t'(g)\rho(h)+t'(h)$ gives $d(t'v_w)(g,h)=-t'(g)X(h)$. In (IR2.8), the full pairing $t'v_w$ is used modulo $32$, with $\rho$ read modulo $256$ before division by eight.

For the two rational binary corrections in (IR2.1), define $t_i(g)=(e_i^t\rho(g)-e_i^t)/2$ on $G$ for $i=3,4$. Since the action is trivial modulo two, these are integral right row cocycles. Write $\beta_i=e_i^t\beta$ for the global coordinate of the undoubled witness. The degree-one differential in trivial coefficients gives

$$
d\beta_i(g,h)=-(e_i^t\rho(g)-e_i^t)\beta(h)=-t_i(g)X(h).
$$

Thus the corresponding local characters are $q_{i,v}=\beta_i-t_i v_v$ modulo $32$. They take values in $\{0,16\}$ because $2q_{i,v}=X_i-(e_i^t\rho-e_i^t)v_v=0$ on $G_{\mathbb Q_v}$. The equality uses the actual global $\beta$ and the same local primitive as in (IR2.8).

To check the Artin formula, represent the compact-support lift of $x_{714}$ by $(X,(v_v))$ in the mapping fiber with differential $(dA,\operatorname{loc}A-dB)$. On $H$, the coefficient boundary of $e_3\kappa_8(y')$ is represented by $\theta'\cup\kappa(y')$, with $\theta'=(\rho^{-t}e_3-e_3)/8$ and $\kappa(y')$ integral. The Leibniz rule gives this formula by taking the differential of the evident lift $e_3\kappa(y')$. The contraction of $\theta'$ with the compact-support representative has global component $-c$ and local component $t'v_w$ with the A230 cup convention. Subtract the mapping-fiber differential of $(F,0)$ to get the local component $-q_w$. For the two rational corrections the same argument applies with boundary denominator two, since $\delta_8(4e_i\chi_a)=\delta_2(e_i\chi_a)$ by coefficient naturality. There one subtracts the differential of $(\beta_i,0)$ and obtains $-q_{i,v}$. Thus all three terms have the same reciprocity sign. The compact-support trace is compatible with corestriction, so the quadratic contribution sums its local invariants over $K$, with no factor of two. [A230 at A41](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e93e89a650b0df483140b80337602a7ab36eef81/checkpoints/CP-A41-scalar-artin-and-joint-averaging.md#a230-reduce-the-actual-prescribed-obstruction-to-one-scalar-exponent-eight-central-embedding-problem)

With one common normalization of all reciprocity maps, put

$$
\mathcal A=
\sum_{w\mid 5,7,17,43}q_w\bigl(\operatorname{rec}_{w}(y')\bigr)
+\sum_{v\in S}\left(
q_{3,v}\bigl(\operatorname{rec}_{v}(30)\bigr)+
q_{4,v}\bigl(\operatorname{rec}_{v}(\mu)\bigr)\right)
\quad\bmod 32.
\tag{IR2.9}
$$

The quadratic sum uses (IR2.4) to omit the places above $2,3,\infty$. The rational sum retains the places in $S$. By A244, the total value lies in $\{0,16\}$ modulo $32$. Hence the common overall sign from local reciprocity does not affect the result, and $d/2\bmod2=\mathcal A/16$. This is an identity for the next marked digit. Its numerical readout requires the evaluation of the specified local characters.

**Reproducibility.** From the repository root, run `python3 computations/CP-IR02/check_quadratic.py` for the marked root phases, the reference comparison, the witness restrictions and the row identities. The derivation of the compact-support formula uses the A230 conventions and the pinned fine-duality identification in A244. [Exact verifier](../../computations/CP-IR02/check_quadratic.py)
