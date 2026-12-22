# Smith tails for a cut in one common frame

**AP-007, two-flag comparison · Euler's team.** On the actual one-cut images of [AP-007.24b](one-cut-formula-for-the-full-mixed-determinant.md), a common signed frame suffices for exponentially small lower Smith tails. The maximizing column bases do not have to be prime-unimodular. The result still assumes one common frame, not arbitrary independently recoded columns.

## Use the successive score bands

Fix a prime $p$, an integral full-row-rank matrix $B$ with $m$ rows, and affine Gaussian signed scores $Z_i$ in a single frame, constants allowed. Use its commuting primitive cut cells, including finite comparisons and the product cut, as in [the balanced reduction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) and [the scalar comparison](scalar-disintegration-from-residue-ranks.md#1-criterion). In each physical cell the calculation is an ordinary coefficient matrix calculation, weighted by the cell's rank. The $N$ slots have the original independent common-frame law, the actual cutoff is $N\mu-N^{3/4}$, with $\mu=J/m$, and the depth is $h_N=\lceil N^{5/4}\rceil$.

At a fixed $N$, refine the physical frame by the comparisons $Z_i-Z_j$ in each slot and by the actual column-word cutoff predicates, all in this same signed frame. This is a finite family for each fixed $N$, with depth comparisons made for all depths at most $h_N$ before taking $N$ to infinity. There is no mesh limit. Nonconstant ties are null, while identical comparisons are kept literally. For each weak order of the base scores choose one $\mathbf Z_p$ basis, fixed across the depths being tested, compatible with the chain of saturated spans of successive column bands. On each quotient use Smith reduction of the columns entering at that band. Each new row $j$ has a score $g_j$ at which it enters and a corresponding Smith exponent $a_j$. The exponents lie in $[0,A]$ for a fixed $A$, since only finitely many weak orders occur. A column with score above $g_j$ has zero in this row. A column at $g_j$ has an entry divisible by $p^{a_j}$; lower columns have integral entries.

In each band choose original columns whose quotient images form a $\mathbf Z_p$ basis of that raw quotient lattice. This is possible by selecting from a generating set a basis modulo $p$ **in the quotient lattice itself**. The resulting block triangular matrix has determinant exponent $\sum_j a_j$. Its chosen scores are exactly the multiset of activation heights $g_j$, including ties. Thus a uniform activation in a random cell has mean $\mu$, by the rank integral.

Take products of these actual chosen columns and keep exactly those above the prescribed cutoff. By the variance bound for the sum of independent chosen scores, the mean omitted fraction is $\varepsilon_N\le\operatorname{Var}(g)/\sqrt N$. These products are a basis of their pivot-product lattice before trimming. Dropping one generator decreases image length by at most $h_N$. Let $X$ be a uniform clipped Smith exponent of the original cut image, with missing coordinates assigned $h_N$. Then
$$
                   \mathbb E X\le N\mathbb E a+h_N\varepsilon_N.     \tag{1}
$$
This compares with the determinant of the pivot-product lattice, not necessarily the determinant of the full uncut coefficient lattice. No new column type restriction is made.

## A lower bound in each word row

A product coefficient contributing to a fixed row word can lose its expected $p$-divisibility only in slots where the input score is strictly below the row's activation height. Outside slots where some two *distinct* scores are within $\tau>0$, a lost factor then spends at least $\tau$ of the total gap. Put $G=\sum g_j$ on this row word; write $N_\tau$ for the number of near-tie slots. Its admissible total gap is at most $(G-N\mu+N^{3/4})_+$. Therefore the original cut image is contained, in these auxiliary coordinates, in the diagonal lattice with rowwise exponent at least
$$
       b=\max\left(0,\sum a_j-A N_\tau
                   -\frac A\tau(G-N\mu+N^{3/4})_+\right).           \tag{2}
$$
Integer exponents may use the rounded-up value. These coordinates are for estimating the Smith list, not for replacing the original row projections. At each smaller depth, the raw image in the diagonal lattice is a submodule of the reduced diagonal image. Its minimal generator count cannot exceed that of the containing module: over $\mathbf Z/p^h$ this is the dimension of its $p$-torsion. Consequently the sorted clipped Smith list dominates the sorted lower exponents in (2). For large $N$, $b\le NA\le h_N$.

Let $q_\tau$ be the probability that some pair has gap $d$ with $0<d\le\tau$. Fixed affine Gaussian scores give $q_\tau=O(\tau)$: any pair with nonzero variance has bounded density; a fixed nonzero constant gap is absent at small $\tau$, and exact ties are excluded. Independently across the $N$ slots, the centered activation height has a quadratic bound on its log moment function at small argument, since it is bounded in absolute value by the maximum of finitely many affine Gaussian absolute values. The same bound holds for the bounded exponent $a$ and the indicator of a near tie.

To combine the terms, use $e^{u x_+}\le 1+e^{ux}$ with $u=sA/\tau$ and apply Hölder's inequality to the three centered sums (the exponent, the indicator and the activation height). Their dependence within a slot is immaterial. With (1) this gives, for small $s>0$ and small $s/\tau$,
$$
 \log\mathbb E e^{-s(X-\mathbb E X)}
 \le s h_N\varepsilon_N+sANq_\tau
       +C Ns^2(1+\tau^{-2})+\log 2+s(A/\tau) N^{3/4}.                \tag{3}
$$
The constant depends only on the fixed input. In the zero-exponent case omit the terms with $A$. With $\tau=s^{1/3}$, the limsup of the left side divided by $N$ is $O(s^{4/3})$. Exponential Markov then gives an exponentially small probability of $X\le\mathbb EX-\eta N$ for any fixed $\eta>0$. Equations (1)–(2) also give $\mathbb EX=N\mathbb Ea+O(N^{7/8})$: use $\tau=N^{-1/8}$ and bound the expected positive slack by $N^{3/4}+\sqrt{N\operatorname{Var}(g)}$.

## The same row blocks and the remaining limitations

For prescribed coefficient-coordinate projections into $L$ blocks, each projection commutes with the physical-cell decomposition. The projected modular images on each cell are quotients of the actual full modular image there. The [Smith projection argument](prime-and-real-costs-on-the-same-blocks.md#project-the-actual-image) applies with clipped exponents at the ambient depth; its comparison uses precisely these original projections. The assembly loss per ambient row is bounded by
$$
   \frac{\log L+\log\mathbb E e^{-s(X-\mathbb EX)}}s.
$$
Take $s=\max(N^{-3/8},(\log L/N)^{3/4})$ and $\tau=s^{1/3}$ in (3). The assembly cost is $O(N^{7/8}+N^{3/4}(\log L)^{1/4})=o(N)$ when $\log L=o(N)$. For the ordinary deficit use the actual generic ranks: the correction to the assembly estimate is $-h_N(\sum_t r(\pi_t I)-r(I))\le0$.

For a real common-frame test with a nonunit band, take $B=(e_1,e_1+p^k e_2,e_2)$ and scores $(2Z,Z,-Z)$ for one centered nonconstant Gaussian $Z$. On $Z>0$ the top pair costs $k$ at $p$; on $Z<0$ it is a unit. Thus $\mathbb E a=k/4$, despite the full uncut column lattice being unimodular. The cut mean is $kN/4+o(N)$; replacing it by the full uncut Smith mean would be false.

An extra exact column type is not free: for $B=I_2$, requiring balanced counts retains only $\binom{N}{N/2}/2^N=o(1)$ of the ambient rank even before cutting. Nor does the proof establish concentration for projections retaining exponentially few rows. It proves a property of the original common-frame cut with its actual marks, not of the separately count-restricted AP-007.25b chain or arbitrary incompatible frames.
