# A Künneth formula at every depth

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9cb73d6b1178e8d69d6eaab2cdb78b31bb1ac5a8/research/foundations-rebuild/a-kunneth-formula-at-every-depth.md).*

**AP-007.15d.** For two bounded complexes of integral relations, the complete depth profile of every homology object of their derived product can be computed from the profiles of their homology. A priori a Künneth extension can change the depths of an object even when it preserves the total length. Here we prove that the extension remains exact under every further ordinary tensor product on disjoint supports. The proof uses associativity with a third factor as a test.

Work in the local category of [AP-007.14b](derived-products-of-integral-relations.md), at a prime $p$. As in [AP-007.15b](depth-profiles-of-integral-quotients.md) use the same component $\omega$ on the whole countable diagram. Write $\lambda$ for component length, $r$ for component rank and $d$ for the decreasing right-continuous profile. All tensor factors are on disjoint supports, using renamed copies when needed. Use homological grading.

## 1. Statement

For a bounded complex $E$ define Laurent polynomials
$$
     D_E(z,t)=\sum_i d_{H_i(E)}(t)z^i,\qquad
     R_E(z)=\sum_i r(H_i(E))z^i,\qquad
     K_E=(1+z)D_E-zR_E .
$$
**Theorem.** For $G=E\otimes^{\mathbf L}F$ the following identities hold almost surely, at every real depth $t\ge0$:
$$
 \boxed{\begin{split}
          R_G&=R_E R_F,\qquad K_G=K_E K_F,\\
          D_G&=D_E D_F+z(D_E-R_E)(D_F-R_F).
 \end{split}}                                                        \tag{1}
$$
In particular for $q$ objects $M_1,\ldots,M_q$ of rank zero,
$$
          d_{H_i(\otimes_j^{\mathbf L} M_j)}(t)
                    =\binom{q-1}{i}\prod_j d_{M_j}(t)
             \qquad(0\le i<q),
$$
with zero profile in the other degrees. The factor at each depth is computed before averaging.

There is a short exact sequence
$$
 0\longrightarrow\bigoplus_{a+b=i} H_a(E)\otimes H_b(F)
       \longrightarrow H_i(G)
       \longrightarrow\bigoplus_{a+b=i-1}
                       \operatorname{Tor}_1(H_a(E),H_b(F))
       \longrightarrow0 .                                           \tag{2}
$$
It remains exact after ordinary tensoring by **any** further object on a support disjoint from both. These exactness assertions hold globally too in the categories of AP-007.14b. We do not assert a splitting. The last line of (1) is precisely additivity of profiles in (2), by [AP-007.15b (3)](depth-profiles-of-integral-quotients.md#1-statement) and [AP-007.15c (1)](the-depth-of-the-torsion-correction.md). In general there is no such additivity in short exact sequences, as the inclusion of $pO/p^2O$ in $O/p^2O$ already shows.

## 2. The exact sequence without projectives

Use bounded representatives of both complexes with terms in the subcategory $\mathcal F$ of subobjects of unit powers, as in [AP-007.14b §3](derived-products-of-integral-relations.md#3-passing-to-bounded-complexes). Its objects are flat. Cycles, boundaries and kernels between these terms belong to $\mathcal F$.

First let $C$ be such a representative with all homology objects flat. Then
$$
       \bigoplus_{a+b=i} H_a(C)\otimes H_b(F)
                 \ \longrightarrow H_i(C\otimes F)                 \tag{3}
$$
is an isomorphism by the maps on cycles, with totalization understood. Here are details. In the double complex first take homology in $C$. The terms of $F$ are flat, giving $H_a(C)\otimes F_b$. The next page is the left side of (3) by flatness of $H_a(C)$. Each term on this page is covered by $Z_a(C)\otimes Z_b(F)$, where $Z$ denotes cycles. Those maps already give total cycles and factor on total homology through the stated tensor of homology objects, since the maps from a boundary in either factor give total boundaries. This uses right exactness and the surjections from terms onto boundaries. Thus all terms survive, and the maps in (3) induce the identity on the graded pieces of the finite filtration. This proves (3), naturally for maps of these complexes.

For general $E$ form a termwise epimorphism $P\to E$ from a direct sum of disks and complexes in one degree. Use one identity disk on each $E_i$, mapping by the identity and the differential, and one complex on each $Z_i(E)$ mapping into the cycles. This is surjective also on homology. Write $L$ for its kernel. Then $H_i(P)=Z_i(E)$ and
$$
          0\longrightarrow H_i(L)\longrightarrow H_i(P)
                       \longrightarrow H_i(E)\longrightarrow0
$$
is exact. In particular both $H_i(L)$ and $H_i(P)$ are flat since they belong to $\mathcal F$. Tensor this short exact sequence of complexes $L\to P\to E$ with the chosen representative of $F$. It stays termwise exact. Apply (3) to the first two, then take the long homology sequence. In each summand the cokernel on tensoring $H_a(L)\to H_a(P)$ by $H_b(F)$ is $H_a(E)\otimes H_b(F)$ and the kernel is $\operatorname{Tor}_1(H_a(E),H_b(F))$ by flatness of $H_a(P)$. This gives (2). Rank additivity and the rank and Tor formulas for objects give $R_G=R_E R_F$.

## 3. Testing profiles with a third factor

If the homology of $C$ is of bounded exponent, write
$$
                 \mathcal L(C)=\sum_i\lambda(H_i(C))z^i
                                   =\int_0^\infty D_C(z,t)\,dt .
$$
For an object $P$ of bounded exponent and profile $p_0$, formula (2) and the formulas for objects give
$$
                \mathcal L(E\otimes^{\mathbf L}P)
                                     =\int_0^\infty K_E\,p_0\,dt.   \tag{4}
$$
This uses only additivity of lengths. In general (2) puts a bound on exponents in this case since an extension of two objects killed by $p^m$ is killed by $p^{2m}$. The same calculation gives $\int K_E D_C\,dt$ when the second factor is any complex $C$ of bounded-exponent homology.

Here is the separation principle we use. If a coefficient function $g(t)$ is a finite linear combination of profiles, products of profiles and constants, it is determined by the integrals $\int g\,p_0\,dt$ with bounded-exponent test objects $P$. Indeed a product of profiles is a profile by AP-007.15b, and the constant one is the profile of the unit. Reducing the corresponding objects modulo $p^n$ gives their restrictions to $[0,n)$. Renaming preserves all profiles at the component. Thus if the indicated integrals vanish, linear combination of these very tests gives $\int_0^n g^2\,dt=0$ for every $n$. Right continuity gives the result. Only countably many tests are needed for a given finite list of identities, so all arguments can be made on a common set of components of full measure.

First we claim, for any object $N$ of bounded exponent,
$$
                     D_{E\otimes^{\mathbf L}N}=K_E\,d_N .            \tag{5}
$$
Use a further bounded test $P$. Evaluate $\mathcal L$ on the triple product in either order. For the left grouping in (5), the intermediate rank is zero, so (4) gives the integral of $(1+z)D_{E\otimes^{\mathbf L}N}p_0$. With the other grouping we use
$$
                  D_{N\otimes^{\mathbf L}P}=(1+z)d_N p_0
$$
by the two-object formulas of AP-007.15b–c, since both ranks vanish. Thus the same expression is the integral of $(1+z)K_E d_N p_0$. Cancel $1+z$ in the Laurent polynomials and apply separation. This proves (5) without assuming additivity of profiles in any extension.

Now compare the two groupings of $E,F,P$ for arbitrary $E,F$. Formula (4) with left grouping and (5) with right grouping give
$$
             \int K_{E\otimes^{\mathbf L}F}p_0\,dt
                    =\int K_E\,D_{F\otimes^{\mathbf L}P}\,dt
                    =\int K_E K_F p_0\,dt .
$$
Separation proves the claimed product of the $K$ polynomials. Substituting their definitions and the already proved rank formula gives the last identity in (1). For rank-zero objects iterate using $K=(1+z)D$ at each step. This proves the binomial formula.

## 4. Detecting exactness under all further products

In fact a short exact sequence $0\to A\to B\to C\to0$ in the local category stays exact on ordinary tensoring by all disjoint objects **if and only if**
$$
                             d_B=d_A+d_C
$$
at the common component almost surely. For necessity tensor by each bounded-exponent test $P$ and take component lengths. Formula (3) of AP-007.15b gives the separation tests of §3 for $d_B-d_A-d_C$.

Conversely, for a bounded-exponent $P$ the displayed identity and the product formula for profiles give equality of the three lengths in the tensor sequence. More precisely the middle length is the sum of the outer two. The sequence is right exact and all lengths are finite. The kernel on the left has expected length zero, hence is zero by strictness of the ordinary length. For any object $N$ reduce it first modulo $p^n$. The image of the kernel on the left in $A\otimes(N/p^nN)$ vanishes. By right exactness that kernel is therefore contained in $p^n(A\otimes N)$ for every $n$. The intersection of these subobjects is zero. Indeed on a presentation $X/U$ the preimages are $U+p^n X$, agreeing with $U$ eventually at every fixed level. This proves the equivalence.

Apply the criterion to (2) using (1). Globally the sequence is computed by the same construction. Exactness after tensoring holds on all local realizations and hence holds in the global category by joint faithfulness. These conclusions concern persistent exactness of the sequence under products, with no choice of splitting and no independence assumption on the random components of different inputs. Paper proof.
