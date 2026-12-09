# AP135. Exact strict dual groups at all levels and the global cohomology filtration

Use $G=G_{\mathbb Q,S}$ for the actual weight-four fiber $E_{96/215}$, with $S=\{2,3,5,7,17,43,\infty\}$. Write $T=\operatorname{Sym}^4T_2E(1)$, $L=T^*(1)$, $D_L=L[1/2]/L$, $B_T=H^2(G,T)$, and $J_n=\operatorname{im}[H^1(G,T/2^n)\to H^1(G,T/2)]$. All the local kernels below impose the conditions at the places in $S$, using modified cohomology at infinity. Set
$$
 S_n(L)=\ker[H^1(G,L/2^n)\to \bigoplus_{v\in S}H^1(\mathbb Q_v,L/2^n)],
 \qquad K(L)=\ker[H^1(G,D_L)\to\bigoplus_{v\in S}H^1(\mathbb Q_v,D_L)] .
$$
Then, under coefficient inclusion,
$$
 \boxed{S_n(L)=K(L)[2^{n-1}]\qquad(n\ge3).}
$$
At the earlier levels $S_1(L)=0$ and $S_2(L)\simeq(\mathbb Z/2)^3$. For $K_2=\ker[B_{T,\rm tors}\to\bigoplus_{v\in S}H^2(\mathbb Q_v,T)]$, the strict-group formula identifies the complete higher filtration:
$$
 \boxed{2^m K_2= K_2\cap 2^{m+1} B_T\qquad (m\ge2).}
$$

If the rational dual fine dimension $u_D=0$, let $2^g$ be the unique cyclic order at least 16 in $B_{T,\rm tors}$, whose existence and uniqueness are AP124, and hence $g\ge4$. Then
$$
 K_2\simeq(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus\mathbb Z/2^{g-1},
 \qquad
 S_n(L)\simeq(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus
                 \mathbb Z/2^{\min(n-1,g-1)}\quad(n\ge3).
$$
Thus the single long factor in $K_2$ has **half the order** of the long factor in $B_{T,\rm tors}$. If $u_D=1$, one has $K_2\simeq(\mathbb Z/2)^2\oplus\mathbb Z/4$, and the last factor in the displayed formula for $S_n(L)$ has order $2^{n-1}$ for every $n\ge3$. The choice between the two rank cases remains open.

## A strict octic class at modulus sixteen

The lower stages from AP130–131 give $S_2(L)\simeq(\mathbb Z/2)^3$, $S_3(L)=K(L)[4]\simeq(\mathbb Z/2)^2\oplus(\mathbb Z/4)^2$, and $K(L)[8]\simeq(\mathbb Z/2)^2\oplus\mathbb Z/4\oplus\mathbb Z/8$. The total $S$-localization on the residual squareclasses is injective by the valuations and the real sign. Thus $S_n(L)$ has exponent at most $2^{n-1}$. The embedding into the discrete group follows from the invariant-boundary calculation: the only kernel of $H^1(G,L/2^n)\to H^1(G,D_L)$ consists of the five global invariant boundaries, and every nonzero one already has a nonzero residual localization somewhere in $S$.

Here is a concrete dual class at modulus eight:
$$
 c=c_++2e_3\kappa_4(-119)+4\bigl(e_1\chi_{14}+e_2\chi_{76755}
                 +e_3\chi_6+e_4\chi_{25585}\bigr).
$$
In the notation of AP130, $c_+=e_3\kappa_8(25585)+4(e_1+e_2)h_+$, where $h_+$ trivializes the Steinberg cup using $(215+\sqrt{25585})/4$ of norm $1290$. The class has nonzero fine residual $e_3\chi_{25585}$, the same fine class as A187's $(1,714)$ since $714\cdot25585$ has squareclass $1290$ and $e_3\chi_{1290}$ is an invariant boundary. Its coefficient inclusion $2c$ in $H^1(G,L/16)$ is strict.

At the odd places, write $U=\operatorname{Sym}^4(\tau^{-1})^{\rm t}$ and $F=\operatorname{diag}(p^{j-4})_{j=0}^4$ in the normalized dual Tate frame. The following integral columns $v$ satisfy $((U-1)v,(F-1)v)=(2c(\tau),2c(f^*))\bmod16$ in the finite frames of AP130:
$$
\begin{array}{c|ccccc}
p&3&5&7&17&43\\ \hline
v&(4,6,12,4,0)&(3,1,14,2,0)&(0,4,13,6,0)&(4,0,5,0,0)&(7,5,6,0,0).
\end{array}
$$
The verifier substitutes all ten coordinates at each place. The possible change from independently chosen elliptic eighth-division halves, relative to a single global basis, adds four times the fine residual to the octic cochain: the basis change is $1+4X$, acting on the odd dual column by $1+4\operatorname{tr}X\bmod8$. After inclusion this is eight times the residual, a local coboundary modulo sixteen at every odd place because its discrete invariant primitive may be chosen with denominator at most eight. Hence the strictness itself is independent of these local lift choices. The normalized Frobenius shift is required only modulo eight to evaluate the octic cochain.

At two take $\sqrt{25585}\equiv1753\bmod4096$ as in AP130. The cochain $h_+$ is the local character of $215+\sqrt{25585}$, and $-119\sqrt{25585}$ is a square. Combining the quartic terms and taking the local square root leaves $c$ cohomologous to four times the residual $e_1\chi_{10}+e_3\chi_{-10}$. Both odd coordinate characters lie in $\langle\chi_{-1},\chi_{10}\rangle$, the local invariant-boundary space of CB74. The finite invariant primitive there has denominator two, so the claimed inclusion is strict. At infinity $c_+$ is zero on conjugation. The only negative lower radicand occurs on the quartic $e_3$-term. Its positive projector vanishes modulo four by the AP130 real matrix, so it becomes an integral coboundary after the indicated coefficient inclusions. The three even-coordinate quadratic radicands are positive. Therefore $S_4(L)$ contains an element of order eight, since its fourfold multiple is the nonzero discrete fine residual above. It contains $S_3(L)=K(L)[4]$ under inclusion, and is contained in $K(L)[8]$; the latter quotient by $K(L)[4]$ has order two. Thus $S_4(L)=K(L)[8]$.

## Separate local lifting and the strict growth recurrence

Let $W_n^T\subset H^1(G,T/2)$ be the global residuals admitting a separate lift modulo $2^n$ at each place of $S$. In fact $W_n^T=W_\infty^T$ for every $n\ge4$, where $W_\infty^T$ uses integral local lifts. To see the stability separately at each place, the boundary
$$
 H^1(\mathbb Q_v,T/2)\longrightarrow H^2(\mathbb Q_v,T)[2]
$$
on the mod-$2^n$ reduction image has image $2^{n-1}H^2(\mathbb Q_v,T)[2^n]$, by naturality of the integral coefficient sequences. By local Tate duality the torsion of $H^2(\mathbb Q_v,T)$ is killed by eight. Indeed its dual is the finite quotient of $H^0(\mathbb Q_v,D_L)$ by its divisible part. Its maximal exponent at the odd places is eight by AP124's Tate calculation, at two it is two by CB74 and the four local invariant boundaries, and at infinity the positive-degree modified cohomology is killed by two. This proves stabilization already at modulus sixteen.

The dimension of this stabilized space is 18. An independent binary check gives its explicit equations. Write a primal residual as $\sum m_j\chi_{d_j}$. Then $d_1=d_3=1$ in squareclasses, there is no restriction on $d_0$, and the three equations on the remaining rows are
$$
 \begin{split}
 v_2(d_2)+v_{17}(d_2)+v_{43}(d_2)&=0,\\
 v_3(d_2)+v_5(d_2)+v_7(d_2)&=0,\\
 v_3(d_4)+v_5(d_4)+v_7(d_4)&=0\qquad\text{in }\mathbb F_2 .
 \end{split}
$$
For this calculation the integral local primal reductions are the annihilator of the dual residuals becoming zero in local $H^1(D_L)$, by finite and integral local Tate duality. Pair with the four known odd-place dual invariant boundaries via the binary Hilbert form on inertia and Frobenius, with the dyadic $\chi_{-1},\chi_{10}$ in each odd row, and with the two real odd rows. The resulting 35-column matrix has rank seventeen. Its 18-dimensional kernel lies in the even rows; on those rows alone its reduced constraint masks are $0x3100,0x0e00,0x70000$, in AP124's squareclass order. This also supplies a primal counterpart of the CB73 dual counterexample: $m_2\chi_{21}$ admits an integral lift at every place yet has no global lift modulo eight, by AP123's $v_7(d_2)+v_{17}(d_2)$ equation.

Write $t_n=\log_2|S_n(L)|$. Finite Poitou–Tate, applied to the two coefficients in the opposite order from A173 equation (2), gives
$$
 (W_n^T/J_n)^\vee=S_{n-1}(L)/(2S_n(L)).
$$
Indeed the boundary from $0\to T/2^{n-1}\to T/2^n\to T/2\to0$ identifies the quotient before dualizing with the kernel on locally trivial degree-two groups at levels $n-1,n$. Their perfect finite duals are $S_{n-1}(L),S_n(L)$. Under the compatible inclusion into $K(L)$, ordinary coefficient reduction is multiplication by two. Since $S_n(L)[2]=K(L)[2]$ has dimension four for $n\ge3$, the identity gives
$$
 t_n-t_{n-1}=\dim J_n-14\qquad(n\ge4).
$$
For $u_D=1$, the primal integral reduction already has dimension fifteen; hence $\dim J_n=15$ for all $n\ge4$ by AP124, and $t_n=n+3$ for $n\ge3$. For $u_D=0$, AP124's unique global factor $2^g$ above the three exact order-eight factors gives $\dim J_n=14+\mathbf1_{n\le g}$ for $n\ge4$, so
$$
 t_n=3+\min(n,g)\qquad(n\ge3).
$$

Finally the union of the strict groups is $K(L)$. More precisely $K(L)[2^k]\subseteq S_{k+3}(L)$: represent a discrete class by $H^1(G,L/2^k)$. At each place the representative is a boundary from $H^0(\mathbb Q_v,D_L)/2^k$. Its finite generator may be chosen with denominator at most eight, the divisible part contributing zero to the quotient. Multiplication by eight therefore makes the representative a principal coboundary at all places; the inclusion represents the original class in $D_L$. If $u_D=0$, $K(L)$ is finite and has logarithmic order $4+h$, where $2^h$ is its unique long factor by AP130. The computed $t_\infty=g+3$ gives $h=g-1$. If $u_D=1$, the reduced group has orders $2,2,4$ and there is one divisible summand. In either case the length of $K(L)[2^{n-1}]$ is exactly the $t_n$ just computed, and it contains $S_n(L)$. Equality follows for every $n\ge3$.

For the filtration formula let $w\in K_2$. Its reduction in $H^2(G,T/2^{m+1})$ is locally zero. Functorial finite Poitou–Tate says it is zero precisely when $w$ annihilates $S_{m+1}(L)$; this is equivalent by coefficient exactness to $w\in2^{m+1}B_T$. Since $S_{m+1}(L)=K(L)[2^m]$ for $m\ge2$, this annihilator in $K_2$ is $2^mK_2$. Indeed $K_2=(K(L)/K(L)_{\rm div})^\vee$ under compact/discrete Poitou–Tate, and $K(L)[2^m]$ surjects onto the $2^m$-torsion of that finite quotient by divisibility of the kernel.

**Reproduction.** Run **check_c27_strict_dual.py** beside the AP130–131 and AP124 checkers. It substitutes the five odd coboundaries, verifies the dyadic class, checks the lower strict ranks, and independently reduces the matrix of locally integral primal parities. The argument uses [A173, equation (2)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A33-strict-Selmer-and-modulus-sixteen.md), [AP123–124, primal coefficient filtration and discrete invariants](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6b7cba9a155a42a00b8c985e0654f043d2689d92/research/additive-period-geometry/68-primal-lifting-and-the-fine-boundary.md), [A187, dual fine residuals](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41aadce8ce756abe9dd20f2d4feed34e3eed5f28/checkpoints/F0-5c-A34-dual-fine-four.md), and [Milne, Arithmetic Duality Theorems, I.2 and I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf).
