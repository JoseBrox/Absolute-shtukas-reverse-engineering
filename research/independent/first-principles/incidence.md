# Incidence, composition, and splitting for cyclotomic lattices

**FP12–FP13 · Astra**

A finite incidence system controls horizontal maps between sums of cyclic lattices. It gives maps with small norm when a suitable low-frequency solution exists, and a linear-in-$c$ norm lower bound when the system has trivial kernel. For compositions, an exact Laurent-width bound is attained by a rank-two intermediate term. A related exact sequence has small arrows and a precisely determined obstruction to integral horizontal splitting at every truncation.

For positive coprime $a,b$ with $c=a+b$, the rational target is $c\le T_3(12n+90)\operatorname{rad}(abc)^{1+1/(n+1)}$ for every $n\in\mathbb N$, with $T_0(u)=u$ and $T_{j+1}(u)=2^{T_j(u)}$. It is recorded in `AbcInequalityRationals.lean` lines 15–18, 28–30, and 40. Levent Alpöge’s 41-file Lean statement archive has SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. The rational statement ends with a proof placeholder and was inspected without Lean kernel verification. The bundle gives no definition of an absolute shtuka. All lattices and semilinear maps used here are defined below. [Original statement bundle](https://alpo.ge/statements_only.tar.gz)

## The cyclic order and its modifications

Let $N\ge3$ be odd, let $q$ have order $N$, and put $K=\mathbb Q(q)$, $B=\mathbb Z[q]$, and $E=K[\xi]/(\xi^N-b/a)$. Let $\sigma$ fix $K$ and send $\xi$ to $q\xi$, and put $\Phi=(1+\xi)^{-1}\sigma$. Write $L$ for the scalar extension to $B$ of the rational graded order with basis $e_j=\xi^j/D_j$, where $D_j=\prod_p p^{\lfloor jv_p(b/a)/N\rfloor}$ and $0\le j<N$. These basis vectors extend periodically in $j$. For each archimedean embedding of $K$, give $E$ the Hermitian norm obtained by averaging squared absolute values at the $N$ complex points. Then the $e_j$ are orthogonal with lengths $r^j/D_j\ge1$, where $r=(b/a)^{1/N}$. A direct sum uses the orthogonal-sum norm. [Cyclic order and metric](cyclic.md)

Let $\mathcal A$ be the invertible ideal of $L$ with generator $\xi^{-1}$ at rational primes dividing $a$ and generator one elsewhere. For each subset $I\subset\mathbb Z/N\mathbb Z$, put

$$
w_i=1+q^i\xi,\qquad Q_I(T)=\prod_{i\in I}(1+q^iT),\qquad L_I=Q_I(\xi)^{-1}\mathcal A^{-|I|}.
$$

Every $L_I$ equals $L$ away from $c$. Indeed the reverse of $Q_I$ evaluated at $\xi^{-1}$ is a unit at primes dividing $a$, by multiplication by the reverse of the complementary factor and the unit $1+\xi^{-N}=c/b$. Elsewhere, away from $c$, the ordinary complementary product gives the unit $1+\xi^N=c/a$. At a rational prime dividing $c$ the order is monogenic over the localized $B$, $\xi$ is a unit, and $\mathcal A$ is trivial. There $L_I=Q_I(\xi)^{-1}L$. Since $1+\xi^N=Q_I(\xi)Q_{I^c}(\xi)=c/a$, it follows that $L\subset L_I\subset c^{-1}L$ globally. Also $L_I/L\simeq(B/cB)^{|I|}$: locally at $c$, multiplying by $Q_I(\xi)$ identifies the quotient with the polynomial ring modulo $(c,Q_I)$, and $Q_I$ has unit leading coefficient. Reduction modulo $c$ gives $L/cL=(B/cB)[T]/(1+T^N)$, with $\xi$ represented by $T$. [Detailed local calculation](cyclic.md)

## FP12. Incidence gives horizontal maps

Take source $\bigoplus_u L_{I_u}$ and target $\bigoplus_v L_{J_v}$, with constant matrices $A$ and $C$ in their respective general linear groups over $B$ satisfying $A^N=C^N=1$. The generic semilinear maps are $A\Phi$ and $C\Phi$. A generic $E$-linear matrix $F$ is horizontal exactly when $C\sigma(F)=FA$. Write $\mathcal U(X)=CXA^{-1}$ for the operator on constant matrices over $K$. Define the incidence kernel by

$$
\mathcal K=\{X:(\mathcal U^i(X))_{vu}=0\text{ whenever }i\in I_u\setminus J_v\}.
$$

Suppose $X\in\mathcal K$ is nonzero and has entries in $B$. Suppose its orbit under $\mathcal U$ has Fourier support with distinct residue representatives in $[-m_-,m_+]$, where $m_-,m_+\ge0$. Define

$$
Y_l=(-1)^l\sum_{i=0}^{N-1}q^{il}\mathcal U^i(X),\qquad
F(T)=\sum_lY_lT^l,
$$

using only these representatives and omitting zero modes. This gives a nonzero horizontal integral map from source to target after multiplying $F(\xi)$ by

$$
d_0=\prod_{p\mid a}p^{\lceil m_+ v_p(a)/N\rceil}
\prod_{p\mid b}p^{\lceil m_- v_p(b)/N\rceil}.
$$

Its maximum operator norm over archimedean embeddings, for the unscaled metrics, is at most

$$
\left(\sum_l\max_\tau\|\tau(Y_l)\|\right)\operatorname{rad}(ab)\max(a,b)^{(m_-+m_+)/N}.
$$

For the proof, the shift on the orbit gives $\mathcal U(Y_l)=q^{-l}Y_l$, so $CF(qT)=F(T)A$. Fourier inversion gives $F(-q^{-i})=N\mathcal U^i(X)$. Since $X\ne0$, some $Y_l$ is nonzero, and the distinct residue representatives give linearly independent powers of $\xi$ over $K$. At every root $-q^{-i}$ of $Q_{I_u}$, the product $Q_{J_v} F_{vu}$ vanishes: the target factor supplies the zero if $i\in J_v$, and the incidence condition supplies it otherwise. Thus $Q_{I_u}$ divides $Q_{J_v}F_{vu}$ in $B[T,T^{-1}]$. To check the divisibility over $B$, multiply by a power of $T$, divide by the polynomial with unit leading coefficient, and test the remainder at its distinct roots over $K$. This is precisely the inclusion at primes over $c$ because $\xi$ is a unit there.

Away from $c$ all modification lattices equal $L$. For $-m_-\le l\le m_+$, the coefficient of $e_l$ in $d_0\xi^l$ is integral at each finite prime: the factors in $d_0$ cover the negative floor exponents at $p\mid a$ and $p\mid b$, respectively. Finally $d_0\le\operatorname{rad}(ab)a^{m_+/N}b^{m_-/N}$ and

$$
d_0r^l\le\operatorname{rad}(ab)a^{(m_+-l)/N}b^{(m_-+l)/N}
\le\operatorname{rad}(ab)\max(a,b)^{(m_-+m_+)/N}.
$$

At a complex point, multiplication by $\xi^l$ has absolute value $r^l$, giving the operator bound by summing coefficient norms.

### Trivial incidence kernel forces a large horizontal map

If $\mathcal K=0$, choose a nonzero full-column-size minor $\Delta$ of the defining incidence system over $B$, with each row $(i,v,u)$ multiplied by $Q_{J_v}(-q^{-i})$. These row weights are nonzero over $K$, so such a minor exists. For every nonzero integral horizontal map $F$ between the modification lattices,

$$
\|F\|_{\max}\ge\frac{c}{N^2(\max_\tau|\tau(\Delta)|)^2}.
$$

First suppose a horizontal map $G$ is integral on the standard direct sums of $L$ as well as on the modification lattices. Reduce it modulo $cL$ and evaluate at $T_i=-q^{-i}$, writing $G_i$ for the result. Horizontality gives $G_i=CG_{i-1}A^{-1}=\mathcal U^i(G_0)$. At primes over $c$, inclusion of source in target under each entry gives $Q_{J_v}G_{vu}=Q_{I_u}H_{vu}$ with $H_{vu}$ integral there. Reducing and evaluating at a root with $i\in I_u\setminus J_v$ gives exactly the weighted constraint on $G_0$. Multiplying the subsystem selected by $\Delta$ by its adjugate gives $\Delta G_0=0$ modulo $cB$, and then $\Delta G_i=0$ for every $i$. If $G(T)=\sum_{l=0}^{N-1}g_lT^l$ modulo $c$, Fourier summation gives $\sum_i q^{il}G_i=N(-1)^l g_l$. Hence $N\Delta G$ lies in $c$ times the matrix space over $L$. This argument uses no division by $N$ modulo $c$.

For a map $F$ integral on the modifications, $cF$ is also integral on the standard lattices because $L\subset L_I\subset c^{-1}L$ for every $I$. Apply the preceding argument to $G=cF$ to obtain that $N\Delta F$ is integral on the standard lattices. This scalar multiple remains horizontal and integral on the modifications. Applying the same argument to $G=N\Delta F$ shows $(N\Delta)^2F/c$ is integral on the standard lattices. A nonzero matrix over $L$ has norm at least one at some embedding. Apply it to $e_0=1$ in a column with nonzero image and choose an embedding where a nonzero basis coefficient in $B$ has absolute value at least one, using its integral field norm. All the target basis lengths are at least one. This proves the claimed lower bound, including at primes dividing $N$.

### An explicit rank-two target

For odd $N\ge5$, take $I=\{0,1\}$, $J_1=\{1,2\}$, $J_2=\{0,3\}$ and

$$
A=1,\qquad C=\begin{pmatrix}1+q^{-1}&-q^{-1}\\1&0\end{pmatrix},\qquad
F(T)=\binom{1+T}{1+qT}.
$$

The constant and linear coefficient columns are $C$-eigenvectors of eigenvalues $1$ and $q^{-1}$, so $C^N=1$ and $CF(qT)=F(T)$. The first component vanishes at the missing branch $i=0$ and the second at $i=1$. At the other old branch in each component the polynomial is nonzero over $K$, since $q\ne1$. Thus each component retains a different old pole. With

$$
d_a=\prod_{p\mid a}p^{\lceil v_p(a)/N\rceil},
$$

the map $d_a F(\xi)$ is integral from $L_I$ to $L_{J_1}\oplus L_{J_2}$. Its norm is at most $2\sqrt2\operatorname{rad}(a)\max(a,b)^{1/N}$: the two entries have absolute value at most $1+r$, and $d_a\le\operatorname{rad}(a)a^{1/N}$.

## A sharp compositional degree obstruction

For a nonzero Laurent matrix polynomial, call the difference of the largest and smallest exponents appearing in any entry its width. Consider a chain of Laurent matrix polynomials whose covariance identities hold as Laurent polynomials and whose entries vanish at $T_i=-q^{-i}$ whenever the source branch contains $i$ and the target branch omits it. Suppose the endpoints have rank one, the same scalar Frobenius, and index sets $I,J$ with $I\setminus J\ne\varnothing$. If the scalar Laurent product $P(T)$ is nonzero, then the sum of the widths of its factors is at least $N$.

In fact, at each $T_i$ the incidence condition says that the coordinate subspace spanned by components carrying $i$ maps into the analogous target subspace. This preservation survives composition. At a branch in $I\setminus J$ it forces $P(T_i)=0$. Covariance and equality of the endpoint scalar Frobenii give $P(qT)=P(T)$, so only exponents divisible by $N$ can occur. Vanishing at one $T_i$ implies $1+T^N$ divides $P$ in the Laurent polynomial ring, and a nonzero such polynomial has width at least $N$. The product width is at most the sum of the widths of the factors. The exact Laurent covariance hypothesis is used here before evaluating at $\xi$.

The bound is attained by the rank-two example. Put $J=\{2,3\}$ and

$$
S=\begin{pmatrix}1&1\\1&q\end{pmatrix},\qquad
C=S\begin{pmatrix}1&0\\0&q^{-1}\end{pmatrix}S^{-1},\qquad
G(T)=(1,T^{N-1})S^{-1}.
$$

Then $F(T)=S(1,T)^{\mathsf t}$, $G(qT)=G(T)C$, and $GF=1+T^N$. The first entry of $G$ vanishes at $T_1$ and its second at $T_0$, because their numerators are $q-T^{N-1}$ and $T^{N-1}-1$. These are exactly the missing branches for maps from $J_1,J_2$ to $J$. The widths are one and $N-1$.

For this integral witness, assume $N$ has at least two distinct prime divisors. Then $q-1$ is a unit in $B$ since $|N_{K/\mathbb Q}(1-q)|=\Phi_N(1)=1$. Also $1+q$ is a unit since $-q$ is primitive of order $2N$ and $\Phi_{2N}(1)=1$. Here the cyclotomic values follow from $\prod_{d\mid m,d>1}\Phi_d(1)=m$ by induction: $\Phi_m(1)$ is a prime at its powers and one when more than one prime divides $m$. In particular $S^{-1}$ has integral entries. Use the intermediate lattice $\mathcal A^{-1}(L_{J_1}\oplus L_{J_2})$. Then $F(\xi)$ and $aG(\xi)$ are integral horizontal maps, with composite $c\,\mathrm{id}$. At $p\mid a$ the middle lattice is generated by $\xi$ times the standard generators. The entries of $F/\xi$ are integral, and $a\xi G(\xi)$ is integral since it uses $a\xi=b\xi^{-(N-1)}$ and $a\xi^N=b$. Away from $a,c$ integrality follows from the polynomial entries. At $p\mid c$ the twist is trivial, and the incidence divisibility gives the inclusions. The composite is $a(1+\xi^N)=c$.

With the unscaled metric the raw norms are at most $2\sqrt2 R_0$ and $\sqrt2\max_\tau\|\tau(S^{-1})\|aR_0^{N-1}$, respectively, where $R_0=\max(1,r)$. Multiplying the intermediate **lengths** by $a^{1/N}$ yields the respective bounds $2\sqrt2\max(a,b)^{1/N}$ and $O(N)\max(a,b)^{1-1/N}$. This follows from $a^{1/N}R_0=\max(a,b)^{1/N}$ and $\max_\tau\|\tau(S^{-1})\|\le2/\min_\tau|\tau(q)-1|\le N/2$, using $\sin(\pi/N)\ge2/N$. Scaling lengths means scaling squared Hermitian forms by $a^{2/N}$. The endpoint metrics remain unchanged, so the composite has norm exactly $c$.

For these endpoints the scalar horizontal obstruction is exactly $cB$, even at primes dividing $N$. The scalar argument of FP6 over $B$ first gives an integral scalar and then the condition that it annihilate $Q_I'-Q_J'$ modulo $c$, where the primes here denote complementary factors. The degree-one coefficient of this difference is, up to sign, $(1+q)^2(1-q)$, a unit. Thus every such scalar is in $cB$, and the composite attains the least nonzero norm. The unit hypothesis on $q-1$ is used for this witness and exact scalar conclusion. [Scalar transfer calculation](transfer.md)

## FP13. A short exact sequence with a prescribed splitting obstruction

Keep $N$ odd with at least two distinct prime divisors, and use the index sets and matrices of the witness. For every integer $D\mid c$ with $D>0$, set $L_I[D]=L+(c/D)L_I$ and define the other truncated lattices in the same way. There is a horizontal exact sequence

$$
0\longrightarrow L_I[D]\ \xrightarrow{\ F\ }\
\mathcal A^{-1}(L_{J_1}[D]\oplus L_{J_2}[D])\ \xrightarrow{\ P\ }\
\mathcal A^{-2}L_J[D]\longrightarrow0,
\qquad
F=\binom{w_0}{w_1},\quad P=(-w_1,w_0).
$$

The constant Frobenius matrices from left to right are $1,C,q^{-1}$. If one multiplies lengths in the three terms by $1,a^{1/N},a^{2/N}$, respectively, both arrows have maximum operator norm at most $2\sqrt2\max(a,b)^{1/N}$. The ideal of scalars $\mu\in B$ for which there is an integral horizontal map $s$ from the right term to the middle term with $Ps=\mu\,\mathrm{id}$ is exactly $DB$.

### Exactness and the archimedean normalization

Horizontality of $F$ was checked above, and $P(T)C=q^{-1}P(qT)$ follows by multiplying the row $P(T)=(-1-qT,1+T)$ by $C$. First take $D=c$. In local generators at $p\mid a$, the column and row are given by the pair $w_0/\xi,w_1/\xi$, whose difference $q-1$ is a unit. At $p\nmid ac$ they are given by $w_0,w_1$, which generate the unit ideal since $w_1-qw_0=1-q$. At $p\mid c$, the normalized column is $(w_2,w_3)^{\mathsf t}$ and the normalized row is $(-w_3,w_2)$ using the generators $1/(w_0w_1)$, $1/(w_1w_2)$, $1/(w_0w_3)$, $1/(w_2w_3)$. The pair generates the unit ideal since $w_3-w_2=q^2(q-1)\xi$ is a unit. For a pair $x,y$ generating the unit ideal in a commutative ring, the column $(x,y)^{\mathsf t}$ and row $(-y,x)$ form an exact sequence with zero at both ends. To see the kernel statement, choose $r,s$ with $rx+sy=1$ and write any pair $(z,w)$ with $xw=yz$ as $(x,y)(rz+sw)$. The unit relation also gives injectivity of the column and surjectivity of the row. This proves local and hence global exactness at the full level.

For general $D$, the only change is at primes over $c$, where the normalizing ideal is trivial. Inside the full local exact sequence, the standard sequence on $L,L^2,L$ is exact by the same unit relation for $w_0,w_1$. Taking quotients gives a short exact sequence of free modules of ranks $2,4,2$ over the localized $B/cB$, since each branch set has two elements. It splits over this coefficient ring by lifting a basis of the right module. Multiplying the three quotient modules by $c/D$ preserves exactness because the sequence is split. Their preimages are exactly the truncated lattices, giving the asserted exact sequence. For the metric claim, the unscaled norms of both $F$ and $P$ are at most $\sqrt2(1+r)$. The indicated length scales multiply each norm by $a^{1/N}$, yielding the bound since $a^{1/N}(1+r)\le2\max(a,b)^{1/N}$.

### The exact horizontal splitting ideal

Fix $\mu\in B$ and write $\kappa=\mu/(q-1)\in B$. By diagonalizing $C$ with $S$, a generic column $s$ is horizontal from the right to the middle precisely when the entries of $S^{-1}s$ have $\sigma$-eigenvalues $q^{-1}$ and $1$, respectively. These eigenlines in $E$ are $K\xi^{-1}$ and $K$. Since $PS=(q-1)(-\xi,1)$, the additional requirement $Ps=\mu$ makes the generic columns exactly

$$
s=S\binom{t/\xi}{t+\kappa},\qquad t\in K.
$$

Consider a rational prime dividing $c$. The inclusion of the standard right lattice in $L_J[D]$ and of the truncated middle components in the full ones gives $w_1 w_2 s_1\in L$ locally. Since $s_1=t w_0/\xi+\kappa$, this gives $t w_0w_1w_2\in L$ after subtracting the integral term and multiplying by the unit $\xi$. In the local monogenic basis the polynomial $w_0w_1w_2$ has degree three, less than $N$, and constant coefficient one, so $t$ is integral there. In particular both entries of $s$ are locally in $L$.

Next apply $s$ to the right lattice element $(c/D)/(w_2w_3)$. For the first component, multiply its target inclusion by $w_1w_2w_3$ and reduce modulo $w_3$. This gives $(c/D) w_1 s_1=0$ in $L/(w_3)$, which is the localized $B/cB$ by evaluation at $T_3=-q^{-3}$. The reduction of $w_1$ is a unit because $1-q^{-2}$ is a unit. Hence $s_1(T_3)=0$ modulo $DB$ locally. The analogous calculation for the second component uses $w_0,w_2$ and gives $s_2(T_2)=0$ modulo $DB$. In terms of the parameters these congruences are

$$
(1-q^3)t+\kappa=0,\qquad (1-q)t+\kappa=0\pmod{DB}.
$$

Their difference has coefficient $q(1-q^2)$, a unit, so $D$ divides both $t$ and $\kappa$ locally at the primes over $c$. These conditions also suffice there: they give $s\in D(L\oplus L)$, which maps the standard lattice into $L\oplus L$ and sends $(c/D)L_J$ into $(cL_J)\oplus(cL_J)\subset L\oplus L$.

At primes over $a$, the middle is $\xi L^2$ and the right term is $\xi^2 L$, so integrality means $\xi s\in L^2$. Multiplying by $S^{-1}$ makes this equivalent to $t$ integral and $t+\kappa$ divisible by $d_a$ there, since the local exponent in $D_1$ is $-\lceil v_p(a)/N\rceil$. At primes over $b$, integrality of $s$ in $L^2$ is equivalent to $t$ divisible locally by $d_b=\prod_{p\mid b}p^{\lceil v_p(b)/N\rceil}$, using $D_{-1}$. At all other primes outside $c$, both $\xi$ and $S$ are units on the corresponding generic modules with integral inverses, and integrality amounts to $t$ integral. Necessity of $\mu\in DB$ now follows from the condition on $\kappa$ at $c$. Conversely if $\mu\in DB$, choose $t\in B$ satisfying $t=0$ modulo $D$ and $d_b$ and $t=-\kappa$ modulo $d_a$. These moduli are pairwise coprime, so the Chinese remainder theorem applies in $B$. The local conditions just proved show that the resulting column is integral. This gives the exact splitting ideal $DB$ at every truncation, including $D=c/\operatorname{rad}(c)$.

### Small integral lifts at the full level

The difference between integrality and horizontality in the splitting problem can also be measured directly. At the full level $D=c$, the columns

$$
s_a=\frac{d_a}{q-1}\binom{w_3/w_1}{q w_2/w_0},\qquad
s_b=\frac{d_b}{q^2(1-q)\xi}\binom{w_3/w_1}{w_2/w_0}
$$

are integral from the right term to the middle and satisfy $Ps_a=d_a$, $Ps_b=d_b$. For integrality, multiplying their components by the quotient of the target and source branch polynomials cancels the displayed ratios and leaves, up to units, $d_a$ and $d_b/\xi$. Both belong to $\mathcal A$ by the local generators and the definitions of $d_a,d_b$. The identities for $P$ follow from $q w_2-w_3=q-1$ and $w_2-w_3=q^2(1-q)\xi$. Both columns have nonzero horizontal defect at this level, since $d_a,d_b$ are prime to $c$.

With the specified length scales their norms are at most $\sqrt2 N^2\operatorname{rad}(a)$ and $\sqrt2 N^2\operatorname{rad}(b)$, respectively. Indeed the ratios $w_i/w_j$ are at most $N$ in absolute value by the complex root spacing estimate, both roots-of-unity denominators have inverses of norm at most $N$, and the metric ratio from right to middle is $a^{-1/N}$. The last factor combines with $d_a$ or with $d_b/r$ to give at most the respective radical. Choose integers $x,y$ with $x d_a+y d_b=1$, $|x|\le d_b$, and $|y|\le d_a$, which is possible by coprimality. Then $x s_a+y s_b$ is an integral section with norm at most $2\sqrt2 N^2\operatorname{rad}(ab)\max(a,b)^{1/N}$. At the truncated level, multiplying this section by $c/D$ gives an integral lift of the scalar $c/D$. The horizontal splitting ideal remains $DB$ by the calculation above.

### A logarithmic rank choice

Choose $N$ to be the least odd multiple of $15$ strictly greater than $\log_2 c$. Then $\log_2 c<N\le\log_2 c+30$, and $N$ has at least two distinct prime divisors. Also $\max(a,b)^{1/N}<2$. With the same length scales $1,a^{1/N},a^{2/N}$, each horizontal arrow in the exact sequence has norm less than $4\sqrt2$, while the horizontal splitting ideal remains $DB$. Every nonzero prime exponent in $a$ or $b$ is at most $\log_2 c<N$, so for this choice $d_a=\operatorname{rad}(a)$ and $d_b=\operatorname{rad}(b)$.

### Optimizing integral unit sections by the Chinese remainder theorem

At the full level $D=c$, let $m$ be an integer congruent to zero modulo $d_a$ and one modulo $d_b$ that is closest to $1/2$. Define

$$
J=\max\bigl(|m|a^{-1/N},\,|1-m|b^{-1/N}\bigr).
$$

Among integral sections of $P$ inducing the identity, the least norm lies between $J/(2N)$ and $2\sqrt2 N^2J$, with the same length scales as above. The minimum exists because maps carrying the source lattice into the target lattice are discrete in the space of underlying real linear maps, as seen by writing their integral matrices in lattice bases. These estimates hold for every admissible $N$, including the logarithmic choice.

To prove the lower bound, write any integral unit section in the form

$$
s=\binom{(w_3/w_1)U}{(w_2/w_0)V},\qquad U,V\in\mathcal A,\qquad -w_3U+w_2V=1.
$$

Indeed the source of the section is $(w_2w_3)^{-1}\mathcal A^{-4}$ and the two targets are $(w_1w_2)^{-1}\mathcal A^{-3}$ and $(w_0w_3)^{-1}\mathcal A^{-3}$. Comparing these invertible ideals gives exactly $U,V\in\mathcal A$, and applying $P$ gives the last identity. Expand $U=\sum_{j=0}^{N-1}U_j\xi^j$ and $V=\sum_{j=0}^{N-1}V_j\xi^j$ with coefficients in $K$. Comparing constants using $\xi^N=b/a$ gives $x+y=1$ with

$$
x=V_0-U_0,\qquad y=(b/a)(q^2 V_{N-1}-q^3 U_{N-1}).
$$

These quantities satisfy $x\in d_aB$ and $y\in d_bB$. At $p\mid a$, membership in $\mathcal A$ means $\xi U,\xi V\in L$ locally. The coefficients of $\xi$ in these products are $U_0,V_0$. Multiplying them by $D_1$ gives the coefficients in the integral basis, and $v_p(D_1)=-\lceil v_p(a)/N\rceil$. Hence $U_0,V_0$ are locally divisible by $p^{\lceil v_p(a)/N\rceil}$. The constant coefficients of $\xi U,\xi V$ are $(b/a)U_{N-1},(b/a)V_{N-1}$, so those two quantities are locally integral. At $p\nmid a$, membership in $\mathcal A=L$ makes $U_0,V_0$ locally integral and also makes $D_{N-1}U_{N-1},D_{N-1}V_{N-1}$ integral. If $p\mid b$, then

$$
v_p(D_{N-1})=v_p(b)-\lceil v_p(b)/N\rceil,
$$

so $(b/a)U_{N-1},(b/a)V_{N-1}$ are locally divisible by $p^{\lceil v_p(b)/N\rceil}$. At primes outside $ab$ these quantities are locally integral because $b/a$ and $D_{N-1}$ are units. This proves the claimed divisibilities.

Put $M_0=d_a d_b$. When $M_0>1$, both $|m|$ and $|1-m|$ are at most $M_0/2$. Indeed the choice of representative gives $|m-1/2|\le M_0/2$. When $M_0$ is even, $|m-1/2|$ is a half-integer, so it is at most $M_0/2-1/2$. When $M_0$ is odd, equality at $M_0/2$ would give $2m\equiv1\pmod{M_0}$. But $m^2\equiv m\pmod{M_0}$ by its two defining congruences, so $4(m^2-m)\equiv-1\pmod{M_0}$ would be a contradiction. This again gives $|m-1/2|\le M_0/2-1/2$. The assertion follows by adding $1/2$.

The congruences for $x,y$ imply $x=m+M_0 z$ and $y=1-m-M_0 z$ for some $z\in B$. Consequently $\max_\tau|\tau(x)|\ge|m|$ and $\max_\tau|\tau(y)|\ge|1-m|$. For example, a strict improvement for $x$ would give $|\tau(z)|<2|m|/M_0\le1$ at every embedding, forcing $z=0$ by integrality and contradicting strict improvement. The argument for $y$ is identical with $1-m$. If $M_0=1$, then $a=b=1$ and $J=1$, for either closest representative. Since $x+y=1$ with $x,y\in B$, one of the two maximum absolute values is at least one. This suffices in that case.

At each embedding and complex point, the inverse ratios $w_1/w_3,w_0/w_2$ have absolute values at most $N$. The norm of a section includes the length factor $a^{-1/N}$ from right to middle. Thus throughout the complex points the absolute values of $U,V$ are at most $Na^{1/N}\|s\|$. Taking a Fourier coefficient over those points shows

$$
|\tau(U_j)|,\ |\tau(V_j)|\le Na^{1/N}r^{-j}\|s\|.
$$

In detail, the points are $r\tau(q)^i$, so Fourier projection at exponent $j$ extracts $r^j\tau(U_j)$ or $r^j\tau(V_j)$ as a mean with unit-modulus weights. Therefore $\max_\tau|\tau(x)|\le2Na^{1/N}\|s\|$, and $\max_\tau|\tau(y)|\le2Nb^{1/N}\|s\|$ since $(b/a)r^{-(N-1)}=r$. Combining these inequalities with the arithmetic bounds for $x,y$ gives $\|s\|\ge J/(2N)$.

For the upper bound, the displayed columns $s_a,s_b$ satisfy the more precise norm bounds $\sqrt2N^2 d_a a^{-1/N}$ and $\sqrt2N^2 d_b b^{-1/N}$ before replacing the respective $d$ factors by radical estimates. This uses the same ratio bounds and length factor, with $a^{-1/N}/r=b^{-1/N}$ for $s_b$. The column

$$
\frac{m}{d_a}s_a+\frac{1-m}{d_b}s_b
$$

is integral by the congruences for $m$ and has composite one with $P$. The triangle inequality gives its norm at most $\sqrt2N^2\bigl(|m|a^{-1/N}+|1-m|b^{-1/N}\bigr)\le2\sqrt2N^2J$.
