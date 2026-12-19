# Exact arithmetic mass on rank-zero packets

**Proved and independently reviewed on the ordinary CP121-C quotient.** In the normalized-rank-zero subcategory, total fixed-layer mass is additive on short exact sequences, allowing the value $+\infty$. The finite-mass objects form a Serre subcategory there: they are closed under subobjects, quotients, and extensions. Every short exact sequence in that finite-mass subcategory can be represented by an actual stage-exact sequence in which all three raw normalized log orders converge to their fixed-layer masses. Finite mass without the rank-zero restriction is not closed under quotients.

## Set-up and stage representatives

Fix the packet sizes $b_n$, the common nonprincipal ultrafilter $\mathcal U$, and the arithmetic Serre quotient from [CP121-C](completion-boundary.md#2-a-replacement-with-a-complete-generic-fibre). An object of normalized rank zero is represented by its stage torsion subgroups: the quotient by stage torsion is free of negligible normalized rank and is therefore negligible at every fixed prime.

For a finite abelian stage group $G_n$, write $G_{n,p}$ for its $p$-primary subgroup and put
$$
L_{p,h}(G_n)=\log_p|G_{n,p}/p^hG_{n,p}|,\qquad
M_p(G)=\sup_{h\ge1}\lim_{\mathcal U}\frac{L_{p,h}(G_n)}{b_n},\qquad
M(G)=\sum_p(\log p)M_p(G).
$$
These are the fixed-depth lengths and their nonnegative sum from the [tensor-tail comparison](packet-tensor-torsion-tails.md). Their invariance uses only each fixed prime and depth, not interchange with a moving cutoff.

Any short exact sequence in the normalized-rank-zero quotient is isomorphic to the image of an actual stage-exact row of finite groups. To see it, choose a torsion representative $B$ of the middle. Lift the left subobject to a subgroup of this representative, as in the Serre-localization argument in CP121-C: represent its inclusion by an actual image after a negligible denominator and pull back to $B$ if the target has been quotiented by a negligible subgroup. An actual subgroup $A\subseteq B$ then represents the subobject, and exactness of localization identifies the quotient with $C=B/A$.

## Exactness after taking all fixed layers

For an exact row $0\to A\to B\to C\to0$ of finite abelian $p$-groups, suppress $p$ in $L_{p,h}$. For nonnegative integers $h,k$,
$$
L_h(B)\le L_h(A)+L_h(C),\qquad
L_{h+k}(B)\ge L_h(A)+L_k(C).
$$
For the first inequality, the kernel of $B/p^hB\to C/p^hC$ is an image of $A/p^hA$. For the second, multiplication by $p^h$ defines a map $C\to B/p^hA$: any two lifts differ by an element of $A$, which is killed after multiplication and quotienting. The image of $p^kC$ is the image of $p^{h+k}B$ in this quotient. Hence
$$
|p^{h+k}B|\le |p^hA|\,|p^kC|.
$$
Together with $|B|=|A||C|$, this is the second inequality.

[CP111-D §1](column-degree.md#1-actual-arithmetic-data) proves additivity for pointwise exact rows of finite stage groups. Here the exact row has first been lifted from the rank-zero quotient, and the next section constructs simultaneous tight representatives for any finite-mass row.

Apply these inequalities to the actual stage row and take normalized ultralimits at fixed depths. The first gives $M_p(B)\le M_p(A)+M_p(C)$. The second gives the reverse inequality by letting $h=k$ grow. This remains valid with infinite limits because the terms are nonnegative and monotone in depth. Summing the equalities over primes gives $M(B)=M(A)+M(C)$, including infinite values. Finite mass is therefore closed under subobjects, quotients, and extensions inside the normalized-rank-zero subcategory.

## Tightening the three terms at once

If the mass of the middle object is finite, apply the [diagonal truncation](packet-tensor-torsion-tails.md#when-a-bounded-representative-exists) to the middle stage packet alone. This removes a negligible subgroup $D_n\subseteq B_n$ and gives $B'_n=B_n/D_n$ whose raw normalized log order has ultralimit $M(B)$. Quotienting the original row by $D_n$ gives the exact stage row
$$
0\longrightarrow A_n/(A_n\cap D_n)\longrightarrow B_n/D_n
\longrightarrow C_n/\operatorname{im}(D_n)\longrightarrow0.
$$
The discarded end groups are negligible subquotients of $D_n$, so all three packet classes and both arrows are preserved. The two normalized end orders are bounded above by the middle order and add up to it at each stage. Their limiting values are at least their fixed-layer masses, by taking finite subsums. Since those masses add to the limiting middle order, both limiting inequalities are equalities. Thus all three representatives have zero escape simultaneously while the stage sequence remains exact.

## Limits of the comparison

In the *full* quotient, two free packets in the stage row
$$
0\longrightarrow\mathbb Z^{b_n}
\xrightarrow{\ p^n\ }\mathbb Z^{b_n}
\longrightarrow(\mathbb Z/p^n)^{b_n}\longrightarrow0
$$
have torsion mass zero, but their cokernel has infinite mass at $p$. This is precisely where the rank-zero condition is used. Even inside rank zero, exactness here is an assertion about the sum of all fixed layers, not a claim that the truncation at a single depth is exact.

The [finite replay](../../computations/check_packet_torsion_exactness.js) checks the two inequalities on cyclic-by-cyclic extension presentations. The exactness theorem itself is proved by the stage argument above. No Lean verification, real-place degree, or global height comparison is claimed.

The [external tensor index](packet-virtual-index.md) uses this exact mass on the kernel and cokernel of maps to obtain a product rule with a Tor correction. The correction concerns morphisms in the ordinary packet quotient, not degree at the real place.

For simultaneous marked comparisons, the [two-flag theorem](packet-tight-marked-flags.md) goes beyond a single row. The double-graded cells can be realized together in one tight ambient after recomputing intersections, and there is a concrete obstruction to preserving every old overlap by literal pushforward.
