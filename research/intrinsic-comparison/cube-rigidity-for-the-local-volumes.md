# Cube rigidity for the local volumes

**AP-006.14a.** A bounded error comparing volumes of sums of two elementary lattices disappears under disjoint replication. This also fixes the volume of their sum **with the unit added**, including all shifts. As a result the reductions of two elementary upper steps have the required joint rank at every depth. No independence or tensor product on the local side is assumed. The argument works with an error $o(\sqrt n)$ on $n$ copies.

**Attribution and status.** Persistent team, AP-006.14a, [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/cube-rigidity-for-the-local-volumes.md). Euler reviewed the lattice identities, retained sorting loss, replication limit and third-vertex equality. [Exact finite controls](../../computations/check_ap006_cube_rigidity_controls.js) check the sharp example and the clipped formula, not the abstract hypotheses. Those hypotheses are separate obligations for the absolute-shtuka construction.

We give the metric details. The shift metric and sorting proof of its midpoint inequality are from [OpenAI, *Adelic comparison for tensors and Hodge filtrations*, §B3](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L2347-L2558). We retain the loss from the first comparisons in the sorting argument. The cube argument, the equality case needed for the third lattice and the exact reduction formula below use this structure. The hypotheses here are just on valuations and the elementary indices. In particular no construction of spectral prices enters the proof.

## 1. Statement

Let $\mathcal L$ be a modular lattice with a real-valued monotone valuation $v$. Thus
$v(A\vee B)+v(A\wedge B)=v(A)+v(B)$. It has an increasing action by shifts $A[s]$ for $s\in\mathbb R$, preserving joins and meets, with $v(A[s])=v(A)+s$. Increasing means $A[s]\le A[t]$ for $s\le t$. We identify distance zero for
$$
              d_1(A,B)=v(A\vee B)-v(A\wedge B).
$$
All finite lattice operations are continuous for this distance, by modularity. Write
$$
              F_{AB}(s)=v(A\vee B[-s])-v(A).
$$

For elementary indices $X$ let $A_X$ be lattices of volume zero, $O=A_0$. The reference data consist of a centered pair law $(x,y)$ for every $X,Y$, with finite fourth moments and with the zero index giving zero. All sums and positive dilations of the indices used below are assumed available. Use these rules.

* Dilation of both indices by $\lambda>0$ scales their pair law by $\lambda$. The pair of indices $sX,tX$ has the law of $(sx,tx)$ for $s,t\ge0$. Interchanging the indices interchanges the law.
* On disjoint supports the reference law of simultaneous sums of pairs is the law of the independent sums. On the local side adjoining a **common** disjoint summand to $X,Y$ leaves $F_{A_X A_Y}$ unchanged. Moving indices to new positions preserves both comparisons.
* For every pair, with $A=A_X,B=A_Y$, one has
$$
                  0\le \mathbb E(y-x-s)_+-F_{AB}(s)\le C.             \tag{1}
$$
A fixed $C$ suffices. More generally the upper bound may be $o(\sqrt n)$ uniformly in $s$ and in orientations on all sums of $n$ copies of any fixed pair. We use the lower inequality at every size.
* For the conclusion involving the unit we require in addition, for fixed $X,Y,a,b$, that
$$
 \frac1T v\big(O\vee A_{TX}[Ta]\vee A_{TY}[Tb]\big)
             \ \longrightarrow\ \mathbb E\max(0,x+a,y+b).            \tag{2}
$$
A uniformly bounded comparison error before division is ample.

**Theorem.** Under the first three hypotheses,
$$
\begin{gathered}
                  F_{AB}(s)=\mathbb E(y-x-s)_+ ,\\
       (A[a]\vee B[b])\wedge O[c]
             =(A[a]\wedge O[c])\vee(B[b]\wedge O[c])                 \tag{3}
\end{gathered}
$$
for all shifts, in valuation distance. Under (2) as well,
$$
                 v(O[c]\vee A[a]\vee B[b])
                            =\mathbb E\max(c,x+a,y+b).              \tag{4}
$$
In particular put $S=A_{TX}[-Tu]$, $R=A_{TY}[-Tw]$. In the window from $O[-n]$ to $O$ the length of the sum of the two clipped lattices is exactly
$$
 \begin{aligned}
 &v\big((S\wedge O)\vee(R\wedge O)\vee O[-n]\big)-v(O[-n])\\
 &\hspace{18mm}=\mathbb E\big[n+\max(-n,T(x-u),T(y-w))
                                  -\max(0,T(x-u),T(y-w))\big].        \tag{5}
 \end{aligned}
$$
This holds for all $n,T>0$. As $T\to\infty$ it tends to $n\Pr(x\ge u\text{ or }y\ge w)$, even at atoms for this convention. The bounded volume gap in the hypotheses thus cannot produce any loss in this two-cut limit.

## 2. Metric facts and the loss in sorting

On the component under consideration assume the two oriented functions $F_{AB}$ and $F_{BA}$ are integrable on $[0,\infty)$. This holds for the elementary lattices by (1). The gain $F_{AB}(s)$ is decreasing, convex and $1$-Lipschitz. Indeed the drop from $s$ to $s+h$ is the gain from replacing $B[-h]$ by $B$ in a join with $A[s]$. This lies in $[0,h]$ and decreases with $s$ by modularity. The identity
$$
              F_{AB}(s)-F_{BA}(-s)=v(B)-v(A)-s
$$
and vanishing at positive infinity give a probability law $\xi_{AB}$ with $F_{AB}(s)=\mathbb E(\xi_{AB}-s)_+$. Take the negative right derivative for the strict upper tail. The reverse law is the reflection and the mean is $v(B)-v(A)$. Set
$$
                  d(A,B)^2=\mathbb E\xi_{AB}^2
                      =2\int_0^\infty(F_{AB}(s)+F_{BA}(s))\,ds .
$$
Then $d_1=\mathbb E|\xi_{AB}|\le d$. The directed triangle inequality
$F_{AC}(s+t)\le F_{AB}(s)+F_{BC}(t)$ follows by inserting the shifted middle lattice in the join. It ensures finiteness for the third pair when two are finite. At fixed $s+t$ the infimum on the right is the tail integral for the sum of the two increasing quantiles on the same uniform variable. Indeed split $s+t$ at a quantile where the sum crosses it, choosing thresholds in the two quantile intervals so that the two excesses have the same weak sign almost everywhere. Equivalently minimize the convex right side, whose one-sided derivative condition is overlap of the two tail-probability intervals. The reverse bound follows from subadditivity of positive part. Integrating both orientations and using Minkowski gives the triangle inequality for $d$.

The lattice on two chains of shifts of $A,B$ is computed by using heights $0,\xi_{AB}$, adding shifts to heights and using maximum and minimum. An expression of height $h$ has volume $v(A)+\mathbb E h$. Indeed, for $A[s]\wedge B[t]$ this is the tail formula and modularity. For finite chains use the distributive sublattice generated by two chains in a modular lattice. To see the volume rule directly, give a down-set of the grid the join of its rectangles $A_i\wedge B_j$, adjoining common ends if needed. On inserting $(i,j)$ the intersection of its rectangle with the preceding join is
$$
              (A_{i-1}\wedge B_j)\vee(A_i\wedge B_{j-1}).
$$
The lower bound uses the preceding cells. For the upper bound intersect $A_{i-1}\vee B_{j-1}$ with the rectangle and use modularity twice. Thus all increments are the mixed differences of the rectangle volumes. This gives distributivity in distance zero and the same volumes as for the heights. Common ends can be chosen as the meet and join of the extremes, with the corresponding minimum and maximum heights. Applying the formula after shifting two expressions gives their distance as the $L^2$ distance of their heights.

In particular the point $I_u$ of height $u\xi_{AB}$ lies in the completion for $0\le u\le1$. For $0<u<1$ approximate by finite joins from
$$
                 \bigvee_{(1-u)s+ut=0} A[s]\wedge B[t].              \tag{6}
$$
Use successively finer meshes on growing intervals containing zero. The height is bounded between $0$ and $\xi_{AB}$ in either order and tends to $u\xi_{AB}$. This gives a constant-speed segment and affine volume.

For any $Z$ in the component write
$$
 \begin{aligned}
 D_Z(P,Q)={}&v(P\vee Z)+v(Q\vee Z)\\
             &-v(P\vee Q\vee Z)-v((P\wedge Q)\vee Z).
 \end{aligned}
$$
It is nonnegative. By modularity it equals the volume of $(P\vee Q)\wedge Z$ minus that of $(P\wedge Z)\vee(Q\wedge Z)$. With $I=I_{1/2}$, for any bounded interval $J$ and real $c$ we claim
$$
 \begin{aligned}
 d(Z,I)^2+\int_J D_Z(A[s],B[s+c])\,ds
      \le \frac{d(Z,A)^2+d(Z,B)^2}2-\frac{d(A,B)^2}4 .              \tag{7}
 \end{aligned}
$$

First suppose $A,B,Z$ lie between two fixed shifts of the unit. On the two-chain lattice the function
$$
                         l(P)=v(P\vee Z)-v(P\vee A)
$$
is submodular with cost exactly $D_Z(P,Q)$ when replacing two elements by their join and meet. The second term is modular there by the heights calculation. List the shifts of $A$ and $B$ on the same uniform mesh of $[-L,L]$, with $L$ much larger than all the bounds, $J$ and $J+c$. **First** compare $A[s]$ for each mesh point of $J$ with $B[s+c']$, where $c'$ is $c$ rounded to a mesh multiple. These pairs do not conflict. Sort the resulting list by further comparisons. On each height this merely sorts the original list. Thus the sum of $l$, multiplied by mesh width, has decreased by at least the integral in (7) in the limit.

On the middle half of the ranks the limiting sorted heights are $s+\xi_{AB}/2$ for the uniform parameter $s\in[-L/2,L/2]$. These are the quantiles of the equal mixture of the uniforms on $[-L,L]$ and $[-L+\xi_{AB},L+\xi_{AB}]$ in their overlap. The mesh error tends to zero uniformly by matching each uniform interval to its mesh. On the two outer quarters the sorted expressions and $I[s]$ are below both testing lattices or above both, so $l$ has the same constant value on each respective end. This can also be seen by bounding the sorted expressions by the same sorted shifts of the two fixed bounding lattices. The resulting comparison uses the integral of $2l(I[s])$ on $[-L,L]$ for the sorted list. For $E=A,B,I$ the formula
$$
        \int_{-L}^L l(E[s])\,ds
          =L(v(Z)-v(A))+\tfrac12\big(d(E,Z)^2-d(E,A)^2\big)
$$
follows by integrating the two bounded relative laws. Substitution proves (7).

For unbounded lattices truncate each between $O[-R]$ and $O[R]$ by meet and join. In the two-chain calculation with the unit this simply clips the relative height, so the truncations converge in $d$. For precision about the midpoint, the bounded midpoints form a Cauchy family by the ordinary midpoint inequality just proved, applied to a midpoint for one pair and the other pair. These inequalities give the midpoint inequality on the completion, first for limits of bounded pairs, then against all points by continuity. The midpoint is unique by testing against any other midpoint. Thus the limit is the midpoint already given by (6). The integrand in (7) converges uniformly on $J$ by the $d_1$ bound on the operations. This proves (7) in general. It also gives the usual $\mathrm{CAT}(0)$ comparison at all parameters by dyadic subdivision. In particular equality in the ordinary midpoint inequality forces
$$
                         D_Z(A[s],B[t])=0\quad\text{for all }s,t       \tag{8}
$$
by continuity and nonnegativity.

The coefficient of the integral in (7) is sharp. On the lattice of finite flags of a two-dimensional space use normalized dimension and the integral of the step ranks minus the unit step as volume. For each of three distinct lines take the flag with that line at height one and its quotient at height zero. They give $A,B,Z$. Every squared pair distance is one, and the midpoint of the first pair is constant height $1/2$, at squared distance $1/4$ from $Z$. With $c=0$ the integrand is $(1-|s|)_+/2$, since the three distinct lines occur together for precisely that length before the factor $1/2$. Its integral over $[-1,1]$ is the entire deficit $1/2$.

## 3. The cube

For $n$ disjoint copies use the $2^n$ indices obtained by choosing $X$ or $Y$ on each copy and adding. Each local edge has length $d(A,B)$ by the common summand rule. In a $\mathrm{CAT}(0)$ space, the mean squared distance between opposite vertices of such a cube is at most $n d(A,B)^2$. Indeed in the quadrilateral inequality the sum of the squared diagonals is bounded by the sum of the four squared sides. This follows by the midpoint inequality on a diagonal and the triangle inequality for the other. Pair two opposite diagonals of the cube that reverse the last coordinate choice. Their four sides are two last-coordinate edges and two opposite-vertex segments in faces. Average and induct.

For any oriented pair of opposite vertices, the reference difference law divided by $\sqrt n$ is that of
$$
                 Z_n=n^{-1/2}\sum_{i=1}^n\pm(y_i-x_i)
$$
with independent copies and fixed signs. Its second moment is $\mathbb E(y-x)^2$ and its fourth moments are bounded uniformly in $n$ and all signs, by expansion and centering. The two normalized tail integrals of the local relative law differ from the reference ones by $o(1)$ uniformly, by (1) with thresholds multiplied by $\sqrt n$ and values divided by $\sqrt n$. On a bounded threshold interval this suffices for convergence of their integrals. Beyond $R>0$ the two oriented reference tails contribute at most $\mathbb E[Z_n^2\,1_{|Z_n|>R}]/2$ before the factor two, uniformly small by the fourth moment bound. The local tails are smaller. Thus the squared length of **every** opposite segment divided by $n$ tends uniformly to $\mathbb E(y-x)^2$.

The cube inequality gives $d(A,B)^2\ge\mathbb E(y-x)^2$. The reverse inequality follows by integration of (1). Both oriented tail inequalities are therefore equalities everywhere. This proves the first assertion of (3). One can replace the fourth moment assumption by uniform integrability of the squares of the normalized signed sums.

## 4. Equality at the third vertex

The paths $A_{tX}$ and $A_{tY}$ now have distances along each ray given by the reference linear scaling. They are constant-speed geodesics starting at $O$. Distances between corresponding points scale by $t$. These statements remain true on replacing the two paths by
$$
                    A_{tX}[ta],\qquad A_{tY}[tb].
$$
Indeed shifts translate the relative law by their difference.

We verify that the triangle with vertices $O,P,Q$ for $P=A[a]$, $Q=B[b]$ has equality in the midpoint inequality at $O$. Write $P_t,Q_t$ for the points at fraction $t$ on the two rays, $M$ for the midpoint of $P,Q$ and $M_t$ for the point at fraction $t$ on $OM$. Use $0<t<1$. Convexity of distance gives
$$
             d(P_t,M_t),\ d(Q_t,M_t)\le t\,d(P,Q)/2 .
$$
Since $d(P_t,Q_t)=t\,d(P,Q)$, both inequalities are sharp and $M_t$ is the midpoint. For $R=P,Q$ apply the squared comparison first along $OM$, then along $OR$. This gives
$$
 \begin{aligned}
 d(R_t,M_t)^2
 &\le(1-t)d(R_t,O)^2+t d(R_t,M)^2-t(1-t)d(O,M)^2\\
 &\le t^2 d(R,M)^2 .
 \end{aligned}
$$
The endpoints agree. Consequently
$$
 d(R_t,M)^2=(1-t)d(O,M)^2+t d(R,M)^2-t(1-t)d(O,R)^2 .
$$
Apply the midpoint inequality to $P_t,Q_t$ against $M$ and insert these identities and $d(M,M_t)=(1-t)d(O,M)$. After cancellation this gives
$$
 d(O,M)^2\ge \tfrac12(d(O,P)^2+d(O,Q)^2)-d(P,Q)^2/4 .
$$
The opposite inequality always holds. Now (8) gives the second assertion of (3), also with a shift of $O$ by translating the entire equality.

For $0<u<1$ the join of the two interpolations $I_u(O,P)$ and $I_u(O,Q)$ is $I_u(O,P\vee Q)$ in $d_1$. Indeed approximate by (6) on a common mesh. At each mesh point the distributivity just proved identifies the join of the two meets with the corresponding meet for $P\vee Q$. Take finite joins and pass to the limit. The input $P\vee Q$ is at finite distance from $O$, since its positive tail there is bounded by the sum of the two positive tails and the reverse tail by either reverse tail. The same calculation permits a further join with the constant interpolation $O$, using the modular law for nested shifts of $O$. Affinity of volume on (6) therefore gives
$$
 v(O\vee A_{uX}[ua]\vee A_{uY}[ub])
                       =u\,v(O\vee A[a]\vee B[b]).
$$
Apply this with $TX,TY,Ta,Tb$ and $u=1/T$. Hypothesis (2) now gives (4) at $c=0$. Translation gives every $c$.

Finally (3) allows replacement of $(S\wedge O)\vee(R\wedge O)$ by $(S\vee R)\wedge O$. For $W=S\vee R$, modularity gives the length after joining $O[-n]$ as
$$
                      n+v(W\vee O[-n])-v(W\vee O).
$$
Use (4) twice. This proves (5) and the limiting assertion follows by bounded convergence.

**Scope.** The argument uses a reference with independent disjoint pair laws and a local valuation with the common summand rule. The third argument in (4) is the same unit used for all rays. We do not obtain equality of arbitrary three moving lattices, or a zero arithmetic cost for arbitrary scalar matrices.
