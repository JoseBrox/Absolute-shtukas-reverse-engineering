# CP117-P. A first-exit estimate for the projected harmonic cut

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-117-harmonic-projection.md) · [Conditional rank theorem](harmonic-rank.md) · [Original test](../../checkpoints/CP-116-ordered-paths.md#3-exact-next-arithmetic-test-on-the-harmonic-packet)

**Status.** The bound below is unconditional at every prime and every fixed precision. It proves the exact ordinary inequality through a large finite range of composite moduli. It does not show summability. The separate all-modulus conclusion in §5 assumes the finite variance condition. [CP118-V](prime-balance.md) has since refuted its all-characteristics premise. The unrestricted price remains open.

## 1. The square map

Use the plane tensor lattice $E$ of rank $b=2^n$, with the axes and their diagonal as high lines, nonnegative position weights $w_l$ and opposite word signs on each pair of colors as in [CP113-T](three-cut-cost.md). Let $Y,Z$ be the complementary zero cuts on the axes, taking the first strictly positive and the second nonnegative. Let $U,U'$ be the diagonal cuts respectively strictly above $a$ and at least $-a$, $a\ge0$. Use primitive intersections and let $P$ project onto $Y$ along $Z$. Write
$$
     A:U\longrightarrow E/U',\quad x\longmapsto Px\bmod U',
     \qquad T_4=\operatorname{tors}\operatorname{coker} A .
$$
Use the signed Gaussian units of [CP116 §3](../../checkpoints/CP-116-ordered-paths.md#3-exact-next-arithmetic-test-on-the-harmonic-packet). The two free ranks are equal even at ties. Over any field, extension of these particular input lattice steps agrees with forming the word steps there, including the complements and the quotient by $U'$. Let $k_K=b^{-1}\dim_K\ker A_K$. Then
$$
                 b^{-1}\dim_{\mathbf F_p}T_4/pT_4
                          =k_{\mathbf F_p}-k_{\mathbf Q}.        \tag{1}
$$
This distinguishes actual torsion from failure of rational injectivity.

Let $F$ be the standard normal upper tail and put $u=F(a)$. For $a>0$ define
$$
    R(a)=2\sum_{j=2}^{\infty}(-1)^j F(ja),\qquad
    G(a)=\min\{\tfrac12-u,\ u-R(a)\}.
                                                                    \tag{2}
$$
Set $G(0)=0$. For the harmonic weights of CP117-R including the random absolute amplitudes, we have
$$
                     \limsup_n \mathbf E\sup_K k_K\le G(a).       \tag{3}
$$
In fact the estimate holds on any deterministic infinitesimal array with $\sum w_l^2\to1$ and $\max w_l\to0$, or random weights with these convergences in probability. Its compatibility with the [flat counterexample](flat-divergence.md) matters for interpreting it.

## 2. A finite inequality by stopping on a word prefix

Use the first-axis adapted basis in each position, resolving one position at a time into its high line followed by its one-dimensional quotient. On the high line the scores of the three colors in order are $(w_l,-w_l,-w_l)$, with the opposite signs on the quotient. In particular the first two colors remain complementary on every remaining packet. Let $d$ be the partial sum of the **diagonal** signs, with uniform independent sign choices to count normalized dimensions. The shifted diagonal thresholds are $a-d,-a-d$. The first and second thresholds are $d,-d$.

The original rank divided by $b$ is at least the average normalized rank of the resulting maps for any prefix stopping rule. Indeed on a single position filter both source and target by the first-axis high line tensored with the remaining space, using the induced filtration on $U$ and the quotient filtration on $E/U'$. Each diagonal step splits with that auxiliary flag by using the diagonal high line and the first axis as low complement. The induced steps are therefore exactly the shifted steps. The projection preserves the auxiliary flag because its two defining marks split in the axis word basis. It induces the new projection, so the associated graded rank is a lower bound. Iterate down the selected branches. This adapts the grading of [CP115-D §2](strict-tail.md) and the barrier argument of [CP114-R](reflected-cuts.md) to an operator with a filtered source **and** a filtered target.

Stop at the first time $\tau$ that $|d|> a/2$. If this never occurs, use just rank zero as a lower bound. Let $H_{\rm rem}(t)$ be the fraction of remaining sign sums strictly above $t$, and use $H_{\rm rem}(t)=\mathbf1_{0>t}$ for no remaining positions. At a stop the rank of the induced map, over every field, is exactly
$$
                           H_{\rm rem}(a+|d|)                   \tag{4}
$$
in remaining dimension units.

* If $d>a/2$, the diagonal source projects onto the remaining $Y$ along $Z$ as soon as the source plus $Z$ fills the packet. This follows by the opposite-word splitting because the diagonal cutoff $a-d\le d$ and the opposite cut $Z$ includes equality. Also $Y+U'$ fills since $d\le a+d$. Thus the map surjects onto the quotient, of normalized rank $H_{\rm rem}(a+d)$ by sign symmetry.
* If $d<-a/2$, replace the projection by the negative of its complement, which induces the same map since $U\subset U'$. The source is disjoint from $Y$ when $(a-d)+d=a>0$, and $Z$ is disjoint from $U'$ when $-2d-a>0$. This gives injection of the source of normalized rank $H_{\rm rem}(a-d)$.

Strict exit avoids boundary issues even at ties of the remaining words. Thus for $a>0$,
$$
            b^{-1}\operatorname{rk} A_K\ge
             \mathbf E_{\pm}\big[\mathbf1_{\tau\le n}
                              H_{\rm rem}(a+|d_\tau|)\big].     \tag{5}
$$
At $a=0$ the opposite splittings give $U\cap Z=0$ and $Y\cap U'=0$, so the map is injective even at ties. At arbitrary $a$, shrinking the source of that central map cannot produce a kernel, and enlarging its denominator to $U'$ then costs at most the added dimension. This gives the first term of (2) in the limit.

## 3. Evaluation by reflection

Fix $a>0$, write $c=a/2$, and define $p_n(t)=\mathbf E_{\pm}[\mathbf1_{\tau\le n}H_{\rm rem}(t)]$. For $t>0$ the unconditional tail at $t+c$ requires a hit. Condition on the first strict exit and pair opposite exiting prefixes by sign reversal. Writing $H_n^*(x)$ for the full sign tail, we get
$$
       2H_n^*(t+c)=p_n(t)+p_n(t+2c)+o(1).                       \tag{6}
$$
Indeed $|d_\tau|$ is between $c$ and $c+\max w_l$. Before dropping the overshoot, the two conditional arguments on the right are $t+c-|d_\tau|$ and $t+c+|d_\tau|$. The change is bounded by twice the unconditional mass of a band of radius $\max w_l$ around $t+c$, by restoring the appropriate signed prefix in each term. The same argument around $a+2c$ lets us replace $H_{\rm rem}(a+|d_\tau|)$ by $H_{\rm rem}(a+c)$ in (5) with mean error $o(1)$. No uniform central limit theorem on short remainders is needed.

For deterministic infinitesimal arrays the characteristic function product $\prod_l\cos(xw_l)$ converges to $\exp(-x^2/2)$ by Taylor expansion, so the full tails converge to $F$ and the band errors vanish. Successive substitution in (6) from $t=a+c$ yields (2)'s series for the limit of $p_n(a+c)$. The final error after any fixed number of substitutions is bounded in the limsup by twice the next normal tail by nonnegativity in (6). The estimate is simultaneous over all fields at every stage. For random arrays use almost sure subsubsequences and bounded convergence. In particular the common absolute harmonic coefficients have squared sum tending to one and maximum tending to zero in probability by the fourth moment bound of CP114-R §2. This proves (3).

## 4. The exact price and a certified finite range

Use the original averaging and rank limit in [CP111-D (1)](column-degree.md). Write $\kappa$ for the limiting average of $k_{\mathbf Q}$ and $D_M$ for the limiting normalized expected $\log|T_4/MT_4|$. Equations (1)–(3) give
$$
        D_M\le (G(a)-\kappa)\log M.                              \tag{7}
$$
Indeed each primary factor of the truncation costs at most its number of generators times the log of its prime power. At $a=0$ the torsion vanishes. For the [four starting rows](../../checkpoints/CP-116-ordered-paths.md#3-exact-next-arithmetic-test-on-the-harmonic-packet) the exact allowance with natural logs is
$$
 C(u,\kappa)=2H(u)+2\log 2+
 (1-u)H\left(\frac{1/2-\kappa}{1-u}\right)+uH(\kappa/u),
                                                                    \tag{8}
$$
with binary entropy $H$. This is at least $C(u,0)$ on $0\le\kappa\le u$, by concavity in $\kappa$ and equality at the endpoints. Thus it suffices to compare $G(a)\log M$ with $C(u,0)$.

The [rational certificate](../../computations/CP-117/check.py) proves uniformly
$$
                    24 G(a)\le C(F(a),0),\qquad a\ge0.           \tag{9}
$$
It suffices to use the first bound of (2) below $0.1$, the trivial $G\le u$ above $2$, and partial sums with an even number of terms (last index odd) of the alternating series for $R$ in between. The function $C(u,0)$ is concave in $u$ since the entropy term with the multiplier $1-u$ is a perspective at fixed mass $1/2$. Hence on every interval it suffices to take the smaller price at its two enclosing probability endpoints. The certificate uses rational lower and upper tails from Taylor's formula and lower bounds for $-\log x$ from the positive series for $2\operatorname{arctanh}((1-x)/(1+x))$. Thus the original inequality is proved for $\log M\le24$, including all $M\le26\,000\,000\,000$. This concerns the label limit at each fixed composite modulus. It gives no bound independent of $\log M$ as $M$ increases.

## 5. What would settle every modulus

Assume [CP115-B (1)](flag-balance.md) over an extension of $\mathbf F_p$ for the prime at hand. Then $k_{\mathbf F_p}\to0$ in mean on the harmonic packet for every fixed $a$. Indeed use [CP117-R (2)](harmonic-rank.md) with $V=K^2$ and the matrix of [CP116-X (1)](fourth-cut.md). The diagonal color has weights $u,1-u$ on the first and second axes. The other colors have weight $1/2$ on the line of $(-1,1)$ and on the first axis, respectively, and zero otherwise. Total degree is two. On the second axis the degree is $1-u$, on the first $u+1/2$, on the third line $u+1/2$, and on any other line $u$. This uses only three distinct lines, including in characteristic two. No scalar subspace has positive excess. The kernel is exactly the projected kernel by elimination, with no rational injectivity assumption. The conclusion follows from (2) of that note. These normalized dimensions are nonnegative, so convergence in mean suffices.

If the assumption holds in every residue characteristic, (1) gives **zero** limiting cost at once for every fixed prime and depth, hence $D(T_4)=\sup_M D_M=0$. Even the test with unequal shifts is then free of additional torsion on the harmonic model. This implication uses no assumption over the rationals. A necessary and sufficient condition for zero cost is just equality of the limiting rational and residue kernel dimensions at every prime. The entropy inequality can also hold at positive cost. None of these alternatives is decided by (9).
