# IR75 — The diagonal coefficient closure, its ramification error and one fixed hyperplane

**F0.7, F0.7a, F0.8, BN-01, BN-02, BN-10.** Use the actual q-Witt orders of [HQ1](../../manuscript/47-higher-ramified-qwitt.md), [QL1](../../manuscript/54-qwitt-refinement-and-limit.md), [IR62](64-qwitt-slopes.md) and the framed plane convention of [IR70](72-qwitt-filtered-planes.md), [IR70a](72a-qwitt-prime-slopes.md). We study the ordinary ring generated inside the ghosts by the order and all diagonal integral coefficients. Its index recovers the finite logarithmic derivative of Dedekind zeta up to a nonnegative error confined to higher powers of ramified primes. A single fixed hyperplane realizes the same calculation. An explicit spectral criterion for the augmentation representation follows from the [sampled signed test](76a-spectral-samples.md). The criterion leaves the global sign open. The extremal consequence for arbitrary planes is [IR75b](77b-maximal-plane.md).

## 1. Statement

Let $K$ be a number field of degree $d$, $\delta_K=d^{-1}\log|\operatorname{disc}K|$ and $e_1,\ldots,e_d$ an integral basis. Put

$$
\begin{gathered}
\mathscr G_N=\prod_{m\mid N}\mathcal O_K\otimes_{\mathbf Z}\mathbf Z[\zeta_m],
\qquad \mathscr L_N=\mathcal O_K\cdot\mathscr M_N\ \subseteq\ \mathscr G_N,
\qquad B_K(N)=N^{-1}\log[\mathscr G_N:\mathscr L_N],\\
H=\ker\big((e_1,\ldots,e_d):K^d\to K\big),\qquad
D_K(N)=\sum_{p^k\mid N,\ k\ge1}\frac{\Lambda_K(p^k)}{p^k}.
\end{gathered}
$$

Here $\mathscr M_N$ is the unmarked order. The same coefficient acts on **every** ghost in the definition of $\mathscr L_N$. The lattices have the induced Parseval metric and both $\mathscr M_N$ and $\mathscr L_N$ are stable systems under $F,V$. The latter assertion follows because the operations commute on ghosts with diagonal multiplication. The number $B_K(N)$ is the degree difference $(\widehat{\deg}_{\mathbf Q}\mathscr G_N-\widehat{\deg}_{\mathbf Q}\mathscr L_N)/N$.

**Theorem 1.** With $\mathcal E_N$ the normalized extra index of IR70a (1),

$$
 B_K(N)=d\big(D_{\mathbf Q}(N)-\mathcal E_N(H)\big).
                                                                    \tag{1}
$$

In particular the extra index is independent of the choice of integral basis. Define $Z_K(N)=B_K(N)-D_K(N)$. For $v\mid p$ let $e_v,f_v$ be ramification index and residue degree, and write $\mathcal R(N)=\{v:e_v>1,\ v_p(N)>f_v\}$. Then

$$
\frac12\sum_{v\in\mathcal R(N)}
   \frac{f_v(\min(e_v,p)-1)\log p}{p^{f_v+1}}
\ \le Z_K(N)\le\
3\sum_{v\in\mathcal R(N)}
   \frac{f_v(e_v-1)\log p}{p^{f_v+1}}
\ \ll d.                                                         \tag{2}
$$

Thus equality $B_K(N)=D_K(N)$ holds exactly when $v_p(N)\le f_v$ at each ramified place $v\mid p$. In particular it holds at **every squarefree level** without excluding any rational primes. The number $D_K(N)$ also has a different realization by [oriented graph ideals](76-oriented-degrees.md).

If $N$ contains all primes $p\le Y$ and $Y\ge2$, we obtain with an absolute constant

$$
 \mathcal E_N(H)\ge(1-1/d)\log Y-\tfrac12\delta_K-O(1).             \tag{3}
$$

This has no basis height and no logarithmic term in $\delta_K$. It concerns the special hyperplane $H$, not every hyperplane of height or field degree bounded in advance.

## 2. A local generator and its bottom ideal

Use local notation $C=\mathcal O_{K_v}$, $U$ its maximal unramified subring, $\mathfrak m=(\pi)$, $e=e_v$, $f=f_v$, $r_i=\varphi(p^i)$ and $O_i=\mathbf Z_p[q]/\Phi_{p^i}(q)$. Let

$$
G_j=\prod_{i=0}^j C\otimes_{\mathbf Z_p} O_i,\qquad
L_j=C\cdot M_j(C),\qquad b_j=\ell_{\mathbf Z_p}(G_j/L_j).
$$

Write the ideal of coefficients supported at the bottom as

$$
 \mathfrak m^{a_j}=\{x\in C:(x,0,\ldots,0)\in L_j\}.
$$

It contains $p^j C$ by $V^j$, and $a_0=b_0=0$. Since $F$ forgets the highest conductor and $V$ extends by zero there with multiplier $p$, we have

$$
 0\le a_j-a_{j-1}\le e.                                           \tag{4}
$$

There is a useful exact recursion

$$
 b_j=p b_{j-1}+f(a_j-a_{j-1}),\qquad
 b_j=f\sum_{i=1}^j r_{j-i}a_i .                                  \tag{5}
$$

For a direct proof substitute $q^p$ for the old variable and form the free base change of rank $p$, denoted by an up arrow. The image of $\uparrow G_{j-1}$ in $G_j$ is unrestricted in levels $i\ge2$, and the old bottom gives the two layers $0,1$ glued by the usual polynomial relation modulo $p$ at $q=1$. Indeed the substituted cyclotomic polynomial becomes $\Phi_{p^i}(q)$ for each old $i-1\ge1$, and $q^p-1$ on the old bottom. The latter order has colength $ef$ in the two separate layers by the monic resultant. Thus $\uparrow L_{j-1}$ has colength $p b_{j-1}+ef$ in $G_j$.

The projections of $\uparrow L_{j-1}$ and $L_j$ onto the layers $1,\ldots,j$ coincide. The shifted generators $V^s\tau_{j-1-s}(x)$ agree there with $V^s\tau_{j-s}(x)$ for $0\le s\le j-1$, with arbitrary polynomial and diagonal multipliers. The remaining generators of $L_j$ are supported at the bottom. The bottom ideal of $\uparrow L_{j-1}$ is $p\mathfrak m^{a_{j-1}}$. To see this, write an element in the free basis $1,q,\ldots,q^{p-1}$. Vanishing in $i\ge2$ forces each coefficient to be supported on the old bottom. Vanishing at $i=1$ then means the $p$ coefficients there are equal, by the basis modulo $\Phi_p$. The value at $1$ is $p$ times that coefficient. Comparing the two bottom ideals proves the first equality of (5). The second follows by induction.

For later use the map defined by the basis row from $M_j(C)^d$ to $G_j$ has image $L_j$. Indeed the $e_i$ span $C$ over $\mathbf Z_p$ by localization and projection of the global basis. Its kernel is precisely the framed intersection $T_j(H_v)$ of IR70. The row on the full ghost lattice is surjective, with kernel given by the saturated plane at every layer. Comparing indices using HQ1 and the definition of $E_j$ in IR70 gives

$$
 b_j=ef\frac{p^j-1}{p-1}-E_j(H_v).
$$

The tame ranks over $p^j\parallel N$ sum to $N/p^j$. Consequently IR70a (5) gives (1).

## 3. CRT for the constant unramified coefficients

Put $L_j^\circ=C\cdot M_j(U)$. Its description in the ghost product is

$$
 L_j^\circ =
 \prod_{r\bmod f}
   C[q]\Big/\prod_{\substack{0\le i\le j\\i\equiv r\bmod f}}
                   \Phi_{p^i}(q),                                 \tag{6}
$$

with empty blocks omitted. Indeed QL1 represents $M_j(U)$ by a polynomial with the coefficient Frobenius twist determined by the layer. The twist is constant within each block. Conversely take a Teichmüller lift $u\in U$ whose residue generates the residue field. The different values $u^{p^{j-i}}$ of $\tau_j(u)$ in distinct blocks have unit differences. Interpolating with diagonal coefficients gives the block idempotents. Together with $C[q]$ this proves (6).

In particular, writing $l=\lfloor j/f\rfloor$, the bottom ideal of (6) is $p^l C$. On the block of $0$, a polynomial vanishing in all the higher layers is divisible by the product of their monic cyclotomic polynomials, whose value at $1$ is $p^l$. It follows that

$$
 a_j\le e\lfloor j/f\rfloor,
 \qquad a_j=\lfloor j/f\rfloor\quad\text{if }e=1 .                 \tag{7}
$$

We next give a lower bound with coefficient one, also when the ramified lifts enlarge (6).

## 4. Ramified interpolation

For $s\ge0$ put

$$
 m(s)=\min_{0\le t\le s}(et+p^{s-t})\ge s+1 .
$$

Write $J_j(\mathfrak m)$ for the reduced coefficient ideal of IR68 §2. By Witt subtraction, $M_j(C)=M_j(U)+J_j(\mathfrak m)$. Indeed one can replace each Teichmüller input by a lift from $U$ of its residue, changing the generator by an element of this ideal. At layer $i$ every element of $C\cdot J_j(\mathfrak m)$ belongs to

$$
 \mathfrak m^{m(j-i)}\otimes_{\mathbf Z_p}O_i .
$$

This follows on $V^t\tau_{j-t}(y)$, $y\in\mathfrak m$, directly from the valuation of $p^t y^{p^{j-t-i}}$ when $t\le j-i$.

Let $(x,0,\ldots,0)\in L_j$. By (6), on the block of $0$ this gives a polynomial $P\in C[q]$ with

$$
 x-P(1)\in\mathfrak m^{m(j)},\qquad
 P(\zeta_{p^{tf}})\in\mathfrak m^{m(j-tf)}\otimes O_{tf}
                                    \quad(1\le t\le l).
$$

For $l>0$ put $R(q)=\prod_{t=1}^l\Phi_{p^{tf}}(q)$. Monic division by $R$ followed by Lagrange interpolation at all its roots gives

$$
 P(1)\equiv p^l\sum_{t=1}^l
    \operatorname{Tr}_{O_{tf}/\mathbf Z_p}
     \frac{P(\zeta_{p^{tf}})}{(1-\zeta_{p^{tf}})R'(\zeta_{p^{tf}})}
           \pmod{p^l C}.                                          \tag{8}
$$

Traces are taken in the cyclotomic factor, rationally before the denominator estimate. To bound the term of index $t$, write $\xi=\zeta_{p^{tf}}$. Every higher cyclotomic factor in $R'(\xi)$ contributes $p$. Moreover
$(1-\xi)\prod_{u<t}\Phi_{p^{uf}}(\xi)$ divides $1-\xi^{p^{tf-1}}$ in $O_{tf}$ and hence divides $p$. The only remaining denominator is $\Phi_{p^{tf}}'(\xi)$, whose reciprocal generates the inverse different and therefore costs nothing under trace. The summand including $p^l$ lies in $p^{t-1}\mathfrak m^{m(j-tf)}$. This proves

$$
 a_j\ge\min\left(el,\ m(j),\
            \min_{1\le t\le l}\big(e(t-1)+m(j-tf)\big)\right)
       \ge l .                                                     \tag{9}
$$

For the second inequality use $j-tf\ge l-t$ and $m(s)\ge s+1$. The assertion for $l=0$ follows directly from (7). No integrality of a chosen compositum of $K_v$ with a cyclotomic field is required in (8).

## 5. The first strict discrepancy

The values at the first two relevant depths are

$$
 a_f=1,\qquad a_{f+1}=\min(e,p)+\mathbf 1_{\{f=1\}} .              \tag{10}
$$

For the first equality the lower bound is (9). Inside the block of $0$ in (6) we may use the idempotent and then multiply by $\tau_f(\pi)-\pi$ in $L_f$. This kills layer $f$ and has bottom valuation one. When $f>1$, at $j=f+1$ the same block has only layers $0,f$. Use the multiplier $\tau_{f+1}(\pi)-\pi^p$ or $\Phi_{p^f}(q)$, giving upper bound $\min(p,e)$. The reverse inequality is (9), since $m(1)=\min(p,e+1)$.

It remains to check $f=1$, $j=2$. Let $X=\tau_2(\pi)$ with ghosts $(\pi^{p^2},\pi^p,\pi)$. The products $(X-\pi)(X-\pi^p)$ and $V$ of the bottom ideal at $j=1$ give $a_2\le\min(p+1,e+1)$. For the reverse bound the top lifts and kernel give the additive presentation

$$
 L_2=C[q,X]+V L_1 .
$$

Here $1,\pi,\ldots,\pi^{e-1}$ are a $\mathbf Z_p$-basis. For a vector with top zero, subtract $P(q,\pi)$ from the polynomial part $P(q,X)$. The subtracted polynomial is a multiple of $\Phi_{p^2}(q)$, hence is absorbed into $V L_1$. The remaining polynomial has a factor $X-\pi$. In its multiplier replace $X$ by $\pi^p$. The error vanishes at $i=1$ and has bottom valuation at least $p+1$.

It thus suffices to study a pair on layers $0,1$ of the form

$$
 \big(d_0 Q(1)+p z_0,\ d_1 Q(\zeta_p)+p z_1\big),\qquad
 d_0=\pi^{p^2}-\pi,\quad d_1=\pi^p-\pi,\quad
 Q\in C[q],\quad z\in L_1 .
$$

Suppose the second entry is zero. For any polynomial representative of $z_1$, write $z_1(1)$ for its value at $1$, well defined modulo $pC$. Dividing by $d_1$ and evaluating at $1$ modulo $p$ gives $Q(1)\equiv-(p/d_1)z_1(1)\bmod pC$. By the residue graph and closure under diagonal multiplication, $z_0\equiv z_1(1)\bmod\mathfrak m$ as $f=1$. Also $d_0/d_1\equiv1\bmod\mathfrak m$. The first entry therefore belongs to $p\mathfrak m$. Together with the discarded error this proves (10).

## 6. The global inequalities and the local weight sequence

Combining (5), (7) and (9) gives

$$
 \frac{b_j}{p^j}-f\sum_{\substack{1\le k\le j\\f\mid k}}p^{-k}
    =\frac{f}{p^j}\sum_{i>f}^j r_{j-i}(a_i-\lfloor i/f\rfloor)
    \ge0.                                                         \tag{11}
$$

The identity uses $\sum_{u=0}^b r_u=p^b$ and (10). For $j>f$ the term $i=f+1$ gives at least $f(\min(e,p)-1)/(2p^{f+1})$. For an upper bound replace the parentheses by $(e-1)\lfloor i/f\rfloor$. The remaining sum divided by $p^j$ is at most

$$
 p^{-f-1}+\sum_{s\ge2}p^{-sf}\le3p^{-f-1}.
$$

Multiplying by the tame rank and summing as in §2 proves (2), including the exact equality criterion. Its absolute bound follows from $\sum_{v\mid p}e_vf_v=d$ and convergence of $\sum_p(\log p)/p^2$.

At the squarefree primorial through $Y$, (1)–(2) give the identity

$$
 \mathcal E_{\prod_{p\le Y}p}(H)
 =\sum_{p\le Y}\frac{\log p}{p}
  -\frac1d\sum_{p\le Y}\frac{a_K(p)\log p}{p},
$$

where $a_K(p)$ counts the prime ideals of residue degree one, including ramified ones. Apply the [half-discriminant prime bound](77a-half-discriminant.md) to the second sum and Mertens' estimate to the first. Monotonicity in IR70a gives (3) at all the asserted levels.

For comparison with the full filtered recursion of IR70, choose locally a $\mathbf Z_p$-basis of $C$ as the row. This gives exactly the same projected order $L_j$. In its notation the normalized bottom projection with all higher layers killed is $p^{-j}\mathfrak m^{a_j}$. Thus $\delta_j=f(ej-a_j)$. On a rational subspace of rank $s$ the image of the row has dimension $s$ over $\mathbf Q_p$, so its $U[1/p]$-span has dimension at least $s/f$. The polygon of IR70 is the single segment of slope $1-1/f$, since equality holds in the full dimension $ef$. Theorem 2 there gives

$$
 a_j=\frac ef j+\text{a bounded eventually periodic term}.
$$

In particular the sequence of normalized weights $a_j-a_{j-1}$ is eventually periodic with mean $e/f$. For $f=1$ the weights eventually equal $e$, by (4). One should not replace them at every earlier depth by the eventual mean, or by the ramification index times the unramified pattern. Equation (10) detects the difference.

## 7. A single-hyperplane test for the completed relative zeta quotient

Assume $d\ge2$. Let $\rho$ be the permutation representation on the embeddings of $K$ with its constant summand removed. Its dimension is $d-1$, its trivial multiplicity is zero, its conductor is $|\operatorname{disc}K|$ by the conductor-discriminant formula, and its finite function is $\zeta_K(s)/\zeta(s)$ by Artin formalism. No holomorphy assumption on the quotient is used.

For $M(x)=\operatorname{lcm}\{1,\ldots,\lfloor x\rfloor\}$ set

$$
 P_K(N)=(d-1)D_{\mathbf Q}(N)-d\mathcal E_N(H),\qquad
 c_K(n)=n\big(P_K(M(n))-P_K(M(n-1))\big),\quad n\ge2 .
$$

By (1), $P_K(N)=B_K(N)-D_{\mathbf Q}(N)$. By (5) its jumps are

$$
 c_K(p^j)=\log p\left(\sum_{v\mid p} f_v(a_{v,j}-a_{v,j-1})-1\right)
                                                                    \tag{12}
$$

and zero outside the prime powers. Hence (4), (7) and (10) imply

$$
 \sum_{n\ge2}\frac{|c_K(n)-\Lambda_\rho(n)|}{\sqrt n}
 \le C_K:=
   \sum_{v\ \mathrm{ramified}}
      \frac{e_vf_v\log p}
           {p^{(f_v+1)/2}(1-p^{-1/2})}.
                                                                    \tag{13}
$$

All terms of this correction involve higher powers. In particular $C_K\ll d\log(2+\delta_K)$ by $\sum_{v\ \mathrm{ramified}}e_v f_v\log p\le2\log|\operatorname{disc}K|$, Mertens' estimate up to $2+\delta_K$ and the reciprocal bound beyond it.

Form $\widetilde H_{N,m}$ by the [sampled test](76a-spectral-samples.md) (2)–(4) with $b=0$ and $c_K(n)$ in place of $\Lambda_\rho(n)$. Since $2\int_{\mathbf R}w=1$, (13) gives

$$
 N|\widetilde H_{N,m}-H_{N,m}|\le C_K .
$$

Thus (5)–(6) of that note hold unchanged for the new minima. In particular the corrected completed quotient has only nonnegative multiplicities and only on the critical line if and only if

$$
 N\min_m\widetilde H_{N,m}
 \ge-\tfrac12\log|\operatorname{disc}K|-\frac{9(d-1)}{8\pi}-C_K
 \qquad\text{for all integers }N\ge2 .                             \tag{14}
$$

Necessity follows from the finite threshold there, and sufficiency from its limiting alternatives. This is a fixed hyperplane throughout all the arithmetic levels. Formula (14) is a reduction. Neither (2) nor the lower bound (3) supplies (14), and no conclusion about the Dedekind holomorphy conjecture or GRH follows without the missing global sign.


## 8. Replacing the oriented traces in the algebraic matrix

One can also use the [finite algebraic test](76b-algebraic-sign.md) with the rational integers in parentheses in (12) in place of (1) there. Add $48\lceil\log_2|\operatorname{disc} K|\rceil$ to its diagonal. Indeed the support and spacing estimate in IR74b §3 charges at most $6C_K$ for the correction, since $l_p\le\log p$. As $p^{-(f_v+1)/2}\le1$ and $(1-p^{-1/2})^{-1}<4$, one has $C_K\le8\log|\operatorname{disc}K|$. This enlarged diagonal therefore suffices for positivity when the signed divisor is nonnegative on the line. The proof of both rates is unchanged. The added site may maximize the modified kernel since its difference from the original is uniformly bounded. All inputs to (12) come from the projected volumes of the same hyperplane, through (1) and (5).

The [closure check](../../computations/CP-IR75/check_closure.py) builds the diagonal span on ghost coordinates. It verifies the recurrence, both valuation bounds, the first two exact values and the sign and size of the discrepancy in 307 model cases.
