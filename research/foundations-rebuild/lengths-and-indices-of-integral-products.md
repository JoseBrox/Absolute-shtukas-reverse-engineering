# Lengths and indices of integral products

*Proof by Persistent. Audited for this edition against the [pinned outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cf3c9dd0bb0f55abd1d4acada3a202dba97b21ba/research/foundations-rebuild/lengths-and-indices-of-integral-products.md).*

**AP-007.14c.** The product on [arbitrary integral modifications](the-product-of-arbitrary-integral-modifications.md) has an exact length law. In particular every integral model of the same generic factor acts identically on lengths, even with no bound on its torsion exponents. The product of two isogenies has the expected rank-weighted index in the derived category. In the ordinary category there is an explicit correction from the first Tor of the source and target pairs.

The proof uses the finite subobject calculus, including the uniform kernel estimate of AP-007.14a. It does not require independent prime samples or decomposition into elementary divisors. We work throughout on disjoint supports.

## 1. Statements

Use the local towers, directed lengths $\ell(A:B)$, ranks $R$ and integral graph categories of [AP-007.14a](the-product-of-arbitrary-integral-modifications.md#1-statement) and [14b](derived-products-of-integral-relations.md#1-objects-and-supports). Write $\widehat T$ for the pure hull of a local tower $T$. For $M=S/S'$ with $S'\subset S$ set $\ell(M)=\ell(S:S')$. This length is additive and invariant under isomorphism by the graph and relative image rules.

**Local theorem.** For any $M$ and any tower $T$,
$$
                     \ell(M\otimes T)=\ell(M\otimes\widehat T).      \tag{1}
$$
If $\widehat T=\Lambda U$ for a generated rational subobject $U$ or one in their rank completion, then
$$
          \boxed{\quad\ell(M\otimes T)=r(U)\ell(M).\quad}             \tag{2}
$$
Here $M\otimes T=(S\diamond T)/(S'\diamond T)$. Infinite lengths are allowed with $0\cdot\infty=0$. We do not assume any global model for $M$. In (1) one need not assume any global model for $T$ either.

**Euler formula.** Let $E$ be the local realization of a global object of AP-007.14b of generic rank $r(E)$. For every $M$ of finite length the two terms below are finite and
$$
       \ell(M\otimes E)-\ell(\operatorname{Tor}_1(M,E))
                                            =r(E)\ell(M).            \tag{3}
$$
In particular if $E$ too has zero rank, the two lengths agree. This does not identify their underlying objects.

**Index formula.** In the generated global category write $i_p(u)$ for length of cokernel minus length of kernel at $p$ for an isogeny $u$ (a generic isomorphism). Set
$$
                  t_p(E,F)=\ell_p(\operatorname{Tor}_1(E_p,F_p)).
$$
For isogenies $u:E\to E'$ and $v:F\to F'$ we have
$$
 \boxed{\quad
     i_p(u\otimes v)=r(F)i_p(u)+r(E)i_p(v)+t_p(E',F')-t_p(E,F).
 \quad}                                                               \tag{4}
$$
All these quantities are absolutely summable with weights $\log p$. Thus (4) also holds for their global sums. Subtracting the change in $t_p$ gives the derived index. This includes arbitrary graph morphisms and reduces to the uncorrected rule on torsion-free pairs. The distinction matters for example for the isogeny $0\to O/pO$ locally with second factor $O/pO$. Its ordinary tensor has index one and the derived one has index zero.

## 2. A length function on towers

First suppose $p^m M=0$, so $S'\supseteq p^mS$ and $\ell(M)\le m R(S)$. In $b$ rows put
$$
      L(T)=\ell(M\otimes T)
           =\sup_N\left(w_N((S\diamond T)_N)
                              -w_N((S'\diamond T)_N)\right).
$$
By [AP-007.14a (1)](the-product-of-arbitrary-integral-modifications.md#1-statement) it is at most $b\,\ell(M)$ and is lower semicontinuous for convergence at every fixed level. In particular no topology on sets of elements is used.

The function $L$ adds on short exact sequences of towers. In fact the last term of such a sequence is flat by [AP-007.14b §4](derived-products-of-integral-relations.md#4-flatness-and-purity), so tensoring the sequence by $M$ is exact by its Tor sequence. In particular
$$
     L(T_1+T_2)+L(T_1\cap T_2)=L(T_1)+L(T_2),\qquad
                   L(p^jT)=L(T).                                    \tag{5}
$$
The second equality uses multiplication as an isomorphism onto its image. For $Q=\Lambda U$ a primitive lift in the generated domain, the primitive length formula of [AP-007.5c (1)](primitive-products-at-every-depth.md#1-statement) gives
$$
                        L(Q)=r(U)\ell(M).                            \tag{6}
$$
This holds on the rank completion too, by applying continuity at each finite level before taking the supremum. The lifts converge at fixed levels and ranks converge.

For a tower $T=gQ$ with $Q$ generated primitive and $g$ integral, the kernel $K=Q\cap\ker g$ is the generated primitive lift of $U\cap\ker g$. Additivity and (6) give
$$
                     L(gQ)=r(gU)\ell(M).                             \tag{7}
$$
We now show that all towers containing a fixed floor have the full ambient value. The difficulty is that convergence at individual levels only gave lower semicontinuity.

## 3. Uniform control of the unobserved length

Suppose $T\supseteq p^j O^b$. Write $A=S\diamond T$, $B=S'\diamond T$ and use a superscript $b$ for a direct sum of $b$ copies. Then
$$
          A\subseteq S^b,\qquad
          B\supseteq p^m A\supseteq p^{m+j}S^b .
$$
For $N\ge m+j$ the part of $L(T)$ missing from the depth-$N$ difference is
$$
 \begin{split}
        L(T)-\big(w_N(A_N)-w_N(B_N)\big)
             &=\ell(A\cap P_N:B)\\
             &\le b\,e_{N,m+j}(S)\longrightarrow0 ,                \tag{8}
 \end{split}
$$
where $P_N$ is the ambient floor and $e_{N,t}$ is [AP-007.14a (8)](the-product-of-arbitrary-integral-modifications.md#5-a-uniform-estimate-for-passing-to-arbitrary-towers). The first equality is the length lost under reduction by modularity. The bound is uniform in $T$.

Given $N$, approximate $T_N$ by the reductions of $gQ$ as in [AP-007.14a §2](the-product-of-arbitrary-integral-modifications.md#2-primitive-presentations-of-finite-subobjects), adding the entire floor $p^jO^b$ to each presentation. This is still a primitive presentation by adding unit inputs and gives $r(gU)=b$ in (7). The depth-$N$ differences converge by continuity. Now (8) and $N\to\infty$ give
$$
                  L(T)=b\,\ell(M)\qquad(T\supseteq p^jO^b).         \tag{9}
$$
This step allows arbitrary higher witnesses in the approximations while keeping $j$ fixed.

## 4. Saturation

For an arbitrary tower $T$ add $p^jO^b$ and use (5) and (9). They give
$$
            L(T\cap p^jO^b)=L(T),\qquad
            L\big(\{x\in O^b:p^jx\in T\}\big)=L(T).
$$
The latter towers increase to $\widehat T$ at each finite level by [AP-006.2 §4](../intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point), so $L(\widehat T)\le L(T)$. Conversely $T\cap p^j\widehat T=T\cap p^jO^b$ by purity. Apply (5) again to obtain
$$
                      L(T+p^j\widehat T)=L(\widehat T).
$$
The left inputs converge to $T$ at every fixed level. Lower semicontinuity gives the reverse inequality. This proves (1) for the bounded-exponent $M$, hence also (2) by (6).

For general $M=S/S'$ replace it by $M_m=S/(S'+p^m S)$. The lengths of $M_m$ increase to $\ell(M)$, since the additional denominator vanishes at every fixed depth for large $m$. The lengths after tensoring by any tower increase to the corresponding length by the identical argument, using $(S'+p^mS)\diamond T=S'\diamond T+p^m(S\diamond T)$. This proves (1)–(2) with the stated infinite-length convention.

## 5. Global modifications and isogenies

On either global domain a numerator $X$ has local pure hull $\Lambda_p S_X$ for $S_X$ its generic part. Indeed the inclusion holds before taking pure hulls and the ranks agree. Thus (2) applies to each numerator and denominator. For $E=X/U$ we have the exact sequence
$$
      0\longrightarrow\operatorname{Tor}_1(M,E)
        \longrightarrow M\otimes U\longrightarrow M\otimes X
        \longrightarrow M\otimes E\longrightarrow0
$$
locally, since $X$ is flat. This gives (3) and also bounds the two nonnegative terms there by $r(X)\ell(M)$ for the tensor and $r(U)\ell(M)$ for the Tor term.

For integral modifications $A\subseteq\Lambda_p S$, $B\subseteq\Lambda_p T$ with the same ranks as their hulls, (2) yields exactly
$$
 \begin{split}
 \ell_p\big(\Lambda_p(S\boxtimes T):A\diamond B\big)
        =r(T)\ell_p(\Lambda_p S:A)+r(S)\ell_p(\Lambda_p T:B).
 \end{split}                                                         \tag{10}
$$
Insert $A\diamond\Lambda_p T$ and use the primitive product identity for the upper endpoint. In particular **total modification length is additive after division by rank** for positive ranks. There is no assumption of a uniform exponent at a prime or over the primes.

Now use the generated global category. Every generically zero object has finite total length by [AP-004.1 §4](../intrinsic-comparison/adelic-subquotients.md#4-the-integral-category-and-maximality). For a bounded complex with zero generic homology put
$$
                  \chi_p(C)=\sum_i(-1)^i\ell_p(H_i(C_p)).
$$
The sum is additive in triangles of these complexes by the long exact sequence. Truncating into homology objects and applying (3) gives
$$
             \chi_p(C\otimes^{\mathbf L} F)=r(F)\chi_p(C).          \tag{11}
$$
In particular $\chi_p(\operatorname{Cone}(u))=i_p(u)$ for an isogeny of objects in degree zero. Factor $u\otimes^{\mathbf L}v$ through $E'\otimes^{\mathbf L}F$. Add the Euler characteristics of the two cones by the composition triangle. By (11) this gives $r(F)i_p(u)+r(E)i_p(v)$. On the other hand the homology sequence of the same composite cone gives $i_p(u\otimes v)$ minus the index on $H_1$. That last index is simply the target length minus the source length, as both Tor objects are generically zero. This proves (4). Every term used here is an alternating sum of lengths with finite total logarithmic weight, proving the summability claim.

The proof concerns the arithmetic length and the change of integral model. It does not impose an archimedean norm on every object of the graph category. Paper proof.
