# Multiplication of integral indices and the space of components

**AP-007.18b.** From an unmeasured integral diagram form the ordered group of [AP-007.18a](integral-comparison-before-choosing-a-volume.md). Assume it passes the existence test there. Its order-unit completion has an intrinsic multiplication. It is the real algebra of continuous functions on the compact space of local components. We construct multiplication by **positive integral quotients**, with an error at most $1/(4n^2)$ per pair of rows at power $n$. Thus the construction operates on integral relations before choosing a point or a measure.

## 1. The operation on actual intervals

Use the full modifications, operations, intervals and unit $u$ of 18a. For $I=[A:B]$, $J=[C:D]$ in $a,b$ rows respectively, always with lower member contained in upper member, put
$$
       I\circ J=[(A\diamond D)\cap(B\diamond C):B\diamond D].
$$
Use disjoint copies. In the graph category this is the intersection description of first Tor, but only the displayed operations are needed. Write
$$
       I_n=[A^{\diamond n}:B^{\diamond n}],\qquad
       I(r)=[A[-r]+B:B]\quad(r\ge0\text{ integral}).
$$
The second interval represents the image of multiplication by $p^r$ on the quotient. Form a positive rational multiple of a finite list
$$
  P_n(I,J)=
    \frac{I_n\circ J_n+
      \displaystyle\sum_{r\ge1}\big(I_n(r)\circ J_n+I_n\circ J_n(r)\big)}
         {n^2 a^{n-1}b^{n-1}} .                                       \tag{1}
$$
The sum ends by the bounds on the two starting intervals. The entries in (1) use representatives. There is no claim of additivity of $\circ$ under cutting up an interval.

Let $X$ be the compact set of extreme normalized volumes of [AP-007.17g](the-simplex-of-integral-volumes.md). Write $I(x)$ for the value of the interval at $x\in X$, in total volume. We claim
$$
              0\le P_n(I,J)(x)-I(x)J(x)\le\frac{ab}{4n^2}             \tag{2}
$$
simultaneously at all points. The left-hand error is nonincreasing along multiples of $n$.

## 2. Why rounding errors are quadratic in the denominator

At $x$ use the nonnegative relative heights $\xi,\zeta$ of $A$ against $B$ and $C$ against $D$. Their means are $I(x)/a$ and $J(x)/b$. The independent sum and maximum laws [AP-007.17g (6)–(7)](the-simplex-of-integral-volumes.md#3-the-law-at-an-extreme-volume) compute the heights of the powers as
$$
                   S=\sum_{i=1}^n \xi_i,\qquad
                   T=\sum_{i=1}^n \zeta_i
$$
using independent copies. The relative heights of the $r$-images are $(S-r)_+,(T-r)_+$ by the two-chain calculation. The per-row length of $\circ$ is the expectation of the minimum of the two heights by modularity and the maximum formula. Thus (1) has value $ab\,\mathbb E W(S,T)/n^2$, where
$$
      W(s,t)=\min(s,t)+
          \sum_{r\ge1}\left(\min((s-r)_+,t)+\min(s,(t-r)_+)\right).
$$

For all $s,t\ge0$ one has exactly
$$
             W(s,t)=st+\min(\{s\},\{t\})-\{s\}\{t\}.                  \tag{3}
$$
Indeed, writing $F(z)=\sum_{r\ge1}(z-r)_+$, the whole expression is
$$
          \min(s,t)+F(s)+F(t)-F(|s-t|).
$$
Substitution of $2F(z)=z^2-z+\{z\}(1-\{z\})$ gives (3). The last two terms of (3) lie between zero and $1/4$. Independence gives $\mathbb E(ST)=n^2 I(x)J(x)/(ab)$, proving (2).

The function $k(s,t)=\min(\{s\},\{t\})-\{s\}\{t\}$ is subadditive separately on the circle. For a fixed second argument it is nonnegative concave on $[0,1]$ with zero endpoints. For a sum at most one use concavity at zero. For a sum above one reflect the variable and use concavity at the other end. Therefore $k$ of two sums of $h$ blocks is at most the sum of its $h^2$ cross values. Take expectations to compare the errors for $hn$ and $n$.

## 3. The algebra built from the comparison order

Let $K$ be the rational group of lists from 18a. Quotient by the zero seminorm of 18a (5) and complete to a real normed space $\mathcal A$. All these steps use only the comparison order. The map
$$
          I\longmapsto (x\longmapsto I(x))
$$
extends to an isometry $\mathcal A\to C(X,\mathbf R)$ by 18a and compact convexity, with $u$ mapping to one. The closed positive cone is precisely pointwise nonnegativity in the image. Indeed one can approximate a nonnegative function in the image by rational classes and add a vanishing rational constant to make each strictly positive. Each adjusted class is positive by 18a.

By (2) the lists (1) are Cauchy in this intrinsic norm. Define $I\cdot J$ by their limit. It is independent of representatives, additive in both inputs, and extends continuously to $\mathcal A$, since evaluation identifies it with pointwise multiplication. The image is thus a closed unital algebra separating points, as the interval values determine every volume. The real Stone–Weierstrass theorem gives
$$
                  \boxed{\quad\mathcal A=C(X,\mathbf R).\quad}        \tag{4}
$$
In particular the components can themselves be read as the unital real characters of the completed comparison algebra. Positive normalized functionals on it are precisely the volumes, and their probability representations are those of 17g. Even when the diagram has many volumes the algebra and its unit do not use a selection of one of them.

For a map of integral diagrams preserving arities, containment, the unit, shifts, joins, meets, and fresh disjoint products, as well as the comparison moves of 18a, applying it to lists preserves the comparison inequalities and contracts the order-unit seminorm. Formula (1) gives a unital algebra map on the completions. Its map of component spaces in the other direction is restriction along the diagram map. This includes changes of presentation when the operations are preserved.

## 4. Detecting failure of the first approximation

At $n=1$, the full corrected list $P_1(I,J)$ gives the exact product at a component if and only if at least one of the two heights is supported on integers. If both heights lie in $[0,1]$, the correction terms vanish and $P_1(I,J)=I\circ J$ in value. In general they cannot be dropped: over an ordinary discrete valuation ring, scalar heights $2$ and $3$ give bare intersection length $2$ but corrected length $6$. Indeed the error kernel $k$ is positive when both fractional parts are nonzero, and the two draws are independent. In particular at a component one has
$$
              P_1(I,I)(x)-I(x)^2
                  =a^2\mathbb E k(\xi,\xi')
$$
with independent copies. A constant height $1/2$ gives the upper error $a^2/4$. For example take a free unit of rank one over a discrete valuation ring with $p$ of valuation two, measure lengths in half-units and use all full modifications of finite free modules and their tensor products over that ring. One can take $\mathbf Z_{(p)}[\pi]$ with $\pi^2=p$. In the full-modification category use the thickened graph $\Gamma=\{(x,y)\in O^2:y-\pi x\in pO\}$, which contains $pO^2$. Projecting in the two orders gives $V(\Gamma)=V(O)+V(pO)=-1$ and $V(\Gamma)=2V(\pi O)$. Thus the common step is forced to be $1/2$. Elementary divisors and graphs of coordinate changes over this ring then force all lengths. The interval from the unit to its uniformizer multiple has this height. The same calculation by ordinary elementary divisors holds at the normalized volume of the example.

More generally zero error (equality at the lower end of (2)) for the self comparison at power $n$ holds precisely when $\xi$ is supported on a single coset $\theta+\mathbf Z$ with $n\theta\in\mathbf Z$. Indeed the sum of $n$ independent copies must be integral almost surely. Taking the expectation of $\exp(2\pi i S)$ shows $|\mathbb E\exp(2\pi i\xi)|=1$, forcing the single coset, and its order divides $n$. The converse is immediate. Thus one power of a self comparison tests a common residue class of the support. For rational heights this requires more than every denominator dividing $n$: all heights must also have the same fractional part.

The error bound and product (1) concern components. At a general volume the limit evaluates to the average of $I(x)J(x)$ over its representing probability. Multiplying the two separate average lengths can give another value.
