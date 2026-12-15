# CP-S17-G3. Finite free labels approaching the regular three-space

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-cyclic-approximation.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

15 December 2026 · Support · F0.7a / F0.7b · Written proofs for review

[Generic cuts](ulam-generic-cuts.md) · [Witt operations](../../manuscript/65-witt-frobenius.md) · [Minor criterion](exceptional-flags-and-minor-bounds.md) · [Successive and weighted comparisons](parity-powers-and-entropy.md)

**Claim.** The regular piece with parameter $T$ in CP-S17-G can be approached by ordinary finite free labels. For each fixed rational row diagram this recovers the generic rank, the primitive circle height, and every fixed prime's normalized Smith data. Each approximant already satisfies both column estimates on its six marks. The full prime sum can have a different limit. In §4 the subsequence is common to the countably many rational templates. The CP106-B example needs no subsequence of odd primes. We compute this difference for integral images along a single subsequence and exhibit it on CP106-B along the entire sequence.

## 1. Cyclic labels

Let $N$ run through primes, $C_N$ the cyclic shift on $\mathbb Z^N$ and $E_N=(\mathbb Z^N)^3$, with ordinary coordinate metrics. Substitute $C_N$ for $T$ in the three axes and the equations
$$
                   x_2+x_3=0,\qquad x_3+x_1=0,\qquad x_1+T x_2=0.
$$
Always calculate rational spaces first and take primitive lattices for the arithmetic. Each flag has a unimodular adapted basis which is totally unimodular. For the third, take the free third coordinates, the graph vectors $(-C_Ne_i,e_i,0)$ and then the first coordinates. After row and column permutations this is a direct sum of singletons and unit shears. The other flags use the identity in place of the shift. Thus [CP106-E §1](exceptional-flags-and-minor-bounds.md) applies for every $N$. The shifts and integral maps on primitive lattices are genuine maps of finite free labels for CP103-W, with the functorial operations there. The parameter here acts on labels. It is separate from the variable $q$ of the two modifications in Chapter 65.

In any fixed number $b$ of coordinate copies the diagonal lines and the augmentation lattices
$$
                A_N=\{x\in\mathbb Z^N:\textstyle\sum x_i=0\}
$$
form an orthogonal direct sum of index $N^b$ in the ambient lattice. The latter index follows from projecting each copy to its coordinate sum. We have $A_N\cong\mathbb Z[T]/(\Phi_N)$ via multiplication by $T-1$ in $\mathbb Z[T]/(T^N-1)$, with $\Phi_N=1+\cdots+T^{N-1}$. On the rational direct sum all diagram operations separate. The diagonal component is the diagram evaluated from its original marks at $1$, including any rank jumps. On the augmentation component every fixed diagram eventually has its generic description over $\mathbb Q[T]/(\Phi_N)$. Indeed bases and relations for a finite sequence of row operations are obtained by eliminating with finitely many nonzero polynomial pivots and denominators. Their degrees are eventually below $N-1$, and $\Phi_N$ is irreducible by Eisenstein after translation. Thus normalized ranks differ from the generic answers by $O(1/N)$. Use normalization $3N$ in the finite models and $3$ in the generic model.

## 2. Local Smith data

Fix a prime $p$. Eventually $p\ne N$, so the above sum splits integrally at $p$. After a finite unramified extension of $\mathbb Z_p$, the augmentation component splits into the $N-1$ nontrivial $N$th roots of unity. Indeed the roots in a finite residue extension are simple and lift, with pairwise unit differences. For any fixed nonzero polynomial integral at $p$, first divide out its Gauss power of $p$. Its nonzero reduction has finitely many nonzero roots in $\overline{\mathbb F}_p$, of fixed finite orders. None can have order $N$ for all sufficiently large prime $N$. Thus the valuation at **every** nontrivial $N$th root then equals the Gauss valuation. The same holds for any finite list of nonzero rational functions.

Choose bases of the primitive subspaces over the Gauss DVR, completing them to ambient bases. Include their entries, those of their inverses, and the nonzero minors needed for each integral image test in that list. Upon specialization these bases are still integral and invertible and span the desired rational spaces. They therefore give the actual saturated lattices. The valuations of the minors give exactly the same Smith exponents, with zero minors remaining zero. Consequently each fixed local test gives $N-1$ copies of the Gauss data plus the one diagonal test. This statement includes successive saturation quotients, finite depths and reduction ranks. It descends from the unramified extension since unit factors and powers of $p$ in Smith form are unchanged.

For the weighted basis maxima of CP099-D2 the same conclusion follows by including the finitely many full minors of the marked column groups. The decomposition at $p$ changes bases within equal scores by integral invertible operations. The valuation bound for a minor expansion and its inverse preserve the maxima. Over the rational field the corresponding decomposition preserves the ordinary greedy maximum. Both maxima separate over summands. These assertions are for fixed tests, with no bound uniform in $p$.

## 3. Convergence of ordinary heights

Let $S\subset\mathbb Q(T)^b$ be a generic output of rank $s$. Take a column basis for $S\cap\mathbb Q[T]^b$ over the PID $\mathbb Q[T]$ and clear constant denominators to get $B\in\mathbb Z[T]^{b\times s}$. The original module is saturated over the PID and hence a direct summand. Consequently
$$
             \bigwedge B=cP_S,\qquad c\in\mathbb Z\setminus\{0\},
$$
where $P_S$ is the primitive Plücker vector of CP-S17-G. The factor is constant by the unit minor ideal over $\mathbb Q[T]$, and integral by integer primitivity. Bézout's identity over $\mathbb Q[T]$ gives a nonzero integer $R$ in the $\mathbb Z[T]$-ideal of the components of $P_S$.

The image of $B(C_N)$ on $A_N^s$ has index $|c|^{N-1}$ in its saturation for all sufficiently large primes $N$. In fact for $p\nmid cR$ a combination of maximal minors gives a left inverse via adjugates, even if $p=N$. At the finitely many remaining primes use §2 on the nonzero components of $P_S$. At least one component has Gauss valuation zero at each such prime. The local length is therefore $(N-1)v_p(c)$.

The covolume of $A_N$ is $\sqrt N$, by orthogonality and the index above. Unitary Fourier decomposition gives the image covolume
$$
      N^{s/2}|c|^{N-1}\prod_{\substack{\zeta^N=1\\\zeta\ne1}}
                                     \|P_S(\zeta)\|_2 .
$$
Conjugate pairs give the real Jacobian by multiplying both complex factors. Divide out the exact index just proved. The diagonal contributes $O(\log N)$ in log volume, and returning to the ambient primitive lattice changes it by at most $b\log N$ by the ambient index. There is no common complex zero of the components by the Bézout relation. The Riemann sums of the continuous log norm therefore yield
$$
 \lim_N\frac{\log\operatorname{vol}\Lambda_N(S_N)}{3N}
             =\frac13\int_0^{2\pi}\log\|P_S(e^{i\theta})\|_2\,
                                              \frac{d\theta}{2\pi}.
$$
This is the ordinary height. Agreement with a separately corrected degree is not asserted.

## 4. Where the missing prime mass goes

For an integral constant row map $g$ on a generic $S$ let $c_g(T)$ be the determinant scalar of CP-S17-G §2 with the saturated kernel and image. Write $I_N$ for the index of the actual integral image in its saturation. Then
$$
        \log I_N=\sum_{\zeta^N=1,\ \zeta\ne1}\log|c_g(\zeta)|
                                                     +O(\log N).       \tag{1}
$$
Indeed, the log index is the log source volume plus log Jacobian on the kernel complement, less the log volumes of kernel and saturated target. Use §3 on all three spaces. The Jacobian factors under the orthogonal Fourier decomposition and the diagonal term is fixed. The determinant-line norm identity at each nontrivial root gives (1). There are no exceptional roots for sufficiently large $N$ by the same pivot argument. This applies to each successive-column stage by using the addition map from the previous space and one full coefficient.

Along a **single subsequence** of prime $N$ for every fixed rational diagram and integral row map, (1) divided by $3N$ tends to one third the circle mean of $\log|c_g|$. Here are details avoiding any lower bound for linear forms in logarithms. List the countably many nontrivial unit-circle zeros $z\ne1$ of the polynomials in question. For the first $j$ such zeros choose a large $X$ and a prime $N\in[\sqrt X,X]$ with
$$
                         |1-z^N|\ge X^{-3}
$$
for all of them. For each fixed $z$ at most one prime in this interval can violate the bound for large $X$. Otherwise Bézout on the two primes with coefficients bounded by $X$ gives $|1-z|\le2X^{-2}$. For $X=2n$, the central binomial coefficient is at least $4^n/(2n+1)$ and at most $X^{\pi(X)}$ because each power $p^i\le X$ contributes at most one to its valuation by factorial counting. Thus $\pi(X)-\pi(\sqrt X)$ tends to infinity. Take $X$ growing fast enough at each step. For each fixed listed zero,
$$
  N^{-1}\log|\Phi_N(z)|=N^{-1}\log|(1-z^N)/(1-z)|\longrightarrow 0 .
$$
At $1$ use $\Phi_N(1)=N$, and off the circle the same formula gives the limit $\log^+|z|$. Factoring the polynomial proves the asserted mean by CP-S17-G (1). The difference from summing the fixed-prime limits is thus one third the logarithmic Mahler measure of the polynomial after dividing out its integer content. It is nonnegative.

For CP106-B the full determinant is $\det(I+2C_N)$ up to sign, of absolute value $1+2^N$ for odd $N$. The quotient map is nonsingular, so the stage indices multiply by [CP-S17-B §1](ulam-cycle-cost.md). The normalized sum tends to $(\log2)/3$ along **all** odd primes. Every fixed prime contributes zero in the limit, since the nontrivial roots give Gauss units and the diagonal test has index three, contributing only $\log3/(3N)$ at $p=3$. This illustrates why using a finite free label at every stage and proving fixed-prime convergence still leave a genuine global comparison problem. No integral limit of the full Witt tower is inferred.

## 5. Retaining the extra valuations

On the generic regular piece, enlarge the index sum by the valuations $v_P$ at **all** primitive irreducible nonconstant polynomials $P\in\mathbb Z[T]$, taken up to sign. Use the corresponding DVRs $\mathbb Z[T]_{(P)}$ and the same saturated intersections. Give $v_P$ weight
$$
          m(P)=\int_0^{2\pi}\log|P(e^{i\theta})|\,\frac{d\theta}{2\pi}\ge0,
$$
retaining weight $\log p$ at $v_p$. For every $c\in\mathbb Q(T)^\times$, unique factorization gives
$$
        \sum_p v_p(c)\log p+\sum_P v_P(c)m(P)
              =\int_0^{2\pi}\log |c(e^{i\theta})|\,\frac{d\theta}{2\pi}.
$$
Both sums have finite support. Thus on the **same generated diagrams**, the ordinary map estimates and both column comparisons of CP-S17-G §§2–3 hold with these additional nonnegative local losses. Indeed for integral row maps and successive columns the determinant scalars there have valuation equal to the respective lengths or their sum over stages, also at $P$. For fixed weighted tests use the same adapted bases, unimodular over every one of these rings. At each valuation the local gap is bounded by the valuation of the same integral greedy determinant divided by three, by using that basis in the local maximum. The displayed equality now pays for all those terms with exactly the original circle estimate and the same entropy witness.

For ordinary integral image indices, including successive stages, this enlarged total is exactly the subsequential limit of §4. No analogous convergence of the enlarged weighted gaps is claimed. These additional places have characteristic-zero residue and may have weight zero. They account for the difference of the two totals without changing the positive-characteristic reductions of (A6).
