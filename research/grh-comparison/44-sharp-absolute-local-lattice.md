# CB69 — Sharp absolute lifting cube and the full good-prime nonmatching order

Work over $K=\mathbb Q_p$ with the actual Kummer extension $H_q$, $T=\operatorname{Sym}^r H_q(1)$, $V=T[1/p]$ and $q=p^D w$ with $w\in\mathbb Z_p^\times$. Use the A96/GT24 intrinsic Hodge coordinates on $D_{\rm dR}(V)/\mathrm{Fil}^0$ and the image $L_{q,0}$ of integral local Galois cohomology in its zero-valuation subspace, via the Bloch–Kato exponential. Equivalently this is the intersection of the rational image of $H^1(K,T)$ with that subspace. Assume $r\ge 1$ and $p>r+2$. Write $b_j^H$ for the Hodge basis, $0\le j\le r$.

**Proposition.** The following inclusions and equality hold in these original coordinates.
$$
 p^{r+1}\bigoplus_{j=0}^r\mathbb Z_p b_j^H\ \subseteq\ L_{q,0}
 \quad\text{for all }D,\qquad
 L_{q,0}=\bigoplus_{j=0}^r p^{j+1}\mathbb Z_p b_j^H
 \quad\text{if }p\mid D .
$$
The cube exponent is optimal for each such lattice, since its intersection with the last rational coordinate line is exactly $p^{r+1}\mathbb Z_p b_r^H$ by A97/CB25. The diagonal equality also applies at $D=0$. This improves GT24's exponent $2r+1$ at good primes, and lowers A31/A161's full-degree valuation condition to $p\mid D$ for arbitrary unit part.

**Proof.** Put $A=A_{\rm cris}$, $X=[p^\flat]-p$, $Y=[w^\flat]/w-1$ using the compatible roots of A96. Both $X,Y\in\ker(\theta:A_{\inf}\to\mathcal O_{\mathbb C_p})$ satisfy $\varphi(X),\varphi(Y)\in pA$. Indeed Witt Frobenius is a lift of the pth power modulo $p$, and $x^p=p!x^{[p]}\in pA$ for each element of this divided power ideal.

For a Hodge parameter with coordinates $u_j$, the numerator of monomial row $i$ of its de Rham representative, with denominator $\tau^{i+1}$ for the cyclotomic period $\tau$, is
$$
 h_i=\sum_{j=0}^i {r-j\choose i-j}u_j
  \big(-D\log(1+X/p)-\log(1+Y)\big)^{i-j}.
$$
This is A96's Hodge frame with the actual unit logarithm subtracted. Modulo $\mathrm{Fil}^{i+1}B_{\rm dR}$ take the polynomial of total degree at most $i$ in $X,Y$. For every monomial with $m$ valuation-log factors and $i-j-m$ unit-log factors, denote the two total degrees by $n_X,n_Y$. Then
$$
 n_X+n_Y\le i,\qquad n_Y\ge i-j-m,\qquad n_X\le j+m.
$$
Every logarithmic denominator other than $p^{n_X}$ is a product of integers between 1 and $i<p$, hence a p-adic unit. The coefficient therefore lies in $u_j D^m p^{-n_X}\mathbb Z_p$. If $u_j\in p^{r+1}\mathbb Z_p$ its valuation is at least $r+1-n_X\ge1$, and the Frobenius of the entire monomial has valuation at least $r+1+n_Y\ge i+1$ in the sense of p-divisibility in $A$. If $p\mid D$ and $u_j\in p^{j+1}\mathbb Z_p$, the corresponding lower bounds are $j+1+m-n_X\ge1$ and $j+1+m+n_Y\ge i+1$. At $D=0$ only $m=0$ survives. These checks cover constant monomials as well. Thus in either case the polynomial gives a representative $h\in A$ with $\varphi(h)\in p^{i+1}A$.

For $s=i+1$, it follows that $(\varphi-p^s)h\in p^s A$. The absolute Fontaine–Messing sequence has $p^s A\subseteq(p^s-\varphi)\mathrm{Fil}^s A$. Choose $y\in\mathrm{Fil}^s A$ so $h+y$ is a $p^s$-eigenvector of Frobenius. It represents the prescribed numerator modulo $\mathrm{Fil}^s B_{\rm dR}$. Only the Frobenius divisibility of the representative was needed for the correction. Source checked in the author's manuscript, §2.4.3, printed p.22, immediately before Lemma 2.23. [Colmez–Nizioł, *Syntomic complexes and p-adic nearby cycles*](https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf#page=22).

Assemble the eigenvectors divided by $\tau^{i+1}$ in their original étale monomial rows. This gives $\beta\in V\otimes B_e$ lifting the Hodge parameter modulo $V\otimes B_{\rm dR}^+$. Since $\tau\in A$, all its coefficients belong to $\tau^{-(r+1)}A$. This module is Galois stable, including the action on the actual integral coefficient lattice $T$. The rational fundamental period sequence makes $g\beta-\beta$ a rational $V$-valued representative of the exponential. A96's intersection estimate gives
$$
 \mathbb Q_p\cap\tau^{-(r+1)} A\subseteq\mathbb Z_p
$$
since $r+1<p-1$. Consequently the cocycle has values in $T$. This proves both asserted inclusions. For the rank-one crystalline Tate quotients, the volume formula used in A97 is Bloch–Kato, *L-functions and Tamagawa numbers of motives*, Theorem 4.1(iii), printed p.362. Its unramified-base and filtration bound hold here in each quotient. [Original theorem](https://math.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf#page=30). The determinant of $L_{q,0}$ is $p^{(r+1)(r+2)/2}\mathbb Z_p$ in these same coordinates by the saturated integral Tate filtration of A97/CB25. The diagonal sublattice already has that determinant; the index is one. This argument uses the established absolute period and determinant inputs directly. It avoids transferring a cocycle between a crystalline and a semistable representation.

**One-sided bound at every prime.** Set $\epsilon=\lfloor r/p\rfloor$ and $A_p(s)=\lfloor s/(p-1)\rfloor+v_p(s!)$, the rational intersection allowance of A96. Dropping the small-weight hypothesis, the same computation gives
$$
 p^{r+1+\epsilon+A_p(r+1)}\bigoplus_j\mathbb Z_p b_j^H\subseteq L_{q,0},
 \qquad
 p^{\epsilon+A_p(r+1)}\bigoplus_j p^{j+1}\mathbb Z_p b_j^H\subseteq L_{q,0}
 \quad (p\mid D)
$$
where the first inclusion holds for all $D$. In fact the logarithmic denominators in a retained monomial have total valuation at most $\sum_n n/p\le r/p$, summing over the degrees of its individual factors and using $v_p(n)\le n/p$. The extra $p^\epsilon$ pays them before applying both divisibility estimates. Multiplying the resulting cocycle by $p^{A_p(r+1)}$ clears the intersection allowance even outside the small-weight range. These are absolute inverse bounds on integral cohomology. Exact exceptional-prime mixed orders require more information.

**Corollary for the actual marked classes.** Retain all the good-normalization odd prime hypotheses of CB59/65 and A161, including the modern rational moment formulas AP63/65. Take $r=k\ge4$ even, $t=p^dv$, $q=t^2$, $a=v_p(d)\ge1$, $0\le c_u=v_p(\log_p v)-1<a$. With the notation of CB49 write $H=X-r_p Z$, $Q=L_{q,0}/(L_{q,0}\cap\mathbb Q_p H)$, $s=\operatorname{ord}_{L_{q,0}}H$, $b=\operatorname{ord}_Q\bar Z$. Put $v_{\rm an}=2d-k-1$, let $\nu$ be the actual normalized order of the cyclotomic bottom (infinity for zero). Then $s=d-k-1$, and $b=1+\min(\nu,v_{\rm an})$ except that one further unit of order occurs exactly when $\nu=v_{\rm an}$ and the leading adjacent bottom minor cancels, as in AP66.4. In all these cases
$$
 e=a-\min(c_u,b),\qquad
 b^{\rm mix}=\max(c_u,b),\qquad
 w_2=s+\min(c_u,b),\qquad w_3=s+c_u+b .
$$

Indeed $p\mid2d$ gives the full diagonal lattice by the proposition and $d\ge p>k+2$. The normalized analytic row orders in rows $k-l$ of $X,Z_{\rm an}$ are $s+l,v_{\rm an}+l$. Since $v_p(r_p)\ge d$ and $\nu\ge0$, the bottom row of $H/p^s$ is a unit. The top row is divisible by $p^k$. The exterior of $H,Z$ is that of $X,Z$, so AP66.4 gives precisely the displayed criterion including the zero bottom. Eliminating the bottom row of $Z$ against $H/p^s$ gives its top coordinate order at least $\min(\nu,v_{\rm an})+k$. Thus $p^{-b}\bar Z$ has zero top row modulo $p$. In contrast A161's integral reference $U=(R-dm_0)/p^{c_u}$ has unit normalized top logarithm, unchanged modulo $p$ by the elimination. Here $m_0$ is any integral valuation-one lift and $R$ is the binomial reference on compatible Kummer roots. This works also for $c_u=0$. The two residual vectors are independent. Using the actual congruence $\eta-dm_0\equiv p^{c_u}U+(\beta/\psi_0)Z\pmod{p^a L_{q,0}}$ from CB59/65, the rank-two exterior calculation gives the four orders above. The tail allowance $2d-(2k+1)\ge a$ holds since $d\ge p^a$ and $p\ge k+3$. This covers the remaining A161 cases $a=1,c_u=0$ and $a=2,c_u=0$, including critical and vanishing bottom, on the stated inputs.

For explicit lowest-depth examples take $k=4$, $t=p^{p^a}(1+p)$, $a=1,2$ and $p=11,13,37$. The actual bottom anchors of CB53/A162 are respectively $0,0,1$; the smoothing multiplier at this weight is a unit at all three primes. Then $s=p^a-5$, $b=b^{\rm mix}=1,1,2$ respectively, $e=a$, $w_2=s$ and $w_3=s+b$. These are six local parameters. Their interpretation uses the repository's existing actual period and Coleman inputs.

The result gives the test at a critical value through the actual bottom residue. It supplies neither that residue uniformly in the weight nor an unrestricted high-order cyclotomic mean. Exact mixed orders at small and normalization-exceptional primes (including the dyadic lattice), and the independent adelic lower bound retain their existing status.

**Verification.** Run `python3 check_absolute_frobenius_orders.py` from the directory containing the companion. CPython 3.12.16 checked 36,765 good-prime and 59,737 small-prime coefficients of exact rational truncated logarithm polynomials, with degrees through 10 and the five valuation choices in the script. It also checked the actual three finite Mazur sum orders above modulo each `p²`, independently of the A162 implementation, and 132 integer exterior models of the proved leading-row shapes, including nine critical cancellations and nine vanishing bottoms. The polynomial and exterior calculations test the arithmetic consequences. They do not execute the infinite period-ring comparison, general splitting-field computation, or a full cohomology specialization.
