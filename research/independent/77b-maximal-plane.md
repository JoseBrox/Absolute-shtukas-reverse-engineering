# IR75b — The sharp fieldwise maximum of the q-Witt plane loss

**F0.7, F0.7a, BN-01, BN-02, BN-09.** We use the finite orders of [HQ1](../../manuscript/47-higher-ramified-qwitt.md), [QL1](../../manuscript/54-qwitt-refinement-and-limit.md), the fixed-frame planes of [IR70](72-qwitt-filtered-planes.md), [IR70a](72a-qwitt-prime-slopes.md) and the [diagonal coefficient closure](77-diagonal-closure.md). This is an upper bound uniform in every plane and ambient rank. Its exact extremum depends only on the point field and level. The local conductor argument uses the adjacent Frobenius image of [IR55 §4.2](57-qwitt-euler.md). The last local case has twelve explicit integral lifts in §6. No height conjecture enters.

## 1. Statement

Let $K$ be a number field of degree $d$. Choose a $\mathbf Z$-basis $u_1,\ldots,u_d$ of $\mathcal O_K$ and let $X\subset K^d$ be the line with this column and $H$ the hyperplane with this row. For an $r$-plane $W\subset K^n$ put $m=\min(r,n-r)$. Use $\mathcal E_N$ from IR70a (1), so that the actual intersection on all ghosts satisfies

$$
 \frac{\widehat{\deg}_{\mathbf Q}\mathscr T_N(W)}{d N}
         =-h_2(W)-\tfrac r2\delta_K-\mathcal E_N(W).
$$

**Theorem 1.** At every positive integer level $N$,

$$
\begin{aligned}
0\le \mathcal E_N(W)
 &\le\min\{r\mathcal E_N(X),(n-r)\mathcal E_N(H)\}
 \le m\mathcal E_N(H)\\
 &\le m\left(D_{\mathbf Q}(N)-d^{-1}D_K(N)\right),\\
D_K(N)&=\sum_{p^k\mid N,\ k\ge1}\frac{\Lambda_K(p^k)}{p^k}.
\end{aligned}                                                      \tag{1}
$$

The first line includes the stronger sum of local minima in (5) below. Both comparison losses are independent of the integral basis. For every $m\ge1$ and $d\ge2$,

$$
 \max_{\substack{n,r,W\\\min(r,n-r)=m}}\frac{\mathcal E_N(W)}{m}
       =\mathcal E_N(H)
       =D_{\mathbf Q}(N)-\frac{B_K(N)}d ,
                                                                    \tag{2}
$$

attained simultaneously at all levels by $m$ disjoint copies of $H$. Here $B_K(N)$ is the normalized log index of $\mathcal O_K\cdot\mathscr M_N$ in the full ghost lattice. The exact error in replacing $B_K(N)$ by $D_K(N)$ is bounded in Theorem 1 of the diagonal note. In particular (1) is sharp as stated with $D_K$ at **every squarefree level** and also at all levels prime to the discriminant.

There is a strict distinction between the two extremal planes,

$$
 \mathcal E_N(X)=\mathcal E_N(H)
 \quad\Longleftrightarrow\quad
 \text{every ramified }v\mid p\mid N\text{ has }[K_v:\mathbf Q_p]=2.
                                                                    \tag{3}
$$

The condition is vacuous when the level contains no ramified prime. For $K=\mathbf Q$ all extra indices are zero. The plane heights themselves can vary with the basis and are not part of this maximum.

## 2. The two local comparison orders

Let $C$ be a local integer ring, $e,f$ its ramification index and residue degree, $D=ef$, $M_j=M_j(C)$ the q-Witt order and $G_j=\prod_{i=0}^j C\otimes_{\mathbf Z_p}O_i$ the integral ghost product as in the diagonal note. Define

$$
L_j=C\cdot M_j,\qquad
I_j=M_j:L_j=\{z\in G_j:Cz\subseteq M_j\},\qquad
h_j=\ell(L_j/M_j),\qquad x_j=\ell(M_j/I_j),
$$

with lengths over $\mathbf Z_p$. The second description of the conductor uses $1\in C$ and stability of $M_j$ under its own multiplication. Also set $c_j=(p^j-1)/(p-1)$. By HQ1, $\ell(G_j/M_j)=D c_j$.

**Theorem 2.** One has $x_j\le h_j$. At $j\ge1$ equality holds exactly if $e=1$ or $D=2$.

We derive the global theorem first. In a local integral frame adapted to $W$, its saturated lattice has an integral basis and the quotient has an integral basis. A vector in $I_j^r$ in the first basis lies in $T_j(W)$ since all the frame entries belong to $C$. The projected image of $M_j^n$ in the quotient basis lies in $L_j^{n-r}$ for the same reason. Comparing indices with $G_j$ and subtracting the reference length gives

$$
 E_j(W)\le r x_j,\qquad E_j(W)\le(n-r)h_j .                        \tag{4}
$$

For the second comparison, if $U$ is the projected image, the exact expression is $(n-r)D c_j-\ell(G_j^{n-r}/U)$. For the row defining $H$ the image is all of $L_j$, since the integral basis spans $C$ over $\mathbf Z_p$ after localization and projection. For $X$ the scalar intersection is precisely $I_j$, by the same spanning assertion. Thus $E_j(H)=h_j$ and $E_j(X)=x_j$. These assertions work also when more than $D$ columns were used in the global frame.

IR70a (5) therefore gives

$$
 \mathcal E_N(W)\le \frac1d\sum_{p^j\parallel N}\frac{\log p}{p^j}
              \sum_{v\mid p}\min\{r x_{v,j},(n-r)h_{v,j}\}.
                                                                    \tag{5}
$$

Apply Theorem 2 and the diagonal note (1)–(2) to get (1) and (3). For (2) use additivity of the indices on disjoint coordinate blocks. This proves Theorem 1 subject to Theorem 2.

## 3. Two exact cases and a growth bound

Suppose first $e=1$. Then $M_j$ is self-dual for the Parseval-normalized coefficient trace pairing of IR62. Indeed by QL1 on each ghost it differs from the ordinary $C[q]/(q^{p^j}-1)$ by a coefficient Frobenius twist preserving trace. The group ring and the unramified coefficient ring have perfect trace pairings in these conventions. The dual of $L_j$ is then $I_j$ by testing against every diagonal coefficient. Thus $x_j=h_j$.

If $D=2$, use a local integral basis of length two. The hyperplane with that row is the line with the column rotated by the integral signed permutation matrix taking $(s,t)$ to $(-t,s)$. This preserves the order in the framed square. Hence $x_j=h_j$ also in this case.

We will use two elementary growth estimates valid in all cases,

$$
 0\le h_j-p h_{j-1}\le D,\qquad
 0\le x_j-p x_{j-1}\le D.                                         \tag{6}
$$

The first follows from $h_j=D c_j-b_j$ and (4)–(5) of the diagonal note. For the second we prove a general bound on the projected increments of IR70. Let $Y_j$ be the lattice in (8) of that note, with projection $\Pi$ to the quotient by the plane. Thus $Y_j$ is the bottom normalized by $p^{-j}$ with the plane imposed at levels $1$ through $j$. For any $r$-plane,

$$
 0\le \ell(\Pi Y_j/\Pi Y_{j-1})\le D\min(r,n-r).
                                                                    \tag{7}
$$

In fact $V$ gives the increasing inclusion, and $F$ gives $pY_j\subseteq Y_{j-1}$, proving the bound $D(n-r)$. To prove the other bound, take the top projection $T$ of the lattice with the plane imposed at levels $1,\ldots,j$ and the bottom free. This is a torsion-free $O_j$-module of rank at most $Dr$, since the top plane has that rank and the constraints are stable under $q$. The map to $\Pi Y_j/\Pi Y_{j-1}$ by reading the normalized bottom factors through $T$. Two elements with the same top differ by $V$ of an element satisfying the preceding constraints. Moreover $q-1$ kills the image since $q=1$ at the bottom. Thus the quotient is an image of $T/(q-1)T$, of length at most $Dr$ by freeness over the cyclotomic DVR $O_j$. This proves (7). By IR70a (6), the increment in (7) equals $E_j(W)-p E_{j-1}(W)$. Apply it to the local basis line to obtain the second bound in (6).

## 4. Pure top lifts and separation of the bottom

It remains to consider $e\ge2$, $D>2$. First,

$$
                       x_j\le f\lceil e/p\rceil c_j .             \tag{8}
$$

To see this write $\Gamma_i$ for the graph map of HQ1 at positive depth $i$, and $Z_i$ for the inverse image of its kernel in the top $C\otimes O_i$. This is an ideal. Every element of $Z_i$ occurs with all lower ghosts zero, and this remains true after diagonal multiplication by any element of $C$. Hence $Z_i\subseteq\operatorname{top} I_i$. The top kernel on $I_i$ is exactly $V I_{i-1}$, since diagonal multiplication commutes with the ghost extension defining $V$. Thus

$$
 x_j=\sum_{i=1}^j\ell((C\otimes O_i)/\operatorname{top} I_i)
       \le \sum_{i=1}^j\dim_{\mathbf F_p}\operatorname{im}\Gamma_i .
$$

By IR55 Theorem 5 the last individual dimensions are
$f\sum_{l=0}^{i-1}\varphi(p^{i-1-l}) A_l$, where $A_l$ decrease from $A_0=\lceil e/p\rceil$. Here the graph image is precisely the Frobenius image modulo $p$ in its receiving stage. This proves (8).

For $f\ge2$, (7) of the diagonal note gives

$$
 \frac{b_j}{f}\le e\sum_{\substack{1\le i\le j\\ f\mid i}}p^{j-i}
 \le e\frac{p^j-1}{p^f-1}
 \le \frac{e c_j}{p+1}
 \le (e-\lceil e/p\rceil)c_j .
$$

The first inequality is strict at $j\ge f$ since $a_f=1<e$. At $1\le j<f$ the first sum vanishes and the last bound is positive. We used $e/(p+1)\le\lfloor e/2\rfloor$ for $e\ge2$. As $h_j=D c_j-b_j$, this proves $x_j<h_j$.

Now take $f=1$, so $e\ge3$. At layer $i>0$ the two multipliers $\Phi_{p^i}(q)$ and $\tau_j(\pi)-\pi^{p^{j-i}}$ kill the layer at respective bottom valuations $e$ and $p^{j-i}$. Choosing the cheaper factor for each layer and multiplying gives

$$
 a_j\le\sum_{k=1}^j\min(e,p^{k-1}),\qquad
 b_j\le\sum_{k=1}^j p^{j-k}\min(e,p^{k-1}) .                     \tag{9}
$$

The second estimate is (5) of the diagonal note, applied to the first estimate with its positive weights. Dividing by $c_j$ gives a weighted mean of $\min(e,p^{k-1})$, strictly below the infinite mean with weights $(p-1)p^{-k}$. Indeed the first value is smaller than the eventual maximum. For $p\ge3$ the infinite mean is at most $1+(e-1)/p$, by bounding the terms after the first by $e$. This is at most $e-\lceil e/p\rceil$ since $(e-2)(p-2)\ge2$, using $\lceil e/p\rceil\le(e+p-1)/p$. The omitted pair $e=p=3$ satisfies $1+2/3<3-1$ directly. For $p=2$ the first two terms and the same tail bound give $1+e/4$, at most $\lfloor e/2\rfloor$ for $e=4$ and $e\ge6$. Thus (8) proves the strict comparison except for

$$
                   p=2,\qquad f=1,\qquad e=3\ \text{or}\ 5 .
$$

## 5. Two dyadic bottom elements

In both remaining cases choose $\pi$ with $\pi^e=2$. Indeed divide any uniformizer by an $e$-th root of the unit in its equation, using Hensel's lemma and the trivial residue unit group. In $L_j$ put $X=\tau_j(\pi)$ and $Y=V\tau_{j-1}(\pi)$. At depth $s$ down from the top their respective coordinates are

$$
 x_s'=\pi^{2^s},\qquad y_0'=0,\qquad y_s'=2\pi^{2^{s-1}}\quad(s\ge1).
$$

The primes on these symbols distinguish the coefficients from the length $x_j$. Interpolate $y_s'$ at $x_s'$ by the polynomials

$$
 P_0(T)=0,\qquad
 P_t(T)=P_{t-1}(T)+d_t\prod_{0\le i<t}(T-x_i'),\qquad
 d_t=\frac{y_t'-P_{t-1}(x_t')}{\prod_{0\le i<t}(x_t'-x_i')}.
$$

With valuations normalized at $\pi$, one has $v(d_1)=e$ and $v(d_2)=e-2$. In fact $v(P_1(x_2'))=e+1$ and $v(y_2')=e+2$. Also
$v(P_2(x_3')-P_2(x_2'))\ge4+(e-1)=e+3$, by factoring out $x_3'-x_2'$ and using $v(x_3'+x_2'-x_0'-x_1')=1$. Hence $v(y_3'-P_2(x_3'))=e+2$. At $e=3$ we obtain

$$
                      a_3\le5
                                                                    \tag{10}
$$

from $Y-P_2(X)$ at level three.

At $e=5$ we have $v(d_3)=e+2-7=0$. Now $v(P_3(x_4')-P_3(x_3'))\ge8+3=11$. For the cubic term, after factoring out $x_4'-x_3'$, each product of two remaining factors has valuation at least $1+2=3$. The linear and quadratic terms have greater valuation. Since $v(y_4'-y_3')=9$, $Y-P_3(X)$ at level four gives $a_4\le9$.

It follows for $e=5$ from (9), this improved value at four, and (4) of the diagonal note that $a_1,a_2,a_3,a_4$ are bounded above by $1,3,7,9$ and $a_j\le9+5(j-4)$ thereafter. Using (5) there with its positive weights gives $b_1,b_2,b_3\le1,4,12$ respectively and

$$
        b_j\le 2^j\left(\frac12+\frac24+\frac48+\frac2{16}
                       +\frac5{16}\right)-5
             < 2 c_j\qquad(j\ge4).
$$

Thus $h_j>3c_j\ge x_j$ at every positive depth by (8).

## 6. Twelve explicit lifts for the cubic

Let $p=2$, $e=3$, $f=1$, $\pi^3=2$. The upper bounds $a_j\le1,3,5,8$ at $j=1,2,3,4$ follow from (9), (10) and $V$ at the last step. Consequently

$$
             (h_1,h_2,h_3,h_4)\ \ge\ (2,5,11,22)
                                                                    \tag{11}
$$

componentwise. We give lifts proving

$$
             (x_1,x_2,x_3,x_4)\ \le\ (1,4,9,18).                 \tag{12}
$$

Write $T=q-1$, $P_i=\tau_i(\pi)$. Each row in the table gives three elements of $I_j$, with tops $T^{b_a}\pi^a$, $a=0,1,2$, in that order. The symbols inside $V$ are at the immediately preceding level.

| $j$ | $a=0$ | $a=1$ | $a=2$ |
|---:|:---|:---|:---|
| 1 | $T$ | $P_1$ | $P_1^2$ |
| 2 | $T^2$ | $T P_2$ | $P_2^2$ |
| 3 | $T^3$ | $T^2 P_3$ | $P_3^2+V(T)$ |
| 4 | $T^6+2V(T)$ | $T^3 P_4+V(TP_3)$ | $P_4^2+V^2(P_2)+V(T^2)+V(TP_3)$ |

Here is a direct arithmetic verification of the table. The displayed elements are in $M_j$ by construction. For each of their products by $\pi^u$, $u=1,2$, form the ghosts by adding for a term $c V^{j-i}T^bP_i^a$ the contributions

$$
 c\,2^{j-i}(q-1)^b\pi^{a2^{i-s}+u}\quad (s\le i).
$$

At $s=0$ put $q=1$. Otherwise use $q^{2^{s-1}}=-1$, and always $\pi^3=2$. Descend from $i=j$ to $0$ in the resulting vector. For each coefficient $v$ on $\pi^a q^b$ in layer $i$ divide by $2^{j-i}$ and subtract $(v/2^{j-i})V^{j-i}q^b P_i^a$ on all remaining layers. The following table records the number of nonzero coefficients subtracted and the greatest absolute quotient in each of the 24 integral expansions. Each pair of entries in one cell is for $u=1,2$ respectively.

| $j$ | $a=0$ | $a=1$ | $a=2$ |
|---:|:---|:---|:---|
| 1 | $(2,2),(2,2)$ | $(3,1),(3,2)$ | $(3,2),(3,2)$ |
| 2 | $(5,2),(5,3)$ | $(6,2),(6,2)$ | $(5,2),(5,2)$ |
| 3 | $(11,3),(11,6)$ | $(8,2),(9,4)$ | $(11,4),(10,8)$ |
| 4 | $(22,27),(22,226)$ | $(21,28),(23,6)$ | $(17,127),(14,128)$ |

The standalone script [check_closure_lifts.py](../../computations/CP-IR75/check_closure_lifts.py) performs just these integer identities, checking every division and the final zero tuple. Thus the lifts and their two products lie in $M_j$. Since $1,\pi,\pi^2$ span $C$, the lifts lie in $I_j$.

The $O_j$-span of the three tops has colength $\sum_a b_a$ since $T$ is a uniformizer of $O_j$. The successive upper bounds on these colengths are $1,3,5,9$. The strict top sequences used in (8) give (12). By (11) and (12), $h_j>x_j$ for $1\le j\le4$ and $h_4-x_4\ge4$. For larger depths (6) gives $h_{j+1}-x_{j+1}\ge2(h_j-x_j)-3$, preserving strict positivity. This finishes the proof of Theorem 2 and hence of Theorem 1.

## 7. Additional finite checks

As a separate check, [check_closure_exceptional.py](../../computations/CP-IR75/check_closure_exceptional.py) computes the closure and basis-line lengths directly from full integral matrices using [check_qwitt_oriented.py](../../computations/CP-IR74/check_qwitt_oriented.py). It treats 848 models and depths including wild dyadic and triadic rings. These larger calculations are unnecessary for the proof, which uses only the explicit cubic identities above.
