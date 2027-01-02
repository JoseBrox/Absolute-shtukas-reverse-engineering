# Flags of linear forms at every digit

**AP-007.34x8j37, 2 January 2027.** [Paper, 18 pages](print/flags-of-linear-forms-at-every-digit.pdf) · [TeX](print/flags-of-linear-forms-at-every-digit.tex) · [Exact finite checks](../../computations/support/nested_flags_and_arithmetic_sorting.py). Submitted for review.

## Which flags fit on one sample?

Let $V$ be a vector of $m$ letters taking values in the integers of a number field $K$ on a finite sample. Assume [joint full norm](which-digit-filtrations-have-arithmetic-height-zero.md) on a bounded common set of digits of compact frequency support away from zero. At each frequency $\mu$ and digit $j$, put a nonnegative real filtration $A_{\mu j}$ on the $K$-space of linear forms in the letters. For every positive threshold $t$ require

$$
 (A_{\mu,j+1})_t\subseteq (A_{\mu j})_t.
$$

[Theorem 1](print/flags-of-linear-forms-at-every-digit.pdf#page=3) constructs one arithmetic filtration $X_V(A)$ on the original sample, preserving addition and distances. For two inputs, form the sum of squared differences of heights in any common adapted basis at a position. Sum over digits and integrate against $d\mu/\mu$. This gives the squared distance between the arithmetic filtrations. A single basis need not work at different digits. For instance the three upper lines can be $KE,KF,K(E+F)$ with successive pairs of heights $(6,5),(4,3),(2,1)$.

At each threshold the subspaces along the digits are a chain. Adding a sufficiently separated complete flag takes these chains to their associated graded spaces. This preserves distances among layers nested at each position. Nonpositive curvature then gives an isometry on their convex hull. To compare unrelated inputs, add the same decreasing sequence of scalar weights to both, separating the ranges for different digits. The comparison is exact when just one digit varies. Convexity of the difference of squared distances in each such factor gives equality on the whole array.

## Adding information at no arithmetic cost

[Theorem 7](print/flags-of-linear-forms-at-every-digit.pdf#page=13) uses independent uniform observations $U_i,T_i$ with $P_{U_i}(\Theta)=I(U_i)$ on the common set of digits. Read $V_i=U_i+W_i(T_i)$. Add a succession of nonnegative weights on blocks of coordinates, constant within a block and on its occupied positions. Use the ordinary sum of two filtrations at every step in the specified order. If the total increment is $c$ on every block, subtract $c$ from every final height. The output is legal, retains the total at each position, and has no larger integrated or regularized height. It may still mix the blocks. The proof cancels the information once on the whole uniform sample.

## A Gaussian consequence

Write $D$ for the sum of the integrals of the weights against $d\mu$. Suppose a joint Gaussian bound $D\log\sigma+B+o(1)$ is available at all real widths tending to infinity and penalties polynomial in $\log\sigma$. [Theorem 9](print/flags-of-linear-forms-at-every-digit.pdf#page=15) allows pullback by an integer matrix $C$ of full row rank, at an increase in $B$ of at most $D\log\|C\|$ for the Euclidean operator norm. An independent Gaussian of complementary covariance supplies the comparison.

* [Corollary 10](print/flags-of-linear-forms-at-every-digit.pdf#page=17) sorts $m$ profiles decreasingly at each position at cost at most $D\log(2m^2)$. One integer matrix works for every ordering.
* [Corollary 11](print/flags-of-linear-forms-at-every-digit.pdf#page=17) handles disjoint pairs in parallel. For the larger and smaller entries $a,b$ and a fixed $\theta\ge0$ per pair, the outputs are $\max(a-\theta,b)$ and $\min(b+\theta,a)$ at cost at most $D\log\sqrt 2$. The difference $a-b$ need not decrease down the digits.

Both rules keep both labels of a Gaussian integer and count the full tuple in $D$. They do not give the starting Gaussian estimate, or preserve prescribed local lattice pairings under a change of forms. No new Lean certification.
