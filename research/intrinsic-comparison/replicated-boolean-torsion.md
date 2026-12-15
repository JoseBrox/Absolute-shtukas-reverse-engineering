# CP106-T. Actual torsion in the replicated Boolean diagrams

[Checkpoint](../../checkpoints/CP-106-arithmetic-of-noncommuting-flags.md) · [Replacement arithmetic](arithmetic-of-one-flag-and-two-subspaces.md) · [Exact computations](../../computations/CP-106/check.py)

These tests concern the original CP105 product lattice at finite stages. They explain the distinction between changing the integral realization of a rational rank diagram and bounding its old integral indices. The counterexamples grew out of the focused second check of the Boolean inclusion matrices. None implies failure of uniform integrability of the normalized expectations.

## 1. The integer matrix

Fix three balanced directions $A,B,C$ on one replicated four-letter block with lines $e_1,e_2,e_1+e_2$. Conditional on a sample let $w_i>0$ denote the actual coefficients of the signs in the score, absorbing the harmonic weights and the absolute normals. Put $W=\sum w_i$, $w(I)=\sum_{i\in I}w_i$. At common down cutoff $a$ the high words of direction $A$ have $w(I)\le a$, where $I$ is the set of low letters in its basis. In the $A,B$ basis the second direction takes $w(I)\ge W-a$. Thus quotienting by the first two primitive steps leaves the middle rows $a<w(I)<W-a$.

In the last direction use high letter $e_1+e_2$ and low letter $e_2$. This gives the same primitive flag by integral triangularity. The columns on the surviving rows are
$$
                M_{I,J}=\mathbf1_{J\subseteq I},
                      \qquad w(J)\le a .
$$
For separate cutoffs use their individual bounds at the lower end, at the reflected upper end and on $J$. All these steps are literal integral maps. Nonunit invariant factors of $M$ are those of the sum in its saturation. For zero common score threshold the down cutoff is $(W+G)/2$ where $G$ is the scalar center in the same units. Every strict chamber of these examples has positive probability: the absolute normals on the independent factors have full positive support, and the independent center has full real support. The event size can depend very strongly on the number of copies.

## 2. Five copies and equal zero thresholds

Use weights $(1,1,2,2,3)$, $W=9$, $a=7/2$. For the cokernel use generators $y_I$ indexed by the rows, writing indices without commas:
$$
         123,\ 124,\ 34,\ 134,\ 234,\ 15,\ 25,\ 125,\ 35,\ 45.
$$
The four columns $13,23,14,24$ give $y_{123}=y_{124}=t$, $y_{134}=y_{234}=-t$. Column $12$ gives $y_{125}=-2t$. Columns $1,2$ give $y_{15}=y_{25}=t$. Columns $3,4$ give $y_{35}=y_{45}=t-y_{34}$. The constant column gives $y_{34}=2t$, and column 5 gives $2t=0$. These exhaust the relations. Thus the rational join is full but the integer sum has index two. On the whole 32-dimensional tensor the normalized loss at 2 is $1/32$. The replacement lattice for these three inputs gives exact sum because every subset of marked lines spans a primitive subspace.

## 3. No finite list of primes suffices even at equal thresholds

For any odd prime $p$ take $2p$ light weights one, one heavy weight $p$, and $a=p+1/2$. Write $L$ for light cardinality and $H$ for the heavy indicator. The rows have $H=1$, $1\le L\le p-1$ or $H=0$, $p+1\le L\le2p-1$. Columns are all light monomials through degree $p$ and $H$ alone.

Pivot the lower rows by all nonempty light monomials of degree at most $p-1$. Their submatrix is triangular with diagonal one. The remaining light monomials of degree $p$ vanish on the lower rows. Two more residual columns can be taken to be $1-H$ and $\sum_{j=0}^{p-1}(-1)^j e_j$, where $e_j$ is the sum of all light monomials of degree $j$ and $e_0=1$. Both vanish on the lower rows. This column change is unimodular modulo the pivot columns. On the upper rows they read $1$ and $(-1)^{p-1}\binom{L-1}{p-1}$. The latter vanishes modulo $p$ while $\binom Lp=1\bmod p$ there by $(1+x)^p=1+x^p$ in characteristic $p$. Thus the remaining constant column is redundant modulo $p$. In characteristic zero it cannot be in the span of the degree-$p$ columns, as averaging over light permutations would make $1$ proportional to $\binom Lp$ on two or more distinct light layers. The rank therefore drops modulo $p$.

## 4. No finite depth suffices even at 3 and equal thresholds

Fix $h\ge2$ and put
$$
       n=(3^h+1)/2,\quad a_0=3n-2,\quad r=n-2,\quad s=2n-1 .
$$
Take $2a_0=3^{h+1}-1$ light weights one, one heavy weight $2n$, and common cutoff $a_0+1/2$. The rows have $(H,L)=(1,a_0-x)$ or $(0,a_0+x)$ for $1\le x\le s$. The columns are all light monomials through degree $a_0$ and $H$ times light monomials through degree $r$.

Averaging on each orbit of the light permutations is integral over $\mathbb Z_{(3)}$. Indeed each orbit cardinality is $\binom{3^{h+1}-1}k$, a 3-unit by the coefficients of $(1+x)^{3^{h+1}-1}=(1+x^{3^{h+1}})/(1+x)$ modulo 3. Over the rationals these two projections commute with the incidence map by permutation symmetry, hence also over the local ring. The invariant part is therefore a direct summand as a map. Its columns evaluate $P(L)+H Q(L)$ in binomial polynomial bases of degrees $\le a_0,\le r$.

Change bases to $\binom{L-a_0-1}j$ and $\binom{a_0-L-1}i$, respectively. Translations and reflection preserve the lattice of integer-valued polynomials by the binomial identity and its inverse. The upper rows pivot $j=0,\ldots,s-1$ with a unit Pascal matrix, and higher $j$ vanish there. In the lower rows write $t=x-1$ and take successive integral forward differences at zero. The $Q$ columns pivot $i=0,\ldots,r$. For each remaining $P$ column the entry before differencing is $(-1)^j\binom{t+j+1}j$. Thus after removing the unit pivots and signs the residual square matrix is
$$
             K_{\ell k}=\binom k\ell,\quad
                n\le\ell\le2n-1,\qquad 2n\le k\le3n-1.
$$
It is invertible over $\mathbb Q$ by interpolation on $0,\ldots,n-1$ and $2n,\ldots,3n-1$. The first column of $(K^t)^{-1}$ consists of the binomial coefficients in degrees $n$ through $2n-1$ of
$$
              F(y)=\frac{\binom yn}{\binom{2n}n}
                     \prod_{u=1}^{n-1}\frac{2n+u-y}{u}.
$$
Indeed the lower-degree coefficients vanish and the prescribed upper values are $1,0,\ldots,0$. But
$$
              F(n+1)=\frac{n(n+1)}{2(2n-1)},\qquad
                   v_3(F(n+1))=1-h.
$$
The valuation follows from $2n-1=3^h$, $n$ a 3-unit and $v_3(n+1)=1$ for $h\ge2$. Hence some inverse matrix entry has at least $h-1$ powers of 3 in the denominator after cancellation. Smith form gives a largest exponent at least $h-1$. This transfers to the whole map by the direct summand.

## 5. Separate cutoffs can encode arbitrary Boolean matrices

There is a stronger universality phenomenon if the three thresholds may differ. Take $m$ light weights just above one, for instance $1+2^{-i-3}$, $1\le i\le m$, so the subset sums are distinct. Include the empty set and any list of distinct desired nonempty row masks $I$. For each listed mask add a selector of weight $L-w(I)$, with $L=4(m+1)$. Choose the middle band $(L-\delta,L+\delta)$ with $\delta$ smaller than half the minimum spacing of light sums and less than $1/4$. Each middle row uses exactly one selector and its prescribed light mask. With third cutoff $3/2$ only the constant and the light singleton monomials remain. Subtract the empty row and pivot the constant. The residual matrix is the prescribed zero-one matrix.

For masks $[m]\setminus\{j\}$ the matrix of ones minus the identity has cyclic cokernel of order $m-1$: subtracting the column relations makes all generators equal, leaving that single relation. Thus arbitrary prime powers occur. Again the result says nothing by itself about the measure of the exceptional sets.

**Consequence.** The original integral tensor data cannot be silently identified with the arithmetic choices in CP106-D. Even exact rational ranks of every row diagram do not specify the sum indices of the chosen integral subspaces. The replacement explicitly keeps the rational diagram and constructs the local data anew.
