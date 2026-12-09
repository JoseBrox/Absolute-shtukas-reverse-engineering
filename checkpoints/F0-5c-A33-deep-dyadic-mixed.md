# Exact mixed dyadic orders at contacts divisible by eight

**A169.** Continuation of A-017 at main `6dc5482bccb8d4d33c7baf922f5de291d8227606` after CP-A32.

Let $q=t^2$, $t=(-1)^\delta 2^d5^v$, $v\in\mathbb Z_2^\times$, and let $a=v_2(d)\ge3$, $n=v_2(k)\ge d+a-2$. Write $\epsilon_k=1$ if $k$ is a power of two and zero otherwise. In the actual free cohomology image of the A136/A146 Tate coefficient,
$$
 c_{\rm pl}=1,\qquad b'_{\rm mix}=a-2+\epsilon_k.
$$
In the original marking,
$$
 s=d+2,\qquad w_2=d+3,\qquad
 b_{\rm mix}=a-1+\epsilon_k,\qquad
 w_3=d+a+2+\epsilon_k .
$$
Thus the gain $b_{\rm mix}-b$ over the original single-relation quotient, where $b=1$, is unbounded on this family.

## Cocycles and required precision

Let $T=\operatorname{Sym}^k H_q(1)$, $b_j=e_0^{k-j}e_1^j$, and $\Lambda$ be the free image of $H^1(\mathbb Q_2,T)$ in rational cohomology. Write $Z'=c'_k+2A$ in the A146 normalization and $H'=X^*-\rho Z'$, $v_2(\rho)=d+2$. A136 gives $s'=\operatorname{ord}H'=d-1$ and $b'=0$, since $d\le n+2$ in this squareclass. Put $c=c_t, z=v c_5=c-d c_2-\delta(\chi-1)/2$. The A146 generators in coordinates $(\chi,c_2,c)$ are
$$
 S=(-1,0,0),\quad F=(5,1,0),\quad U=(1,2,0),\quad D=(1,0,1).
$$
Here $S,F$ act diagonally by $\chi^{j+1}$, $U$ acts identically and $D$ translates $e_0\mapsto e_0+2e_1$. Their $z$-values are $\delta,-d-2\delta,-2d,1$. The change to these generators is valid since $v$ is a unit. The extension to nonintegral exponents follows by compatible continuous powering in the principal units, or by integer approximation in each finite radical tower.

Let $N=d+a-1\le n+1$, $M=2^{a+1}$, $R_*=\rho/2^{d-2}\in16\mathbb Z_2^\times$. Put $L_\pm=\log(1\mp t)/\log(5)$ and
$$
 h=\frac{L_+ b_0-L_-(e_0+e_1)^k}{2^{d-2}v}.
$$
In the following equations representatives may be changed by coboundaries. The norm and coefficient formulas of A113, A140, A141, A146 and A152 give
$$
 H'\equiv 2^{d-2}(z h-R_*c_2 b_k)\pmod {2^N},
 \qquad Z'\equiv c_2 b_k\pmod M,\qquad
 \eta\equiv c b_0+u c_2 b_k\pmod {2^a},
 \qquad v_2(u)=1 .
$$
Here $u$ is the actual coefficient of $c'_k$ in $\beta C$; its odd factor will cancel in the solution. To justify the greater precision, the A113 root polynomials are unchanged by a root-index shift of 2 modulo $2^{n+1}$, since $v_2\binom{k}{i}+i\ge n+1$ for $i\ge1$. Their remaining vector is invariant at this precision (including the $k$-th cyclotomic factor). Projection and the Kummer norm therefore replace each positive row of index $l$ by its invariant vector times the Kummer class of $1\mp t^l$, which has log-base-5 depth $ld-2$. Higher odd $l\ge3$ in $X^*$ vanish since $3d-2\ge N$. For $Z'$ the even positive rows are multiplied by 2, the other moving coefficients by $2^{k+1}$ (A152), and the odd-label cyclotomic weights are constant at precision $M$, with norm 2. In $\eta=R+\beta C+\beta\sum A_i$, the nonconstant terms after $R,\beta C$ are integral multiples of the normalized positive rows (A141/A146), so their depth is at least $d-2\ge a$. For the reference $R$, its coordinates are $2^j\binom{k}{j}c^{j+1}/(j+1)$; the $j>0$ coefficients have valuation at least $n+j-v_2(j)-v_2(j+1)\ge n$. This proves the claimed reduction. These precision estimates retain the $R_*$-correction in $H'$ for large $a$.

The coefficient $h_0$ has valuation one by $v_2(\log((1-t)/(1+t)))=d+1$; $h_k$ is odd. For $j>0$, $h_j$ is a fixed odd unit times $\binom{k}{j}$. Thus the support of $h\bmod M$ lies on multiples of $M$: otherwise $v_2(j)\le a$ and $v_2\binom{k}{j}\ge n-a\ge a+1$. Also $(D-1)h\equiv0\pmod{2M}$, applying the shift-of-2 estimate to each of its pure powers with integral scalar coefficients.

## Solving the simultaneous congruences

For any power $4\le J\le M$ of two, consider
$$
 (g-1)x\equiv C c_2(g)b_k+A c(g)b_0-m z(g)h\pmod{JT},\qquad x\in T[1/2].
$$
Such a rational witness on the generators is exactly the divisibility test in the free image (A132). A sufficient pair of conditions is
$$
 A-mh_0=0\pmod J,\qquad C\mathbf 1_{j=k}+dm h_j=0\pmod J\quad(0\le j\le k). \tag{1}
$$
The first condition is necessary by the top row at $D$. The second is necessary for every $j\equiv0\pmod M$: the $S$-row gives $x_j=m\delta h_j/2\bmod (J/2)\mathbb Z_2$, and $5^{j+1}\equiv5\pmod{2J}$ gives (1) at $F$.

For sufficiency start with $x=m\delta h/2$. At $S,F$ this works by (1), the support condition, and $(5^{j+1}-1)/2\equiv2\bmod J$ on the support. At $U$ the required value is twice the second congruence in (1). At $D$ the remaining vector is $r=A b_0-mh\bmod J$; its top vanishes, and it is supported on positive multiples of $M$. For each such $j$ add $r_j b_{j-1}/(2q_j)$ to $x$, where $q_j=k-j+1\equiv1\pmod M$, using any integral lift of $r_j$. This leaves $S,F,U$ unchanged modulo $J$, since $2J\mid 5^j-1$. The first term of its $D$-coboundary is $r_j b_j$; each later coefficient is
$$
 r_j\, 2^{i-1}\binom{q_j-1}{i-1}/i,\qquad 2\le i\le q_j.
$$
If $q_j>1$, its valuation is at least $v_2(M)+i-1-v_2(i-1)-v_2(i)\ge v_2(M)$, using $(i-1)\binom{q_j-1}{i-1}=(q_j-1)\binom{q_j-2}{i-2}$. For $q_j=1$ there are no later coefficients. Thus the rational coboundary is integral and supplies the claimed witness.

## Plane and mixed divisibility

The plane test for $e=1,2$ is $2^{s'}\eta-mH'\in2^{s'+e}\Lambda$. Divide the cocycle congruence by $2^{d-2}$ and use (1) with
$$
 J=2^{e+1},\quad A=2,\quad C=2u+mR_* .
$$
For $e=1$ take odd $m$ satisfying $mh_0\equiv2\bmod4$; all second congruences vanish. For $e=2$ the bottom congruence fails since $2u\equiv4\bmod8$, while $R_*,d\equiv0\bmod8$. Thus $c_{\rm pl}=1$.

Write $Q=\Lambda/H'_{\rm sat}$ and $y=\bar\eta/2\in Q$, which is now primitive. The vector $\bar Z'$ is also primitive since $b'=0$ and the valuation-zero sublattice is saturated. A mixed order at least $t_0\ge1$ means $\bar Z'-l y\in2^{t_0}Q$ for an odd $l\in\mathbb Z_2$. Valuation of this vector gives $t_0\le a-1$, since $v(y)=d/2$. Clearing the two denominators in $Q$, membership becomes
$$
 2^{s'+1}Z'-2^{s'}l\eta-mH'\in2^{s'+1+t_0}\Lambda .
$$
Every coefficient $m\in\mathbb Z_2$ allowed by this test gives the stated membership on projection; conversely divide first by the primitive generator $H'/2^{s'}$ in a splitting of $\Lambda$. After division of representatives by $2^{d-2}$, equation (1) has
$$
 J=2^{t_0+2},\quad A=-2l,\quad C=4-2lu+mR_* .
$$
Write $H_0=h_0/2\in\mathbb Z_2^\times$. When $J\mid d$ choose odd $m$ such that $4+m(2H_0u+R_*)=0\bmod J$, and take $l=-mH_0$. Such $m$ exists since $(2H_0u+R_*)/4$ is odd. This solves (1) for every $t_0\le a-2$.

At the last possible level $t_0=a-1$, $J=M$. If $k$ is a power of two, all $h_j$ except $h_k$ are even, including $h_0$; this follows from $(1+x)^k=1+x^k$ in characteristic two. Replace the bracket in the preceding choice by $2H_0u+R_*+d h_k$, whose valuation is still two since $8\mid d$. All of (1) follows. If $k$ is not a power of two, choose an interior binary digit $j=2^i$ of $k$. Then $M\mid j$ and $h_j$ is odd. The necessary top condition forces $m$ odd as $l$ is odd; the necessary interior condition demands $dm h_j\equiv0\bmod M$, a contradiction. This proves both orders, and A146.2 restores the original marked scalars. The argument uses the actual radical cocycles under the indicated high-weight condition; it leaves the smaller $n$ range open.

## Reproducible finite checks

Run `python3 computations/A33/check_deep_dyadic_mixed.py` from the repository root. The script computes the logarithms by bit lifting and the pure-power coefficients by independent sparse polynomial exponentiation. It uses the original four monomial matrices to verify every positive rational witness. It exhausts the top-row and exact diagonal-row obstructions over all coefficient residues for every failure. At depths 8, 16, 24, 32 and 64, at the limiting weights with odd part 1, 3 or 5, it checked 636 simultaneous witnesses and 300 obstructions on 180 reduced inputs. The tests vary both signs, the odd exponent, and three choices of the two unit multiples in the norm reduction. They check the reduced arithmetic uniformly sampled from the geometrically allowed coefficient valuations. The inference from the full local lattice uses the norm and comparison arguments above.
