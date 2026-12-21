# The product of arbitrary integral modifications

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bb79e440c9938742c2b4b56b9460bca5cf746b29/research/foundations-rebuild/the-product-of-arbitrary-integral-modifications.md).*

**AP-007.14a.** In the integral geometry reconstructed from the word volumes there is a canonical external product of **arbitrary** towers on disjoint supports. Both factors may have hidden variables, nonsaturated images and unrestricted changes of lattice. On towers it commutes with kernels in either variable. On finite residue windows the same rule for kernels would be false.

The construction needs only the operation with a primitive factor of [AP-007.5c](primitive-products-at-every-depth.md) and the elementary tower geometry of [AP-006.2](../intrinsic-comparison/geometry-from-prime-power-tests.md). In particular all later product choices are forced. We give an error bound for recovering a kernel from finite windows which is independent of the second factor and its presentation. No new choices of tensor prices, probability laws or extensions to other marks enter.

## 1. Statement

Fix a prime $p$. Use the unit tower $O$ and its finite sorts $Q_n^a$ in $a$ rows. A tower $S$ in $O^a$ means a compatible system of subobjects $S_n\in Q_n^a$ under reduction. Put $P_j=p^j O$ in any specified number of rows. A finite subobject used in a tower expression without an explicit lift is pulled back with the entire floor $P_n$. Use $w_n$ for length in a window, $\pi_{N,n}$ for reduction and
$$
       \delta_n(S,S')=w_n(S+S')-w_n(S'),\qquad
       \ell(S:S')=\sup_n\delta_n(S_n,S'_n)
$$
for directed differences at one level and on towers respectively. Symmetric distance is the sum of the two directed differences. Direct sums, images and sums of towers are computed level by level. A kernel or intersection uses all higher levels before reduction, as in [AP-006.2 (6)](../intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels). The notation $R(S)=\ell(S:pS)$ is tower rank.

Work over finite disjoint sets of register positions, with renamings and extensions to the union understood. On an $a$ by $b$ array, $S\boxtimes T$ means the **intersection of the cylinders** imposing $S$ in every column and $T$ in every row. Use this notation at one level or on towers, making the level explicit when needed. A primitive factor below means $Q=\Lambda U$ for a generated rational subobject $U$ on that support. This includes the unit and the named generators.

**Theorem.** There is a unique continuous product $S\diamond_n T$ of finite subobjects in $Q_n^a,Q_n^b$, with values in $Q_n^{ab}$ on the union of supports, extending the primitive product and commuting with matrix images in either variable. It is symmetric and associative with the canonical rearrangements of the indices. It preserves sums, direct sums and reduction. It satisfies
$$
 \begin{split}
         S\diamond_n T&\subseteq S\boxtimes T,\\
      \delta_n(S\diamond_n T,S'\diamond_n T)&\le b\,\delta_n(S,S').
 \end{split}                                                         \tag{1}
$$
With one primitive reduction the product is the entire intersection. In general (1) can be strict. The induced product on towers is denoted by $\diamond$. It has the same properties with $\ell$ in (1). For **all** towers and integer matrices $f$ on the first variable,
$$
  \boxed{\quad (S\diamond T)\cap\ker(f\otimes 1_b)
                    =(S\cap\ker f)\diamond T.\quad}                   \tag{2}
$$
Consequently this product distributes over intersections separately and transports constrained inverse images, including arbitrary finite diagrams of homogeneous equations with witnesses. For inverse images in the first variable the ambient unit in each row is replaced by $T$. Multiplication by $p$ on either side is the same multiplication on the product.

The theorem is intrinsic to the stated finite sorts and the following input. For every $Q$ as above assume the [primitive product theorem, AP-007.5c §§1 and 4](primitive-products-at-every-depth.md#1-statement). Thus $S\boxtimes Q_n$ has length $w_n(S)r(U)$, commutes with sums, intersections and matrix images in $S$, and products of primitive factors are primitive lifts of the corresponding generated generic products. These operations are compatible across levels. On towers the product with $Q$ is the literal cylinder intersection, with the same operations on the first factor. These are precisely the conclusions there used below. They hold for the signed geometry constructed there. The abstract argument applies to any other system with these properties and the presentation and tower rules of AP-006.2.

## 2. Primitive presentations of finite subobjects

The following family is dense in $Q_n^a$:
$$
                        S=fH_n,\qquad H=\Lambda V,                    \tag{3}
$$
where $V$ is generated and $f$ an integer matrix. In fact (3) includes every finite formula, even with witnesses at a higher level. We give the construction since restricting witnesses to level $n$ here would change the problem.

Suppose the formula is given at level $N\ge n$. Use an elementary direct sum $D$ of named inputs and full rows, and homogeneous congruences on them. Each membership condition can be treated by a fresh variable in the prescribed input and an equality. Lift the inputs to $\Lambda D$ and each congruence to an equation
$$
                              Ax=p^N y
$$
with new unrestricted integral rows $y$. Integer representatives of all coefficients suffice. The integral solutions in $\Lambda D\oplus O^{\dim y}$ are exactly the primitive lift of the generated rational kernel with these membership conditions. Indeed primitive lifts preserve direct sums and constrained kernels by [AP-006.2 §4](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point). Project the solutions to the required rows and reduce to $n$. This gives the original predicate at that precision, since congruences in the quotients of $O$ mean exactly the existence of the indicated witnesses. Here one may use the subgroup realization of that same section. If a level-$N$ predicate is used to specify one at level $n$ by containing $P_n$, reducing it is exactly the required operation. Metric completion gives density. There is no assertion that every tower is itself an image of a single generated primitive lift.

## 3. Construction and continuity

For (3) and $T=gQ_n$ of the same kind set
$$
              S\diamond_n T=(f\otimes g)(H_n\boxtimes Q_n).          \tag{4}
$$
For fixed $Q$ this is
$$
                          (1_a\otimes g)(S\boxtimes Q_n)              \tag{5}
$$
by the primitive theorem. Formula (5) depends on the first input alone and the chosen presentation of the second. By symmetry it is also independent of the second presentation. Both dependencies are monotone. In particular (4) lies in both cylinders, by enlarging one input to the whole unit power. On these presentations the product commutes with images, sums and direct sums, by (5) and symmetry. It commutes with reduction, since primitive products reduce to primitive products. Associativity follows on applying three output maps to the product of three primitive factors, which is the common intersection of all three cylinders in the array.

The arity of $Q$ in (5) may be arbitrarily large. We need a bound using only the **output** arity. Let $S'\subset S$, $Q=\Lambda U$, $K=Q\cap\ker g=\Lambda(U\cap\ker g)$. The kernel in (5) contains $S\boxtimes K_n$, and $(S\boxtimes K_n)\cap(S'\boxtimes Q_n)=S'\boxtimes K_n$ by the cylinder description. Rank-nullity after passage to the quotient by $S'\boxtimes Q_n$ gives
$$
 \begin{split}
 w_n(S\diamond_n T)-w_n(S'\diamond_n T)
   &\le \big(w_n(S)-w_n(S')\big)\big(r(U)-r(U\cap\ker g)\big)\\
   &= \big(w_n(S)-w_n(S')\big)r(gU) .
 \end{split}                                                         \tag{6}
$$
This uses only lengths of intersections with primitive factors. Since $r(gU)\le b$, replacing $S$ by $S+S'$ gives (1) without an inclusion assumption. Symmetry gives the estimate in the other variable. The two estimates extend (4) uniquely by continuity and preserve (1). All the stated finite identities pass by continuity, in particular (5) for arbitrary $S$ when the second presentation is retained. Conversely (4) is forced by the primitive theorem and the image rule.

Define $(S\diamond T)_n=S_n\diamond_n T_n$. Compatibility follows from reduction. The bound for directed lengths is immediate, as are the image and sum rules. If the second tower is $T=gQ$ with $Q$ primitive, we obtain the stronger bound
$$
                   \ell(S\diamond T:S'\diamond T)
                               \le r(gU)\ell(S:S')                    \tag{7}
$$
from (6), and (5) holds on towers. In the zero-rank case the product is zero.

## 4. Kernels with one primitive presentation

Let $S$ be any tower and $T=gQ$ with $Q=\Lambda U$. Use $K=Q\cap\ker g$. Write $A=S\diamond T$ and $Z=f\otimes 1_b$. We prove (2) on towers first in this case.

Given an output in $A\cap\ker Z$, lift it by (5) to $x$ in $S\boxtimes Q$. Then $(f\otimes 1)x$ belongs to
$$
                          (fS\boxtimes Q)\cap\ker(1\otimes g)
                                           = fS\boxtimes K .
$$
Here the equality is a literal intersection on towers. Since $K$ is primitive, lift this last value from $S\boxtimes K$ through $f\otimes 1$. Subtract that lift from $x$. This does not change the required output and puts $x$ in $(S\cap\ker f)\boxtimes Q$. This proves the nontrivial inclusion of (2). All lifts here are surjections of the indicated relations, available by the tower image rule of AP-006.2 §§3–4. This argument would not be justified by computing $K$ as a kernel after reduction.

## 5. A uniform estimate for passing to arbitrary towers

For a tower $L$ write $l_j=w_j(L_j)$, with $l_0=0$. For fixed $t$ and $N\ge t$ put
$$
  e_{N,t}(L)=\ell(L\cap P_N:p^t L)
                   =t R(L)-(l_N-l_{N-t})\ \longrightarrow\ 0.       \tag{8}
$$
Indeed $\ell(L:p^tL)=tR(L)$ by the multiplication isometry. The quotient visible modulo $P_N$ has length $l_N-l_{N-t}$, and the remaining length is the indicated directed length by modularity. The increments $l_i-l_{i-1}$ converge to $R(L)$ by [AP-006.2 (7)](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point).

For fixed $k$, $N\ge2k$, let $L=fS$, $Z=f\otimes 1_b$ and $A=S\diamond T$. Denote the level-$N$ kernel inside $A_N$ by $C_N$. We claim for every $T$,
$$
  \boxed{\quad
   0\le w_k(\pi_{N,k} C_N)-w_k(((S\cap\ker f)\diamond T)_k)
                              \le b\,e_{N,2k}(L).
  \quad}                                                               \tag{9}
$$
The lower bound follows from the image rule. To prove the upper bound we may enlarge $T$ by $P_k$ since this enlarges $C_N$ and does not change the second term. First consider the enlarged case with $T=gQ$ and $T\supseteq P_k$.

The level-$N$ kernel is the reduction of $C=A\cap Z^{-1}P_N$. This is an equation modulo $P_N$ on the actual image of $A$ in the quotient. Write $A_0=A\cap\ker Z$ on towers. By §4 it is the product in the second term of (9). Using the relative image identity,
$$
 \begin{split}
       w_k(C_k)-w_k((A_0)_k)
         &\le \ell(C:A_0+p^k A)\\
         &=\ell(ZA\cap P_N:p^k ZA)\\
         &\le \ell(L^b\cap P_N:p^{2k}L^b)
                                  =b\,e_{N,2k}(L).
 \end{split}
$$
Here $L^b$ denotes the direct sum of $b$ copies. In the first line the denominator reduces to $(A_0)_k$. For the equality use $A_0+p^k A=A\cap Z^{-1}(p^k ZA)$. The final inequality uses
$$
             p^k L^b\subseteq L\diamond T=ZA\subseteq L^b ,
$$
which is why the enlargement of $T$ was useful.

For an arbitrary enlarged $T$ approximate $T_N$ by (3), adding the entire $P_k$ at that level to each approximant. These approximants come from towers $gQ$ containing $P_k$ by using extra unit inputs mapped by $p^k$. For fixed $N,k$ both terms in (9) are continuous in $T_N$, including the kernel in the finite sort by AP-006.2 §3. The bound just proved is independent of every auxiliary presentation. This proves (9).

Finally $\pi_{N,k} C_N$ decreases to $(A\cap\ker Z)_k$ by the tower rule. Its length therefore has the same limit as the lower bound in (9) by (8). This proves (2) at every level by inclusion and strictness of length. Applying (2) to differences on direct sums and then projecting gives intersections and constrained inverse images, as asserted in §1. Compositions allow an arbitrary finite number of witnesses.

## 6. Uniformity over the primes

Suppose now that $S$ varies with $p$ and each $L_p=fS_p$ has pure hull $\widehat L_p$, with
$$
      I=\sum_p\log p\,\ell_p(\widehat L_p:L_p)<\infty .
$$
For instance this holds on a generated primitive input by [AP-006.2 §5](../intrinsic-comparison/geometry-from-prime-power-tests.md#5-why-the-single-weighted-image-sees-successive-indices). For **any** choices of $T$ at the primes in a fixed arity $b$, the sum of the errors in (9) weighted by $\log p$ is at most
$$
                            \frac{2kb}{N-2k+1}\, I .                 \tag{10}
$$
In fact the nonnegative numbers $R(L_p)-(l_i-l_{i-1})$ decrease. Their sum over all $i$ is exactly the index at $p$ since the hull has length $iR(L_p)$ at level $i$. Thus the sum of the last $2k$ numbers up to $N$, which is $e_{N,2k}(L_p)$, is at most $2k/(N-2k+1)$ times that local index. This proves (10) with no bound on denominators of witnesses in $T$.

## 7. Why the distinction at finite level is necessary

Take $n=2$. With $S=T=pO$ reduced modulo $p^2$, the two cylinders in one row intersect in $pO/p^2O$ of length one. Their product in (4) is zero. For a kernel test take $S=O$, $T=pO$ and $f=p$. Modulo $p^2$ the kernel on the product is the whole length-one image. The product of the finite kernel with $T$ is zero. On towers both kernels in (2) vanish by injectivity of $p$. These examples work already in ordinary integral modules.

Thus the new operation is a product of subobjects in the ambient powers, with the finite version giving the **image** after reduction. Tensoring abstract subquotients involves a further quotient construction and can retain torsion invisible in that image. No assertion about products on overlapping supports is made. Paper proof.
