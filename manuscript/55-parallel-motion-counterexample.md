# 55 — A counterexample to blanket positivity of the reduced logarithmic tangent bundle

**Status:** unconditional counterexample to the proposed sublinear lower bound on *all* quotient slopes of the higher-rank motion lattice. Even its total degree can be negative by a linear multiple of the configuration height. Exact finite image and determinant calculations, and explicit bounds for the surviving forgetful comparisons. This is NOT a counterexample to abc, GP or any stated announced inequality. Tracks F0.5c/F0.6. Independent review pending. Uses only GM1–3 and elementary arithmetic and Hermitian linear algebra.

## PQ1. A genuine negatively graded quotient, not just a flag kernel

Let $N\ge2$ be an even integer, and take the four distinct finite marks
$$a=(0,1,N,N+1)$$
and the distinguished mark infinity over $\mathbb Q$. Keep the precise motion lattice $T_{\rm mot}=L/\mathbb Z x$ and the Hermitian metric of GM1. The common difference ideal is $\mathbb Z$ because one difference is 1. Put $q_N=N/\operatorname{rad}(N)$.

Use the linear functional on motions
$$\ell(y)=(y_4-y_3)-(y_2-y_1).$$
It annihilates translation and the Euler vector $x$, since the two indicated original differences are both 1. Thus it induces a nonzero rational map from the generic motion quotient onto $\mathbb Q$. Its image lattice $Q=\ell(T_{\rm mot})$ is equipped with the induced quotient metric, not an arbitrary metric on a chosen frame.

**Theorem PQ1.**
$$
Q=q_N\mathbb Z,\qquad
\widehat{\deg}Q=-\log q_N+\log\|\ell\|_\infty,\qquad
\|\ell\|_\infty\le\sqrt2 .
$$
In particular for $N=2^k$ the minimum quotient slope of the rank-two motion lattice satisfies
$$
\boxed{\mu_{\min}(T_{\rm mot})\le -(k-1)\log2+\tfrac12\log2.}
$$

**Proof.** The defining edge constraints in GM1 say that each motion difference $y_i-y_j$ lies in $(|a_i-a_j|/\operatorname{rad}|a_i-a_j|)\mathbb Z$. The two edges of length $N$ give
$$
\ell(y)=(y_4-y_2)-(y_3-y_1)\in q_N\mathbb Z .
$$
The local image is exactly this ideal. At a prime dividing $N$, write $e=v_p(N)$. The only nontrivial local edge conditions are on those two edges. Setting $y_3=p^{e-1}$ and every other $y_i=0$ gives a valid motion and $\ell=-p^{e-1}$. At a prime not dividing $N$, there is at most one edge of nonunit length: the edges of length $N-1$ and $N+1$ cannot both have positive valuation at an odd prime, and the prime 2 divides $N$. Choose a vertex outside that edge and give it velocity 1, all others 0. This respects the local constraints and gives $\ell=\pm1$. The argument also covers good primes. Equality of full rank-one lattices follows from their localizations; it does not require the separate motions at each prime to be globally compatible choices.

At infinity the functional is the difference of two of the logarithmic edge evaluations in GM1, since both edge lengths are 1. Cauchy–Schwarz bounds its norm by $\sqrt2$ before quotienting by the Euler motion. The norm is unchanged when passing to that orthogonal quotient because it annihilates the Euler motion. The induced quotient norm in the rational frame 1 of $Q$ is therefore $1/\|\ell\|_\infty$. Its primitive generator has norm $q_N/\|\ell\|_\infty$, giving the degree formula. The quotient is an actual torsion-free integral quotient by definition of the image lattice; negative degree cannot be dismissed as negativity of a subline. Tensoring by the inverse different does nothing over $\mathbb Q$. ∎

The archimedean norm is of constant order, independently of $N$. For example take $y=(0,-1/2,0,1/2)$, with $\ell(y)=1$. Its squared norm before the Euler quotient is
$$
\tfrac12+\tfrac{1}{4(N+1)^2}+\tfrac{1}{4(N-1)^2}+\tfrac{1}{N^2}
\le\tfrac32 .
$$
Consequently $\widehat{\deg}Q=-\log q_N+O(1)$.

The distinguished cotangent height is $\log(N+1)+O(1)$, by the difference-height comparison DSR3, since the integral difference vector is primitive and has maximum $N+1$. Also $h_{\rm tree,2}=3\log N+O(1)$, as shown below. Hence the counterexample excludes any uniform $-\varepsilon h-C_\varepsilon$ lower bound on all quotient slopes for every $\varepsilon>0$, whether $h$ denotes that cotangent height, the tree height, or any of the fixed comparable ample height benchmarks. This is a fixed-rank rational family; changing the auxiliary field degree cannot rescue the assertion.

## PQ2. Even the determinant has a linear deficit

For the same configuration the level-one collision ranks are 2 at $p\mid N$ and 1 at $p\mid (N-1)(N+1)$, zero otherwise. The maximal sum of full edge valuations on a spanning tree is
$$2v_p(N)+v_p(N-1)+v_p(N+1).$$
Indeed at $p\mid N$ the two disjoint edges of length $N$ can both be included; at each other bad prime there is just one positive-weight edge. Thus, writing $H=h_{\rm tree,2}$,
$$
\begin{aligned}
r_{\rm tree}&=2\log\operatorname{rad}(N)+\log\operatorname{rad}((N-1)(N+1)),\\
H&=2\log N+\log(N^2-1)
 +\tfrac12\log\sum_{\mathcal S}|w_{\mathcal S}|^{-2}.
\end{aligned}
$$
There is a tree with the two edges of length 1 and one of length $N$. Conversely every spanning tree must contain at least one edge joining the two unit pairs, of length at least $N-1$, and all differences have absolute value at least one. There are sixteen trees. Therefore the infinite term is between $-\log N$ and $\log4-\log(N-1)$, and $H=3\log N+O(1)$ as asserted.

By GM3 we obtain the unconditional upper bound
$$
\boxed{\widehat{\deg}T_{\rm mot}
\le -\log N+2\log\operatorname{rad}(N)+\tfrac12\log6.}
$$
In particular the total degree at $N=2^k$ tends to minus infinity linearly in the height. The defect is not solely a choice of a bad filtration or an unbalanced positive-versus-negative slope decomposition. It persists under averaging slopes, since the rank is two. It persists if the fixed Hermitian metric is replaced by any other smooth positive metric on the same compact stable logarithmic bundle: the determinant change is bounded on compact complex moduli.

This rules out a blanket almost-nonnegative determinant estimate for this higher-rank target as well. The genus-zero case with three omitted points (rank one) is unchanged and remains the abc-equivalent problem. The original distinguished cotangent inequality does not ask for this stronger log-canonical determinant or every motion quotient; there is no contradiction to it.

## PQ3. Parallel families and the role of the extra relation

More generally take $r\ge2$ unit pairs $(jN,jN+1)$, $0\le j<r$, with the distinguished mark infinity. The map to $\mathbb Q^{r-1}$ given by the unit-pair velocity differences relative to pair 0 annihilates translation and Euler and is generically onto. Every coordinate of its image lattice is divisible by $q_N$, from the two same-offset edges connecting the pair to pair 0. Its Euclidean operator norm in the GM1 metric is at most $\sqrt r$: the difference map $\mathbb R^r\to\mathbb R^{r-1}$, $(u_j)\mapsto(u_j-u_0)_{j\ge1}$, has squared largest singular value $r$; restricting to the unit-pair evaluations has norm at most one. The induced quotient metric is bounded below by the Euclidean metric divided by $\sqrt r$, so its normalized degree per rank is at most
$$-\log q_N+\tfrac12\log r.$$
We need no exact image formula at other primes for this upper bound. This exhibits higher-rank negative quotients on the same simple family.

The cause is a genuinely simultaneous extra relation: the equality of several short intervals imposes a linear functional annihilating the Euler vector, while finite collisions at primes of the long separation force deep divisibility of that functional's values. Reduced modification removes only one local layer. The two effects are not controlled by merely replacing fixed algebraic comparison maps with the intrinsic motion bundle. On this family the normal motion to the relation of equal intervals is expensive; the arithmetic inequality for the actual marked curve does not require controlling that normal quotient.

## PQ4. A selective quotient comparison which is not refuted

For a fixed subset $S$ of $j\ge3$ finite labels, let $P_S$ denote the actual image of the full reduced motion lattice under restriction and quotient by translation and Euler. The finite-place argument of LT4 applies to any subset, by ordering it first. In particular $P_S$ contains its own reduced lattice $T_S$. When the subset lies in one full root class, its image is the full log tangent lattice enlarged by one layer; otherwise its image equals $T_S$.

There is also a uniform **explicit** comparison of the two archimedean metrics, independent of all collisions. Let $M=\binom m2$. For a given subset motion choose a representative realizing its orthogonal quotient norm (subtract an optimal Euler vector). Extend the representative one point at a time: assign a newly added point the velocity of its nearest already included point, say $a_{i_0}$. Then for every included $a_l$,
$$|a_{i_0}-a_l|\le2|a_i-a_l|,$$
by the triangle inequality and the nearest-point choice. Thus the maximum modulus of the new logarithmic velocity evaluations increases by at most a factor two at each addition. The full Euclidean edge norm of the resulting representative is bounded by $2^{m-j}\sqrt M$ times the original subset quotient norm. Minimizing over all extensions gives
$$
\boxed{\|u\|_{T_S}\le \|u\|_{P_S}\le2^{m-j}\sqrt M\,\|u\|_{T_S}.}
$$
The first inequality is restriction of the sum of squares followed by quotient minimization. The argument is valid over the reals or complexes and does not assume that the full or subset configuration is in a fixed compact coordinate chart.

In particular for $j=3$, $P_S$ is a rank-one quotient, and its degree (also after tensoring by the inverse different over a number field) is at least the degree of the genuine rank-one three-point object minus $(m-3)\log2+\frac12\log M$. Thus bounded-degree number-field abc would supply almost-nonnegative bounds for these particular forgetful quotients, with explicit metric comparison loss. It would NOT supply the false blanket estimate of PQ1–2. In the actual four-point example the negative quotient is not a three-mark forgetful map.

This is a sound replacement *test class*, not a proof of GP for arbitrary configurations. In particular it does not establish that the full difference height is controlled by one of the triangle heights. The existing collision-weighted and fixed-family transfers have their own hypotheses (Chapters 46 and 52).

## Verification and corrected research objective

The companion [check_parallel_motion.py](../computations/check_parallel_motion.py) was executed in exact integer and Fraction arithmetic. It checked 212 configurations (integers $2\le N\le200$ and powers of two through $2^{20}$), 1,084 local image/tree/collision-rank cases, and exact Gram determinant and dual-norm inequalities for every configuration. In the odd-$N$ tests the collision rank at 2 is 2 rather than 1; the determinant/conductor formula in PQ2 is intentionally stated for even $N$. This exception was detected and included in the test. The tests corroborate the explicit proofs and are not an asymptotic computation.

The former proposed uniform higher-rank minimum quotient-slope and determinant lower bounds for the *whole* $T_{\rm mot}$ must be abandoned. Chapters 51 and 53 remain valid geometric and lattice identifications, but their suggested blanket lower-slope route is not a viable theorem. A new comparison should target the rank-one cotangent geometry required by GP, or a separately justified class of quotients or arithmetic-dependent coupled objects that excludes the expensive normal motions. In rank one the missing sharp bound is still precisely the abc problem. Neither it nor full GP nor the spectral cornerstone has been proved.
