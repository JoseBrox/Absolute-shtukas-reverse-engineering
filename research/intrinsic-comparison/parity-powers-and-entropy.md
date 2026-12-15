# When does the determinant degree pay for the joint entropy comparison?

Main/D · D-017 · F0.7b · 15 December 2026. **Proofs for a restricted ordinary integral model, independent review pending.** [CP-099](../../checkpoints/CP-099-parity-powers-and-field-errors.md) · [arithmetic certificates](../../computations/CP-099/check.py).

The first assertion below applies to arbitrary finite lattices. The power bounds concern the specific noncommuting construction of [T08](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/13f0107c7867357e07616d4e23a65e3d368a3204/checkpoints/CP-T08-noncommuting-entropy-filtration-and-joint-defect.md). We use the determinant identity and scaling idea of [S16-L](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d0f4a72555563c800b69e19759c336e85bcc71d4/research/intrinsic-comparison/CP-S16-mixed-lattice-entropy.md), the [CP097 lattice conventions](finite-rank-defect-bridge.md) and the [CP098 metric correction](../../checkpoints/CP-098-post-release-audit-and-next-tests.md). The comparison targets are [project-zeros](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), M64137 `w492976/w082968/w988133`, M17294 `w445076`, M32461 `w626813`, [M35644 `v160903/v968609`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M35644.lean#L71-L72) and M33392 `v622112`. M64137 distinguishes supported profiles (`v818032`, including signed chains) from `v887503`, which imposes the bottom relation for nonpositive parameters. The latter is the restriction in M17294 for the weighted comparison. M35644 uses the former for elementary degrees. None of their existence theorems is a premise here.

| Comparison | Proven range in the number $b$ of independent two-bit blocks |
| --- | --- |
| Stability of the determinant-normalized tensor lattice | All powers |
| Weighted rank integral versus the local determinant functions, with one entropy matrix | Through 145, finite and limiting |
| Elementary degree bound and successive-column inequality, uniformly on every layer | Through 583 |
| Elementary degree bound and successive-column inequality, Gaussian limit | Through 916 for signed chains, through 1833 for nonnegative chains |
| Failure of the elementary determinant-degree bound, even after changes of metric with nonpositive degree on the generated domain | From 917 for signed chains, from 1834 for nonnegative chains, in the sense of Section 5 |

Only the last two rows give a sharp transition for the **elementary Gaussian degree bound**. In particular 146 is a limit of a sufficient estimate. No violation of the weighted source inequality is inferred there.

## 1. CP099-D1. A projected determinant removes the net-degree hypothesis

Let $L$ be a full integral lattice in a rational space $E$ of dimension $d>0$, with a Euclidean metric normalized by $\operatorname{vol}(L)=1$. For a rational subspace of a row product define

$$
 \Lambda(S)=S\cap L^r,\qquad r(S)=\dim(S)/d,\qquad
 D(S)=-d^{-1}\log\operatorname{vol}\Lambda(S).
$$

Use orthogonal row metrics. Set $h(x)=-x\log x$ with $h(0)=0$ and $H(x)=h(x)+h(1-x)$. For integral columns $v_i$ in $r$ rows take

$$
 S_0=\bigoplus_j U_j,\quad S_i=S_{i-1}+v_iE,\quad S_n=E^r,\qquad
 K_i=\{x:v_i x\in S_{i-1}\}.
$$

Write $u_j=r(U_j),\ c_j=1-u_j,\ m_i=1-r(K_i)$, and
$$
 X=d^{-1}\sum_{p,i}\log p\ \operatorname{length}_{\mathbf Z_p}
 \frac{\Lambda(S_i)_p}{\Lambda(S_{i-1})_p+v_iL_p}.
$$
All indices are finite, and the sum has finite support. Any row or column of residual mass zero is omitted from the corresponding residual formulas. Define $V_i=K_{i,\mathbf R}^{\perp}$, $W_j=U_{j,\mathbf R}^{\perp}$, and for $c_j>0$
$$
 \alpha_{ji}=\frac{\operatorname{tr}(P_{W_j}P_{V_i})}{dc_j}\in[0,1].
$$
Here $P$ denotes an orthogonal projector. Zero terms in all entropy formulas are omitted.

**Theorem.** There is a nonnegative matrix $w$ supported where $v_{ji}\ne0$ and $\alpha_{ji}>0$, with row sums $c_j$ and column sums $m_i$, such that
$$
 X\le -\sum_j D(U_j)+\sum_i D(K_i)
 +\sum_{ji}w_{ji}\log |v_{ji}|
 +\tfrac12\sum_{ji}w_{ji}\log(c_j\alpha_{ji}/w_{ji}).                 \tag{1}
$$
In particular assume only
$$
 D(U_j)\ge-H(u_j),\qquad D(K_i)\le0 .
$$
Adjoin the identity columns with weights $u_j$ on their own rows to get $\widehat w$ for $B=[I\mid v]$. Then
$$
 X+\tfrac12\sum_{ji}w_{ji}\log\frac{c_j}{w_{ji}\alpha_{ji}}
 \le C(B,\widehat w),\qquad
 C(B,z)=\sum_{ji}\big(z_{ji}\log|B_{ji}|+h(z_{ji})\big).              \tag{2}
$$
This is one real weight matrix for the actual all-prime sum. The second term on the left is nonnegative. The theorem needs neither a common splitting nor nonpositive **net** correction. For example, on $\mathbf Z^2$ take $U_1=\mathbf Q e_1$, $U_2=\mathbf Q(e_1+2e_2)$ and $v=(1,1)^t$. Then the net correction is $\log(5)/4>0$, both step bounds hold and the index is two. Indeed the kernel vanishes and the determinant of the two generating line vectors has absolute value two.

**Proof.** In each $L$ choose an integral complement of $\Lambda(K_i)$. Its image spans the new directions independently modulo $S_{i-1}$. The index of the selected lattice in $\Lambda(S_i)$ is the preceding selected index times the true stage index, since $v_i\Lambda(K_i)$ is already in $\Lambda(S_{i-1})$. Thus their product is a single determinant index. Projecting each complement onto $V_i$ alters its image only by earlier columns and its volume becomes $1/\operatorname{vol}\Lambda(K_i)$. Remove the initial orthonormal directions in the determinant by projecting the target in row $j$ onto $W_j$. This gives the square isomorphism
$$
 F:\bigoplus_i V_i\longrightarrow\bigoplus_j W_j,\qquad
 F_{ji}=v_{ji}P_{W_j}|_{V_i},\qquad
 X=d^{-1}\log|\det F|-\sum_jD(U_j)+\sum_iD(K_i).
$$
A nonzero permutation term in orthonormal block bases gives feasibility on this support by counting block assignments and dividing by $d$. Some allowed edges may still be forced to have mass zero. Delete zero rows and columns. For an empty residual map all sums vanish and the inequalities hold directly.

Multiply input block $i$ by $e^{x_i/2}$. The trace of the $j$-th diagonal block in the new output Gram matrix is $dc_j\sum_i |v_{ji}|^2\alpha_{ji}e^{x_i}$. Block Hadamard (successive Schur complements) and arithmetic-geometric mean give
$$
 2d^{-1}\log|\det F|\le \sum_j c_j\log\sum_i |v_{ji}|^2\alpha_{ji}e^{x_i}
                          -\sum_i m_ix_i .
$$
For any nonnegative edge matrix $A$ supporting these marginals the infimum of the analogous right side is
$$
 \max_w\sum w_{ji}\log(c_j A_{ji}/w_{ji}).                         \tag{3}
$$
Indeed, optimize the continuous concave objective first over row simplices at fixed column totals. The resulting function of the totals has closed convex hypograph by compactness. Strictly separate a point $\epsilon$ above its value at $m$. The vertical coefficient is positive because the same horizontal point occurs in the hypograph, which extends downwards. Normalize that coefficient to 1. The horizontal coefficients give a vector $x$ for which the maximum over row simplices of the objective plus $x\cdot(\operatorname{col}w-m)$ is at most the value at $m$ plus $\epsilon$. Row optimization gives the displayed log sums by the probability weights proportional to $A_{ji}e^{x_i}$. Inserting a feasible $w$ gives the reverse inequality. This proves (3) even with forced zeros. Apply it with $A_{ji}=|v_{ji}|^2\alpha_{ji}$. Finally
$$
 C(B,\widehat w)=\sum_j H(u_j)+\sum w_{ji}\log |v_{ji}|
                         +\sum w_{ji}\log(c_j/w_{ji}).
$$
This proves (1) and (2). In an approximation one may incur the extra sum of the positive violations of the two degree hypotheses. If these tend to zero in aggregate, the uncharged inequality passes to the limit by compactness, dropping the nonnegative remainder before taking limits.

## 2. CP099-D2. A weighted comparison using the lengths in an adapted basis

Now let $B$ be an integral $r$-by-$q$ matrix of full row rank. Give each column $i$ an ordered unimodular basis $c_{ia}$ of $L$, with descending real filtration weights $\lambda_{ia}$ including its common shift $\beta_i$. Resolve ties in a fixed order. Put $\ell_{ia}$ equal to the log length of its Gram–Schmidt remainder in that order. Their sum for each $i$ is zero. Let $D_I$ be a full nonzero determinant in the integral lattice $L^r$, selected from the vectors $B_i\otimes c_{ia}$, and put
$$
 J=d^{-1}\max_I\sum_I\lambda_{ia},\qquad
 \Delta_p=d^{-1}\max_I\left(\sum_I\lambda_{ia}-v_p(D_I)\right).
$$
These are T38's actual rank integral and shifted lattice determinant functionals. Greedy independence in descending order realizes the rank at every threshold, so subtracting $r$ below zero and integrating gives $J$. Scaling the generators in a ramified DVR by uniformizer powers $-\lfloor e\lambda_{ia}\rfloor$ computes $\Delta_p$ from the full minor ideal within $r/e$ in valuation units $v(p)=1$. A filtration-adapted integral basis change with integral inverse preserves these lattices. For fixed data only primes dividing one of the finitely many nonzero minors can contribute.

Choose a greedy basis $I$, respecting the individual tie orders. Let $m_i=|I_i|/d$ where $I_i$ is the selected part of group $i$. Then $m$ is a subgradient of $J$ in the shifts, since reevaluating this selection gives a global affine lower bound. For one matrix $w$ of row sums 1, column sums $m_i$ supported on $B$,
$$
 \sum_p\log p\,(J-\Delta_p)
 \le C_*(B,w)+d^{-1}\sum_i\sum_{a\in I_i}\ell_{ia},\quad
 C_*=\sum w_{ji}\log|B_{ji}|+\tfrac12\sum w_{ji}\log(m_i/w_{ji}).       \tag{4}
$$
**Key point.** Even an earlier *skipped* vector is in the span of earlier selected vectors. Hence replacing each selected vector by its within-group Gram–Schmidt remainder preserves the absolute determinant, by a triangular change in the global greedy order. This step is real only. The original integral determinant still bounds every $d(J-\Delta_p)$ by its valuation. Factor out the remainder lengths. Each residual group is orthonormal on the coefficient side. The output block trace after scaling is $d\sum_i|B_{ji}|^2 m_i e^{x_i}$. Use (3) with $c_j=1$ and $A_{ji}=|B_{ji}|^2m_i$, as in S16-L. This proves (4).

The gap in entropy in (4) has a useful lower bound.
$$
 C(B,w)-C_*(B,w)=\tfrac12\left(\sum_{ji}h(w_{ji})+\sum_i h(m_i)\right)
                   \ \ge\ \tfrac12\sum_i H(m_i).                     \tag{5}
$$
For a probability row $\sum h(w)\ge\sum h(1-w)$. Indeed $g(t)=h(t)-h(1-t)$ is nonnegative and concave on $[0,1/2]$, with $g(0)=0$. If an entry exceeds $1/2$, the other entries sum to its complement and their $g$ values sum to at least $g$ of that complement. Then use $g(1-t)=-g(t)$. Finally $h(1-t)$ is concave, zero at $t=0$ and therefore subadditive on sums at most one. Sum down each column. Thus **any** within-group selection whose log lengths sum to at most $dH(m_i)/2$ suffices for the uncharged weighted comparison. No assertion about minors of the full tensor basis is required.

## 3. CP099-D3. Stability and finite tensor powers

Use the primitive sum-zero lattice in $\mathbf Z^3$ of T37. With consecutive difference basis $e_1,e_2$, its Gram matrix and line lengths are
$$
 G=3^{-1/2}\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\qquad
 a=(4/3)^{1/4},\qquad \lambda=\log a .
$$
The three lines are spanned by $e_1,e_2,e_1+e_2$. Any pair is an integral basis. The symmetric group on three letters permutes the points isometrically and acts transitively on the three lines. Take $b$ independent copies, $d=2^b$, and the actual tensor metric. Its volume is one. Restoring the unnormalized point metric subtracts $b\,r(S)\log(3)/4$ from $D(S)$.

**Stability for all powers.** Every nonzero integral sublattice has volume at least one. To see this, work with primitive rational spans, writing $f(U)$ for log covolume. We have
$$
 f(U)+f(V)\ge f(U+V)+f(U\cap V).
$$
Extend a primitive basis of the intersection separately in the two lattices. The sum of the lattices has volume at most the product of their volumes divided by the intersection volume, by orthogonal projection. Saturating only decreases volume. The minimum of $f(U)/\dim U$ exists on nonzero rational spans because exterior lattice lengths are discrete below any given bound in each rank. Two minimizers have minimizing sum, using the inequality and the lower bound on the intersection. Their largest sum is invariant under every lattice isometry. The product group $(S_3)^b$ acts irreducibly over the reals. In one factor a commuting endomorphism is scalar since it preserves the three reflection eigendirections. On the tensor, expand an endomorphism in a basis on all the other factors and apply this argument one factor at a time. Thus the commutant is scalar, and an invariant orthogonal projector is zero or identity. The largest minimizing span is the whole space and its slope is zero. Orthogonal direct sums retain stability by projection to one summand and induction on the kernel. This applies to every row and sample sum. It uses no tensor semistability conjecture.

**Filtered model.** In each block choose two independent draws $X,Y$ from the same even dyadic quantile grid for a centered normal of variance $\log 2$. The grid entries are the conditional means on equiprobable intervals. A chain has two coefficients $s\ge t$ and one high line. Use the high line at weight $s\max(X,Y)+t\min(X,Y)$ and an integral complement from the other two lines at the reversed weight. A tie gives a single step. Add the weights across blocks in the tensor basis. The choice of low complement never affects a step subspace. Replacing it by a signed complement plus a multiple of the high basis vector changes a word only by sign and terms with at least its weight. Take the orthogonal sum over all samples, dividing ranks and degrees by the total ambient rank. These are precisely products of the allowed T37 chains. A common adapted basis for a **pair** of flags in each block tensored over all blocks proves integral exactness of their two-step joins. Independence across disjoint whole blocks follows by the actual tensor intersection. Within one block use the two singleton ranks with the metric caveat of CP098-M. Only permutations of the blocks and the within-block renamings are used. No arbitrary mixing of blocks or arbitrary partitions is claimed.

Order the basis words by decreasing weight, with ties respecting replacement of a low letter by a high letter first. Each initial segment is an upper set in the Boolean cube. The orthogonal remainders in one factor have lengths $a,1/a$. In the tensor the orthogonalized word is the tensor of the remainders. Indeed it differs from the original by preceding words only and all such orthogonalized words are mutually orthogonal. Thus the log length is
$$
 \lambda Z_b,\qquad Z_b=\epsilon_1+\cdots+\epsilon_b
$$
with $+1$ for high and $-1$ for low, and all words counted uniformly. This works also for degenerate filters and tied coefficients. The threefold tensor of the upper triangular binary basis change has a minor of magnitude two on singleton rows and complementary two-element columns.

Let $L_b(u)$ be the sum of the largest fraction $u$ of the values of $Z_b$, normalized by $2^b$, allowing a fractional last word. Equivalently it is the maximum of $\mathbf E[f Z_b]$ for $0\le f\le1$ of mean $u$. This piecewise linear concave function is symmetric about $1/2$ and increases weakly with $b$ by ignoring the last sign. Its lower-half knots, in decreasing order of the word score, are
$$
 u_j=2^{-b}\sum_{l=0}^j {b\choose l},\qquad
 L_b(u_j)=2^{-b}b{b-1\choose j},\qquad 0\le j\le\lfloor(b-1)/2\rfloor .
$$
The second identity telescopes. Include 0 and the reflected knots. Concavity of $H$ means a check at these knots suffices for $k\lambda L_b(u)\le H(u)$ throughout. The [exact interval certificate](../../computations/CP-099/output.json) proves
$$
 2\lambda L_{145}(u)\le H(u),\qquad \lambda L_{583}(u)\le H(u)
 \quad(0\le u\le1).
$$
It also proves failure of those sufficient tests at $(k,b,j)=(2,146,72),(1,584,290)$. At a knot in the second case, for example, the equal-gap threshold selecting at most $290$ low letters realizes that subset on a single layer. Single-layer failure need not survive averaging.

For $b\le145$ every greedy selection in (4) pays at most $H(m_i)/2$ per group, hence (5) gives the uncharged weighted comparison. For $b\le583$ the volume of every step is bounded by the initial-segment estimate, so $D(U)\ge-H(r(U))$ there. Stability gives the required kernel sign in (2). Both results extend to the direct sum of samples. For instance average the layer matrices for (4), use concavity of $C$, and average the subgradient inequalities. The local maxima for a block-diagonal sample system separate by layer, because a full basis uses precisely its full dimension in each layer. The same separation holds for the successive-column indices. For fixed $b$ and fixed diagram the relevant primes lie in a fixed finite set. Each layer has finitely many possible flags, rational operations and integer determinants. Every step pattern converges in probability under quantile coupling, since each comparison is affine on finitely many sorting regions and a nonconstant affine equality has Gaussian probability zero. Identically tied comparisons on a region use the same convention throughout. The quantile variables converge in $L^2$ by dyadic conditional expectations, so the maxima of finitely many affine forms in the sorted samples also converge in expectation. Compactness of the weight polytope and continuity of entropy yield one limiting weight matrix. The subgradient passes by the inequality at each fixed shift vector for the same convergent subsequence. For the limiting rank integral one may also integrate directly. At almost every threshold the ranks converge, and outside a growing bounded interval the absolute integral of the tails is at most the row count times the expected excess of the largest absolute weight over the cutoff, uniformly small by the $L^2$ bound. This identifies the limiting $J$ with M17294's rank integral. In particular the matrix and subgradient from (4) and (5) for $b\le145$ work for every finite prime sum, with zero slack, since $J-\Delta_p\ge0$. This verifies the inequality in M64137 `w988133.star` on the indicated domain. All these statements are for fixed diagrams, with no uniform bound over increasing dimensions or prime supports.

## 4. CP099-D4. The sharp Gaussian elementary bound

We can compute the elementary degree in the Gaussian limit without replacing each layer by its worst subset. Take a single product chain with coefficients $s_i\ge t_i$, and standardize by dividing each draw by $\sqrt{\log 2}$. Let $X_i,Y_i$ now be independent **standard** normals. Set
$$
 V^2=\sum_i(s_i^2+t_i^2),\qquad
 Z=V^{-1}\sum_i(s_iX_i+t_iY_i),\quad
 R_i=(X_i-Y_i)/\sqrt2,\quad
 \rho_i=(s_i-t_i)/(\sqrt2 V).
$$
For $V=0$ the only steps are full or zero. Otherwise the threshold in these standardized units is $z$ (divide the original threshold by $V\sqrt{\log 2}$). The rank is $Q(z)=1-\Phi(z)$, where $\Phi,\phi$ are the standard normal distribution and density. Sorting two independent draws and then selecting one of the two basis positions uniformly is equivalent to taking the unsorted pair. The sign of $R_i$ indicates the high position, except on a null set. The determinant calculation of Section 3 therefore gives
$$
 -D(U_z)=\lambda\sum_i \mathbf E[\operatorname{sgn}(R_i)1_{Z\ge z}].
                                                                    \tag{6}
$$
This remains true if some $s_i=t_i$, since both positions contribute together and their signed contributions cancel.

**The worst threshold is zero.** By symmetry it suffices to take $z\ge0$. For each $0\le\rho<1$ the corresponding summand is
$$
 \int_z^\infty \phi(x)g_\rho(x)\,dx,\qquad
 g_\rho(x)=2\Phi(\rho x/\sqrt{1-\rho^2})-1 .
$$
Conditioning on $Z$ gives this formula. At $\rho=1$ use $g_1(x)=1$ for $x>0$. Also
$$
 H(Q(z))=\int_z^\infty\phi(x)\,l(x)\,dx,\qquad l(x)=\log(\Phi(x)/Q(x)).
$$
The $g_\rho$ are nonnegative and concave on the positive half-line, with $g_\rho(x)/x$ decreasing weakly. We show $l$ is convex there. The sign of $l''$ is the sign of
$$
 f=(2\Phi-1)\phi-x\Phi Q,\quad f'=2\phi^2-\Phi Q,\quad
 f''=\phi(2\Phi-1-4x\phi).
$$
The last parenthesis vanishes at zero, has derivative $(4x^2-2)\phi$ and tends to 1. Thus $f'$ first decreases and then increases to 0, starting positive at $1/\pi-1/4$. It changes sign once. Since $f(0)=f(\infty)=0$ (use $xQ(x)\le\phi(x)$), $f\ge0$. Hence $l(x)/x$ increases from its right limit. The quotient $\sum g_{\rho_i}/l$ decreases weakly on $x>0$. Its tail average with positive weight $\phi l$ is largest at zero, proving the assertion for the ratio in (6) to binary entropy.

At zero the summand equals $\arcsin(\rho_i)/\pi$. Indeed the two half-space signs of a rotationally symmetric standard normal in the plane disagree with probability $\arccos(\rho_i)/\pi$, and the positive half of $Z$ contributes half of the signed correlation. We have $\sum\rho_i^2\le1$ for signed profiles and $\sum\rho_i^2\le1/2$ when $t_i\ge0$. For $F(x)=\arcsin\sqrt x$ and $0<x\le y<1$ with $x+y\le1$, we have $F'(x)\ge F'(y)$ since $x(1-x)\le y(1-y)$. Averaging any two entries of a nonnegative vector of sum at most one thus increases the sum of $F$ weakly. Continuity handles endpoints and convergence to the equal vector. Consequently the exact maximum is
$$
 \boxed{\quad\sup_{\text{profiles},z}\frac{-D(U_z)}{H(r(U_z))}
       =\frac{\lambda b}{\pi\log2}\arcsin(1/\sqrt{e b}),\quad
 e=1\ \text{signed},\quad e=2\ \text{nonnegative}.\quad}               \tag{7}
$$
Omit zero denominators. Equality holds for every block $(s_i,t_i)=(1,-1)$ or $(1,0)$ respectively at $z=0$. The supremum is nondecreasing by adding a zero profile. The certified comparisons at $916,917$ and $1833,1834$ give exactly the ranges in the table. The stability proved above and (2) give the uncharged successive-column inequality throughout the positive ranges in the limit. To be precise, if the limiting last stage is full then it is full almost surely layerwise by the rank bound. On a finite grid one can append the identity to fill any exceptional layers, with extra limiting column masses zero and nonnegative extra defects. Pass to the limit and drop the extra columns. This avoids assuming that an almost-sure terminal equality held on every finite grid.

## 5. CP099-D5. No determinant metric repairs the failing orbit on the generated domain

Keep the actual integral lattices, layer decomposition and steps. For the zero threshold and the equal profiles attaining (7), take the finite orbit of all $3^b$ choices of high lines. No sequence of Euclidean metrics, even ones coupling the layers, can give both nonpositive limiting determinant degree on the generated domain and the elementary lower degree bound on that orbit beyond the respective cutoffs. The obstruction uses **only finitely many generated subobjects at fixed $b$**. We use the determinant-one normalization (equivalently, determinant degree relative to the ambient covolume). We also allow errors tending to zero.

**Generating the necessary subobjects.** In each layer the upper set $\mathcal A$ of selected high-position subsets is independent of the choices of high lines. It may vary from layer to layer. Use just the two high lines $e_1,e_2$ in each block for the following auxiliary construction. Index these choices by $y\in\{0,1\}^b$ and let $U_y$ be the resulting step on the entire sample sum. In the fixed product basis, a basis word $x$ belongs to this layer of $U_y$ exactly when $\{i:x_i=y_i\}\in\mathcal A$. This holds even with tied weights, choosing the other basis line as the low one.

For $S\subseteq [b]$ form the fixed expression
$$
 M_S=\bigvee_{y_S}\ \bigwedge_{y_{S^c}} U_y.
$$
For each $x$ the least possible match set with $y_S$ fixed is $\{i\in S:x_i=y_i\}$, attained by taking the opposite letters outside $S$. The greatest of these least sets as $y_S$ varies is $S$. Since the spaces in this calculation are coordinate in the same basis and $\mathcal A$ is upper, $M_S$ is the **full layer** if $S\in\mathcal A$ and zero otherwise. For $1\le k\le d=2^b$ let $P_k$ be the join, over all collections of $k$ distinct subsets $S$, of the meet of their $M_S$. This is precisely the sum of the full layers where the step has dimension at least $k$. The expression does not depend on the grid size or its samples. Joins and meets are available even using only direct sums, injective integral row maps and cuts. Send $(x,y)$ to $(x-y,y)$ on $U\oplus V$. The first projection gives $U+V$ and the vertical kernel gives $U\cap V$. These are the operations of the generated domain in the M33392 comparison, see also M64225 `w012476`. No orthogonal complement or arbitrary layer projector was assumed as an input.

**Orbit inequality.** In a single layer let $G_0$ denote the normalized product metric and write a new metric as $G_0(R\,\cdot,\cdot)$ with $R$ positive self-adjoint. For any step $U$ its change in log volume is at least
$$
 \tfrac12\operatorname{tr}(P_U\log R).
$$
In an eigenbasis of $R$, Cauchy–Binet expresses the squared volume ratio as a convex combination of the products of the selected eigenvalues. The weights are the squared minors of an orthonormal frame of $U$. The inclusion probability of an eigenvector index is the corresponding diagonal of $P_U$, by differentiating the determinant in that coordinate at the identity. Apply concavity of log. The orbit average of $P_U$ is $uI$, where $u=\dim U/d$, by the scalar commutant in Section 3. Hence the mean change is at least $u$ times the change of log volume of the whole layer. The original volumes do not depend on the high-line choices.

For the total metric order the sample layers by decreasing fractions $u_j$. Orthogonalize whole layers in this order using the new metric, giving a quotient metric on each. For any orbit member the total volume of its step is at least the product of its layer volumes in these quotient metrics. Indeed projecting away *all* earlier layers can only shrink volumes compared with projecting away the earlier step directions alone. Write $a_j$ for log volume of the prefix of $j$ full layers in the new metric. Then $a_0=a_{\rm last}=0$. Applying the layer argument and summing, the mean change in log volume is at least
$$
 \sum_j u_j(a_j-a_{j-1})
 =\sum_{j<{\rm last}}(u_j-u_{j+1})a_j
 =\frac1d\sum_{k=1}^d \log\operatorname{vol}_{\rm new}\Lambda(P_k).
$$
For the last equality count the $k$ for which the prefix ends at each jump. The lattice of a full-layer prefix is its actual direct sum even for a metric coupling those layers. Write $D_0$ for the original degree, $D'$ for the new one, both divided by total rank. Thus at every finite grid
$$
 \underset{y\in\{1,2,3\}^b}{\operatorname{mean}}(-D'(U_y))
 \ \ge\ -D_0(U_1)-\frac1d\sum_{k=1}^d D'(P_k),                       \tag{8}
$$
where $U_1$ denotes any fixed high-line choice. A limiting upper bound zero for the degree of each $P_k$ is enough. The limiting right side is then bounded below in liminf by the value in (6). The elementary upper bound on the left would be $\log 2$ because all the ranks converge to $1/2$. This contradicts (7) for the asserted ranges. In particular if all prefix degrees are at most $\eta$ and the elementary lower bound on each orbit member is relaxed by $\eta$, the original excess over binary entropy is at most $2\eta$. The estimate is quantitative and independent of the sample size.

This rules out a determinant realization on the repeated T08 integral lattice even on this generated domain. A common scalar rescaling is already removed by normalization. If using absolute log volumes, the full step has rank one and its limiting degree must be zero by the two degree bounds, so this normalization changes limiting degrees here by zero. M33392 does not require the degree to be a determinant. No impossibility for the abstract degree, other coefficient lattices, or the full released construction follows.

## 6. Certificates and limits

Run `python computations/CP-099/check.py` from the repository root with Python 3.12 and assertions enabled. [Source](../../computations/CP-099/check.py) and [output](../../computations/CP-099/output.json). For $u\le2^{-64}$ use $H(u)\ge64u\log2$ and $L_b(u)\le bu$. For other knots use integer interval bounds at scale $2^{160}$, reducing logs to $[1,2]$ and summing $2\operatorname{atanh}((x-1)/(x+1))$ with a geometric remainder. The Gaussian endpoint tests square positive quantities, use the arcsine series with a geometric upper tail and the alternating arctangent series for $\pi=16\arctan(1/5)-4\arctan(1/239)$ (the tangent addition law). There are no floating-point sign decisions. Additional exact tests compute small Gram determinants by fraction-free elimination, the layer-selection formula on every upper set through four blocks, row and column entropy inequalities by integer powers and CP098-W complement determinants. These finite diagnostics are separate from the symbolic proof.

The missing operations include renamings that mix different parity blocks, unrestricted partitions, compatible bounded Witt rank rules and a higher marked comparison. The present results use ordinary free coefficients, actual projected volumes and finite-prime lengths. They do not assert a global adelic realization of all the named systems.
