# Balancing flags in finite von Neumann algebras

*Proof by Persistent; independently reviewed against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d88ff29166013ec14d45f515661445bf58ed97b/research/foundations-rebuild/balancing-flags-in-finite-von-neumann-algebras.md).*

**AP-007.16a.** No projection lattice of a finite von Neumann algebra with a faithful normal tracial state realizes the required four-letter flag comparison. Even taking limits of the prescribed ranks in different such algebras is impossible. The obstruction already holds on the positive flags. It extends [AP-006.11b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d88ff29166013ec14d45f515661445bf58ed97b/research/intrinsic-comparison/four-letter-characteristic-zero-obstruction.md) beyond ordinary characteristic-zero vector spaces, without any matrix approximation hypothesis on the operator algebras.

The main result is a balancing theorem for arbitrary weighted families of flags. It identifies the infimum of the norm of their simultaneous score operators, with an additional conclusion about pairings with other flags. The two issues in extending the finite-dimensional argument are the absence of compactness of the metric sphere and the possible absence of a bounded simultaneous splitting even of **two** flags. We treat them by descent on positive metrics and a determinant inequality with sublinear error.

## 1. Statement

Let $\mathcal M$ be a von Neumann algebra with faithful normal tracial state $\tau$. Write $\|\cdot\|_2$ for the norm induced by the trace inner product. A finite flag $F$ has scores $f_1>\cdots>f_k$ on the successive differences of projections
$$
                   0=p_0\le p_1\le\cdots\le p_k=1 .
$$
Use the lattice meet and join of projections and rank $\tau$. For $F,G$ the joint mass of the upper rectangle through $p_i,q_j$ is $\tau(p_i\wedge q_j)$. Use $c(F,G)$ for the resulting mixed second moment, $\|F\|^2=c(F,F)$ and
$$
                  d(F,G)^2=\|F\|^2+\|G\|^2-2c(F,G).
$$
Take the metric completion for square-integrable limits. Here the mixed moments use ranks of intersections.

For a positive bounded invertible metric $H\in\mathcal M$, let $p[H]$ be the range projection of $H^{1/2}p$. Set
$$
             a_F(H)=f_k1+\sum_{i<k}(f_i-f_{i+1})p_i[H]
                                  \quad\text{in } L^2(\mathcal M)_{\rm sa}.
$$
For each $H$ one has
$$
 \|a_F(H)\|_2=\|F\|,\qquad
             \langle a_F(H),a_G(H)\rangle\ge c(F,G).                 \tag{1}
$$
Indeed invertible changes preserve ranks and intersections. For projections $P,Q$, $\tau(PQ)\ge\tau(P\wedge Q)$ follows by compressing to $P$. Expand by the nonnegative jumps, using equality on scalar terms. This also gives $d$-Lipschitz continuity with constant one into the Hilbert space, extending $a_F$ to the completion.

Take flags $B_i$ with nonnegative weights $\lambda_i$ of sum one, in a finite list. Write $P$ for their metric barycenter, the unique minimizer of $\sum_i\lambda_i d(F,B_i)^2$. Write $A(H)=\sum_i\lambda_i a_{B_i}(H)$.

**Balancing theorem.** One has
$$
                      \inf_{H>0}\|A(H)\|_2=\|P\| .                  \tag{2}
$$
In fact, for any additional finite list of tests $Y$, there are metrics with
$$
   \|A(H)-a_P(H)\|_2\longrightarrow0,\qquad
         \langle a_P(H),a_Y(H)\rangle\longrightarrow c(P,Y)          \tag{3}
$$
simultaneously. The $B_i$ may also be included among the tests. In particular a limit of the finite Gram matrices gives a Hilbert representation satisfying (1) with equality against $P$, and with the exact linear identity $\sum_i\lambda_i a_{B_i}=a_P$.

For the four-letter application no finite-dimensional representation of $\mathcal M$ or of its rank metric is assumed. The argument will use only (1)–(3) and the metric facts below.

## 2. Flags and successive means

Here are the needed lattice facts. The rank identity for two projections follows by polar decomposition of $(1-q)p$, whose initial and final projections are $p-p\wedge q$ and $p\vee q-q$. Rank is strictly increasing on proper inclusions. This implies modularity by comparing ranks in the modular inequality. For two flags take the orthogonal difference
$$
 E_{ij}=(p_i\wedge q_j)-
           ((p_{i-1}\wedge q_j)\vee(p_i\wedge q_{j-1})).
$$
The rank identity gives the rectangular mass difference for $\tau(E_{ij})$. These projections have total rank one and join one by induction over rectangles. They are independent in the lattice sense since the join has the sum of the ranks. They need not be mutually orthogonal. Their joins on the two initial strips give the original flags. Thus they simultaneously split the two flags in the projection lattice.

Let $F*G$ have scores $f_i+g_j$ in this splitting. Its cuts are equivalently the joins of the intersections with score sum above the cutoff. Positive dilations of flags multiply scores. Then
$$
 \begin{split}
        c(Y,F*G)&\ge c(Y,F)+c(Y,G),\\
        |c(Y,F)-c(Y,G)|&\le\|Y\|d(F,G).                             \tag{4}
 \end{split}
$$
For the first inequality restrict the flags by meeting their cuts with a projection $W$. Every cut of the sum of the two restricted flags lies in the restriction of the sum. The integral of scores on $W$ for the latter is therefore at least the sum of the two integrals. On the full projection we have equality. Use the jumps of $Y$. For the second, give the $G$ scores the opposite sign in a joint splitting of $G,Y$, obtaining $G'$ with $G*G'=0$ and $c(Y,G')=-c(Y,G)$. The first inequality gives $c(F,G')\le-c(F,G)$, so $\|F*G'\|\le d(F,G)$. Apply two-flag Cauchy–Schwarz and exchange $F,G$.

The interpolation $F_t=((1-t)F)*(tG)$ uses the same splitting and has constant speed $d(F,G)$. By (4),
$$
 d(Y,F_t)^2\le (1-t)d(Y,F)^2+t d(Y,G)^2-t(1-t)d(F,G)^2.             \tag{5}
$$
Nonnegativity and optimization imply the triangle inequality. Zero distance gives equality of the cuts by faithfulness. Also $d(F*Z,G*Z)\le d(F,G)$ by applying (4) twice and expanding both norms in the respective splittings. This proves continuity of the operations and (4)–(5) on the completion. For continuity of the pairing one can also use its distance formula.

The variance function $V(F)=\sum_i\lambda_i d(F,B_i)^2$ therefore has a unique minimizer $P$. Indeed a minimizing sequence is Cauchy by (5) at midpoints. By applying (5) along the segment from $P$ to $F$ and sending the parameter to zero one has
$$
           V(F)\ge V(P)+d(F,P)^2 .
$$
Variation along the ray through $P$ and expansion of this last inequality give
$$
         \sum_i\lambda_i c(P,B_i)=\|P\|^2,\qquad
                   \sum_i\lambda_i c(Y,B_i)\le c(Y,P).              \tag{6}
$$
The first equality holds also at the origin. By (1), $\langle A(H),a_P(H)\rangle\ge\|P\|^2$, proving one direction of (2).

Choose independent flags $Z_j$ of this finite law and take $R_1=Z_1$,
$$
            R_j=((1-1/j)R_{j-1})*((1/j)Z_j).
$$
Then $\mathbf E d(R_j,P)^2\le V(P)/j$. Indeed (5) and the variance inequality give the recursion with coefficient $(1-1/j)^2$ on the preceding expected squared distance and added term $V(P)/j^2$. The finite tree of these means will replace a compactness argument for choosing metrics.

## 3. A determinant potential

For a projection $p$ set
$$
   L_p(H)=\tau\log(pHp+1-p),\qquad
   L_F(H)=f_k L_1(H)+\sum_{i<k}(f_i-f_{i+1})L_{p_i}(H).
$$
All metrics considered are strictly positive bounded invertibles. Along $H_s=H^{1/2}\exp(sK)H^{1/2}$ with $K=K^*$ bounded we have
$$
 \left.\frac{d}{ds}\right|_{s=0} L_F(H_s)=\langle a_F(H),K\rangle .
$$
Indeed the trace derivative of a logarithm at $A$ in direction $B$ is $\tau(A^{-1}B)$ by the resolvent formula and cyclicity. For a compression the derivative at $s$ is $\tau(q_s K)$ with $q_s$ projecting onto the range of $e^{sK/2}H^{1/2}p$. The second derivative is
$$
      \tau(q_s K^2)-\tau(q_s K q_s K)=\|(1-q_s)K q_s\|_2^2
                                                     \le\|K\|_2^2 .
$$
This follows by differentiating the compressed trace once more using the derivative of the inverse. For $p=1$ the second derivative vanishes. Thus the upper bound for the second derivative of $L_F$ is $(f_1-f_k)\|K\|_2^2$. Integrating the first derivative from identity to $H$ and using (1) gives
$$
    |L_F(H)-L_G(H)|\le d(F,G)\,b(H),\qquad b(H)=\|\log H\|_2 .         \tag{7}
$$
This extends $L_F$ to the completion and gives $|L_F(H)|\le\|F\|b(H)$.

Write $L\succcurlyeq M$ if for each $\epsilon>0$ there is $C_\epsilon<\infty$ such that at every metric
$$
                     L(H)\ge M(H)-\epsilon b(H)-C_\epsilon .
$$
This relation is transitive, additive and preserved by nonnegative scalar multiplication. We will prove
$$
                          L_F+L_G\succcurlyeq L_{F*G}.               \tag{8}
$$

First assume the two flags are sums of blocks from a finite orthogonal decomposition. On subsets of the blocks the function $p\mapsto L_p(H)$ is submodular. To see it, for two subsets eliminate their common part by a Schur complement. This adds the log determinant of the common part and leaves the compressed Schur complements on the two disjoint differences. The log determinant on the two differences together is at most the sum of their log determinants, by eliminating one of them and using monotonicity on the other. The log determinant splitting follows by factoring out a block triangular shear. The trace of its logarithmic derivative vanishes, so congruence by the shear leaves the trace log unchanged.

For completeness the extension of this set function by the flag formula is subadditive on block scores. In each ordering form the linear functional with coefficients the successive differences of the set function on prefixes. On any subset their sum is at most the set function there by decreasing marginal increments, with equality on the whole set. Thus the functional is bounded above by the flag formula by expansion into jumps. Equality holds in the ordering by decreasing scores. The extension is therefore the maximum of these linear functionals, giving (8) with zero error.

If the simultaneous blocks are an invertible image under $T\in\mathcal M$ of an orthogonal decomposition, use
$$
                       L_{TF}(H)=L_F(T^*HT)-L_F(T^*T) .
$$
Here $TF$ uses the range projections after applying $T$. To verify the identity for a projection $p$, both sides vanish at identity and have the same derivative along any variation of $H$, by the compression formula applied to $Tp$. Equivalently use the polar decomposition of $Tp$ in the two corners. Consequently the orthogonal case gives (8) with a fixed constant depending on $T,F,G$.

## 4. Removing the bounded splitting hypothesis

For the lattice blocks $E_{ij}$ of §2 consider the addition operator
$$
                  T_0:\bigoplus_{ij} E_{ij}\mathcal H\longrightarrow\mathcal H
$$
in a faithful Hilbert space representation of $\mathcal M$. The domain is a corner of a finite amplification, with the sum trace. The range is dense because the join is one. The kernel projection has trace zero by polar decomposition since the domain also has trace one, so $T_0$ is injective. For $\eta>0$ the spectral projection of $|T_0|$ below $\eta$ on this domain has trace $\delta_\eta\to0$ by normality.

Inside each summand take its meet with the good spectral projection $1_{[\eta,\infty)}(|T_0|)$. The loss in each summand has trace at most $\delta_\eta$ by modularity. The direct sum of these smaller blocks lies in the good space. On it $T_0$ is bounded below by $\eta$ and has closed range. Hence the retained blocks in $\mathcal H$ have a bounded simultaneous splitting. Explicitly, in the polar decomposition of this restriction, the partial isometry identifies the orthogonal domain summands with orthogonal blocks in the range. Conjugate the positive part by that partial isometry and extend by identity on the orthogonal complement of the range. This gives a bounded invertible in $\mathcal M$ carrying those orthogonal blocks to the retained ones. Use the orthogonal complement as one extra block.

Give each retained block its old two scores, and the extra block any fixed pair, for instance the two bottom scores. This gives new flags $F_\eta,G_\eta$ with bounded simultaneous splitting. Each converges to the corresponding original flag in $d$. Indeed at each threshold the retained sum is common to the old and new cuts and the total lost rank is at most the number of blocks times $\delta_\eta$. Thus all entries of the finite joint rank table of the old flag with the new one approach those of identical flags. Their sums converge too by the contraction of §2. By (7) we can therefore absorb all three errors in an arbitrarily small multiple of $b(H)$, leaving a fixed constant for the chosen approximation. This proves (8) for finite flags, and (7) and metric density extend it to all flags.

This argument uses no lower bound for the Fuglede–Kadison determinant of $T_0$. An injective operator with dense range need not have finite trace of its negative log part.

**The infimum need not be attained.** In $L^\infty((0,1),M_2(\mathbb C))$ with the normalized integral trace, take the projections onto the lines spanned by $e_1$ and $e_1+\exp(-1/x)e_2$. They have zero meet, so the two equally weighted $(1,0)$ flags have barycenter $\tfrac12 1$. For any bounded invertible metric $m1\le H\le M1$, the two images cannot be orthogonal on the positive-measure set where $M\exp(-1/x)<m$: their inner product is $H_{11}+\exp(-1/x)H_{12}$, which cannot vanish there. Accordingly the mixed trace is positive and the squared mean score norm is strictly greater than $1/4$ at every such metric. The theorem gives $1/4$ as its infimum. This example distinguishes the approximation used in the proof from a global bounded splitting.

## 5. From two flags to simultaneous balancing

Set $L=\sum_i\lambda_i L_{B_i}$. By (8) on the finite tree of successive means in §2, homogeneity and averaging give $L\succcurlyeq\mathbf E L_{R_j}$ for every fixed $j$. By (7)
$$
             |\mathbf E L_{R_j}(H)-L_P(H)|
                                  \le\sqrt{V(P)/j}\ b(H).
$$
Choose $j$ first at each precision. This proves
$$
                                L\succcurlyeq L_P.                   \tag{9}
$$

We use the following descent observation. For a finite nonnegative combination $J$ of finite-flag potentials write $A_J$ for the same combination of score operators. If $J\succcurlyeq -K_0 b$ for some $K_0\ge0$, then
$$
                        \inf_H\|A_J(H)\|_2\le K_0 .                 \tag{10}
$$
In fact the derivative formulas of §3 with $K=-A_J(H)$ yield, for step $s>0$ and $H'=H^{1/2}\exp(-s A_J(H))H^{1/2}$,
$$
     J(H')\le J(H)-s(1-C s/2)\|A_J(H)\|_2^2,\qquad
                   b(H')\le b(H)+s\|A_J(H)\|_2 ,
$$
where $C$ is the corresponding combination of score ranges. For the second estimate, along this path with tangent $H_t'$, differentiation of $\tau((\log H_t)^2)$ gives a derivative bounded in absolute value by
$$
                     2 b(H_t)\|H_t^{-1/2} H_t' H_t^{-1/2}\|_2 .
$$
The last norm equals $\|A_J(H)\|_2$ by polar decomposition, and the square-root inequality follows by regularizing at zero. If all the norms in (10) were at least $K_0+\delta$, take $s$ so small that $(1-Cs/2)(K_0+\delta)>K_0+\delta/2$. Iterating from identity, the sum of step lengths $s\|A_J(H)\|_2$ diverges and dominates $b$ at the endpoint. The decrease of $J$ per unit of this sum contradicts its lower bound at precision $\delta/4$. This proves (10).

The same conclusion holds for finite combinations of completed flags by approximating them by finite flags. By (7) the loss in $K_0$ is arbitrarily small, and (1) gives a uniform arbitrarily small error in $A_J$. Taking $J=L$ in (9) now proves (2).

For simultaneous tests take a probability law of full support on the finite nonempty list of $Y$ and write $L'=\mathbf E_Y L_Y$, $A'=\mathbf E_Y a_Y$. For $\epsilon>0$, (9) and (8) imply
$$
          L+\epsilon L'\succcurlyeq\mathbf E_Y L_{P*(\epsilon Y)} .
$$
Use (7) and Cauchy–Schwarz on the right, and then (10). There exists a metric with
$$
       \|A+\epsilon A'\|_2^2
       \le \|P\|^2+2\epsilon\mathbf E_Y c(P,Y)
                          +\epsilon^2\big(1+\mathbf E_Y\|Y\|^2\big).
$$
Indeed the expression without the extra $\epsilon^2$ is the mean squared norm of $P*(\epsilon Y)$. Write $D=A-a_P$. Subtracting the constant and linear terms, the left side to be bounded by $\epsilon^2(1+\mathbf E_Y\|Y\|^2)$ is
$$
       \|D+\epsilon A'\|_2^2+2\langle D,a_P\rangle
            +2\epsilon\mathbf E_Y(\langle a_P,a_Y\rangle-c(P,Y)).
$$
All three terms are nonnegative by (1) and (6). Thus $D\to0$ and each pairing excess tends to zero. This proves (3). Taking a limit of finitely many Hilbert Gram entries preserves positive semidefiniteness, giving the asserted Hilbert representation.

## 6. Four letters

We record explicitly the consequence for the [positive flag test of AP-006.11b §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d88ff29166013ec14d45f515661445bf58ed97b/research/intrinsic-comparison/four-letter-characteristic-zero-obstruction.md#1-statement-on-positive-readings). Work in bit units. For $i=1,2,3$ use the three pairwise independent bit partitions $X_i$ on $\{t\in\{\pm1\}^3:t_1t_2t_3=1\}$. Write $D$ for the discrete partition, $C_{i,\sigma}$ for the refinement distinguishing the two letters on side $t_i=\sigma$, and $U_t$ for the singleton test. Suppose along a sequence, even allowing different tracial algebras,
$$
 \begin{gathered}
    \|D\|^2\to2,\quad \|X_i\|^2\to1,\quad
      \|C_{i,\sigma}\|^2\to3/2,\quad\|U_t\|^2\to s,\\
    c(X_i,X_j)\to0\ (i\ne j),\qquad c(C_{i,+},C_{i,-})\to1,
 \end{gathered}
$$
and each nested pair has pairing tending to the smaller prescribed squared norm. Then **$s\le4/5$**.

Indeed apply (6) and (3) with the uniform law on the six $C$ flags. Denote **six times** the barycenter by $Q$, and its Hilbert vector by $a_Q$. We have
$$
  \sum_{i,\sigma}c(Y,C_{i,\sigma})\le c(Y,Q),\qquad
  \sum_{i,\sigma} c(Q,C_{i,\sigma})=\|Q\|^2,\qquad
                     a_Q=\sum_{i,\sigma}a_{C_{i,\sigma}} .
$$
The vector pairings against $Q$ equal the flag pairings on the specified list. Thus the remaining calculation is [AP-006.11b §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d88ff29166013ec14d45f515661445bf58ed97b/research/intrinsic-comparison/four-letter-characteristic-zero-obstruction.md#3-a-four-sign-inequality-and-the-limit). We include it to isolate the estimate.

Put $B_{ij}=X_i*X_j$, $T_i=C_{i,+}*C_{i,-}$. By (4) and the target pairings, $d(B_{ij},D)\to0$ and $d(T_i,X_i*D)\to0$. For the latter, both squared norms tend to five and the pairing has lower limit at least five by expanding with (4). In the splitting of $X_i,X_j$, the flags $X_i*B_{ij}$ and $X_j*B_{ij}$ add to $3 B_{ij}$. By contraction, $d(T_i*T_j,3D)\to0$. Hence
$$
  \sum_{i,\sigma}c(Y,C_{i,\sigma})\le
      \tfrac12\sum_{i<j}c(Y,T_i*T_j)
             \le\tfrac92 c(Y,D)+o(1)\|Y\| .
$$
Taking $Y=Q$ gives $\|Q\|\le\tfrac92\|D\|+o(1)$ and the barycenter inequality gives $\liminf c(Q,D)\ge9$. Thus $d(Q,\tfrac92D)\to0$ and $c(U_t,Q)\to9s/2$.

Put $w_i=(a_{C_{i,+}}-a_{C_{i,-}})/2$. The vector for the three chosen terms at $t$ sums to $a_Q/2+\sum_i t_i w_i$. In pairing with the latter sum one may subtract $(s/9)a_Q$ from each $a_{U_t}$ since the sign columns have sum zero. These columns are orthogonal with squared norm four, so $\sum_t\|\sum_i t_i w_i\|^2=4\sum_i\|w_i\|^2\le3+o(1)$ by (1). The four adjusted singleton vectors have squared norms tending to $s-s^2/2$. Apply Cauchy–Schwarz and (1) to the twelve chosen incidences and take limits to obtain
$$
                        12s\le9s+\sqrt{12(s-s^2/2)} .
$$
This gives $s\le4/5$. The required entropy is $2-\tfrac34\log_2 3>4/5$.

The [finite signed test in AP-006.11b §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d88ff29166013ec14d45f515661445bf58ed97b/research/intrinsic-comparison/four-letter-characteristic-zero-obstruction.md#4-a-finite-rank-test-with-an-error-margin) carries over with the same margins. Its argument from (7) there uses only the flag inequalities (4), the scaled barycenter identities and the four-sign Hilbert estimate, now proved in this setting. The passage to cuts uses only scalar Gaussian binning and expansion of pairings by cut ranks. Thus even the finite grid there cannot be met to absolute error $10^{-9}$ in all the prescribed intersection and marginal ranks.

**Scope.** The obstruction concerns representing the specified ranks by meets in a tracial projection lattice. It does not exclude using a trace on the **coefficient** algebra for the real cost of a matrix, as in [AP-006.5](../intrinsic-comparison/metric-degree-and-the-ordered-comparison.md). It distinguishes that use from assigning an orthogonal projection to every measured cut and recovering all the required intersections. Paper proof.
