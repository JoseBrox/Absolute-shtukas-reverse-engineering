# The depth of the torsion correction

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8f8ce093a01ca03e637079215426f543dcc1ff9a/research/foundations-rebuild/the-depth-of-the-torsion-correction.md).*

**AP-007.15c.** For arbitrary objects $M,N$ of the local graph categories on disjoint supports, the first Tor of [AP-007.14b](derived-products-of-integral-relations.md) satisfies
$$
 \boxed{\quad d_{\operatorname{Tor}_1(M,N)}(t)=
                  \big(d_M(t)-r(M)\big)\big(d_N(t)-r(N)\big).\quad}  \tag{1}
$$
This computes the **whole profile**, including between consecutive integral depths. When the objects have rank zero, first Tor and ordinary tensor product have exactly the same profile. No isomorphism between them is needed.

Use the intrinsic profiles, component lengths $\lambda$ and ranks $r$ of [AP-007.15b](depth-profiles-of-integral-quotients.md), at a common component almost surely on a countable diagram. In particular copies of a test retain the very same profile. The rank on arbitrary local objects is additive in short exact sequences. Indeed [AP-007.15b (3)](depth-profiles-of-integral-quotients.md#1-statement) gives
$$
                         r(M)=\lambda(M/pM)-\lambda(M[p]),
$$
and the snake sequence has only finite lengths. This also applies when the full length of $M$ is infinite.

## 1. Bounded pairs

Use two presentations $M=X/U,\ N=Y/V$ in which the four towers contain floors in their respective ambient powers. The quotient in [AP-007.14b (1)](derived-products-of-integral-relations.md#1-objects-and-supports) for first Tor is
$$
  K/P,\qquad K=(U\diamond Y)\cap(X\diamond V),\qquad P=U\diamond V.
$$
It is another bounded pair. We compute its relative measure by [AP-007.15b §3](depth-profiles-of-integral-quotients.md#3-pairs-in-a-bounded-window), using the volume-lattice operations before the joint limits. We retain all the pairs and their relative measures used in the calculation. The passage through products and intersections is justified in that section by distance, in a window containing the sum of the two floor depths.

At that stage write $\otimes$ for the volume-lattice product. Relative to $U,V$ the gains of $X,Y$ have nonnegative heights $x,y$. Their measures are precisely the depth measures of $U,V$ relative to $X,Y$ by reversal of a pair. Integrals below use the product of these two measures, with their full row masses. For $s\ge0$, compute $K\cap P[s]$. In this intersection the two terms defining $K$ can separately be intersected with $P[s]$. By interchange they become
$$
                   U\otimes(Y\cap V[s]),\qquad
                   (X\cap U[s])\otimes V .
$$
Here $[s]$ means raising by $s$. Both terms contain $P$. The two gains above $P$ are the integrals of $\min(y,s)$ and $\min(x,s)$ respectively, by the two-chain formula. Their join has gain the integral of the maximum of these quantities by [AP-007.5b (11)](convolution-for-arbitrary-linear-systems.md#5-two-moving-cutoffs). Subtracting by modularity gives
$$
                 \operatorname{vol}(K\cap P[s])-\operatorname{vol}(P)
                               =\iint \min(s,x,y).
$$
The left side is the integral of depth capped at $s$ for the inclusion $P\subseteq K$, again by the two-chain formula. Thus its right derivative is exactly the product of the two tails. This calculation uses two moving chains at a time, with no simultaneous splitting assumption. Passing the integral identities to the component proves (1) on these pairs, which have zero rank.

## 2. Bounded exponent is enough

Suppose next that $M,N$ are killed by $p^m$, but the presenting towers need not contain floors. Use the epimorphisms $M\to M(j)$ of [AP-007.15b §4](depth-profiles-of-integral-quotients.md#4-general-quotients) and similarly for $N$. The component lengths of their kernels tend to zero. Indeed (6) there gives convergence of lengths after quotient by $p^m$, and these objects already have bounded exponent. In particular the ambient arities of the approximants can be kept fixed.

Here are the continuity details for Tor. If $A$ has finite length and $B$ has ambient arity $b$, then
$$
             \lambda(A\otimes B)\le b\,\lambda(A),\qquad
             \lambda(\operatorname{Tor}_1(A,B))\le b\,\lambda(A).
$$
The first bound follows from the profile product. For the second, first Tor is a subobject of the tensor with the denominator in a presentation of $B$, a tower of rank at most $b$. Thus an epimorphism on the first input with kernel length $\epsilon$ changes first Tor by a map with kernel and cokernel each of length at most $b\epsilon$ by the Tor sequence. Changing both inputs proves that
$$
                 L=\operatorname{Tor}_1(M,N)
                            \longrightarrow L_j=\operatorname{Tor}_1(M(j),N(j))
$$
has kernel and cokernel lengths tending to zero. These objects have arity at most the product of the two input arities in (1) of AP-007.14b and are killed by $p^m$.

For any map whose kernel and cokernel have length sum $\epsilon$, tensoring by a factor of arity $b$ yields kernel and cokernel of length at most $b\epsilon$ each. Factor the map through its image, using right exactness for the surjection and the Tor sequence for the inclusion. Hence for each fixed $q$ we have $\lambda(L_j^{\otimes q})\to\lambda(L^{\otimes q})$ by changing one copy at a time. By §1 these lengths for $L_j$ are the moments on $[0,m]$ of $d_{M(j)}d_{N(j)}$. Those bounded profiles converge a.e. to $d_M,d_N$ respectively by AP-007.15b §4. Taking the moments proves (1) by uniqueness of the decreasing right-continuous profile.

## 3. No exponent or finiteness hypothesis

Let $L=\operatorname{Tor}_1(M,N)$ with arbitrary inputs. It has component rank zero. In fact for a presentation $N=Y/V$ the exact sequence
$$
       0\longrightarrow L\longrightarrow M\otimes V
         \longrightarrow M\otimes Y\longrightarrow M\otimes N
         \longrightarrow0
$$
gives this by rank additivity and the product formula for profiles at infinity. Now [AP-007.15b (8)](depth-profiles-of-integral-quotients.md#5-the-kernel-of-multiplication) applied twice gives
$$
                L[p^n]\simeq\operatorname{Tor}_1(M[p^n],N[p^n]).
$$
Indeed first take the $p^n$ kernel on one side, then repeat on the other, since the first result is already killed by $p^n$. By §2 and the kernel rule of AP-007.15b, for $t<n$ this gives
$$
                    d_L(t)=\big(d_M(t)-r(M)\big)\big(d_N(t)-r(N)\big).
$$
This proves (1) at all depths.

For instance the actual correction in the [index formula for isogenies](lengths-and-indices-of-integral-products.md#1-statements) can now be computed at each endpoint as
$$
 t_p(E,F)=\mathbf E\int_0^\infty
            (d_{E_p}^\omega(t)-r(E))(d_{F_p}^\omega(t)-r(F))\,dt .
$$
All joint laws on the right are determined by the ordinary integer-window geometry. Replacing the average of the product with the product of averages could discard correlations. Paper proof.
