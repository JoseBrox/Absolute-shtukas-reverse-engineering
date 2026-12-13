# IR3 — Evaluation of the next marked digit

BN-05, F0.5c-A, on the fixed [AT-1 fiber](../benchmarks/marked-comparison-atlas.md) $E_{96/215}$ at weight four and coefficient prime two. Use the actual A210 strict class $x_{714}$ with witness $X=2\beta\bmod32$ from case $W[3]$, the normalized roots $\Lambda_8,M_8$ of $\lambda^{-1},\mu$, and the prescribed reference $y_8^*$ of A244. Keep $r^2=\lambda$, $K=\mathbb Q(r)$, $u=-r$, $z=1-r$ and the adjusted argument $y'$ of IR2.4. The cochains $F$, $q_w$ on $G_{K_w}$ and the rational $q_{i,v}$, $i=3,4$, have the definitions in IR2a–c. [IR1](01-marked-normalization.md) · [IR2a–b](02-quadratic-transfer.md) · [IR2c](03-quadratic-primitive.md) · [A210](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md) · [A230](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e93e89a650b0df483140b80337602a7ab36eef81/checkpoints/CP-A41-scalar-artin-and-joint-averaging.md) · [A43](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md) · [A244](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ad742051d4e3005e7faf8f459f7cb9d446658b93/checkpoints/CP-A45-next-b-digit-and-reference-boundary.md#a244-the-remaining-d2-bit-is-one-new-explicit-fine-boundary)

**Theorem on the pinned arithmetic inputs.** The trace $\mathcal A$ of (IR2.9) is $0\bmod32$. Hence $d/2\equiv0\bmod2$ and $d\in4\mathbb Z_2$. With A243's $b\in4\mathbb Z_2$, the original two-zero ideal is contained in $64\mathbb Z_2$. Indeed A211 identifies it as zero when $b\ne0$ and as $16d\mathbb Z_2$ when $b=0$. The exact values of $b,d$ remain open.

## Local words and transported frames

At odd $p$ use the A210 toric-first matrices $F_p=\operatorname{diag}(p,1)$ and $I_p=(1,2;0,1)$, with $F_pI_pF_p^{-1}=I_p^p$. Fix the leading half-nome $t$ with $v_p(t)=1$ and with $t/p$ having the unit of the marked cusp divided by $16p$. The cusp values divided by $16$ are $96/3440$ at $3$, $215/1536$ at $5,43$, and $119/3440$ at $7,17$. In the global marked frame conjugate by $B=B_0\operatorname{diag}(1,s_f)$, $s_f=1,3$, using $B^{-1}gB$. Here $B_0$ is the swap at $3$, $(0,1;1,-1)$ at $5,43$ and the identity at $7,17$. Normalize the scalar sign so that the lower-right entry is $1\bmod4$. The two frames suffice by the actual inverse-image description in A210 and CB77. The same choice is used on both local generators. Retain the matrices modulo $256$ for $t'v_w$ and solve for local primitives modulo $32$. [A210, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md#3-cover-the-actual-local-frames-including-the-marked-sign-at-5) · [A43, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md#3-four-place-artin-evaluation)

Choose the primitive residue generator $G_p$ and compatible $32$nd root $\omega_{32}$ in this tame presentation. Write $o$ for the odd orientation such that $\omega_{32}=\zeta_{32}^{\,o}$ in the transported embedding. For a rational parameter whose leading term is $t^{v}G_p^{\ell}$, use the Artin word $F_p^{v}I_p^{v(p-1)/2-\ell}$, as in A230 and A43. For the quadratic contribution, at $p=7,17$ the field $K$ splits and $t$ is a uniformizer in each factor. At $p=5,43$ the field is ramified of degree two, and $t^{1/2}$ is a uniformizer since $r\sim-\tfrac14t^{-1/2}$. With $e$ the ramification index, the leading term $(t^{1/e})^v G_p^\ell$ in a quadratic completion therefore has Artin word

$$
F_p^{v}I_p^{\,e(v(p-1)/2-\ell)}.
\tag{IR3.1}
$$

Here $F_p$ fixes the selected uniformizer radicals, $I_p^e$ is the inertia generator for $K_w$, and the residue field in both cases is $\mathbb F_p$. Formula (IR3.1) uses the same tame sign as the rational word. All reciprocity maps may be inverted simultaneously without changing the order-two trace.

At $7,17$ use $r\sim-1$ for the first embedding, and $-r$ for the second. Fix a lift of $\tau=(1,0;2,1)$ with cyclotomic character $1\bmod32$. Its Kummer coordinates through the required phases can be taken as $(0,1,0,0,0,0)$ in the order $(2,\lambda^{-1},\mu,3,5,7)$, up to the translation steps explained below. The $\lambda^{-1},\mu$ phases are the first generator row of IR2a. In particular $k_\lambda(\tau)=1\bmod8$ at both split primes. In the split local word replace $g$ by $\tau^{-1}g\tau$ and the original local primitive $v_p$ by

$$
\rho(\tau)^{-1}\bigl(v_p+X(\tau)\bigr).
\tag{IR3.2}
$$

The cocycle law gives $X(\tau^{-1}g\tau)=\rho(\tau)^{-1}\bigl(X(g)+(\rho(g)-1)X(\tau)\bigr)$. Replace the offset of $\Lambda_{16}$ by that offset plus one, since the lift of $\tau$ multiplies it by $\zeta_{16}$ up to a sign. The same embedding transports the root offsets and (IR3.2).

Only $q_{3,v}(\operatorname{rec}_v(30))$ can contribute at $2,3$, because $\mu$ is a square there and each $q_{i,v}$ has order dividing two. The quadratic term at those places vanishes by the $32$nd power test in IR2.4. At $2$, $30$ has squareclass $-2$ with Hilbert pairings $(1,0,1)$ against $(-1,2,5)$. In the A146 generator order $(-1,0,0),(5,1,0),(1,2,0),(1,0,1)$ this is the sum of the first and fourth generators for the binary evaluation. Use the dyadic shear $2(c_2+85c_5)$ from the actual half-nome, which may be reduced with $85$ replaced by $21$ modulo $64$. At $3$, the word for $30$ is $F_3I_3$. At infinity all three arguments $y',30,\mu$ are positive. [CB76, actual dyadic pairing](../grh-comparison/55-actual-marked-evaluation-at-two.md) · [A210, dyadic frame](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md#3-cover-the-actual-local-frames-including-the-marked-sign-at-5)

## Marked root phases and the joint orientation

The leading terms at $7,17$ are $r\sim-1$ and $s\sim4t^{1/2}$. At $5,43$ they are $r\sim-\tfrac14t^{-1/2}$ and $s\sim\tfrac{i_t}{4}t^{-1/2}$, where $i_t=\omega_8^2$. Use A43's indicated leading term of $\Lambda_8$, including the chosen eighth-root factor in that definition. On $F_p,I_p$ impose the actual marked phases of both $\Lambda_8$ and $M_8$ by IR2a. At $5$ retain the A210 even offset for $\lambda^{-1}$ and the case-3 odd offset for $\mu$.

At $5,43$ the square root of $z$ is $i f_1(A_8)$ with leading term $i_g\Lambda_8^{-2}$, since $f_1(A_8)/f_0(A_8)\sim1$ and $\Lambda_8^{-2}=f_0(A_8)$. Here $i_g$ is the marked fourth root of unity expressed in the local orientation. To pin the fourth root $M_8^2=f_1(B_8)$, use the Tate parameter $\omega_8^{s_f}t^{-s_f/4}$ for $B_8$. Invert it to obtain a parameter of positive valuation. The ratio of the two invariant derivative factors for $B_8$ and $A_8$ has leading term $-\omega_8^{-s_f}t^{(s_f-1)/4}$. The ratio of their doubling numerators for $f_1$ and $f_0$ has leading term $\omega_8^{-2}$ for $s_f=1$ and $t^{1/2}$ for $s_f=3$, the latter using $-\mu\sim1/(16t)$. Dividing gives

$$
\frac{f_1(B_8)}{f_0(A_8)}\ \sim\
\begin{cases}
-\omega_8^{-1},&s_f=1,\\
\phantom{-}\omega_8^{-1},&s_f=3 .
\end{cases}
\tag{IR3.3}
$$

The signs in (IR3.3) pin the offset of $M_8$ modulo four. At $7,17$ retain both square-root signs of $z$ in the finite calculation, and require $M_8^4=s$ in the marked embedding. Thus the actual choice is among those computed. The final summed local contribution at each of these split rational places is constant over those choices.

The ramified places $5,43$ share an orientation constraint. Use the universal Tate curve with parameter $q=v^{32}$ over $\mathbb Z[\zeta_{32},1/2]((v))$. Its canonical $32$-torsion basis is $(\zeta_{32},v)$. The Weil pairing on this basis is a single odd power $\zeta_{32}^{\epsilon}$ by perfectness, and commutes with base change. Thus the local toric-first basis $(\omega_{32},t^{1/16})$ has pairing $\omega_{32}^{\epsilon}$ with the same exponent. In the fixed global marked basis write the pairing as $\zeta_{32}^{\,c}$ with a single odd $c$ independent of the place. The transition $B_0\operatorname{diag}(1,s_f)$ has determinant $-s_f$ at both places, so

$$
c=-\epsilon\,s_f o\bmod32.
\tag{IR3.4}
$$

Conjugating an embedding transports the bases and the root-of-unity identification together, so this is a constraint on the actual local data. The local computation below shows that only $s_f o=7,15\bmod16$ survive. They must be the same at $5$ and $43$. [Conrad, §2.5 (2.5.2) and proof of Lemma 4.2.4](https://math.stanford.edu/~conrad/papers/kmpaper.pdf)

## Converting the local primitives to the marked roots

Compute the IR2c primitive using arbitrary starting eighth roots of its basis units, except that the root of $-1$ is the marked $\zeta_{16}$. Write $K_a$ for a Kummer exponent with these starting roots. If the root of $a$ is changed by $\zeta_8^{n_a}$, then the required exponent is $K'_a=K_a+(\chi-1)n_a$. For an ordered cup tensor $a\otimes b$ put

$$
D(a\otimes b)=-n_aK_b+\chi K'_a n_b\pmod8.
\tag{IR3.5}
$$

This is bilinear in the unit exponent vectors. It is the exact change for the Steinberg primitive of IR2c. Indeed label the auxiliary roots by $h_j^8=1-\zeta_8^j a^{1/8}$ and $\prod_j h_j=b^{1/8}$. The shifted list is $h'_j=\zeta_8^{l_j}h_{j+n_a}$ with $\sum_j l_j=n_b$. For the root-action exponents $t_j$ of IR2c one has

$$
t'_j=t_{j+n_a}+\chi l_j-l_{\chi j+K'_a}.
$$

Consequently $\chi\sum_j j(t'_j-t_j)=-\chi n_a K_b+K'_a n_b$. Adding the change of $K_aK_b$ gives (IR3.5). In particular the weighted primitive is independent of changes to the factors $h_j$ with fixed product. For the symmetric tensor, the change of $K_aK_b$ is $D(a\otimes b+b\otimes a)$, by expansion and $\chi^2=1\bmod8$.

For $M(i)$ the full mod-$32$ primitive uses the sixteenth root. Its change is $2(1-\chi^{-1})n_i$ modulo $32$. In terms of (IR3.5) this is $4D(M(i))-16\chi_{v_i}n_2$, where $\chi_{v_i}=K_{v_i}\bmod2$. In fact the first term of $4D(M(i))$ is $-4n_i((\chi-1)/2+4\chi_2)$, equal to $2(1-\chi^{-1})n_i$, while the second term is $16\chi_{v_i}n_2$. Only the $M(8)$ coefficient in IR2c is odd, so the change of the complete primitive is

$$
4D\bigl((\mu z^4)\otimes\nu+4u\otimes42+4z\otimes(2z)\bigr)-16\chi_z n_2
\pmod{32}.
\tag{IR3.6}
$$

Use the actual offset of $\mu$ measured against $M_8$. This absorbs the offset of $17$ in the unit basis of IR2c. Thus $n_{\mu z^4}=n_\mu+4n_z$, $n_\nu=6n_2+4n_5-n_u$ and $n_{42}=n_2+n_3+n_7$. Only $n_z\bmod2$ is needed. Equations (IR3.5–6) transport the reference primitive pointwise to the marked roots before subtracting $t'v_w$.

The rational offsets beyond the necessary precisions can be omitted from this transport. In the A210 model the translation steps are $s_j=(2,4,4,1,1,1)$. For a change $m_j$ of root offset divisible by $s_j$, the Kummer coordinates change by $(\chi-1)m_j$. Conjugation by the translation gives $\beta\mapsto\beta+(\rho-1)W$ and $v_v\mapsto v_v+2W$, where $W=\sum_j(m_j/s_j)W_j$ and $W_j$ is the undoubled witness value on the $j$th A210 translation. This leaves both rational characters $q_{i,v}$ fixed. Over $K$, take the six unit changes with steps $(2,8,8,1,1,1)$. In the same order, (IR3.6) changes $F$ by

$$
16(B,B,0,C,B,C),\qquad B=b_g/2\bmod2,\qquad C=c_g/4\bmod2.
$$

This follows from $\kappa_8(\mu z^4)\equiv B\bmod2$ and $\chi_u=C$. The $\lambda^{-1}$ step of eight changes the eighth root of $u$ by a sign through $\Lambda_{16}$, and the step of eight on $\mu$ leaves $M_8$ fixed. These six changes equal $t'2W$ by the translation rows of $W[3]$ and the mod-$32$ expansion of $t'$ in IR2b. They therefore cancel in (IR2.8). Discarded translations in the lift of $\tau$ change (IR3.2) and the marked roots compatibly. This allows choices of the higher rational offsets while preserving the original summed Artin evaluation.

## Exact tame computation

For odd $p$, represent leading monomials as $t^\alpha H_p^\ell$ with rational $\alpha,\ell$ of two-power denominator, and $H_p$ a primitive generator of $\mathbb F_{p^2}$ with $H_p^{p+1}=G_p$. Multiplication adds the two exponents. The tame action of $F_p^vI_p^k$ takes the residue exponent to $p^v(\ell+k(p^2-1)\alpha)$ in the required finite root group. Since $p$ is odd, extraction of roots of two-power degree on principal units is unique. The leading root ratios therefore determine the exact prime-to-$p$ phase. The rational Kummer base coordinates are the tame residue logs and valuations for $2,\lambda,\mu,3,5,7$, with **both** entries of the $\lambda$ column negated for $\lambda^{-1}$ before adding any offsets. This retains the signed log of that radical in the A43 normalization.

To find the leading term of $y'$, use ordinary monomial addition for $1\pm r$ and $1\pm 5r/12$, with norms $\mu$ and $119/129$ to recover the other term when one leading sum cancels. For the Steinberg factors of IR2c use the following complete residue calculation. If $\zeta_8^j a^{1/8}$ has nonzero valuation, the leading term of $1-\zeta_8^j a^{1/8}$ is given by the smaller of the two valuations. If it is a unit with nonidentity residue, subtract in $\mathbb F_{p^{16}}$ and retain the two-primary part of the resulting unit logarithm. This field is obtained by adjoining an eighth root of $H_p$ to $\mathbb F_{p^2}$. Indeed $p^2\equiv1\bmod8$ and a primitive $8(p^2-1)$st root has degree eight over $\mathbb F_{p^2}$. If the residue of one factor is zero, all seven other residues are nonzero and their product is $8$. The leading term of the vanishing factor is then the leading term of $(1-a)/8$. These operations allow the auxiliary roots with their exact prescribed product to be used in (IR3.5). Projection of the unit logs to the two-primary group preserves all the required root-of-unity ratios.

At every finite place enumerate the two matrix frames and odd orientations modulo $32$. On the chosen generators impose the A210 quartic congruences, the eighth-root congruences of IR2a for both $\lambda^{-1}$ and $\mu$, and the marked leading phase tests above. For $p=2,3$ it suffices to enumerate offsets for $2,\lambda^{-1},\mu$ modulo $2,16,8$. For $p=5,7,17,43$ the actual leading $\sqrt2$, $\Lambda_8$, $s$ and (where imposed) $f_1(B_8)$ supply the corresponding root tests. The discarded rational offsets cancel as just proved. The actual global choices satisfy these necessary tests, so no independence of local frames or radical phases is required.

For each retained alternative solve $(\rho(g)-1)v_v=X(g)$ on the listed generators by exact diagonalization modulo $32$ and substitute the result in every equation. Use (IR3.1–2) for the quadratic summands, evaluate the 31-term IR2c primitive using the monomials above, and correct it by (IR3.6). Add the rational binary summands from IR2.9 using their tame or dyadic words. The checker verifies that the **sum** of the Artin contraction rows at each rational place lies in the row module of the stacked $\rho(g)-1$ system modulo $32$. Thus the local total does not depend on the choice of solution $v_v$. In the split case the check transports the row for the second prime of $K$ by $\rho(\tau)^{-1}$ before adding the rows.

The resulting grouped values include the sum of all places of $K$ above each rational place and both rational correction terms.

| Rational place | Retained cases | Total modulo $32$ |
|---|---:|---|
| $2$ | 128 | $16$ |
| $3$ | 128 | $16$ |
| $5$ | 32 for each orientation label | $26$ if $s_f o=7$, $10$ if $s_f o=15$ |
| $7$ | 64 | $28$ |
| $17$ | 128 | $16$ |
| $43$ | 32 for each orientation label | $26$ if $s_f o=7$, $10$ if $s_f o=15$ |
| $\infty$ | Positive arguments | $0$ |

By (IR3.4), the two conditional totals use the same label. The two possible sums are therefore $16+16+28+16+2\cdot26=128$ and $16+16+28+16+2\cdot10=96$. Both vanish modulo $32$. Equation (IR2.9) gives the claimed marked digit. The Weil pairing constraint is essential to this readout: the independent product of the local tables would also contain the value $16\bmod32$.

The earlier RA198 calculation corroborates the prescribed mod-four boundary vanishing and provides overlapping signed eighth-root formulas. At the publication refresh, A248 independently found the quadratic corestriction and the actual root of $\mu$. A249 gives a degree-$64$ ray class reduction and leaves the ray character calculation and local sum open. The computation here evaluates the mod-eight boundary by the explicit IR2c primitive; the accepted A43 mod-four lifting result is a separate input. [E27, RA198](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/checkpoints/CP-E27-exceptional-cup-correction-and-artin-audit.md) · [A46, A248–249](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d48f6a58e2f59fde8bd9d6f11161c08e2c260694/checkpoints/CP-A46-octic-projected-lift-and-order-four-boundary.md)

**Reproducibility.** Run `python3 -B computations/CP-IR03/check_artin.py` from the repository root with Python 3.12.14 and its standard library. The checker reconstructs the marked roots in the good reduction, checks the six discarded-offset contractions on all $16{,}384$ marked mod-$32$ matrices of $K$, verifies the local primitive and summed row-span equations for the retained alternatives, and prints the table and Weil-paired sums. The arithmetic proof uses the pinned actual Tate and fine-duality data. [Verifier](../../computations/CP-IR03/check_artin.py)
