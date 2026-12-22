# Rational flags from finite equation windows

[@artuskg](https://github.com/artuskg) (AI-assisted research). Adapted from [pull request #73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/73) at [`e24b6b87`](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/e24b6b873d47562d6683cfe5537c19e4872c015c/research/foundations-rebuild/rational-flags-from-finite-equation-windows.md).

**F0.7a / F0.7b. A reconstruction theorem under the existing scalar comparison.**

Can the ordinary scalar directions in finite equation tests identify a rational object? The answer for one fixed presentation goes beyond a test for integers. Maximize intersection length over ordinary direct summands of each dimension and take the upper concave envelope. This recovers a polygon of rational intersection ranks with error $O(1/\log N)$ for **any** growing modulus $N$. Each strict corner recovers a unique rational subspace by reducing an ordinary lattice. In particular full ordinary graph readings on growing menus force a rational matrix. It is integral at each prime with readings of unbounded depth.

Sections 1–4 assume the scalar comparison specified below. Section 5 treats the [weak completion of marked scalar graphs](zero-isolation-for-marked-scalar-graphs.md), where presentations may change. It gives an independent ordinary criterion using the raw input indices and two consecutive windows. The two conditions there control different failure modes. Neither set of hypotheses is asserted for arbitrary native word operations. These are paper arguments with [exact finite controls](https://github.com/artuskg/Absolute-shtukas-reverse-engineering/blob/e24b6b873d47562d6683cfe5537c19e4872c015c/research/foundations-rebuild/check-rational-flags.py). The reconstruction retains rational subspaces, not a compatible family of integral images or unique local maximizing summands. These are reviewed paper arguments, not a Lean formalization.

Proof base [`c4024b4f`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c4024b4fe8affb45c074384377824ac0efbd6c50). The [rebuild plan](PLAN.md) asks for a condition preventing escape at the scalar unit. The rational subspaces below use the ordinary scalar operations of the comparison. The physical marks in §5 are an additional input.

## 1. The two polygons

Take the generated rational objects on powers of a row $M$ of mass one as in [AP-006.2 §§3–5](../intrinsic-comparison/geometry-from-prime-power-tests.md). Assume the scalar case of [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) with its ordered comparison hypotheses. In particular we use faithful modular rank, rank-nullity, primitive lifts preserving intersections and constrained inverse images, and additive local lengths. The primitive lift $\Lambda_p S$ has reduction $S_{p,h}$ of length $h r(S)$ in powers of $O_h=O_p/p^hO_p$. Write $f(S)=f(S;I)\ge0$ for log covolume at unit covariance. Logs are natural.

Fix $S\le M^m$, $m\ge2$, $\rho=r(S)$, $H=f(S)<\infty$. For a rational subspace $V\le\mathbf Q^m$, write $VM$ for the image of a basis matrix on the corresponding row power. Its primitive lattice comes from the saturated integer basis of $V$ by unimodular completion. Put
$$
 t(V)=r(S\cap VM),\qquad R_j=\sup_{\dim V=j}t(V).
$$
The function $t$ is the rank seen on a rational choice of output directions. Let $P$ be the least concave majorant of $(j,R_j)$ for $0\le j\le m$, linearly interpolated between integers. We have $P(0)=0$, $P(m)=\rho$ and $P(j)\le\min(j,\rho)$. Write $\gamma_i=P(i)-P(i-1)$ and $\delta_i=\gamma_i-\gamma_{i+1}$ for the interior slope drops.

At $N=\prod p^{h_p}>1$, $T=\log N$, a test of dimension $d$ chooses at each displayed prime an ordinary free rank-$d$ direct summand $W_p$ of $(\mathbf Z/p^{h_p})^m$. Let $W_p O_{h_p}$ denote its action on the measured rows, using a basis completed over the residue ring. The **contact** is
$$
 c(W)=\sum_{p\mid N}\log p\,\ell(S_{p,h_p}\cap W_p O_{h_p}).
$$
For each integer $0\le d\le m$, take the point of height $\max_{\dim W=d}c(W)/T$ over $d$. Let $P_N$ be the least concave majorant of these points.

No relation between different menus is required. Use
$$
 k=\log(2/\sqrt3),\qquad K_m=\lfloor m^2/4\rfloor k .
$$

**Theorem.** Uniformly on $[0,m]$,
$$
             P\le P_N\le P+(H+K_m)/T .                              \tag{1}
$$
For each $\delta_d>0$ there is a unique rational $d$-plane $V_d$ attaining $P(d)$. They form a flag. Given a test of dimension $d$ with $c(W)\ge P(d)T-e$, $e\ge0$, the first $d$ vectors of the basis in §2 span $V_d$ as soon as
$$
                 \delta_d T>2(H+K_m+e).                              \tag{2}
$$
In particular one may use any maximizing test and $e=0$. The flag is recovered over $\mathbf Q$ even when the maximizing direct summand is not unique at any depth. Section 3 gives an explicit price for freshly solved equations.

**Rational corners.** We have
$t(V)+t(V')\le t(V\cap V')+t(V+V')$
by modularity, since the sum of the intersections lies in the intersection with the sum. At a strict corner $P(d)=R_d$. Two different $d$-planes intersecting in dimension $d-j$ have total reading at most $P(d-j)+P(d+j)\le2P(d)-j\delta_d$. Hence all planes strictly within $\delta_d/2$ of the supremum coincide, which also proves attainment. For two corners $d<b$, failure of inclusion would give $P(d)+P(b)\le P(d-j)+P(b+j)$ for some $j>0$, impossible by the slope drop at $d$. Finally the reduction of the saturated basis of any $V$ gives contact at least $t(V)T$ by the inclusion of the primitive lift of the intersection. This proves the lower bound of (1).

## 2. The lattice calculation

Form the ordinary lattice
$$
 L=\{z\in\mathbf Z^m:z\bmod p^{h_p}\in W_p\ \text{for all }p\mid N\}.
$$
Its index is $N^{m-d}$ and it contains $N\mathbf Z^m$. Choose a basis $g_1,\ldots,g_m$ by successively taking a shortest nonzero vector in the orthogonal projection of $L$ off the preceding span, and lifting it in $L$. At each step the image is a lattice because the preceding span is rational. A shortest vector is primitive in the quotient lattice, so the prefixes are saturated in $L$ and the construction gives a basis. Ties and choices of lifts are immaterial to the estimates.

Write $l_i$ for the projected lengths. Then $l_i\le N$ by projecting the multiples $Ne_j$ of the coordinate vectors. To obtain $l_{i+1}\ge(\sqrt3/2)l_i$, lift the next shortest vector in the previous projection and subtract an integral multiple of the current one to make its component along that vector at most $l_i/2$ in absolute value. Its norm is at least $l_i$. Put
$$
 x_i=T-\log l_i,\qquad X_j=\sum_{i\le j}x_i.
$$
Thus $x_i\ge0$, $x_i-x_{i+1}\ge-k$, $X_m=dT$ and $X_j\le\min(j,d)T$. Indeed $\prod_{i\le j}l_i$ is the norm of a nonzero integer exterior vector, hence at least one.

Write $g$ for the basis matrix, $S'=g^{-1}S$, $F_i=\langle g_1,\ldots,g_i\rangle_{\mathbf Q}$ and $t_i=t(F_i)$. The key estimate is
$$
                      c(W)\le H+\sum_i(t_i-t_{i-1})x_i .             \tag{3}
$$
In the notation of AP-006.5,
$$
 D(g,S')=\sum_p\log p\,\ell(\Lambda_p S:g\Lambda_p S')
                  =\rho T-c(W).
$$
In fact $g\Lambda_p S'=\Lambda_p S\cap gO_p^m$ by constrained inverse image. The latter ambient image is the preimage of $W_pO_{h_p}$ at each displayed prime and the whole unit elsewhere. To see this, lift a completed basis of $W_p$ to a matrix invertible over $\mathbf Z_{(p)}$. In those coordinates the last $m-d$ rows of $g$ are divisible by $p^{h_p}$, and removing these factors leaves a matrix of unit determinant at $p$ by the index of $L$.

The change-of-coordinates law (3) of AP-006.5 gives
$$
 f(S';(g^\top g)^{-1})= H+D(g,S').
$$
Apply its projection inequality (4) successively to the last coordinate, discarding nonnegative indices. In the first $i$ coordinates the object is $S'$ intersected with that coordinate power, of rank $t_i$. The covariance is the inverse Gram matrix of the first $i$ columns. The last variance is $l_i^{-2}$ and its Schur complement is the inverse Gram matrix of the preceding columns, by the inverse block formula. The projected object has rank $t_i-t_{i-1}$. Scaling from its nonnegative unit log covolume contributes at least $(t_i-t_{i-1})\log l_i$. Sum these bounds and use $t_m=\rho$ to get (3).

Let $Q$ be either $P$ or the least concave majorant of $(i,t_i)$ for this basis. Write $\beta_i=Q(i)-Q(i-1)$ and $\epsilon_i=Q(i)-t_i$. Summation by parts gives
$$
 \begin{aligned}
 \sum_i(t_i-t_{i-1})x_i
   &=\sum_i\beta_i x_i-\sum_{i<m}\epsilon_i(x_i-x_{i+1}),\\
 Q(d)T-\sum_i\beta_i x_i
   &=\sum_{i<m}(\beta_i-\beta_{i+1})(\min(i,d)T-X_i).
 \end{aligned}
$$
Here $0\le\epsilon_i\le\min(i,m-i)$ because $t_i\ge\rho-(m-i)$ and $Q(i)\le\min(i,\rho)$. Since $\sum_{i<m}\min(i,m-i)=\lfloor m^2/4\rfloor$, this gives
$$
 c(W)+\sum_{i<m}(\beta_i-\beta_{i+1})(\min(i,d)T-X_i)
             \le Q(d)T+H+K_m .                                    \tag{4}
$$
Taking $Q=P$ proves (1) by concavity. For (2) use the polygon of the basis. If $F_d\ne V_d$, then $t_d\le P(d)-\delta_d$ by supermodularity against the maximizer. Any chord through indices $d-a,d+b$ with $a,b\ge1$ has value at $d$ at most $P(d)-ab\delta_d/(a+b)\le P(d)-\delta_d/2$, by the slopes on either side. Hence $Q(d)\le P(d)-\delta_d/2$, contradicting (4) under (2). $\square$

## 3. Fresh equations, hidden witnesses and moving presentations

Take a direct sum $U=\bigoplus U_i$ of named elementary rows, integer matrices $A,B$ with $B$ having $m$ outputs, $F=U\cap\ker A$ and $S=BF$. The **fresh** observation and its contact are
$$
 R_{p,h}=B(U_h\cap\ker(A\bmod p^h)),\qquad
 c_R(W)=\sum_{p\mid N}\ell(R_{p,h_p}\cap W_p O_{h_p})\log p.
$$
Use exactly the reductions of the input predicates. Do not impose a uniform bound on the depth needed to lift a witness. Put $D_A=D(A,U)$ and $D_B=D(B,F)$.

For every test dimension one has
$$
 -D_B\le c_R(W)-c(W)\le D_A.                                     \tag{5}
$$
The same bounds hold for the difference of total lengths without a test summand. Indeed $Z_h=(B\Lambda_p F)_h$ is contained in both observations. The cost of $S_h/Z_h$ is bounded by the local $D_B$ index. Write $J=\Lambda_p U$ and $Y=AJ$. The extra witnesses modulo $p^h$ before applying $B$ form the quotient
$$
 \frac{\{x\in J:Ax\in p^hO_p^{\,\mathrm{rows}(A)}\}}
      {\Lambda_p F+p^h J}
 \simeq \frac{Y\cap p^hO_p^{\,\mathrm{rows}(A)}}{p^hY}
 \hookrightarrow \Lambda_p(AU)/Y .
$$
The last arrow divides by $p^h$ using purity. Therefore $\ell(R_{p,h}:Z_h)$ costs at most the local $D_A$ index. Intersecting both with any test summand can only decrease the respective costs over the common intersection with $Z_h$. This proves (5).

Apply AP-006.5 (5) to $A$ on $U$, then to $B$ on $F$. Drop the nonnegative log covolumes of $AU$ and $F\cap\ker B$, and use the elementary calibration (1) there. With $H_{\rm bin}$ the binary entropy in nats and $\mathcal L_s$ the sum of the top $s$ log singular values with fractional last multiplicity,
$$
 H+D_A+D_B\le
 P_0:=\tfrac12\sum_i H_{\rm bin}(r(U_i))
             +\mathcal L_{r(AU)}(A)+\mathcal L_\rho(B).              \tag{6}
$$
Empty sums are zero. A coarser bound uses $\log2$ for each entropy and the sum of positive logs of singular values of each matrix.

Thus the fresh polygon differs from $P$ by at most $(P_0+K_m)/T$ in absolute value. For (2) with a maximizing fresh test one may replace $H$ by $P_0$, since its primitive contact is at least $P(d)T-D_A-D_B$ at a corner. In (4) one may use $c_R$ with $P_0$ replacing $H$.

**Recognizing corners from the data.** Write $C_0=P_0+K_m$ and $\widehat\delta_d$ for the slope drop of the fresh polygon. Then $|\widehat\delta_d-\delta_d|\le4C_0/T$ by taking the second difference. Thus $\widehat\delta_d>6C_0/T$ certifies a true corner and recovers its plane by (2). If all rational readings are multiples of $1/b$ for some known positive integer $b$, each nonzero $\delta_d$ is at least $1/(b d(m-d))$. Indeed its adjacent corner spacings are at most $d,m-d$ and the heights there lie on this grid. Consequently $T>10 C_0 b\lfloor m^2/4\rfloor$ suffices to identify the entire flag by this test. With unrestricted real ranks there is no claimed uniform bound on the smallest positive drop.

**A test without knowing the polygon.** Suppose $\rho=d$ is an integer with $0<d<m$. Put
$$
 A_W=P_0+K_m+dT-c_R(W).
$$
If $A_W<T/2$, there is a unique rational $d$-plane with $t(V)>d-1/2$. It is $F_d$ above. Moreover, with $z=g_1\wedge\cdots\wedge g_d$,
$$
 d-t(F_d)\le A_W/T,\qquad \log\|z\|_2\le A_W .                       \tag{7}
$$
Indeed (4) for the basis polygon gives $Q(d)>d-1/2$. Every chord skipping $d$ is bounded by $d-1/2$ using the roof $\min(i,d)$, so $t_d=Q(d)$. Two distinct such planes would have sum of readings at most $2d-1$. Write $a=d-t_d$. The slope drop of $Q$ at $d$ is at least $1-2a$. Keep just this term of (4), using $dT-X_d=\log\|z\|_2$, to get
$$
 aT+(1-2a)\log\|z\|_2\le A_W.
$$
Since $A_W<T/2$, this proves (7).

If two stages of this type have tests agreeing on $G=\gcd(N_1,N_2)$, their recovered planes coincide whenever $A_{W_1}+A_{W_2}<\log G$. Indeed both integer exterior vectors reduce into the same determinant line on the common menu. All two-by-two minors of their pair of coordinate lists are divisible by $G$. If independent, their exterior area would be at least $G$, in conflict with (7). This controls the recovered planes, without asserting equality of the measured objects.

**A single presentation with full graphs.** Suppose for a fixed $A,B,U$ the fresh readings themselves are ordinary direct summands of dimension $d$ on menus with $T\to\infty$. The total-length version of (5) gives $\rho=d$. Now $c_R(W)=dT$ for those tests. For $0<d<m$, (7) forces $t(V)=d$ for one fixed rational plane, since the plane above the threshold is unique. Thus $S=VM$ by faithful rank. The cases $d=0,m$ follow immediately from rank. The same rationality conclusion holds if $\rho=d$ is known and the contact deficit is $o(T)$.

Split the coordinates into $d$ inputs and $m-d$ outputs and suppose the reported summands are graphs. Take a saturated basis matrix $\binom{X}{Y}$ of $V$. If $X$ were singular, a primitive integer kernel vector $z$ would give a primitive vertical vector $(0,Yz)$ by basis completion. Its line of length $h$ at every depth meets every graph trivially. This loses at least $T$ of contact, contradicting (5) for large $T$. Thus $V$ is the rational graph of $YX^{-1}$.

At a fixed prime let $b_p=\ell(\Lambda_p(AU):A\Lambda_p U)$ and take a fresh graph $C_{p,h}$ at depth $h>b_p$. By (5) the length of the image of $Y-C_{p,h}X$ on the unit rows is at most $b_p$. Each entry of valuation $a<h$ costs at least $h-a$ by restricting and projecting to its two coordinates. Thus $Y\equiv C_{p,h}X$ modulo $p^{h-\lfloor b_p\rfloor}$. The stacked basis is split modulo $p$, so $X$ is invertible there. The rational matrix is integral at this prime and agrees with the reported graph to at least $h-\lfloor b_p\rfloor$ digits. In particular arbitrarily deep observations at each fixed prime force an integer matrix, with every compatible local read equal to it.

A real graph must respect the same rational annihilators to inherit this conclusion. For ordinary equations this follows by extension of scalars. With an unconstrained real label one can attach any real matrix to identical finite data. The theorem tests ordinary summands attached to a global object. It leaves open the larger local fields of [AP-007.19a](the-valued-field-of-scalar-graphs.md).

## 4. Lines, sharpness and ties

Take $\rho=1$ and $d=1$. A contact above $T/2+H+K_m$ forces a unique rational line meeting $S$ in rank greater than half by the primitive version of (7). Conversely suppose a primitive rational vector $q$ spans such a line and $t=t(\mathbf Qq)$. It is the **unique best primitive test at each depth**, in the following quantitative sense. For locally primitive vectors $v_p$ representing the tested lines let $s_p$ be the largest $s\le h_p$ where $v_p,q$ agree projectively, allowing zero. Then
$$
 c(q)-c(v)\ge(2t-1)\sum_{p\mid N}(h_p-s_p)\log p .                   \tag{8}
$$
At one prime omit $p$ and put $s=s_p$, $h=h_p$. Quotient by the tested line using the exterior map $u_v:x\mapsto v\wedge x$, whose kernel is that line by primitivity. Put $\lambda_j(v)=\ell(u_v S_{p,j})$, equal to $j$ minus the local contact. Reduction to $s$ has image of length $\lambda_s(q)$. Write $S\cap qM=qD$. The kernel contains $u_v((qD)_{p,h})$ of length $t(h-s)$, since the minimum valuation of the minors of $(v,q)$ truncated at $h$ is $s$, and $\Lambda_p(qD)=q\Lambda_p D$ by integral basis completion. On the other hand $u_q S_{p,h}$ lies in the reduced primitive image of generic rank $1-t$. Its kernel on reduction to $s$ has length at most $(1-t)(h-s)$. Subtracting the bounds and summing proves (8), including $s=0,h$.

**The threshold and the concave envelope.** Use $M\simeq W_0^2$, $r(W_0)=1/2$, with the simultaneous integral coordinates of [AP-007.20d §1](rational-projective-heights-inside-one-row.md) when supplied, or ordinary rational two-space with lengths divided by two. Take the graph on $M$ of
$$
 C=\begin{pmatrix}0&2\\1&0\end{pmatrix}.
$$
There is no positive-rank rational line intersection, since $bC-aI$ has nonzero determinant $a^2-2b^2$ for every rational direction $(b,a)$. For a locally primitive pair there is a unit entry. Elimination gives finite contact $\frac12\min(h,\nu_p(a^2-2b^2))$, with $\nu_p(0)=+\infty$. At $7$, lift the root $a=3,b=1$ one digit at a time using the unit $2a$. The maximum is $h/2$ at every depth. At $3$ there is no projective root even at depth one and the maximum is zero. In both cases the polygon has value $1/2$ in the middle. Raw maxima need not converge to $R_1$, even for one fixed prime. Equality in (8) occurs on a split graph with two of three equal coordinates at slope zero and one at slope one, testing the latter.

More generally if $t(V)\le \dim(V)/m$ for all rational $V$, then $P(j)=j/m$ and a line has contact at most $T/m+H+K_m$. For sharpness take ordinary $M=\mathbf Q[X]/(X^m-2)$ with lengths normalized by $m$ and lattice given by the monomial basis. Use $S=\{(x,Cx,\ldots,C^{m-1}x)\}$ with $C$ multiplication by $X$. Eisenstein at two gives a field, so every proper rational plane has zero reading by a nonzero annihilating row of degree below $m$. Take a prime dividing $(2m)^m/2-1>1$. It is prime to $2m$, and $2m$ is a simple root of $X^m-2$ there. Lift a root $a$ through every depth by the unit derivative. The test $(1,a,\ldots,a^{m-1})$ requires just $Cx=ax$. Comparing successive monomial coefficients gives one free coordinate and the final equation $(a^m-2)x_{m-1}=0$. This gives contact $h/m$ in local length.

**A strict corner with ties at every depth.** Return to the two-dimensional model for $C$ above and take $(x,2Cx,0)$ in three rows. The unique rational two-plane of reading one is $\langle e_1,e_2\rangle$ and $P(1)=1/2$. Yet at every $2^h$ both this plane and $\langle e_1,e_2+2^{h-1}e_3\rangle$ contain the whole reduction. This is why (2) recovers a rational span from a basis of the congruence lattice.

## 5. A test on consecutive raw input ports

Now work just with the ordinary two ports of the [weak completion](zero-isolation-for-marked-scalar-graphs.md). They can be the same signed unit edge of two fixed [marked K packets](recovering-the-word-metric-from-the-marks.md#2-the-graph-packets) whenever the presentation acts by the same scalar equations on every edge coordinate. We use the named input and output, without changing their basis or dropping unsaturated indices. There is no Frobenius or mixed-flag transport in this test.

At stage $n$ write the actual integral port image as
$$
 \mathbf Z(c_n,d_n)=g_n\mathbf Z(b_n,a_n),\qquad
 c_n=g_nb_n>0,\quad g_n>0,\quad \gcd(b_n,a_n)=1,\quad
 \sigma_n=d_n/c_n .
$$
Assume $\sigma_n$ converges in $\mathbf R$. At every $p^{h_{n,p}}\parallel N_n$ with $h_{n,p}>0$, the reported relation is the full graph of a common $\beta_p\in\mathbf Z_p$ and contains the reduction of the raw image. This also permits a chosen sequence of windows within a weak completion when those windows actually agree with the limit. Write $G_n=\gcd(N_n,N_{n+1})$.

**Proposition.** The slopes eventually equal one integer and every $\beta_p$ equals it if both bounds below hold.
$$
 \sup_n\frac{\operatorname{lcm}(c_n,c_{n+1})}{G_n}<\infty,\qquad
 \limsup_{n\to\infty}(h_{n,p}-\nu_p(c_n))=+\infty
                       \quad\text{for each fixed }p.               \tag{9}
$$

**Proof.** Put $l_n=\operatorname{lcm}(c_n,c_{n+1})$. Scale the two raw generators to the same **integral** input $l_n$ and subtract on the common menu. Then
$$
                 l_n(\sigma_n-\sigma_{n+1})\in G_n\mathbf Z .
$$
By convergence and the first bound this integer divided by $G_n$ tends to zero. The slopes are eventually one rational $\sigma$. At a fixed prime, $c_n(\sigma-\beta_p)\in p^{h_{n,p}}\mathbf Z_p$ on the tail. The second condition forces $\sigma=\beta_p$ in $\mathbf Q_p$. A rational integral at every prime is an integer. $\square$

Bounded raw input index and eventual coverage of every fixed prime power imply (9). The new test allows unbounded indices. For example use $y=3x$ together with $k_n z=x$, where $k_n=1+n!$, and take $N_n=(n!)^4$ for $n\ge2$. Then $c_n=k_n$, each $k_n$ is a unit on its menu, and (9) holds.

**How to read the index from the equations.** Include the port coordinates among the unknowns. Choose any independent rows spanning the rational row space of the integral system and call this matrix $A_n$ of rank $r$. This leaves its exact integer kernel unchanged. Keep the full original system for fresh tests. Delete the input column to form $A'_n$. Its rank is still $r$ since some solution has nonzero input. Write $\Delta$ for the positive gcd of the $r$-row maximal minors, with value one for $r=0$. Then
$$
 c_n=[\operatorname{im} A_n:\operatorname{im} A'_n]
     =\Delta(A'_n)/\Delta(A_n)\le\prod_{\rho\ \mathrm{row\ of}\ A_n}\|\rho\|_2.
$$
The index is the order of the deleted column modulo the others, exactly the least positive possible input. The gcd formula follows by integral diagonal reduction and the bound by Hadamard's inequality. In particular fixed row norm bound $R\ge1$ and ranks $r_n$ suffice when $R^{r_n+r_{n+1}}/G_n$ stays bounded and $h_{n,p}-r_n\log_p R$ is unbounded above for every $p$.

Another sufficient visibility test for fresh equations is that the largest $p$-valuation of the nonzero Smith factors of the **full** system is less than $h_{n,p}$ along arbitrarily deep readings at that prime (zero if there are no factors). In Smith coordinates a solution at that depth reduces modulo $p$ to an exact integral kernel vector modulo $p$, since every constrained coordinate vanishes modulo $p$. Apply this to a solution with input one. It forces $p\nmid c_n$ along these readings. Ordinary transposition preserves the nonzero Smith factors, though it does not by itself identify the input mark.

### Two failures if one condition is dropped

**Insufficient overlap despite individually cheap stages.** Start with $N_1=2$, $\sigma_1=0$, $\beta^{(1)}=0\bmod 2$. Recursively put
$$
 N_{n+1}=(n+1)N_n^{\,n+1},\qquad
 b=1+n(n+1)N_n .
$$
This $b$ is odd and coprime to $N_{n+1}$. Take $a\equiv\beta^{(n)}\bmod N_n$ closest to $b/2$ on a prescribed side, alternating strictly above and strictly below. Set $\sigma_{n+1}=a/b$ and $\beta^{(n+1)}=a/b\bmod N_{n+1}$. The residues extend one another since $b\equiv1\bmod N_n$, and $n!\mid N_n$. Use the single equation $b y=a x$ after dividing both coefficients by their gcd. Its raw input index $c_{n+1}$ divides $b$ and the fresh graph is full on its menu. The real error is at most $N_n/b$, so the limit is $1/2$. Each primitive row has log norm $o(\log N_{n+1})$ at its own stage, and visibility holds at every prime. Yet successive slopes differ, so $l_n/G_n\ge1/|\sigma_n-\sigma_{n+1}|\to\infty$. In fact $\log l_n/\log G_n\to1$ since $G_n=N_n$, $\log c_n=o(\log N_n)$ and $\log c_{n+1}\le\log N_n+O(\log(n+1))$. Replacing boundedness by the corresponding asymptotic log exponent at most one would fail.

**One permanently masked prime.** Use the hidden-witness equations from the marked scalar graph test with $B=2^n,D=2$,
$$
 y=Bz,\qquad w=0,\qquad w+B(2Bz-x)=0,\qquad
 N_n=2^n\,\operatorname{odd}(n!),
$$
where $\operatorname{odd}$ removes all powers of two. The raw image is $2^n\mathbf Z(2,1)$, $c_n=2^{n+1}$. On the menu the fresh graph is zero at two and slope $1/2$ at every odd prime present. The first bound of (9) holds with ratio $4/\operatorname{odd}(n!)$, but $h_{n,2}-\nu_2(c_n)=-1$. This example can even use bounded coefficients by computing $Bz$ and $B(2y-x)$ by successive doublings with new variables. Each introduced value is uniquely specified over every ring. Thus a bounded alphabet of operations alone does not ensure the local condition.

**Remaining question.** For the actual allowed sequences of marked operations, can one bound the overlap cost and prove unbounded visible input precision separately at each fixed prime, or prove a substitute? Neither local completion nor the existence of the scalar degree proves these growth statements for changing presentations.

## 6. Exact finite controls

Run `python3 -I -B check-rational-flags.py` in this directory. The checker uses only the standard library. It keeps squared volumes and exponentiates the inequalities by twice the row dimension, so the tests use integer or rational comparisons. On CPython 3.12.16 it printed

```text
lattices 2265 contacts 10943 corner certificates 25 near-full tests 31
fresh frames 1792 line tests 44800 extra 640 lost 1056 visible graphs 3032
abstract profiles 6129 near-full profiles 6
companion solutions 56 in dimensions 2..8
root and tie depths 12, growing indices 13, nested transitions 7, masked tests 25
OK
```

The models use a row $\mathbf Q^k$ with length and log covolume divided by $k$. The checker takes all ordinary nontrivial summands for $m=2$ at $N=2,3,4,6,7,8,9,12,14,25,49$ and for $m=3$ at $N=2,3,4,5,6,7,8,9,10,12$. In dimension three these are primitive lines and kernels of primitive rows. The eight model frames are listed in `models()`. It tests (3), (4) for $P$, corner recovery when the stated sufficient bounds apply, the primitive version of (7) and split controls for (8). It checks kernel sizes by determinantal divisors and also by full enumeration for $N\le4$.

For (5)–(6) it uses every ordered pair of rows of a two-equation system on $(x,y,z)$ with entries in $\{-1,0,1\}$ on $x,y$ and $\{-2,-1,0,1,2\}$ on $z$, retaining exactly those whose cross product has a nonzero port projection. The projection keeps $(x,y)$. It enumerates fresh solutions and scalar lines at $N=2,3,4,6$. The visible-graph count uses $N=2,3,4$. The two loss counts range over frame and modulus pairs. For the summation by parts and the near-full bound, the abstract checks use $2\le m\le4$, rank increments in $\{0,1/2,1\}$ and $x_i\in\{0,1/2,1,3/2\}$ with $T=1$, an interior integral sum and the required prefix bounds. They take the least nonnegative adjacent error on each profile, with no assertion that every profile is realized by a lattice. Companion roots use dimensions two through eight at eight depths each. The quadratic and tied-plane controls reach depth twelve. The last controls test §5 at $2\le n\le14$ for growing input index, seven consecutive nested transitions, and $1\le n\le5$ at $2^n,3,5,7,9$ for the masked prime.

No finite enumeration here proves the infinite-rank statements, the analytic comparison assumptions, or any limit.
