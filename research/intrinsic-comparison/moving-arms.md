# CP113-G. All-prime comparison with three moving arms

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-113-crossed-geometry.md) · [Earlier Gaussian packets](gaussian-packets.md) · [Other threshold regions](three-cut-cost.md)

Use the raw Gaussian packets, scalar conditioning, disjoint supports and arbitrary integral mixing columns of [CP112-G §1](gaussian-packets.md). In a packet the three directions have the same amplitudes and distinct primitive high lines on every active block. A row is a cut on one packet, with the allowed split spectators. A packet can itself combine arbitrarily many independent noncommuting blocks. The threshold lists are finite with no bound on their lengths.

**Theorem.** In each packet, after conditioning on the scalar and split data, allow any assignment of the directions to $A,B,C$ such that their thresholds satisfy
$$
     \alpha+\beta\le0\le\beta+\gamma
     \quad\text{for every } \alpha\in A,\ \beta\in B,\ \gamma\in C.        \tag{1}
$$
With fewer than three nonempty lists no condition is necessary. For example take $\alpha\in[-5,-3]$, $\beta\in[-1,2]$, $\gamma\in[2,6]$, without a compulsory middle cut. The relative positions of $A$ and $C$ can change along both lists. The earlier theorem is included by using the middle direction for $B$. For one cut per arm with thresholds sorted $a\le b\le c$, (1) means $a+b\le0\le b+c$.

All such diagrams satisfy the full [CP111-R (3)](replicated-degree.md) comparison with $\gamma=1$ **with the entire starting entropy removed**, and the quadratic bound [CP112-G (2)](gaussian-packets.md) with its coefficient $\eta<0.052$. Both bounds hold even for the full stage losses. Here the symbol $\gamma$ in the price test denotes the price exponent, separate from a threshold in (1). The [CP112-G (4)](gaussian-packets.md) ordered comparison also holds with its one-active-factor condition. We obtain a degree on the generated family for any fixed admissible collection, including its restrictions and common independent replications. The theorem does not put all incompatible choices of families into a single degree.

## 1. An integral lemma

Let $E$ be free of finite rank. Write the three chains of primitive marks $A_i,B_i,C_i$ in increasing order of subspace, with subscripts min and max for the extreme members. Assume

* $A_{\min}+B_{\min}=E$,
* $B_{\max}+C_{\max}$ is a primitive direct sum,
* all $A_i+C_j$ are primitive.

Then there is a simultaneous integral direct decomposition into lines with zero or full marks and planes with axes $q,p$ and the following marks.

| Chain | Allowed restrictions on a plane |
| --- | --- |
| $A$ | $\mathbf Zq$ or full |
| $B$ | $\mathbf Zp$ |
| $C$ | zero or $\mathbf Z(q+p)$ |

To prove this choose $E=B_{\max}\oplus Q$ with $Q\subset A_{\min}$ by lifting a basis of the free quotient. Put $H_i=A_i\cap B_{\max}$. Thus $A_i=Q\oplus H_i$ and $H_{\min}+B_{\min}=B_{\max}$. Every $C_j$ is a graph over a primitive subspace $D_j$ of $Q$, with the same map $f:D_{\max}\to B_{\max}$ restricted to $D_j$. Primitivity follows from the second assumption, first for $D_{\max}$ and then for its flag.

In $P=B_{\max}/H_{\min}$ use the flags $H_i/H_{\min}$ and $\bar f D_j$, with $\bar f$ the induced map. Their sums are primitive by the third assumption after quotienting by $A_{\min}$. This includes the images themselves. Split the two flags by the rectangle argument of [CP113-X §1](sixteen-letters.md). Lift the resulting basis of $P$ to $B_{\min}$. For each image basis element lift a preimage from the first $D_j$ in which it is available. These preimages together with a basis of the nested kernels give a basis of $D_{\max}$ adapted to all $D_j$, by the kernel-image sequence at each step. Extend to $Q$.

Change this last section of $E\to E/B_{\max}$ by a map into $H_{\min}$ to absorb the $H_{\min}$ components of $f$. This is allowed on $D_{\max}$ and extends by zero on the chosen complement. It preserves all $A_i,B_i$. Each nonzero image basis element now forms one plane with its preimage. Finally $B_i$ is the direct sum of the lifted $P$ and $B_i\cap H_{\min}$, so split the latter flag inside $H_{\min}$. All unused coordinates are lines. This proves the lemma including endpoint coincidences.

For the Gaussian inputs use the common opposite word scores $s,-s$ in the integral splitting of each pair. The two thresholds having nonpositive sum give full sum and those having nonnegative sum give direct sum, ignoring equality of a word score to a cutoff. Such ties occur on a null set by independent continuous sign amplitudes for a nonempty packet. Every pair sum is primitive, since both steps are coordinate in the paired basis. This proves the hypotheses of the lemma with the stated extremes. Empty or deterministic inactive factors can be taken as split. With just two arms use the paired basis directly.

## 2. A determinant estimate with no initial charge

The following argument applies to **any** simultaneous decomposition of the above form, including tensor products over packets. On a cell use standard word bases of the tensor of the indicated planes and lines. Each initial row mark is zero, full or a single axis or diagonal line on one factor times all others. Choose integral coordinates on its free quotient. The quotient forms are individual word coordinates or differences of two word coordinates, up to sign. This holds for the diagonal by taking the difference on that factor.

The matrix obtained by stacking **all** these quotient forms is totally unimodular. In any square minor expand along a row of support at most one. If every row has two entries, each has sum zero and the determinant vanishes. This includes repetitions, any number of factors, and different active factors on different rows.

Let the cell dimension be $b$, let $c_j$ be the quotient dimensions divided by $b$ and $d_i$ the successive increments of normalized rank. For integer columns $v_i=(v_{ji})_j$ terminating the diagram, put $Q_i$ equal to the actual index group at that step as in [CP111-D §1](column-degree.md). For any $a_i>0$ we claim
$$
  \frac1b\sum_i\log |Q_i|+\sum_i d_i\log a_i
        \ \le\ \sum_{j:c_j>0} c_j\log\left(\sum_i |v_{ji}|a_i\right).
                                                                    \tag{2}
$$

In the direct sum of the initial free quotients, select $b d_i$ input basis words of column $i$ giving a rational basis of the new directions modulo the preceding rational state. The resulting square minor $D$ is nonzero and $\prod_i|Q_i|$ divides $|D|$. Indeed in each successive primitive quotient the selected vectors span a sublattice of the image with finite index. Multiplying these indices along the primitive flag proves divisibility.

Multiply the selected columns of group $i$ by $a_i$. **Expand multilinearly in individual output rows** of this square determinant, choosing for each row a single input group $i$. For a row in output block $j$ this contributes the coefficient $v_{ji}a_i$. A surviving assignment uses exactly $bd_i$ rows for group $i$. After permutation the remaining determinant factors into square minors of the stacked forms, each of absolute value at most one. Summing even over all assignments gives the product of the row sums of absolute coefficients. This proves (2) with no factorial or lattice-height term. Using only unimodularity within each separate output block would not justify this expansion.

Sum (2) with dimension weights and average. All terms for fixed prices are linear in the normalized dimensions. For a limiting list append coordinate columns to ensure termination at every stage and send their prices to zero after taking the limit, as in CP111-R. This proves the ordinary test with zero initial charge. Equivalently a supported transport exists with just the residual allowance of CP111-D (2) by its price duality. This proof uses neither a common Euclidean metric on the original words nor a bound for the size of the integral basis changes.

## 3. Weighted estimates and consistency

Use on each plane the determinant-one Gram matrix and on each line the unit metric of [CP112-G §§3–5](gaussian-packets.md). The tensor stability argument there applies unchanged, as the only nontrivial factors of a cell are independent planes with the three primitive lines. Every nontrivial elementary mark on a cell has normalized log covolume $\log(4/3)/8$ and rank $1/2$. Thus the projected determinant calculation gives CP112-G (2) with the same $\eta=\log(4/3)/(8\log2)$. The proof of CP112-G (4) uses only these templates, the actual integral quotient maps and the requirement that the nontrivial nested marks of a scored column on a cell use one line on one factor. These hypotheses hold for the moving chains, or any finite scored flags with this property. Thus that proof gives the same ordered estimate, including independent prime regradings. It does not say that the zero initial charge of (2) works in the quadratic estimate.

For precision about choice of basis and limiting laws, count planes on which $A_i$ is still a line and $C_j$ has become active. Their number is
$$
             \operatorname{rank}((A_i+C_j)/A_i).
$$
Indeed $C_j$ is contained in $A_i$ on every residual line by the construction. Differences recover every plane type since $A_{\min}$ is a line and $C_{\max}$ active on each plane. After subtracting these plane contributions, intersection ranks and inclusion-exclusion recover every residual line type. The same calculation works in each chosen conditional region of (1). These counts for a fixed family depend only on ranks of finitely many expressions. Independent replacement of amplitudes by copies with the same squared sum preserves their limiting readings by [CP111-R §1](replicated-degree.md), also with scalar indicators by conditioning. Across independent packets use the same coupling on every factor. Choices of roles in a tie may be fixed on the parent family before any deletion.

For such a family keep these cells under restriction. Isomorphic templates use the same auxiliary metric, inactive padding has determinant one, and any fixed expression has only finitely many possible template matrices. The resulting expected normalized primitive heights therefore descend through equality in limiting rank. They are unchanged under the simultaneous replications just described. The projection and index argument of CP112-G §3 gives the unit-price degree. The priced conclusion also follows by the construction of CP111-D on a fixed closed family of these tests, using (2) for the initial allowance. For an infinite nested collection one may take compactness over the finite constraints, with the same bounds as in CP111-D, when each finite union obeys the hypotheses. Fixed-modulus reduction and the entrywise Frobenius operations are exactly those of CP112-G §4 on these cells. Primes and exponents for a fixed expression are bounded by its finite template list.

On each frame of [CP113-X](sixteen-letters.md) the transfer of ranks and every fixed-modulus charge identifies the same tests on balanced packets there, at the limit. The full finite-stage calculation above is on the raw packet lattices. We make no assertion about full stage totals after the frame transfer, or about a mixed-frame degree.
