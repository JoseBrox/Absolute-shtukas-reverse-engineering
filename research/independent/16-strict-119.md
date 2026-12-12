# IR15 — The strict 119 pairing for the prescribed mod-eight class

BN-05, F0.5c-A, on the AT-1 fiber $E_{96/215}$ at weight four and coefficient prime two. Keep $\lambda=96/215$, $\mu=119/215$, $S=\{2,3,5,7,17,43,\infty\}$, $G=G_{\mathbb Q,S}$ and $H=G_{K,S_K}$ for $K=\mathbb Q(r)$, $r^2=\lambda$. Use the actual marked basis, dual lattice $L$ and primal action $\rho=\chi\operatorname{Sym}^4$ of IR2. The A244 integral boundary of the specified $y_8^*$ is $\Delta_8=\delta_8(y_8^*)$. [IR1](01-marked-normalization.md) · [IR2a–b](02-quadratic-transfer.md) · [A244](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/CP-A45-next-b-digit-and-reference-boundary.md#a244-the-remaining-d2-bit-is-one-new-explicit-fine-boundary)

**Theorem on the pinned arithmetic inputs.** The pairing $\langle\Delta_8,x_{119}\rangle$ with the actual strict order-eight class vanishes. Together with IR3 this gives $\Delta_8=0$, so $y_8^*$ lifts integrally. The lift gives single-column tests for $b/4$ at modulus $256$ and $d/4$ at modulus $512$. [A210](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md) · [IR3](04-local-artin-evaluation.md)

## 1. Scalar contractions

Use A239's strict representative $X=16\gamma'$ in $T/128$ in the primal monomial basis $m_i$, with

$$
\gamma'=m_0\kappa_8(-119)+2m_0\kappa_4(64715)
+2m_4\kappa_4(540)+4m_2\chi_\lambda .
$$

For each rational place $p\in S$, let $v_p$ solve $X(g)=(\rho(g)-1)v_p$ on the local decomposition group. Use $v_w$ for the restricted and transported primitive at $w$ over $p$. Set $t'=(e_3^t\rho-e_3^t)/8$ on $H$ and $t_i=(e_i^t\rho-e_i^t)/2$ on $G$ for $i=3,4$. All these are right row cocycles. [A239, §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md#4-a239-the-independent-119-pairing-and-exact-integral-lift)

For $g\in H$ the marked matrix entry $c_g$ is a multiple of four. Thus $t'_0(g)=\chi(g)a_gc_g^3/2$ is divisible by $32$ and kills the $m_0$ term of $X$. The $m_2$ term vanishes on $H$. IR2's identity with the actual fourth root $M_8^2$ gives $\chi(g)t'_4(g)=\kappa_4(\mu)(g)\pmod4$. With the ordered cup convention from IR2b, this proves

$$
t'(g)X(h)=32\{\mu,540\}_4(g,h)\pmod{128}\qquad(g,h\in H).
$$

On all of $G$, $t_{30},t_{32},t_{34}$ are divisible by $16,2,4$, respectively, so $t_3X=0$. The entries of row $t_4$ needed here are

$$
t_{40}=\chi c_g^4/2,\qquad
t_{42}=\chi c_g^2d_g^2/2,\qquad
t_{44}=(\chi d_g^4-1)/2.
$$

Since $d_g^4\equiv1\bmod16$, one gets $t_4(g)X(h)=16(\chi(g)-1)\kappa_4(540)(h)\pmod{128}$. Take $\beta_3=0$ and $\beta_4=16\kappa_8(540)$ with compatible quartic root. The Kummer law gives $d\beta_i=-t_iX$. The characters $q_{i,p}=\beta_i-t_iv_p$ are binary since $2\beta_i=X_i$.

## 2. A rational primitive for the quadratic summand

Let $E_i$ denote the unit vectors of the ordered $S$-unit basis $(-1,2,3,5,7,17,43)$, indexed from zero. Use $X(i,j)=E_i\otimes E_j+E_j\otimes E_i$ in this paragraph, and $S(a)=a\otimes(1-a)$ in multiplicative unit notation. The following identity is in the ordered tensor of the $S$-unit group modulo fourth powers:

$$
\begin{aligned}
\mu\otimes540={}&2X(1,4)+2X(2,4)+2X(2,6)+X(4,6)\\
&+2S(25/43)+S(28/43)+S(36/43)-S(17/20).
\end{aligned}
$$

This is an equality of all 49 ordered coordinates. Use fourth roots compatible with the selected eighth roots of $\mu$ and $540$, adjusting the rational basis roots of $17$ and $5$ in the eighth-root products if needed. For each swap use the pointwise product of the two Kummer cocycles modulo four. For each Steinberg term use the product-root construction of IR2c with four factors. For a fourth root $A$ of $a$, choose $h_j^4=1-\zeta_4^jA$ with $\prod_jh_j=(1-a)^{1/4}$. If $gh_j=\zeta_4^{t_j(g)}h_{\chi(g)j+\kappa_4(a)(g)}$, the cochain $\chi(g)\sum_{j=0}^3 j t_j(g)+\kappa_4(a)(g)\kappa_4(1-a)(g)$ has differential $-\{a,1-a\}_4$. Each product is a unit away from $S$, so all indicated radicals are unramified there. Summing these primitives with the displayed coefficients and multiplying by 32 gives a continuous scalar $F$ on all of $G$ with $dF=-32\{\mu,540\}_4$. The checker uses eight factors and reduces the resulting primitives modulo four. This gives the same differential and root-shift law. With the Kummer representatives fixed, the difference between the two primitives is a global scalar character, whose Artin sum on $y'$ over $K$ vanishes by reciprocity. [IR2c](03-quadratic-primitive.md) · [Tensor certificate](../../computations/CP-IR15/strict_tensor.py)

Hence $q'_w=F-t'v_w$ is a character. It is killed by eight since $32\mid F$ and $X_3=0$. Apply (IR2.9) with this character and $q_{i,p}$, using the order-128 compact-support pairing of A230. The same mapping-fiber differential and transfer give the trace as

$$
\mathcal A_{119}=
\sum_{w\mid 5,7,17,43}q'_w(\operatorname{rec}_w(y'))
+\sum_{p\in S}\left(q_{3,p}(\operatorname{rec}_p(30))
+q_{4,p}(\operatorname{rec}_p(\mu))\right)\pmod{128}.
$$

Here $y'$ is (IR2.4). Its local powers justify the omissions in the quadratic sum, while $\mu$ is a square at $2,3,\infty$ and $30$ is positive at infinity. The common reciprocity sign is immaterial for a vanishing trace. [A230](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e93e89a650b0df483140b80337602a7ab36eef81/checkpoints/CP-A41-scalar-artin-and-joint-averaging.md#a230-reduce-the-actual-prescribed-obstruction-to-one-scalar-exponent-eight-central-embedding-problem)

## 3. Root choices and the two split embeddings

Use the odd marked Tate frames of IR3. Offsets in the $m_0$ terms can be absorbed by adding multiples of $16m_0$ to $v_p$, since $(\rho-1)16m_0=16(\chi-1)m_0$ modulo $128$. The relevant contractions of these shifts vanish. Pin the fourth-root phase using the IR3 marked identity for $M_8^2$ at $5,43$ and $M_8^4=s$ at $7,17$. In all cases require $\chi\kappa_4(\mu)=t'_4$ on local generators in $H$ and on the Artin words in $H$.

Changes of the two fourth roots with offsets $n_l,n_r$ change the local value of $F$ by

$$
32\bigl(-n_l\kappa_4(540)+\chi\kappa'_4(\mu)n_r\bigr)\pmod{128}
$$

by the reduced form of (IR3.5), with the prime denoting the changed phase. For the right root take the offset $n$ on the eighth root of $540$. Add $32n m_4$ to $v_p$ since $(\rho-1)32m_4=32(\chi-1)m_4\bmod128$. Its contraction in $t'v_w$ cancels the change of $F$ for the pinned left phase. Its contraction in $t_4v_p$ cancels the change of $\beta_4$, and $t_3$ kills it. [IR3 root-phase calculation](04-local-artin-evaluation.md#converting-the-local-primitives-to-the-marked-roots)

At $7,17$ the second split prime uses $h=\tau^{-1}g\tau$ and primitive $\rho(\tau)^{-1}(v_p+X(\tau))$, with the actual marked lift of $\tau=(1,0;2,1)\bmod1024$. In the required precisions $\chi(\tau)=1$, $\kappa_4(\mu)(\tau)=0$ and $\chi_\lambda(\tau)=1$. The global scalar law gives

$$
F(h)-F(g)=32\chi(g)\kappa_4(\mu)(g)\kappa_4(540)(\tau).
$$

Expanding the lower unipotent action gives $\rho(\tau)^{-1}X(\tau)=X(\tau)\bmod128$. Its $m_0$ contribution vanishes in $t'(h)X(\tau)$. The $m_4$ contribution is exactly the change of $F$, and the $m_2$ contribution is $64t'_2(h)$. Thus the second split summand uses the row $t'(h)\rho(\tau)^{-1}$ on $v_p$ and the scalar $F(g)-64t'_2(h)$. [CB77 actual inverse-image description](../grh-comparison/56-division-field-and-primal-lifting.md)

## 4. Local trace and integral lifting

At odd primes compute the leading tame Artin words and Steinberg factors as in IR3. Read the marked matrices modulo $1024$ before division in $t'$. Solve the stacked primitive equations modulo $128$ and check by substitution. For each rational place the sum of the contraction rows belongs to the row module of this system, so the total is independent of the chosen primitive. At $5,43$ retain the necessary $s_f o\equiv7\bmod8$ from IR3, where $s_f=1,3$ is the frame scale and $o$ the odd orientation modulo $16$. [IR3 phase and orientation constraints](04-local-artin-evaluation.md#marked-root-phases-and-the-joint-orientation)

| Rational place | Retained cases with the reference $540$ phase | Total modulo $128$ |
|---|---:|---:|
| $2$ | 8 | 64 |
| $3$ | 8 | 64 |
| $5$ | 4 | 96 |
| $7$ | 16 | 32 |
| $17$ | 16 | 0 |
| $43$ | 4 | 0 |
| $\infty$ | Positive arguments | 0 |

For $\operatorname{rec}_2(30)$ and $\operatorname{rec}_3(30)$ the generator words have bits $(1,0,0,1)$ and $(1,1)$, respectively. The values of $q_3/64$ on the generators are $(0,1,0,1)$ at $2$ and $(0,1)$ at $3$. At two the theta relation $215t(1+t^2+t^6)^4=6(1+2t+2t^4+2t^9)^4\bmod1024$ has the unique solution $t=1002\bmod1024$ with $v_2(t)=1$. Thus $t/2\equiv501\equiv5^{85}\bmod512$, giving the shear $2(c_2+85c_5)$ in IR3 at the required precision. The small-place check verifies the lift invariance of $X$ and its third coordinate at the extra modulus needed for division by two.

At $7,17$ the retained products $s_f o\bmod8$ are $1,5$. The odd-place results persist across all eight offsets of the eighth root of $540$, giving 320 cases for $5,7,17,43$. These covers include the actual arithmetic choices. The sum is $64+64+96+32=256\equiv0\bmod128$.

By A244, $\Delta_8$ lies in $4A[8]$ for the actual fine kernel $A$ and annihilates the short factors of its dual. IR3 gives zero on the strict 714 factor. The strict 119 factor evaluated here is the independent second long factor. The pinned perfect fine duality therefore forces $\Delta_8=0$, and coefficient exactness gives an integral preimage of $y_8^*$.

## 5. Prescribed next-digit tests

Choose an integral lift $Y$ of $y_8^*$, and adjust it by an integral coboundary to have the prescribed reduction pointwise modulo eight. Its two A243 odd characters are then $(\delta_1,\delta_3)=(2,15)$. A244's bijective projection of the 512 necessary assignments to the odd pairs gives the unique tuple

$$
(\alpha_0,\alpha_4,\alpha_\Sigma,\delta_1,\delta_3)=(1,25585,2,2,15),
\qquad \text{masks }(0,120,2,2,12).
$$

On $V=Y|_{G_2}/4$, multiply the five squareclasses by the reference $(1,1,2,2,2)$ of IR1. This gives $(1,1,1,1,-2)$ in $\mathbb Q_2^\times/(\mathbb Q_2^\times)^2$. Substituting these into CB76 gives $\eta(Y)=H'(Y)=Z'(Y)=0\bmod32$. In the alternate frame the extra symbol in the $\eta$ reading is $(-2,-10)_2=0$. [IR1 dyadic normalization](01-marked-normalization.md#original-dyadic-marks) · [CB76](../grh-comparison/55-actual-marked-evaluation-at-two.md)

Let $w=H'-\eta$ and use $\eta(y_1)=4$ as in A242. Subtracting $(\eta(Y)/4)y_1$ changes $Y$ by a multiple of $8y_1$. Since $w,Z'$ take values in $8\mathbb Z_2$ on the integral group, this leaves their readings modulo 64 fixed. The resulting primitive generator of the free $\eta$-kernel has readings $8b,8d$ up to a common unit. A243 and IR3 give $4\mid b,d$, so the unit leaves $b/4,d/4\bmod2$ fixed.

Any actual $Y_n\in F_n$ lifting $y_8^*$ differs from the reduction of $Y$ by a coefficient inclusion $8z$, $z\in F_{n-3}$. As in A242, $w(F_m)$ is divisible by eight at $m\ge5$, and $Z'(F_m)$ at $m\ge6$. Thus

$$
b/4\equiv w(Y_8)/32\pmod2,\qquad
d/4\equiv Z'(Y_9)/32\pmod2.
$$

Here $Y_8$ and $Y_9$ may be any actual lifts of $y_8^*$ at the indicated precisions. Both exist by the integral lifting theorem. Evaluating these next bits and determining the exact scalars remain open. [A242](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bd7a3fe31397eece725adf5ec09abcc1f6fed639/checkpoints/CP-A44-prescribed-single-column-digits.md#a242-exact-prescribed-integral-class-shadows-and-the-next-scalar-bits)

**Reproducibility.** Run the three Python checkers below from the repository root with the standard library. The finite checks use the pinned actual arithmetic data and the earlier IR1 and IR3 verifiers. [Tensor certificate](../../computations/CP-IR15/strict_tensor.py) · [Small-place checker](../../computations/CP-IR15/strict_small.py) · [Odd-place checker](../../computations/CP-IR15/check_119.py)
