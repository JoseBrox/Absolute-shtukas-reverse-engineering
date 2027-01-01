# Opposite lines on an arithmetic filtration

**AP-007.34x8j29a, 1 January 2027.** [Proof, 26 pages](print/opposite-lines-on-an-arithmetic-filtration.pdf) · [TeX](print/opposite-lines-on-an-arithmetic-filtration.tex) · [Checks](../../computations/support/opposite_lines_on_arithmetic_filtrations.py). Submitted for review.

## Which operation keeps both quotient maps?

In a measured arithmetic plane $E$ of determinant height zero, choose distinct lines $W,V$. Write $P,R$ for their heights with the sign of log covolume. Write $f$ for the weighted log index of their primitive generators and $a$ for the mean negative log sine of the angle between them. The map $W\to E/V$ and its opposite $V\to E/W$ have the same finite indices and real norm ratios. We have $P+R=f+a$.

Tensor the two maps separately. At exponent $k$ use the two original powered axis norms and quotient norms. In unit coordinates take the old cosine phase raised to $k$ and the new sine equal to the old sine raised to $k$. The resulting positive Gram matrix is determined by these requirements. The two integral conditions are the source lattice and the inverse image of the target lattice. The maps compose correctly under further powers. A single intermediate lattice inducing all four lattices, if required, is a further choice. Already for $(1,0),(1,2)$ the usual tensor square of the vectors has index two in the primitive lattice of their span, while the actual squared map has index four.

## The exact cost of the extra position

Let $x$ be a flag on the old row and $C$ its cost with the upper integral condition above zero and the lower one up to zero. Embed $x$ on $W^k$, with the extra position $V^k$ at zero on the same sample. Take $k/h\to t>0$ for the original factorial scale $h$. The cost on this embedding is
$$
 C(x)+t\int\big(Ps_++R(-s)_+\big)\,d\mu_x(s)
$$
where $\mu_x$ is the distribution of heights counted by rank. Restriction gives the first term in the integral and the quotient by the entire second position gives the other.

Suppose that the extra position carries the unmodified old row. On it let $j_1,j_0$ be the limiting normalized log norms of the two ideals multiplying the primitive lattice of $V^k$. For the infimum over **all** flags, equality with the infimum restricted to the embedded row holds universally at the same distance penalty exactly when
$$
             j_1\ge t(P-f),\qquad j_0\le -tR .
$$
[Theorems 3–5](print/opposite-lines-on-an-arithmetic-filtration.pdf#page=7) include quadratic and linear penalties. Projection changes direction at zero. The proof retains the cross terms between positive and negative heights. In any fixed scalar rank the corresponding two sign tests use successive minima of the residual quotient and kernel. The least total scalar log index is $t(P+R)$. The first map costs $tf$, so $ta$ is necessary and sufficient on the other position. This width differs from the sum of the two absolute changes from a reference.

## Individual labels versus a common test

For the unaltered two endpoints the test is $f\ge\max(P,R)$. If one minimizes a common average with one competitor and opposition preserves the weights, the test becomes $\overline f\ge\overline P$. Both statements are universal over targets.

For the [public signed-sum families](marked-determinants-and-the-height-of-a-complete-fibre.md) the common test always passes for the four-root cubic family $X$. It can fail for the two-root family $D$ and for the family of 196 lines. [Theorems 7, 8 and 11](print/opposite-lines-on-an-arithmetic-filtration.pdf#page=17) decide the individual cubic labels. In $X$ with $-B/C$ nonsquare, exactly two ratios admit a failure, $1/28$ and $28$, each at four of the twelve labels. For square ratios there are infinitely many examples, including $15=16-1$ with an extra outward change of $t\log(75/64)/12$ on one side. These are exceptions to an equality for this construction, with no adverse implication for the source bounds.

## The original integral tests

One may also put every old test on **both** positions. For either choice the original quotient profiles on the embedded target are recovered by removing explicit scalar terms and the whole second position where present. [Corollary 12](print/opposite-lines-on-an-arithmetic-filtration.pdf#page=25) keeps the integrated absolute error of [j29](line-tensors-and-the-profile-of-an-arithmetic-quotient.md) at the same penalty. This uses the given simultaneous arithmetic model and height estimate on the chosen field. The universal equality criterion above uses the unmodified residual row. It does not settle the effect of optimizing over both fully modified positions.
