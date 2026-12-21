# CP109-F. The same integral object at finite distance and on its maximal face

Main/D · F0.7a / F0.7b · [Chapter 66](../../manuscript/66-adelic-bodies.md) · [General theorem and notation](adelic-bodies.md)

**Scope.** The calculations in §§1–5 use elementary linear algebra over valued fields, integer lattices, the entropy calculation of [CP099-D](parity-powers-and-entropy.md) and the [integral Witt calculation CP108-W](witt-placed-loss.md). They use neither general adelic existence theorem. Section 6 distinguishes the operations proved here from broader transfers. We use natural logs.

## 1. Local objects with all real shifts

For a finite free label $L$ of rank $b$, a rational filtration $F$ has an integral adapted basis $f_i$ of descending scores $a_i$. Take the primitive intersection of each step with $L$ and extend bases successively, possible since each quotient is free. At $p$ take the fraction field of the finite-support group algebra $\mathbb Q[\mathbb R]$ and use
$$
 \nu_p\left(\sum c_t T^t\right)=\min_t(\operatorname{ord}_p c_t+t).
$$
The least minimizing exponent gives multiplicativity, including equal-valued terms. Denote the valuation ring by $O$. Here $T$ and $p$ generate the same ideal. Use also $\nu_0$ with trivial coefficient valuation. In either case define
$$
 \Lambda(F)=\sum_i O T^{-a_i} f_i
   =\sum_{t\ \mathrm{a\ jump}}T^{-t}O\,(L\cap F^{\ge t}).
 \tag{1}
$$
This is basis independent. A shift translates exponents, the sum of two such lattices is their actual least upper bound for inclusion, and the convolution of independent filtrations gives the tensor product of their lattices by using product bases. No discreteness is needed. Eliminate a matrix by pivoting at an entry of least valuation, clearing its row and column by integral invertibles, and iterating. Each new pivot has at least the previous valuation. Thus the least valuation of $k$-minors equals the sum of the first $k$ pivot valuations, by Cauchy–Binet in both directions. We use sums of valuations, which need not be module lengths in a nondiscrete ring.

**Relative contraction.** Write $d_1\ge\cdots\ge d_b$ for the negatives of the pivot valuations of the $F$ basis of (1) expressed in the $G$ basis of (1). If their unscaled change matrix is $M$ and the $G$ scores are $b_j$, then
$$
 \sum_{i\le k}d_i=\max_{|I|=|J|=k}
 \left(\sum_{i\in I}a_i-\sum_{j\in J}b_j-\operatorname{ord}_p\det M_{J,I}\right).
 \tag{2}
$$
Zero minors are excluded. Dropping the valuations increases every prefix and preserves the total since $\det M=\pm1$. With trivial valuation any rational adapted basis works. Two rational flags split simultaneously by complementing successive rectangles of intersections, so the resulting list is the sorted list of paired differences. In particular (2) proves majorization by the geometric differences. For any convex piecewise linear function sum the inequalities for positive parts, using
$\sum(d_i-t)_+=\max_{0\le k\le b}(\sum_{i\le k}d_i-kt)$.
Interpolation on the finite set of values gives the same conclusion for every real convex function. This includes the normalized squared distance and both one-sided absolute losses. The normalized Euclidean norm of the relative list is a metric on lattices. Cauchy–Binet gives the same prefix inequalities against the sum of two sorted lists for composition, with equality of totals. Apply the square bound and Minkowski. Inversion reverses and negates, and zero list means an integral invertible change. This proves a 1-Lipschitz map from split rational flags. At dilation $s\to\infty$ the $k$th prefix is eventually $s$ times its geometric counterpart minus the *least* order among geometrically maximizing minors. There are finitely many competitors.

**Continuity for a joined image.** Let a full row map act on a direct sum of input lattices. Compare negative determinant valuations of the two image lattices, using one fixed output basis. In a relative diagonalization the lists of candidate full minors differ by subset sums of the relative $d_i$ over all inputs. The change in either direction is bounded by the appropriate sum of positive or negative parts. After division by $b$ the absolute difference is at most the sum, over input groups of rank $b$, of their normalized geometric mean absolute differences. Thus this determinant extends continuously even when the flags move. For a common measured family of finite labels, integrate the estimate and use Cauchy–Schwarz. This proves extension along Cauchy sequences in that model. It does not construct an inductive system of fields or transports.

## 2. A placed value including every prefix

Take a nonzero integral matrix $M$ of rank $N$ between free labels. Give each column $i$ its own variable $X_i$ and reward $a_i$. Write $\nu_p(I)$ for the minimum ordinary $p$-order of nonzero row minors on an independent set of columns $I$ of size $k$, and $\nu_0(I)=0$. Set $G_0=0$ (prefix zero), and at prime $p$ put
$$
 \begin{aligned}
 G_k&=\max_{|I|=k}\left(\sum_{i\in I}a_i-\lambda\log p\,\nu_p(I)\right),\\
 d_k&=G_k-G_{k-1},\\
 P_{p,\lambda}(x,a)&=w\log\sum_{k=1}^N e^{d_k/w},\qquad w=|x_1-x_2|.
 \end{aligned}
 \tag{3}
$$
At $w=0$ use the maximum. Use zero penalty for $H$. This is precisely elimination on $M\operatorname{diag}(X_i)$ over the weighted Gauss field. The same pivots in valuation units are obtained at $\lambda=1/\log p$ by substituting $T^{-a_i}$ in (1), because each minor has a single column monomial. Arbitrary polynomial substitutions could have cancellations.

This formula is forced by the two-site rules. Pivot reduction is integral in both directions, a diagonal is a synchronized sum of scalars with padding, and coincident sites read the largest coordinate value. Conversely the formula works on all two-site matrices. In a restriction the prefix sums can only decrease by Cauchy–Binet, inserting $-\infty$ for missing pivots. Pair with a descending probability vector by summation by parts and maximize after adding $w$ times entropy. This proves monotonicity. Products on the same pair add values since diagonal entries multiply in all pairs. Direct sums concatenate the lists. No existence theorem is involved.

For a coefficient array supplied as a separately additive Witt curve law in $s$ inputs, apply the separate indecomposable quotients at weight $d>0$ and divide the common factor $d^{s-1}$ **integrally**, as proved in [CP108-W §1](witt-placed-loss.md). Now group the slots on two sites and apply the column marks. On actual maps $Q_d(\Gamma(M))=M$. The divided $A_m$ identifies these presentations at $d$ and $md$, and $V_m^*$ identifies them back. The undivided map multiplies by $m$ on one indecomposable, translating the local value by $-\lambda\log p\,\operatorname{ord}_p m$ for that scalar factor. These statements explain exactly which normalization survives reduction. They give no preferred real placement or integral basis for an abstract limit field.

## 3. The whole body and an independent saving

Let $\pi_1\ge\cdots\ge\pi_N\ge0$ sum to one, put $\pi_{N+1}=0$, and let $\theta_k=\pi_k-\pi_{k+1}$. Thus $\sum k\theta_k=1$. For each $k$ choose any probability law on independent $k$-sets $I_k$. The body of (3) consists of all
$$
 g=(u,-u,m),\qquad |u|\le\operatorname{Ent}(\pi),\qquad
 m=\sum_k\theta_k\,\mathbb E\,1_{I_k}.
$$
The cost $c_p(g)$ is the minimum over such representations of
$$
 \log p\sum_k\theta_k\,\mathbb E\,\nu_p(I_k).
 \tag{4}
$$
Indeed use variables $\theta_k\Pr(I_k=I)$. The constraints are compact convex by concavity of entropy and the objective linear. Evaluate the support with cost subtracted, use (3) and $\sum\theta_k G_k=\sum\pi_k d_k$, then the Gibbs formula. The maximizing distribution is descending since the pivots are sorted. Separation of the closed epigraph gives (4). In particular $m$ is a probability vector. These laws represent a convex optimization, with no assertion of a joint random splitting of the underlying subspaces.

**Theorem CP109-F1.** For *any one* representation of $g$, let $V_I$ be the Euclidean volume of the columns in $I$, and $V_I^{\rm sat}$ the covolume of the primitive lattice of their rational span. For all real $\rho_i$,
$$
 \begin{aligned}
 \sum_p c_p(g)
 &\le\sum_k\theta_k\,\mathbb E\log(V_{I_k}/V_{I_k}^{\rm sat})
 \le\sum_i m_i\log\|M_i\|_2\\
 &\le \log\|M\operatorname{diag}(e^\rho)\|_{\rm F}
            -m\cdot\rho-\tfrac12\operatorname{Ent}(m).
 \end{aligned}                                                    \tag{5}
$$
Ignore zero columns. The ratio in the first line is the index, equal to the gcd of the minors by integer Smith reduction. Sum (4) using the fixed lift. The primitive wedge has norm at least one, and Hadamard bounds the selected volume. Apply the weighted arithmetic-geometric mean inequality to the squared rescaled column norms divided by $m_i$ on its support. This proves (5). The optimal last bound equals the preceding one by scaling those squared norms proportionally to $m_i$ and sending unused columns to zero.

With no rewards, project to $u$ and minimize over $m$. In particular at the maximal positional slope the saving is at least $\frac12\log N$, since every $m_i\le1/N$ there. For $M=I_N$ this accounts for the entire Archimedean norm cost. The primewise minimum can improve strictly on **every common integral basis**. For the row $(2,3)$ with column rewards forgotten, the price at every prime is zero, while every single basis has positive total cost. The same effect persists for primitive columns at unbounded cost. Take the three columns $(1,0)^t,(1,n)^t,(1,2n+1)^t$ with $n\ge2$ and tie the rewards. The three full minors have magnitudes $n,2n+1,n+1$, so every common basis costs at least $\log n$. The full image is saturated and the maximal positional cost is zero for every $n$. This example varies the matrix and proves no boundedness on the old harmonic lattice.

## 4. The maximal positional face is the weighted column problem

Let $B$ be an integral $r$-by-$q$ matrix of full row rank, $r,b>0$, and take
$M_{ia}=B_i\otimes c_{ia}$ for unimodular adapted bases in a free label of rank $b$. Thus $N=rb$. Give these columns scores $a_{ia}$ including group shifts $\beta_i$. In any fixed unit direction take the face $|u|=\log N$ with that direction (the origin when $N=1$). The entropy bound forces uniform $\pi$, so only the full bases occur. Write $s=r m$ in individual column coordinates. Consequently
$$
 L_p(s):=\frac r{\log p}c_p(g)
  =\min_{\mathbb E\,1_I/b=s}\frac1b\,\mathbb E\,\operatorname{ord}_p|\det M_I|.
 \tag{6}
$$
Here and below the laws are on nonzero full bases. Group coordinates by taking the sum $m'_i=\sum_a s_{ia}$ if only group rewards vary, minimizing over fibers for costs. A fixed nonzero offset inside a group must still be paid for in the objective.

At each fixed score array,
$$
 \begin{aligned}
 J(a)&=\lim_{w\to\infty}r(H-w\log N)=\max_s s\cdot a,\\
 \Delta_p(a)&=\lim_{w\to\infty}r(P_{p,1/\log p}-w\log N)
             =\max_s(s\cdot a-L_p(s)).
 \end{aligned}                                                     \tag{7}
$$
Indeed expand the finite exponential sum at $1/w=0$. The error before multiplying by $r$ lies between zero and $(\max d_i-\min d_i)^2/(8w)$ by bounding the second derivative of log-sum-exp by the range squared divided by four (the variance about the mean is at most the second moment about the midpoint). This quantifies separately both limits. Greedy selection gives the rank of every threshold span, so $J$ is the integral of the normalized rank with $r$ subtracted below zero. By (1), $\Delta_p$ is exactly the normalized negative determinant valuation of the sum of the scaled column images. Both are basis independent for actual scored flags. This recovers the finite targets in [Alpöge, Anonymous and Claude, M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean#L138-L201) and the tests in [Support H](ulam-heights.md) on the indicated models.

**Theorem CP109-F2.** Suppose each adapted basis separately has all minors in $\{0,1,-1\}$ in a common lattice frame. For every $s$ in (6) and *every* fixed representing law there is a single nonnegative matrix $w_{ji}$ supported on $B$ with row sums one, column sums $m'_i$, such that
$$
 \sum_p\log p\, L_p(s)+
 \frac12\mathbb E\sum_i\left[H_2(k_i/b)-b^{-1}\log\binom b{k_i}\right]
 \le C(B,w)=\sum_{ji} w_{ji}\log(|B_{ji}|/w_{ji}).
 \tag{8}
$$
Here $k_i=|I_i|$ in a sampled basis, $H_2$ is binary entropy, zero terms omitted. The bracket is positive for $0<k_i<b$, by the probability of exactly $k_i$ successes in $b$ trials of bias $k_i/b$. In particular one may replace $L_p(s)$ on the left by
$\sup_{a^{(p)}}(s\cdot a^{(p)}-\Delta_p(a^{(p)}))$,
which equals it by finite convex duality. Thus different local flags **scored on these bases** and ties are handled simultaneously when priced against a common allocation. The inequality for the usual gaps follows whenever $s$ supports $J$ there. Every subgradient in the group shifts at a given score lifts to such an $s$, since the subgradients of a finite maximum of affine functions are the convex hull of active slopes (separate any point outside that hull and take a small directional step).

**Proof.** Fix first an arbitrary full basis. In each group orthogonalize just the selected coefficient vectors. Their log volume is at most $\frac12\log\binom b{k_i}$ by Cauchy–Binet. After factoring out these volumes the remaining selected vectors have orthonormal coefficient frames per group. Put $t_i=k_i/b$. The block determinant estimate of [CP099-D2, (4)–(5)](parity-powers-and-entropy.md) gives, for some feasible transport $w^I$ of column masses $t_i$,
$$
 b^{-1}\log|\det M_I|
 \le\sum_{ji}w^I_{ji}\log|B_{ji}|
 +\tfrac12\sum_{ji} w^I_{ji}\log(t_i/w^I_{ji})
 +\tfrac1{2b}\sum_i\log\binom b{k_i}.
$$
For the estimate, scale orthonormal groups by $e^{x_i/2}$ and apply block Hadamard and the arithmetic-geometric mean to each diagonal Gram block of trace $b\sum_i |B_{ji}|^2t_i e^{x_i}$. Minimize over $x$ by CP099-D1 (3). Feasibility follows from a nonzero permutation term. The first two terms fall short of $C(B,w^I)$ by at least $\frac12\sum H_2(t_i)$ by CP099-D2 (5). No greedy ordering is used here. Take expectations, use the fixed law in (6) at every prime and concavity at $w=\mathbb E w^I$. This proves (8). For example $B=(1,1)$, $b=2$, one selected column per group gives a saving at least $(\log2)/2$. The remaining bound need not be sharp.

For partial prefixes in (4), append separate identity groups for the output rows. Complete each independent selection by standard coordinate columns on the complement of any witnessing row minor. Its determinant is that minor up to sign. This gives an upper bound by the same estimate per completion, averaged with weights $b\theta_k$ in (4) for the costs in (4). Different completions need not have the same residual row masses.

## 5. The successive losses are a further exposed face

Use the data of [CP099-D1](parity-powers-and-entropy.md). Give first priority to primitive initial row bases for $U_j$, then to full column groups $v_i L$ in their prescribed order, finally to complements in the initial rows. Assume the stages fill the target, as in that test. Use strictly decreasing scores between priority groups, constant within each. The maximizing bases take all initial columns, then exactly the rank increments and no final complements, by greedy independence. Project to priority-group scores. This exposes one count vector. Its cost in (6) is
$$
 \frac1b\sum_i\operatorname{length}_{\mathbb Z_p}
 \frac{\Lambda(S_i)_p}{\Lambda(S_{i-1})_p+v_iL_p},
 \qquad S_i=S_{i-1}+v_i\mathbb Q^b,\quad
 S_0=\bigoplus_j U_j,\quad \Lambda(S)=S\cap L^r .
 \tag{9}
$$
Indeed an adapted basis of the successive saturated targets makes the determinant block triangular. The stage choices are independent, since full rank on each successive quotient is necessary and sufficient. The least order of a stage minor is precisely the displayed length by Smith reduction. For zero increments use determinant one. This proves (9) including primewise changes of basis. Equivalently dilate all priority scores after taking (7). For each prime the gap eventually equals (9), simultaneously after a finite cutoff since the set of possible nonzero minors is finite. Thus [CP108-D](anchored-flags.md)'s degree estimate on these same labels and (8) concern related faces of one local object.

## 6. Closure and boundaries

* For products, shared linear parameters and synchronized sums of two-site leaves the body formulas of [CP109-P §3](adelic-bodies.md) give an independent recursive comparison at any positions. For each chosen lift at a product add the savings of (5). At a direct sum average the child savings with the chosen branch probabilities and **add half their entropy**. This follows by the same weighted arithmetic-geometric mean on the squared child norms, which add in disjoint blocks. Products multiply the norms. Column monomials have phase-independent norm on each fixed complex torus, retained by these operations. Linear reward substitutions here use the corresponding log radii, with monomial substitutions for actual polynomial arrays. At projections use any lift and pay its full reward pairing. This proves the bound for built expressions, even with crossing segments. For example two independent rank-two identity wires across opposite diagonals of a square have $H=P=(w_1+w_2)\log2$ at zero rewards and save the entire $\log2$ cost at the simultaneous maximal slopes in the two free segments. No tree decomposition of the metric is used.
* On this class the numerical prescriptions agree with any A1 functionals having the designated Gauss valuations, by induction. Equality across arbitrary alternative presentations, and order for arbitrary planar maps *between* expressions, may therefore use external existence. The native proof gives two-site order and order propagated by the operations. Closing the class under every planar map while preserving products is open here.
* On [CP108-D](anchored-flags.md)'s compatible label laws, use one actual finite template and all its deletions. The determinant readings (7) and (9) average with dimension weights. For (8) choose conditional lifts and average transports by concavity. Finite laws suffice, or condition on finitely many basis types and selected subsets. Bounded integral frames and fixed $B$ give a finite common prime list. For varying scores on those labels the estimate in §1 applies. For example on a countable nested family with one two-sided refined arm and the other middle marks, each refinement splits into outer planes. Endpoint scores on the refined arm have finite second moments when the rank distribution is Gaussian. Truncate and quantize them in that law. The local determinants converge in mean, the global gaps converge by the finite prime list, and a convergent subsequence of transports still supports the limiting shift function by the defining inequalities. The same reasoning applies to common independent scalar contexts of mean zero. In product bases the context makes shifted copies of each scored output and its mean shift vanishes. We make no assertion that arbitrary changes of integral frame preserve the **individual column** body, or that soft values of a direct sum equal arithmetic averages.
* The bracket in (8) does not solve the elementary degree obstruction of CP099-D on the old large lattice. The comparisons require the stated integral labels and the available restrictions. In particular neither an abstract arithmetic degree nor the full product-alphabet permutation action is supplied by the polar transform.
