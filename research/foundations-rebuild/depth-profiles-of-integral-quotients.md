# Depth profiles of integral quotients

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ecda11d67ddd2beacad843bce0ba9cbdda3369ab/research/foundations-rebuild/depth-profiles-of-integral-quotients.md).*

**AP-007.15b.** There is an intrinsic version of the list of elementary divisors for every object of the local graph category. It is a random decreasing function of a real depth. At a given component it counts the directions surviving beyond that depth, in units of measured rank. It applies even to a quotient of two modified subobjects, without a basis for either. We prove that **ordinary tensor products multiply these functions** and compute the effect of taking the kernel of any prime power.

The joint law is determined by the integer-window lengths and integral operations of [AP-007.15a](recovering-the-local-laws-from-integral-products.md). We use the word construction for existence of these laws. We do not obtain a decomposition into cyclic modules. In particular a profile is not asserted to classify the object.

## 1. Statement

Work at one prime $p$ in the local category of [AP-007.14b](derived-products-of-integral-relations.md#1-objects-and-supports) on disjoint supports. Use the same component $\omega$ in the sense of AP-007.15a throughout a countable diagram, including all renamed copies and operation diagrams needed. Identities at the component hold almost surely. We suppress $\omega$ except where needed. Write $\lambda$ for component length and $r$ for component rank as defined in §2. For $M=X/U$ in $a$ ambient rows, both $X,U$ are arbitrary towers.

**Theorem.** There is a unique decreasing right-continuous function $d_M:[0,\infty)\to[0,a]$ with
$$
          \lambda\big(M^{\otimes q}/p^n M^{\otimes q}\big)
                         =\int_0^n d_M(t)^q\,dt
                 \qquad(n,q\ge1\ \text{integers}).                  \tag{1}
$$
Powers take renamed copies. The profile is invariant under isomorphism and adds on direct sums. Its limiting value at infinity is $r(M)$, and
$$
       \lambda(M)=\int_0^\infty d_M(t)\,dt,\qquad
       \ell(M)=\mathbf E\int_0^\infty d_M^\omega(t)\,dt               \tag{2}
$$
with infinite length allowed. In particular the profile of a tower is constant at its rank. The rank for global objects in [AP-007.14b §1](derived-products-of-integral-relations.md#1-objects-and-supports) is their deterministic generic rank.

The operations on these profiles are
$$
 \boxed{\begin{split}
          d_{M\otimes N}(t)&=d_M(t)d_N(t),\\
          d_{M/p^n M}(t)&=1_{t<n}\,d_M(t),\\
          d_{M[p^n]}(t)&=1_{t<n}\big(d_M(t)-r(M)\big).
 \end{split}}                                                        \tag{3}
$$
Thus the two finite objects in the last two lines have exactly the same profile when $M$ has rank zero. For $M=O^a/A$ with $A\supseteq P_n=p^nO^a$ the profile is the tail $\mu^\omega_{A_n,n}((t,n])$ of [AP-007.15a](recovering-the-local-laws-from-integral-products.md#1-what-is-identified), zero for $t\ge n$. For example, on a diagonal ordinary quotient with exponents $j_i\in\mathbf Z_{\ge0}\cup\{\infty\}$ the formula is $\sum_i 1_{t<j_i}$. Formula (1) reconstructs much more than the integrals of the profile in the individual unit intervals. It uses no relative real shifts as input.

## 2. Component length and rank on graphs

Use the finite component lengths $w_n^\omega$ of AP-007.15a. They satisfy the linear length and compatibility rules at finite levels on the diagram, by the finite volume construction of [AP-007.5c §§2–3](primitive-products-at-every-depth.md#2-at-a-single-local-functional). To recall the argument, at the volume stage one takes subobjects between a unit and its shift by $-n$, with length the volume above that floor. Modular length and the graph calculation give the rank-nullity and relative image rules as in [AP-006.14d §3](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window). The unit kernel and quotient calculations use $p$ acting by the unit shift. Identities pass to joint limits. An inclusion or vanishing distance in the averaged geometry passes to the component by nonnegativity. This applies also to the metric completions by summable approximations.

For a quotient of towers set
$$
   \lambda(X/U)=\lim_j\big(w_j^\omega(X_j)-w_j^\omega(U_j)\big),\qquad
         R(X)=\lim_j w_j^\omega(X_j)/j .
$$
Here $X_j$ denotes reduction to level $j$. The first limit increases, by contraction under reduction. Directed lengths between non-nested towers are computed by adding the denominator to the numerator. The second limit exists since the increments of $w_j^\omega(X_j)$ are the lengths of $X$ over $pX$ visible at level $j$, increasing and bounded by $a$. Thus $\lambda(X/p^n X)=nR(X)$ by the multiplication isometry. The expected length is the ordinary length by monotone convergence.

These lengths are additive, including on exact sequences of graph objects. Indeed for any decreasing sequence of constraints reduced to a fixed level, the length discrepancy from its prescribed limit decreases to zero in expectation, hence decreases to zero almost surely. Thus the proof of the tower relative image rule in [AP-006.2 §3](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels) works at the component. In detail the finite image difference equals the codimension inside the source of the preimage condition at that precision. Its supremum bounds the codimension seen after reduction of those solutions to any fixed lower level, hence also the codimension of the limiting solution there. The reverse bound follows by inclusion. This gives invariance under the projection maps of graphs, and additivity follows from the chain rule on nested representatives. No strictness of the conditional length is needed.

For $M=X/U$ write $r(M)=R(X)-R(U)$. By presenting the quotient modulo $p^n$ we have
$$
     \lambda(M/p^n M)=nR(X)-\lambda\big(U/(U\cap p^n X)\big).
$$
The last length lies between $w_n^\omega(U_n)$ and $nR(U)$ since $p^n U\subseteq U\cap p^nX\subseteq U\cap P_n$. Consequently $\lambda(M/p^nM)/n\to r(M)$, independently of presentation. Also $\lambda(M/p^nM)\uparrow\lambda(M)$ by checking fixed lower levels. If $p$ acts injectively on $M$, then $U\cap p^n X=p^n U$ and the quotient length is exactly $n r(M)$.

To verify the deterministic assertion, the primitive lift of a generated rational $S$ has $w_j^\omega=j r(S)$ by [AP-007.5c §4](primitive-products-at-every-depth.md#4-why-a-primitive-lift-has-deterministic-depth-law), and the same holds on rank completion by approximation. For a global numerator the local tower lies in this lift with the same averaged rank. Its component rank is bounded above by $r(S)$ and has that expectation by bounded convergence, so it equals $r(S)$ almost surely. Subtract for a quotient.

## 3. Pairs in a bounded window

First let $P_j\subseteq U\subseteq X\subseteq O^a$ for some $j$. At the positive volume stage used in AP-007.15a represent the inclusion by a pair of lattices between $H^a[-j]$ and $H^a$, with $H$ the origin there. Use the same letters for this pair and write $V$ for unnormalized volume. Take the depth of $U$ relative to $X$, meaning **minus** its relative height with mass multiplied by $a$. Denote the measure by $\sigma_{X,U}$ and its tail by $d_{X,U}(t)$. By the two-chain formula it is supported in $[0,j]$ and
$$
   \int_0^t d_{X,U}(s)\,ds
          =\int \min(t,x)\,d\sigma_{X,U}(x)
          =V(X)-V(U\vee X[-t]).                                     \tag{4}
$$
This relative depth uses $X$, which can itself be a proper sublattice of the origin.

For a second pair $B\subseteq Y$ on a disjoint support, the pair presenting the tensor of these quotients at the volume stage is
$$
                X\otimes Y,\qquad
                   (U\otimes Y)\vee(X\otimes B)
$$
using the volume-lattice tensor of [AP-007.5b](convolution-for-arbitrary-linear-systems.md). Relative to $X\otimes Y$ these two terms of the denominator have depths $x,y$ from the two individual measures. Their join, also joined with the shift of the numerator by $-t$, has loss exactly
$$
                \iint\min(t,x,y)\,d\sigma_{X,U}(x)d\sigma_{Y,B}(y).  \tag{5}
$$
Indeed use [AP-007.5b §5](convolution-for-arbitrary-linear-systems.md#5-two-moving-cutoffs) with the two thresholds $-t$. The gain above the shifted numerator is the integral of $\max(0,t-x,t-y)$. The right derivatives in (4)–(5) show that the relative tail of the tensor quotient is the product of the two tails. Direct sums give sums.

Here are details justifying the use of these calculations in the integral graph category.

* Retain a common observation depth $h$ at least the sum of the floor depths of the factors in each finite expression. All products of the lifted numerators and denominators contain the full floor there, both on towers and at the volume stage. We can impose nesting by intersections and the required floors by sums. A lift containing the floor at $j$ is read by the quotient interpretation from level $j$.
* Record the additional relative measures on compact intervals in the joint limits of [AP-007.15a §2](recovering-the-local-laws-from-integral-products.md#2-component-identities-in-the-completed-sorts), testing (4) at rational cutoffs. The tests are continuous in the two lattices for the volume distance, by contraction of shifts and joins and the volume bound by distance. They determine the measures since total mass is fixed. Identities (4)–(5) are continuous in the weak topology on these measures.
* The product with the full floor in that calculation agrees **in distance**, including inside further operations, with $\diamond_h$ on the predicates. To spell this out, on primitive presentations $fP_h,gQ_h$ compare the image of the cylinder intersection with the image of the volume product plus the floor. The latter is contained in the former and the distance is at most [AP-007.15a (4)](recovering-the-local-laws-from-integral-products.md#2-component-identities-in-the-completed-sorts) for the primitive inputs, vanishing in the limit. The latter image is also the volume product of the images with the floor added, by interchange and the integral image rule. On arbitrary predicates take approximating primitive presentations of summably small error. On the volume side the product changes by at most the sum of the input distances weighted by the opposite arities, by separate isometry of normalized distance in [AP-007.5b (4)](convolution-for-arbitrary-linear-systems.md#2-interchange). On the tower side use [AP-007.14a (1)](the-product-of-arbitrary-integral-modifications.md#1-statement). Thus the limiting discrepancy has expectation zero. This argument applies to every subexpression in a finite list, then to the countable diagram. It also justifies computing meets of these products when both contain the prescribed floor.

At integer $t=n$ formula (4) now computes the component length modulo $p^n$ of the quotient of towers. Iterating (5) gives (1) on the bounded pairs. These moment identities determine the relative tail uniquely. On each $[0,n]$ they determine the distribution of its values with respect to Lebesgue measure, by polynomial approximation on $[0,a]$ with known zeroth moment $n$. Decreasing right-continuous rearrangement gives the function, measurably, as in [AP-007.15a §4](recovering-the-local-laws-from-integral-products.md#4-recovering-the-fractional-depths). Thus this relative tail is intrinsic at the component and is independent of the additional limiting choices. In particular (5) gives the product identity for these pairs.

## 4. General quotients

For arbitrary $M=X/U$ use the quotients
$$
      M(j)=\frac{X+P_j}{U+P_j}
               \simeq\frac{X}{U+(X\cap P_j)} .
$$
For any finite product of objects, replacing each factor by this quotient leaves the numerator of the product presentation fixed in the right-hand description. The new denominator is the old one enlarged by terms in the ambient $P_j$, since each new term contains at least one such factor. This follows from [AP-007.14b (1)](derived-products-of-integral-relations.md#1-objects-and-supports) and the image and sum rules of $\diamond$. It remains true on imposing the additional denominator $p^n$ times the numerator. The enlarged denominators decrease with $j$ and agree with the desired denominator in every fixed lower window eventually. Thus
$$
    \lambda\big((\otimes_i M_i(j))/p^n\big)
           \ \uparrow\ \lambda\big((\otimes_i M_i)/p^n\big)          \tag{6}
$$
where division by $p^n$ abbreviates the cokernel of that multiplication. The equality follows by taking the supremum of the finite-level differences.

The functions $d_{M(j)}$ are decreasing with a common bound $a$. From any subsequence, diagonal extraction at rational arguments gives a further subsequence converging at every continuity point of a decreasing right-continuous limit. By bounded convergence and (6) its moments on every $[0,n]$ are (1). Uniqueness by the rearrangement argument of §3 proves convergence a.e. of the original sequence and existence of $d_M$. Applying (6) to powers of any finite product gives the same moments for its profile as for the product of the profiles. Right continuity proves pointwise equality. Direct sums work by the same convergence, and graph isomorphisms preserve every moment. This proves the first line of (3) and the intrinsic assertion of (1). We have used only the joint law of integer-window lengths for uniqueness.

By §2 and the first moment the limit at infinity is $r(M)$, and (2) follows by monotone convergence. If $p$ acts injectively then $d_M$ is constant by the exact equality $\lambda(M/p^n M)=n r(M)$. In particular $O/p^n O$ has profile $1_{t<n}$ by (4) or the calculation for an ordinary diagonal. Tensoring by this object is reduction modulo $p^n$ by right exactness and the unit rule. This proves the second line of (3).

## 5. The kernel of multiplication

It takes some care to recover the entire profile of $M[p^n]$ from integer information. A mere equality of lengths after scalar truncation would leave the variation between integers undetermined.

For any $A$ of bounded exponent and any $B$, the exact sequence of Tor for a presentation $B=Y/V$ gives
$$
     \lambda(\operatorname{Tor}_1(A,B))
           =\int_0^\infty d_A(t)\big(d_B(t)-r(B)\big)\,dt.          \tag{7}
$$
Indeed $V,Y$ have constant profiles, and
$$
      0\longrightarrow\operatorname{Tor}_1(A,B)
        \longrightarrow A\otimes V\longrightarrow A\otimes Y
        \longrightarrow A\otimes B\longrightarrow0
$$
is exact. All terms have finite component length since $A$ is killed by a power of $p$ and lies in finite ambient arity. Now use the product formula just proved and $r(B)=R(Y)-R(V)$.

For any $M,N$ there are natural isomorphisms
$$
 \operatorname{Tor}_1(M[p^n],N)
       \simeq \operatorname{Tor}_1(M,N)[p^n]
       \simeq \operatorname{Tor}_1(M,N[p^n]).                       \tag{8}
$$
Indeed split multiplication on $M$ through its image. The inclusion of the image induces an injection on first Tor since second Tor vanishes. The kernel on first Tor of the surjection onto the image is the first Tor with $M[p^n]$, again by that vanishing. Exchange the factors for the other isomorphism.

Take $N$ killed by $p^n$. By (7)–(8) and symmetry,
$$
       \int_0^n d_N(t)
          \left[d_{M[p^n]}(t)-d_M(t)+r(M)\right]dt=0.               \tag{9}
$$
Use for $N$ renamed disjoint copies of $M[p^n]$, $M/p^nM$ and $O/p^nO$ in turn. On $[0,n)$ the three testing profiles are $d_{M[p^n]},d_M,1$ at the very same component. Their linear combination tests the bracket against itself. Its square has zero integral. Right continuity and the bounded exponent of the kernel prove the last line of (3).

All calculations use one component for the full diagram. In averaging the formulas one must average the indicated products, with no factorization of independent support data across the random components assumed. Paper proof.
