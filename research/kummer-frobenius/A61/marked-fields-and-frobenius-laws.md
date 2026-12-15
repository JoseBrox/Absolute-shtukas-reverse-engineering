# A302–305. The marked field, six radicals and the local Frobenius law

[A-051 checkpoint](../../../checkpoints/CP-A61-marked-fields-and-frobenius-laws.md) · [Source audit and effective estimates](endpoint-and-source-audit.md) · [Exact checks](../../../computations/CP-A61/check.py)

**Proved here, independent review pending.** These algebraic results use the AT-1 curve and the field from [A300](../A60/octic-base-and-degree128-ray-readout.md). They require neither an analytic zero theorem nor a solution of A301. Write

$$
 \lambda=96/215,\quad \mu=119/215,\quad
 E:\ Y^2=X(X-1)(X-\lambda),\qquad S=\{2,3,5,7,17,43\}.
$$

Put $D_n=\mathbf Q(E[2^n])$, $D_\infty=\bigcup D_n$. The marked basis lifts $A_2=(0,0),B_2=(1,0)$, with subscripts on **points** giving their orders. For $m\ge3$ let $M=2^m$. Take compatible roots of

$$
 {\bf a}=(2,\lambda^{-1},\mu,3,5,7)
$$

and write $P_m=\mathbf Q({\bf a}^{1/M})$ for the field of one such tuple. In statements involving inclusions keep these choices fixed. They need not be real. Let $K$ be the field of the cyclic kernel $\langle A_{16}\rangle$, $x(A_8)$ and the point $B_8-A_8$ together. We obtain

$$
 [K\cap P_m:\mathbf Q]=16,\quad
 K\otimes_{\mathbf Q}P_m\simeq (K P_m)^{32},\quad
 K P_m=P_m\big(\zeta_8,\sqrt{1+\sqrt\mu}\big).
$$

The exponent 32 denotes a product of fields. Using the intersection degree to count tensor factors would give the wrong answer. We also compute the full integral Smith forms and all local permutation factors.

The extra square test also supplies one of the [independent split class characters in A309](split-class-quotients.md).

## A302. Exact translations, including the infinite division kernel

[CB77, opening proposition](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c3d9cb0018d18d7d152a397ba505eadb15a26a94/research/grh-comparison/56-division-field-and-primal-lifting.md) gives the full image

$$
 \Gamma=\{(a,b;c,d):a\text{ odd},\ b,c\text{ even},\ d\equiv1\bmod4\}
$$

in the actual marked basis. Its four generators are $\operatorname{diag}(-1,1),1+2E_{12},1+2E_{21},\operatorname{diag}(5,1)$. Write $\Gamma_n$ for reduction modulo $2^n$. The determinant is the action on the roots of unity by the Weil pairing. Thus $|\Gamma_n|=2^{4n-5}$ for $n\ge2$ and $D_\infty$ contains every two-power root of unity.

Here are short formulas for the octic inclusions used in A57–60. Use the duplication functions in [A210 §1](../../../checkpoints/CP-A36-strict-714-stable-rank.md),

$$
 f_0(Q)=\frac{x(Q)^2-\lambda}{2y(Q)},\qquad
 f_1(Q)=\frac{(x(Q)-1)^2-\mu}{2y(Q)}.
$$

Their squares are $x(2Q)$ and $x(2Q)-1$. Translation by the corresponding two-torsion point preserves the function and translation by the other negates it, by substitution. Write $w=x(B_8)-1,\ s=x(B_4)-1$. Then $s^2=\mu$ and

$$
 (w^2-s^2)^2=4sw(w+1)(w+s^2),\qquad
 (w-s)^4=4s(1+s)^2w^2.
$$

The first is duplication after translation of the coordinate by 1. Expansion gives the second. Hence

$$
 y_0=\frac{w-s}{\sqrt2\, f_0(B_8)f_1(B_{16})},\qquad
 y_0^4=s,\qquad y_0^8=\mu .
$$

All denominators are nonzero by the point orders and $\lambda\mu\ne0$. Use $X'=1-X,\ Y'=iY$ to exchange the two marks and replace $\lambda$ by $\mu$. The same formula on that curve, inverted, gives $x_0^8=\lambda^{-1}$. These roots are in $D_4$ and their squares are in $D_3$. Changing choices multiplies them by powers of $\zeta_8$. This argument only needs inclusions and specified actions. We do not change the linked signs of A57–60.

**Translation theorem.** On $G_{D_\infty}$ the image of the six Kummer coordinates modulo $M$ is exactly

$$
 H_m=2\mathbf Z/M\times8\mathbf Z/M\times8\mathbf Z/M
                    \times(\mathbf Z/M)^3.                                      \tag{302.1}
$$

The same holds over $D_n$ whenever $n\ge\max(4,m)$. For the full compositum $D_nP_m$ the marked group is exactly

$$
 \{(g,v)\in\Gamma_n\times(\mathbf Z/M)^6:
          (v_1\bmod2,v_2\bmod8,v_3\bmod8)=\epsilon(g)\},\qquad
 (g,v)(g',v')=(gg',v+\det(g)v'),                                      \tag{302.2}
$$

where $\epsilon$ records the actual action on $\sqrt2,x_0,y_0$ in the chosen root convention. For any tuple take $x_0,y_0$ to be its eighth roots. The order is $2^{4n+6m-12}$. The finite group used as a sufficient overgroup in A210 had weaker quartic congruences.

**Proof.** The listed rational numbers form a basis for the free group of positive rational $S$-units, by solving for 43 and 17 successively. Suppose $b=\prod a_i^{t_i}$ has an $M$-th root in $D_\infty$. Its Kummer cocycle $k$ factors through $\Gamma$. For the central scalar $5I$ the cocycle identity gives

$$
 24 k(g)=(\det g-1)k(5I).
$$

Thus $24[k]=0$ and $8[k]=0$ by odd invertibility. Equivalently a suitable root of unity times the eighth power of the chosen root is rational. The valuations imply $2^{m-3}\mid t_i$ for all $i$. In particular the contributions of $x_0,y_0$ can be divided out completely.

For the other four coordinates, if any coefficient is nonzero modulo $M$, divide by their common power of two to obtain a rational number $b'$ with an odd exponent and a $2^j$-th root in $D_\infty$, $j\ge1$. Any root-of-unity discrepancy can be removed there. Its squareclass must be 2. Indeed the four independent classes $-1,\lambda,\mu,2$ give all quadratic characters by the four generators, and the 17 and 43 valuations and the sign eliminate the first three classes on this four-coordinate subgroup. If $j\ge2$ the fourth-root cocycle $k'$ has $k'(\operatorname{diag}(5,1))$ odd, since determinant 5 negates $\sqrt2$. Commutation with $\operatorname{diag}(-1,1)$ would give $2k'(\operatorname{diag}(5,1))=0\bmod4$, impossible. Thus $j=1$ and only the coefficient of 2 can be nonzero, at $M/2$. This identifies the full annihilator of the translation image. Finite character duality gives (302.1). The inclusions already hold over $D_n$, so the image there is squeezed between identical groups. Surjectivity onto $\Gamma_n$ and the ordinary Kummer law prove (302.2).

## A303. Intersection, tensor product and normal closure

Let $x,y$ denote the actual chosen eighth roots in $P_m$ of $\lambda^{-1},\mu$. The field $R_0=\mathbf Q(\sqrt2,x,y)$ has degree 128. Indeed $P_m$ is equivalently generated by one $M$-th root of each of the six primes, by the integral change of basis above. Adjoin the root of 2 first and the other roots successively. Every new prime is unramified in the preceding fields by the binomial discriminants, so Eisenstein gives $[P_m:\mathbf Q]=M^6$. In particular all tuples are conjugate, and all 128 choices for the three smaller roots occur. We have $R_0\subset D_4$.

In $\Gamma_4$ the stabilizer of $K$ is

$$
 J=\{c=0\bmod16,\ a=\pm1\bmod8,\ d=1\bmod8,\ b=a-1\bmod8\},
$$

by the three defining marks in A300. It has order 16. Put

$$
 J_0=\{\operatorname{diag}(a,d):a,d\in\{1,9\}\},\quad
 U=(1,8;0,1),\quad R=(7,6;0,1).
$$

$J_0$ is central since $\Gamma$ is trivial modulo two. The four cosets of $J_0$ in $J$ have representatives $1,U,R,UR$. In particular $[K:\mathbf Q]=128$. The formulas in A302 give the following actions.

- $J_0$ fixes all three roots. Adding the corresponding two-torsion point to the point of order 16 leaves its duplication function unchanged.
- $U$ fixes $\sqrt2,x$ and negates $y$, since $B_{16}$ acquires $A_2$.
- $R$ fixes $\sqrt2$, inverts $\zeta_8$, and acts on $x,y$ with exponents $a_*,b_*$, respectively, in powers of $\zeta_8$. Here $a_*$ is even and $b_*$ odd. Indeed $A_4$ goes to $-A_4$ and $B_4$ to $B_4+A_2$, so the first fourth power is fixed and the second negated. This parity is unchanged by changing the two roots.

It follows that the stabilizer in $J$ of **every** triple is $J_0$. Put $A=D_4^{J_0}$, normal of degree 512. We get $K R_0=A$ for every embedding of $R_0$. Also

$$
 A=D_3(x,y)=\mathbf Q(\zeta_8,x,y,v),\qquad v^2=1+y^4 .                    \tag{303.1}
$$

For the first equality the kernel of reduction modulo 8 acts on the two roots by precisely the two off-diagonal signs, using $U$ and its transpose as in A302. For the second, $\mathbf Q(\zeta_8,x^2,y^2)$ has degree $4\cdot 4^2=64$ by Kummer theory over $\mathbf Q(\zeta_8)$ and the valuations at 3 and 7. These fourth roots lie in $D_3$. The element $\operatorname{diag}(5,5)\bmod8$ fixes them and $\zeta_8$ but negates $f_0(B_8)$, whose square is $1+s$. Here one can use $f_0(A_8)^{-1},f_1(B_8)$ for the fourth roots, up to fourth roots of unity. Replacing $s$ by $-s$ does not change the resulting extension as $(1+s)(1-s)=\lambda$. This accounts for all of $D_3$ of degree 128 and proves (303.1).

By (302.1), $[D_nP_m:D_n]=M^6/128$ for $n\ge\max(4,m)$. As $D_n$ is normal, $P_m\cap D_n=R_0$, hence $P_m\cap A=R_0$. It follows that

$$
 F_m:=K P_m=A P_m=P_m(\zeta_8,v),\qquad [F_m:P_m]=4 .
$$

To compute $K\cap P_m=K\cap R_0$, put $e=a_* b_*^{-1}\bmod8$ with $0\le e<8$. Then $e$ is even, and $\sqrt2,x y^{-e}$ are fixed by $J$. Their field has degree 16 by the valuation at 3 of $\lambda^{-1}\mu^{-e}$ over $\mathbf Q(\sqrt2)$. Conversely there exists an element of $\Gamma_4$ fixing the chosen triple and inverting $\zeta_8$ by conjugating complex conjugation from a real choice. Its product with $R$ acts by a translation of order eight on the pair of root exponents, since the second increment is odd. The orbit of the triple under the group generated by $J$ and the stabilizer of the chosen triple in $\Gamma_4$ therefore has at least eight members. By Galois correspondence $[R_0:K\cap R_0]\ge8$. Thus

$$
 K\cap P_m=\mathbf Q(\sqrt2,x y^{-e}).
$$

For each embedding of $K$, the compositum with $P_m$ is still $A P_m$ because $K R_0'=A$ for every conjugate $R_0'$ and $A$ is normal. The separable tensor product over $P_m$ therefore has $128/4=32$ factors, all isomorphic over $P_m$ to $F_m$. There is no canonical numbering.

The normal closure of $F_m$ is $B_m=F_m(\zeta_M)$ since $A$ is normal and $P_m$ contains the binomial generators. The conjugates of the roots of 2 alone require $\zeta_M$. Its degree and the next cyclotomic step are

$$
 [B_m:\mathbf Q]=2^{7m-1},\qquad
 C_m=B_m(\zeta_{2M}),\qquad [C_m:B_m]=2 .                                \tag{303.2}
$$

Indeed by (302.2) the subgroup fixing $F_m$ in $D_nP_m$, $n\ge\max(4,m+1)$, consists of $v_{\rm Kum}=0$ and $g\bmod16\in J_0$. All such $g$ occur. Their determinants modulo $2M$ range over exactly $1+8\mathbf Z$ modulo $2M$, by diagonal matrices. This proves both formulas, including $m=3$.

## A304. Integral and metric comparison

Under any of the preceding rational product identifications set

$$
 \mathcal I_m=[\mathcal O_{F_m}^{32}:\mathcal O_K\otimes_{\mathbf Z}\mathcal O_{P_m}].
$$

On the full sets of complex embeddings the comparison permutes coordinates, by pairing embeddings of the two inputs. Thus for the sum-of-squares norm counting both members of each complex pair it is an isometry of the real Hilbert tensor product, with conjugation respected. This also holds with the total-dimension average on both sides. The trace matrix of a product basis is a Kronecker product. The change-of-basis determinant gives

$$
 \mathcal I_m^2=|\Delta_K|^{M^6}|\Delta_{P_m}|^{128}/|\Delta_{F_m}|^{32}.
$$

It is an isomorphism integrally off $S$, by finite étaleness. For the odd primes in $S$ the **entire** cokernel at $q$ is elementary abelian of dimension

$$
 \dim_{\mathbf F_q}\operatorname{coker}_q=
 \begin{cases}
 56 M^6 & q=3,5,43,\\
 48 M^6 & q=7,17.
 \end{cases}                                                            \tag{304.1}
$$

**Proof.** At these primes all ramification is tame. In $P_m$ every local ramification index is $M$ by extracting the root of $q$ after the other, unramified, roots. In $A$ inertia has order eight. Indeed in (303.1) the two root exponents of a generator are an odd unit times the simultaneous valuations of $\lambda^{-1},\mu$ modulo eight. This follows by extracting unit roots over the maximal unramified extension and using a common eighth root of the uniformizer. One valuation is odd. The extra $v$ gives no further ramification, since the valuation of $1+y^4$ after that step is even. For negative valuation of $\mu$ it equals the valuation of $y^4$, for positive valuation it is zero, and in the unit case use $(1+y^4)(1-y^4)=\lambda$ and $q\ne2$.

In $A/K$ the fixing group is $J/J_0$. Only $1,U$ can occur in its intersection with inertia, by the action on $\zeta_8$. The unique involution in inertia acts by the two valuation parities as signs on $x,y$, and fixes $v$ since its generator squared already fixes $y^4$. At 7 and 17 it is $U$ (which fixes $v$ by its action on $B_8$), and at the other three primes it moves $x$. Since $U$ is central modulo 16 this holds above every place. The local ramification index $e_q$ of $K$ is therefore 4 at 7 and 17 and 8 elsewhere in this list.

Extend faithfully flatly to the completed maximal unramified local base with valuation ring $O$. Each pair of branches becomes $O[q^{1/e_q}]$ and $O[t]$, $t^M=q$, by absorbing units into the uniformizers. Over $O[t]$ the comparison with the normalization evaluates a power basis at the $e_q$ roots $\xi t^{M/e_q}$. The root-of-unity matrix is invertible, so the elementary divisors over $O[t]$ are $t^{jM/e_q}$ for $0\le j<e_q$. Each exponent is less than $M$, giving a cokernel killed by $q$ of length $M(e_q-1)/2$ over $O$. Multiplying by $(128/e_q)(M^6/M)$ proves (304.1).

### A304 at 2. Full Smith factors

The multiplicities of valuations $0,1,2,3,4$ in the dyadic Smith form, including units, are respectively

$$
 \boxed{(24,32,16,32,24)\,M^6.}                                             \tag{304.2}
$$

In particular
$$
 |\Delta_K|=2^{512}(3\cdot5\cdot43)^{112}(7\cdot17)^{96},\qquad
 \mathcal I_m=|\Delta_K|^{M^6/2}.
$$

We give the local calculation in detail. Since $\mu\equiv1\bmod32$ it has an eighth root in $\mathbf Q_2$ by three successive square roots on the principal units (squaring maps $1+2^a\mathbf Z_2$ onto $1+2^{a+1}\mathbf Z_2$ for $a\ge2$ by lifting one digit at a time). Choose $s=\sqrt\mu\equiv1\bmod16$. Then $(1+s)/2\in1+8\mathbf Z_2$ is a square. Thus (303.1) gives at 2

$$
 L=\mathbf Q_2(\zeta_8,\lambda^{1/8})
$$

as every completion of $A$. Every decomposition group fixes at least one of the eight roots of $\mu$. Each nonidentity element of $J/J_0$ moves all eight, by the actions above. Thus each completion of $K$ at 2 is already $L$. Every completion of $P_m$ contains $L$, since it contains $\sqrt2,\sqrt{15}$, hence $i$ by $-15\equiv1\bmod8$, and a chosen eighth root of $\lambda^{-1}$.

Write $u=3/215\equiv5\bmod8$, $k=\mathbf Q_2(W)$ with $W^2=u$. This is unramified quadratic, as the polynomial of $(1+W)/2$ reduces to $X^2+X+1$. Choose $t=\lambda^{1/8}/\sqrt2$ and the sign of $W$ so $t^8=2u$, $t^4=\sqrt2\,W$. Then $L=k(t,i)$ and $k(t)/k$ is Eisenstein of degree 8. In the valuation with $t$ of value 1 put

$$
 w=1+\sqrt2+t^6+t^7 .
$$

We have $v_t(w^2+1)=15$. Indeed $2\sqrt2+t^{12}=2\sqrt2(1+W^3)$ and $2t^6+t^{14}=2t^6(1+u)$ have value greater than 15. The unique remaining minimum is $2t^7$. The factors $i-w,-i-w$ differ by an element of value 8, hence both have value $15/2$. Consequently $L/k(t)$ is totally ramified quadratic and

$$
 \pi=(i-w)/t^7
$$

is a uniformizer of $L$. Write $v_L(\pi)=1$, so $v_L(t)=2$, $v_L(2)=16$. The relative different over $k(t)$ has exponent 2 by $v_L(2i/t^7)=2$ (a uniformizer generates the integers in a totally ramified local extension). The preceding different has exponent $v_t(8t^7)=31$. Therefore $d(L/\mathbf Q_2)=2+2\cdot31=64$, $e=16$, $f=2$, and the four primes of $K$ give discriminant exponent $4\cdot2\cdot64=512$.

Label the 16 conjugates over $k$ by $j=2a+b$, $0\le a<8$, $0\le b<2$, using $t\mapsto\zeta_8^a t$, $i\mapsto(-1)^b i$. All occur by the degree and normality. Their pairwise distances satisfy

$$
 v_L(\pi_j-\pi_l)=2^{1+v_2(j-l)}\quad(j\ne l).
$$

For comparison with the identity, multiply the difference by $(\zeta_8^a t)^7$. The numerator is

$$
 ((-1)^b-1)i-((-1)^a-1)\sqrt2
 -(\zeta_8^{6a}-1)t^6-(\zeta_8^{7a}-1)t^7
 -(\zeta_8^{7a}-1)(i-w).
$$

For $b=1$ the first term uniquely minimizes at 16. For $b=0$ and $a$ odd, twice odd, or four, the fourth term uniquely minimizes at 18, 22 or 30, using valuations $4,8,16$ for a primitive eighth, fourth or second root minus one. Subtract 14. For a general pair the same computation applies after moving one conjugate to the identity, since the relative exponent on $t$ is the difference of the exponents times a unit modulo eight and the relative sign on $i$ is the sign difference. The [checker](../../../computations/CP-A61/check.py) independently evaluates the 15 numerator valuations by exact degree-32 multiplication determinants.

As at the odd primes extend the unramified base and take a branch from $P_m$ with ramification index $e'$ divisible by 16. On each of the eight branches from $K$ evaluate at the 16 conjugates, this time in the monic Newton basis $\prod_{l<j}(X-\pi_l)$. The diagonal valuations in $v_L$ are

$$
 n_j=2j+2\lfloor j/2\rfloor+4\lfloor j/4\rfloor+8\lfloor j/8\rfloor,
 \quad 0\le j<16 .
$$

Indeed among $1,\ldots,j$ the counts divisible by $2,4,8$ give the three extra terms. At any row $i\ge j$ the differences $i-l$ are $j$ consecutive positive integers, so none of these counts is smaller. Dividing the columns by the diagonals therefore gives a lower unitriangular integral matrix. The Smith valuations over the branch are $(e'/16)n_j$.

For $n_j=16q+r$, $0\le r<16$, restriction to the unramified base gives valuations $q$ and $q+1$ with multiplicities $(16-r)e'/16$ and $re'/16$. This follows by filtering the cyclic branch quotient by powers of 2, each full layer having length $e'$. Sum over the eight branches of $K$ and use $\sum e'=M^6$ over the split unramified base for $P_m$. The list

$$
 (0,2,6,8,16,18,22,24,40,42,46,48,56,58,62,64)
$$

gives (304.2). Together with (304.1) this proves the index formula. For the odd discriminant exponents of $K$ use $128(1-1/e_q)$ by tameness.

In particular the finite length weighted by $\log p$ divided by $128M^6$ is exactly $\frac12\log\operatorname{rd}(K)$, where $\operatorname{rd}(K)=|\Delta_K|^{1/128}$. It persists at every depth despite the real isometry. The ranks of the image modulo 2, modulo $3,5,43$, and modulo $7,17$ are respectively $24M^6,72M^6,80M^6$. These calculations concern actual rings of integers and their Euclidean metrics. They give no general realization of the released degree functional.

## A305. All Euler factors and the infinite sequence of prime counts

For $p\notin S$ and $j\ge1$ put $Q=p^j$, $h=\min(m,v_2(Q-1))$. Let $N_{m,j}(p)$ be the number of fixed points of arithmetic Frobenius to the $j$th power on the embeddings of $F_m$. It is zero unless all the following tests pass.

1. $h\ge3$.
2. $q^{(Q-1)/2^h}=1$ in $\mathbf F_Q$ for **every** $q\in S$.
3. For $s^2=\mu$ in $\mathbf F_Q$, $1+s$ is a square there.

If they pass, $N_{m,j}(p)=4\cdot 2^{6h}$. Indeed the first test is necessary for $\zeta_8$. The six prime radicals each have exactly $2^h$ choices when soluble, by cyclicity. Their joint embeddings are unconstrained by the degree $M^6$. On such an embedding $y^4$ is one of the two square roots of $\mu$, and the third test is independent of the choice because $\lambda$ is a nonzero square. Over that embedding there are two choices of $\zeta_8$ compatible with $\sqrt2$ and two of $v$, independently by (303.1) and $[F_m:P_m]=4$. These tests work on the reduced generators. Adjoining the six roots successively, then $i$ (since $\sqrt2$ is present), then $v$ gives monic equations of the full degrees with unit discriminants off $S$. For $v$ use $(1+y^4)(1-y^4)=\lambda$. Thus the orders give the full étale algebra there.

Write $\mu_{\rm Mob}$ for the Möbius function. The number of primes of $F_m$ above $p$ of residue degree $f$ and the local polynomial for the permutation representation are respectively

$$
 b_f=\frac1f\sum_{d\mid f}\mu_{\rm Mob}(f/d)N_{m,d}(p),\qquad
 \prod_f(1-T^f)^{b_f}.
$$

These follow by counting cycles. At excluded primes one must use inertia invariants for the Artin polynomial.

For four explicit checks all six rational primes have odd order modulo $p$. In the table $s=\mu^{(u+1)/2}\bmod p$ for $u$ the odd part of $p-1$.

| $p$ | $v_2(p-1)$ | $s$ | sign of $1+s$ | $N_{m,1}(p)$ for $m\ge4$ |
|---:|---:|---:|:---:|---:|
| 12280969 | 3 | 382837 | $-$ | 0 |
| 290710009 | 3 | 69211085 | $+$ | $4\cdot2^{18}$ |
| 1043692561 | 4 | 171329469 | $+$ | $4\cdot2^{24}$ |
| 2399240881 | 4 | 310789058 | $-$ | 0 |

The checker verifies primality by trial division and checks both signs. It independently tests the halves of two independent order-four points, including actual doubling on positive cases. These are witnesses, with no minimality claim.

### Ramified factors of the same permutation representation

For $q\in S$, each prime in $F_m$ has the following $(e,f)$ over $q$.

$$
 (e,f)=
 \begin{cases}
 (M^3/4,2) & q=2,\\
 (M,2^{\max(1,m+1-v_2(q+1))}) & q\ne2.
 \end{cases}                                                            \tag{305.1}
$$

The local polynomial on inertia invariants is $(1-T^f)^{4M^6/(ef)}$. Indeed each local branch has $f$ inertia orbits cyclically permuted by Frobenius, by the cosets of inertia in the local decomposition action on the embeddings. This includes the true ramified contribution omitted by the prime weights.

For odd $q$, another prime of $S$ is a nonsquare unit modulo $q$ (use 2 at $3,5,43$ and 3 at $7,17$). All unit roots are unramified. A root of this nonsquare forces the residue order to contain the full two-part $2^{m+v_2(q-1)}$. This is also sufficient to contain **all** the unit roots by cyclicity and Hensel lifting. The least degree follows by factoring $q^{2^b}-1$ successively for $b\ge1$. The root of $q$ then gives index $M$. The residue field already contains $\zeta_8$. Moreover $v$ of (303.1) belongs to this completion of $P_m$. At 7 and 17 its square is a principal unit, at 5 and 43 its square is $y^4$ times a principal unit, and at 3 one choice of $1\pm y^4$ is 2 times a principal unit and their product is $\lambda$. All these have the required square roots. Thus every such prime splits completely in $F_m/P_m$.

At 2 the splitting in $F_m/P_m$ follows from A304. Every completion of $P_m$ is
$$
 L_m=\mathbf Q_2(\zeta_{2M},2^{1/M},5^{1/M}).
$$
Indeed $5$ generates $1+4\mathbf Z_2$ topologically, by $v_2(5^{2^a}-1)=a+2$. Hence modulo $M$-th powers the local multiplicative group is generated by $2,5,-1$. Since $-3\in1+4\mathbf Z_2$, a chosen root of 3 together with a chosen root of 5 gives an $M$-th root of $-1$, necessarily primitive of order $2M$. This also proves the reverse inclusion.

Over the totally ramified cyclotomic subfield of degree $M$ the two Kummer generators have independent orders $M/2,M$. Indeed $\sqrt5$ is unramified quadratic, $\sqrt2$ is present, and no fourth root of 2 lies in an abelian extension of $\mathbf Q_2$. For the last fact, $\mathbf Q_2(2^{1/4})$ is Eisenstein of degree four and does not contain $i$. Over $\mathbf Q_2(\sqrt2)$ neither $-1$ nor $-1/\sqrt2$ is a square, by the rational squareclasses and odd valuation respectively. Thus the quartic is not normal. For a mixed relation divide the two exponents by their common power of two as in A302. An odd exponent of 5 is excluded at the square-root step. At the fourth-root step an even exponent of 5 could contribute a factor of $\sqrt5$ if it is twice odd. In that case the radicand has squareclass 2, and the same commuting-automorphism obstruction still excludes it. Explicitly, on the cyclotomic group use the automorphisms of exponents 5 and $-1$. The former has odd fourth-root cocycle value because it negates $\sqrt2$, and their commutation would double that odd value to zero modulo four. Thus only the relation contributed by $\sqrt2$ remains.

Consequently $[L_m:\mathbf Q_2]=M^3/2$. The residue Galois group is a quotient of the Kummer subgroup since the cyclotomic field is totally ramified. Conjugation by a lift of cyclotomic inversion inverts the translations, so the cyclic residue quotient has exponent at most two. It contains the unramified quadratic from $\sqrt5$, giving $f=2$ and (305.1).

### All depths at once

Put $Z_m=N_{m,1}(p)$, $m\ge3$. Exactly one of the following sequences occurs. Here “split” means completely split.

| Condition on $p$ | Values | Natural density |
|---|---|---:|
| Does not split in $B_3$ | always zero | $1-2^{-20}$ |
| Splits in $B_h$ but not $C_h$, $h\ge3$ | $4\cdot2^{6\min(m,h)}$ | $2^{-7h}$ |
| Splits in $C_h$ but not $B_{h+1}$, $h\ge3$ | $4\cdot2^{6m}$ through $h$, then zero | $(63/64)2^{-7h}$ |

Indeed $B_h\subset C_h\subset B_{h+1}$, and the sequence of splitting conditions must stop since $p-1$ has finite valuation. At $B_h$ the tests through level $h$ hold, while $C_h$ asks in addition for one more cyclotomic digit. If it fails the order tests have stabilized. If it holds but the next radical step fails, the number becomes zero permanently. The densities are immediate from (303.2) and classical Chebotarev. Every union also has the sum of the densities, since the unexamined tail from $h=H$ is contained in splitting in $B_H$, of density $2^{1-7H}$.

In particular the density of rational primes with a degree-one prime in **every** $F_m$ is

$$
 \sum_{h\ge3}2^{-7h}=\frac1{2080768}.
$$

Equivalently these primes are $1\bmod8$, all six primes in $S$ have odd order, and the extra square test holds. At fixed $m$ the final nonzero mass for $h\ge m$ is $2^{1-7m}$ and the mean of $Z_m$ is exactly one. This statement about densities does not interchange unbounded moments and prime limits. [A306–308](endpoint-and-source-audit.md) give the precise released-source comparison and a quantitative bound uniform over **all** events of the infinite sequence.
