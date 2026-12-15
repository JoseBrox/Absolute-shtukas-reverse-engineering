# CP106-B. A six-row obstruction on actual replicated Boolean steps

[Checkpoint](../../checkpoints/CP-106-arithmetic-of-noncommuting-flags.md) · [Cycle determinant](six-cuts-and-the-arithmetic-obstruction.md) · [Python verifier](../../computations/CP-106/check.py) · [C++ calculation](../../computations/CP-106/cycle.cpp) · [Certificate](../../computations/CP-106/cycle.txt)

**Finite obstruction, with an exact computational part.** There is an actual six-step sample of the replicated balanced construction on $N=4096$ copies for which no choice of full lattice on the given rational configuration can simultaneously have exact pairs and satisfy the required successive-column inequality on that sample. The test uses six rows, three added columns, and integer entries at most two. This defeats all proofs that first establish those requirements separately on every sample. The statement concerns an open set of finite samples, not the expectation under the CP105 Gaussian distribution. In particular it does not disprove the limiting averaged comparison or the system in the released Lean work.

## 1. A weighted cycle with no singularities

Take $d=\dim E$ and $L_i\subset H_i\subset E$, $i=1,2,3$ with low dimension $k$ and high codimension $k$. Assume only that the off-diagonal $f_{ji}:L_i\to E/H_j$ are isomorphisms and that the lattice is exact on those pairs. Do **not** assume either triple is independent. Use $P,Q,R$ as in CP106-G Section 1. Here $P$ has blocks $(1,2),(2,3),(3,1)$, $Q$ the other three. All are integral isomorphisms in the indicated lattices, with $R=P^{-1}Q$.

Start with these six steps in low then high order, and append the columns of
$$
          v=\begin{pmatrix}
          1&0&0\\0&1&0\\0&0&1\\
          0&1&2\\1&0&1\\1&1&0
          \end{pmatrix}.
$$
The three low quotient outputs give unit pivots after splitting off the three low sublattices. On the remaining low inputs one obtains $P+Q'$ with just the $(1,3)$ block of $Q$ doubled. After using $P$ as a unit isomorphism, the three-cycle determinant calculation gives
$$
               \det(1+2 M),\qquad M=R^3|_{L_1},
$$
up to a unit sign. Since $M$ is an integral automorphism, this is an odd nonzero integer. The three increments are all one, and the first pair of added columns is primitive by the upper two off-diagonal unit pivots, as is the first column by itself. Thus the **whole** normalized prime-weighted index in the successive-column inequality is exactly
$$
                     d^{-1}\log|\det(1+2 M)| .                       \tag{1}
$$
This number only depends on the rational maps. Integral extensions in the ambient space cannot decrease it. The factor two avoids possible vanishing in the unweighted cycle test.

For $\alpha=k/d$, each low row has a single residual weight $1-\alpha$. Each high row has residual weight $\alpha$ to allocate among two entries. The entropy maximization on one such row gives additional cost at most $\alpha\log\sum_i|v_{ji}|$ beyond the binary entropy. Thus the required bound implies
$$
           d^{-1}\log|\det(1+2M)|\le 6 H_{\rm bin}(\alpha)
                                      +\alpha\log 12 .               \tag{2}
$$
Ignoring the column constraints here only makes the upper bound more permissive. For $\alpha\le1/6$ the right side is strictly less than $7\log2$, since $12<2^6$.

## 2. Formula on the replicated coefficient

Take the $N$th tensor power of a two-dimensional space with basis $e_1,e_2$. Put $g e_1=e_2$, $g e_2=-e_1-e_2$, so $g^3=1$. Take the first low step to be words with at most $a<N/2$ low letters $e_2$. Take the first high space to be spanned by all words **except** those with at most $a$ high letters $e_1$. Translate these two subspaces by $g^{\otimes N}$ and its square for the other two orientations. These are precisely flags of the three marked lines. The choices of complementary letters respect the filtration because changing a low letter by a multiple of the high one is triangular.

These steps occur for all sign amplitudes one and scalar center zero, at descending score thresholds $\pm(N-2a-1)$. The nearest scores have distance one from the cuts. Hence the same subspaces occur on a nonempty open set in the actual finite sample model, including with the harmonic weights. Each weighted absolute Gaussian has full positive support, and the independent center has full real support. No uniform probability of this event is assumed.

Let $\mathcal B$ be the subsets of $[N]$ of cardinality at most $a$. We have $d=2^N$, $k=|\mathcal B|$. Put
$$
 Z_{IJ}=\mathbf1_{J\subseteq I},\qquad
 S_{JJ}=(-1)^{|J|}.
$$
Use the low-letter subset $J$ to label input words in the first low space and the high-letter subset $I$ for the quotient words of the first high space. Use the same coordinates by cyclic transport in the other two orientations. The matrix of a forward block $(1,2),(2,3),(3,1)$ is $U=Z^t S$: each input low letter contributes $-e_1-e_2$ and the remaining inputs contribute $e_2$. For the reverse block the high letters contribute $-e_1-e_2$ and the others give $e_1$, so $V=(-1)^N Z S$. Both matrices have determinant a unit. Thus $M$ is similar over the integers to $(-1)^N (Z^{-t}Z)^3$. Formula (1) becomes
$$
        2^{-N}\log\big|\det(I+2(-1)^N(Z^{-t}Z)^3)\big|.              \tag{3}
$$
More generally the same matrix identity holds on a down-set of subsets with the complementary high cut defined by excluding those same high-letter subsets, provided the two extremes are disjoint.

## 3. Small rational blocks, with no integral splitting assumed

We include the Boolean-lattice reduction to make the large computation reproducible. Work over the rationals. On functions of $l$-subsets let $U_l$ send a function to the sum on immediate predecessors at level $l+1$, and $D_{l+1}=U_l^t$. Counting the one-element swaps and the unchanged term gives
$$
        D_{l+1}U_l-U_{l-1}D_l=(N-2l)I.
$$
Hence $U_l$ is injective below the middle, by the real inner product. The harmonic space $\ker D_j$ has dimension $m_j=\binom Nj-\binom N{j-1}$, with the negative bottom binomial zero. At each level through $a$ the image of the preceding up operator and the harmonic space form a direct sum. Consequently a basis is given by the strings starting with these harmonic bases, with the entry at level $i+j$ obtained by applying $i$ up operators divided by $i!$.

On a string starting at $j$, the down operator on entry $i$ is $(N-2j-i+1)$ times entry $i-1$, by induction using the commutator. Both $Z$ and $Z^t$ act separately on each truncated string since they are sums of divided powers of up and down respectively. For $m=N-2j$, $t=a-j$ their matrices on indices $0,\ldots,t$ are
$$
        B_{il}=\binom il,\qquad A_{il}=\binom{m-i}{l-i}
$$
respectively, using zero outside range. In particular we need no claim that the string bases are unimodular. The determinant in (3) factors over $\mathbb Q$ as the product, with multiplicities $m_j$, of the odd integers
$$
              b_j=\det(I+2(-1)^N(A^{-1}B)^3).
$$
All $b_j$ are integral and nonzero because $A$ is unit triangular. Dropping factors for a lower bound is therefore legitimate. The reduction is the classical up/down decomposition of the Boolean lattice, with the displayed normalization proved here.

## 4. Integer certificate

Set $N=4096$, $a=2016$, and retain only $j=a-t$ for $0\le t\le64$. With $l_t$ the certified lower bounds on $\log_2|b_{a-t}|$, the [data file](../../computations/CP-106/cycle.txt) supplies the following integer comparisons:
$$
 \begin{aligned}
   6\sum_{j=0}^a\binom Nj&\le 2^N,\\
   10^6\sum_{t=0}^{64} l_t
            \left(\binom N{a-t}-\binom N{a-t-1}\right)
              &\ge 8187539\cdot 2^N.
 \end{aligned}
$$
Thus the left side of (2) is at least $8.187539\log 2$ and its right side is less than $7\log 2$. The computation uses only $65$ small matrices of size at most $65$ and integer binomial coefficients. It never constructs the full tensor.

**Two checks.** The C++ program uses GMP integers, explicit upper binomial inversion and fraction-free elimination. The inverse entries are $(-1)^{l-i}\binom{m-i}{l-i}$ by the binomial theorem. It emits $t,l_t$, an absolute determinant residue modulo $1000000007$, and the running millionths of a bit per coefficient dimension. The independent Python verifier reads the claimed $l_t$, obtains $A^{-1}B$ by back substitution, and computes each determinant modulo $2^{l_t+3}$ by odd-pivot elimination. The smaller of the two opposite nonnegative residues is a lower bound on the absolute integer determinant. It checks this bound is at least $2^{l_t}$, recomputes all multiplicities and tests the displayed comparisons. No trust in the determinant residue column, in the C++ program or in floating-point arithmetic is needed for the latter verification. The Python program additionally compares five small full signed block determinants with the factorizations.

## 5. What follows and what does not

The noncommuting rank model cannot be made arithmetic by proving the desired bound separately for every configuration of sign amplitudes in the replicated construction, even with unlimited freedom to change the lattice subject to pair exactness. This is stronger than failure of a particular determinant metric. The finite sample has a forced local expense which exceeds the target.

A bound for the expectation could survive, since the rank and the index are averaged and entropy is concave. The example is not a proof of failure in the harmonic limit. Conversely an estimate after truncating at each fixed prime need not see this obstruction if mass escapes to large primes or large depths. A proof with uniform integrability would have to account for the actual distribution of these cycle determinants and the complementary samples, not just elementary covolumes.
