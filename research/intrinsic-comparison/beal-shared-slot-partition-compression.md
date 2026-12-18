# Sharp block compression for the actual shared Beal slots

This is a same-column result in the actual localized Witt rings of OpenAI's *Beal's conjecture and primes of order three*, pinned at [d8a83e95f2784780115951f4e26343f0de305676](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex), raw TeX SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a. Use the [common-column tests and profiles, lines 1111–1171](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1111-L1171), [normalization, lines 1221–1241](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1221-L1241), and [actual lifts and layers, lines 1418–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1418-L1510). This extends the [integral gluing calculation](beal-integral-slots-and-jet-stability.md) from scalar dominance to arbitrary columns, flag weights, slopes, and cancellations, with a sharp upper difference. It does not prove the ambient height inequality or Beal, and it does not identify the untilt module with a synthetic Gauss model.

## 1. Partition bound on exact shared kernels

Fix p and finitely many slots i≥0, each of order \(r_i=1\) or 2. Put \(A=A_{\inf}\), \(\theta_i=\theta\varphi^i\), \(\xi_i=\varphi^{-i}(p-\langle p\rangle)\), and \(H_i=A[1/p]/(\xi_i^{r_i})\). Use the normalized valuation \(v(p)=1\). For i≠j the distinct principal primes satisfy
\[
 v(\theta_j\xi_i)=
 \begin{cases}1,&j>i,\\ p^{j-i},&j<i,\end{cases}
 \qquad p^{-j}v(\theta_j\xi_i)=p^{-\max(i,j)}.
\tag{1}
\]
Indeed \(\theta_j\xi_i\) is p minus a bracket specialization of value \(p^{j-i}\), with distinct term values.

At each receiver use its actual A-linear output of a common input \(x\in A^b\) in H_i. In the Beal basis b=2 and it is \(F_i=T x_1+\widetilde s_i T^{-1}x_2\). Bracket-localized coefficients are permitted because their receiver evaluations are units in H_i. Read the ordered layers in each slot exactly as in the paper. Choose any admissible interleaving, with the lower layers preceding higher layers in each slot. Let a_i be the number of already-read layers in slot i. Let \(\mathcal P\) be a partition of the slots. In the split model use one A^b input per block, shared inside each block as before. All coefficients, flag choices, and tested marks remain unchanged. Let \(m^{\mathrm{joint}}_{j,a_j}\) and \(m^{\mathcal P}_{j,a_j}\) be the two sequential pivots.

For any pivot with nonzero possible output,
\[
   0\le m^{\mathrm{joint}}_{j,a_j}-m^{\mathcal P}_{j,a_j}
     \le \sum_{\mathcal P(i)\ne\mathcal P(j)}
                  a_i\,v(\theta_j\xi_i).
\tag{2}
\]
The lower bound holds because a shared input is allowed in the split problem. For the upper bound take an input attaining the split pivot in the j-block, ignoring the independent inputs in other blocks. In the shared model multiply this input by \(\prod_{\mathcal P(i)\ne\mathcal P(j)}\xi_i^{a_i}\). A-linearity makes it vanish in every earlier outside layer. Earlier equations inside the block remain true. Multiplication commutes with passage to the current conormal layer at j, where the pivot is the old nonzero output times the nonzero specialization under \(\theta_j\) of the product. Its order is exactly the added amount in (2). The same upper proof covers infima if a broader setup does not assume a minimum. If one model has only zero output at a pivot, so does the other, by the same construction and the inclusion; such a zero pivot contributes no difference.

Weight the j-th pivots by \(p^{-j}\), as in the actual source. The total finite loss from splitting obeys
\[
    0\le F_{\mathrm{joint}}-F_{\mathcal P}
        \le \sum_{\substack{i<j\\\mathcal P(i)\ne\mathcal P(j)}}
                     r_i r_j p^{-j}.
\tag{3}
\]
For each pair of individual layers from two different blocks exactly one is earlier than the other. Their contribution to the upper bound is \(p^{-\max(i,j)}\) in either interleaving by (1). This upper bound is independent of reading order and of the number of input coordinates. In the Beal setup the bounds apply first to rational bracket weights and then to real weights by the source's continuity. This is an estimate for actual ordered kernels, not a product assertion about \(A_{\inf}\).

The bound is sharp. In scalar dominance the actual common output module is \(T A\) read modulo each \(\xi_i^{r_i}\), and the block modules are its corresponding restrictions. The exact past kernel is the product \(\prod_i\xi_i^{a_i}A\), since the \(\xi_i\) are distinct principal primes, and likewise on each block. Every pivot difference then equals the right side of (2). This also holds for a scalar module with a receiver-wise invertible multiplier in H_i. For an actual rational \(D\) fibre at p=2 take the primitive sum \((A,B,C)=(1,2^m,1-2^m)\) with large m and choose its short measured flag at weight zero. The source [lines 2242–2258](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2242-L2258) gives \(v(s)=c=1+m/2\) and \(v(\partial s)\ge c-2\). For any prescribed finite slot set of size N, \(m\ge8N\) implies the sufficient [conductor criterion](beal-integral-slots-and-jet-stability.md) at w=0: \(c\ge r_i\gamma_i\) and \(v(\partial s)\ge\gamma_i\) at order two, where \(\gamma_i=\sum_{j\ne i}r_jv(\theta_i\xi_j)\le2(N-1)\). Thus the algebraic slope lifts collectively lie in the shared integral image, and the common module is exactly the first scalar A. These are defining rational-fibre sums, not powered Beal triples. The original source frequency profile is much shorter than a general finite slot set.

## 2. The source profiles: exact worst-case omitted gains

For \(z=p^iu\) use \(dR(u)=du/u^2\) and the actual \(D\) or \(X\) profile. Integrating (3) gives a bound on the change of \(D_v^0/\log p\). The flag charge is the same before and after splitting, so it cancels; divide by \(R_D=13/10\) or \(R_X=3/2\) for normalized gains. This also bounds the difference of optimized values over any **common** admissible flags and weights, since the pointwise bounds are uniform.

| Cover and prime | Change in blocks | Integrated raw cap | Normalized cap |
|---|---|---:|---:|
| \(D,2\) | Keep \(u,2u\) shared, separate \(4u\) | \(3/20\) | \(3/26\) |
| \(D,2\) | Separate every slot | \(13/20\) | \(1/2\) |
| \(D,3\) | Separate the two slots where present | \(4/15\) | \(8/39\) |
| \(X,2\) | Separate the two slots | \(1\) | \(2/3\) |
| \(X,3\) | Separate the two slots where present | \(1/3\) | \(2/9\) |

For \(D\) at 2 the three-slot region \(1\le u<5/4\) has orders (2,1,1). Cutting off \(4u\) leaves cross terms \((2+1)/4=3/4\) on \(dR\)-mass \(1/5\), giving \(3/20\). Its full split term there is \(7/4\), and on \(5/4\le u<2\) the pair term is 1. The p3 D overlap is \(1\le u<5/3\), orders (2,1), contributing \((2/3)(1-3/5)\). The X overlaps are \(1\le u<2\) at 2 and \(1\le u<4/3\) at 3, with two order-two slots. No prime p≥5 has an overlap on these profiles. In particular **the first two rows are attained on the actual \(D\)-profile local tests** by the high-contact weight-zero rational fibre above. The source keeps the \(u,2u\) pair and splits \(4u\) in a named case [raw lines 2265–2277](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2265-L2277); our bound quantifies the most that this decomposition can discard, not a claim it improves their particular estimates.

## 3. One finite common-core cutoff for summed local costs

For a widening that has arbitrarily many receivers, bound all orders by r (here r=2). Keep slots i<m in one shared block and make every later active slot singleton. The retained prefix readouts, if read before the tail, are literally the original shared prefix. Equation (3) bounds the full gap, even for another interleaving, by
\[
 \sum_{j\ge m} r^2j p^{-j}
   =r^2p^{-m}\left(\frac{m}{1-1/p}+
                 \frac{1/p}{(1-1/p)^2}\right)
   \le 2r^2(m+1)p^{-m}.
\tag{4}
\]
This bounds a finite truncation uniformly as new slots are added. The comparison **replaces** the tail joint readouts by individual-slot pivots, not by zero: individual tail pivots need not themselves be small for a general widened profile. Since the u-measure is at most one, (4) bounds the integrated difference when the same orders and cutoff constrain every u.

For number-field local degree weights \(n_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]\), \(\sum_{v|p} n_v=1\). Converting units by \(\log p\) gives a uniform all-prime error at \(m\ge2\) of at most
\[
 2r^2(m+1)\sum_p(\log p)p^{-m}
       \le 16r^2(m+1)2^{-m}.
\tag{5}
\]
Bound the prime sum by the integer sum over \(n\ge2\), use \(n^{-(m-2)}\le2^{-(m-2)}\), and \(\sum_{n\ge2}\log n/n^2<2\) by integral comparison. Any finite weighted sum already used in a global gain estimate satisfies the same bound; an infinite version bounds the **difference** provided independently that the normalized sums are defined. This uniform common cutoff concerns how much of the actual within-prime column must remain shared. It does not supply homological gluing between distinct \(A_{\inf,p}\), a common ordinary Witt factor, or any comparisons of untested multichart expressions.

[Exact checker](../../computations/check_beal_shared_slot_partitions.py).
