# A function-field coordinate from the metric degree

**AP-006.8a · F0.7a / F0.7b.** A sequence of ordinary integers supplies a function-field variable $t$ inside the [scaled arithmetic system](elliptic-arithmetic-system-and-moving-primes.md). The coefficients can be the whole height-zero geometry. In particular they can include the simultaneous original marks and their integral arrows. A subspace described by linear equations over the new variable, including equations with hidden variables, has height exactly its degree computed from **polynomial solutions with coefficients in the constant geometry**. Evaluation of these solutions is saturated in every measured window. The height formula extends to all objects of finite polynomial degree, even without a finite presentation.

For ordinary vector spaces compare the degree profile of a minimal polynomial basis in G. D. Forney, Jr., *Minimal bases of rational vector spaces, with applications to multivariable linear systems*, SIAM J. Control **13** (1975), 493–520. We use ranks of subquotients in place of multiplicities of basis elements. The proof uses two filtrations of a linear relation, in the spirit of the singular chains of a matrix pencil. No decomposition into indecomposables, choice of complements or theorem on minimal bases is required.

## 1. The coordinate and the theorem

In [AP-006.7](elliptic-arithmetic-system-and-moving-primes.md) take any $k_j\ge1$ and
$$
      b_j\in\mathbb Z_{>0},\quad b_j\longrightarrow\infty,\quad
      a_j=2^{b_j},\qquad s_j=\log a_j.
$$
Use the measured place at two with weight one and $b_j$ ordinary steps per unit time. Write $X=A^m$ for a free ambient and $|S|$ for normalized rank. Denote by $t$ multiplication by the sequence $a_j$. It commutes with every generic map, preserves every subobject setwise and is generically invertible. It acts by zero in the width-one window at two and shifts the local lattices there down by one unit.

Choose a system $\mathcal C$ of **constant subobjects** in the generic finite powers. Require height zero, closure in rank distance, the two endpoints, direct sums, meets, joins, and images and inverse images for rational scalar matrices. These properties hold for all the height-zero objects by the angle and projection inequalities of AP-006.7. One can instead start with all fixed generated diagrams from the [original comparison](integral-refinements-and-fields-of-flags.md) for $k_j=1$ and take their rank closure. The word constant concerns the chosen geometry. For the maximal choice it includes graphs of all sequences of rationals of logarithmic projective height $o_{\mathcal U}(s_j)$. These form a field since numerators and denominators in lowest terms have size at most $\exp(o_{\mathcal U}(s_j))$. The graph bound follows from the ordinary scalar covolume calculation in AP-006.5. The variable $t$ is transcendental over this field by dominance of the leading term.

Let $\mathcal R$ be the system generated from $\mathcal C$ by finite sums, intersections, direct sums and linear images and inverse images over $\mathbb Q(t)$. Equivalently we use polynomial equations, membership in constant subobjects and existential quantification. Introduce intermediate variables and clear nonzero scalar denominators. Graphs of constant maps, even between constant subquotients, can be used via their defining relations.

Write
$$
  v_n x=(x,tx,\ldots,t^{n-1}x),\qquad
  e_n(x_0,\ldots,x_{n-1})=\sum_{i=0}^{n-1} t^i x_i .
$$
Use $z$ as a formal variable and $X^n$ as coefficient lists for polynomials of degree $<n$. For $U\subset X$ put
$$
 \begin{aligned}
 K_n(U)&=\text{largest constant subobject in }e_n^{-1}U,\\
 k_n(U)&=|K_n(U)|,\qquad U_n=e_n K_n(U),\\
 c(U)&=\sup_{n\ge1}\big(n|U|-k_n(U)\big).
 \end{aligned}                                                       \tag{1}
$$
Put $K_0=U_0=0$. The largest constant exists. Take successive finite sums approaching the supremal rank, pass to their increasing rank limit, and use strictness after adding any further candidate. Similarly there is a smallest constant containing a specified subobject.

**Theorem.** The function $c$ is nonnegative, lower semicontinuous, additive on direct sums and submodular. It is finite throughout $\mathcal R$. For **any** $U$ with $c(U)<\infty$, the subobjects $U_n$ increase to $U$ in rank, and
$$
 \begin{aligned}
 |U_n|&=k_n-k_{n-1},\qquad h(U_n)=n|U_n|-k_n,\\
 \boxed{\quad h(U)=c(U)=\sum_{n\ge1}(|U|-|U_n|).\quad}               \tag{2}
 \end{aligned}
$$
Here $h$ is the independent logarithmic height of AP-006.7. Writing $d_i=|U_i|-|U_{i-1}|$, we get
$$
       \sum_i d_i=|U|,\qquad
       k_n=\sum_{i=1}^n(n-i+1)d_i,\qquad
       h(U)=\sum_{i\ge1}(i-1)d_i .                                   \tag{3}
$$
The degree $c$ is unchanged upon passing to the opposite category with its corresponding constants. Furthermore in **every** system of measured places allowed in AP-006.7, evaluation $e_n$ on $K_n(U)$ maps its specialization **onto** that of $U_n$ in every window. The union of these images has closure the specialization of $U$.

## 2. Arithmetic inputs

On any finite system of places as in AP-006.7, a sequence of integral matrices $g_j$ between fixed numbers of ambient copies defines an action on local windows. Assume
$$
          \limsup_{\mathcal U}\frac{\log^+\|g_j\|}{s_j}\le b .
$$
Here we use ordinary integer entries on the copy indices, repeated on the $k_j$ rows. For $S\subset X$ put $T=gS$, $K=S\cap\ker g$. Then
$$
 h(K)+h(T)+\sum_v n_v\bigl(|I_v|\,|T|-
            l_v(g[I_v](S[I_v]))\bigr)\le h(S)+b\,|T| .              \tag{4}
$$
Indeed use representatives attaining $h(S)$ in [AP-006.7, (1)](elliptic-arithmetic-system-and-moving-primes.md#1-input-and-statement). Apply the [singular-value inequality AP-006.5, (5)](metric-degree-and-the-ordered-comparison.md#6-the-map-estimate) at each stage. Bound its spectral cost by image rank times $\log^+\|g_j\|$. The loss in a window is bounded by the primitive index by reducing first at integer depths and integrating the common phase. The budget (2) of AP-006.7 pays for the stated sum. These image lengths descend to rank classes by contraction at each normalized depth. There is always containment in the specialization of the generic image by the corresponding primitive inclusion.

In particular for $b=0$ and constant input all image, kernel and specialization calculations are exact. On the constant system specialization preserves all finite joins, meets and projections by the zero right side of the angle and cut inequalities. On subquotients it gives an exact functor by applying these operations to the representing graphs. At positive width this functor reflects inclusions by the rank formula.

**First-coordinate test.** If $C\subset X^n$ and $B\subset X$ are constant and $e_n C\subset B$, then $C\subset B^n$. In the width-one window at two, the first projection of $C$ lies in $B[0,1]$ since all positive powers of $t$ vanish there. Exactness for constants reflects this inclusion generically. Subtract the first term, divide by the invertible generic $t$ and repeat. In particular a polynomial condition on constant coefficient objects holds under evaluation exactly when it holds coefficient by coefficient.

**Height of a column and of a relation among its entries.** For $L\subset X$ one has
$$
 h(v_n L)=h(L)+(n-1)|L|,\qquad
 Z\subset\ker e_n\quad\Longrightarrow\quad h(Z)\ge |Z|.              \tag{5}
$$
The upper bound for the first formula follows from (4). For the lower bound project onto the last coordinate. At two the width $n-1$ image of this projection vanishes since this coordinate is $t^{n-1}$ times the first, with first component in the unit on the primitive graph. Apply the projection cut with excess. For the second assertion, on $Z$ the first coordinate in the width-one window vanishes. Project to this coordinate and use the same cut. Its kernel is in $\ker e_{n-1}$ after deleting the zero coordinate. Induction from $\ker e_1=0$ gives the result. These specialized containments follow by monotonicity from the corresponding full integral graphs or kernels with a unit coefficient. One can also choose stage representatives satisfying the given conditions exactly by intersecting with the specified constraint.

We need the lower column bound in a constant subquotient $P/Q$ as well. Give a subobject of $P/Q$ the height of its inverse image in $P$. A constant isomorphism preserves height. Indeed intersect its graph with the source condition and project. The angle inequality with a constant and the projection cut give one inequality, and the inverse gives the other. If $L\subset P/Q$ has inverse image $\tilde L$, the inverse image of $v_n L$ consists of tuples in $\tilde L^n$ with $x_i-t^i x_0\in Q$. The last projection has image $\tilde L$. In the width $n-1$ window its image is contained in $Q[0,n-1]$, by the same divisibility calculation. Thus
$$
                       h(v_n L)\ge h(L)+(n-1)|L|                    \tag{6}
$$
in the subquotient. Here and below a cut along a constant subobject $C$ gives
$$
                 h(S)\ge h(S\cap C)+h((S+C)/C)
$$
by the angle inequality. These statements require no splitting of $C$.

## 3. Constant coefficients, upper approximations and duality

The rank identity $|U_n|=k_n-k_{n-1}$ holds for **all** $U$. The first projection of $K_n$ has rank $k_n-k_{n-1}$, since deleting an initial zero divides the evaluated vector by $t$. In the unit window at two its image belongs to $U_n[0,1]$, giving the lower bound on $|U_n|$. Conversely the kernel of evaluation on $K_n$ contains $(z-t)K_{n-1}$, of rank $k_{n-1}$. Both the unshifted and the shifted copies of $K_{n-1}$ lie in $K_n$. This proves equality and identifies that kernel. In particular $U_n$ increases, so $n|U|-k_n$ is nonnegative and increases. If $c(U)$ is finite then $U_n\to U$.

The $K_n$ respect direct sums and meets and carry the sum of two inputs to an object containing the sum of their $K_n$'s. This proves additivity and submodularity in (1), first at fixed $n$ and then by the increasing limit. To see upper semicontinuity of $k_n$, pass to a subsequence realizing its upper limit along $U^{(i)}\to U$, with the rank distances to $U$ summable. The decreasing tail joins of $K_n(U^{(i)})$ are constant. Their intersection has rank at least that upper limit. Its evaluation lies in $U$, since the rank of the tail sum of the $U^{(i)}$ modulo $U$ is bounded by the corresponding tail of the summable series. All countable increasing or decreasing limits used here exist by rank completeness. This proves lower semicontinuity of $c$.

For the other direction of approximation let $B_n(U)$ be the smallest constant containing $v_n U$, with $\rho_n=|B_n|$. Put
$$
                     W^{(n)}=v_n^{-1}B_n(U).
$$
These decrease and contain $U$, by projection to prefixes. We claim
$$
                        |W^{(n)}|=\rho_n-\rho_{n-1}.                 \tag{7}
$$
Both the first and the last $n-1$ coordinates of $B_n$ project onto $B_{n-1}$, by minimality and $tU=U$. The map $x\mapsto(x_{i+1}-t x_i)_{0\le i<n-1}$ from $B_n$ has image in $B_{n-1}$ and kernel $v_n W^{(n)}$. This gives the lower bound. Conversely the width-one reduction of $v_n W^{(n)}$ is the first-coordinate copy of $W^{(n)}[0,1]$. The first projection of its full graph has an integral inverse onto that graph. Thus the intersection of $B_n$ with the first coordinate has rank at least $|W^{(n)}|$ by exactness for constants. This proves (7), with the evident convention at $n=1$.

Write $U^\perp$ for the opposite subobject represented by $X/U$, of rank $|X|-|U|$. This uses the opposite abelian category, without a choice of bilinear form. There the constants are the quotients by constants, $K_n(U^\perp)$ corresponds to the quotient by $B_n(U)$ and $e_n K_n(U^\perp)$ to the quotient by $W^{(n)}$. Thus (7) is precisely the opposite rank identity.

Suppose $c(U)<\infty$. Put
$$
              D_i(U)=K_i/(K_{i-1}+z K_{i-1}).
$$
It has rank $d_i$, since the two old spaces intersect in $zK_{i-2}$ for $i\ge2$ by removing the exterior zero coefficients. For a string $x(z)$ of $K_i$ take the $i+n-1$ coefficient maps of the tuple polynomial
$$
             (x(z),zx(z),\ldots,z^{n-1}x(z)).
$$
The span of all their images for all $i$, closed in rank, contains $v_n U$ since $U_i\to U$. Modulo the preceding images at degrees $<i-1$, each map factors through $D_i$. Hence
$$
          \rho_n\le \sum_{i\ge1}(i+n-1)d_i=n|U|+c(U).
$$
Here the sum identities follow from the rank formula and summation of its tails. Consequently $c(U^\perp)\le c(U)$. The same argument applies in the opposite category, since it used just the rank identity there, constant images and linear coefficient operations. It gives the reverse inequality. If just the opposite degree is assumed finite, start on that side. This proves duality also for infinite values. In particular for finite $c(U)$,
$$
             0\le |W^{(n)}|-|U|\le c(U)/n ,
$$
by (7) and the decreasing property.

## 4. Polynomial kernels

A polynomial kernel will mean a subobject
$$
               W=\{x\in X:v_{D+1}x\in E\},
            \quad E\subset X^{D+1}\text{ constant}.                 \tag{8}
$$
Take $D\ge1$ by padding. Every member of $\mathcal R$ is a coordinate projection of such a kernel by the equation description in Section 1.

For (8), $K_n(W)$ is exactly the system of coefficient strings $x_0,\ldots,x_{n-1}$ satisfying
$$
             (x_i,x_{i-1},\ldots,x_{i-D})\in E
                        \qquad(0\le i<n+D)                            \tag{9}
$$
with zeros outside the string. One inclusion follows by evaluation, the other by the first-coordinate test applied to the string of tuples in (9).

To show $c(W)<\infty$ impose (9) first only for the interior indices $D\le i<n$. This constant object contains the reversal of $v_n W$, since the corresponding tuples are scalar multiples of $v_{D+1}x$ for $x\in W$. Thus its rank is at least $n|W|$ by (7) and minimality of $B_n(W)$. The missing boundary constraints cost at most $2D(D+1)|X|$ in rank. This bounds $n|W|-k_n(W)$ independently of $n$. For any coordinate projection, add the entire discarded block and use submodularity of $c$ and additivity on direct sums. The projected degree cannot increase. This proves finiteness on $\mathcal R$.

For any $U$ of finite degree, its decreasing approximants $W^{(i)}$ in Section 3 are polynomial kernels. Thus
$$
                       K_n(U)=\bigcap_i K_n(W^{(i)}).
$$
This computes the coefficients by constant equations (9), with a decreasing limit allowed. The definition by the largest object will be useful when no finite presentation is given.

## 5. A lower height bound from paths in a linear relation

The key estimate is that for an arbitrary subobject $S$ of a polynomial kernel $W$, even if $S$ has no polynomial description, one has
$$
                     h(S)\ \ge\ n|S|-k_n(W)\qquad(n\ge1).            \tag{10}
$$

### Linear relations

First let $D=1$ in (8). Regard $E$ as a constant relation on $X$. Write a step $x\to y$ for $(y,x)\in E$. Thus $K_i(W)$ consists of paths
$$
                0\longrightarrow x_0\longrightarrow
                   \cdots\longrightarrow x_{i-1}\longrightarrow0 .
$$
Let $P_b$ be the points reachable in $b$ steps from zero, $Q_b$ the points from which zero can be reached in $b$ steps. Start both increasing filtrations at zero. Put
$$
    L_i=P_1\cap Q_i,\qquad
    C_i=\sum_{j=0}^{i-1} P_{j+1}\cap Q_{i-j},\qquad C_0=L_0=0.
$$
Here $L_i$ is the image of the first component and $C_i$ is the sum of all the component images of the paths. All these subobjects are constant. The kernel of the first component is the shorter path space. Hence $|L_i|=k_i-k_{i-1}=|W_i|$. Path manipulations below mean images of linear relations. Joining two partial paths at a common component uses the pullback of their projections, so no selection of linear sections is required.

There is a constant isomorphism
$$
              C_i/C_{i-1}\ \simeq\ (L_i/L_{i-1})^i,                  \tag{11}
$$
under which the successive components of the same path represent the same class in the respective copies. We include the details because (10) depends on retaining the coefficients of one path.

In $C_i/C_{i-1}$ the terms at positions $j$ are in direct sum, with respective factors
$$
 \frac{P_{j+1}\cap Q_{i-j}}
 {(P_j\cap Q_{i-j})+(P_{j+1}\cap Q_{i-j-1})}.
$$
Indeed, intersecting a new rectangle with the sum of the earlier rectangles and $C_{i-1}$ gives exactly the displayed denominator. For the upper inclusion the old sum lies in $P_j+Q_{i-j-1}$ when positions are ordered by increasing $j$. Intersect with $P_{j+1}\cap Q_{i-j}$ and use modularity. The reverse inclusion is by the two neighboring rectangles.

Each factor is a quotient of the path space by projection to position $j$, since the two partial paths can be joined. Its kernel is precisely the inverse image of $L_{i-1}$ under projection to the first position. In one direction subtract a shorter path with the same first value, padded by a final zero. The remaining path starts with zero and its $j$th value belongs to $P_j$. Conversely if the $j$th value can reach zero one step sooner, shorten the suffix to see that the first value belongs to $L_{i-1}$. If it is reachable one step sooner, use the shorter prefix after an initial zero, keeping the suffix. Subtract this path. The difference reaches zero at position $j$ and hence starts in $L_{i-1}$. For a sum of the two kinds of values lift both parts by paths and use subtraction, including the case of zero at position $j$. This proves (11) by the common quotient description.

Under (11), the projection of $W_i$ is precisely $v_i(L_i/L_{i-1})$. This follows by evaluating the path and using the identical classes of its components. The kernel on $W_i$ has rank $|L_{i-1}|$ and contains $W_{i-1}$, so equals it. Hence $W\cap C_i=W_i$. Indeed first intersect with each $W_l$, $l\ge i$, descending through the intermediate kernels, then pass to the increasing rank limit using finiteness of $c(W)$.

Cut $S$ by the constant filtration $C_0,\ldots,C_l$ for $l>n$. Its $i$th graded piece maps by (11) into $v_i(L_i/L_{i-1})$, hence has the form $v_i Z_i$ for some subobject $Z_i$ of the indicated quotient. By (6) its height is at least $(i-1)|Z_i|$. The unused quotient has nonnegative height. Replace $i-1$ by $\min(i-1,n)$ and take $l\to\infty$ using $S\cap C_l\to S$. This gives
$$
 \begin{aligned}
 h(S)&\ge\sum_{j=1}^n\big(|S|-|S\cap C_j|\big)\\
     &\ge n|S|-\sum_{j=1}^n |W_j|=n|S|-k_n(W).
 \end{aligned}
$$
This proves (10) for a linear relation.

### Higher order

For $D\ge1$ put $Y=X^D$ and use the constant relation consisting of pairs
$$
      ((x_0,\ldots,x_{D-1}),(x_1,\ldots,x_D))
                   \quad\text{with }(x_0,\ldots,x_D)\in E .
$$
Its polynomial kernel in the convention of (8) is $v_D W$. For the corresponding polynomial solutions, the same coordinate identities say that the components are
$$
                     x(z),zx(z),\ldots,z^{D-1}x(z)
$$
with $x(z)$ satisfying (9). Thus $k_{n+D-1}(v_D W)=k_n(W)$. Apply the linear-relation result with $n+D-1$ to $v_D S$ and use (5). This proves (10) without any degree loss.

## 6. Equality and arithmetic saturation

Suppose $c(U)<\infty$. Apply (10) to each decreasing approximant of $U$ in Section 3. At fixed $n$, $k_n(W^{(i)})$ decreases to $k_n(U)$. We obtain
$$
                  h(S)\ge n|S|-k_n(U)\qquad (S\subset U).            \tag{12}
$$
For the reverse bound on $U_n$ use (4) on the constant $K_n(U)$ with map $e_n$ of logarithmic operator cost $n-1$. Its kernel has rank $k_{n-1}(U)$ and height at least that rank by (5). Hence
$$
 h(U_n)\le (n-1)|U_n|-k_{n-1}(U)=n|U_n|-k_n(U).
$$
Equality follows from (12). All local loss terms in (4) therefore vanish for this evaluation. We have proved surjectivity in every one of the indicated windows. To use the result for different choices of measured places, note that (1) of AP-006.7 and the generic category are independent of (2) there. Establish the height equalities with the place at two, then apply (4) for the desired places.

Now $U_n\to U$ in rank, so
$$
 h(U)\le\liminf_n h(U_n)\le\sup_n(n|U|-k_n(U))\le h(U).
$$
The last inequality is (12). Specialization at fixed width is continuous for rank distance, proving the remaining assertion on the closure of the images. Summation gives (2) and (3).

For example, for the single column $v_d L$ on a constant $L$ one gets $k_n=(n-d+1)_+|L|$, hence $h=(d-1)|L|$. A general input can involve unrelated original flags and their graph relations. No common split of these flags is used. Even when $U$ is presented only by a projection of a polynomial kernel, its coefficient spaces are intersections of the constant systems (9) for the upper approximants.

**Two domains.** The function $c$ may be used on the complete rank closure of $\mathcal R$ with value $+\infty$ allowed. Indeed finite $c$ is closed under meets and joins, so the augmented angle inequality of AP-006.7 holds with $c$ by (2). All the height axioms there follow by the same layer proof. The finite-degree objects are dense on that closure. We do not infer equality with $h$ at infinite $c$, or generation of every finite-$h$ object by this one field coordinate. The proof assumes the arithmetic data of AP-006.7. On the original marks their balanced numerical consistency input remains external.

The [exact checks](../../computations/check_polynomial_height.py) compare the dimension and evaluation formulas with primitive Plücker degrees for fourteen rational polynomial systems, including a projected kernel and a nonminimal equation. The further tensor checks are explained in the [product calculation](polynomial-tensor-products-and-specializations.md). The argument for real-rank objects is a paper proof.
