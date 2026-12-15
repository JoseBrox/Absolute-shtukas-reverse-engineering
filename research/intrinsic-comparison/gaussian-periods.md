# CP112-A. Periodic integral relations and primitive primes on Gaussian cuts

Main/D · F0.7a / F0.7b · [Gaussian comparison](gaussian-packets.md) · [Earlier period targets](orders-and-packets.md)

This is an end-to-end calculation for a family of periodic integer relations. It gives the free rank, every local Smith list, the growth rate of torsion and the contribution from primes appearing for the first time. The noncommuting Gaussian marks determine how many copies of a periodic relation survive. The prime-divisor calculation is classical. We give it explicitly to separate it from the geometric input. This is a finite cyclic problem, not an assertion about arbitrary analytic period families.

## 1. Data and result

Use one [CP112-G](gaussian-packets.md) packet at any finite stage, with its original lattice $L$ of rank $b$. Write $P_T,Q_{-T},R_0$ for the **primitive lattices** of the indicated three cuts. Use the same scalar threshold $T$ for the opposite cuts as in (1) there, and suppose there are no ties with $\pm T$. This holds almost surely for the Gaussian inputs. Put
$$
     D_N=\mathbf Z[z]/(z^N-1),\qquad N\ge1.
$$
The variable $z$ acts by the shift on the $N$ positions of an integral periodic sequence. Write $M[D_N]=M\otimes_{\mathbf Z} D_N$. For any $f,g\in\mathbf Z[z]$ take the quotient of $L[D_N]^3$ by the six column images
$$
 e_2 P_T[D_N],\quad e_3 P_T[D_N],\quad
 e_1 Q_{-T}[D_N],\quad e_3 Q_{-T}[D_N],\quad
 (1,1,0)^t R_0[D_N],\quad (f,g,1)^t R_0[D_N].                  \tag{1}
$$
Call it $C_N$. This is an ordinary abelian group presentation over the integers by writing the shifts as permutation matrices. Put $F=g-f$. Let $k$ count the positive signed word scores in the $P,Q$ splitting that exceed $|T|$. Then, simultaneously for all periods,
$$
       C_N\simeq D_N^{\,b/2-k}\ \oplus\
                     (D_N/(F))^{k}.                             \tag{2}
$$
It is an isomorphism of $D_N$-modules. In particular it works at the primes dividing $N$ as well. If $T$ is an independent centered normal of variance $\tau^2$ and the signed score variance is $\sigma^2>0$, then
$$
 \alpha=\mathbb E(k/b)=\frac{1}{\pi}\arctan(\sigma/\tau)
 \quad(\tau>0),\qquad \alpha=1/2\quad(\tau=0).                   \tag{3}
$$
In the equal-variance example exactly one quarter of the coefficient rank survives in this sense. The expectation and the normalized group measurements are unchanged by every independent replication of the packet in CP112-G. Formula (3) concerns the expectation, not a deterministic proportion for every sample.

**Proof.** Use the integral planes of CP112-G (3). On the $k$ active planes the cuts are the two axes and their diagonal. Quotient by the first four groups. In the first axis only row one survives and in the second only row two. On these two remaining coordinates the diagonal columns are $(1,1)^t,(f,g)^t$. Integral subtraction gives the single relation $g-f$. On an inactive plane one of the first two cuts is zero and the other is full. After the corresponding four pivots there are two coordinates in one row. The remaining relations generate the primitive diagonal because the first diagonal column has entry one in either possible row. The quotient is free of rank one. This proves (2) over the polynomial ring itself and after all substitutions. For (3), a uniform word gives score $\sigma Z$ with $Z$ standard normal. The event $\sigma Z>|\tau Z'|$ for independent normals is a planar sector of angle $2\arctan(\sigma/\tau)$. This proves (3). The whole proof is integral. A rational splitting would lose the Smith information.

## 2. A moving family of arithmetic indices

For $F$ with no zero among the $N$th roots of unity the free abelian rank is $N(b/2-k)$. The torsion subgroup has order
$$
            \left|\prod_{\zeta^N=1}F(\zeta)\right|^k.            \tag{4}
$$
Indeed complex diagonalization of the shift computes the determinant of multiplication by $F$ on the free abelian lattice $D_N$. The integral cokernel in (2) gives the individual elementary divisors by ordinary Smith reduction. When $F$ has no unit-circle zeros the normalized mean log order divided by $bN$ converges to $\alpha\int_0^1\log|F(e^{2\pi i x})|\,dx$ by the Riemann sum formula. This holds along **any** simultaneous growth of the number of copies and the period, because the expected multiplicity is exact at every stage. No determinant metric on the Gaussian input enters.

For the concrete case $f=a,\ g=z$ with integer $a\ge2$,
$$
        \operatorname{tors} C_N\simeq
                      (\mathbf Z/(a^N-1))^k .                  \tag{5}
$$
This follows by evaluation at $a$, including the case $a^N-1=1$. At every prime $p$ and depth $j\ge1$ the mean base-$p$ log size of the torsion modulo $p^j$, divided by $b$, is exactly $\alpha\min(j,v_p(a^N-1))$. In particular the mean total log order divided by $bN$ is $\alpha\log a+(\alpha/N)\log(1-a^{-N})$.

**Check on the comparison.** The column bound can see the relation itself. In the active plane, pass to the two quotient rows of the proof and eliminate the diagonal identity. The remaining periodic operator is the integral scalar matrix $S_N-aI$ where $S_N$ is cyclic shift. Its columns are rationally independent, so their successive saturation costs add to the full log index. For $N>1$, [CP111-D (5)](column-degree.md) with $\gamma=2$ and all prices one bounds the normalized mean cost on the active part by $\alpha N\log(1+a^2)/2$, improving the row allowance $\alpha N\log(1+a)$. Here the initial rows of that residual calculation are zero and the quadratic bound follows also by Hadamard. Equation (5) determines the exact answer. The packet identification before this calculation is what makes a scalar comparison possible simultaneously at all primes.

## 3. Fresh prime contribution, including composite periods

Take $a\ge2$ and $N\ge3$. Call a prime fresh if it divides $a^N-1$ and none of $a^d-1$ for $1\le d<N$. For each sample with $k>0$ these are precisely the new torsion primes of (1). When $k=0$ every torsion subgroup is zero and the formulas below still hold. Put $P$ equal to the largest prime divisor of $N$. With $\varphi$ the totient, the mean log order of the fresh-primary part divided by $b$ satisfies
$$
 \alpha\big(\varphi(N)\log a-\log(4P)\big)
 \ \le\ \frac1b\mathbb E\log|\operatorname{tors}_{\rm fresh} C_N|
 \ \le\ \alpha\big(\varphi(N)\log a+\log4\big).                  \tag{6}
$$
Every such prime is $1\bmod N$. For $k>0$ at least one exists for all $N\ge3$ except $a=2,N=6$. This last scalar assertion is the $b=1$ case in the usual notation for [Zsigmondy's theorem](https://doi.org/10.1007/BF01692444), unrelated to our lattice rank $b$.

Here are details. Put $\Phi_N(a)=\prod_{d\mid N}(a^d-1)^{\mu(N/d)}$ with $\mu$ the Möbius function. The error in replacing its log by $\varphi(N)\log a$ has absolute value at most
$$
 \sum_{d\ge1}-\log(1-2^{-d})\le\log 2+\tfrac43\sum_{d\ge2}2^{-d}
             =\log2+2/3<\log4 .
$$
The last inequality follows by strict convexity of $1/x$ on $[1,2]$ and its midpoint integral bound.

For odd $p\nmid a$ with $r$ the order of $a$ modulo $p$, the valuation of $a^d-1$ vanishes unless $r\mid d$, when it is $v_p(a^r-1)+v_p(d/r)$. This follows by expanding $(1+u)^q-1$ for a prime $q$, with $p\mid u$. The first term has strictly least valuation for $q\ne p$ and also for $q=p$ odd. In the divisor sum for $v_p\Phi_N(a)$ the constant term survives at $N=r$ and the other term contributes exactly one for $N=r p^j$, $j\ge1$, since $v_p(m)=\sum_{j\ge1}\mathbf1_{p^j\mid m}$. In the second case $p$ is the largest prime divisor of $N$ since $r\mid p-1$. For odd $a$ the valuations at $2$ are $v_2(a-1)$ for odd $d$ and $v_2(a^2-1)+v_2(d)-1$ for even $d$, by factoring each successive square. In the indicated range the contribution to $\Phi_N(a)$ is one factor of two for a power of two and none otherwise. Primes dividing $a$ never enter. Thus $\Phi_N(a)$ is the fresh product with its full valuations times either $1$ or $P$. This proves (6).

Finally $2^{\varphi(N)}\ge4P$ if $P\ge7$, since $\varphi(N)\ge P-1$. For $P=5$ the only cases with $\varphi(N)<5$ are $5,10$. For $P=3$ the only cases with $\varphi(N)<4$ are $3,6$, and for $P=2$ only $4$ needs checking. In these five cases use respectively $a^4+a^3+a^2+a+1$, $a^4-a^3+a^2-a+1$, $a^2+a+1$, $a^2-a+1$, $a^2+1$. They exceed $P$ except at $(2,6)$, where the value is three. This proves the claimed range directly.

For example at equal variances with $a=2$, period $12$, the active elementary divisors are $4095=3^2\cdot5\cdot7\cdot13$. Only $13$ is fresh and the normalized mean fresh log order is $\log(13)/4$. The period theorem uses no global planar selection or unproved Gaussian comparison. The scalar divisibility results are classical. The calculation here concerns the integral transfer, multiplicities and all-prime arithmetic of the specified noncommuting presentation.
