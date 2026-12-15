# Overlapping parity supports, weighted estimates and an additive degree

15 December 2026 · Main/D, D-018, questions 1–3 · [CP-100](../../checkpoints/CP-100-rank-degree-and-arithmetic-vanishing.md). Proofs for the indicated ordinary linear models. Independent review pending.

We use [T08](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/13f0107c7867357e07616d4e23a65e3d368a3204/checkpoints/CP-T08-noncommuting-entropy-filtration-and-joint-defect.md), [S16-L](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d0f4a72555563c800b69e19759c336e85bcc71d4/research/intrinsic-comparison/CP-S16-mixed-lattice-entropy.md), [CP097-L](finite-rank-defect-bridge.md) and [CP099-D1–5](parity-powers-and-entropy.md). The external benchmarks of Alpöge, Anonymous and Claude are the [pinned project-zeros modules](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P), with [CP096's provenance limits](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md). No external existence theorem is used. Section 1 concerns overlapping supports. Sections 2–3 concern disjoint whole parity blocks, with all three line choices allowed in each block. No uncharged singleton metric product is used.

## 1. CP100-F. A quantitative obstruction in arbitrary dimension

On three bits take the seven nonzero linear forms with binary labels
$$
 A=100,\quad B=010,\quad C=001,\quad D=A+B,\quad E=A+C,\quad
 F=B+C,\quad G=A+B+C .
$$
Binary addition here labels the forms. Below each capital letter denotes its threshold subspace in a common finite-dimensional vector space over a field of characteristic different from two. All dimensions $r$ are divided by the same positive ambient dimension. Write $X+Y$ for a subspace sum. Use the three numbers
$$
 \begin{aligned}
 \delta(Z;X,Y)&=r(Z)-r(Z\cap(X+Y)),\\
 \eta(X,Y;Z)&=r(X\cap Y)-r(X\cap Y\cap Z),\\
 \zeta(X;Y,Z)&=r(X\cap(Y+Z))-r((X\cap Y)+(X\cap Z)).
 \end{aligned}
$$
Call a triple collinear if its three distinct binary labels sum to zero. Let $\delta,\eta$ be the maxima of the first two defects over ordered collinear triples. Let $\zeta$ be the maximum of the third over independent triples of labels.

**Theorem.** In every such representation,
$$
             r(G)-r(G\cap(B+C))\le 9\delta+2\eta+2\zeta.            \tag{1}
$$
The dual inequality follows by taking annihilators (interchanging $\delta,\eta$ and using the dual $\zeta$). This is a linear-rank argument in the tradition of characteristic-dependent network inequalities, see [Dougherty, Freiling and Zeger](https://arxiv.org/abs/1401.2507) for background. The reduction and constants used here are derived below.

**Proof.** On $A+B+C$ define three linear coordinate maps by writing $x=a+b+c$ and retaining
$$
 \pi_A(x)=a\bmod A\cap(B+C),\quad
 \pi_B(x)=b\bmod B\cap(A+C),\quad
 \pi_C(x)=c\bmod C\cap(A+B).
$$
They are well defined even when the sum fails to be direct. In particular the kernel of $\pi_A$ there is $B+C$.

Restrict $g\in G$ so that
$$
                   g=d+c=e+b=f+a,\qquad d\in D,\quad e\in E,\quad f\in F
$$
with $a,b,c$ in their corresponding spaces. This costs normalized codimension at most $3\delta$. Choose linear lifts of these decompositions. Require further that $d\in A+B$, $e\in A+C$, $f\in B+C$, at cost at most $3\delta$. Finally require
$$
                  f=d'+e',\quad d'\in D\cap(A+B),\quad e'\in E\cap(A+C).
$$
The cost is at most $3\delta$ since $D,E,F$ are collinear and passing to the two smaller summands loses at most $\delta$ each. These restrictions are inverse images under linear maps, so no independence of the errors is needed.

Write the three projected coordinates of $g$ as $(x,y,z)$. Those of $d,e,f$ are $(x,y,0),(x,0,z),(0,y,z)$ respectively. Therefore $d-d'$ and $e-e'$ project only on the first axis, and their first coordinates add to $2x$.

The former difference belongs to $D\cap(A+C)$ and its first coordinate lies in a fixed space of dimension at most $\eta+\zeta$. Indeed modulo a space of dimension at most $\zeta$ we can use $(D\cap A)+(D\cap C)$ by independence of the binary labels $D,A,C$. The $C$ part projects to zero, as does $D\cap A\cap B$. The remaining cost is at most $\eta$ by collinearity of $D,A,B$. The latter difference uses $E\cap(A+B)$, independently labelled $E,A,B$ and collinear $E,A,C$, giving the same estimate. Divide by two. The projected first coordinate has dimension at least $r(G)-9\delta-r(G\cap(B+C))$. This proves (1).

### What this tests in the original diagram

At a fixed common threshold let a singleton step have rank $u\in(0,1)$. For every independent triple require the ordinary independent-coordinate ranks, in particular
$$
 r(X\cap Y)=u^2,\quad r(X\cap Y\cap Z)=u^3,\quad
 r(X\cap(Y+Z))=2u^2-u^3 .
$$
These are exactly the ranks for three independent binary coordinates with generated-subspace independence, transferred by the $\mathrm{GL}(3,2)$ moves. Indeed $Y+Z$ is generated on the complementary two-coordinate support and has rank $2u-u^2$. The support and product comparisons are M17294 `w313321` and M35644 `w844495` with the independence hypothesis. Under these ranks $\zeta=0$ and the three spaces split simultaneously by choosing bases of their intersections first. For detail, lift bases of the pair intersections modulo the triple intersection, then extend inside each space. The displayed equality for intersection with the sum makes the resulting list independent after removing the shared copies. Complete it to an ambient basis. The dual ranks have parameter $1-u$. The same dimension conclusions pass to limits, since ranks of all the listed lattice expressions are included. Thus
$$
      9\delta+2\eta\ge u(1-u)^2,\qquad
      9\eta+2\delta\ge (1-u)u^2 .
$$
At zero threshold $u=1/2$, so $\delta+\eta\ge1/44$ and $\max(\delta,\eta)\ge1/88$. With individually convergent independent ranks use the liminf of the indicated combinations.

In T08 every collinear two-bit diagram has **both** defects zero. On each sample layer all three threshold spaces are zero, all are full, or they are the three different lines of a plane. This remains true under amplification, direct sum and tensoring by a spectator. Hence even approximate preservation of those within-plane joins and meets on all seven planes, together with the independent triple ranks, is impossible in characteristic zero at arbitrary dimensions. This goes beyond the rank-three line obstruction in T40. There is no assumption of a common basis across all seven labels. Conversely neither the specified pair laws nor the equality of filtration sums alone was used to infer these within-plane incidences. The result excludes gluing the actual T08 diagrams. A more general arithmetic realization would have to change at least some of those incidences if it preserves the independent ranks in an ordinary characteristic-zero model.

**Sharp dependence on characteristic.** In characteristic two take the eight-dimensional exterior algebra on a three-dimensional binary vector space, and for each nonzero form in the label space take its principal exterior ideal. An independent triple is a basis, so ideal membership for its basis monomials is inclusion of the corresponding letter. This gives exactly the independent ranks at $u=1/2$. For any two labels in one plane the sum of their ideals is the ideal generated by the plane, and the intersection consists of multiples of the top wedge of the plane. Both depend only on the plane. Thus $\delta=\eta=0$ and the moves are induced by actual linear automorphisms. This tests the threshold diagram only. In particular this residue example cannot be lifted with those ranks and operations to rational lattices.

## 2. CP100-Wt. Weighted comparisons with no bound on total block count

Recall the actual trace-zero lattice with lines $e_1,e_2,e_1+e_2$. Any two primitive line vectors form a unimodular basis. At each independent two-bit block mark **two** of the three lines, once for the whole column diagram. In each column count the blocks whose high line is outside the marked pair. A block with a tied profile may take a marked high line.

**Theorem.** If the marks can be chosen so that the count is at most **five per column**, the M64137 `w988133.star` inequality holds for the weighted determinant functions in CP099-D2, on every sample grid and in the Gaussian limit. The column matrix may be any full-row-rank integer matrix, with arbitrary real shifts. There is no bound on the number of blocks using all three lines across the diagram, or on the number of rows or columns.

For example, with $b$ blocks use two columns taking respectively the first and second lines everywhere. Add a column for each site taking the third line there and the first line elsewhere. Every block now uses all three lines. The theorem applies for arbitrary $b$, and each exceptional column may in fact use its third lines at up to five sites. One may use the one-row matrix of ones, so this is not a reduction to disconnected row supports.

**Proof.** Choose the two marked primitive vectors in each block as an orthonormal basis for an auxiliary determinant estimate. This auxiliary metric has the same determinant as the original normalized one since the marked pair is an integral basis. The integral bases, their determinants, the rank integral and all local lattices are unchanged. This choice is used only to bound determinants, with no assertion of invariance of degrees of proper subspaces under the metric change.

In a marked direction the within-group Gram–Schmidt lengths are $1,1$. For the third direction they are $\sqrt2,1/\sqrt2$. Order the tensor words by weight, taking high before low in compatible ties as in CP099-D3. Tensoring the remainders gives exactly the Gram–Schmidt remainders because the earlier words form an upper set. In a column with $b_i$ unmarked choices the log lengths have the distribution of $(\log2)Z_{b_i}/2$, where $Z_j$ is a sum of $j$ independent uniform signs. Extra marked blocks just repeat the list.

Let $B$ be the column matrix, $d$ the coefficient rank, $I$ a greedy basis and $m_i=|I_i|/d$. With $J$ the maximum weight divided by $d$ and $\Delta_p$ the same maximum after subtracting the minor valuation before division, CP099-D2 gives one weight matrix $w$ supported on $B$ of row sums one and column sums $m_i$ such that
$$
 \sum_p(\log p)(J-\Delta_p)
 \le C(B,w)-\tfrac12\sum_i H(m_i)
       +d^{-1}\sum_{i,a\in I_i}\ell_{ia}.
$$
Here $C(B,w)=\sum w_{ji}\log(|B_{ji}|/w_{ji})$ omitting zero weights, $H$ is binary entropy in nats, and $\ell$ denotes the log lengths. The argument works with any common volume-one metric. It uses the original integral determinant and only changes to real remainders after bounding all valuations. The vector $m$ is a subgradient under column shifts.

Write $L_j(u)$ for the normalized sum of the top fraction $u$ of $Z_j$ with fractional last mass. It is nondecreasing in $j$ by ignoring an extra independent sign. For $j=5$ its lower-half knots $(u,L_5(u))$ are
$$
                   (1/32,5/32),\quad (6/32,20/32),\quad(16/32,30/32).
$$
At all three, $\log2\,L_5(u)\le H(u)$, as follows by raising to the 32nd power after exponentiating. At $(a/32,s/32)$ the test is $2^s a^a(32-a)^{32-a}\le32^{32}$. Use symmetry, the endpoints and concavity of $H$ between knots. Thus every selected set in column $i$ pays at most $H(m_i)/2$, proving the claim. The sample direct sum and limit follow as in CP099-D3, averaging the matrices and subgradient inequalities. For each fixed finite diagram only finitely many distinct flags and integral minors arise. The sorted Gaussian quantile samples converge in $L^2$, which controls the finite maximum defining each integral, and compactness supplies a limit weight matrix.

The analogous sufficient test with six unmarked choices already fails at $u=22/64$ with $L_6=60/64$. This is a limit of the estimate. The earlier uniform bound through 145 blocks still applies without the marking hypothesis. Arbitrary dense diagrams at unbounded powers remain open.

## 3. CP100-D. An additive degree beyond the determinant obstruction

Consider an ordinary rank-$d$ Euclidean lattice $L$ of covolume one with every primitive sublattice of covolume at least one. Use the orthogonal sum on the rows. For any rational subspace of a row product write
$$
 f(S)=d^{-1}\log\operatorname{vol}(S\cap L^r),\qquad
 \rho(S)=\dim(S)/d,\qquad c_*=\log 2-1/(2\mathrm e).
$$
Here $\mathrm e$ is Euler's number. Stability extends to direct sums by successively projecting the lattice onto one coordinate and taking its kernel. The image is a finite-index sublattice of the lattice of the projected span, and projection can only decrease volume after removing the kernel. Thus $f\ge0$. Use the actual prime defect $D(g,S)$, the log of the saturated image index divided by $d$, equivalently the sum of normalized Smith lengths times log primes.

**Construction.** For a permutation $\pi$ of the $r$ rows, let $Q_j^\pi(S)$ be the projection to row $\pi(j)$ of the part of $S$ that is zero on all earlier rows of $\pi$. Put
$$
 b(S)=\underset{\pi}{\operatorname{mean}}\sum_{j=1}^r
               \min\{f(Q_j^\pi(S)),c_*\},\qquad
 \deg_*(S)=-f(S)+b(S).                                            \tag{2}
$$
This is defined even for zero rows, using zero for the empty sum. The lattice of a pivot here is its saturated intersection with $L$.

**Theorem.** Formula (2) satisfies the nonpositivity, direct sum, row permutation, integral isometry, injection and cut conditions corresponding to [M33392 `v622112`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean#L44-L59). Every map has finite prime sum. For a one-row step the elementary lower bound holds exactly when
$$
                       f(U)\le H(\rho(U))+c_* .                     \tag{3}
$$
In particular on the disjoint-block Gaussian model the elementary bound holds through **2,758 signed** or **5,516 nonnegative** blocks. The corresponding bounds for any determinant metric with the CP099-D5 conditions stop at 916 and 1,833. The improvement is a change of degree with the same prime costs and lattices. It does not repair the determinant identity.

**Proof.** The projection argument applied in any order gives $f(S)\ge\sum_j f(Q_j^\pi(S))$. Hence $0\le b(S)\le\min(f(S),r c_*)$. Row permutations and common coefficient lattice isometries preserve the average. On a direct sum each pivot depends only on the relative order inside its summand. A uniformly random permutation induces uniform relative orders. This proves additivity. For a projection onto a row block with image $A$ and vertical kernel $B$ one has
$$
 f(S)\ge f(A)+f(B)+D(\mathrm{pr},S).
$$
Indeed after removing the kernel, the projected lattice has index $\exp(dD)$ in the saturated lattice of $A$. As $b(A),b(B)\ge0$ and $b(S)\le r\log2$, the precise cut inequality follows. On one row the degree is $-\max(f(U)-c_*,0)$, giving (3).

For an injective integral matrix $g$ with $r$ source rows, put $M=\max|g_{ji}|$ and $n_j$ equal to the number of nonzero entries of output row $j$. For $r>0$ one has $M\ge1$. With $J_g(S)$ the real volume expansion on $S$, the exact determinant identity is
$$
 f(gS)-f(S)=d^{-1}\log J_g(S)-D(g,S).
$$
We sharpen the estimate on $J_g$ to preserve room for $b$. For $x\ge0$ the concave majorant
$$
 \psi(x)=\begin{cases}
  x/(2\mathrm e)&0\le x\le\mathrm e,\\
  \tfrac12\log x& x\ge\mathrm e
 \end{cases}
$$
dominates $\log^+\sqrt x$ with value zero at zero. This follows by the tangent line at $\mathrm e$. The singular values of $g/M$ occur $d$ times on the coefficient space. Bound the normalized log expansion by the sum of their positive logs on the row space, after extracting $\rho(S)\log M$. For the eigenvalues $\lambda_l$ of $gg^t/M^2$, orthogonal diagonalization, Jensen's inequality on each diagonal and monotonicity give
$$
 d^{-1}\log J_g(S)-\rho(S)\log M
 \le\sum_l\psi(\lambda_l)\le \sum_j\psi((gg^t)_{jj}/M^2)
 \le\sum_j\psi(n_j).
$$
For each integer $n\ge1$, $\log(1+n)-\psi(n)\ge c_*$. The difference increases on $[1,\mathrm e]$ and on $[\mathrm e,\infty)$ by differentiation. At least $r$ output rows are nonzero, so their total spare allowance covers $b(S)$ even if $b(gS)=0$. This proves
$$
 \deg_*(S)+D(g,S)-\rho(S)\log M-\sum_j\log(1+n_j)
 \le \deg_*(gS).
$$
An empty source is immediate. Finite support of all defects follows from the actual finite integer indices.

### Limit and certified ranges

Take the normalized trine powers and the entire sample sum of CP099-D3 as $L$. They are stable by the irreducibility and minimum-covolume argument there. Use (2) on the **whole sample space**, averaging over row orders. In particular the minimum with $c_*$ is taken after computing the normalized log volume, not separately on each sample layer.

For a fixed finite expression using the specified ordinary lattice operations, each layer has only finitely many possible subspaces. This remains true after the finitely many pivot projections for (2). Their frequencies converge under dyadic Gaussian coupling by the finite affine comparison argument in CP099-D3. Thus degrees and actual defects converge. Operations respect equality up to zero limiting rank distance on this expression class. Indeed a layer with different subspaces contributes at least $1/2^b$ to unaveraged normalized rank distance at fixed block count $b$. The fraction of differing layers tends to zero, and all per-layer log volumes, indices and rank costs in the two fixed diagrams are bounded. This proves well-definedness on that quotient and all the displayed inequalities pass to the limit. The group used here consists of the specified within-block renamings and block permutations. There is no assertion of continuous extension to the entire completion with unbounded expressions.

By CP099-D4, if $\lambda=\frac14\log(4/3)$ and $a=1$ for signed or $a=2$ for nonnegative profiles, then
$$
 \frac{f(U)}{H(\rho(U))}
 \le \frac{b\lambda}{\pi\log2}\arcsin(1/\sqrt{ab}).
$$
Zero-entropy steps have zero limiting cost. The maximum is attained at rank $1/2$, for identical block profiles $(1,-1)$ or $(1,0)$ respectively. Since $H\le\log 2$, the maximum of the positive part of $f-H$ is exactly
$$
             \left(\frac{b\lambda}{\pi}\arcsin(1/\sqrt{ab})-\log2\right)_+ .
$$
Thus the extra constant $c_*$ is fully available at the worst step. The supremum is nondecreasing by padding a profile by zero blocks. [Rational interval certificates](../../computations/CP-100/check.py) give the last successes stated above and first failures at 2,759 and 5,517 for this formula. Neither number is an upper bound for other abstract degrees.

This is an explicit separation within the same generated diagram. In the gap between the two ranges CP099-D5 precludes **any** realization of these requirements by a changing Euclidean determinant metric on the fixed lattices, even allowing couplings of sample layers. Yet (2) satisfies the stated degree tests there. No converse from these tests to the full weighted or successive-column comparison is used, and no global comparison theory is obtained solely from this construction.
