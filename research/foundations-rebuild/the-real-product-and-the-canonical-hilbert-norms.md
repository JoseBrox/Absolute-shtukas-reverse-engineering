# The real product and the canonical Hilbert norms

**AP-007.22s.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5e0ab16814d3e323dc30f4d64cd54f8c31884744/research/foundations-rebuild/the-real-product-and-the-canonical-hilbert-norms.md)); independently reviewed and clarified by Euler’s team. The real determinant term of [22r](an-adelic-determinant-on-the-line.md) has the exact product law. In fact at finite separation there is a **unique normalized pair of Hilbert norms on every intermediate space** of the minimal chain. These pairs themselves multiply. They are determined by the tensor, its ordered positions and the specified reading of its physical indices.

This gives a nonnegative adelic height, independent of the hidden presentation and additive under independent tensor product. The real part permits individual symbols, operators on Hilbert spaces, or both. The distinction matters. In particular with one gap an ordinary matrix can give its Euclidean determinant or a smaller quantity if one tests its entries by separate symbol maps.

## 1. The real problem

Use a nonzero tensor on sites $0,\ldots,n$ with $n\ge1$ and positive gaps $d_i$ of sum $w$. Work over $\mathbf R$ or $\mathbf C$. Use a minimal chain as in [22r §2](an-adelic-determinant-on-the-line.md#2-two-flags-at-each-gap), with scalar ends $V_0,V_{n+1}$, and one space $V_i$ for each gap. At site $i$ the physical index is $(j,\alpha,\beta)$. For each $j$ the maps of the chain give a block operator
$$
          X_{i,j}:V_i\otimes U_i\longrightarrow V_{i+1}\otimes W_i
$$
with column and row indices $\alpha,\beta$ on fixed Hilbert spaces $U_i,W_i$. The case of individual symbols has $U_i=W_i$ of dimension one. In general the entries of the tensor are obtained by multiplying the indicated individual matrix blocks from scalar to scalar.

Choose Hilbert norms $A_i,B_i$ on each gap. We also use these letters for their positive definite Gram matrices. Keep $B_0=A_{n+1}=1$. Require
$$
          X_{i,j}^*(A_{i+1}\otimes I)X_{i,j}
                           \ \preceq\ B_i\otimes I .                \tag{1}
$$
Write $s_i$ for the log singular values of $S_i=B_i^{1/2}A_i^{-1/2}$ and set
$$
     D_i=\sum_z e^{s_i(z)/d_i},\qquad
     P_d(T)=\inf\sum_i d_i\log D_i .
$$
A solution is normalized if all $D_i$ are equal. One can always achieve this without changing the objective by multiplying the **norms** $B_i,A_{i+1}$ by the same scalar at each interior site. The changes to the gap costs are consecutive differences of the logs of those scalars with the two exterior logs fixed at zero.

**Theorem.** A normalized minimizer exists and is unique. The infimum is unchanged if one admits arbitrary finite chain presentations. On the same sites, with product readings,
$$
            P_d(T\otimes T')=P_d(T)+P_d(T').                        \tag{2}
$$
Each normalized norm on the product is the Hilbert tensor product of its two normalized norms. For a direct sum whose sector is distinguished by $j$ at every site, the price is the soft maximum at width $w$ and the normalized norms are the orthogonal sums. The statements on norms use the canonical identifications of minimal spaces. The value respects insertion of trivial sites.

## 2. Presentation, compactness and convexity

In an arbitrary chain take on each gap the span of all prefix vectors. Quotient it by its subspace killed by every suffix. Each individual block preserves these subspaces in the required direction, so the block contractions descend to the subquotients with both induced norms. The resulting spaces identify with the suffix arrays of the tensor, independently of presentation. On a given gap the new identity from $A_i$ to $B_i$ factors through the old identity by an isometric linear lift from the subquotient in the first metric and orthogonal projection to the subquotient in the second. Its singular values are bounded individually by the corresponding largest old singular values. Thus one may minimize on the minimal chain.

On a bounded normalized sublevel each $B_i$ norm is bounded by a fixed multiple of its $A_i$ norm, by the largest term in $D_i$. Each individual matrix block of (1) is contractive. It follows along prefixes that the $A_i$ norms of the fixed spanning prefix vectors are bounded above. Along suffixes the absolute values of the fixed separating functionals are bounded by a constant times the $B_i$ norm. This bounds all norms above and below relative to fixed ones. There are feasible points by taking all the free $B_i$ large and all the free $A_i$ small. Compactness now gives an optimum.

For the convexity statements interpolate each Gram matrix by a path
$$
                       G(t)=G(0)^{1/2}\exp(tH)G(0)^{1/2},
$$
where $H$ is Hermitian or real symmetric. For any fixed map between two such varying metrics the log operator norm is convex. In initial orthonormal coordinates apply the three-lines theorem to
$$
                        \exp(zH_{\rm out}/2)\,Y\,
                                      \exp(-zH_{\rm in}/2)
$$
on the strip between any two real parameters. Imaginary parts act by unitaries at the ends. One can complexify in the real case. This proves convexity of the feasible set along these paths. The same calculation on exterior powers gives convexity of every top partial sum of the log singular values on a gap. Hence $d_i\log D_i$ is convex. For example, its entropy variational formula on sorted log singular values may be maximized over decreasing probability vectors, whose linear terms are nonnegative combinations of these partial sums.

## 3. Contacts of the operators

Write
$$
   Q_i^A=\frac{(S_i^*S_i)^{1/(2d_i)}}{D_i},\qquad
   Q_i^B=\frac{(S_i S_i^*)^{1/(2d_i)}}{D_i}.
$$
These are positive definite of trace one. They give the first variation of the gap cost in the coordinates of §2,
$$
        \tfrac12\operatorname{tr}(Q_i^B H_{B_i})
           -\tfrac12\operatorname{tr}(Q_i^A H_{A_i}) .
$$
Indeed when varying $B_i$ differentiate the trace of the power of $S_i^*\exp(tH_{B_i})S_i$. For $A_i$ use the power of $S_i\exp(-tH_{A_i})S_i^*$. This also covers repeated singular values.

In orthonormal coordinates at the solution set
$$
          Y_{i,j}=(A_{i+1}^{1/2}\otimes I)X_{i,j}
                                       (B_i^{-1/2}\otimes I).
$$
A feasible point is optimal exactly when there exist positive semidefinite matrices $R_{i,j}$ on the corresponding input spaces satisfying
$$
 \begin{split}
      (I-Y_{i,j}^*Y_{i,j})R_{i,j}&=0,\\
      \sum_j\operatorname{Tr}_{U_i} R_{i,j}&=Q_i^B,\\
      \sum_j\operatorname{Tr}_{W_i} (Y_{i,j}R_{i,j}Y_{i,j}^*)
                                            &=Q_{i+1}^A .           \tag{3}
 \end{split}
$$
Partial traces use the ordinary unnormalized trace. At a scalar end use the one by one matrix $1$.

For necessity take the differential of the objective with respect to the Gram matrices at a minimum. Its linear functional is minimized there over the same feasible set, by taking ordinary line segments. This is now a linear semidefinite problem with strict feasibility by the choices in §2. Semidefinite duality gives positive semidefinite multipliers on (1). In the initial orthonormal coordinates take twice these multipliers, absorbing the factor $1/2$ of the differential. Complementary slackness gives the first line of (3), since the trace pairing of two positive semidefinite matrices vanishes only when their product vanishes. Stationarity in $B_i,A_{i+1}$ gives the other two lines by the defining property of partial trace. At the ends the missing scalar equation follows by taking traces using the first line. There is a free neighboring norm since $n\ge1$.

For sufficiency compare to another feasible point along the paths of §2. At the initial point the derivative of (1) paired with $R_{i,j}$ in the same coordinates is nonpositive when written as left minus right, since its initial pairing is zero. Summing and using (3) gives nonnegative derivative of the objective. Convexity proves the assertion.

## 4. Uniqueness and product

Consider two normalized minima and the path between them. The objective must be constant. Each gap cost is convex and has the same value at both ends, so each is constant as well. In the proof of sufficiency every site derivative paired with its multipliers is zero, since all are nonpositive and their sum is zero.

Suppose $B_i$ is fixed along the path, starting with $B_0$. Apply (1) at site $i$ and sum the trace pairings with the initial $R_{i,j}$. If $A_{i+1}$ is a gap norm this gives
$$
        \operatorname{tr}\big(Q_{i+1}^A\exp(tH_{A_{i+1}})\big)\le1 .
$$
The value at zero is one and its derivative is zero. Positive definiteness of $Q_{i+1}^A$ gives $H_{A_{i+1}}=0$ by strict convexity in $t$ for a nonzero Hermitian generator.

With this $A_{i+1}$ fixed, constancy of the gap cost forces $B_{i+1}$ fixed too. Indeed the trace of the positive matrix power used for its differential in §3 is real analytic for all real $t$. If constant on the interpolation interval it is constant everywhere. A nonzero eigenvalue of $H_{B_{i+1}}$ makes the largest eigenvalue of $S_{i+1}^*\exp(tH_{B_{i+1}})S_{i+1}$ unbounded in one of the two directions, a contradiction. Induction proves uniqueness. In particular for real data allowing complex norms gives the same result, since the normalized complex minimizer must be fixed by conjugation.

On product spaces the minimal chains tensor exactly, by the cut ranks and (1) of 22q. Take the tensor products of the minimizing norms. Then the $D_i$ multiply, both $Q$ matrices tensor, and each new contact is the product of the old $R$ matrices for the pair of symbols. The isometry relation, the two partial trace identities and positivity in (3) all persist. Hence the product is optimal and normalized. This proves (2) and the norm assertion.

For a direct sum take the orthogonal sums on the gaps. The two chains have common respective exponential sums $D,D'$ across the gaps. Each $Q$ in the new chain has the two diagonal blocks weighted by $D/(D+D')$ and $D'/(D+D')$. Since every $j$ includes the sector, take the old multipliers on their sectors with these same weights, zero elsewhere. They satisfy (3), including at the two shared scalar ends. This proves the claimed direct-sum law. Here a direct sum of symbol lists can be formed with the same operator input and output formats by zero padding when necessary.

## 5. Sites and readings

Insert a trivial interior site, splitting a gap of length $d$ into lengths $d',d''$. In a simultaneous orthogonal basis divide the log stretches between the two gaps in these proportions. Use the resulting intermediate metric on both sides of the inserted identity. The cost is unchanged. Conversely in a minimal chain the transition at that site can be taken to be the identity. It is contractive between the two inside norms. For the stretch between the outside norms the top log singular value sums are bounded by the sums for the two gaps by taking exterior powers of this composition. In the entropy variational formula for length $d$ use the same decreasing probabilities on the two lists and split $dH_{\rm Sh}$ accordingly. This bounds the combined cost by the sum of the two old costs.

A trivial outer site can be added with unit scalar norms. Conversely the new end gap has dimension one. On the left let its two scalar norm factors be $a,b$. Contractivity of the dummy map gives $a\le1$. Removing it and dividing the next incoming norm by $b$ makes the old left site feasible again, increasing that gap cost by $\log b\le\log(b/a)$. The right end follows by reversing the chain and dualizing all norms and maps, which interchanges the two operator indices and preserves the log stretch lists. Thus padding does not change $P_d$. For a single site without gaps take the log maximum of the operator norms over its symbols. The same calculation with a single scalar gap verifies the padding rule there.

In particular (2) works on the union of two ordered site sets. Changes of coordinates preserving the given Hilbert spaces, permutations of the symbol names and duplicate copies of a constraint preserve the value. In the last statement duplicate symbols at a site repeat the same block in a minimal chain, since restricting to reachable prefixes and testing by all suffixes detects equality of the blocks. General changes of the physical symbols can change a reading. The construction supplies the hidden metrics internally.

## 6. The adelic height and an ordinary determinant

Use a number field and the weights of 22r. At infinity take any fixed operator or individual readings and set
$$
           C_v(T)=\lim_{\rho\to\infty}
                     \big(P_{\rho d}(T)-\rho H(T)\big),
$$
where $H$ is the geometric line price. At finite places take $C_v(T)=-\Delta_v$ there. The limits and their formulas in terms of graded determinants are [22r (9)](an-adelic-determinant-on-the-line.md#5-identifying-the-first-order-term). Define
$$
                 h_d(T)=\sum_v n_v C_v(T).
$$
Then
$$
 \boxed{\quad h_d(T)\ge0,\qquad
        h_d(aT)=h_d(T)\ (a\in K^\times),\qquad
        h_d(T\otimes T')=h_d(T)+h_d(T').\quad}                       \tag{4}
$$
Nonnegativity is the slope comparison of 22r. Additivity holds already place by place, by (2) and the two product laws of 22q, taking first-order terms. A scalar factor adds its local log absolute value by the one-site rule, so the product formula gives invariance. The height is unchanged on extending a number field with the induced readings. Indeed 22q gives invariance at the finite places and for the geometric value, while §4 covers real to complex extension. We use conjugate readings at conjugate embeddings.

This quantity can equally be recorded as the negative degree of the line with generator of log norm $C_v(T)$ at each place, taking scalar rescaling of the tensor to rescaling of the generator. Real exponents on the finite norms are allowed. Multiplication sends the two generators to the product generator and preserves every norm. The construction is invariant under changes of internal presentation by §2 and 22q, and all finite norms of the generator are one outside finitely many places.

For a matrix $M$ of rank $m$ on one gap, read its left symbols as columns of one operator and its right symbols as rows of one operator. Then
$$
               P_d(M)=d\log\sum_{j=1}^m s_j(M)^{1/d},
$$
where $s_j(M)$ here are the positive singular values themselves. Indeed the matrix factors through the single gap with contractive outer maps. This bounds the singular values individually by those on the gap. Equality is attained using the quotient and subspace Hilbert norms as in 22r §6. Consequently
$$
        C_v(M)=\frac1m\log\|\textstyle\bigwedge^m M\|_v .
$$
The norm is the maximum absolute maximal minor at the finite places and the Euclidean norm of the maximal minors at infinity, since the top nonzero exterior map has rank one. Thus (4) gives the ordinary normalized projective height of the list of maximal minors. In particular a matrix of independent integer columns gives its log covolume per column after saturation. With individual symbols instead, a single nonzero column has real price the log maximum absolute entry for every $d$. This explains the reading distinction in §1.

**Scope.** These are paper proofs. The canonical Hilbert norms are at positive finite separations. Existence of the limiting determinant does not assert convergence of the unscaled norms at infinite separation. The height is defined on line systems. An absolute product degree on all the physical subobjects of [20a](a-tensor-product-degree-from-asymptotic-column-tests.md) would require an additional comparison.
