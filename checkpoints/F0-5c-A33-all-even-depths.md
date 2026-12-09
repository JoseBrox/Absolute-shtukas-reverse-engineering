# The intervening unit exponents and the complete high-weight dyadic table

Assume $a=v_2(d)\ge3$, $n=v_2(k)\ge d+a-2$ and $t=(-1)^\delta 2^d5^v$, $v\in\mathbb Z_2$. In the range $1\le e=v_2(v)<a$, write $\epsilon=1$ for powers of two $k$ and zero otherwise. The orders are
$$
 s'=d-1,\qquad b'=0,\qquad c_{\rm pl}=1,\qquad b'_{\rm mix}=a-2+\epsilon.
$$
The boundary case and the complete high-weight table for every even depth follow below.

## Radical coordinates and the common congruence

It remains to prove the intervening range. Put $d'=d/2^e$, $v'=v/2^e$, $\tilde c=d'c_2+v'c_5$, $z=v'c_5=\tilde c-d'c_2$. On the integral basis $f=e_0-\delta e_1$, $b_j=f^{k-j}e_1^j$ with its common Tate twist, the coefficient translation is $2^{e+1}\tilde c$. The actual A146 generators in coordinates $(\chi,c_2,\tilde c)$ can be chosen to be
$$
 S=(-1,0,0),\quad F=(5,1,0),\quad U=(1,2,0),\quad D_5=(1,0,1).
$$
Indeed $v'$ is a unit and the only restriction on the original joint radical coordinates is the A146 parity of $c_2$. At $S,F$ the action is diagonal; $U$ is the identity; $D_5$ translates $f$ by $2^{e+1}e_1$. Put $M=2^{a+1}$, $\mathcal U=(f+\delta e_1)^k$, $\mathcal V=(f+(\delta+1)e_1)^k$, and
$$
 h=\frac{\log_5(1-t)\mathcal U-\log_5(1+t)\mathcal V}{2^{d-2}v'},\qquad R_*=\rho/2^{d-2}.
$$
The norm estimates in the odd-exponent proof, before taking generators, apply unchanged at precision $N=d+a-1\le n+1$. They give the integral class $\widetilde H=H'/2^{d-2}$ and
$$
 \widetilde H\equiv z h-R_*c_2 b_k\pmod M,\qquad
 Z'\equiv c_2 b_k\pmod M,\qquad
 \eta\equiv 2^e\tilde c\,\mathcal U+u c_2 b_k\pmod {2^a},
$$
where $v_2(R_*)=4$, $v_2(u)=1$. For the last reduction the reference has only $c_t e_0^k$ left, and $c_t=2^e\tilde c+\delta(\chi-1)/2$. The sign summand is the rational coboundary of $\delta e_0^k/2$ at this precision since shifting $e_0$ by twice the radical coordinate changes a $k$-th power only modulo $2^{n+1}$.

The top coefficient of $h$ has order one; the bottom is odd. Modulo 2 its positive-index coefficients are $\binom{k}{j}$, since exactly one of $\delta,\delta+1$ is odd. Both $h$ and $\mathcal U$ modulo $M$ are supported on indices divisible by $2^{a+e}$: for positive $j$ outside this support threshold, $v_2\binom{k}{j}\ge n-a-e+1\ge a+1$. Here $d-2\ge a+e$ for $a\ge3$ and $e<a$.

For a power of two $2\le J\le M$, solve
$$
 (g-1)x=Cc_2(g)b_k+A\tilde c(g)\mathcal U-m z(g)h\pmod {JT}.
$$
The following conditions are sufficient:
$$
 A-mh_0=0\pmod J,\qquad C\mathbf1_{j=k}+d'mh_j=0\pmod J\quad(0\le j\le k). \tag{1}
$$
The first is necessary by the top $D_5$-row and the second is necessary for every even $j$: $S$ forces $2x_j\in J\mathbb Z_2$ and the even-row $F$ multiplier $5^{j+1}-1$ is divisible by four. To show sufficiency only $D_5$ needs a witness, since $U$ demands twice the second congruence and $S,F$ have zero target under (1). For $r=A\mathcal U-mh\bmod J$ and each $r_j\ne0$, $j>0$, set $q_j=k-j+1$ and add $r_jb_{j-1}/(2^{e+1}q_j)$ to $x$. This has zero $S,U$ coboundaries. Its $F$-coboundary vanishes modulo $J$ because $v_2(5^j-1)\ge a+e+2$. At $D_5$ the first coefficient is $r_j$ in row $j$. For steps $i\ge2$ the error is $r_j2^{(e+1)(i-1)}\binom{q_j-1}{i-1}/i$, divisible by $J$: if such a step occurs, $M\mid q_j-1$, and $i-1\ge v_2(i-1)+v_2(i)$. All rational witnesses have integral coboundary and (1) is the A132 free-image test.

## Computing the orders

For $\widetilde H$, take $A=0$, $m=-1$, $C=-R_*$. Conditions (1) hold modulo two because $d'$ is even and $h_0$ is even. The top condition fails modulo four since $v_2(h_0)=1$. Hence $s'=d-1$. Quotient divisibility of $Z'$ by two would require $2Z'-m\widetilde H$ divisible by four, i.e. (1) with $A=0$, $C=2+mR_*$. The top requires $m$ even, and then the bottom fails. This gives $b'=0$.

For plane divisibility by $2^c$, the test is $2\eta-m\widetilde H$ modulo $J=2^{c+1}$. In (1) use $A=2^{e+1}$, $C=2u+mR_*$. Write $H_0=h_0/2$, an odd unit. At $J=4$ take $m=2^e/H_0$; then $d'm$ has valuation $a$ and (1) holds. At $J=8$ the necessary top condition implies $m\equiv 2^e/H_0\bmod4$, hence $8\mid d'm$ since $d'$ is even and $8\mid d$. The bottom contradicts $v_2(2u)=2$. Thus $c_{\rm pl}=1$.

After killing $H'_{\rm sat}$ both $Z'$ and $\eta/2$ in this quotient are primitive. As in the odd-exponent proof mixed order $\ge t_0>0$ is equivalent to an odd scalar $l$ and some $m$ with $4Z'-2l\eta-m\widetilde H$ divisible by $J=2^{t_0+2}$; valuation bounds $t_0\le a-1$. Thus $A=-2^{e+1}l$, $C=4-2lu+mR_*$. Choose $m=-2^e l/H_0$ to satisfy the first equation. If $J\mid d$, choose odd $l$ solving
$$
 4-l(2u+2^e R_*/H_0)=0\bmod J .
$$
The parenthesis has exact order two and $d'm$ is divisible by $J$, so every $t_0\le a-2$ works. At the final level $J=M$, for a power-of-two weight all $h_j$ outside the bottom are even, including $h_0$. Add $d h_k/H_0$ to the parenthesis in the choice of $l$; the exact order two persists, and (1) follows. For a nonpower, the necessary top equation at $M$ forces $m=-2^e l/H_0\bmod 2^a$, hence $v_2(m)=e$. An interior binary digit gives an even row $j$ with $h_j$ odd. Then $v_2(d'mh_j)=a$ violates the necessary interior equation modulo $M$. The asserted orders and the original scales follow.

## The $4\bmod8$ boundary and every even contact depth

If $a=2$, the sole intervening case is $e=1$. Assume $n\ge d+1$ just as in A32's $a=2$ odd-exponent theorem. All the above norm estimates and (1) hold with $M=8$: the raw precision needed is $d+1\le n+1$, and $n\ge5=2a+e$ supplies the support bound. The same primitivity proofs give $s'=d-1$, $b'=0$. Plane divisibility modulo $J=4$ again holds. At $J=8$ the top equation requires $m\equiv2/H_0\bmod4$, hence $d'm\equiv4\bmod8$. Also $2u+mR_*\equiv4\bmod8$. Thus (1) holds exactly for powers of two $k$: the bottom is odd and all other $h_j$ must be even. In the nonpower case an even interior binary-digit index gives a necessary obstruction. The valuation bound $c_{\rm pl}\le2$ now gives $c_{\rm pl}=1+\epsilon$. If $\epsilon=1$, the primitive image of $\eta/4$ has unit valuation and splits its row, giving $b'_{\rm mix}=b'=0$. If $\epsilon=0$, a positive mixed test would have $t_0=1$, $J=8$ and $l$ odd. The top equation then gives $m\equiv-2l/H_0\bmod4$, so the same interior obstruction rules it out. Thus $b'_{\rm mix}=0$ in both cases.

Together with the A32 depth-two and $a=1$ theorems, the results now classify **every positive even $d$ and every $v\in\mathbb Z_2$** at the following sufficient weight thresholds: $n\ge d$ if $a=1$, $n\ge d+1$ if $a=2$, and $n\ge d+a-2$ if $a\ge3$. At $d=2$ this covers every admissible $4\mid k$. In the table $B=\min(n+1-a,v_2(A_d(v)-v/d)+\epsilon)$ is needed only in the first row.

| condition | $s$ | $b$ | $b_{\rm mix}$ | $w_2$ | $w_3$ |
|---|---:|---:|---:|---:|---:|
| $v\in d\mathbb Z_2$, all $a$ | $d+1$ | $1+B$ | $1+\max(B,a-1)$ | $d+1+\min(a,1+B)$ | $d+2+a+B$ |
| $v\notin d\mathbb Z_2$, $a=1$ | $d+2$ | $1$ | $1+\epsilon$ | $d+2$ | $d+3+\epsilon$ |
| $v\notin d\mathbb Z_2$, $a=2$ | $d+2$ | $1$ | $1$ | $d+3+\epsilon$ | $d+4+\epsilon$ |
| $v\notin d\mathbb Z_2$, $a\ge3$ | $d+2$ | $1$ | $a-1+\epsilon$ | $d+3$ | $d+a+2+\epsilon$ |

The first row at $d=2$ is A32 §§2.1–2.3. The second row is A32's odd-exponent theorem. In the third row its odd-exponent part is A32's modulo-eight classification. The fourth row uses the deep odd-exponent theorem and the intervening-exponent proof above. The smaller weight valuations outside the displayed thresholds at $d>2$ remain open in general.

**Finite verification.** The accompanying `check_intermediate_unit_dyadic.py` checked the normalized relation, its first quotient, the plane, and the feasible mixed levels. It computed the norm coefficients by binary logarithm lifting and sparse polynomial exponentiation. On sampled intervening exponents and depths 4, 8, 12, 16, 24 and 32 it verified 654 explicit rational coboundaries against all four original generator matrices and 534 exhaustive necessary-row obstructions. It uses `check_deep_dyadic_mixed.py` in the same directory.
