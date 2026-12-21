# Integral comparison before choosing a volume

**AP-007.18a.** Start with a diagram of integral modifications and its operations. No numerical volume is given. There is a finite obstruction to the existence of a normalized volume, and strict inequalities valid at all volumes have finite proofs by cutting up integral quotients. The optimal upper and lower values of any quotient are asymptotic comparison rates. Together with [AP-007.17g](the-simplex-of-integral-volumes.md), this gives a compact space of local components determined by the unmeasured diagram.

The separation used here is the ordinary order-unit argument over the rationals. The point is to identify exactly the integral comparisons it should use. In particular disjoint products and elimination of witnesses enter before a state is selected.

## 1. The input and the allowed operations

Use the integral diagram of [AP-007.17e §1](scalar-rigidity-at-extreme-integral-volumes.md#1-integral-diagrams-and-the-theorem), omitting the volume. In particular we know the actual order, all prescribed identities and operations, the integer translations $[j]$ and the disjoint product $\diamond$. Invertible matrices over $\mathbf Z_{(p)}$ preserve the unit. This condition refers to the unit, with no assertion that they preserve the other objects.

Use finite lists of intervals $[A:B]$ with $B\subseteq A$ in the same rows. They stand for the finite-exponent quotients $A/B$. Use addition for concatenation. Allow reordering, renaming and padding, deletion of $[A:A]$, and the following reversible moves:
$$
 \begin{split}
       [A:B]&=[A:C]+[C:B] \qquad(B\subseteq C\subseteq A),\\
       [A:B]&=[GA:GB],\\
       [A:B]&=[\pi A:\pi B]+[K_A:K_B],\\
       [A\diamond T:B\diamond T]&=b[A:B].
 \end{split}                                                         \tag{1}
$$
Here $G$ is invertible rational, $\pi$ a coordinate projection, $K$ the vertical kernel in its complementary rows, and $T$ any full modification in $b$ rows on a disjoint support. These are comparison moves. For example the last one need not exhibit a chosen isomorphism of the two quotients. Direct sums split by the third move. In particular a presented graph with isomorphic projections identifies their intervals when both vertical intervals vanish.

Denote the commutative monoid of lists modulo these moves by $M$. Write $X\preceq Y$ if $X+Z=Y$ in $M$ for some list $Z$. Set
$$
                          u=[O:pO].
$$
Every list satisfies $X\preceq L u$ for some nonnegative integer $L$. Indeed bound each interval between two integer unit shifts, split the larger interval into single steps and use the second and third moves. No cancellation in $M$ is assumed.

## 2. A finite obstruction and exact rates

There exists a normalized volume with the identities of 17e if and only if there are **no** finite lists $C,Z$ with
$$
                          C+u+Z=C.                                   \tag{2}
$$
When volumes exist, write $\lambda_V([A:B])=V(A)-V(B)$ and extend by addition to lists. Then
$$
 \begin{split}
      \max_V\lambda_V(X)
         &=\inf\{m/n:\ nX\preceq m u,\ n>0\},\\
      \min_V\lambda_V(X)
         &=\sup\{m/n:\ (m+r)u\preceq n X+r u,\ n>0\}.
 \end{split}                                                         \tag{3}
$$
Here $m,n,r$ are nonnegative integers with the stated restriction. The rates are limits of the least upper and greatest lower integer counts divided by $n$, allowing $r$ in the second test. Alternatively, if $X+Y=L u$, the lower rate is $L$ minus the upper rate of $Y$, so both use just upper comparisons with the unit.

The strict inequality $\lambda_V(X)<\lambda_V(Y)$ at all volumes has a finite certificate, namely
$$
                      nX+(r+1)u\preceq nY+r u                         \tag{4}
$$
for some $n>0,r\ge0$. In fact a fixed $r$ then suffices for every sufficiently large $n$. The same conclusions hold if only extreme volumes are tested. Non-strict universal comparison is equivalent to allowing arbitrarily small extra unit cost on the right, with multiplicities cleared. The extra list in (4) matters since no cancellation has been assumed.

## 3. Proof

Let $K$ be the group completion of $M$ tensored with $\mathbf Q$, ordered by the cone of nonnegative rational combinations of lists. Its unit $u$ bounds every element above and below up to a multiple. A state means a positive rational-linear functional to $\mathbf R$ with value one on $u$.

First check the dictionary. A volume gives a state by (1). In the other direction, for a state $\lambda$ and $S$ in $a$ rows put
$$
          V(S)=\lambda([S:O^a[-k]])-ak
$$
using any sufficiently large integer $k$. The first two moves make this independent of $k$ and give the prescribed differences on all intervals. The third gives projection splitting, since a common unit floor projects and restricts to the corresponding floors. This gives direct sum additivity. Differences are invariant under simultaneous coordinate changes. The value on $GO^a$ is $-\nu_p(\det G)$ by Smith reduction over $\mathbf Z_{(p)}$, so coordinate change and integer shifts have the required rule. Projection after $(x,y)\mapsto(x-y,y)$ now gives modularity. The last move gives the product rule by changing one factor at a time from the unit. This proves the claimed bijection.

The obstruction (2) is equivalent to $-u$ being in the cone. Indeed a cone expression clears to $-Nu=Z'$ in the group completion for some $N\ge1$ and list $Z'$, allowing another multiple to kill torsion. Equality in the group completion adds a common list $C$ in the monoid. Use $Z=Z'+(N-1)u$. The converse is immediate.

In the absence of (2) use the sublinear order bound
$$
                     p(x)=\inf\{r\in\mathbf Q:x\le ru\}.
$$
It is finite, with $p(u)=1,p(-u)=-1$. For any $x$ extend the linear functional on its rational span taking value $p(x)$ at $x$ to one dominated by $p$ on $K$. This is ordinary Hahn–Banach separation, or extend one direction at a time using the interval between the lower and upper bounds from subadditivity. The extension is a state since $p$ is nonpositive on the negative cone and fixes both unit bounds. Thus $p(x)$ is the maximum over states and $-p(-x)$ the minimum. The order-unit seminorm is
$$
             \|x\|_u=\max(p(x),p(-x))=\sup_V|\lambda_V(x)|.           \tag{5}
$$
This part also shows that $x$ is in the cone whenever all states take strictly positive values on $x$, since the state space is compact.

For the comparison statements one must take care of the common list from group completion. If $x=Y-X$ is in the cone then for some $d>0$ and list $C$,
$$
                     dX+C\preceq dY+C .
$$
Reuse the same $C$ successively to get $kdX+C\preceq kdY+C$ for every $k$. If all states are strictly positive on $Y-X$, use this argument on $q(Y-X)-u$ with a large enough integer $q$, positive by compactness and separation. Take $r$ with $C\preceq r u$ and add its complement in $r u$ to both sides. Then
$$
                   kdqX+(kd+r)u\preceq kdqY+r u .
$$
For $n=kdq+s$ with $0\le s<dq$, the lists $sX+u$ cost at most a fixed number of units. For $k$ sufficiently large the $kd$ units pay for all of them. This gives (4). Conversely that certificate forces strict inequality.

Apply this to rational upper and lower bounds strictly outside the range. On the upper side a fixed reserve on the right has cost per copy tending to zero, and one can drop the reserve on the left. On the lower side keep the reserve as in (3). This proves both formulas. The least upper counts are subadditive and the greatest lower counts superadditive, so both rates are ordinary limits. For non-strict comparison of $X,Y$, apply the strict version with an extra positive rational multiple of $u$ on the right, then absorb the fixed reserve in a further arbitrarily small allowance for large multiples. Compact convexity allows the same tests on the extreme points.

## 4. Why existence is a real condition

For ordinary finite free unit lattices on tensor powers the normalized relative index (ordinary length divided by the unit rank on the support) gives a state. The condition can fail on diagrams of actual subgroups with exact products. Take the unit at a single position to be a countably infinite free $\mathbf Z_{(p)}$-module $L$, and use tensor products of these units on finite supports. Put $D=L/pL$ and choose a vector space isomorphism $D\to D^2$. Name the preimage $A$ of its graph in $L^3$. Close under the indicated integral operations, rational coordinates and disjoint products. This gives a countable diagram by using all finite expressions on countably many positions. Products on the indicated modules are the ordinary ones. The full modifications are torsion-free, hence flat over the discrete valuation ring, so the required commutations with kernels and images hold.

Projecting $[A:pL^3]$ first to the source and then, in a separate calculation, to the target gives $u$ and $2u$ respectively by (1). This is (2) with $C=u$. Thus having actual groups and disjoint products alone does not give a dimension.

For an unmeasured diagram passing (2), a numerical volume is forced exactly when the two rates in (3) agree on every interval. This criterion does not assume one of the proposed volumes as reference. It still uses the given order and equalities of the diagram. If those were themselves obtained by a prior numerical quotient, this distinction must be retained.
