# CP-S17-B. The least cost of a cycle of cuts, down to each Smith depth

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-cycle-cost.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

Support · F0.7a and F0.7b · 15 December 2026 · Written proofs for review

**Scope.** The product axiom (A5) of [Ulam, Definitions 5.2–5.3, pp. 13–14](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf) is the successive-column inequality already targeted in [M32461, lines 48–56](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L48-L56). Its matrix includes the identity on the starting rows. We apply that test to the **ordinary lattice** realizations of [CP106-G](six-cuts-and-the-arithmetic-obstruction.md) and [CP106-B](six-row-boolean-certificate.md). We remove the hypothesis of exact pairs, optimize the actual entropy budget and identify a simultaneous minimum at every finite depth. These conclusions concern a class of rational diagrams and their ordinary lattices. The axioms allow more general local models.

## 1. The sharp test

Let $E$ have dimension $d>0$ over $\mathbb Q$. Take $m\ge2$ low spaces $L_i$ of dimension $k>0$ and $m$ high spaces $H_j$ of codimension $k$. The maps $f_{ji}:L_i\to E/H_j$ are the natural projections. Suppose the nonzero ones are isomorphisms forming one bipartite cycle of length $2m$. Call its two perfect matchings $P,Q$, also denoting by these letters the corresponding sparse isomorphisms between the two direct sums. In the case $m=3$ label the three missing edges diagonally, so $L_i\subset H_i$ and the six other maps are isomorphisms as in CP106-B. We impose no independence within the two families. Put
$$
 M=(P^{-1}Q)^m|_{L_1},\qquad
 h(a,b)=\det(aI+(-1)^{m-1}bM),\qquad F(a,b)=D h(a,b)
$$
where $D$ is the least positive integer clearing the rational coefficients of $h$. Then $F$ is primitive since $h(1,0)=1$.

Start with these $2m$ spaces in separate rows. Add $m$ full columns with upper block $I_m$ and lower block of integer weights on the cycle, zero elsewhere. Write $a,b$ for the products of the weights on $P,Q$, respectively. Assume $F(a,b)\ne0$. Let $\alpha=k/d$, $H$ denote binary entropy, and use natural logarithms. For this test the inequality is attainable by some full lattice on $E$ if and only if
$$
 \boxed{\quad d^{-1}\log |F(a,b)|\ \le\
  2m H(\alpha)+m\alpha\log\big(|a|^{1/m}+|b|^{1/m}\big).\quad}       \tag{1}
$$
One lattice simultaneously minimizes all the untruncated costs here, including at each prime separately. The test only uses the two matchings. Adding supported entries elsewhere can increase the entropy allowance.

**Proof of the index formula.** Fix any full lattice $\Lambda$. Give $L_i$ its intersection lattice $U_i$ and $E/H_j$ its quotient lattice $V_j$. Put $B_\Lambda=[\bigoplus V_j:P(\bigoplus U_i)]$. Project out the initial spaces and pivot the low quotient rows by integral complements to $U_i$ in $\Lambda$. This leaves the weighted cycle between the $U_i$ and the $V_j$. Its determinant in integral bases is, up to sign,
$$
                       B_\Lambda h(a,b).
$$
Indeed, for nonzero weights on $P$, factor out the weighted $P$. The second term then cycles the summands with product $(b/a) M$ on the first. Eliminating $m-1$ identity pivots gives the sign $(-1)^{m-1}$. Polynomial identity allows zero weights. Varying one weight on each matching as independent indeterminates shows $D\mid B_\Lambda$.

The full quotient map is square and nonsingular. Thus every column increases normalized rank by one. Its successive saturation costs add to the log index of this full map even when earlier columns fail to be primitive. In fact, in the ambient quotient lattice let $A_i$ be the sum of column images through $i$ and $B_i$ its saturation. For $C_i=B_i/A_i$ the natural map $C_{i-1}\to C_i$ is injective by rational independence of the new column from the old span. Its cokernel is exactly the stage defect $B_i/(B_{i-1}+\operatorname{im}_i)$. This proves additivity at every prime and the asserted lower bound.

**Attainment.** Remove a single $Q$ edge and identify the remaining path by its rational isomorphisms. All maps become identities except the removed one, which becomes $M$ up to conjugacy. In this common space take a lattice $T$ in a rational companion basis of $M$ (ordinary rational canonical form). Use $T$ at every low vertex and every high vertex except the endpoint of the removed edge, where we use $T+MT$.

These choices come from one ambient lattice. Take the sum of the low lattices and add a large integer multiple of an arbitrary full lattice, clearing denominators so all quotient images land in the prescribed high lattices. At each high vertex the incoming images already generate the target. Each low vertex has an identity edge to an ordinary high vertex, so its intersection with the ambient lattice cannot exceed $T$. This also explains why no hypothesis on the kernel of the simultaneous quotient map is needed.

On a companion block $M_i$ of size $s_i$, only its last column can add denominators. Its entries are the signed nonleading coefficients of its characteristic polynomial. Thus $[T_i+M_iT_i:T_i]$ is exactly the least positive denominator $D_i$ of $\det(aI+(-1)^{m-1}bM_i)$. Products of primitive integer polynomials are primitive, by reduction modulo each prime. Hence $\prod D_i=D$, giving $B_\Lambda=D$ as claimed.

**Entropy.** The low rows must assign $1-\alpha$ to their own added columns. Each high row must allocate $\alpha$ on its two edges, and each column must receive exactly $\alpha$ there. Going around the cycle forces the same proportions $\theta,1-\theta$ at every high row on $P,Q$. Including the initial identity columns, the objective is
$$
 2mH(\alpha)+\alpha\big(\theta\log|a|+(1-\theta)\log|b|+mH(\theta)\big).
$$
A matching with a zero weight gets zero share. Otherwise the optimum is at $\theta=|a|^{1/m}/(|a|^{1/m}+|b|^{1/m})$, giving (1).

**Consequences.** In CP106-B, $m=3$, $a=1$, $b=2$, and $D=1$ since the original Boolean presentation already has integral isomorphisms on the cycle. The certificate there therefore excludes **every full lattice** on that sample, including those with failures on pairs. In CP106-G §7 the same unweighted map has the stricter budget $6H(\alpha)+3\alpha\log 2$ if the three diagonal entries of the lower block are erased. These entries acted trivially after the low pivots. For a rational example with $D>1$, take three coordinate lines in $\mathbb Q^3$ and high kernels of $x_2+x_3,x_3+x_1,x_1+\tfrac23 x_2$. With $P$ using the first term in each equation, $M=2/3$, $F=3a+2b$. The standard lattice already has $B_\Lambda=3$ and gives index five for the unweighted cycle.

## 2. Simultaneous optima at finite depth

Place the two weights $a,b$ on the two edges meeting the exceptional high vertex in the construction. All other edges have weight one. Retain the nonsingularity hypothesis $F(a,b)\ne0$ of §1 and take $\gcd(a,b)=1$. Order the companion blocks by divisibility of their monic invariant factors and put
$$
 F_i(a,b)=D_i\det(aI+(-1)^{m-1}bM_i).
$$
They form a divisibility chain in $\mathbb Z[a,b]$ by homogenization and primitivity. At every prime $p$ and depth $q\ge1$ the minimum of the **sum of stage lengths modulo $p^q$**, before normalization by $d$, is
$$
                  \sum_i \min\{q,v_p(F_i(a,b))\}.                 \tag{2}
$$
Here the stage group is the actual saturation quotient at that stage, reduced modulo $p^q$. The lattice used in §1 attains (2) for the entire indicated family.

**Lower bound.** The sum of truncated lengths dominates the truncated length of the full cokernel by the exact sequences of §1 and right exactness of reduction. Consider the full integral matrix in the two indeterminates $a,b$, of size $N=md$. Over $\mathbb Q[a,b]$ the low pivots followed by elimination at the ordinary high vertices leave identities and $aI+(-1)^{m-1}bM$. All basis changes used here are invertible over this polynomial ring.

Pad the $F_i$ on the left with ones to length $N$. Every $l$-minor is divisible over $\mathbb Q[a,b]$ by the product of the first $l$ padded factors. To see it, invert $b$ and set $x=a/b$. The Smith factors of $xI+(-1)^{m-1}M$ over $\mathbb Q[x]$ are the characteristic polynomials of the signed companion blocks in this convention, since each block is cyclic and their polynomials form a divisibility chain. This is equivalently the module presentation with $x$ acting by $(-1)^m M$. No factor $F_i$ is divisible by $b$, so the divisibility holds before localization. Primitivity gives divisibility in $\mathbb Z[a,b]$ as well, by Gauss's lemma. It survives evaluation.

For an integral nonsingular square matrix with increasing local Smith exponents $e_j$, the valuation of the gcd of all $l$-minors equals $\sum_{j\le l}e_j$ by Smith reduction. Its length modulo $p^q$ is
$$
              \min_{0\le l\le N}\Big(\sum_{j\le l} e_j+(N-l)q\Big).
$$
Applying the divisibilities proves the lower bound in (2).

**Equality.** In the chosen lattice, deleting one low vertex and the exceptional high vertex from the cycle leaves a unique perfect matching on the remaining vertices, by alternation along the two paths. Thus the first $m-1$ added columns together are primitive after the low pivots, by a unit block minor on the ordinary high rows. Each earlier prefix is primitive too. The full cokernel splits into the cokernels of $aI+(-1)^{m-1}bM_i:T_i\to T_i+M_iT_i$. In a cyclic basis $e_1,\ldots,e_s$, adjoin $e_{s+1}=M_i e_s$ to generate the target. The relations $ae_j+(-1)^{m-1}be_{j+1}=0$ for $1\le j\le s$ leave at most one generator locally since one coefficient is a unit. Its order is the local part of $|F_i(a,b)|$ by the determinant. This proves (2). For $q=1$ one reads off the least possible reduction loss for these ordinary lattices. In abstract (A6) only an upper bound by the local length is given.

**Removing coprimality.** Keep the two weights at one high vertex. Write $a=gA,b=gB$ with $g>0$ the gcd, put $u=v_p(g)$, and let $r$ be the number of companion blocks. Then the minimum in (2) becomes
$$
          (k-r)\min(q,u)+\sum_i\min(q,u+v_p(F_i(A,B))).
$$
Indeed, in quotient bases, exactly the $k$ rows of that high vertex are scaled by $g$. Any $l$-minor uses at least $(l-N+k)_+$ such rows, in addition to the divisibility for the primitive pair. The resulting lower bounds are the partial sums for $N-k$ zeros, $k-r$ copies of $u$ and the $r$ shifted exponents in order. The same lattice attains them since only the residual $k$-dimensional map is scaled.

## 3. Averaging and a uniform diagnostic

For finite direct sums of such diagrams, with the same cycle and weights, the primitive polynomial of the sum is the product of the primitive polynomials. Thus even a lattice mixing the summands cannot erase any of their total optimum costs. For (2) use the rational invariant factors of the combined operator. The entropy in (1) uses the **averaged** $\alpha$, weighted by ambient dimension. The same total-cost statement for a probability mixture with finitely many diagram types and separate lattices follows by linearity of the stage lengths. Allow empty low spaces in a component by setting $F=1$ there.

Here is a test of the size of the whole family (1). Let $\mu_i$ be the complex eigenvalues of $M$ with multiplicities and set
$$
 \mathcal M=\log D+\sum_i\log^+|\mu_i|,\qquad
 L=\sup_{(a,b)}\big\{\log|F(a,b)|-mk\log(|a|^{1/m}+|b|^{1/m})\big\}
$$
over coprime integer pairs with $F(a,b)\ne0$. Then
$$
             \mathcal M-k(m\log2+1/(\pi m))\ \le\ L\ \le\ \mathcal M.   \tag{3}
$$
Thus the tests together are equivalent to $L\le2mdH(\alpha)$ on this diagram. For a finite probability mixture one can average the objectives **before** the supremum and divide each by its own $d$, obtaining the same bounds with normalized averages. Only common nonsingular tests enter.

The upper bound follows from $|a+b\mu|\le(|a|+|b|)\max(1,|\mu|)$. For the lower bound, homogeneity and density of rational directions allow the supremum to dominate the uniform circular mean at $(a,b)=(\cos t,\sin t)$. For any complex $z$,
$$
 \operatorname{mean}_t\log|\cos t+z\sin t|
   =\log\max(|1+iz|,|1-iz|)-\log2\ \ge\ \log^+|z|-\log2.
$$
Indeed expand in $e^{it},e^{-it}$ and factor out the larger coefficient. The remaining mean of $\log|1+re^{2it}|$ is zero for $0\le r<1$ by the log series and at $1$ by integrable convergence (for $r\ge1/2$ the modulus is bounded below by $\sqrt2|\cos t|$). Finally write $X=\log|\tan t|$. On the unit circle the penalty per dimension is
$$
 m\log 2+\tfrac12(\log|\cos t|+\log|\sin t|)+m\log\cosh(X/(2m)).
$$
The middle term has mean $-\log2$ by the same circle formula. The last has mean at most $1/(\pi m)$ by $\log\cosh x\le x^2/2$ and $\Pr(|X|>u)=(4/\pi)\arctan(e^{-u})\le(4/\pi)e^{-u}$, which gives $\mathbb E X^2\le8/\pi$. This proves (3). The optimizing pair may vary with the stage, so (3) alone cannot disprove an inequality quantified over each fixed test in a limit.

## 4. A centered Gaussian case with an exact reduction

In [CP105-R/D §§1, 6](four-letter-filtrations.md) take a single balanced four-letter block with signed inverse-profile levels $(s,-s)$ for $s>0$. Signed profiles are allowed for elementary steps in [CP099-D](parity-powers-and-entropy.md), as distinct from the separate nonnegative restriction for weighted heights. The scalar vector is zero because $2u_B=u_1$, and the amplitude is $\sigma=s\sqrt{2\log2}$. In each orientation take the descending cuts $\tau,-\tau$ with $\tau>0$. A word score at stage $n$ is
$$
                \sigma\sum_{l=1}^n w_l^{(n)} |Z_l|\epsilon_l
$$
with independent standard normals $Z_l$ and signs recording high or low letters. Almost surely there are no ties with either cut. Opposite signs interchange the two tails. In the common integral splitting for two distinct orientations the readings are negatives of one another, so each low space maps isomorphically to each other high quotient even integrally. Thus the hypotheses hold samplewise with $D=1$. The mean fraction $\bar\alpha=\Pr(Z\ge\tau/\sigma)$ is independent of the stage by randomizing the signs and using $\sum_l(w_l^{(n)})^2=1$.

For each fixed $n$ only finitely many downsets occur. For the CP106-B weights $(1,2)$ the determinant is odd and the terminal rank condition holds on every such component. The **optimal total cost** at that stage with the stated ordinary lattice choices is therefore
$$
  2^{-n}\mathbb E\log\left|\det\left(I+2(-1)^n(Z_{\mathcal B}^{-t}Z_{\mathcal B})^3\right)\right|
$$
by [CP106-B §2](six-row-boolean-certificate.md), where $Z_{\mathcal B}$ is the incidence matrix of the random low-letter downset. The available budget is $6H(\bar\alpha)+3\bar\alpha\log(1+2^{1/3})$. At finite depth (2) gives the best value with unrestricted replacement lattices on the given diagrams. Achieving it need not preserve other marks or imposed diagrams on additional cuts.

What remains open is a uniform estimate of the expectations and a justified passage through prime and depth sums in the harmonic limit. General unsigned balanced readings have a random common center, so opposite fixed cuts need not even have complementary ranks in each sample. Neither the finite obstruction nor this centered calculation proves failure of the general averaged comparison.

**Small gap from averaging the budget.** Write $A$ for the random low fraction. Then
$$
 0\le H(\bar\alpha)-\mathbb E H(A)
 \le \frac{\operatorname{Var} A}{\bar\alpha(1-\bar\alpha)}
 \le \sum_l (w_l^{(n)})^4\le 2/H_n^2 .
$$
The first upper bound is the expected binary relative entropy bounded by the chi-squared divergence using $\log x\le x-1$. Sample two independent sign words on the same amplitudes. Absorb the first signs into the absolute Gaussians. Conditional on the independent sign ratios $\eta_l$, the two standardized scores are a standard Gaussian pair with correlation $R=\sum_l(w_l^{(n)})^2\eta_l$. For the centered threshold indicator with orthonormal Hermite coefficients $c_j$, the covariance is $\sum_{j\ge1}c_j^2 R^j$. Indeed expanding $\exp(tx-t^2/2)$ with coefficients $h_j(x)/\sqrt{j!}$ gives $\mathbb E h_j(X)h_k(Y)=\mathbf1_{j=k}R^j$ by the Gaussian moment generating function. The polynomials are complete since an orthogonal function would give a finite signed Gaussian-weighted measure with identically zero entire Laplace transform and hence zero Fourier transform. Approximation in $L^2$ includes $R=\pm1$. Averaging kills odd terms and bounds each positive even moment by $\mathbb E R^2=\sum_l(w_l^{(n)})^4$. Parseval gives the claim, since the unconditional covariance is $\operatorname{Var} A$. Thus averaging before evaluating the entropy adds at most $12/H_n^2$ to this budget.

**CP-107 distinction.** [CP107-H](harmonic-equal-dimension-cost.md) proves a vanishing contribution for bounded dimension difference using an independent continuous center. In this signed test the center vanishes identically, so that argument does not apply. [CP-S17-G](ulam-generic-cuts.md) treats the corresponding equal fractions in a **different**, uniform rank realization.
