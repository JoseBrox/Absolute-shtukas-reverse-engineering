# IR17 — Odd and real evaluation of the next-digit character

BN-05, F0.5c-A, on the fixed weight-four AT-1 fiber $E_{96/215}$ at coefficient prime two. Let $Y$ be an integral lift with pointwise reduction $y_8^*$, as in IR15 and IR16. Subtract the five projected references of IR16 modulo $64$ and divide each difference by $32$. Denote the resulting global binary characters by $(\alpha_0,\alpha_4,\alpha_\Sigma,\delta_1,\delta_3)$ in projection order $(P_0,P_4,P_\Sigma,P_1,P_3)$. These names refer to the current differences at precision $64$. [IR15](16-strict-119.md) · [IR16](17-projected-lift.md)

**Odd and real evaluation on the pinned arithmetic inputs.** The binary functional

$$
\mathcal L=(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2
\tag{IR17o.1}
$$

equals one. Here the Hilbert symbol is additive and uses the squareclass of each character. The proof uses the odd and real local projections and their common Weil pairing orientation. The conversion of this result into the normalized dyadic marked evaluation uses the separate dyadic calculation.

## 1. The local mask for the global functional

Use the ordered rational squareclass basis $(-1,2,3,5,7,17,43)$ for each of the five characters. For $p$ odd, let $F,I$ be the actual tame Frobenius and inertia in the toric-first Tate frame, with $FI=I^pF$. Their elliptic matrices in that frame are $\operatorname{diag}(p,1)$ and $(1,2;0,1)$. For a rational squareclass $u$, write its leading term in the marked cusp parameter $t_p$ as $t_p^vG_p^l$, where $G_p$ generates the residue units. The two character bits in this order are $(l\bmod2,v\bmod2)$. At infinity the bit is the sign bit of $u$. This convention is the one used in IR1; in particular the unit residue in the Frobenius coordinate is calculated relative to the marked parameter $t_p$, not to $p$. [IR1](01-marked-normalization.md) · [IR3](04-local-artin-evaluation.md#local-words-and-transported-frames)

The following masks act on the five characters at each generator. The bit of weight one is $P_0$, followed by $P_4,P_\Sigma,P_1,P_3$.

| Place | Mask on $F$ or conjugation | Mask on $I$ |
|---|---:|---:|
| $3$ | $10$ | $11$ |
| $5$ | $12$ | $4$ |
| $7$ | $6$ | $4$ |
| $17$ | $6$ | $0$ |
| $43$ | $11$ | $11$ |
| $\infty$ | $2$ | |

As a functional on the $35$ ordered basis bits, the sum of these masked evaluations has the following rows, read in the squareclass order above:

$$
(1101100),\quad(0000000),\quad(1110101),\quad(0111001),\quad(0000000).
\tag{IR17o.2}
$$

Indeed, for each basis column, take the indicated rational tame bits at the five primes and the real sign bit, then contract by the masks in that column's projection slot. The first, third and fourth rows are exactly the Hilbert pairings against $-10,-5,10$ by the rational dyadic Hilbert formula. This proves equality with (IR17o.1) on the full squareclass space, including on the actual five characters. [CB76](../grh-comparison/55-actual-marked-evaluation-at-two.md) · [IR1 verifier](../../computations/CP-IR01/check_a45.py)

## 2. Local projected evaluations at precision $64$

At each odd $p$ use the two frames $B_0\operatorname{diag}(1,s_f)$ with $s_f=1,3$, using the actual inverse-image description of the marked image as in IR3. Here $B_0$ is the swap at $3$, $(0,1;1,-1)$ at $5,43$, and the identity at $7,17$. Conjugate the toric matrices by $B^{-1}gB$, and normalize the lower-right entry to be $1\bmod4$ by a scalar sign. The sign does not change the weight-four dual action. The wild inertia has trivial action on the coefficient and gives no homomorphism to a finite $2$-group, so the tame relation applies to these cocycle evaluations. At infinity use the marked real eigenbasis and the conjugation matrix $(-1,0;0,1)$. [A210, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md#3-cover-the-actual-local-frames-including-the-marked-sign-at-5) · [CB77](../grh-comparison/56-division-field-and-primal-lifting.md)

For fixed $p,s_f$, put $v_F=Y(F)$, $v_I=Y(I)$ and solve the following necessary system for the column values modulo $1024$:

$$
(1-D_I^p)v_F+\left(D_F-\sum_{k=0}^{p-1}D_I^k\right)v_I=0,
\qquad
v_g\equiv y_8^*(g)\pmod8,\qquad
P_i v_g\equiv (P_iY)(g)\pmod{32}.
\tag{IR17o.3}
$$

At infinity the first equation is $(1+D_g)v_g=0$. The rightmost entries are the prescribed lower projections (IR16.4). The middle congruences use the full pointwise reference (IR16.3). The system is put over $\mathbb Z/1024$ by multiplying the mod-eight rows by $128$ and the mod-$32$ rows by $32$. The checker diagonalizes it, solves, and substitutes a particular solution in every equation. Since the actual integral lift gives a solution, computing on this necessary system retains the actual arithmetic case.

To test independence of the particular solution, take the same homogeneous relation and impose $v_g=0\bmod8$. For each generator and each projection impose $P_i v_g=32x_{g,i}\bmod64$ with binary variable $x_{g,i}$. Multiply this last equation by $16$ to put it over $\mathbb Z/1024$, so the variable contributes $512x_{g,i}$ to the right side. After diagonalization a row of exact divisor $1024$ supplies its left-transformed binary equation on the $x_{g,i}$. Rows with smaller divisor give no extra condition, because their right sides are already divisible by $512$. Thus the binary solution space describes every possible difference of projected values of two solutions of (IR17o.3). For each odd prime both frames give $32$ binary solutions and the two spaces coincide; at infinity there are four patterns in the five bits. The listed mask annihilates each of these homogeneous spaces. Hence the masked projection difference at each place can be computed by subtracting the IR16 reference from any particular solution of (IR17o.3) and dividing by $32$ in that projection.

## 3. Leading roots in the transported odd frames

Use the exact leading tame monomials $t_p^v H_p^l$ of IR3, with $H_p^{p+1}=G_p$ and $H_p$ primitive in $\mathbf F_{p^2}^\times$. Write $\omega_n$ for the untransported tame root of unity, and $o$ for the odd orientation modulo $32$ with $\omega_{32}=\zeta_{32}^{\,o}$ in the transported embedding. The marked square root $\sqrt2_g$ and fourth root $i_g$ use the latter identification. For odd $p$, taking roots of two-power degree on principal units is unique. The leading root ratios, with the signed cusp parameter from A43, therefore determine the required finite phases. [A43, §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md#3-four-place-artin-evaluation) · [IR3 tame conventions](04-local-artin-evaluation.md#exact-tame-computation)

Put $\xi=\Lambda_8^{-1}$, $x_*=\xi^2=f_0(A_8)$, $s=x(B_4)-1$, $y=f_1(B_8)$ and $h=i_g f_1(A_8)$. The IR2a numerator for $V$ can be written as $X_1(B_{16})+b_1/X_1(B_{16})-2X_1(B_8)$, since $2X_1(B_8)+a_1=(1+y)^4$. We use $X=x-1$, $X_1=(X-s)^2/X$, $b_1=4s(1+s)^2$ of IR2a. In the following comparisons $\sim$ denotes an equality of leading tame terms. [IR2a](02-quadratic-transfer.md#ir2a-transfer-of-the-a244-reference-cocycle)

At $7,17$, $r\sim-1$ and $s\sim4t_p^{1/2}$. The toric point $A_8$ has parameter $\omega_8$ and in the degenerating Legendre chart $X(A_8)\sim4\omega_8/(1-\omega_8)^2$. Thus the leading ratio $f_1(A_8)/f_0(A_8)$ is $X(A_8)/(X(A_8)+2)=\omega_8+\omega_8^{-1}$ at the cusp, so $h\sim i_g x_*(\omega_8+\omega_8^{-1})$. For $B_8,B_{16}$ the leading terms of $X$ are $4t_p^{s_f/4},4t_p^{s_f/8}$ from their Tate parameters. In either frame $X_1(B_8)\sim4t_p^{1/4}$, and $y=X_1(B_8)/(2(1+s))\sim2t_p^{1/4}$. For $s_f=1$ the leading term of the numerator for $V$ is $X_1(B_{16})$; for $s_f=3$ it is $b_1/X_1(B_{16})$. Both leading terms are $4t_p^{1/8}$ and the denominator is $2$ to leading order, so $V\sim2t_p^{1/8}$. The ratio of numerators for $f_0(B_8)/f_1(B_8)$ is $(2X+X^2+\mu)/(X^2-\mu)$ with $\mu\sim16t_p$. This gives $f_0(B_8)\sim+1$ for $s_f=1$ and $f_0(B_8)\sim-1$ for $s_f=3$. Hence $M_8=V/(\sqrt2_g f_0(B_8))$ has leading term $\pm2t_p^{1/8}/\sqrt2_g$ with precisely these signs.

At $5,43$, $r\sim-\frac14t_p^{-1/2}$ and $s\sim\frac{i_t}{4}t_p^{-1/2}$ with $i_t=\omega_8^2$. The leading term of $h$ is $i_g x_*$ by the derivative ratio in IR3. Write $\epsilon=1$ for $s_f=1$ and $\epsilon=-1$ for $s_f=3$. From (IR3.3) the leading term of $y$ is $-\epsilon\omega_8^{-1}x_*$. The inverse Tate parameter of $B_{16}$ is $\omega_{16}^{-s_f}t_p^{s_f/8}$, so

$$
U_1=-\tfrac14\omega_{16}^{-s_f} t_p^{s_f/8-1}\sim X(B_{16})\sim X_1(B_{16}).
$$

Here the last equality uses $v_p(X(B_{16}))<v_p(s)$. Since $b_1\sim4s^3$, the leading numerator for $V$ is $U_1$ when $s_f=1$ and $4s^3/U_1$ when $s_f=3$. The omitted $2X_1(B_8)$ has valuation $-3/4$, strictly between the two displayed valuations. The denominator of $V$ has leading term $2y^2$. Also $f_0(B_8)\sim\epsilon y$: in $(2X+X^2+\mu)/(X^2-\mu)$ the $X^2$ terms dominate for $s_f=1$, and the $\mu,-\mu$ terms dominate for $s_f=3$. This fixes the leading term of the marked $M_8=V/(\sqrt2_g f_0(B_8))$ in both frames.

At $3$ the unit $\mu$ has residue one, and its marked eighth-root exponent is zero on both local generators. The distinguished principal eighth root is fixed locally and has leading term one. An eighth-root phase shift that preserves the zero exponent on $F$ has offset $0$ or $4$, because $\chi(F)=3$. Thus $M_8$ has leading term $\pm1$, and $s=M_8^4\sim1$. Either sign of $h\sim\pm1$ can be used. Replacing $h$ by $-h$ also negates $h'=s/h$; in the two quartic roots with fixed product this changes the $J$ exponent by $2(C+A)$ modulo four. The character $C+A=\chi_{-\lambda}$ has values $(1,1)$ at $3$, and both generators use the $P_1$ slot. Therefore this ambiguity cancels in the mask. Replacing $M_8$ by $-M_8$ changes $m=\kappa_{16}(\mu)$ by at most $8$ on the two generators and does not change $-4m^2\bmod64$, while $M_8^2$ is unchanged. The sum projection is absent from the $3$ mask.

## 4. Norm signs, Steinberg phase, and the total

For the target-indexed quartic root at $1-r$, take any $h^{1/2}$ and then use $M_8^2/h^{1/2}$ for the root at $1+r$. The product is the prescribed one in IR16. Reversing the sign of the first also reverses the second and leaves the target-indexed exponent $J$ unchanged. Likewise choose a square root of $M_8$ to read $m=\kappa_{16}(\mu)$; the two choices differ by a sign and give the same Kummer ratio.

For the norm signs take $\sqrt{25585}=215s$ and $\sqrt{-714}=215i_g r s/4$. For $160+215s$ choose a square root and choose the root of its conjugate by imposing product $\sqrt{15}$. For $6+215i_g r s/4$ impose the product $5\sqrt{30}$, where $\sqrt{30}=\sqrt2_g\sqrt{15}$. The leading term of a cancelled sum is recovered from its norm divided by the noncancelling conjugate. Use the positive-sign label in each expression $160+\sqrt{25585}$ and $6+\sqrt{-714}$ as target. On each generator, the target-indexed sign is the ratio of the transported square root to the fixed one, using the other root if that generator switches the labels. Switching the target globally adds $\chi_{15}$ or $\chi_{30}$ to the corresponding reference sign. These changes do not affect (IR17o.1), since $P_4$ is absent there and $(30,-5)_2=0$. Changing the sign of $\sqrt{15}$ adds $B$ to $h_{15}$ and $\vartheta=\chi_{-714}$ to $h_{30}$. The masked sum of these two changes is zero separately at each place, by the tame bits of $\mu,-714$ in the two slots $P_4,P_\Sigma$. Thus the arbitrary local choice of this sign is immaterial. [A239 norm arithmetic](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/checkpoints/CP-A43-exact-prescribed-boundary-zero.md) · [IR16 norm signs](17-projected-lift.md#2-four-coordinate-projections)

Retain the alternatives with $M_8^2=y$, where the fourth-root phase above specifies $y$, and $M_8^4=s$, and with the marked congruences for $\kappa_8(\lambda^{-1})$, $m\bmod8$ and $J\bmod2$ on the two generators. For every used $P_\Sigma$ slot evaluate $S_8$ by the IR3 residue-product construction with the actual $\xi,M_8$. This construction uses auxiliary roots with product $M_8$; changing those roots with product fixed does not change the primitive. Its value modulo four agrees with (IR16.14) on every retained generator. In the $P_\Sigma$ reference one may use the equivalent formula

$$
8\left(\frac{3m^2-m}{2}+3S_8+2J-2B+4(jB+j+h_{30})\right),
$$

since $4\Psi=2(J+S_8-B)\bmod8$. None of the masks uses $P_3$. At infinity the only selected row is $P_4$. Its projected value is zero by $(1+D_g)v_g=0$ at the working precision. Here $B=j=0$, $m$ is zero modulo eight, and both norm factors $160\pm\sqrt{25585}$ are positive, so $h_{15}=0$ and the reference $P_4^*$ is also zero.

The local totals from (IR17o.3) after subtracting references, dividing by $32$ and applying the masks are:

| Place | Retained cases | Masked total in $\mathbb F_2$ |
|---|---:|---|
| $3$ | $32$ | $1$ |
| $5$ | $4$ per label | $1$ at $s_f o=7$, $0$ at $s_f o=15$ |
| $7$ | $4$ per label | $0$ at $s_f o=1$, $1$ at $s_f o=9$ |
| $17$ | $4$ per label | $0$ at both labels $1,9$ |
| $43$ | $4$ per label | $0$ at both labels $7,15$ |
| $\infty$ | one real generator | $0$ |

The labels are read modulo $16$. To combine the rows at $5$ and $7$, apply the universal Tate Weil pairing comparison of IR3. The global marked pairing exponent is $\epsilon_0\det(B_0)s_f o$ with one fixed odd universal exponent $\epsilon_0$. The determinants at $5$ and $7$ are $-1$ and $+1$, so their labels are negatives modulo $16$. The label pairs are therefore $(7,9)$ or $(15,1)$. In the first pair the two local bits are both one, and in the second they are both zero. They add to zero in either case. Combining with the other four local rows and (IR17o.2) gives $\mathcal L=1$. [IR3.4 and the Tate pairing convention](04-local-artin-evaluation.md#marked-root-phases-and-the-joint-orientation)

**Reproducibility.** Run `python3 -B computations/CP-IR17/check_odd.py` from the repository root with Python 3.12.14 and the standard library. The checker uses the marked good-reduction phase computation of IR16, the IR1 local frame and squareclass arithmetic, and the IR3 tame field operations. It verifies the masked identity on the ordered squareclass basis, the homogeneous annihilation and particular solutions, the retained root phases, and the Weil-compatible sums.
