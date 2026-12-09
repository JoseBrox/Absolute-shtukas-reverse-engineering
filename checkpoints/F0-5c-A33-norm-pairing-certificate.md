# Nine independent global residual lifts modulo sixteen by quadratic norms

For $E_\lambda$ at $\lambda=96/215$, let $L=(\operatorname{Sym}^4 T_2 E_\lambda)^*$, $T=L^*(1)$, and $d_i,e_i$ the respective dual monomial bases. Use $S=\{2,3,5,7,17,43,\infty\}$ and the strict groups $S_j$ for $T/2^j$. On the strict mod-eight calculation and the independently established upper bound nine, the residual image of $H^1(L/16)\to H^1(L/2)$ has dimension **exactly nine**. The mod-eight dimension eleven therefore yields exactly two cyclic factors of order eight in the torsion of $H^2(L)$. The proof constructs a basis of residual classes and tests the entire global obstruction. It does not assert integral liftability of these nine directions.

## Two equivariant Kummer lines

Put $D_1=25585=7\cdot17\cdot5\cdot43$ and $D_3=1290=2\cdot3\cdot5\cdot43$, $K_j=\mathbb Q(\sqrt{D_j})$. Let
$$
 s=\sqrt{1-\lambda}=\sqrt{D_1}/215,\qquad
 r=\sqrt{\lambda}=4\sqrt{D_3}/215 .
$$
Choose halves of the independent mod-two points $P_0=(0,0)$ and $P_1=(1,0)$. For the latter use $Q_1=(1+s,s(1+s))$ on the original curve. For $P_0$ use the half which, on the quadratic twist by $-1$ with $x'=-x$, has $x'(Q_0)=-r$ and $y'(Q_0)=r(1-r)$. Its equation is $y'^2=x'(x'+1)(x'+\lambda)$. These points double to the indicated points by the usual tangent law. Their lifts give a basis of $T_2E$. The twist has no effect on the fourth symmetric power or its determinant character.

Let $g=\begin{pmatrix}a&b\\ c&d\end{pmatrix}$ be the elliptic action. Its reduction modulo two is the identity. Write $\rho(g)=\operatorname{Sym}^4(g)^{-t}$. The squareclass characters $b/2$ and $c/2$ modulo two are $\chi_{1-\lambda}$ and $\chi_\lambda$ by the actual mod-four Kummer matrix of CB72. Over $K_1$ one has $4\mid b$, and over $K_3$ one has $4\mid c$. In the corresponding cases the differences $\rho(g)d_j-\det(g)d_j$ vanish modulo eight. After division by eight their reductions modulo two are
$$
 \begin{array}{c|ccccc}
       &d_0&d_1&d_2&d_3&d_4\\
 j=1& c/2&(d^2-1)/8& b/4&0&0\\
 j=3&0&0&c/4&(a^2-1)/8&b/2.
 \end{array}
$$
This follows by taking the coefficient of $X^{4-j}Y^j$ in $(dX-cY)^{4-i}(-bX+aY)^i$. The common denominator $\det(g)^4$ is one modulo sixteen. In particular $d_j$ gives an equivariant inclusion $\mu_8\to L/8$ over $K_j$.

The respective rows of quadratic characters are
$$
  (\lambda,1+s,s,1,1),\qquad (1,1,-r,1-r,1-\lambda)
$$
in multiplicative squareclass notation, where $1$ denotes a zero character. For the first row the rationality of $Q_1$ over $K_1$ gives $d\equiv1\bmod4$, and $(d^2-1)/8=(d-1)/4\bmod2$. On halving $Q_1$ again, the two Kummer coordinates of its Galois difference in the $(P_0,P_1)$ basis are $b/4,(d-1)/4$. The functions $x-1,x$ evaluate to $s,1+s$, respectively, using the interchange from the Weil pairing. On the quadratic twist over $K_3$, $Q_0$ is rational. The corresponding first diagonal coefficient $a'$ is one modulo four and $(a'^2-1)/8=(a'-1)/4\bmod2$. The functions $x'+1,x'$ at $Q_0$ give $1-r,-r$. Multiplying the elliptic matrices by the quadratic sign leaves both $(a^2-1)/8$ and $c/4\bmod2$ unchanged. This establishes the second row in the same global basis.

For an $S$-unit $t=u+v\sqrt{D_j}$ of $K_j$, corestrict the class $d_j\kappa_8(t)$ to $\mathbb Q$. Its residual is $\chi_n d_j$ for $n=u^2-D_jv^2$. Both quadratic fields are unramified outside $S$, and an integral $t$ with $S$-smooth nonzero norm is an $S$-unit. The obstruction $o$ of this **specified** mod-eight lift to modulus sixteen is the corestriction of the row of characters cupped with $\chi_t$. Indeed the genuine scalar $\mu_{16}$-Kummer cocycle lifts the scalar factor, leaving exactly the displayed coefficient defect. Connecting homomorphisms commute with corestriction.

Computing these corestrictions requires only Hilbert symbols over $\mathbb Q$. If $t=k+B h$ with $k,B\in\mathbb Q^\times$ and $h\in K^\times$, the Steinberg relation $(-Bh/k,1+Bh/k)=0$ and the projection formula give
$$
 \operatorname{Cor}_{K/\mathbb Q}(h,t)
       =(\operatorname{Nm}h,k)+(-Bk,\operatorname{Nm}t).
$$
Apply this separately to the three nonconstant entries in each row. For $B=215v$, the three potentially nonzero coordinates over $\mathbb Q$ are
$$
\begin{aligned}
 j=1:\quad &(\lambda,n),\
 (\lambda,u-B)+(-B(u-B),n),\
 (-(1-\lambda),u)+(-Bu,n),\\
 j=3:\quad &(-\lambda,u)+(Bu,n),\
 (1-\lambda,4u+B)+(B(4u+B),n),\
 (1-\lambda,n).
\end{aligned}
$$
The second line uses $t=u+(B/4)r$. All the rational arguments of Hilbert symbols are taken up to squares.

## Local and global pairing certificate

The coefficient sequence sends $o\in H^2(L/2)$ to the obstruction $\delta(\chi_n d_j)\in H^2(L/8)$ by multiplication by four. The local reduction of $H^0(T/8)$ modulo two is zero at $2,3,7,43$ by the injective mod-four degree-zero Bockstein there. At $5,17$ it is contained in the even monomial span; at the real place it is contained in the odd monomial span. In the table below the bit mask at each place records the vector $o_p$ in **global** $d_0,\dots,d_4$ coordinates. Every row thus pairs to zero with local invariant reductions, giving local vanishing of $\delta$ everywhere. Real positive degrees use the Tate modification.

| $j$ | $u$ | $v$ | squareclass $n$ | $o_2$ | $o_3$ | $o_5$ | $o_7$ | $o_{17}$ | $o_{43}$ | $o_\infty$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | -161 | 1 | 21 | 5 | 1 | 0 | 0 | 0 | 0 | 4 |
| 1 | -185 | 1 | 15 | 2 | 0 | 0 | 0 | 0 | 6 | 4 |
| 1 | -595 | 11 | -1190 | 2 | 0 | 0 | 0 | 0 | 6 | 4 |
| 1 | -731 | 5 | -731 | 1 | 2 | 0 | 0 | 0 | 7 | 4 |
| 3 | -10 | 1 | -1190 | 4 | 4 | 0 | 4 | 8 | 12 | 0 |
| 3 | -24 | 1 | -714 | 4 | 4 | 0 | 4 | 8 | 12 | 0 |
| 3 | -86 | 3 | -86 | 4 | 0 | 0 | 16 | 8 | 28 | 0 |

By the strict lifting line computation, $S_3$ is generated by the embedded $S_2$, a kernel element $4\chi_{17}e_0$ and an order-four lift of $2\chi_{714}e_2$. The first two sources pair to zero: the embedded classes by existence of the global mod-eight lift, and $4\chi_{17}e_0$ by $o_5=0$. Represent the strict order-four lift as $2b$ with $b$ reducing to $\chi_{714}e_2$. Its local trivializers reduced modulo two are forced to be $e_1,e_1,e_3,e_2$ at $2,3,7,43$, respectively. At $17$ the possibilities are $e_3$ plus even vectors, and at $5$ they are even. At infinity they are odd. These assertions are just the five-column local degree-zero Bockstein equations at precision four. For every row, $o_{17}$ is zero or a multiple of $d_3$, $o_5=0$, and $o_\infty$ has no odd component. Hence the remaining strict pairing, computed using compact-support duality, is exactly
$$
 o_{2,1}+o_{3,1}+o_{7,3}+o_{17,3}+o_{43,2} .
$$
It is zero in each row. Finite strict Poitou–Tate duality now forces $\delta(\chi_n d_j)=0$ globally.

Finally $\chi_{-1}d_1,\chi_{-1}d_3$ lift integrally. They are the reductions of the integral degree-zero connecting homomorphism applied to the two invariant mod-two vectors $d_1,d_3$, by the first-order action. Adjoining these two to the seven displayed classes gives dimensions five and four in the separate monomial coordinates, as checked by row reduction on the $S$-squareclasses. This proves the claimed lower bound nine.

**Verification.** Run the accompanying standard-library script, computations/A33/check_norm_sixteen_duality.py. It checks all 4,096 applicable column identities over $\mathbb Z/16$, the seven exact norms, every local Hilbert row, each strict pairing and the rank. The compact-support pairing is the finite duality of [Milne, Arithmetic Duality Theorems, I.4.10](https://www.jmilne.org/math/Books/ADTnot.pdf). The explicit Kummer coordinate convention is the one used in CB72, with [Booher, Example 4](https://people.clas.ufl.edu/jeremybooher/files/mordellweil.pdf). This is an arithmetic proof with an executable finite certificate.
