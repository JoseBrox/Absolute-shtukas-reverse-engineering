# CP120-A. Exact arithmetic of weighted rational directions

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Local determinant](shift-prices.md) · [Primitive expressions](shift-universality.md)

Here is a two-row application with genuinely nonzero finite prices. The outcome is a formula on congruence classes of rational points on the projective line. The proof computes the actual truncated indices of a growing family of integral tensor maps.

## 1. The collision formula

Take nonzero primitive columns $v_i=(x_i,y_i)^t\in\mathbf Z^2$ and real masses $u_i\in[0,1]$. Give each its **own** color in [CP120-S](shift-flags.md), even if some rational directions coincide. At each stage map the direct sum of the cut lattices to $E^2$ by those columns. Write $T$ for the torsion of its cokernel, $b$ for the packet dimension, $U=\sum u_i$, and $M_\infty$ for the greatest mass on any single rational direction. For $l\ge1$ put
$$
 M_{p,l}=\max_j\sum_{i:\ p^l\mid x_i y_j-x_j y_i}u_i,\qquad
                       \tau=\max(1,U-1,M_\infty).
$$
Empty lists have zero mass. Then
$$
 \begin{split}
 R&=\lim b^{-1}\operatorname{rk}_{\mathbf Q}(\mathrm{image})
                    =1+U-\tau,\\
 \lim b^{-1}\log_p|T/p^hT|&=\sum_{l=1}^h (M_{p,l}-\tau)_+,\\
 D(T)&=\sum_p\log p\sum_{l\ge1}(M_{p,l}-\tau)_+.                            \tag{1}
 \end{split}
$$
In the first line the rank is equivalently $\min(U,2,1+U-M_\infty)$. We use that minimum below. Only primes and depths dividing a nonzero pair determinant can contribute. In particular at infinite depth the normalized primary kernel length divided by depth agrees with the rational kernel at every prime.

## 2. Proof

The rank minimum is [CP120-S (4)](shift-flags.md) on zero, the entire space and the rational lines. At $p$ use the prices of [CP120-U (1)](shift-universality.md), giving each selected step reward $h$ and all remaining vectors and both emergency columns reward zero. In the minimum for $\Delta_p$, enlarge a candidate lattice $\Lambda$ to $\Lambda+\mathbf Z_p^2$. The increase in its volume gain is exactly canceled by the emergency term, and all other lengths can only decrease. Next intersect with $p^{-h}\mathbf Z_p^2$. This decreases the volume gain and leaves all remaining lengths unchanged since every input lies within that upper lattice. Thus it suffices to consider
$$
             \Lambda=p^{-a}\mathbf Z_p^2+p^{-(a+d)}\mathbf Z_p v,
              \qquad 0\le a,\quad 0\le d,\quad a+d\le h
$$
for a primitive $p$-adic vector $v$ and integral $a,d$, by the elementary divisors. The scalar order of $v_i$ in this lattice is $a+\min(d,\operatorname{ord}_p\det(v_i,v))$ by completing $v$ to an integral basis. With $m_l(v)$ the mass matching $v$ at depth $l$, the minimum is over
$$
             2a+d+U(h-a)-\sum_{l=1}^d m_l(v).
$$
This argument first uses rational masses. Real masses follow by the band estimate or continuity of the finite expression.

Subtract from $hR$ and maximize. For fixed $d$ take $a=0$ if $U\le2$, and $a=h-d$ otherwise. Writing $c=\max(1,U-1)$ gives
$$
           -h(M_\infty-c)_+
                      +\max_{v,\,0\le d\le h}\sum_{l=1}^d(m_l(v)-c).
$$
Since $c\ge U/2$, there is at most one class of mass strictly greater than $c$ at any depth. The nonempty heavy levels form an initial segment and their heavy classes are nested, since primitive vectors define actual projective classes modulo $p^l$. Choose a representative in the deepest such class. This turns the maximum into $\sum_{l\le h}(M_{p,l}-c)_+$. As $M_{p,l}\ge M_\infty$, subtracting the first term gives (1). When $p^l$ divides no nonzero determinant the projective classes are precisely the rational directions. This proves the cutoff assertion.

For $U\le2$ and $M_\infty\le1$ the following global bound is a consequence of [CP120-V (6)](shift-prices.md). In any Euclidean metric on the target take a greedy path reading all the selected inputs and then the two emergency columns. Let $d_1,d_2$ be their successive gains, of sum $2-U$. Then
$$
            D(T)\le\sum_i u_i\log\|v_i\|
                 +\sum_{j=1}^2 d_j\log\|e_j\|-\log\operatorname{vol}(\mathbf Z^2).
$$
Indeed the selected inputs are independent in limiting rank. Alternatively the same inequality follows by the scalar slope argument on those weighted lines and the corresponding scalar lattice changes. In the standard metric the allowance is $\sum_i u_i\log\|v_i\|$. The exact left side retains the local collision depths, including contributions beyond reduction modulo $p$.

## 3. Example

Take slopes $0,12,30$ in columns $(1,y)^t$ with masses $7/10,6/10,5/10$ respectively. Then $U=9/5$, $\tau=1$ and the rational kernel has zero limiting mass.

| Prime | First extra layer | Second | Later |
| --- | ---: | ---: | ---: |
| 2 | $8/10$ | $3/10$ | 0 |
| 3 | $8/10$ | $1/10$ | 0 |
| 5 | $2/10$ | 0 | 0 |

All other contributions vanish. Thus the price is $(11\log2+9\log3+2\log5)/10$. The [check](../../computations/CP-120/check.py) also enumerates the scalar lattice minimum directly in small cases, including overloaded rational directions. No claim about a new Diophantine bound outside this transfer is needed.
