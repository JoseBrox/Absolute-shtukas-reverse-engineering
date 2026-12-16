# CP116-X. A fourth flat cut has positive normalized 2-torsion

Main/D · F0.7a / F0.7b · [Ordered comparison](ordered-paths.md) · [Limits](ordered-limits.md) · [Checkpoint](../../checkpoints/CP-116-ordered-paths.md)

A [separate large-prime argument](flat-divergence.md) proves divergence of the full price at different cutoffs. This note gives a self-contained fixed-prime obstruction.

The [flat model](flat-triples.md) has zero extra torsion for every three-cut snapshot. We show a sharp change in this property when even **one** arm is allowed two simultaneous cutoffs. The scalar array used to detect this has only unit nonzero minors. The effect survives Gaussian normalization at a fixed prime and depth, with the original integral word lattices.

## 1. Statement

Let $E=(\mathbf Z^2)^{\otimes n}$ with $n$ odd, $b=2^n$. Give each position scores $+1,-1$ with high line the first axis, second axis or diagonal, as in CP114-G. Use word score divided by $\sqrt n$. The zero cuts of the first and second flags are complementary coordinate spaces $Y,Z$. In the third flag let $U$ be the cut at $+1$ and $U'$ the cut at $-1$. We take
$$
                L=2^j,\qquad j\ge3,\qquad n=9L^2+1.
$$
There are no ties at these thresholds. Then $U\subset U'$ and $\operatorname{rk}U+\operatorname{rk}U'=b$. Denote by $P$ projection onto $Y$ along $Z$. Consider the square map from $U\oplus Y\oplus Z\oplus U'$ to $E^2$ given by
$$
 (x,y,z,t)\longmapsto(x-y-z,y-t),\qquad
 B=\begin{pmatrix}1&-1&-1&0\\0&1&0&-1\end{pmatrix}.              \tag{1}
$$
This is a test of two differently shifted copies of the diagonal flag together with the other two flags. Changing the sign of the last column gives the second unit column if needed.

**Theorem.** Map (1) is invertible over $\mathbf Q$. Its finite cokernel $G_n$ satisfies
$$
                  b^{-1}\dim_{\mathbf F_2} G_n/2G_n>2^{-27}.     \tag{2}
$$
In particular, at every fixed depth $h\ge1$ the normalized truncated log size at 2 is at least $2^{-27}\log 2$. The lower bound is deliberately conservative.

Eliminate $y,z$ using the first output and $t$ using the quotient by $U'$. Up to signs and integral triangular operations the remaining map is
$$
                        U\xrightarrow{\ P\ } E/U'.               \tag{3}
$$
In fact the first output already has a section using $Y\oplus Z$ and on its kernel $y=Px$. All cuts are primitive in their adapted word frames. Thus the same calculation is valid over the residue field. For a small illustration use $n=3$ with the same thresholds. Then $U$ is the top word, and the bottom coefficient of its projection is, up to sign, $1-3=-2$. The issue in (2) is the proportion of dimensions affected as $n$ increases.

## 2. Rational nondegeneracy

We include the linear algebra to specify exactly how the flags are transported. For $V=\mathbf Q^2$ split the tensor power into summands $\operatorname{Sym}^d V\otimes(\det V)^s$ with $d+2s=n$. At each step the multiplication $V\otimes\operatorname{Sym}^d V\to\operatorname{Sym}^{d+1} V$ has a section by averaging the choice of one factor. The kernel for $d>0$ is $(\det V)\otimes\operatorname{Sym}^{d-1}V$ by $(v\wedge w)f\mapsto v\otimes wf-w\otimes vf$, checked on monomials. Both maps respect every basis and total weight grading. Determinant factors have score zero. Hence the decomposition respects all three filtrations and the projection $P$.

On an odd degree $d$ put $m=(d-1)/2$. In variables $X,Y_0$ for the two axes, $P$ retains monomials with exponent $k\le m$ of $Y_0$. Write $\ell$ for the largest integer with $d-2\ell>\sqrt n$, omitting a summand when no nonnegative such index exists. Thus $0\le\ell\le m$. The quotient by $U'$ is detected by coefficients of $(X+Y_0)^jY_0^{d-j}$ for $0\le j\le\ell$. As inputs in $U$ use
$$
               (d)_i (X+Y_0)^{d-i}Y_0^i,\qquad 0\le i\le\ell ,
$$
where $(x)_i$ denotes a falling factorial. In the retained monomials their coefficients are $\binom dk(k)_i$. Expanding $X=(X+Y_0)-Y_0$ and multiplying the output rows by nonzero signed factorials reduces the matrix to
$$
 \begin{aligned}
 \sum_{k=0}^m(-1)^k\binom dk(k)_i(d-k)_j
     &=\frac{(-1)^m d!}{(d-i-j)(m-i)!(d-m-1-j)!}.                \tag{4}
 \end{aligned}
$$
Indeed shift the alternating partial binomial sum by $i$ and use Pascal's identity, with $m-i<d-i-j$. After removing row and column factors this is a Cauchy matrix. A linear combination of $1/(d-i-x)$ vanishing at $0,\ldots,\ell$ has numerator of degree at most $\ell$ with $\ell+1$ roots, hence is zero, and taking residues gives zero coefficients. This proves invertibility on every summand.

## 3. A different decomposition in characteristic two

Let $V_a$ be the plane over $\mathbf F_2$ with the same three marked lines and scores $\pm a$. A direct sum below respects all three scored filtrations. There is an elementary identity
$$
 V_a^{\otimes 3}\ \simeq\
              V_a\oplus V_a\oplus (V_a\otimes V_{2a}).           \tag{5}
$$
Indeed take the symmetric cube quotient. The subspace of tensors invariant under permutation maps isomorphically to this quotient, because the four orbit sums have sizes $1,3,3,1$ in a word basis. Multiplication $v\otimes w\mapsto vw^2$ identifies the last term in (5) with this quotient, linearly over $\mathbf F_2$. In any basis it gives the four monomials with their indicated weights. The kernel of the quotient contains the two copies obtained by placing the alternating tensor in slots $1,2$ and $2,3$ with the free vector in the remaining slot. They are independent by expansion in either weight of multiplicity three. The alternating tensor has score zero in every basis. These maps split the gradings for each of the three adapted bases separately. In particular (5) commutes with the projection defined by the opposite first and second flags. Tensoring these splittings preserves the same assertions for total scores.

Track a random summand with probability proportional to dimension. At weight $2^i$ with $N_i>0$ copies, apply (5) repeatedly until one or two remain (one for odd, two for even). Each application always consumes two net copies of this weight and sends one to the next weight with probability $1/2$, independently at each split. With $N_0=n$,
$$
 N_{i+1}\mid N_i\ \sim\
    \operatorname{Bin}\left(\max(0,\lfloor(N_i-1)/2\rfloor),1/2\right).
                                                                    \tag{6}
$$
This is just dimension counting of actual direct summands. Stop before processing weight $L$. Consider the event
$$
      N_{j-2},N_{j-1}\text{ odd},\qquad N_j=3.                    \tag{7}
$$
On this event the tensor has the form $V_L^{\otimes3}\otimes R$. In $R$ there is exactly one copy each at $L/2,L/4$ and at most two at each lower power. Thus every absolute residual word score is at most $5L/4$. The scores are odd since at weight one there is one copy. At least three quarters of its word dimensions have absolute score less than $L$. Indeed a score at least $L$ requires both largest signs positive and the sum of the others at least $L/4$, giving probability at most $1/8$ by symmetry. Use the same estimate in the lower tail.

Write $D$ for the high diagonal vector of a large plane. Since $3L<\sqrt n<3L+1$, $U$ on this summand is exactly $D^{\otimes3}$ times the positive half of the residual diagonal scores. The next large score $L$ cannot reach the cutoff even with the whole residual range. Likewise the quotient by $U'$ sees only the bottom large word and the negative residual scores. In the first-axis residual word basis of $R$, condition on a score of absolute value less than $L$. Projection $P$ then keeps exactly those large words with zero or one low position. Their four contributions from $D^{\otimes3}$ to the large bottom diagonal quotient cancel in characteristic two, since both axes give the same class modulo $D$. This remains true before passing to the residual quotient, regardless of the choice of residual input. Only the residual coordinates with absolute score at least $L$ can contribute. Consequently (3) on the summand has kernel dimension at least
$$
          \left(\tfrac12-\tfrac14\right)\dim R
                       =\tfrac1{32}\dim(V_L^{\otimes3}\otimes R).
$$
This uses only an upper bound on the rank through the exceptional coordinates. It does not assume the two residual flags commute with every other flag.

## 4. A uniform probability and the scope of the obstruction

Let $\mu_i=n/4^i$. Then $\mathbb E N_i\le\mu_i$ and from (6)
$$
 \mathbb E|N_{i+1}-\mu_{i+1}|
 \le\tfrac14\mathbb E|N_i-\mu_i|+\tfrac12+\sqrt{\mu_i/8}.
$$
The mean shift from $N_i/4$ is at most $1/2$ and the conditional variance at most $N_i/8$. Induction gives $\mathbb E|N_i-\mu_i|\le2/3+\sqrt{2\mu_i}$ (a sharper constant is possible). At $i=j-3$ we have $576<\mu_i\le577$, so $500\le N_i\le652$ has probability greater than $1/2$ by Markov's inequality.

Under this last restriction the next binomial has between 249 and 325 trials. Its probability of being odd in $[101,185]$ exceeds $1/3$. Indeed parity is fair and the probability outside the interval is at most $(325/4)/23^2<1/6$ by Chebyshev. Given this success the next binomial has 50 to 92 trials and is odd in $[13,59]$ with probability greater than $1/3$ by the same calculation with $(92/4)/13^2$. Finally the number of trials is between 6 and 29. The probability of exactly three successes is at least $\binom{29}3/2^{29}>2^{-18}$ by the consecutive ratio. Hence the dimension proportion in (7) exceeds $\binom{29}3/(18\cdot 2^{29})$. Multiply by $1/32$ and use $\binom{29}3>18\cdot32\cdot4$ to obtain (2).

**Consequence.** A first block of four entries as in (1) fills the target rationally. For the grouped ordered experiment with those four marks first and their complements later, these marks already form the whole maximizing basis at strict two-level priority. Hence the first-depth loss persists even on taking the label limit, by the scaled-matrix calculation of [CP116-L (3)](ordered-limits.md), or by reducing the matrix modulo two after multiplying the delayed columns by two. This gives a positive cost on an ordinary flat Gaussian subsequence for the shifted duplicate experiment. It does not refute an entropy allowance. A positive contribution can be affordable. It rules out paying only scalar minor costs or using a common line and unimodular plane decomposition for these four marks. For the latter, on each such plane with three directions the two nested marks are zero, one common direction or full. Direct elimination in (3) with complementary coordinate marks gives only zero or unit Smith entries. The global square map could not then have the observed defect.

The rational calculation uses ordinary binary forms, related to the fixed-degree viewpoint of [CP107-R](uniform-powers-and-wronskian-ranks.md). Formula (5) is the small symmetric cube and Frobenius twist calculation, proved above without a modular representation classification. This is characteristic-two polynomial Frobenius. No identification with a Witt lift is used. Neither the [variance question](flag-balance.md) nor a mismatch between flat and harmonic limits is needed for the example.
