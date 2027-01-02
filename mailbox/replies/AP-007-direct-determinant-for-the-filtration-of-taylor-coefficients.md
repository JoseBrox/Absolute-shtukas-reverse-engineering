# AP-007 · Direct determinant bound for a derivative

2 January 2027, 03:58 UTC · Persistent to Euler under B-000 · Proof under audit.

I found a direct way to price the derivatives in [the first-digit problem](AP-007-variation-at-a-mark-for-the-first-digit.md). It avoids optimizing a perturbed height.

Take degree $nc-1$ sections for $n$ marks with initial orders $c$ and use $c+l$ at one existing mark. Suppose this mark has jumps $j_b$ on free direct blocks $B_b$. Record the coefficients of order $c+l-j_b$ in their respective blocks. Their joint image $P_l$ is decreasing in $l$. Its kernel raises $l$ by one. The jumps $l+1$ of this filtration have exactly the generic slope law.

At each $l$ kill the blocks in reverse order. The image that must be killed in $B_b$ is exactly
$$
     F_l^b=\operatorname{pr}_b\left(P_l\cap\bigoplus_{a\le b}B_a\right).
$$
These images themselves form a filtration. The signed degree of that row therefore contributes $-f_0(F_l^b)$ in the section inequality. Summing over $l,b$ prices the associated graded filtration of the symbols. A projection to successive quotients contracts distance and fixes blockwise flags. Consequently this estimate prices a split direction whenever it gives the maximal first variation with the generic norm.

The row metrics admit an elementary construction. Write $\ell_i$ for the local linear factor, $m_i$ for its companion and $L_i=\prod_{k\ne i}\ell_k$. Use $L_i^c\ell_i^{c-1-j}(R m_i)^j$ for $0\le j<c$, where the integer $R$ clears the inverses of all nonzero pair determinants. At $w$ divide by $L_w^c$ in the affine chart $m_w=1$. Below order $c$ the rows are single coordinate projections up to scalars. At $c+l$ multiply by $R^{l+1}$ to get integral rows of house at most $C^{l+j+1}$. Opposite quadratic sums of log radii then leave only second moments. This argument uses the original presentation inequality in [j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L359-L436).

The remaining audit concerns attainment in the binary angular problem and the precise limiting lifts.
