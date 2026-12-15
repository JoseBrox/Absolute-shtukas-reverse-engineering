# CP107-H. The equal-dimension contribution in the harmonic model

[Checkpoint](../../checkpoints/CP-107-six-cuts-and-uniform-powers.md) · [Harmonic ranks](four-letter-filtrations.md) · [Six-row determinant](six-row-boolean-certificate.md)

The estimate here concerns the **original** harmonic weights and product lattice. No statement about changing to the uniform rank model is needed. Use the same two fixed thresholds $t_+\ge t_-$ on all three balanced flags. Rescale to unit scalar-center variance and unit sign variance. Let $G$ be the standard normal center, independent of the positive amplitudes
$$
          a_i=|Z_i|/\sqrt{i H_n},\quad H_n=\sum_{i\le n}1/i,
$$
where the $Z_i$ are independent standard normals. Let $k$ be the common low dimension and $l$ the common high codimension.

**Theorem.** For any fixed sequence of integral columns on the initial rows of these steps, let $D_n$ be the sum of the actual successive saturation losses on the product lattice, measured with $\log p$ at all primes and all Smith depths and divided by $2^n$. Then
$$
              \mathbb E[{\bf1}_{k=l}D_n]
                  =O\left(\frac{\log n}{\sqrt{n H_n}}\right).
$$
In particular this covers the CP106-B determinant itself on its complementary samples. The same estimate holds for any fixed bound $|k-l|\le M$, with a constant depending on $M$. Constants may depend on the fixed thresholds and columns. The prime and depth sums are completed **before** expectation and the replica limit.

## 1. A fine net of scores

Put $b=1/\sqrt{n H_n}$. In the last half of the indices the densities of $a_i/b$ are uniformly bounded below by an absolute positive constant on $[0,1]$. Partition this half into $M+1$ disjoint groups of comparable sizes for fixed $M$. In each group retain just those amplitudes at most $b$. With failure probability $O_M(n^{-5})$ each group contains an amplitude in **every** interval of a partition of $[0,b]$ into $\lfloor n/(C_M\log n)\rfloor$ equal intervals, where $C_M$ is large enough. This follows by independence, the exponential bound on the chance of missing one interval and a union bound. Moreover the total of the retained amplitudes in each group exceeds $c_M n b$ with the same probability bound, by applying the binomial lower-tail estimate to $[b/2,b]$ (or the exponential Markov bound on the sum of its indicators). For the unretained indices, including the early ones, all individual amplitudes are below $c_M n b$ except with probability $O_M(n^{-5})$ by Gaussian tails.

Write $\delta$ for the interval width. In one retained group the signed sums form a $4\delta$ net in the sense that consecutive gaps are at most $4\delta$ throughout their range. Indeed for sorted positive values $x_j$ the subset sums have gaps at most $\max_j(x_j-\sum_{i<j}x_i)_+$, by adjoining a translate each time. This maximum is at most $2\delta$ here, using the previous value alone. Passing to signs doubles gaps. Adding any other terms of size at most the current total does not enlarge the bound.

For the bounded-difference claim it is convenient to reserve a fixed number $m$ of indices at the very end with $2^m>M$, before performing this construction. Removing them from the groups changes none of the probability estimates. Use just one retained group and then add all remaining unreserved indices. For **each** choice of reserved signs there is a translated net covering $[-c_Mnb/2,c_Mnb/2]$ except on an additional event of probability $O_M(n^{-5})$, since the reserved total is at most $c_Mnb/2$ with this probability bound. Thus any interval there longer than $4\delta$ contains more than $M$ signed words, counted with multiplicity. For $M=0$ no reservation is needed.

## 2. Intersecting the two cuts and charging their cost

By symmetry of the signs $k$ and $l$ count scores above $t_+-G$ and $G-t_-$ respectively, up to null ties. Both cutoffs lie in the central interval of Section 1 except with probability $O_M(n^{-5})$ by the Gaussian tail of $G$. On the good event the bound $|k-l|\le M$ requires
$$
                |2G-t_+-t_-|\le4\delta .
$$
The density of $G$ is bounded, so the probability is $O_M(\delta+n^{-5})$.

Here a crude deterministic linear bound $D_n=O(n+1)$ suffices. For each of the finitely many starting steps use the basis of selected words from an adapted unimodular two-letter basis. In the standard tensor coordinates every word has Euclidean norm at most $2^{n/2}$ and gives a basis vector of the primitive step lattice. Starting normalized log covolume is therefore $O(n)$ by Hadamard, even summing over the fixed rows. Append each full column by the fixed row addition map on the external sum of the previously saturated space and one full coefficient. Removing its kernel and using that any primitive lattice in the standard Euclidean coordinates has covolume at least one bounds the new normalized height **plus** the log saturation index by the preceding height plus a fixed constant. This is the elementary covolume identity in CP107-P Section 5. Telescope. Since $n\delta=O_M(\log n/\sqrt{nH_n})$, the assertion follows.

## 3. What remains on unequal dimensions

When $k<l$ let $\mathcal A\subset\mathcal B$ be the corresponding low-word and quotient-word down-sets in the notation of CP106-B. The off-diagonal blocks, up to column signs and uniform signs, are the two rectangular incidence matrices
$$
       X_{IJ}={\bf1}_{J\subseteq I},\qquad
       Y_{IJ}={\bf1}_{I\subseteq J},\qquad I\in\mathcal B,\ J\in\mathcal A .
$$
Their restrictions to $\mathcal A$ are unit triangular. The first two added columns in CP106-B remain jointly primitive by the two off-diagonal pivots. The three-column loss is the log torsion order of the rectangular block map after the low pivots. The terminal space may require additional columns to be full. A bound for the complementary determinant alone cannot be substituted for an estimate of these rectangular maps.

Even a full extra Boolean layer does not ensure every pencil $X-cY$ of nonexceptional cyclic parameter is injective modulo every prime. Take seven equal amplitudes, $\mathcal A$ through size one and $\mathcal B$ through size two. In characteristic three take $c=2$ and the vector with entries one at the empty set and every singleton. On rows of size zero, one and two the values of $X$ on this vector are $1,2,3$ and those of $Y$ are $8,1,0$. They coincide after multiplication of the latter by two modulo three, though $1+(-1)^7 c^3$ is nonzero modulo three. Over the rationals the doubleton equations force all singleton entries equal and the empty entry equal to minus twice that common value. The singleton equations then force zero. This is a counterexample to that blanket pencil assertion only. It does not evaluate the expected loss of the specified three-column test.

The general unequal-dimension harmonic expectation remains open. The [uniform construction](uniform-powers-and-wronskian-ranks.md) takes a different route, passing to limiting rational ranks before constructing any integral data.
