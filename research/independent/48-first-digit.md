# IR46 — A positive proportion of primes with $p\nmid B_{p-5}$

**BN-06.** Write $B_j$ for the Bernoulli numbers and $j^0_{p,4}$ for the unsmoothed intrinsic order of [IR26](28-prime-order-statistic.md) and [CB62b](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md). We prove

$$
\liminf_{X\to\infty}
 \frac{\#\{4X/147<p\le X:p\nmid B_{p-5}\}}{\pi(X)}
 \ \ge\ \frac{1889/100000}{(23/4)(147/5)}\ >\ \frac1{9000}.       \tag{1}
$$

The condition $p\nmid B_{p-5}$ for $p>7$ is equivalent to $j^0_{p,4}=0$. This strengthens the two-digit result [IR37](39-weight-four.md) at the cost of a smaller density constant. It gives no upper bound on the orders at the exceptional primes.

The rational difference argument, measure convention, and generic projection argument are those of IR37, which in turn uses the interval of [Bachmann](https://arxiv.org/abs/2612.09531v1) following [Matsusaka](https://arxiv.org/abs/2611.36287v1). The archimedean lemmas are in the companion note [IR45](47-archimedean-discriminant.md). The finite computation is in [check_first.py](../../computations/CP-IR46/check_first.py). The new ingredients used together here are a numerator with prescribed zeros, local Hankel matrices in whole residue classes, and a discriminant bound accounting for several directions of the parameter at once.

In Matsusaka's notation this implies

$$
Z_{\mathcal A}(5)=\left(\frac{B_{p-5}}{5}\bmod p\right)_p\ne0
 \quad\text{in}\quad
 \mathcal A=\left(\prod_p\mathbb F_p\right)\Big/\left(\bigoplus_p\mathbb F_p\right).
$$

The depth-two finite multiple zeta value with indices $(1,4)$ is then nonzero. Indeed $\sum_{0<i<j<p}i^{-1}j^{-4}\equiv B_{p-5}\pmod p$ for $p>7$. Replace the inverses by powers $i^{p-2},j^{p-5}$ and use the Bernoulli polynomial sum for the inner power. The constant $B_{p-1}$ cancels and the only surviving Bernoulli term after summing over $j$ has index $p-5$, with factor $-\binom{p-1}{4}/(p-1)\equiv1$.

The proof keeps the cubic moment free. At a prime dividing the numerator of $B_{p-5}$, the fifth moment has one extra power of $p$. This changes the possible valuations of a rational discriminant. We bound it at the real place in §§2–3, obtain finite-place bounds in §§4–6 and establish a strict numerical inequality with a rational certificate in §7. The product formula then forces the stated proportion. Only the interpretation via $j^0_{p,4}$ needs the cyclotomic comparison in CB62b.

## 1. The rational form

For a proper odd rational function with poles at $\pm a$, $1\le a\le m$, of orders at most six, write

$$
F(t)=\sum_{a,i} c_{a,i}
      \big((t+a)^{-i}-(-1)^i(t-a)^{-i}\big),
 \qquad C_i(F)=\sum_a c_{a,i}.
$$

The decay $O(t^{-3})$ implies $C_1(F)=0$. Let $x=1/4,1/3$ with respective jumps $h_x=1,-1$. Put

$$
A(F)=-\sum_{a,i}c_{a,i}\sum_xh_x\sum_{\substack{j\in\mathbb Z\\|j-x|<a}}|j-x|^{-i},
 \qquad \mathcal L_T(F)=A(F)+T C_3(F).
$$

For each signed integer $a$ define the germ at $t=a$ by

$$
G_a(t)=\sum_xh_x\sum_{j=0}^{a-1}
       \left(\frac1{t-j-x}+\frac1{t-j-1+x}\right),\qquad
 L_a(t)=G_a(t)-T(t-a)^2 ,
$$

where negative upper ends mean signed summation. Then $G_0=0$ and $G_{-a}(t)=G_a(-t)$. Equivalently $\mathcal L_T(F)$ is the negative sum of residues of $L_a(t)F(t)\,dt$ over positive centers. As in IR37,

$$
L_{a+1}(t+1)-L_a(t)=R(t)=\sum_x h_x
       \left(\frac1{t+x}+\frac1{t+1-x}\right).
$$

At the projective parameter infinity use just $L_a(t)=-(t-a)^2$ and $R=0$.

Take $m$ through multiples of 200 and

$$
\alpha=33/40,\qquad \beta=5/8,\qquad h=3/50,\qquad g=9/100,\qquad H=\max(h,g).
$$

For $1\le a\le m$ take $s_a=1+[a\le\alpha m]+[a\le\beta m]$, $w_a=2s_a$,
$D=1+\alpha+\beta=49/20$, $d=D-h-g=23/10$, $C=2+4\alpha+6\beta=181/20$. Here $D,d$ are normalized lengths. Put

$$
P(z)=\prod_a(z-a^2)^{s_a},\qquad Z(z)=\prod_{b\in B}(z-b^2).
$$

The positive zeros $B$ are $j+\rho, j+1-\rho$ with $0\le j<h m$ for $\rho=1/4$ and $0\le j<g m$ for $\rho=1/3$. Thus $|B|=2(h+g)m=2k$. In the IR37 bases

$$
E_{a,r}(t)=(t+a)^{-r}+(-1)^r(t-a)^{-r},\qquad
 O_{a,r}(t)=(t+a)^{-r}-(-1)^r(t-a)^{-r}
 \qquad(1\le r\le s_a),
$$

let $M(T)$ have entries $\mathcal L_T(E_{a,r}O_{b,l})$. Write $K(T)$ for the $dm$-square monomial matrix of the form

$$
(U,V)\mapsto\mathcal L_T\left(
           \frac{t Z(t^2)U(t^2)V(t^2)}{P(t^2)^2}
                                      \right),\qquad \deg U,V<dm.
$$

This odd rational function decays at least as $t^{-3}$, with poles of orders at most six. Take $f_0(T)=\det(U_0^t K(T)V_0)$, where $U_0,V_0$ are $(dm)\times n$ integer matrices with entries between $0$ and $4n^2$, $n=dm-17$. Require degree $n$ and nonzero discriminant.

**Existence.** As in IR37 a right null vector gives $V$ and $W$ with
$Z(t^2)V(t^2)L_a(t)=W(t^2)+O((t-a)^{2s_{|a|}})$ at all signed centers. The residue criterion in $z=t^2$ gives $\deg W<2Dm-dm=dm+2k$. If nullity exceeds 16, impose eight leading zero coefficients on each of $V,W$. Put $B_0(t)=Z(t^2)V(t^2)$. The rational difference determinant

$$
B_0(t)W((t+1)^2)-W(t^2)B_0(t+1)-R(t)B_0(t)B_0(t+1)
$$

after clearing the four simple poles of $R$ has degree at most $4(dm+2k-9)+4=4Dm+4k-32$. It has $4(Dm-3)$ zeros counting multiplicity at pairs of consecutive signed centers of the same sign. It also contains $\gcd(Z(t^2), Z((t+1)^2))$ of degree $4k-4$, since the signed zeros are four consecutive strings with distinct fractional parts. These do not meet integer centers. The resulting identity is impossible at finite $T$ by the rational difference criterion of IR37. At infinity $W/(ZV)$ is constant. Nontrivial $V$ would have at least $2Dm-2m>dm$ zeros counting multiplicity. Therefore one may take $n=dm-17$ by IR37's generic projection argument.

## 2. Normalization and rectangular borders

Use the positive number

$$
\mathcal N=
 \left(\prod_a (2a)^{s_a(s_a+1)}a^{-s_a}\right)
 \prod_{a<a'}(a'^2-a^2)^{2s_as_{a'}}
 \frac{\prod_{b<b'}(b'^2-b^2)^{1/2}\prod_b b^{1/2}}
 {\prod_b |P(b^2)|}.
$$

Use $f=\mathcal N f_0$ and $\Delta=\operatorname{disc} f=\mathcal N^{2n-2}\operatorname{disc} f_0\in\mathbb Q^\times$. At a finite prime use the evident additive valuations of this scalar. Its sign is irrelevant.

For any split $B=B_r\sqcup B_l$ into equal halves, replace the numerator factors involving $b,b'$ by the two actual Vandermonde products on $B_r,B_l$ multiplied by $\prod_{b\in B_l}b$, giving $\mathcal N_{r,l}$. The normalized polynomial $\mathcal N_{r,l} f_0$ is a linear combination of determinants

$$
\det\begin{pmatrix}
  M(T)_{I,J} & E_I(B_r)\\
  O_J(B_l)^t &0
 \end{pmatrix},
 \qquad |I|=|J|=n+k=Dm-17.
$$

The coefficients are integral at $p>3$, have valuation $\ge-O(m)$ at 2 and 3, and logarithmic absolute value $O(m\log m)$ at the real place. There are at most $\exp(O(m\log m))$ terms.

Indeed the numerator matrices $B_E,B_O$ in the basis $U/P,tV/P$ for $E,O$ have integral coefficients. Their determinants in absolute value are the first two pole factors of $\mathcal N$ in product. This follows by the confluent Vandermonde formula at $a^2$, with leading pole coefficients at the positive centers of absolute values $(2a)^r$ and $(2a)^r/a$ in the $z$-variable. For the row numerator change use the unimodular determinant basis $S_r$ consisting of $Z_r(z) z^i$ for $0\le i<dm$ and $z^j$ for $0\le j<k$, with $Z_r=\prod_{B_r}(z-b^2)$, and similarly for columns. The actual change of basis is $W_E=B_E^{-1}S_r$ on rows. After this change the rows with fixed zeros vanish on $B_r$, leaving the auxiliary evaluation determinant $\operatorname{Vdm}(b^2:b\in B_r)/\prod_{B_r} P(b^2)$, similarly for columns with the extra $b$ factors. Apply the fixed compression only on the $dm$ constrained vectors, retaining the $k$ auxiliary vectors. Expand by minors. Jacobi's complement identity reduces the $Dm-17$ minors of $W_E,W_O$ after extracting their determinants to 17-rowed minors of $W_E^{-1},W_O^{-1}$. These have the stated bounds by polynomial division by monic $Z_r,Z_l$. At 2 or 3 the elementary symmetric and complete homogeneous coefficients of degree $j$ in the $b^2$ have valuation at least $-4j$.

The ratio $\mathcal N_{r,l}/\mathcal N$ has log absolute value $O(m\log m)$ at infinity when the two signs alternate along sorted $B$. Indeed put $\delta_b=1/2$ on $B_r$ and $-1/2$ on $B_l$. The log ratio is
$2\sum_{b<b'}\delta_b\delta_{b'}\log(b'^2-b^2)-\sum_b\delta_b\log b$.
For fixed $b$ use the alternating monotone sum over $b'>b$ and fixed minimum spacing. At small primes one may choose the split anew to alternate along the order of the residue tree of $(12b)^2\bmod p^j$. Each residue class is a consecutive interval of this ordering, so $|\sum_{b\text{ in class}}\delta_b|\le1/2$. Consequently $v_p(\mathcal N_{r,l}/\mathcal N)\le O(m\log_p(12m))$ by summing the squares minus the diagonal terms at every level. The factor 12 in the normalization of the squares costs only $O(m)$ since $\sum_b\delta_b=0$. Every entry of the bordered matrix costs $O(\log_p(12m))$ in negative valuation by the bounded pole orders and the size of the numerators of all differences and distances. Hence each coefficient of $f$ costs $O(m\log_p(12m))$ and $\Delta$ costs $O(m^2\log_p(12m))$, since the discriminant polynomial is integral of degree $2n-2$. In particular $p\le\epsilon m$ cost $O(\epsilon m^3)+o(m^3)$ in weighted negative discriminant valuation by the prime number theorem. We take $\epsilon\downarrow0$ after $m\to\infty$.

## 3. Archimedean bounds

Expand the bordered determinants as above. At the two finite roots for $s=3$ in §3 of [IR45](47-archimedean-discriminant.md), retain the active order-three columns with $Hm<a\le\beta m$, and use the same odd meromorphic column replacements as in that proof for the complete pole matrix before taking minors. The fixed extra evaluation rows introduce poles in their common parameter $a$ only at $\pm b$ with $b\le Hm$ and the truncation poles already in §4 there. Indeed the untruncated value is the difference of two terms of the form $B_*(\pm b)/(\pm b-a)$, with periodic factor uniformly bounded at those noninteger points. Thus the slit interval for the Schwarz estimate is $(Hm,\alpha m+1/2)$. At the two finite roots for $s=2$ the slit interval is $(Hm,m+1/2)$ and the active columns have $\beta m<a\le\alpha m$. The resulting gains are $\mathcal F(0,\beta-H,\alpha-H;w_3)$ and $\mathcal F(\beta-H,\alpha-H,1-H;w_2)$ in the notation of [IR45](47-archimedean-discriminant.md).

At infinity $[X^j]X^n f(1/X)$ uses minors of $C_3$ of size $n-j$, since all border entries are independent of $T$. Thus the gain from §7 there is $2\int_0^{d-2\alpha}Q(z)dz$, with the same $Q$ as before and a shorter width. More explicitly, after changing the column basis before choosing the minor in §2, each term still contains all but at most $17$ of the pole columns. In a Taylor coefficient of degree $j$ at most $j$ more active columns are taken at their linear coefficient. The fixed border columns have polynomial norm and there are at most $\exp(O(m\log m))$ terms after expansion. Thus the finite coefficient estimate in §5 there applies with a loss of only a bounded number of indices. The sum of the finite and infinite widths is $2(\alpha-H)+d-2\alpha<d$, so the archimedean discriminant argument applies. The checker uses

$$
\begin{split}
 w_3&=(10000,2151,-158,595,72,-419,68,114,-124,48,60,-84),\\
 w_2&=(10000,-3873,-1048,2209,-743,-652,692,-72,-186,39,-6,171).
\end{split}
$$

It applies the rational lower estimates of §8 in the companion note with $16384$ cells and rounding to $10^{-8}$. In (A3) of that note take the variable called $h$ there to be $1-\alpha$, and integrate only up to $L=d-2\alpha=13/20$. With $b_*=L-2(1-\alpha)=3/10$, this integral is

$$
2\left(G L^3/3+H_0(b_*^3/3+(1-\alpha)b_*^2)
      +b_*^3(P+1/3-\log b_*)/3\right),
$$

where $H_0$ denotes the constant called $H$ in (A3). The checker verifies the sufficient inequalities in (A3) on the full mixed-minor interval. The certified separate gains exceed $0.1430686$, $0.0140811$, $0.2415248$. Thus

$$
\log|\Delta|\le -0.3986745\,m^3+o(m^3).          \tag{2}
$$

## 4. Exact local form

Fix $\epsilon>0$. Let $p>\epsilon m$ be a large prime, with $p\le12Dm$ for now. Use the measure of IR37 §3

$$
\lambda(a+p^e\mathbb Z_p)=
 \lfloor4a/p^e\rfloor-\lfloor3a/p^e\rfloor-\lfloor2a/p^e\rfloor
          \qquad(0\le a<p^e),
 \qquad M_i=\int_{\mathbb Z_p^\times} t^{-i}\,d\lambda(t).
$$

In particular $M_5=-750G_{p,4}$ by IR37 (7), with $v_p(G_{p,4})=j^0_{p,4}$. The same moment computation at $w=p-5$, using $t^{-5}\equiv t^{p-6}\pmod p$ on units, gives $M_5\equiv -750B_{p-5}/(p-5)\pmod p$. Call a prime good if $p\nmid B_{p-5}$ and bad otherwise. Write $M_5=pY$. At bad primes $Y$ is integral, while at good primes $v_p(Y)=-1$. In the local Gauss estimate write $T=M_3+p^\kappa X$ with $X$ a variable. For signed classes $0<c<p/2$ write $j$ for the integers with $u=c+pj\in\{\pm1,\ldots,\pm m\}$. Put $w_j=w_{|u|}$, $W=\sum_j w_j$. The list $e$ consists of $(\pm b-c)/p$ for the signed zeros congruent to $c$. Explicitly these are $a\pm\rho$ with $a\in\mathbb Z$ and $|c+p(a\pm\rho)|<h m$ for $\rho=1/4$ or $<g m$ for $\rho=1/3$, using that $p$ preserves the two signs modulo each denominator. Write $Z_c=\#\{e\}$, $M=W-Z_c$. Set

$$
R_c(z)=\frac{\prod_e(z-e)}{\prod_j(z-j)^{w_j}},\qquad
 A_c=\frac{M^2-\sum_j w_j^2-Z_c}{4}.
$$

Up to $O_\epsilon(1)$ at class zero the normalization contributes $v_p(\mathcal N)=\sum_c A_c$ by the signed pair differences. In fact each pair inside a positive class contributes $w_jw_{j'}/2$ for two poles, $1/2$ for two zeros, and $-w_j/2$ for a pole and a zero. All these differences have valuation exactly one before their multiplicities are taken, since the nonzero numerators have size $O(m)<p^2$. The local functional on a rational germ $g$ is

$$
\Lambda_c(g)=
 \sum_{x<c/p}h_x g(-x)-\sum_j\operatorname{Res}_{z=j}G_j(z)g(z)
   + p^{3+\kappa}X\sum_j [g]_{j,3}
   - p^6Y\sum_j [g]_{j,5}.
$$

Here $[g]_{j,i}$ is the coefficient of $(z-j)^{-i}$, and $G_j$ is the signed rational difference germ of IR37. Let

$$
B_c=(p^{a+b-M}\Lambda_c(z^{a+b}R_c(z)))_{a,b\ge0}.
$$

Only the first $W+2$ rows and columns are needed. Indeed $\Lambda_c(z^iR_c)$ is a linear combination of jets at $j$ through order $w_j-1$ and values at $-x$, hence satisfies the monic integral recurrence with these nodes and multiplicities. Higher weighted indices are integral combinations of the first $W+2$.

The complete compressed matrix of $f_0$ equals a sum of the $B_c$ multiplied on both sides by integral rectangular matrices, plus an entrywise multiple of $p^2$ and an $O_\epsilon(1)$-rank correction with uniformly bounded denominators. For this, take the proper odd rational $F=t ZUV/P^2$. Let $d_{u,i}$ be its actual principal coefficients at every signed center. Shift the elementary term $(t-u)^{-i}$ in the same cut-off integral as IR37 for arbitrarily large signed $u$, cutting off only where $p\mid t-u$. The correction from nonunit distances for $u>0$ is

$$
D_{u,i}=(-1)^{i-1}\sum_xh_x\sum_{|k-x|<u,\;p\mid k-x}|k-x|^{-i},
$$

with $D_{-u,i}=(-1)^{i-1}D_{u,i}$. For $u=c+pj$,

$$
D_{u,i}+\sum_{x<c/p}h_x(-p(j+x))^{-i}
                   =p^{-i}[s^{i-1}]G_j(j+s).
$$

Indeed after dividing distances by $p$ they are the same shifted lattice by preservation of signs. For $j\ge0$ the extra distances to remove are $j+x$ with $x<c/p$, and for $j<0$ the omitted ones to restore are $|j|-x$ with $x<c/p$. To see the overall sign, before restricting the measure the difference between $\mathcal L_T(F)$ and $\frac12\int\widetilde F\,d\lambda$ is

$$
-\tfrac12\sum_{u,i}d_{u,i}D_{u,i}+(T-M_3)C_3(F)-M_5 C_5(F).
$$

Here $u$ runs over both signs. The shift of the cut-off elementary term in IR37 §3 only needs the level $p^e$ to be sufficiently large compared with $|u|$, which is fixed in taking this limit. Even moments vanish, and $C_1(F)=0$. Exact measure restriction IR37 (10) then adds the terms $h_x\widetilde F(c-px)$ for $x<c/p$. Restoring the deleted principal parts replaces $D_{u,i}$ by the sum on the left of the distance identity for the positive residue representatives, using reflection for the negative representatives. This gives

$$
\mathcal L_T(F)=\sum_{0<c<p/2}\Lambda_c(F(c+pz))
             +\tfrac12\sum_{|c|<p/2}\int\widetilde F(c+pz)\,d\lambda(z)
             +\text{class-zero terms}.
$$

For clarity, these class-zero terms are one half of the same expression $\Lambda_0(F(pz))$ with no atoms, using all signed $u=pj$ among the poles. The distance identity above holds there with $c=0$ and the atom sum empty. This matrix has rank $O_\epsilon(1)$ and denominators of bounded valuation because the pole count is bounded, the regularized jets use only bounded orders, and factors away from the zero class have integral Taylor series. The regular part $\widetilde F$ deletes the **whole** set of principal terms in a residue disk. It has integral regular jets there by partial fractions over mutually coprime monic cluster polynomials over $\mathbb Z_p$. The common integral is in $p^2\mathbb Z_p$. Constants integrate to zero. Modulo $p$, the sum of regular first derivatives over the whole grid vanishes term by term after reducing cluster partial fractions to the simple residue centers with bounded orders $O_\epsilon(1)$. Now use $t=c+pz$ on $F$. The local numerator and denominator contribute $p^{-M}R_c$. All other factors have Taylor coefficients of degree $i$ divisible by $p^i$. Split these regular factors between $U$ and $V$ arbitrarily. Their coefficient sequences without the $p^i$ give integral left and right multipliers of $B_c$. The monic recurrence on each side reduces all higher indices by integral coefficients tending to zero because of the $p^i$. This proves the claimed matrix decomposition.

## 5. Local bounds on the polynomial

Write $t_*=p/m$ for the scaled prime. A shape is the list of $(j,w_j)$, the list of $e$, and the subset of $x$ satisfying $x<c/p$. For fixed $\epsilon$ only finitely many shapes occur. With $r=c/m$ varying in $0<r<t_*/2$, the continuous width of each shape is the length of the set of such $r$. Its actual count is $m$ times that length up to $O_\epsilon(1)$, including any endpoint exceptions. We write $\omega_s$ for these widths, $s$ for a shape.

Use the Gauss valuation $v$ normalized by $v(p)=1$ at $T=M_3+p^\kappa X$, with $X$ of Gauss value zero. Rational powers of $p$ may be taken in a fixed ramified extension. Write $a_\kappa=v(f)$. For any fixed rational threshold $q\le2$,

$$
a_\kappa\ge qdm+\sum_c (A_c+b_c(q))-O_\epsilon(1),\qquad
 b_c(q)=\min_{I,J,\ |I|=|J|}\{v\det B_c[I,J]-q|I|\}.          \tag{3}
$$

This includes the empty minor. Indeed expand by Cauchy–Binet with the local matrices, the common integral matrix and the bounded rank term in a block diagonal sum. Every index supplied by the common integral costs at least two. The bounded rank exception and $n=dm-17$ cost bounded errors. The same bound holds at the shifted Gauss valuations used below.

First take $t_*<3/10$, $\kappa=-3$ and $q=-1$. Both at good and bad primes the entries after removing $p^{a+b-M}$ are integral. Thus $b_c(-1)\ge\min_l l(l-M)\ge-\lfloor M^2/4\rfloor$. Evenness of the $w_j$ gives

$$
a_{-3}\ge -Cm+\frac{|B|+\#\{c:Z_c\text{ odd}\}}4-O_\epsilon(1).              \tag{4}
$$

Here $\sum_a s_a^2=(1+3\alpha+5\beta)m$, and $\sum_c Z_c=|B|+O_\epsilon(1)$. For $t_*<1/50$ omit the odd count.

### 5.1. Weighted elimination

For $4/5\le t_*\le106/25$ use

$$
12\kappa\in\{-96,-84,-72,-60,-48,-42,-40,-36,-24,-12,0,12,16,18,20,24\}.
$$

Compute (3) at each such $\kappa$ treating $Y$ as another independent variable of Gauss value zero. The result gives a lower bound after arbitrary integral specialization of $Y$. At a good prime each minor can lose at most the degree in $Y$. This degree is at most the rank of the coefficient of $Y$ in the block. Each coefficient of order five there uses only the Taylor coefficients of the polynomial argument at $j$ through order $w_j-5$, so the rank is at most $\sum_j(w_j-4)_+$. Across all blocks the loss is at most $2\beta m$. This argument works for every $q$.

Here are details of the exact computation of the bounds at bad primes. Write the moments on $z^iR_c$ as $a_i+p^{3+\kappa}X b_i+p^6Y c_i$. The checker computes these rational coefficients by Taylor expansion of $(z-j)^{w_j}R_c$ at $j$, using

$$
[s^i]G_j(j+s)=(-1)^i\sum_{a=0}^{j-1}\sum_xh_x
        \big((j-a-x)^{-i-1}+(j-a-1+x)^{-i-1}\big)
$$

with signed summation and $[s^i] (u+s)^l=\binom li u^{l-i}$. It clears a fixed common denominator and divides out common integer content. These changes are by $p$-units for all sufficiently large $p$.

For a minor on row and column sets $I,J$ the cost is the sum of

$$
\sum I+\sum J-M|I|\quad\text{and}\quad
 \min_{X^aY^b}\big((3+\kappa)a+6b\big)
$$

where the minimum is over nonzero monomials of the unweighted determinant with entries $a_{i+j}+X b_{i+j}+Y c_{i+j}$. A zero determinant costs infinity. Indeed all nonzero rational coefficients in this fixed finite list are $p$-units eventually. Standard elimination using a pivot of minimum valuation at each step gives the successive Smith exponents, since clearing the row and column of such a pivot uses integral operations. The checker uses fraction-free Bareiss elimination on the unweighted polynomials to store minors, computing residual entry valuations by subtracting the preceding pivot valuation before adding the current row and column weights. The exact divisions are the two-by-two determinantal identity for adjoining two indices to a minor. The checker stops when every remaining entry costs at least two.

For reproducibility the checker uses integer arithmetic even for the bivariate elimination. In a block of size $N_0=W+2$ let $H_0$ be the largest absolute integer coefficient after clearing denominators and removing content. Put $r=1+\sum_j(w_j-2)_+$. The $X$-degree in **every** minor is below $r$ by the rank bound on the order-three jets, exactly as for order five above. By determinant expansion the sum of absolute coefficients of every minor is bounded by $(3N_0H_0+1)^{N_0}$. Choose a power of two $b$ exceeding twice this integer. Substitution $X=b,\ Y=b^r$ therefore encodes every minor injectively in its balanced base-$b$ digits. More precisely, the digit with index $i+rj$ is the coefficient of $X^iY^j$. The signed determinant recurrence is valid after this substitution and every division is checked to be exact. A nonzero pivot polynomial remains nonzero. This is the Kronecker substitution in the function `smith_all`.

For a shape $s$ let $v_{s,i}$ be these exponents below two. Then

$$
L_\kappa=\sum_s\omega_s A_s+
      \max_{q\le 2}\left(qd+\sum_s\omega_s\sum_i\min(0,v_{s,i}-q)\right)             \tag{5}
$$

is a lower bound for $a_\kappa/m$ up to $O_\epsilon(1/m)$ at bad primes. At good primes subtract $2\beta$. The maximum in (5) equals the cost of the cheapest mass $d$ in the list of exponents with weights $\omega_s$, appending any number of exponents of value two. This follows by choosing the threshold to be the cost at the final selected mass, or by piecewise linearity. Thus only a fixed finite set of thresholds is required.

### 5.2. Principal minors at the cubic scale

For $3/10\le t_*<2$ also take $\kappa=-3$ and the shifted valuation

$$
T=M_3+p^{-3}(\tau+p^u X'),\qquad u\in\{1/2,1,3/2,2\},
$$

where $\tau$ ranges over a fixed finite set of nonzero algebraic numbers. Write $a_{\tau,u}$ for this valuation of $f$. In (3) take $q\in\{-7,-13/2,\ldots,-1/2,0\}$. All bounds in this subsection work unchanged at good primes, since $p^6Y$ still has valuation at least five.

The minimum in $b_c(q)$ over all sizes is attained by a principal minor. To see this diagonalize the symmetric matrix $p^{-q}B_c$ by unimodular congruence over the valuation ring in a finite extension containing $p^q$. At an odd prime the pivot of least valuation can be made diagonal by adding basis vectors if needed. The minimum over all minors is the sum of the negative diagonal valuations, by invariance of the determinantal ideals. In the expression of the original matrix as $U^t\operatorname{diag}(d_i)U$, select a coordinate set for which the rows of $U$ corresponding to the negative valuations give an invertible square minor modulo the maximal ideal. In the corresponding principal minor the term on exactly those diagonal entries is uniquely cheapest by Cauchy–Binet, proving the claim.

For an ordered set $i_0<\cdots<i_{l-1}$ the explicit weight in a principal minor after subtracting $ql$ is

$$
l(l-1-M-q)+2\sum_{r=0}^{l-1}(i_r-r).
$$

Only the initial segment and that segment with its last index raised by one have excess below four. Let $D_l(X),D_l^+(X)$ denote the two unweighted determinants on $a_i+X b_i$. Use the zero polynomial if the raised index is unavailable. The discarded $Y$ terms have valuation at least five. Thus a lower bound for $b_c(q)$ is the minimum over $l$ of

$$
l(l-1-M-q)+\min\{4,u\operatorname{ord}_{\tau}D_l,
                          2+u\operatorname{ord}_{\tau}D_l^+\}.                \tag{6}
$$

An identically zero polynomial has order infinity. For the unshifted parameter give every nonzero polynomial order zero. The empty determinant costs zero. We need only

$$
l\le \min\left(\left\lfloor(M+5)_+/2\right\rfloor,
    \sum_{j\ne0}w_j+(w_0-2)_+
          +\#\{x<c/p:-x\notin\{e\}\}\right).
$$

Use $w_0=0$ if absent. The second bound is rank from Taylor coefficients and atoms, using $G_0=0$. The first follows by completing the square in the explicit weight, since $q\le0$ and the additional term is at most four. If the quadratic minimum on nonnegative integers exceeds the rank cutoff in location, the rank cutoff alone already suffices.

The checker computes the univariate determinants $D_l,D_l^+$ by integer elimination at $0,\ldots,l$ and forward differences. The degree is at most $l$. Multiplying the interpolant by $l!$ permits the use of integer coefficients throughout. Remove content and powers of $X$, since the shifted centers are nonzero. Use the nonzero roots of $D_l$ if it is nonzero, or those of $D_l^+$ if $D_l$ vanishes identically. For each shape, roots omitted in this way give no increase in (6). The union over all shapes consists of finitely many algebraic numbers.

It suffices to group these numbers by pairwise coprime squarefree polynomials on whose roots all the required multiplicities are constant. For every nonconstant $f$ form $g=\gcd(f,f')$, retain $f/g$ and repeat on $g$. The retained squarefree layers distinguish every multiplicity. Insert them successively into a common list, splitting both a new layer and each existing element by their common gcd. This preserves pairwise coprimality and the representation of all layers as products from the list. The checker recovers the multiplicities by exact polynomial division. To skip trivial gcd calculations it can certify coprimality modulo $65537$ when both leading coefficients survive. The resulting group size for a polynomial is just its degree. All distinct numbers in the union reduce to distinct nonzero residues over $\overline{\mathbb F}_p$ for all sufficiently large $p$.

Using (3) with (6), replacing counts by continuous widths and maximizing over the stated thresholds gives bounds $L_{\tau,u}$ on $a_{\tau,u}/m$ up to $O_\epsilon(1/m)$. For $3/10\le t_*<4/5$ use the same procedure with the unshifted parameter as the only ordinary bound $L_{-3}$. For $t_*\ge4/5$ use the ordinary bounds from (5). For $t_*<3/10$ the only ordinary bound $L_{-3}$ comes from (4). Outside $3/10\le t_*<2$ we use no shifted bounds.

### 5.3. The range beyond all pole and zero collisions

Suppose $t_*>4(1+h)=106/25$. Now $\mathcal N$ is a $p$-unit and $K(T)$ is integral. Indeed all signed pole differences and all numerators of endpoint distances are less than $p$, as are the numerators of each $a\pm b$ for a center $a$ and zero $b$. The zero classes up to sign are distinct and outside the poles. For each $\rho$ write $v=h$ or $g$ as appropriate. All its classes have positive representatives

$$
c=p\rho+u,\qquad |u|<vm,\qquad u\equiv-p\rho\pmod1.
$$

There are $2vm$ such integers $c$, half on each side of $p\rho$. The two endpoint intervals are disjoint since $(h+g)m<p/12$. All representatives are in $(m,p/2)$. Thus exactly $k$ of the zero classes occur in $p/4<c<p/3$.

At a bad prime, IR37 (8) modulo $p$ now gives the rank bound $p/12-k+O(1)$ for $K(M_3)$, using $F(c)$ on this interval. In applying (8) combine the two evaluations when $c>p/3$, and use $Z(c^2)\equiv0\pmod p$ at the indicated $k$ representatives. The coefficient of degree $j$ in $f(M_3+Z_*)$ therefore has valuation at least $(Dm-p/12-j)_+-O(1)$. By IR37 (16),

$$
v_p(\Delta)\ge m^2(D-t_*/12)_+^2-O(m).                     \tag{7}
$$

At a good prime use the lower bound zero instead. All primes above $12Dm$ have nonnegative discriminant valuation.

## 6. Combining directions in the discriminant

First consider $t_*\le106/25$. For ordinary lower bounds $L_\kappa$ define

$$
\phi(y)=\max_\kappa(L_\kappa-\kappa y),
 \qquad \mathcal B=2\int_0^d \phi(y)\,dy .                                \tag{8}
$$

Call $m_*$ the length in $[0,d]$ on which $\kappa=-3$ is active. For shifted bounds set $u_0=0$ and $u_j=j/2$, $1\le j\le4$. For each $\tau$ take nonincreasing nonnegative numbers $r_{\tau,j}$ with $r_{\tau,5}=0$ and $\sum_{\tau}r_{\tau,1}\le m_*$. Define

$$
\mathcal E=
 2\sum_{\tau,j}(r_{\tau,j}-r_{\tau,j+1})(L_{\tau,u_j}-L_{-3})
             -\sum_{\tau,j}(u_j-u_{j-1})r_{\tau,j}^2.                    \tag{9}
$$

When no shifts are used, take $\mathcal E=0$. We claim that at bad primes

$$
v_p(\Delta)\ge m^2(\mathcal B+\mathcal E)-O_\epsilon(m).                  \tag{10}
$$

For $t_*<4/5$ this holds unchanged at good primes. For $4/5\le t_*\le106/25$ subtract $4d\beta m^2$ at good primes.

Here is the proof, also valid for any fixed assignment of $\kappa$ to intervals of $y$ in (8) in place of maximization, taking $m_*$ to be its assigned length at $-3$. Write the roots in the form $M_3+\xi_i$. The lower Newton polygon at integer abscissa $l$, $1\le l\le n-1$, dominates $a_\kappa-\kappa l$ by the definition of Gauss valuation. By the root formula as in IR37 (16), twice the sum of the polygon at these integers accounts for the leading coefficient and the pairwise lower bounds $\min(v_p(\xi_i),v_p(\xi_j))$. For each $\tau$ and $s>0$ put

$$
N_\tau(s)=\#\{i:v_p(p^3\xi_i-\tau)\ge s\}.
$$

The possible extra pairwise contribution to the lower bound is at least

$$
\sum_\tau\int_0^2 N_\tau(s)(N_\tau(s)-1)\,ds.
$$

Indeed any two roots counted together have valuations $-3$ and difference of valuation at least $-3+s$, and distinct $\tau$ give disjoint sets. The Gauss root formula gives

$$
\int_0^u N_\tau(s)\,ds=a_{\tau,u}-a_{-3}.
$$

Use the assignment in (8) at $y=l/m$. It assigns $mm_*+O(1)$ indices to $\kappa=-3$. On $u_{j-1}<s\le u_j$ apply

$$
N(N-1)\ge2RN-R^2-N,\qquad R=(mr_{\tau,j}-K)_+.
$$

Use a fixed $K$ larger than all the bounded counting errors, ensuring that the total initial $R$ is at most the actual number of assigned indices at $-3$. Upon integrating and telescoping, all coefficients of the actual Gauss valuations are nonnegative. Their sum is $2(n-1)$. Now substitute the lower bounds, allowing the uniform loss $2\beta m$ per Gauss valuation at good primes in the indicated range. The terms $-N$ and the differences arising from bounded rounding cost only $O_\epsilon(m)$, since the lower bounds are $O_\epsilon(m)$ and there are only finitely many parameters. Riemann summation on the fixed intervals proves (10). This order of substitution needs no upper bound for the actual Gauss valuations.

In the checker, the maximizing intervals of (8) are computed by intersections of lines, with exact integration on each interval. For each distinct squarefree group in §5.2 use the same flow for every one of its roots. To choose it, take the increasing concave upper envelope of $(0,0)$ and the four points

$$
(u_j,L_{\tau,u_j}-L_{-3}),
$$

extended constantly past the maximum. Use the successive slopes, which are nonnegative and nonincreasing. They may all be zero. At each positive decrease of slope the envelope contacts the given point. Summing by parts in (9) shows that the contribution before any scaling is the sum of the squared slopes times their interval lengths. If the total initial flow exceeds $m_*$, multiply every slope by the common ratio $\theta$ of $m_*$ to that total. The resulting valid gain is $2\theta-\theta^2$ times the preceding sum.

## 7. Exact integration and prime counting

On any interval in $t_*$ with fixed affine shape widths, the computed lower bounds at each parameter are maxima of affine functions of these widths, including (5) with its finite choices of threshold. To give a pointwise lower bound on such an interval, freeze the maximizing assignment in (8) and the flows in (9) at the midpoint. With these choices every parameter lower bound has a nonnegative coefficient, by $\sum_\tau r_{\tau,1}\le m_*$. Hence the function obtained is convex on the interval. Its average is at least its midpoint value. This argument allows the same frozen choices in the discrete proof of (10) throughout the interval, without continuity assumptions on optimizing assignments. We retain the bounds from (4) and (7) on their own intervals. Write $\mathcal V(t_*)$ for the resulting pointwise coefficient at bad primes on $0<t_*<12D$, before errors.

To describe the exact partition, put $r=c/m$ as above. The boundary lines are

$$
r=0,\quad r=t_*/2,\quad r=t_*/4,\quad r=t_*/3,\quad
 r=\pm v-jt_*\ (v=1,\alpha,\beta),\qquad
 r=\pm v-(j\pm\rho)t_*\ ((v,\rho)=(h,1/4),(g,1/3)).
$$

For $1/50\le t_*<3/10$ only the strip and the last group of lines are needed to count odd classes. In the remaining numerical ranges $t_*\ge3/10$. The integers $|j|\le6$ cover all required lines and all possible shapes, since the pole shifts satisfy $|j|\le1/t_*+1/2$ and the zero shifts $|j|\le H/t_*+5/6$. Intersect all pairs within the strip and split at the resulting $t_*$ values. For $3/10\le t_*\le106/25$ refine at multiples of $1/100$. The ordering is fixed on each open interval, and within each consecutive pair of boundaries the shape is constant. Thus every width is affine. Endpoint choices at fixed $t_*$ affect only bounded counting errors. The resulting bounds are bounded and piecewise continuous on any interval $[\epsilon,12D]$.

The following table gives lower bounds from [check_first.py](../../computations/CP-IR46/check_first.py), rounded down separately. The second column includes the ordinary integral (8) or the bound (7), the last column the improvement (9).

| Range in $t_*$ | Ordinary | Shifted |
|---|---:|---:|
| $0$ to $3/10$ | $-7.6135069$ | $0$ |
| $3/10$ to $4/5$ | $-12.5536736$ | $0.0621547$ |
| $4/5$ to $2$ | $-19.4430808$ | $0.1526613$ |
| $2$ to $106/25$ | $2.1477818$ | $0$ |
| $106/25$ to $147/5$ | $36.8678798$ | $0$ |

In the last range the integral is $4(D-(106/25)/12)^3$. In the first range the checker integrates the affine count in (4) exactly. In the other three ranges it uses respectively $119,142,228$ intervals and rounds each signed contribution down to a multiple of $10^{-12}$ before addition. Using the full precision totals yields

$$
\int_0^{12D}\mathcal V(t_*)\,dt_*>-0.3797835.                         \tag{11}
$$

The certificate uses only Python integers and fractions. The real-place constants are bounded by integer square roots and rational logarithm bounds as in IR45 §8. The lower bounds are summed before the final decimal truncation.

On $4/5\le t_*\le12D$ one may uniformly charge $4d\beta=23/4$ at good primes, since $(D-(106/25)/12)^2<23/4$. Below $4/5$ there is no charge. Combining (7), (10) and the small prime bound of §2 with the prime number theorem gives

$$
\log|\Delta|=\sum_p v_p(\Delta)\log p
 \ge m^3\left(\int_0^{12D}\mathcal V(t_*)\,dt_*-O(\epsilon)-o_\epsilon(1)\right)
       -\frac{23}4m^2\sum_{\substack{(4/5)m\le p\le12Dm\\p\ {\rm good}}}\log p .
$$

Here the omitted initial integral up to $\epsilon$ costs $O(\epsilon)$ by (4). Use (2), (11), and let $\epsilon\downarrow0$ after $m\to\infty$. We obtain

$$
\frac{23}4\sum_{\substack{(4/5)m\le p\le12Dm\\p\ {\rm good}}}\log p
           \ge (0.01889-o(1))m.
$$

Taking $m=200\lfloor X/(200\cdot12D)\rfloor$ changes the lower endpoint $4X/147$ by at most a constant. Since $\log p\le\log X$, the prime number theorem proves (1).

[Reproduction, finite certificate and scope](../../checkpoints/CP-IR46-first-digit.md)
