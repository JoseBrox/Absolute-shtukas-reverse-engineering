# IR74 — Oriented q-Witt graph ideals and the exact prime-power coefficients

**F0.7, F0.7a, F0.8, BN-02, BN-10.** This note uses the finite orders and operations of [HQ1](../../manuscript/47-higher-ramified-qwitt.md), [QL1](../../manuscript/54-qwitt-refinement-and-limit.md), [IR62](64-qwitt-slopes.md) and [IR68 §2](70-qwitt-conormal.md). It gives an integral construction for the finite-prime terms of [RS3](../../manuscript/17-ramified-spectral.md) and [PL1](../../manuscript/61-prime-sum-landau-transfer.md). The conductor has a separate graph calculation in [IR68a](70a-qwitt-graphs.md). The arithmetic construction is unconditional. The [analytic test](76b-algebraic-sign.md) uses the classical explicit formula. The global sign is open.

## 1. Statement

Let $K$ be a number field and $\mathscr M_N=\mathscr M_N(\mathcal O_K)$ the unmarked q-Witt order of IR62 with the Parseval metric. There is a system of finite-index ideals $\mathscr B_N\subset\mathscr M_N$, stable under all the actual Frobenius and Verschiebung maps, with

$$
\begin{aligned}
D_K(N)
&=\frac{1}{N}\log [\mathscr M_N:\mathscr B_N]\\
&=\frac{\widehat{\deg}_{\mathbf Q}\mathscr M_N-
             \widehat{\deg}_{\mathbf Q}\mathscr B_N}{N}
 =\sum_{p^k\mid N,\ k\ge1}\frac{\Lambda_K(p^k)}{p^k},
\\
\Lambda_K(p^k)&=\log p\sum_{\substack{v\mid p\\ f_v\mid k}} f_v .
\end{aligned}                                                    \tag{1}
$$

The ideal takes all the powers at one prime in **one** copy of the order. The equality extends to ramified primes, and $K$ can be non-Galois. Dividing $D_K$ also by $[K:\mathbf Q]$ gives the corresponding loss per unit rank.

When $K/\mathbf Q$ is Galois, with group $G$ of order $d$, there are ideals $\mathscr B_N(a,b)$ indexed by $a,b\in G$, with $\mathscr B_N=\mathscr B_N(1,1)$. Write $D_{a,b}(N)$ for the corresponding normalized log indices. For every complex representation $\rho$ of $G$ with character $\chi$, put

$$
D_\rho(N)=\frac{1}{d}\sum_{h\in G}\chi(h)D_{1,h}(N).
$$

Then with arithmetic Frobenius,

$$
D_\rho(N)=\sum_{p^k\mid N,\ k\ge1}
 \frac{\log p}{p^k}\operatorname{tr}
                (\operatorname{Frob}_v^k\mid V_\rho^{I_v}),
\qquad v\mid p.                                                   \tag{2}
$$

In particular both the sign and the complex orientation of the trace survive. The terms in (2) are character combinations of actual index losses. A complex linear combination need not itself be a degree. For example, the orientation separates a nonreal character from its dual. This gives a finite integral model of the local coefficients. It leaves the construction of a global positive realization open.

## 2. A mixed-characteristic quotient and its filtration

Fix $v\mid p$, let $C=\mathcal O_{K_v}$, $\mathfrak m$ its maximal ideal, $\kappa$ its residue field, $f=[\kappa:\mathbf F_p]$ and $U$ its maximal unramified integer subring. Write $M_j(C)=q\text{-}W_{p^j}(C)$, $O_i=\mathbf Z_p[q]/\Phi_{p^i}(q)$, $r_i=\varphi(p^i)$ and $T=q-1$. Use $F,V$ for the q-Witt operations at $p$ and $\tau_j$ for the Teichmüller lift.

Let $J_j(\mathfrak m)$ be the ideal additively spanned by $q^b V^{j-i}\tau_i(x)$ with $x\in\mathfrak m$, $b\ge0$, $0\le i\le j$. Set

$$
A_j=M_j(C)/J_j(\mathfrak m),\qquad A_{-1}=0 .
$$

By the strict top sequences of IR68 (9), these rings carry $F,V$ and there are exact additive sequences

$$
0\longrightarrow A_{j-1}\xrightarrow{V} A_j
 \longrightarrow \kappa[T]/T^{r_j}\longrightarrow0 .
                                                                    \tag{3}
$$

Inclusion $U\to C$ induces $M_j(U)/J_j(pU)\simeq A_j$ by induction in (3). In particular $A_j$ has length $fp^j$ over $\mathbf Z_p$. The assertion about the top uses the cyclotomic polynomial modulo $p$. One should keep (3), since the entire quotient can have mixed characteristic.

**Lemma.** In $A_j$ one has $T^{r_j}=0$ at every $j$.

**Proof.** In the unramified order the ghost image of $J_j(pU)$ is exactly

$$
\prod_{i=0}^j p^{j-i+1}(U\otimes_{\mathbf Z_p} O_i).
                                                                    \tag{4}
$$

For the inclusion, a generator $V^a\tau_{j-a}(px)$ has nonzero ghosts only at $i\le j-a$, with $p$-valuation at least $a+p^{j-a-i}\ge j-i+1$. The product on the right has ambient colength $f\sum_i(j-i+1)r_i$. This equals the colength of $J_j(pU)$ by the ambient index of HQ1 and (3), proving (4). The ghost of $T^{r_j}$ at $i=0$ vanishes. At $i\ge1$ it has $p$-valuation $r_j/r_i=p^{j-i}\ge j-i+1$. This proves the lemma, including $j=0$. $\square$

The lemma is needed even though the top is killed by the same power. A relation in the top alone would leave an uncontrolled element of $VA_{j-1}$.

## 3. Oriented graphs

Fix a $\mathbf Z$-basis $e_1,\ldots,e_d$ of $\mathcal O_K$. For $a,b\in G$ define a match at $v,k$ by

$$
\epsilon_{v,k}(a,b)=
 \mathbf 1_{\{\overline{a(x)}^{\,p^k}=\overline{b(x)}
                   \text{ for every }x\in\mathcal O_K\}},
\qquad k\ge0 .                                                     \tag{5}
$$

For a non-Galois field use only $a=b=1$. Equality in (5) is tested on the basis by additivity in the residue field. Equivalently the two residue lines spanned by $(\overline{a(e_i)}^{\,p^k})_i$ and $(\overline{b(e_i)})_i$ agree. A scalar relating them must be one, by evaluating the integral linear combination giving $1$. Thus there is no projective ambiguity.

Here is a graph interpretation in the actual order. For $1\le k\le j$ let $E_{j,k}(a,b)$ be the ideal of $A_j$ generated by

$$
T^{r_{j-k}},\qquad
\tau_j((a(x))^{p^k})-\tau_j(b(x)),\quad x\in\mathcal O_K .
                                                                    \tag{6}
$$

The first Teichmüller term has $k$-fold Frobenius origin in $F^k\tau_{j+k}(a(x))$. If the reductions agree, every difference belongs to $J_j(\mathfrak m)$ before passage to $A_j$, by the Witt subtraction argument of IR68 §2. All the polynomials in the Verschiebung expansion of the difference vanish on the diagonal, so each is divisible by the coefficient difference. If one fails, its image in $\kappa$ at $T=0$ is nonzero and the difference is a unit. Indeed $A_j$ is a quotient of the unramified order $U[q]/(q^{p^j}-1)$ of QL1, which is local, with residue $\kappa$ at $q=1$. Hence

$$
E_{j,k}(a,b)=T^{r_{j-k}\epsilon_{v,k}(a,b)} A_j .                 \tag{7}
$$

One can restrict $x$ in (6) to any integral basis without changing the ideal.

For comparison there is a direct length test involving two ends of the same order. Put $v_a=(a(e_i))_i$ and $v_b=(b(e_i))_i$. In $M_k(C)^d$ impose top membership in $(C\otimes O_k)v_a$. At the bottom require membership modulo $\mathfrak m$ in $\kappa\bar v_b$, respectively in $0$, leaving the intermediate ghosts free. Denote the two additive lattices by $L(a;b)$ and $L(a;0)$. Then

$$
\ell_{\mathbf Z_p}\big(L(a;b)/L(a;0)\big)
      = f\epsilon_{v,k}(a,b).                                      \tag{8}
$$

In fact the bottom reduction of an element is the entrywise $p^k$-power of the top reduced at $q=1$. To check this, lift top polynomial coefficients by $\tau_k$ and use that the remaining kernel $VM_{k-1}(C)$ has bottom divisible by $p$. The full Frobenius line occurs by surjectivity of the top projection and bijectivity of residue Frobenius. This proves (8). At $k=0$ the ordinary line intersection gives the same formula.

## 4. All powers in one order

Suppress $v,a,b$ and write $\epsilon_k=\epsilon_{v,k}(a,b)$. Define the smallest family of ideals of $A_j$ containing $\prod_{k=1}^j E_{j,k}$ and stable under $V$. Explicitly set $B_0=A_0$ and

$$
\alpha_j=\sum_{k=1}^j r_{j-k}\epsilon_k,\qquad
B_j=T^{\alpha_j}A_j+V B_{j-1}\quad (j\ge1),\qquad \alpha_0=0.
                                                                    \tag{9}
$$

The second summand is an ideal because $xV y=V((Fx)y)$. The exponents satisfy

$$
\alpha_{j-1}\le\alpha_j\le\sum_{i=0}^{j-1}r_i=p^{j-1}\le r_j,
                                                                    \tag{10}
$$

also at $p=2$. Since $F$ fixes $T$ and $FV=p$, this family is stable under $F$ as well.

**Proposition.** The top kernels in (9) are exact. More precisely

$$
0\longrightarrow A_{j-1}/B_{j-1}\xrightarrow{V}A_j/B_j
   \longrightarrow \kappa[T]/T^{\alpha_j}\longrightarrow0 ,
\qquad
\ell_{\mathbf Z_p}(A_j/B_j)
      = f\sum_{k=1}^j p^{j-k}\epsilon_k .                          \tag{11}
$$

**Proof.** Suppose $T^{\alpha_j}x$ has zero top in (3). Its multiplier at the top is divisible by $T^{r_j-\alpha_j}$. Thus $x=T^{r_j-\alpha_j}y+Vz$ in $A_j$. The lemma gives $T^{\alpha_j}x=V(T^{\alpha_j}z)\in V B_{j-1}$ by (10). This proves the exactness, including the endpoint $\alpha_j=r_j$. Summing the top lengths $f\alpha_i$ and using $\sum_{l=0}^{j-k}r_l=p^{j-k}$ proves the formula. $\square$

No restriction on the ramification index was made. Passing directly to residue coefficients at only the highest cyclotomic conductor would give $f\alpha_j$ and lose the other terms of (11).

## 5. The global ideals and the distribution at each prime

Let $N=p^j N'$ with $p\nmid N'$. In the local description of IR62, over $v\mid p$ the order has blocks $M_j(C)\otimes_{\mathbf Z_p}\mathbf Z_p[\zeta_l]$ for $l\mid N'$ with the cyclotomic factor interpreted as $\mathbf Z_p\otimes_{\mathbf Z}\mathbf Z[\zeta_l]$. In each use the inverse image of $B_j$ from (9), tensored with that tame factor. When $j=0$ use the full order. Intersect these local conditions globally to obtain $\mathscr B_N(a,b)$.

The actual $F_p,V_p$ preserve the ideals by §4 at $p$. At other places they project away the omitted tame blocks or extend by zero with the unit multiplier $p$. Thus the system is stable in every prime direction. Since the tame ranks add to $N'$, (11) gives

$$
D_{a,b}(N)
 =\sum_{p^k\mid N,\ k\ge1}\frac{\log p}{p^k}
                       \sum_{v\mid p} f_v\epsilon_{v,k}(a,b).
                                                                    \tag{12}
$$

The unchanged metric gives the degree difference in (1). For $a=b=1$, the coefficient reductions span the entire residue field, so the match is equivalent to $f_v\mid k$. This proves (1).

Suppose now that $K/\mathbf Q$ is Galois. Write $I_v$ for inertia and choose an arithmetic Frobenius lift $\gamma_v$ in the decomposition group. Then

$$
\epsilon_{v,k}(a,b)=\mathbf 1_{\{b\in I_v\gamma_v^k a\}}.
                                                                    \tag{13}
$$

Indeed $b(\gamma_v^k a)^{-1}$ has trivial reduction on all integral coefficients exactly when it preserves $v$ and acts trivially on the residue field. Trivial reduction implies preservation of the prime by testing coefficients in it and using equality of the residue cardinalities.

Write $L_g$ for left translation on $\ell^2(G)$. By (8) the matrix of the two-end lengths with row $b$, column $a$, divided by $e_v f_v$, is

$$
Q_{v,k}=P_{I_v}L_{\gamma_v}^k,\qquad
P_{I_v}=\frac1{e_v}\sum_{g\in I_v} L_g .
                                                                    \tag{14}
$$

The lift normalizes inertia and its $f_v$-th power lies in it. Consequently $Q_{v,0}=P_{I_v}$, $Q_{v,k}Q_{v,l}=Q_{v,k+l}$, $Q_{v,k+f_v}=Q_{v,k}$ and $Q_{v,k}^*=Q_{v,-k}$, using periodicity. This is a semigroup of partial isometries. Under any quotient of $G$ the corresponding uniform coset measures push forward to those downstairs, by surjectivity on inertia and compatibility of Frobenius. The normalization in (14) takes place over characteristic zero. It requires no exact integral averaging functor at wild primes.

Applying a representation to the same group-algebra element gives $\rho(\gamma_v)^k P_{\rho(I_v)}$, with the latter factor the inertia averaging projector. Equivalently,

$$
\frac1d\sum_{h\in G}\chi(h)
           \sum_{v\mid p} f_v\epsilon_{v,k}(1,h)
     =\operatorname{tr}(\operatorname{Frob}_v^k\mid V_\rho^{I_v}).
                                                                    \tag{15}
$$

The local traces are independent of $v$ by conjugacy and $\sum_{v\mid p}e_v f_v=d$. This proves (2). For example in $\mathbf Q(\zeta_5)$ the character with $\chi(2)=i$ gives $i$ at $p=2$, $k=1$. At $p=5$ its invariant space vanishes. In $\mathbf Q(\zeta_{72})$ the match at the wild prime $2$ is $b\equiv 2^k a\bmod 9$ on exponent labels. Thus a power can select a proper nonidentity coset even at a wild prime.

## 6. Dirichlet series and ordered degrees

Let $D$ denote either $D_K$ or $D_\rho$ with the corresponding function $L(s)=\zeta_K(s)$ or $L(s,\rho)$. In both cases for $\Re s>1$ one has

$$
\sum_{N\ge1}\frac{D(N)}{N^s}
     =\zeta(s)\left(-\frac{L'}{L}(s+1)\right).
                                                                    \tag{16}
$$

This follows by absolute convergence and summing over multiples of each prime power. Define $M(x)=\operatorname{lcm}\{1,\ldots,\lfloor x\rfloor\}$ for $x\ge1$. With $\Lambda_L$ the logarithmic derivative coefficients,

$$
D(M(x))=\sum_{2\le n\le x}\frac{\Lambda_L(n)}n,\qquad
D(M(n))-D(M(n-1))=\frac{\Lambda_L(n)}n\quad(n\ge2).                \tag{17}
$$

In particular the remainder of PL1 is exactly

$$
R_K(x)=x^{-1}\int_1^x D_K(M(t))\,dt-\log x-c_K .
$$

Every $D_K$ here is a normalized loss in the same system of ideals. The orientation in (13) also gives the individual complex terms of the [sampled signed test](76a-spectral-samples.md). Neither the positivity of each local index nor preservation under $F,V$ proves the upper bound of PL1 or the signed inequality of RS4. The classical meromorphic continuation and archimedean factors remain external analytic inputs.

## 7. Exact checks

The [standalone verifier](../../computations/CP-IR74/check_qwitt_oriented.py) constructs the ghost matrices for $C=U[\pi]/(\pi^e-p)$ with $U$ unramified of degrees through three. It uses $p=2,3,5$, $1\le e\le 2p$ and depth through five, with the size cutoffs in the script. It builds the ambient and marked lattices on the $V$-lifted monomial basis and adds the columns of $V^{j-i}T^{\alpha_i}M_i(C)$ for every $i$. Unit elimination at two precisions verifies the lengths of $J_j(\mathfrak m)$, the nilpotence relation and (11) for every binary match pattern at that depth. All 620 patterns in 106 local cases passed.

For the fields of roots of unity of conductors $5,7,8,9,15,20,24,72$ and primes $2,3,5,7,11$ the verifier separately compares residue lines using the order of the reduced root of unity and checks the composition law on all labels through two Frobenius periods. The 43,248 label tests include tame and wild primes. These checks do not replace the integral or global proofs.
