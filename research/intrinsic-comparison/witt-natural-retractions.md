# Natural integral retractions of the ungraded Witt Frobenius

F0.7a / F0.7b · D-019 · [Chapter 65](../../manuscript/65-witt-frobenius.md) · [length-graded comparison](witt-length-grades.md)

**Problem.** The divided Frobenius has a left inverse on each augmentation layer. How much does an inverse cost before passing to the layers? Let $\Gamma(L)$ be the integral Hopf algebra of Chapter 65, $L$ an arbitrary finite free abelian group, $d,m\ge1$, and $A_m:\Gamma_d(L)\to\Gamma_{md}(L)$ the Adams/Witt Frobenius pullback. Call an integer $N$ admissible if there is a family of homomorphisms of abelian groups
$$
R_L:\Gamma_{md}(L)\to\Gamma_d(L),\qquad R_L A_m=N\,1,
$$
natural for **every** integral linear coefficient map. Neither a multiplicative inverse nor a retraction of the entire tower is required. The admissible integers are an ideal $D_{m,d}\mathbf Z$.

**Theorem.** For every $m,d$,
$$
m^d\prod_{p\mid m}p^{\lfloor d/p\rfloor}
\quad\bigm|\quad D_{m,d}\quad\bigm|\quad
m^d\prod_{p\mid m}p^{v_p(d!)}.
$$
Thus the answer at a prime $p\mid m$ is exact if $d<p^2$. No other primes occur. In particular at weight two the exact integer is $m^2\gcd(2,m)$, and at weight three it is $m^3\gcd(6,m)$. There is an extra factor of two for even $m$ already at weight two; a layer-by-layer division by $m^2$ misses it. This concerns naturality across labels, not the existence of a splitting on one chosen free lattice.

## 1. Upper bound on an actual retraction

Write $[a]H=H^a$ for scalar action on a curve, integral for $a\in\mathbf Z$ and defined rationally for $a\in\mathbf Q$. The Verschiebung pullback satisfies $V_m^* A_m=[m]$ by Chapter 65, so $[1/m]V_m^*$ is a rational natural retraction. On a basis generator of weight $j$ its denominator after applying $V_m^*$ is bounded using the coefficient of $t^j$ in $(1+U(t))^{1/m}$, $U=H-1$. The relevant factors are $\binom{1/m}{k}$, $k\le j$. For $p\mid m$ their valuations are $-k v_p(m)-v_p(k!)$; for $p\nmid m$ they are $p$-integral (approximate $1/m$ by ordinary nonnegative integers in $\mathbf Z_p$). In a product of total weight $d$ the sum of the $k$'s is at most $d$ and the product of their factorials divides $d!$. This proves that the upper-bound integer clears the natural retraction on the full weight, on every lattice.

## 2. A polarization test and a direct weight-two proof

If an input monomial contains $k>d$ factors, split the factors onto $k$ distinct labels. Zeroing any of the labels kills the input. By naturality it kills the output as well, but no nonzero polynomial of total weight $d$ can depend in every monomial on $k>d$ labels. Fold the labels back: $R$ kills $(I^{d+1})_{md}$. More generally split the coefficient lattice into marked groups. Project the output to total weight $d_i$ in group $i$. This composite kills any input having more than $d_i$ factors in that group: separate the factors in that group before folding them together. Projection to group weights is natural for these splitting, zeroing and folding maps. This argument assumes naturality of $R$ only under **linear coefficient maps**, not under arbitrary algebra maps.

The weight-two calculation can be read independently of §3. Since $A_m h_1=P_m\equiv m h_m\pmod {I^2}$, applying $R$ to $A_m h_1^2$ gives $m^2 R(h_m^2)=N h_1^2$. Thus $m^2\mid N$. Newton's identity $P_k=k[t^k]\log H$ gives on one label
$$
 A_m h_2=\tfrac12(P_m^2+P_{2m})
 \equiv m h_{2m}-m\sum_{1\le i<m}h_i h_{2m-i}+\tbinom m2 h_m^2\pmod{I^3}.
$$
Apply $R$ and take the coefficient of $h_1^2$ modulo $m$. It gives $m\mid\binom m2(N/m^2)$, forcing $2m^2\mid N$ when $m$ is even. For sufficiency, $[1/m]h_2=h_2/m+(1-m)h_1^2/(2m^2)$ and $[1/m]$ scales products of weight-one labels by $1/m^2$. Thus the stated integer is sufficient on the full ungraded weight.

## 3. A prime block and the general lower bound

Fix $p\mid m$ and work over $\mathbf Z_{(p)}$. On one label write $H(z)=1+U(z)$, and let $E$ retain the terms whose exponent in $z$ is divisible by $m$. Over $\mathbf Q$,
$$
 A_m[1/m]h_p=[z^{mp}]\exp(E\log H(z)).
$$
Indeed $\log H=\sum_{j\ge1}P_j z^j/j$, and $A_mP_j=P_{mj}$, with $[1/m]$ scaling each ghost by $1/m$.

**Prime block.** This coefficient is $p$-integral modulo $I^{p+1}$. In lengths below $p$, all denominators in the truncated exponential and logarithm are prime to $p$. In length exactly $p$, multiplying by $p$ and reducing modulo $p$ leaves only the contribution of the length-$p$ term of the logarithm and the $p$-th power term from the exponential. Their sum is
$$
 E(U^p)-(EU)^p
$$
in characteristic $p$, by $(p-1)!\equiv-1\pmod p$ (the signs also agree for $p=2$). Its coefficient at weight $mp$ vanishes: the only term of weight $mp$ in either $p$-th power is $h_m^p$, which $E$ retains. No denominator of higher $p$-order was present.

Now $v=p m^p [1/m]h_p$ is an integral vector over $\mathbf Z_{(p)}$; the coefficient of $h_1^p$ is the unit $p m^p\binom{1/m}{p}$. Its image by $A_m$ is divisible by $p m^p$ modulo $I^{p+1}$ by the prime block. In a separate weight-one block the vector $h_1$ has unit coefficient and $A_m h_1$ is divisible by $m$ modulo $I^2$.

Write $d=tp+s$, $0\le s<p$. Take $t$ distinct labels bearing $v$ and $s$ further labels bearing $h_1$, and multiply. In the output of $R$ project to group weights $(p,\ldots,p,1,\ldots,1)$. By §2 the composite kills all contributions exceeding length $p$ or 1 in the corresponding separate group. On the truncated input, $A_m$ of the product is therefore divisible by $(p m^p)^t m^s=p^t m^d$. Applying $R$ and projecting gives $N$ times the original product, which has a $p$-unit coefficient. This proves $v_p(N)\ge d v_p(m)+t$, as required. Empty families of either type are allowed.

## 4. The first prime-square case: $D_{2,4}=128$

The bounds above leave $64$ and $128$. Here is an integral congruence certificate excluding $64$. For a multiset of pairs $(a_i,t_i)$ let $r$ of that multiset denote the coefficient of $\prod_i h_1(e_i)^{t_i}$ in $R(\prod_i h_{a_i}(e_i))$ on distinct labels. Order is immaterial by naturality. In the following five abbreviations subscripts are the $t_i$, exponents denote multiplicity of pairs:
$$
 x=r(1_1^2,3_1^2),\quad y=r(1_1,2_1^2,3_1),\quad
 z=r(2_1^4),\quad w=r(2_1^2,4_2),\quad v=r(4_2^2).
$$

For each table row evaluate $R A_2-N$ on $\prod_i h_{a_i}(e_i)$ and take the coefficient of $\prod_i h_1(e_i)^{t_i}$. It vanishes. The right column is the indicated multiple of that evaluation **modulo 128**.

| $a$ | $t$ | Multiplier | Result |
| --- | --- | ---: | --- |
| $(1,3)$ | $(2,2)$ | $64$ | $64x$ |
| $(2,2)$ | $(2,2)$ | $-16$ | $-64x+64y-16z-64w-64v$ |
| $(1,1,2)$ | $(1,1,2)$ | $-8$ | $64y-32z-64w$ |
| $(4)$ | $(4)$ | $-64$ | $-64v$ |
| $(1,1,1,1)$ | $(1,1,1,1)$ | $3$ | $48z-3N$ |

For reproducibility, the entire expansion rule for the table is as follows. In input slot $i$ expand $A_2h_{a_i}=[u^{2a_i}]H(u)H(-u)$. A resulting product $h_{b_1}\cdots h_{b_k}$ in that slot is temporarily placed on $k$ distinct labels. Sum over the **ordered positive** compositions $t_i=u_1+\cdots+u_k$, entering the pairs $(b_j,u_j)$ in $r$. This is precisely extraction after folding: all positive-weight factors must survive on their own labels by naturality, and terms containing $h_j$ for $j>1$ do not contribute to an output containing only $h_1$ after folding. Multiply by the expansion coefficients and add over all input slots' choices. Only the last row has nonzero $N$ contribution. Summing the five congruences cancels $x,z$ and all other coefficients are multiples of 128, forcing $3N\equiv0\pmod {128}$. The upper bound from §1 is $128$, proving equality. [Exact check](../../computations/check_witt_denominator.py) reproduces the certificate with integer arithmetic; it is not a Lean formalization.

**Limits and dependencies.** The scalar action, Newton ghosts and $V_m^*A_m=[m]$ are classical integral symmetric-function identities implemented in Chapter 65. The obstruction uses the ungraded matrix and naturality, not a primewise choice of Smith basis. The bounds here do not determine the answer for every $d\ge p^2$ at $p\mid m$. They do not prove an obstruction for an arithmetic subcategory with fewer coefficient maps, nor do they identify the two changes of weight in the full shared-frame geometry.
