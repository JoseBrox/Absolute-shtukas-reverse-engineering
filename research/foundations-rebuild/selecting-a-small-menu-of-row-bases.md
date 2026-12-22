# Selecting a small menu of row bases

**AP-007, two-flag comparison · Euler's team.** A feasible allocation of actual row bases admits a sparse realization with the same linear budgets. The statement starts **after** feasibility has been proved; it does not supply the two-flag feasibility or preserve a nonlinear determinant.

## Support bound

In the notation of [AP-007.25c's row allocation](the-coefficients-needed-at-the-joins.md#allocating-a-row-basis), let the first factor have rank $M$ and the second rank $n$. There are $Mn$ physical rows. The prescribed column weights are $0\le\alpha_i\le1$ with $\sum_i\alpha_i=M$; let $\rho_i=\alpha_i/M$. For every active $i$ there is a finite menu of actual admissible $n$-row bases. A menu item may record extra witness data along with its basis. Write $\lambda_{i,s}$ for the conditional probabilities on its items, and assume feasibility of the constraints
$$
 \sum_s\lambda_{i,s}=1,\qquad
 \sum_i\alpha_i\sum_s\lambda_{i,s}\mathbf 1_{j\in s}=1
                     \quad(1\le j\le Mn).
$$
One may impose an additional $b$ linear scalar budget equations as long as the enlarged system is feasible. A vertex of this bounded polytope uses at most
$$
                     \#\{\text{active }i\}+Mn-1+b                   \tag{1}
$$
positive probabilities. Indeed a linear dependence among the corresponding constraint columns permits a perturbation in both directions, contradicting extremality. One row equation is redundant modulo the column normalization equations, since each basis has $n$ rows. Inequality budgets can also be handled by including the active equations at the chosen vertex.

Let $k_i$ be the number of items used for $i$ at this vertex and let $S$ be the random item conditioned on $i$. The finite entropy bound and concavity of the logarithm give
$$
 H_{\rm Sh}(S\mid i)
   \le \sum_i\rho_i\log k_i
   \le \log\bigl(1+(Mn-1+b)\max_i\rho_i\bigr)
   \le \log(1+n+b/M).                                                 \tag{2}
$$
At rational data there is a rational vertex. One can optimize a single real affine objective by choosing a vertex of the optimal face without adding a budget equation. The ordinary unrestricted menus in 25c are feasible by its proof, but that proof does not give feasibility for menus constrained by both flags or by additional prime-witness conditions.

## Exact realization of the chosen type

For rational data choose an outer word length $q$ so that every $q\rho_i\lambda_{i,s}$ is integral. A fixed column word of type $\rho$ has exactly
$$
               \prod_i \frac{(q\rho_i)!}
                                   {\prod_s(q\rho_i\lambda_{i,s})!}
$$
assignments with the specified type of decorations, by counting the positions of each label independently. Its log divided by $q$ tends to the left side in (2) by Stirling's formula. Every chosen basis is an actual menu item. The total incidence of every physical row is $q/M$ by the allocation equations. By choosing $q$ so the item counts are also multiples of $n$, each member of each basis may be read equally often; the resulting row frequency is $1/(Mn)$. Concatenating words of the same type keeps the type exactly. Restriction retains the chosen items on the retained slots but need not keep their frequencies unless those counts are retained.

When the first factor is itself an $a$-fold power, (2) is a bound of $\log(1+n+b/M)/a$ per original slot, after the outer type limit at each fixed $a$. It tends to zero if the numerator is sublinear in $a$. This is an upper bound for **one selected allocation**. It is not an upper bound for the maximal conditional entropy in 25c.

## A determinant not preserved by sparsification

Take first-factor columns $e_1+e_2,e_1-e_2$ and a second factor of rank two with dual basis $f_1,f_2$. In the product basis the four contracted rows at each column are $f_1,f_2,\pm f_1,\pm f_2$. The four available bases $12,14,32,34$ have determinants of absolute value one. Their uniform mixture and the half-and-half mixture of just $12,34$ have identical row incidences. At $\alpha=(1,1)$ they also satisfy the allocation equations. They agree on the mean log absolute minors and on every mean prime valuation.

At either fixed first-factor column, the four contracted rows have Gram determinant $(t_1+t_3)(t_2+t_4)$ at positive row prices $t_j$. In its Cauchy–Binet expansion the two selected bases contribute only $t_1t_2+t_3t_4$. At $t_j=1$ the full sum is four and the shortened sum is two. Thus selected menus with unchanged additive budgets cannot replace the original determinant sum just by discarding unused bases. More is needed to preserve the joint raw image or the real comparison.
