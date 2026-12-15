# CP102-S and F. What the cyclotomic object supplies and where the seven flags fail

15 December 2026 · Main/D · [CP-102](../../checkpoints/CP-102-moments-relations-and-comparison.md) · [Framework](../../manuscript/00-framework.md) · [Cyclotomic category C1](../../manuscript/01-cyclotomic.md) · [Global requirement G2](../../manuscript/03-global-comparison.md)

## 1. From C1 to the actual Witt jet test

Fix a prime $p$, a finite list of truncated $p$-typical Witt inputs, and a finite raw degree cutoff $D$. Take the integral polynomial lattice $V_D$ of raw weight at most $D$, using $w_i=p^i$ on the $i$-th digit of each input. A common rescaling by integral powers of $p$ per label realizes the normalized conventions after clearing denominators. Translate by a tuple $a$ of integral Witt coordinates. In the following, integral centers are fixed by the coefficient substitutions $q\mapsto q^l$ because their coordinates are constant integers. Write $u=x-_W a$. The monomials $u^\alpha$ of weight at most $D$ are an integral basis by the triangular, weight-preserving Witt coordinate changes.

Give the lattice over $\mathbb Z[q,q^{-1}]$ the C1 structure
$$
                   \Phi_{l,a}(1\otimes u^\alpha)
                        =[l]_q^{w\alpha} u^\alpha.                 \tag{1}
$$
This is the direct sum of the actual $T(w\alpha)$ in C1. The cocycle is the q-integer identity. Varying $D$ gives a filtered algebra object with multiplication between cutoffs, since weights add. For a selected order give unselected variables exponent zero in (1), retaining the positive ambient cutoff. For a constant-coefficient polynomial over $\mathbb F_p$,
$$
     \operatorname{ord}_{q-1}\Phi_{p,a}(1\otimes F)
                  =(p-1)v_{\bar a}(F),                            \tag{2}
$$
where the left side means divisibility of the entire vector. Indeed $[p]_q=(q-1)^{p-1}$ in characteristic $p$, and the change to centered monomials is invertible. This measures the actual Witt Hasse coefficients including all the carry terms. Over any characteristic-$p$ field the same formula holds by extension and direct choice of the centered bases. For non-prime-field coefficients one can first take the $k$-linear extension of the matrix with the designated center, leaving the coefficient field fixed.

In particular a family of selected high-order subspaces in a common polynomial lattice is the inverse image of the corresponding powers of $(q-1)$ under the list of maps (1) after reduction. Every subspace sum, intersection or directed rank used in [CP102-R](large-powers-and-split-rules.md) can be taken on these inverse images and the ordinary degree cuts. For the graph and relation spans, apply the same construction at zero on the polynomial ring of the relation labels **before** substitution. Relation weight at least one is the cutoff $(q-1)^{(p-1)p^{n-1}}$ for a common depth $n$. An upper bound on the same weights is an ambient degree cutoff, and the multiplier bound stays separate. Thus all the mixed terms of $I_n$ are detected. For example $F^{p(p-1)}D_1$ at depth three lies in the cutoff but not in $(F^{p^2},D_1^p,D_2)$ even on the chart of [CP102-T](large-powers-and-split-rules.md), by its independent coordinates. Replacing the ordinary power of the preceding ideal by the ideal of Frobenius powers loses information.

There is a useful compatibility beyond the diagonal calculation. Let $f$ be a polynomial map of Witt inputs over the integers and $b=f(a)$. In the centered expansion, let $f^*(v^\beta)=\sum_\alpha c_{\alpha\beta}u^\alpha$ with $v=y-_W b$. Suppose the incremental weight of each coordinate is at least its target weight, as for the normalized pullbacks in [CP101-G](witt-grid-multiplicity.md) in the characteristic where that assertion holds. Then on matching cutoffs
$$
         \Phi_{l,a}\,\psi_l^*(f^*)\,\Phi_{l,b}^{-1}
            =\big(c_{\alpha\beta}[l]_q^{w\alpha-w\beta}\big)_{\alpha,\beta}
                                                                    \tag{3}
$$
is integral in the corresponding coefficient ring before inverting $[l]_q$. Conversely integrality for any $l>1$ forces the weight inequality on nonzero constant entries, by monicity and positive degree of $[l]_q$. This gives a precise integral criterion for the pullback estimates. If a Frobenius rescaling identity is only proved after reduction, so is (3) for that pullback. Integrality is weaker than being a morphism of C1, which requires equality with the original matrix.

## 2. A sharp integral price for moving a center

At $q=1$ the inverse of (1) for $l=p$ gives over $\mathbb Z_p$ the enlarged lattice
$$
              \Lambda_a(D)=\sum_{w\alpha\le D}
                        \mathbb Z_p\,p^{-w\alpha}(x-_W a)^\alpha.
$$
Here all digit weights are positive. Take $\Delta=b-_W a$ and put $r_i=v_p(\Delta_i)$ with $v_p(0)=+\infty$, indexing all digits. The least integer $e$ such that $\Lambda_a(D)\subseteq p^{-e}\Lambda_b(D)$ is exactly
$$
          \max_{\nu\ge0,\ w\nu\le D}\sum_i\nu_i(w_i-r_i).           \tag{4}
$$
Omit zero coordinates of $\Delta$ in this maximum and allow the empty choice. Indeed each term in the coefficient of $(x-_W b)^\beta$ in $(x-_W a)^\alpha$ uses an integral multiple of $\Delta^\nu$ with $w\nu=w\alpha-w\beta$ by homogeneity. Scaling the bases gives the upper bound. The constant term of the monomial attaining the maximum realizes the reverse bound. The cost is symmetric because the inverse transition also has integral homogeneous Witt inverse polynomials in the displacement, or directly by applying the upper bound to $-_W\Delta$ one monomial at a time and reversing. It satisfies the triangle inequality by lattice inclusion.

At centers with different bottom digits modulo $p$ on a weight-one site the cost is exactly $D$ for integral $D$. Thus these marked lattices are integrally different even though their C1 objects are abstractly isomorphic. In contrast the forward lattices with $+w\alpha$ are equal under all such integral translations. The distinction between the two directions matters. The scalar price alone cannot distinguish the number of grid points once the pairwise cost has reached $D$. Their joint multiplicities in [CP102-G](witt-moments-all-depths.md) still depend on that number.

## 3. Joint Smith bounds and a finite-real consequence

Here is a quantitative application to the **same** maps (1), which also makes the dependence on the polynomial estimate visible. Let $V$ be the free integral lattice on any fixed finite set $\mathcal M$ of $d$ monomials in the digits of one Witt input of length $n$, with the ordinary Euclidean coefficient metric. Several primes may be used. At $p$ use the raw weights of that prime and order the $d$ weights on $\mathcal M$ as $D_{p,1}\le\cdots\le D_{p,d}$. The ordering can vary. For each of $L_p$ integral centers with distinct bottom digits modulo $p$, apply (1) at $l=p,q=1$ on the local ambient cutoff $D_{p,d}$ to the input in $V$. Stack the outputs. Call the resulting integral matrix $J_p$. The larger target cutoffs allow a common source even if the monomial set is not closed under translation. In the integral centered basis of each summand the rows are exactly
$$
                       p^{w\alpha}(D_\alpha F)(a).
$$
Write $e_{p,1}\le\cdots\le e_{p,d}$ for the exponents in its Smith form over $\mathbb Z_p$. Put
$$
     \lambda_p=\min\{1,\ E_n(p)+(n!/L_p)^{1/n}\}
$$
using [CP102-G](witt-moments-all-depths.md), or take a better available bound on minimum order from CP101-G. Then
$$
                     e_{p,j}\le\lfloor \lambda_p D_{p,j}\rfloor
                     \qquad(1\le j\le d).                         \tag{5}
$$
Indeed, remove the row scalings and retain the rows of weight at most the right side. Modulo $p$ these rows are injective on the first $j$ columns by the minimum-order theorem. Select $j$ rows with a unit minor there. For $b=\lfloor\lambda_p D_{p,j}\rfloor$ the projection of the scaled image onto these rows contains $p^b\mathbb Z_p^j$, by invertibility of the unscaled submatrix. Equivalently, modulo $p^{b+1}$ that projected image needs at least $j$ generators, since it contains the whole $j$-dimensional socle and is a sum of at most $j$ cyclic modules. Hence the full image modulo $p^{b+1}$ needs at least $j$ generators. In Smith coordinates that number is exactly the number of $e_{p,i}\le b$. This proves (5), which is stronger than a bound on the total index.

Now let $F_1,\ldots,F_k$ be linearly independent integral polynomials in $V$. Suppose at each prime of a finite list all their stacked outputs are divisible by $p^{b_p}$, $b_p\in\mathbb Z_{\ge0}$. Then the ordinary real coefficient volume satisfies
$$
 \log\|F_1\wedge\cdots\wedge F_k\|_2
 \ \ge\ \sum_p\log p\sum_{j=d-k+1}^{d}
              \big(b_p-\lfloor\lambda_p D_{p,j}\rfloor\big)_+.     \tag{6}
$$
In the local Smith basis each row of the input coefficient matrix has divisibility at least $(b_p-e_{p,j})_+$. Every maximal minor therefore has valuation at least the sum of the $k$ smallest such numbers. The ideal of minors is unchanged by the invertible local basis change. Use (5), take one nonzero integer minor common to all places and apply the product formula. Its absolute value is bounded by the exterior norm. The rank-one case measures the content forced by simultaneous divisibility. For $k=d$ all Smith bounds contribute. The argument also works for a fixed number of equal-depth inputs with product grids by the tensor lemma.

For example, on the full raw cutoff at one prime and one center the Smith exponents are exactly the monomial weights, so the bound with $\lambda_p=1$ is sharp. At depth two on a list of $L_p\ge M^2+M$ distinct bottom centers with $p\ge L_p$, CP101-G gives $\lambda_p\le1/M$. Each exponent is bounded by the floor of its one-center counterpart divided by $M$. These are simultaneous lattice estimates, despite equality of the individual forward image lattices. Relative position enters through the common source.

There is a complementary lower bound. Let $c_j$ be the $j$-th smallest raw row weight in the stack, counting repetitions. Then $e_{p,j}\ge c_j$, since modulo $p^{c_j}$ fewer than $j$ rows can survive and a submodule in that many cyclic factors needs at most that many generators. For the full cutoff $D<p$ one gets exactly $e_{p,j}=\lfloor(j-1)/L_p\rfloor$. Indeed only the bottom variable occurs, and unscaled derivative rows through order $a$ are injective in degrees $<L_p(a+1)$ by univariate divisibility, giving the matching upper bound by the unit-minor argument.

The [exact computation](../../computations/CP-102/output.json) tests three examples **beyond** that range on $W_2$, with six centers $(a,a^2+1)$ for $0\le a\le5$. It computes the Smith exponents by least-valuation elimination modulo $p^{D+1}$. These have the smallest values permitted by the row count in all three tests. At $(p,D)=(7,14)$ there are 24 columns, with each of $0,1,2,3$ occurring six times. The valuation of the index of the image in its saturation drops from 203 for one center to 36 for the stack. For $(11,19)$ and $(13,20)$ the corresponding changes are 325 to 56 and 342 to 56. This is finite evidence, with no assertion of universal attainment beyond the proved range.

**Sharp obstruction to discarding the marks.** On the full cutoff, an unmarked list of $L$ copies of the same abstract C1 object allows the centers all to coincide. Its stacked exponents then equal the one-center exponents, by subtracting duplicate blocks. The distinct-center improvement of (5) is impossible to deduce from that isomorphism list alone.

The arithmetic hypotheses in (6) concern a given polynomial family. Nothing here produces an auxiliary family with those simultaneous divisibilities and a competing small exterior norm, or identifies that norm with the global height in G2. The gain comes from the multiplicity proof. The lattice construction packages it as a comparison of marked integral maps.

## 4. Deletion test and remaining requirement

C1 is a concrete local construction. It also has a specific limitation. The identity on the common polynomial algebra at two different centers usually fails to intertwine the structures. For instance on a weight-one variable with different bottom centers its change matrix has a nonzero constant term between distinct Tate weights. Already $l=2$ prevents equivariance. More generally a constant matrix between split objects is a morphism only on equal weights, by (3). A single unmarked split object therefore forgets the relative positions which the jet problem measures. The list of structures on a marked common lattice retains them.

Remove C1 from the proofs of [CP102-G](witt-moments-all-depths.md), [CP102-C/T/R](large-powers-and-split-rules.md), Section 5 below and [CP102-D](truncated-abc-count.md). Every proof still works. Even (2) can be read as a grading construction made after specifying the Witt orders. In particular (1) is built for a fixed Witt prime. It does not derive the choice of weights, simultaneous descent across distinct Witt primes, a metrized comparison at infinity, the logarithmic radical, or positivity. [C4](../../manuscript/01-cyclotomic.md) already distinguishes reduced support from the Tate cocycle. [G2](../../manuscript/03-global-comparison.md) proves that a freely optimized determinant comparison can merely restate the arithmetic target.

The project has thus filled a local comparison gap and obtained (5)–(6) for the corresponding marked coefficient maps. Those estimates too can be restated and proved directly using scaled Hasse rows. The absolute-shtuka candidate is dispensable for the present abc estimate. Treat it as a separate incomplete model until it supplies a joint arithmetic or finite-real estimate on the **same marked objects** that advances the current proof. The next test is to construct a family for which (6) gives an arithmetic gain after the real cost of the same auxiliary family has been paid.

## 5. CP102-F. Exact finite addition fails beyond two-step flags

Let seven decreasing real-weight flags on a finite-dimensional vector space over a field of characteristic different from two be indexed by the nonzero elements of $\mathbb F_2^3$. Suppose every binary basis has a simultaneous splitting with product weight law, each marginal the same nonconstant finite distribution. For two flags use the sum flag obtained by adding weights in an adapted basis. It is determined intrinsically by sums of intersections of steps. For a collinear triple of labels require all three pair sums equal as **flags**.

**Theorem.** These requirements are inconsistent. The obstruction applies to any number of jumps, without a metric or degree assumption.

Subtract the common minimum from each singleton flag, and let $\delta>0$ be the smallest remaining positive jump. For any basis form its triple sum flag. Replacing one basis letter by its binary sum with a second letter preserves this flag. Indeed one can first form the pair sum, then add the third letter since the basis admits a simultaneous splitting. The pair sum is unchanged by hypothesis. Such changes and permutations connect all binary bases by elementary elimination. Call the common total flag $T$.

On $G=T_{\ge\delta}/T_{>\delta}$ let $L_a$ be the image of the weight-$\ge\delta$ step of letter $a$. It lies in $T_{\ge\delta}$ by extending the letter to a basis. For every basis $a,b,c$, the three $L$ spaces form a direct sum equal to $G$. In a splitting, the only weights summing to $\delta$ are the permutations of $(\delta,0,0)$. Each occurs with positive multiplicity by the product law. For every binary plane the three pairwise sums of the corresponding $L$ spaces coincide. In fact before taking images the step at $\delta$ of the pair flag is precisely the sum of those two singleton steps.

For completeness label one basis $A,B,C$ and write $D=A+B,E=A+C,F=B+C,H=A+B+C$ for binary labels. In $G=L_A\oplus L_B\oplus L_C$ the plane conditions and complementarity make $L_D,L_E$ graphs of isomorphisms from $L_A$ to $L_B,L_C$. Identify these three spaces by those maps. The conditions on $H$ put $L_H$ on the diagonal $(x,x,x)$, with full dimension. The plane of $H,A,F$ therefore gives $L_F=\{(0,x,x)\}$. But $L_D+L_E$ contains this space only if $2x=0$ identically, impossible. This is the ordinary Fano obstruction on a canonical quotient. Compare the quantitative rank argument for different incidences in [CP100-F](mixed-parity-and-capped-degree.md).

For a common minimum atom of mass $u$ and first jump of mass $v$, the fraction of total dimension detected here is $3u^2v$. For an equiprobable sign tensor with $b$ copies before quantile interpolation it is $3b/8^b$. This can shrink to zero. Consequently the argument rules out an exact finite repair under the stated hypotheses, leaving the general asymptotic question open. The nonvanishing limiting error in [CP101-F](seven-gaussian-flags.md) remains a stronger result for that specific family. In characteristic two the exterior algebra on the three-dimensional binary vector space, with the seven exterior ideals, still supplies the two-step exact example.
