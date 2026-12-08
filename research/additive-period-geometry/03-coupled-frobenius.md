# AP6 — Integral chartwise Frobenius transport on the coupled polylogarithm connection

**Status:** proved here at the stated local scope, using classical depleted polylogarithms; no priority claim. All finite-place matrices below have independently controlled normalized norms, and the complex fundamental matrix has a uniform logarithmic-height budget. These are transports in one specified algebraic logarithmic connection, not a single adelic rational comparison, a new absolute category, or an AP4 map. Independent expert review and kernel verification pending.

## AP6a. An integral analytic continuation, rather than a formal primitive

Retain the AP5 rank-three bundle on $X=\mathbb P^1_{\mathbb Q}\setminus\{0,1,\infty\}$, in its fixed rational basis, with connection $d-A$ and $A=f_x E_{21}+g_x E_{32}$, where $f_t=dt/(1-t)$, $g_t=dt/t$ and $E_{ij}$ is the matrix unit. It is not a direct sum of two Kummer connections: in the complex monodromy about 0 and 1 the first subdiagonal entries are respectively $(0,2\pi i)$ and $(-2\pi i,0)$ (up to the simultaneous convention for orientation). Conjugating to a common basepoint by a unipotent horizontal transport does not change these entries. Their commutator is a nonidentity central unipotent element, with central coefficient equal up to sign to $(2\pi i)^2$. This follows by multiplication of lower unitriangular matrices. Thus the length-two coupling is genuine, albeit classical.

For a prime $p$, define the affinoid
$$
U_p=\{\,|t|_p\le1,\quad |1-t|_p=1\,\},
\qquad \mathscr A_p=\widehat{\mathbb Z_p[t,(1-t)^{-1}]}^{\,p}.
$$
The completion is the integral restricted-power-series algebra of this affinoid (equivalently the quotient with a variable $u$ and $(1-t)u=1$); its elements have supremum norm at most one. For $s=1,2$ there is an actual element $D_{s,p}\in\mathscr A_p$ whose Taylor expansion at 0 is
$$
D_{s,p}(t)=\sum_{\substack{n\ge1\\p\nmid n}}\frac{t^n}{n^s}.
$$
This is the classical $p$-depleted polylogarithm, not a newly invented period. See A. Besser, *Finite and p-adic polylogarithms*, Proposition 2.1, [arXiv:math/0006051](https://arxiv.org/abs/math/0006051), including the measure expression originating in Coleman's work. We give an elementary direct construction for precisely the domain and normalization used here, so no assertion about Coleman branches or overconvergence is needed.

For $k\ge1$, set
$$
R_{s,k}(t)=\frac{\sum_{1\le n<p^k,\ p\nmid n} n^{-s}t^n}{1-t^{p^k}}.
$$
The denominator is invertible in $\mathscr A_p$ because its reduction is $(1-t)^{p^k}$. The Taylor coefficient at any index not divisible by $p$ is the inverse $s$-th power of its representative in $[1,p^k-1]$, hence is congruent to the desired coefficient mod $p^k$; coefficients divisible by $p$ vanish. The reduction of $\mathscr A_p$ mod $p^k$ is $(\mathbb Z/p^k)[t,(1-t)^{-1}]$, which injects into $(\mathbb Z/p^k)[[t]]$ via expansion at zero: multiply by a power of $1-t$ to check injectivity. Therefore $R_{s,k+1}-R_{s,k}$ belongs to $p^k\mathscr A_p$. Completeness yields the element and the uniform bound. In particular its reduction is the usual finite-polylogarithm polynomial divided by $1-t^p$; the series on $|t|<1$ and the analytic continuation on the whole indicated affinoid are now independently established.

Write $\phi_t:t\mapsto t^p$. Differentiation extends continuously on this algebra, since the derivatives of both generators are integral, and the Taylor map is injective by the same reduction argument. Thus
$$
dD_{1,p}= f_t-\frac1p\phi_t^* f_t,\qquad
dD_{2,p}=D_{1,p} g_t,\qquad \phi_t^*g_t=p g_t.
$$
The differential identities apply off the pole $t=0$; the second has a removable singularity there. For $0<|t|_p<1$ we have $|D_{s,p}(t)|_p=|t|_p$ by the strictly dominant linear term. These observations apply also at $p=2$. No common characteristic-zero Taylor series with all these $p$-dependent coefficients exists: the coefficient of degree $p$ is zero for this $p$, and $1/p^s$ for every other prime. The functions therefore do not by themselves define a single formal leaf over $\mathbb Q$ to which a global A-analyticity theorem could be applied.

## AP6b. Actual Frobenius matrices on all three charts

The three expressions of the same connection matrix in the **unchanged bundle frame** are
$$
\begin{array}{c|c}
t & A\\ \hline
x & f_t E_{21}+g_t E_{32}\\
1-x & -g_t E_{21}-f_t E_{32}\\
1/x & (f_t+g_t)E_{21}-g_t E_{32}.
\end{array}
$$
This is substitution of differentials, not an identification of their horizontal primitive values (the branch issue in AP2 persists).

Let $D=\operatorname{diag}(1,p,p^2)$ and abbreviate $D_s=D_{s,p}(t)$. On each chart domain $t\in U_p\setminus\{0\}$, define $F_t:\mathcal E\to\phi_t^*\mathcal E$ by $F_t=D G_t$, with
$$
G_x=\begin{pmatrix}1&0&0\\-D_1&1&0\\-D_2&0&1\end{pmatrix},\quad
G_{1-x}=\begin{pmatrix}1&0&0\\0&1&0\\D_2&D_1&1\end{pmatrix},\quad
G_{1/x}=\begin{pmatrix}1&0&0\\-D_1&1&0\\D_2&0&1\end{pmatrix}.
$$
Here the functions on each right-hand side are evaluated in the indicated chart coordinate. These are invertible horizontal maps in the stated direction: $dF_t=(\phi_t^* A) F_t-F_t A$. Indeed the first subdiagonal equations use $dD_1$ and $\phi_t^*g_t=pg_t$; the $(3,1)$ equation is respectively $-p^2 D_1g_t$, $p^2 D_1g_t$, $p^2 D_1g_t$, which agrees with the displayed matrix derivatives. The diagonals are constant. The same calculation also covers the terms in the inversion chart where $g_t$ occurs in both subdiagonal entries.

All $G_t$ and their inverses have entries in $\mathscr A_p$; in the fixed basis with max norms their operator norms are exactly 1 (the diagonal entries are 1). In the unmodified lattices the actual $F_t$ and $F_t^{-1}$ have norms respectively 1 and $p^2$, by their diagonal entries and the ultrametric inequality. Equivalently $F_t$ carries the source lattice isomorphically to the target lattice $D\mathscr A_p^3$, with the induced transported lattice norm. This is a graded Frobenius modification, with elementary divisors $(1,p,p^2)$, not an identification of unmodified lattices in both directions. The three chart domains cover every rational $p$-adic point of $X$: if $|x|_p>1$ take $1/x$, if $|1-x|_p<1$ take $1-x$, and otherwise take $x$. At a bad prime exactly one chart is admissible and its $t$ has positive valuation. At a good prime all three charts are admissible.

The normalized gauge has a nonzero central entry on every such bad tube, since $D_2/t$ is a unit. This is nonvanishing of a specified entry, not by itself a basis-independent motivic class. The nonabelian monodromy above certifies nontriviality of the underlying connection.

## AP6c. Controlled change of Frobenius lifts at good rational places

On the good overlap the inversion chart induces exactly the same lift $x\mapsto x^p$ as the $x$ chart, and its matrix agrees exactly. To see the latter, replace $t$ by $1/t$ in $R_{s,k}$ and reindex $n\mapsto p^k-n$. Mod $p^k$ one obtains $R_{s,k}(1/t)=(-1)^{s+1}R_{s,k}(t)$ for units with $1-t$ a unit. Passing to the limit proves the same identity for $D_{s,p}$.

The lift from $1-x$ is $x\mapsto 1-(1-x)^p$. On a good rational point both lifted values have the same nonzero, nonunit-puncture-free residue as $x$. For $p$ odd, horizontal transport $P_{ij}$ of $d-A$ from the value of one lift to the value of another exists on their common residue disc, and is lower unitriangular. Its two first-subdiagonal entries have valuation at least 1, and its central entry has valuation at least 2. Here is a direct estimate. At a good disc center the Taylor coefficients of both $f_x$ and $g_x$ are integral; the displacement $\delta$ belongs to $p\mathbb Z_p$. A single integral has coefficient denominators at most $n$ in degree $n$, hence $n-v_p(n)\ge1$. An iterated integral of length two has degree $n\ge2$ coefficients which are sums of integers divided by $nj$ with $1\le j<n$, hence every evaluated term has valuation at least $n-v_p(n)-v_p(j)\ge2$. The last inequality follows from $v_p(m)\le(m-1)/2$ for $p\ge3$ (the integer sum is at most $n-2$). These bounds tend to infinity with degree, by $v_p(m)\le\log_p m$, proving convergence on the disc and the asserted divisibilities. The resulting triangular horizontal fundamental solutions give unique transport and exact composition of transports. For $p=2$ there are no rational good residue classes (the only nonzero residue equals 1), so no overlap estimate is required for our rational benchmark.

Consequently $D^{-1}P_{ij}D$ and its inverse are integral. The discrepancy between the chosen horizontal maps, in the common source frame, is the actual automorphism
$$
C_{ij}=F_j^{-1}P_{ij}F_i=G_j^{-1}(D^{-1}P_{ij}D)G_i.
$$
It and its inverse have norm 1, and $C_{jk}C_{ij}=C_{ik}$ by composition of transports. This is a norm-controlled chart correction; equality of the two remaining Frobenius normalizations after transport is **not** asserted. In particular this is only local coherence of the specified maps, not a descent datum identifying the different primes.

## AP6d. The real period matrix and the limit of the result

On the positive rational locus choose the real branches and write $\ell=-\log(1-x)$, $b_0=\log x$, $L_2=\operatorname{Li}_2(x)$. An actual fundamental solution in the same fixed basis is
$$
Y(x)=\begin{pmatrix}1&0&0\\\ell&1&0\\L_2&b_0&1\end{pmatrix},\qquad dY=A Y.
$$
For $x=a/c$, $h=\log c$, both $|\ell|,|b_0|\le h$, $|L_2|\le\zeta(2)$, and $|\ell b_0|\le 2/e$: for $x\le1/2$ use $-\log(1-x)\le2x$ and $-x\log x\le1/e$, then interchange $x,1-x$ on the other half. The inverse has central entry $\ell b_0-L_2$. With the usual maximum vector norm and its row-sum operator norm,
$$
\max(\|Y\|_\infty,\|Y^{-1}\|_\infty)\le1+h+\zeta(2)+2/e.
$$
Thus the Archimedean log cost is $O(\log(2+h))$, independently of the arithmetic target. The positive real branch is explicit; this does not assert an uncorrected real comparison in the negative-argument AP2 chart.

**What is still missing:** the primewise removal of $D$ cannot be counted as a zero-cost global rational Tate normalization; the unweighted inverse cost $2\log p$ at every prime would even have divergent sum. Nor are the Archimedean periods rational matrix entries. We have constructed a common classical connection, its explicit chartwise integral graded Frobenius modifications, and local comparison matrices with controlled norms, but no common all-place weight-changing operation or nontrivial global source with a new degree inequality. The comparison to the Legendre Hodge object is a separate problem; see [AP7–AP9](04-elliptic-extension-ramification.md). In particular AP6 neither contradicts AP3c nor solves the AP4 budget. The weight-one coupling and actual absolute Tate normalization must be independently constructed; no A-analyticity of a characteristic-zero polylogarithmic formal leaf has been claimed.

The [CP-C02 checkpoint](../../checkpoints/F0-5c-C02-period-transport.md) records exact finite checks of the series, inversion and differential equations.
