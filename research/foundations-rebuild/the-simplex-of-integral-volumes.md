# The simplex of integral volumes

**AP-007.17g.** The nonempty space of volumes on any countable integral diagram as in [AP-007.17e §1](scalar-rigidity-at-extreme-integral-volumes.md#1-integral-diagrams-and-the-theorem) is a Bauer simplex. This means its extreme points form a compact set and every volume is the average of a **unique probability** on them. At each extreme volume the relative heights of products are independent sums. The two-cylinder maximum law also holds. Both assertions apply to the real extension, including equations and witnesses. At a general volume they hold conditionally, using the same extreme point on the two supports.

Thus the integral product and the ordinary normalized volume identities already force a component law. There is no assumption of independence, real duality, an ambient probability space or concentration of powers in this theorem. We prove it by differentiating the volume geometry through its squared-distance pairing and using extremality.

## 1. The mixed term

Use the real extension of [AP-007.17a](continuous-volumes-from-integer-shifts.md) with the product of [17f](interchange-from-integral-products-alone.md). Write $V$ for total volume, $v$ for volume per row and $O^a$ for the unit in $a$ rows. For $P=(E,A)$ write $c(P)=v(A)-v(E)$ and let $\xi_P$ be the probability law specified by
$$
                v(E+A[-s])-v(E)=\mathbb E(\xi_P-s)_+ .
$$
Here and below a variable can also denote its law. The metric $d$ with $d(E,A)^2=\mathbb E\xi_P^2$ satisfies the midpoint inequality by [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting). All finite presentations are bounded between scalar shifts of the unit.

For $Q=(F,B)$ on a disjoint support put
$$
       b(P,Q)=\tfrac12\big(d(E\otimes F,A\otimes B)^2
                              -d(E,A)^2-d(F,B)^2\big).
$$
Use fresh disjoint copies wherever needed. We recall the following properties from [AP-007.5b §3](convolution-for-arbitrary-linear-systems.md#3-the-projection-formula-for-the-mixed-term). For products of pairs, $b$ adds separately under products in either variable. It changes sign on reversing either pair. If $P_1,P_2$ are the projected and vertical pairs for a coordinate projection, with arities $a_1,a_2$ and $a=a_1+a_2$, then
$$
                      a b(P,Q)=a_1b(P_1,Q)+a_2b(P_2,Q).              \tag{1}
$$
These steps use the product identities from 17f. To recall why, products of segments are segments by the joins-of-meets interpolation and equality of volumes. The metric on a finite box of segments then comes from a Euclidean seminorm by joint convexity and the midpoint inequality. Expanding its square on disjoint factors gives the first two rules. Projection decreases the arity-weighted square after summing the projected and vertical squares, by the inclusion on vertical kernels of joins and integration of both gains. Apply this inequality to $P$ times $n$ copies of $Q$. The internal terms of the copies cancel, the linear terms give (1) in one direction, and reversing $Q$ gives the other direction. No concentration estimate occurs in these steps.

We also need a cocycle identity for **successive changes on a single support**:
$$
               b((E,A),Q)=b((E,L),Q)+b((L,A),Q).                     \tag{2}
$$
Indeed the alternating difference of four squares $d(U_i,W_j)^2$, $i,j\in\{0,1\}$, has absolute value at most $d(U_0,U_1)^2+d(W_0,W_1)^2$ by the two quadrilateral inequalities. Take $U_i$ to be $E,L$ times $F^{\otimes n}$, and $W_j$ to be $A,L$ times $B^{\otimes n}$. The bound is independent of $n$ by separate isometry. Expand the four squares. The common square from the $n$ copies cancels, leaving a bounded term and $2n$ times the difference in (2). This proves (2). Symmetry gives the same rule in the other variable.

## 2. Extremality forces the mixed term

For $E\subseteq A$ and $F\subseteq B$ we have $b(P,Q)\ge0$. Indeed on any nested triple $L_0\subseteq L_1\subseteq L_2$,
$$
                 d(L_0,L_2)^2\ge d(L_0,L_1)^2+d(L_1,L_2)^2.
$$
For each $s\ge0$, the gain of replacing $L_1[-s]$ by $L_2[-s]$ in the join with $L_0$ is at least the gain in the join with $L_1$, by modularity. Integrate and use that the opposite tails vanish. Apply this to the product with middle object $A\otimes F$. For a scalar change the formula is exact:
$$
                     b(P,(F,F[t]))=t c(P)                            \tag{3}
$$
by separate isometry and translation of the relative law.

Fix $Q$ with $F\subseteq B\subseteq F[D]$, $D>0$, and define on integral modifications in $a$ rows
$$
                     W(S)=a b((O^a,S),Q).
$$
Always rename $Q$ off the test supports. By (2) and positivity, $W$ is monotone. By (2)–(3) the same holds for $DV-W$, using $(B,F[D])$. We check all the linear identities required in 17e.

* Formula (1) gives projection splitting, hence also direct sum additivity. The product rule follows by addition of $b$ on disjoint factors in the first variable.
* Differences are invariant under a common invertible rational change in the first variable, since both first-variable distances and product distances are invariant. Use (2) to write the difference as the mixed term of the pair. Formula (3) and symmetry give $W(O^a[t])=at\,c(Q)$ for integer $t$. As in 17e §2, Smith reduction therefore gives the coordinate change rule with coefficient $c(Q)$. Projection after $(x,y)\mapsto(x-y,y)$ gives modularity.
* The remaining invariances follow from those of the product and the use of a fresh copy. The normalization coefficients of the two parts are $c(Q)$ and $D-c(Q)$.

If $V$ is extreme this forces $W=c(Q)V$, normalizing the two parts with positive coefficients and discarding a zero part by monotonicity and the unit bounds. By (2) it follows that
$$
                            b(P,Q)=c(P)c(Q)                           \tag{4}
$$
for integral pairs $P$. The restriction on $Q$ is removed by translating $B$ up sufficiently far and applying (2)–(3).

This already gives (4) for all finite real presentations. Here are the details. A full-row image $A$ of translated integral blocks has its $n$th product between $C_n$ and $C_n[1]$ for the integral rounded power of [AP-007.17a §1](continuous-volumes-from-integer-shifts.md#1-integral-data-and-the-formula). Thus in $d$ the error is at most one. For $P=(O^a,A)$ apply (4) to the pair with that rounded power against $Q$. The mixed term changes by at most $d(F,B)$ under replacing the rounded endpoint by the exact power. Indeed the geodesic box bound gives $|b(P',Q)|\le d(P')d(F,B)$ for any oriented pair $P'$, and (2) applies to the change. The mean changes by at most one. Divide by $n$ and use additivity on products. This gives (4) for the image. Every constrained output is a vertical kernel of a full-row image with projected part another such image, so (1) gives (4) for it as well. Finally use (2) for a general first pair. This has proved the identity for real first pairs and integral second pairs. Fix the real first pair and repeat the same rounding, projection and cocycle argument in the second variable by symmetry; the bound on the rounding error now uses the fixed first-pair distance.

## 3. The law at an extreme volume

For clarity, we give the last step from [AP-007.5b §5](convolution-for-arbitrary-linear-systems.md#5-two-moving-cutoffs). For independent variables $x,y$ with the relative laws of $P,Q$, set
$$
      X_s=E+A[-s],\qquad Y_t=F+B[-t],
      \qquad D(s,t)=v(X_s\otimes F)+v(E\otimes Y_t)
                 -v(E\otimes F)-v(X_s\otimes F+E\otimes Y_t).
$$
It is nonnegative, bounded by either separate gain and zero for either parameter sufficiently large. Integrating the relative gains of the two cylinders in both directions gives
$$
          \int_0^\infty \big(D(s+u,t)+D(s,t+u)\big)\,du
                         =\mathbb E(x-s)_+\,\mathbb E(y-t)_+.        \tag{5}
$$
In fact the integral is the mixed term for $(E,X_s),(F,Y_t)$ by reversal and separate isometry, so (4) applies.

The unique continuous solution with these end conditions is
$$
                       \mathbb E\min((x-s)_+,(y-t)_+).
$$
It satisfies (5) by integrating the minima on a rectangle of the two given side lengths. For uniqueness the mixed distributional derivative of (5) on subtracting two solutions says their difference has zero derivative along $(1,1)$. It is constant along each such line, hence zero. Thus joining the two changed cylinders with the base left in gives gain $\mathbb E\max(0,x-s,y-t)$. Lower the common base by taking $s,t$ down together and undoing the common shift. Boundedness gives
$$
        v(A[-s]\otimes F+E\otimes B[-t])-v(E\otimes F)
                              =\mathbb E\max(x-s,y-t).               \tag{6}
$$
This computes the relative law of the two cylinders by a difference of independent variables. Reversing $Q$ gives the independent sum law
$$
                      \xi_{E\otimes F,A\otimes B}
                                    \ \sim\ x+y.                      \tag{7}
$$
In particular all the extra height hypotheses in 17c hold at every extreme volume. They were not used to obtain interchange in 17f.

## 4. The boundary and its unique measure

Every volume has a representing probability on the extreme points by the metrizable Choquet theorem. One can also first use the closed convex hull theorem to take measures on the closure of the extreme points. The following argument shows that these two sets agree.

For each integral $S$ in $a>0$ rows put $P=(O^a,S)$ and use a disjoint copy $P'$ of the same pair. The identity
$$
                            b(P,P')=v(S)^2                            \tag{8}
$$
holds on the extreme points by (4). The left side is continuous affine in the integral table. Indeed the real volumes in all its gains are uniform limits of affine functions by 17a, and the second moments are integrals of these gains on fixed bounded intervals. Consequently (8) holds on the closure. For any table $V$ satisfying all of (8), averaging over a representing probability on the closure gives variance zero for every coordinate $v(S)$. The diagram is countable, so this measure is the point mass at $V$. Such a table is extreme, since a nontrivial convex decomposition would give a nontrivial representing measure by representing its two members. This proves closedness and also characterizes extremality just by (8).

For uniqueness, fix any representation $\lambda$ of $V$ on the extreme points. At an extreme point $W$ the height of $S^{\diamond n}$ against its unit is the sum of $n$ independent bounded variables of mean $v_W(S)$ by (7). With $O_n=O^{a^n}$ and $j=\lfloor nt\rfloor$ we obtain
$$
 \boxed{\quad
   \lim_{n\to\infty}
      \frac{v_V(S^{\diamond n}+O_n[j])-v_V(S^{\diamond n})}{n}
                    =\int(t-v_W(S))_+\,d\lambda(W).
 \quad}                                                               \tag{9}
$$
If $S$ lies between the shifts $\pm M$ the error is at most $1/n+M/\sqrt n$ by the variance bound and the Lipschitz property of positive part. Only integral operations occur on the left. The right side determines the distribution of $v_W(S)$. Direct sums with repetitions recover the distributions of positive rational linear combinations of any finite list of total volumes. Their moments are polynomials in the coefficients, so determine all mixed moments and hence the joint laws on the compact coordinate boxes. This determines $\lambda$ uniquely.

At a general volume, (6) and (7) are averaged over this same measure because integrated tails of every specified pair are affine in the table. The construction is consistent under restriction to any smaller diagram closed under disjoint copies and the required operations. Indeed (8) persists on restriction, since its real terms are recovered on the smaller diagram by the same powers. Thus extreme volumes restrict to extreme volumes and uniqueness gives the pushforward rule for the probabilities.

The theorem classifies the mixture for a given integral volume. It does not choose that volume on the starting diagram, or identify component choices at different primes.
