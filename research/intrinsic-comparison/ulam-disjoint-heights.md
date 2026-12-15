# CP-S17-I. Disjoint paths act by Gaussian translation on constructible ranks

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-disjoint-heights.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

15 December 2026 · Support · F0.7a / F0.7b · Proposed proof for Main to audit

The question is from [Ulam, *Shtukas over Spec Z*, §18(1), p. 54](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). We use its Definitions 2.1, 2.6, 3.2 and 4.1 as hypotheses, with the path operations on pp. 9–10. In particular the linear structure has mass one over a field $K$, the rank is faithful and continuous on monotone sequences, and replication (O7) holds for **all** scalar matrices. The argument uses (O1)–(O5) and (O7). It uses neither the lift (O6) nor arithmetic axioms (A2)–(A6). Existence of such a field object is a separate problem. Ulam p. 12 credits disjoint orthogonality to the formal source (w914592). We give a proof of that input as part of the argument. There is no priority claim relative to the released development.

## Statement

Let $I,J$ be disjoint finite supports. Take arbitrary $I$-paths $x_i$ and $J$-paths $y_i$, $1\le i\le m$, such that **all partitions at all times** in the $J$-chains of the $y_i$ form one chain under refinement. Include zero paths freely. Write $F(x)^a$ for a decreasing left-continuous filtration step, and let $T$ be any finite expression in $m$ such steps using sums, intersections, products, scalar matrix images and preimages, zero and full spaces. The output is a distinguished subspace of $W^\rho$ for some finite $\rho$.

Let $G$ be a centered Gaussian vector, possibly singular, with covariance

$$
\Sigma_{ij}=\int_0^{\log|\Omega_J|}y_{i,J}^*(u)y_{j,J}^*(u)\,du.
$$

Here $y^*$ is the entropy quantile on the **specified** joint support. For every $a\in\mathbb R^m$ we have

$$
\boxed{\displaystyle
\dim T\big((F(x_i+y_i)^{a_i})_i\big)
=\mathbb E\dim T\big((F(x_i)^{a_i-G_i})_i\big).}
\tag{1}
$$

The result iterates over finitely many mutually disjoint supports $J_k$ disjoint from $I$, each with its own chain family. The translation vectors at the different supports are then independent. This is a statement about ranks, with no simultaneous splitting assumed for the $x_i$.

Three consequences follow.

1. For a common $y_i=y$, the whole rank profile of a matrix system is convolved with the centered Gaussian of variance $\|y\|^2$. The full-system height $J(s)$ of Ulam Definition 7.2 is unchanged. This proves the **context** part of §18(1).
2. Taking every $x_i=0$ yields the full multivariate Gaussian formula for a chain family, including its constructible matrix ranks. Pairwise Gaussian laws alone would not justify this conclusion.
3. For $S\in\mathrm{Con}^I(\iota)$ and $S'\subset W^\kappa$ constructed from such a chain family on $J$, we obtain $\dim(S\boxtimes S')=\dim S\dim S'$. The same holds for the iterated families above. This is a restricted form of (A2). The proof does not treat arbitrary incompatible chains on the second side.

## 1. Rank estimates and replication

Write $\delta(A,B)=\dim(A+B)-\dim(A\cap B)$. Finite additivity and the rank identity for a matrix map on a subspace follow from (D1)–(D3) by subtracting the rank of the kernel. In particular the dimension is a modular valuation. We use strictness (D4) and monotone continuity (D5) as in Ulam Lemma 2.2.

For filtrations $f,g$ on $W$ there is a coupling $(X,Y)$ whose joint upper tails are $\dim(f^a\cap g^b)$. Indeed the rectangle increments are nonnegative by modularity, the tails have the required limits by continuity, and they are left-continuous. With the distance of Definition 2.6 we have

$$
d(f,g)^2=\mathbb E(X-Y)^2,\qquad
\int_{\mathbb R}\delta(f^b,g^b)\,db=\mathbb E|X-Y|\le d(f,g).
\tag{2}
$$

For the first identity integrate $\mathbb P(Y+r<b\le X)$ over $b$ and then over $r>0$ with factor two, and exchange $X,Y$ for the other half. For the second integrate the probability that the threshold separates the two variables. This recovers the part of Ulam Proposition 2.9 used below.

Each operation defining $T$ is nonexpanding for $\delta$ in a single input. For comparable inputs this follows by monotonicity and the bound on the increase in dimension from modularity or the kernel formula. In general compare both outputs with the outputs on the input sum and intersection. A product in separate coordinates adds the individual costs. Thus the absolute change in output dimension is at most the sum of input distances $\delta$ counted with multiplicity in the expression. One can sum along changes of one occurrence at a time. In particular the integral over a common extra threshold $b$, at steps $a_i+b$, of the absolute rank difference is bounded by the sum of the filtration distances $d$, with these multiplicities. All ranks are measurable since each step is left-continuous in $\delta$ and admits approximation from below in its threshold by a countable grid. The same bound on operations gives left-continuity of the ranks as $b$ increases to any fixed value. Bounded expectations preserve this property. Hence identities almost everywhere in $b$ give identities everywhere.

Replication (O7) preserves $\dim T$ when applied simultaneously to its inputs. To see this, write the output as $B(D\cap\ker A)$ for scalar matrices $A,B$ and a product $D$ of the input steps and full copies of $W$, allowing repetitions. This presentation follows by recording variables for the inputs and intermediate values. Sums introduce an addition equation, intersections impose equality, images record a matrix equation, and preimages introduce a free variable whose image is constrained. All variables range in copies of $W$ or in the designated steps. Full copies are $F(0)^0$. The kernel formula gives

$$
\dim B(D\cap\ker A)
=\dim\binom{A}{B}D-\dim AD .
$$

Both terms are exactly of the form tested by (O7).

## 2. An elementary midpoint computation

Suppose $f,g$ have a midpoint $M$ in the sense of Definition 2.6. For finite-valued nondecreasing right-continuous quantizations $q_n,r_n$ of the real line with $q_n(X)\to X$ and $r_n(Y)\to Y$ in $L^2$, put

$$
C_n^t=\sum_{u+v\ge t}\big((q_nf)^u\cap(r_ng)^v\big) ,
$$

where $u,v$ run over the finite values, and the step of a quantized filtration is taken at the preimage upper ray, with empty and full rays interpreted as zero and full. Right-continuity of the quantizer makes every nontrivial upper-ray preimage closed at its finite endpoint, as required for these cuts. A usable quantizer is $q_n(t)=\min(n,\max(-n,\lfloor nt\rfloor/n))$.

The rank law of $C_n$ is that of $q_n(X)+r_n(Y)$. Its coupling with $f$ or $g$ is the corresponding two-variable marginal with $X$ or $Y$. Here are details to avoid assuming a joint probability model for arbitrary triples of flags. Take the two finite chains of cuts, refining one by any additional cut of $f$ or $g$. Their rectangular intersections have ranks given by the joint tails. For any union of upper rectangles on this finite grid, the sum of the corresponding intersections has the probability of the union. Indeed discard redundant rectangles and order the remaining corners by increasing first threshold and decreasing second threshold. The intersection of the next subspace with the preceding sum is exactly the rectangle given by the next first threshold and previous second threshold. Containment in that rectangle follows from the second thresholds of all preceding terms, and the reverse inclusion uses the immediately preceding term. Modularity gives the union formula. Applying it also to the union with an extra cut and subtracting gives the asserted joint tails.

Test the defining midpoint inequality at $C_n/2$. By (2) its right side equals

$$
\frac12\mathbb E\left(\frac{q_n(X)+r_n(Y)}2-X\right)^2
+\frac12\mathbb E\left(\frac{q_n(X)+r_n(Y)}2-Y\right)^2
-\frac14\mathbb E(X-Y)^2
=\frac14\mathbb E(q_n(X)+r_n(Y)-X-Y)^2 .
$$

Consequently $d(C_n,2M)\to0$ by scaling. The reverse bound on the difference of norms by $d$ follows from the two-variable coupling, so $\|2M\|^2=\mathbb E(X+Y)^2$. No triangle inequality on three unrelated filtrations was used.

Apply this to $f=F(x),g=F(y)$ on disjoint supports. By (O5) we have $2M=F(x+y)$. The variance supplied by (O2) on each individual path is the sum of squared jump times weighted by entropy drops. Product partitions have additive entropy, so $\|F(x+y)\|^2=\|f\|^2+\|g\|^2$. Hence $\mathbb E XY=0$, and (O3) makes the two variables independent, including the degenerate cases.

## 3. A signed uniform coordinate

On a nonempty finite block of alphabet size $N\ge2$ write $u_t$ for the path whose block chain goes from discrete to trivial at time $t$ (discrete through $t$). We first prove (1) with $y_i=u_{t_i}$ for arbitrary signed $t_i$. The required translation is $G_i=t_i Z$, with $Z$ centered Gaussian of variance $\log N$.

Set $P=F(u_1)$ and $Q=F(u_{-1})$. Axiom (O2) gives the pair law $(Z,-Z)$. Thus for every $c$, the cuts $P^c$ and $Q^{-c}$ are complementary in $W$. Their intersection has rank zero by atomlessness, and their ranks sum to one. Strictness turns these into subspace identities. If $U$ is any step of a path on disjoint support, §2 gives independence of $U$ from each cut, so

$$
U=(U\cap P^c)\oplus(U\cap Q^{-c}).
$$

Indeed the right side is contained in $U$ and has its rank. The associated projection onto $P^c$ along $Q^{-c}$ therefore preserves $U$. It preserves every constructible expression in such steps, acting coordinatewise, since it is linear and commutes with the scalar matrices. For a finite list of thresholds the projections commute by nesting of both ranges and reverse nesting of kernels. They split $W$ into the cells $P^c\cap Q^{-d}$ of consecutive thresholds $c<d$ and the two outside cells, with ranks given by the corresponding intervals of $Z$. Every expression as above splits across these same cells. All cell spaces and intersections used here are distinguished by finite lattice operations.

We need the stronger equality, for $U\subset W^\rho$ constructible on the other support and every such cell $D$,

$$
\dim(U\cap D^\rho)=\dim U\cdot\dim D .
\tag{3}
$$

Take $L$ disjoint identical blocks including the given one and avoiding the support of $U$. This is possible in the alphabet of §3 of Ulam. The projections on these blocks commute across blocks too. In fact each preserves the range and kernel of every projection from a different block by the splitting just proved. On their joint finite decomposition put probability mass $\mu(E)=\dim E$ on each cell $E$, and mass $\nu(E)=\dim(U\cap E^\rho)$, so $\nu\le|\rho|\mu$ and $\nu$ has total mass $\dim U$. The events $D_j$ selecting the given interval at block $j$ have probability $p=\dim D$ and are pairwise independent under $\mu$ by §2 and the joint tails of the positive flags. Their $\nu$-masses are all the same by (O1) under swaps fixing the other support. Consequently

$$
|\nu(D_1)-p\dim U|
\le |\rho|\,\mathbb E_\mu\left|L^{-1}\sum_{j=1}^L1_{D_j}-p\right|
\le|\rho|\sqrt{p(1-p)/L}.
$$

Let $L$ grow. This proves (3) without assuming (A2).

Quantize $F(x_i)$ by $q_n$ from §2 and $F(u_{t_i})$ by quantizing $P$ or $Q$ first and multiplying the labels by $|t_i|$ using (O4). For $t_i\ne0$ this is the nondecreasing right-continuous quantizer $s\mapsto |t_i|q_n(s/|t_i|)$ of $F(u_{t_i})$. A zero coefficient gives the constant zero label. Use the common grid of all the signed cuts, so the labels on a cell are $s_{i,n}(Z)=|t_i|q_n(\operatorname{sgn}(t_i)Z)$, up to null endpoints. In particular a cut of $Q$ uses the closed ray in the $-Z$ variable, equivalently $Q^{-c}$ for an appropriate threshold $c$ of the common grid. It is the exact complement of $P^c$ in the lattice, even though the two closed rays share an endpoint of probability zero. For $t_i=0$ put $s_{i,n}=0$. On a cell the finite convolution in §2 is exactly the corresponding quantized $F(x_i)$ shifted by that label, restricted to the cell. This follows by the direct sum splitting of every step and by the nesting of the cuts. Scalar images, preimages, sums and intersections all act separately on the cells. Applying (3) to each resulting expression yields (1) for the finite convolutions on the left and the quantized steps and labels on the right.

Pass to the limit by translating all thresholds by $b$ and integrating absolute errors over $b$. On the left §2 and (2) give convergence. On the right each input costs at most

$$
\mathbb E|q_n(X_i)-X_i|+\mathbb E|s_{i,n}(Z)-t_iZ|,
$$

where $X_i$ has the law of $F(x_i)$. This follows from (2) for the quantization and integration of the rank difference between two cuts of a single chain for the shift. Both terms tend to zero. Section 1 gives equality for every $b$, in particular zero. This proves the signed block formula. Applying it successively on distinct blocks integrates against a product of the Gaussian laws, since at each step all remaining paths avoid the block being removed.

## 4. Simultaneous entropy coding for a chain

Let $N=|\Omega_J|$. If $N=1$ all $y_i$ vanish. Otherwise replicate the $J$-block $n$ times, leaving the $I$-block unchanged. Use (O7) with multiplicities $1,n$ and disjoint relabelings as in §1. The ranks on the left of (1) stay fixed. On the replicated alphabet $\Omega_J^n$ the levels of the resulting $y_i^{(n)}$ are product partitions $\alpha=\pi^n$, occurring at the original times divided by $\sqrt n$.

Order the $N^n$ equally likely words so that every atom of every such $\alpha$ is contiguous. One can recursively order children inside each atom of the joint chain, starting at its coarsest level. Regard the ordered positions as $n$ digits in base $N$. Replace each $\alpha$ by the partition $\beta$ given by the first

$$
k_\pi=\left\lfloor n H(\pi)/\log N\right\rfloor
$$

digits. This preserves nesting and both endpoint partitions. The relabeling is a single permissible permutation, supported away from $I$. This uses the full permutation of the replicated **product** alphabet in (O1). Independent permutations inside each copy alone would not justify the conversion. The transferred claim therefore does not apply automatically to the smaller group of CP105-R.

Let $p_\pi$ be the mass of the $\pi$-atom of a random letter, and $p$ the mass of the product atom of a random word. An interval of relative size $p$ meets at most $2+N^{k_\pi}p$ digit cells. Hence, with $V_\pi=\operatorname{Var}(\log p_\pi)$,

$$
H(\beta\mid\alpha)\le\log3+
\mathbb E(k_\pi\log N+\log p)_+
\le\log3+\sqrt{n V_\pi},
\qquad
H(\alpha\mid\beta)\le H(\beta\mid\alpha)+\log N .
$$

Here $\log p$ is a sum of independent copies of $\log p_\pi$ of mean $-H(\pi)$, and the last bound uses the entropy chain rule. Both costs are bounded by $B_n=\log3+\log N+\sqrt{n\max_\pi V_\pi}$.

Write $\widehat y_i^{(n)}$ for the replacement path. We compare the ranks **after** adding $x_i$. For each $i$ refine the time intervals by all jumps of $x_i$ and of the replicated path. From the first chain $\alpha(t)$ change one interval at a time to the common refinement $\alpha(t)\wedge\beta(t)$, in order from earliest to latest. The preceding level has already been refined and the following one still coarsens the old level. Thus the chain stays increasing. Do the same from $\beta$ and reverse that sequence. Constant end intervals need no changes. These comparisons work at negative times too because on the joint support the chain of the disjoint sum is the product at every time (Ulam Proposition 3.5).

Within a single change the old and new **full** chains, including $x_i$, are comonotone. Only one level changes to a comparable one. On an interval of length $h$ the associated quantiles differ by $h$ on a set of length the entropy difference, at most $B_n$, and agree elsewhere. Thus (O2) gives filtration distance at most $h\sqrt{B_n}$. If $R_i$ is the distance from the earliest to the latest jump time of $y_i$, the sum of these distances is at most

$$
2R_i\sqrt{B_n/n}=O(n^{-1/4}).
$$

A single jump needs no change. By §1 we can telescope the integrated absolute rank differences directly, so the substitution has vanishing cost.

After the common permutation each replacement path is a sum of signed uniform digit paths. On digit $d=1,\ldots,n$ the jump time is $y_{i,J}^*(d\log N/n)/\sqrt n$ because $k_\pi\ge d$ exactly when $H(\pi)\ge d\log N/n$. By §3 and (O1) the replacement expression gives the right side of (1) with a Gaussian translation of covariance

$$
\Sigma^{(n)}_{ij}=
\frac{\log N}{n}\sum_{d=1}^n
 y_{i,J}^*(d\log N/n)y_{j,J}^*(d\log N/n).
$$

These Riemann sums converge to $\Sigma$. For an explicit coupling take independent centered normal increments on the intervals of the finite common refinement of the entropy grid and the quantile jumps, each of variance the interval length. Integrating the right-endpoint step functions and the original quantile functions against these increments gives the two vectors, with mean-square differences tending to zero. A change of shift costs at most its absolute change per input after integration over $b$. This proves convergence of the right side in the same sense and completes (1) by left-continuity.

## 5. Height and independence

For the common context write $R(b)=\dim\sum_i v_iF(x_i)^{b-\beta_i}$ and $r=|\rho|$. Formula (1) gives $R_{\rm new}(b)=\mathbb E R(b-G)$ for a centered scalar Gaussian $G$. Fullness gives integrability of $R(b)-r1_{b<0}$ by bounding the upper tail by the sum of the column tails and the lower deficit by those of one copy of each unit column. For a shift $g$ the translated integrable part has unchanged integral, and the translated reference step contributes $rg$, with absolute cost $r|g|$. Fubini gives $J_{\rm new}=J+r\mathbb E G=J$.

For the restricted (A2) assertion apply (1) simultaneously to the expression $S\boxtimes S'$ and to $S'$, using $x_i=0$ on the second side and $y_i=0$ on the first. The row and column restrictions defining $\boxtimes$ are scalar preimages and intersections. On the right each step generating $S'$ has become either zero or $W$. Thus after a scalar change of basis the evaluated $S'$ consists of $k$ whole coordinates and zero elsewhere, with $k$ depending on the translation. Its rank is $k$, and the product with $S$ has rank $k\dim S$ since the change of basis preserves the condition that each column lie in $S$. Take expectations.

A common chain is essential to **this coding proof**. Incompatible partitions need not admit a common ordering into consecutive intervals. No general arithmetic product inequality, local lattice realization, or Frobenius descent is inferred.

## 6. A forced obstruction to a simultaneous probability interpretation

Here we also use (O6). For each prime $q$ take two independent coordinates of size $q$, identified with $\mathbb F_q^2$. The $q+1$ linear projections up to proportionality define partitions $\pi_i$ of entropy $h=\log q$. Any two projections form a bijection of alphabets, so (O1) and §2 give orthogonal Gaussian filtrations for the positive indicator paths $[\pi_i],[\pi_j]$. Their squared distance is $2h$.

On the joint block take instead the signed path $z_i$ whose chain is discrete through time $-1$, then $\pi_i$ through time $1$, then trivial. Its two entropy-quantile levels are $1,-1$, each on length $h$. Its lift by one is the positive indicator dilated by two. By (O6) and (O4) the squared distance between any two distinct signed flags is $8h$, whereas each has squared norm $2h$. Thus the pair laws are those of $(X,-X)$ with variance $2h$. In particular the zero cuts are half-rank and pairwise complementary. Taking three of them precludes even an arbitrary classical joint probability law with these pair laws, since $X_2=-X_1=X_3$ and $X_2=-X_3$ would force zero variance.

This gives an obstruction **inside the field axioms** to the joint-law interpretation in Ulam §18(4), already for the three balanced binary partitions used in [CP105](four-letter-filtrations.md) and [CP107](uniform-powers-and-wronskian-ranks.md). It is stronger than an example with three abstract unrelated filtrations. It does not exclude higher tensor invariants encoding noncommuting ranks.
