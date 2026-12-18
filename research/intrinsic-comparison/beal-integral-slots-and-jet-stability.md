# Actual joint Beal slots and a finite Taylor-kernel stability test

**Status and source pin.** Two restricted comparisons with OpenAI’s December papers, on actual modules and actual row kernels. Neither proves a Schanuel or Beal statement. All sources below are pinned to OpenAI repository commit d8a83e95f2784780115951f4e26343f0de305676. The [complex Schanuel paper, lines 150–205](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L150-L205) uses integration paths, the shared loop and estimates for arithmetic translates, including persistence after finite extensions and mean truncated order independent of cutoff. The [p-adic paper, lines 208–247](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L208-L247) treats every $p$ and inputs in $\{z\in\mathbf C_p:v_p(z)>1/(p-1)\}$, without assumed algebraicity of the exponential values, and gives a universal differential rank statement. The [formal scope note 382](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/382.md#L14-L30) distinguishes the linked Schanuel declarations from general tensor/period comparisons, exponential-field decidability, and the local dimension formula. The [Beal scope note 385](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md#L11-L27) explicitly states that Lean proves Beal by a different proof from the paper below. We read those source claims, not replayed the Lean formalizations.

The project’s finite simultaneous Gauss witnesses, its ordinary Witt functors on labelled carriers, and the moving Kummer frame estimates have different types from the untilt rings. The first comparison identifies a new actual same-column calculation in those rings, not a derivation of those rings from the project. The second supplies a finite counterpart to one Taylor-kernel stability requirement, not the source’s ambient analytic argument.

## 1. Integral simultaneous slots in the Beal paper

Use precisely the localized shared column and the chosen bracket of $p$ in [Beal, lines 1381–1511](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1381-L1511). Write $A=A_{\inf}=W(\mathcal O_{\mathbf C_p^\flat})$, $\xi_i=\varphi^{-i}(p-\langle p\rangle)$, and $\theta_i=\theta\varphi^i$. The source gives $A$ a domain structure, $\theta_i:A\to\mathcal O_{\mathbf C_p}$ surjective, and $\ker\theta_i=(\xi_i)$. Fix finitely many slots $i\ge0$ with requested orders $r_i\in\{1,2\}$. This is a calculation on the underlying slot system; the particular Beal proof uses a more restricted list of slots at each base frequency. Set
$$
 B_i=A/(\xi_i^{r_i}),\qquad H_i=B_i[1/p],\qquad
 d_i^{\mathrm{all}}=\prod_{j\ne i}\xi_j^{r_j}.
$$
Use $v(p)=1$. For distinct slots,
$$
 v(\theta_j \xi_i)=
 \begin{cases}
 1,& j>i,\\
 p^{\,j-i},& j<i.
 \end{cases}
 \qquad
 p^{-j}v(\theta_j\xi_i)=p^{-\max(i,j)}.
 \tag{1}
$$
For $j>i$ the two evaluations in $\theta_j\xi_i$ have values $1,p^{j-i}$, and for $j<i$ the second is the chosen successive root with value $p^{j-i}<1$. Thus the minimum has no cancellation. It follows in particular that the $\xi_i$ are distinct principal primes and that none divides $p$.

**Actual integral gluing.** In the ring $A$, the intersection of these powers of distinct principal primes is their product: primality and cancellation give this factor by factor. The same argument shows that each $(\xi_i^{r_i})$ contracts from $A[1/p]$ without change. Consequently
$$
 D=A/(\textstyle\prod_i\xi_i^{r_i})\hookrightarrow \prod_i B_i
     \hookrightarrow\prod_i H_i .
$$
After inverting $p$ the first map is an isomorphism: distinct $\xi_i$ are invertible modulo each other in $A[1/p]$, since the zeroth quotient is $\mathbf C_p$. But integrally the image supported at receiver $i$ is exactly $d_i^{\mathrm{all}}B_i$, because every other receiver must lie in the common kernel. This gives the actual conductor for independent slot building, not an assumed product structure.

When receivers are added in any order, write $d_i^{\mathrm{prev}}=\prod_{j\ \mathrm{before}\ i}\xi_j^{r_j}$. The diagonal quotient has an exact defect filtration with successive terms $A/(d_i^{\mathrm{prev}},\xi_i^{r_i})$, by the usual difference sequence for the two ideals at each addition. The conormal filtration on this term has $r_i$ graded copies of $\mathcal O_{\mathbf C_p}/(\theta_i d_i^{\mathrm{prev}})$: multiplication by $d_i^{\mathrm{prev}}$ is strict for the finite $\xi_i$-filtration, since its nonzero residue acts injectively on each ambient grade $\mathcal O_{\mathbf C_p}$. Summing the valuation of these graded principal defects with the source’s weight $p^{-i}$ gives
$$
             \sum_{i<j}r_i r_j\,p^{-j}.
 \tag{2}
$$
By (1) a pair contributes this same amount in either ordering. This is an explicit weighted calculation on this filtration, not the assertion of a length functor for arbitrary $A$-modules.

For $r_i=1$ at all $N$ slots, the smallest integer $M$ with $p^M$ annihilating the CRT cokernel is **exactly $N-1$**. Indeed each isolated output must belong to $\theta_i(d_i^{\mathrm{all}})\mathcal O_{\mathbf C_p}$ after scaling; the maximum over receivers of its valuation is $N-1$, attained at the largest index by (1). For contiguous slots $0,\ldots,N-1$, the weighted defect tends to $p/(p-1)^2$, despite the absence of a uniform annihilator exponent. For general $r_i$, write $\gamma_i=v(\theta_i d_i^{\mathrm{all}})$. If $e_i=\lceil\gamma_i\rceil$, lift $p^{e_i}/\theta_i(d_i^{\mathrm{all}})$ to $A$ and raise the resulting congruence modulo $\xi_i$ to the $r_i$th power. This proves that $p^{\max_i r_i e_i}$ annihilates this finite gluing defect. In particular exact gluing after inversion of $p$ does not supply an integral product, even when the weighted cost is bounded.

## 2. Exact shared-column pivots in two dominance regimes

In the source’s basis let the allowed coordinates be $Y_1\in T A$, $Y_2\in T^{-1}A$, with $T$ a bracket of rational valuation $\tau\ge0$ at slot zero, and put $S=(\widetilde s_i)_i$ for the source’s algebraic lift tuple. Their actual output module in $\prod H_i$ is $T D+T^{-1}S D$. This equals $T D$ **if and only if** $T^{-2}S\in D$; for $s\ne0$ it equals $T^{-1}S D$ **if and only if** $T^2S^{-1}\in D$. Testing membership of the second generator is necessary and sufficient, since these are modules over the *same* $D$. One may check membership via the sufficient conductor criterion: the tuple at receiver $i$, divided by $d_i^{\mathrm{all}}$, is integral in $B_i$ for every $i$.

The following genuine nonconstant-slope cases follow, where $c=v(s)$ and the first-order coefficient $\partial s$ is the one in the paper, defined by the bracket-versus-algebraic lift:

* **First side.** If $c/r_i\ge 2p^i\tau+\gamma_i$ for all slots and $v(\partial s)\ge2p^i\tau+\gamma_i$ at each order-two slot, then the module equals $T D$.
* **Second side.** If $s\ne0$, $v(\partial s)\ge0$ at each order-two slot and $(2p^i\tau)/r_i\ge c+\gamma_i$ for all slots, then the module equals $T^{-1}S D$.

For the first side, the bracket term of $\widetilde s_i$ is $\varphi^{-i}\langle s\rangle$. Choose an integral Teichmüller $r_i$th root $E$ of it (the tilt is algebraically closed; at $p=2$ this also follows directly from Frobenius). Its zeroth residue is divisible by $\theta_i(T^2 d_i^{\mathrm{all}})$. Surjectivity lifts an equality $E=(T^2 d_i^{\mathrm{all}})u+\xi_i v$ in $A$, so its $r_i$th power is divisible by $T^2 d_i^{\mathrm{all}}$ modulo $\xi_i^{r_i}$. At order two the remaining term is $\xi_i$ times the conormal coefficient $\partial s$ under $\theta_i$; division by the denominator is integral on this grade by the assumed valuation. Thus $S T^{-2}\in D$. For the second side $\widetilde s_i$ is itself integral in $B_i$ by the stated first-order bound. Apply the same root argument with an $r_i$th bracket root of $T^2$, dividing its power by an integral lift of $\widetilde s_i d_i^{\mathrm{all}}$. This gives $T^2S^{-1}\in D$. No nonarchimedean phase matching or replacement of $\partial$ by an ordinary $p$-derivation has been used. The conditions are sufficient, not necessary. For example $s\in\mathbf Z_p^\times$ uses the constant $s$ in every receiver and immediately gives the second side; $s=0$ gives the first.

In either dominance regime, once the earlier $a_i$ readings at each slot vanish, the residual scalar input lies in exactly $\prod_i \xi_i^{a_i}A$. This includes the joint and not just the individual kernel. For the next reading at slot $j$, divide by the existing same-slot power and evaluate at $\theta_j$. Apart from its scalar multiplier, the minimum is $\sum_{i\ne j}a_i v(\theta_j\xi_i)$, attained by the product times $1$ since $\theta_j:A\to\mathcal O_{\mathbf C_p}$ is onto. The scalar multiplier is $p^j\tau$ in valuation units in the first regime and $c-p^j\tau$ in the second: on a conormal grade only its zeroth value matters. Thus the total sum of the local pivots weighted by $p^{-j}$ is
$$
 \begin{cases}
 \displaystyle \tau\sum_i r_i +\sum_{i<j} r_i r_j p^{-j},&\text{first side},\\[4pt]
 \displaystyle \sum_i r_i(p^{-i}c-\tau)+\sum_{i<j} r_i r_j p^{-j},&\text{second side}.
 \end{cases}
$$
The cross-term is exactly the integral gluing calculation (2). This is an exact same-column pair of subcases of the source’s sequential pivot computation, not its general order profile, its global inequality, or a Beal proof.

**A failing isolated-pivot inference.** Take just slots $0,1$ of order one, $s=p^a$ with integer $a\ge1$, and rational $\tau$ such that $\varepsilon=a-2p\tau\in(0,1)$. Both isolated tests strictly choose the first side, but the joint minima differ from both a separated sum and pure shared first-side dominance. Write $F=Tz+sT^{-1}y$. The first pivot is $\tau$. Its kernel gives $\theta_0 z=-(s/\theta_0(T)^2)\theta_0 y$, so $p\,v(\theta_0 z)\ge(p-1)a+\varepsilon\ge1$. The Frobenius congruence $\theta_1 z\equiv(\theta_0z)^p\bmod p$ gives $v(\theta_1 z)\ge1$. At slot one the ratio $s/\theta_1(T)^2$ has value $\varepsilon$. Taking $y=1$ and lifting the prescribed $\theta_0z$ attains the second minimum $p\tau+\varepsilon$, because the two terms have distinct valuations. Thus the weighted sum is $2\tau+\varepsilon/p$, not the isolated $2\tau$ and not the pure shared value $2\tau+1/p$. Strict isolated preference alone does not imply same-column dominance. Ordinary coefficient functions after a single finite Gauss specialization cannot be substituted for these untilt couplings without a comparison on the actual kernels.

## 3. A finite valuation analogue of keeping Taylor lifts stable before taking kernels

The [p-adic Schanuel paper, lines 11237–11267](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/build/main.tex#L11237-L11267) expressly corrects Taylor coefficients in an ambient flag with a stability estimate **before** restricting to zero output. The following is an exact same-object stability statement in the finite valuation language of the project’s primitive Gauss tests. It supplies a concrete threshold under finite, rank-preserving hypotheses, not the paper’s replacement on general analytic families.

Let $V$ be a valuation ring with a real valuation (discreteness is unnecessary). Two finite matrices $A,A'$ on the same source have equal positive rational rank $r$, with entries of $A'-A$ of valuations at least $\eta$. Let $a$ be the largest nonzero finite Smith-pivot order of $A$ and assume $\eta>a$. Choose integral Smith coordinates $A=\operatorname{diag}(D_0,0)$; finite elimination over a valuation ring permits this, after scaling by a common nonzero scalar if necessary. Write $A'-A=(E_{ij})$. For $X=D_0+E_{11}$ the matrix $1+D_0^{-1}E_{11}$ is invertible over $V$, since its determinant is a unit. Equal rank makes the Schur complement zero, so the exact lattice kernel of $A'$ is the graph
$$
            y\longmapsto(-X^{-1}E_{12}y,y)
$$
over $\ker_V A$. This is an integral unimodular source shear with difference from the identity of valuation at least $\eta-a$. For rank zero and equal rank the kernels agree trivially.

If $P,P'$ are output matrices with entries of $P$ of valuations at least $c_0$, and those of $P'-P$ at least $\nu$, the actual output matrices on these same integral kernel coordinates differ by entries of values at least $\mu=\min(\nu,c_0+\eta-a)$. For every real anchored depth $h\le\mu$ their anchored Smith values agree: after multiplying the output rows by a scalar of valuation $-h$, the difference is integral and does not change the lattice obtained by adjoining the emergency identity. If the real value is not in the original value group one may adjoin an independent formal Gauss scalar; old minors and the adapted kernel bases are unaffected. If the output ranks also agree and $\mu$ exceeds the largest finite order $b$ of the original kernel-output map, the same block argument in the target carries its primitive image to the perturbed primitive image by a target shear of valuation at least $\mu-b$. This gives an explicit finite pivot budget for nested stable operations.

The threshold loss is genuine even with fixed ranks: over $\mathbf Z_p$, take $A=[p^a,0]$, $A'=[p^a,p^\eta]$ with integers $\eta>a\ge0$ and the fixed output $P=[1,p^u]$ with $u>\eta-a$. The old output on the exact kernel has order $u$, the new one has order $\eta-a$. The first possible unequal anchored depth is just above the displayed buffer. A rank change, or escaping finite orders on a sequence whose normalized profile has converged, defeats the corresponding uniform conclusion. This is why neither the project’s moving Kummer frames nor its raw polynomial Gauss atlas alone provides the actual analytic rank and ambient-flag replacements used by the paper.

**Unresolved.** The integral slot calculation is at one fixed prime and controls a specified local algebraic column. It does not produce a joint placed geometric degree or identify the paper’s first-order coefficient with the project’s additive Witt ghosts. The stable finite Taylor test does not supply geometric chart construction, analytic rank bounds, or primitive-recursive variation. The complex period estimates, the full p-adic Schanuel argument and the two distinct Beal proofs remain external.

The [finite Taylor checker](../../computations/check_finite_taylor_kernel.py) checks the depth cutoff on 177,147 exact integer-kernel instances (Python 3.12.16) and includes the strict post-cutoff countertest. It does not simulate the untilt rings or prove an analytic lift theorem.

For exactly two order-one observations, the [complete paired calculation](beal-two-order-one-slots.md) does not require either dominance hypothesis.
