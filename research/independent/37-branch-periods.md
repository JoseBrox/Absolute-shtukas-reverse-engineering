# IR35 — Even the branch periods of the weighted cup can fail to extend

BN-03/04, matching coefficient and residue prime five. On the actual split fourth symmetric row a class on the raw Cartier quotient could conceivably differ from the prescribed class on the strict transform by an arbitrary vertical correction. We test the weaker requirement of agreement **only on generic branches**. At the contacts below even this fails. At each precision there are rows where it fails after multiplying by the last nonzero power of five.

The arithmetic inputs are [AP164–166](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/100-finite-power-row-gauge-transfer.md), [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md), [AP176](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/109-ordinary-weighted-cup-overlap-obstruction.md) and [RA192](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/80-complete-theta-row-mixing-and-integral-reference.md). The passage from this period test to a necessary condition on the supported morphism is proved separately in [IR36](38-supported-map.md).

## 1. Statement

Freeze the AP171 disk at $x=215/96$. The three actual half-nomes are $t_i=5^{d_i}u_i$ for $i=*,0,1$, with depths $1,5,2$. Their units are $48,48,73$ modulo $125$, in particular all $23\bmod25$. For $M=5^n,\ n\ge1$, put

$$
B=\mathbb Z_5[r,T_*,T_0,T_1]/(r^M-5,\ T_i^M-u_i^2\ (i=*,0,1)).
$$

For an index $\ell>0$, sign $\varepsilon=\pm1$, $v=d_i\ell$, $a=\varepsilon u_i^\ell$, use

$$
C=B[Z]/(Z^M-5^v a),\qquad D=B[V]/(V^M-a),\qquad Z=r^v V.
 \tag{1}
$$

Here $C$ is the original Cartier quotient. The two algebras agree after inverting five. We do not trivialize $1-Z$ by adjoining its second root.

Write $K_M$ for the finite Kummer class and $[\eta]_M$ for the degree-zero weight-one section given by a point of $\mu_M$. In the splitting of AP171 the component with $j$ bottom factors of the actual weighted class on $D$ is

$$
\alpha_j=\binom4j(2\ell)^{4-j}[\eta]_M^j\cup K_M(1-Z)
       \in H^1_{\rm syn}(D,\mathbb Z/M(j+1)),\quad
 \eta=V^4/T_i^{2\ell}.
 \tag{2}
$$

We suppress the remaining constant top basis vector. The exponent $2\ell$ on $T_i$ retains the wrap. If $2\ell=b+Mh$, the actual component is $V^4u_i^{-2h}/T_i^b$. This verifies the same formula at every level using AP166's truncated group and the symmetric idempotent, since $4!$ is a unit. AP171 works out $n=1,2$ explicitly. For $\ell=1,\ j=1$ the section coefficient is $32[\eta]_M=[\eta^{32}]_M$.

**Theorem IR35.1.** There is no $\beta\in H^1_{\rm syn}(C,\mathbb Z/M(j+1))$ agreeing with the generic étale periods of $5^s\alpha_j$ on the following rows.

1. For the original $\ell=1,\ v=1,2$, take $j=1,\ s=0$ at **every** $n$. This holds even with arbitrary coefficients over the splitting DVR of §2 in place of $B$.
2. In the root channel $i=*$, set $\ell=v$ prime to five, $s=n-1$, and use

$$
\begin{array}{c|c|c}
 n&v&j\\ \hline
 1&1&1\\
 2&7&1\\
 3&31&2\\
 \ge4&M/5\le v\le 7M/25&2 .
 \end{array}
 \tag{3}
$$

Both signs work. Among just the odd moving indices there are $4M/125+O(1)$ such rows per sign for $n\ge4$. The statement on these rows continues to hold if the generic Kummer input is the **full smoothed theta** of RA192 with $c=13$.
3. More generally, for $0<\epsilon<9/20$, the unsmoothed assertion in the root channel holds with $j=2,\ s=n-1$ whenever

$$
5\nmid v,\qquad 15n^2/\epsilon\le v\le(9/20-\epsilon)M .
 \tag{4}
$$

In particular the loss in the *uniform* scalar period test is exactly $n$ powers of five at level $5^n$. Testing just the displayed rows already forces the zero scalar. This says nothing about a cup evaluated only after forgetting the individual branches or summing several sources.

## 2. Simultaneous splitting and the different

Let $L$ be the splitting field over $\mathbb Q_5$ of the four polynomials $X^M-5,X^M-u_i$. Write $O$ for its integer ring, $\zeta$ for a primitive $M$-th root of unity, $d$ for the valuation of its different, and normalize $\operatorname{ord}(5)=1$. Choose $r^M=5,\ U_i^M=u_i,\ T_i=U_i^2$ to map $B$ to $O$. We shall use

$$
n+1-1/M\le d\le n+1+1/20,\qquad
 \delta=d-n-1+1/M\in[0,1/20+1/M].
 \tag{5}
$$

Here is a proof. The Teichmüller lift $w$ of the common unit residue is $18\bmod25$, so each $X^{5^a}-u_i$, $a\ge1$, becomes Eisenstein after translation by $w$. For the root of five no translation is needed. The degree-$5^a$ single-root fields therefore have normalized different valuations $a$ for the units and $a+1-5^{-a}$ for five, by the Eisenstein derivatives. This proves the lower bound by transitivity.

For $G=\operatorname{Gal}(L/\mathbb Q_5)$, let $G_b$, $b\ge0$, be the lower ramification groups starting at inertia, and $e=|G_0|$. For a finite-dimensional complex representation $P$ write

$$
c(P)=e^{-1}\sum_{b\ge0}|G_b|\operatorname{codim}P^{G_b}.
$$

For the permutation representation of $G/H$, this equals $[G:H]$ times the normalized different valuation of $L^H/\mathbb Q_5$. Indeed the orbit sizes are $|G_b|/|G_b\cap H|$ by normality, and the difference of the different valuations for $L/\mathbb Q_5$ and $L/L^H$ is $\sum_b(|G_b|-|G_b\cap H|)/e$. This is the lower-group different formula and transitivity, with lower groups for the subgroup given by intersections. The formula itself follows by factoring the minimal polynomial derivative of a uniformizer over the maximal unramified field into its differences from the other conjugates.

For each of our four root sets the new Fourier subspace at exact level $5^a$ is irreducible. A fifth root cannot belong to $\mathbb Q_5(\zeta)$, since it generates a non-Galois extension of degree five by Eisenstein, whereas this cyclotomic field is abelian. Indeed a normal fifth-root field would contain $\zeta_5$. Thus over the cyclotomic field the full translation group acts on each individual root set, since a proper subgroup would fix a fifth root. The cyclotomic quotient permutes the primitive translation characters transitively. This proves irreducibility, without any assertion of independence between the four sets.

Subtracting the conductors at levels $a$ and $a-1$ and dividing by $4\cdot5^{a-1}$, the new representation has $c(P)/\dim P$ equal to $a+1/4$ for a unit and $a+1+1/4$ for five. Since the $G_b$ are normal, each acts either trivially or without invariants on such a representation. The root sets together are faithful. Therefore $\sum_{G_b\ne1}|G_b|/e=n+1+1/4$. On the last interval of weight one the groups fix all unit roots and all earlier roots of five. They fix $\zeta$ and act by translations of order dividing five on $r$. Thus each nontrivial group in this interval has order five. Passing to $d=\sum_{G_b\ne1}(|G_b|-1)/e$ saves at least $1/5$. This proves (5).

## 3. Absolute Hodge coordinates on the branches

By [Bhatt–Mathew, Theorems 1.8 and 4.15](https://arxiv.org/abs/2202.04818v2), for $j=1,2$ the generic map

$$
H^1_{\rm syn}(O,\mathbb Z/M(j+1))
       \longrightarrow H^1_{\rm et}(L,\mathbb Z/M(j+1))
$$

is injective. Indeed $O$ is a regular, five-torsion-free complete DVR, and degree one is below the twist. The sheaf comparison gives the assertion on sections by the truncation triangle. The agreement of formal and scheme complexes here is [Bhatt–Lurie, (46)](https://arxiv.org/abs/2201.06120v1). We use no such injectivity for $C$.

Let $F$ be the Eisenstein polynomial of a uniformizer $\pi$ over the unramified integers and $\Delta=F'(\pi)$, so $\operatorname{ord}\Delta=d$. The completed absolute cotangent complex of $O$ is
$[O q_F\xrightarrow{\Delta}O\,d\pi]$, in degrees $-1,0$. Its differential vanishes modulo $M$. For $x\in O$ write $x'$ for the derivative at $\pi$ of a polynomial representative over the unramified integers. It gives $dx=x'd\pi$ modulo $\Delta$. If $x$ generates an intermediate totally ramified integer ring, the image of $dx$ generates the kernel of the map from absolute differentials to differentials relative to that ring. Taking lengths and using different transitivity shows that $\operatorname{ord} x'=d-d_x$ for positive different valuation $d_x$ of that ring. Apply this to $r,U_i,\zeta$, using the above Eisenstein translations and the cyclotomic different $n-1/4$, obtained by differentiating the cyclotomic polynomial. Hence

$$
\operatorname{ord}r'=\delta,\quad \operatorname{ord}U_i'=d-n,\quad
 t_\zeta=\zeta'/\zeta,\quad
 \operatorname{ord}t_\zeta=d-n+1/4 .
$$

Use the multiplicative Hodge map to $\bigwedge^b L[-b]$ in twist $b$ from Bhatt–Lurie, Construction 5.5.3, Notation 5.5.4 and Remarks 5.5.7, 8.4.16, with Theorems 7.5.6 and 7.6.2 in weight one. Coefficient reduction is derived. The image of $[\zeta]_M$ is $y q_F$ up to the common sign, where

$$
y=M t_\zeta/\Delta,\qquad \operatorname{ord}y=1/4.
 \tag{6}
$$

In fact its integral Bockstein is $K(\zeta)$, with Hodge image $d\log\zeta$. Adjusting a lift by a multiple of $M$ gives the equation $\Delta y=M t_\zeta$ exactly. Injectivity of multiplication by $\Delta$ gives the formula modulo $M$.

Put $z=\varepsilon r^v U_i^\ell$ and $q=v/M$. For the rows under consideration $5\nmid v$, and

$$
\rho:=\operatorname{ord}z'=\delta+(v-1)/M\le1/20+q,\qquad
 \operatorname{ord}(z t_\zeta)=\rho+5/4 .
 \tag{7}
$$

The term from differentiating $r^v$ has strictly smaller valuation than the term from $U_i^\ell$.

On branch $k$ take $V=\varepsilon U_i^\ell\zeta^k$, $Z=z\zeta^k$. Then $\eta=\zeta^{4k}$. At $O$ the Hodge coordinate of (2) in the basis $\gamma_j(q_F)d\pi$, multiplied by $5^s$, is up to a common unit

$$
A_k=5^s y^j k^j\frac{\zeta^k(z'+k zt_\zeta)}{1-z\zeta^k}\pmod M .
 \tag{8}
$$

Here $\gamma_j$ denotes a divided power. The coefficient from its product is $j!$, a unit for $j=1,2$, as are the binomial coefficient, $2\ell$ and the factors of four. The power $k^j$ comes from the actual weight section.

## 4. What a class on the raw quotient can contribute

In the completed absolute cotangent presentation of $C$, use the equations for $r,T_i$ and the raw relation $q_Z$ for $Z^M-5^v a$. All Jacobian entries are zero modulo $M$. A representative in Hodge degree $1$, twist $j+1$, is therefore a sum of products of $j$ conormal factors in divided powers and a single differential. Under the branch map to $O$, base relations have integral images independent of $k$. Base differentials have coefficients of valuation at least $\delta$, by the formulas for $r'$ and $U_i'$. The raw relation and form map to

$$
q_Z\longmapsto
     \left(\frac{M z^{M-1}z'}{\Delta}+k z^M y\right)q_F,
 \qquad dZ\longmapsto\zeta^k(z'+k z t_\zeta)d\pi .
 \tag{9}
$$

To see the first formula, take a polynomial lift of $z\zeta^k$ and divide its $M$-th power minus $5^v a$ by $F$. Evaluation of the quotient at $\pi$ gives the conormal multiplier. Differentiate the identity to compute it. Different choices of lift change this answer by a multiple of $M$. Its constant term has order $v-1$, its coefficient of $k$ has order $v+1/4$.

For (3) and (4), $v\ge n$, so the coefficient of $k$ from $q_Z$ vanishes modulo $M$. Expand coefficients in $1,Z,\ldots,Z^{M-1}$. The raw Hodge sequences are sums of the following types, with the indicated lower bounds on coefficient valuations.

$$
\begin{array}{c|c|c}
 \text{sequence}&\text{frequency}&\text{lower bound}\\ \hline
 \zeta^{lk}& l\ge0&\delta+lq\\
 \zeta^{lk}& l\ge1&\rho+(l-1)q\\
 k\zeta^{lk}&l\ge1&\rho+(l-1)q+5/4 .
 \end{array}
 \tag{10}
$$

The last two rows come from the two parts of the *same* $dZ$ term. At $v=1,2$ for arbitrary $n$, we must also allow one extra factor of $k$ on any row, at a gain of $v+1/4$ relative to the shown lower bound. This uses $j=1$. If the base is enlarged to $O$ from the outset, replace $\delta$ in the first row alone by zero, because $d\pi$ is then available. The formulas for $q_Z,dZ$ are unchanged.

**One strict inequality at $n=2,\ v=7$.** Suppose the raw sequence agrees with (8) on this row. The total coefficient of $dZ$ at exponent zero in $Z$, after specializing the conormals and before multiplying by $z'$ or $k zt_\zeta$, has positive valuation. Otherwise subtract branch zero from branch one. The term in $z'(\zeta-1)$ has valuation $\rho+1/20$. Every other varying term has strictly larger valuation. Indeed the first row of (10) at $l\ge1$ starts at $\delta+q=\rho+1/25$ and gains at least $1/20$ from the subtraction. The second at $l>1$ gains $q$ and at least $1/20$. The third has the stated extra $5/4$. But the right side (8) has difference of valuation $\rho+5/4$ since $s=1,\ j=1$. Since $\rho+1/20<2$, this is impossible. In consequence the last bound of (10) at $l=1$ is **strict** on the proposed raw lift. We used the original base $B$ for this step.

## 5. Separating the sequences

Let $T$ act by shifting the integer $k$ forward by one. For $m=t_0 5^a$, $1\le t_0\le4$, $0\le a<n$, set

$$
P_m(T)=\prod_{b=0}^{m-1}(T-\zeta^b),\qquad h_0=\frac{5^{a+1}}{4M},\quad
 H=\frac{ma}M+(t_0-1)h_0.
$$

At every $\lambda=\zeta^l$ the derivative of order $b$ has valuation at least $H+(1-b)h_0$, for $0\le b\le3$. Indeed in each of the $t_0$ blocks of length $5^a$ the noncongruent factors modulo $5^a$ sum in valuation to $a5^a/M$, by
$\operatorname{ord}(1-\zeta^c)=5^{1+\operatorname{ord}_5(c)}/(4M)$ for $M\nmid c$. Assign the remaining factor the lower bound $h_0$, even if it is zero. Deleting any one factor lowers the assigned sum by at most $h_0$. The same proof works on a shifted interval. At $\zeta$ a simple root the first derivative achieves $H$ when the other congruent exponents differ from one by $5^a$ times a unit.

Applying a polynomial $P(T)$ at $k=0$ to $k^b\lambda^k$ gives $(\lambda\partial_\lambda)^bP(\lambda)$. In each application $\zeta$ has multiplicity exactly $j$. Write $D_P=\operatorname{ord}(P^{(j)}(\zeta))$. The leading term of (8) from $k^j\zeta^k z'$ then has valuation

$$
A=s+\rho+j/4+D_P .
 \tag{11}
$$

For our choices the $j$-th and lower derivatives at every mode have order at least $D_P$, and the $(j+1)$-st derivative has order at least $D_P-1/4$. Thus in the geometric series for (8) all later modes from $z'$ have strictly larger valuation by a gain of $(l-1)q$ at frequency $l$. The $kzt_\zeta$ terms gain $5/4$, more than the maximum loss $1/4$. The series converge, so the resulting order is exactly (11) whenever $A<n$.

### 5.1. Contact one and two at all precisions

For $v=1,2,\ s=0,\ j=1$, take $m=2\cdot5^{n-1}$, $P=P_m$. Here $h_0=1/4,\ D_P=2(n-1)/5+1/4$. We have $A\le 11/20+v/M+2(n-1)/5<n$. The first two rows of (10) vanish at $l<m$ and otherwise have order after testing at least

$$
mq+D_P+1/4,\qquad \rho+(m-1)q+D_P+1/4
$$

even with base $O$. Both exceed (11) since $mq=2v/5>\rho$. The third row exceeds (11) by its extra $5/4$. An extra $k$ from $q_Z$ on a bare mode costs at least $v+1/4$ before the derivative, and $v>\rho$. On the last row it can lose at most $1/4$ at the second derivative. All contributions therefore have order strictly greater than (11), a contradiction.

### 5.2. The last nonzero scalar on the moving rows

For (3) use the following polynomials, with terminating decimals denoting exact rationals.

$$
\begin{array}{c|c|c|c}
 n&P(T)&q&D_P\\ \hline
 1&P_2&.2&.25\\
 2&P_5&.28&.20\\
 3&P_{10}(T)(T-\zeta^{10})\prod_{l=1}^5(T-\zeta^l)&.248&.13+.01+.04=.18\\
 \ge4&P_m^2,\quad m=5^{\lfloor n/2\rfloor}&[.2,.28]&2ma/M,\quad a=\lfloor n/2\rfloor .
 \end{array}
 \tag{12}
$$

At $n=3$ the two blocks making up $P_{10}$ and the shifted block of length five have costs as above, and the extra linear factor contributes at least $.01$, exactly that at $\zeta$. At every $\lambda$, the bounds on $P,P',P'',P'''$ are $D_P+.10,D_P+.05,D_P,D_P-.05$. At $n\ge4$ the same bounds hold with $.05$ replaced by $h_0$ and $.10$ by $2h_0$. At the double root the second derivative includes a factor two, a unit.

For $n=1,2,3$ we have $A-(n-1)\le.75,.78,.978$ respectively. For $n\ge4$, $a/5^{n-a}\le2/25$, so $A-(n-1)\le .05+.28+.5+.16=.99$. Thus (11) is visible at the original precision.

In (10) the bare frequencies $l\ge1$ have order at least $\rho+(l-1)q$, and the constant mode is killed. At $n=1,2$ bare modes below $m=2,5$ respectively vanish. The rest strictly exceed (11), since

$$
(m-1)q+h_0=.45,\ 1.37,\qquad
 n-1+1/4=.25,\ 1.25
$$

respectively. The $k$-linear terms at $n=1$ exceed (11). At $n=2$ the only possible equality is at $l=1$, excluded by the strict inequality in §4.

At $n=3$ bare modes through ten and $k$-linear modes from one through five vanish. For the other modes the required inequalities are

$$
10q+.10=2.58>2.5,\qquad 5q+1.25+.05=2.54>2.5.
$$

At $n\ge4$ every surviving frequency is at least $m$. Even for the bare modes $(m-1)q+2h_0>n-.5$, since $(5^{\lfloor n/2\rfloor}-1)/5\ge n-.5$, first for $4,5$ and then by adding two to $n$. The linear modes gain $1.25$ against a derivative cost at most $.25$. All raw terms have order strictly greater than $A$, as claimed. The count of odd indices in the range excluding multiples of five follows from the four admissible classes modulo ten.

For (4) take $m=5^a$ the least power of five **strictly** exceeding $1+n/q$. Then $m\le5(1+n/q)$ and

$$
2mn/M\le10n/M+10n^2/v<15n^2/v\le\epsilon .
$$

In particular $a<n$. Use $P_m^2$ again. We have $D_P=2ma/M<\epsilon$ and $\rho+1/2+D_P<1$. Every surviving frequency has $(l-1)q>n$, proving the same strict separation.

## 6. The complete smoothed input on the individual proper row

For (3) put $Q=t_*^2$ and use RA192 with $c=13$.

$$
\begin{split}
 G(Q,Z)&=(1-Z)\prod_{a\ge1}(1-Q^a Z)(1-Q^a/Z),\\
 \Theta_c(Q,Z)&=Q^{A_c}(-Z)^{B_c}G(Q,Z)^{c^2}/G(Q,Z^c),\\
 A_c&=(c^2-1)/12,\qquad B_c=(c-c^2)/2.
 \end{split}
$$

Use the Kummer class of this logarithmic expression on the generic branches. For $.2\le q\le.28$ write $Z^{13}=QY$. The orders $13q-2,\ 4-13q$ of $Y,Q/Y$ are both strictly greater than $q$. Since $G(Q,QY)=-Y^{-1}G(Q,Y)$, the whole monomial, up to sign, is

$$
Q^{A_c-1} Z^{B_c+c},\qquad B_c+c=-65 .
$$

On each generic branch over $L$, $Q=(rU_*)^{2M}$ is an $M$-th power and the $Z$-exponent is divisible by five. Therefore the entire monomial Kummer class is killed by $5^{n-1}$. This accounts for all logarithmic terms before applying the separation test.

Every remaining factor except $1-Z$ is $1$ minus an argument of the form $\pm(rU_*)^b\zeta^{ak}$ with $b/M>q$. Its ordinary derivative part has order at least $\delta+(b-1)/M>\rho$, and differentiation of $\zeta^{ak}$ gains at least $5/4$ relative to this lower bound. The estimates for (12) at **every** mode therefore put each of these terms strictly above (11). These factors are units in $O$. At fixed precision the sufficiently deep factors have trivial Kummer class by the convergent logarithm and exponential. The sole leading factor $1-Z$ has exponent $c^2$, a unit at five. This proves the smoothed assertion after either sign choice.

All contradictions use equality of generic periods only after specialization to $O$, pulled back to equality of actual finite syntomic classes on that regular DVR. On $C$ the argument allows the entire syntomic group, including classes invisible on the generic fiber. The [finite checker](../../computations/CP-IR35/check_modes.py) tests the valuation and mode arithmetic in the proof. [CP-IR35](../../checkpoints/CP-IR35-branch-periods.md) records its scope.
