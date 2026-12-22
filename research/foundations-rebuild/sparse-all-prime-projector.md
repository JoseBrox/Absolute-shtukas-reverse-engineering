# Minimal mixed support and stronger original projectors

**AP-007.26i.3.** On the fixed AP-007.26b–H original array at scalar rank one, keep either one of the two original site projectors. For each adjacent physical-pattern pair, an exact section needs at least eight original names with genuinely mixed support in the pair. The lower bound needs only exactness at 2, 7, and 2221. There is a paid section with exactly eight in each block, with equality of the native integral image (all primes and all ordinary depths). It retains the whole original arbitrary tuple-price monomial, not just factored prices. This improves the ten mixed names per block in AP-007.26h. It is not a classification of arbitrary partitions or higher scalar rank, nor an optimality statement for all three-site sections.

## Why eight native mixed names are necessary

Work with a section whose source splits by the original name and the kept site projector, one rank-one source line per original name. Exactness at 2 and 7 supplies the AP-007.26e pivot conditions for each adjacent pair: after factoring the fixed original q powers off the normalized coefficient maps, each name must pivot in the unique member of its pair with both total surpluses zero. Indeed exactness ensures a unit determinant term at each prime, every surplus of that term is nonnegative, and the sum of those surpluses is zero by the fixed actual name scalings and residue row weights. Toggling the one released site changes the parity of each surplus coordinate; the two coordinates have the same parity at either pattern. Thus the same unique member must serve at the two primes. In particular its preferred coefficient is nonzero and is a unit at both 2 and 7. A name with a nonzero companion coefficient is genuinely mixed, not a pure reassignment to another pattern.

In a fixed physical pattern the 20 actual zero-total-surplus two-factor offers span only 12 dimensions modulo 2221 (AP-007.26b §4 at two factors). The verifier below also builds the 20 offers separately in each of the four physical patterns and computes all four ranks directly. Consequently the preferred components of all 32 sources in a coarse block lie in a space of dimension at most 12+12. Each mixed source can add at most one dimension beyond this space, even with arbitrary integer coefficients, and exactness at 2221 requires rank 32. Hence at least 8 of the original names in each block must be mixed. This argument uses the entire zero-surplus union, not the particular both-switch staffing used for the upper witness.

## Exact paid sparse witness

Take the high-bit adjacent pairs (0,1) and (2,3) of AP-007.26h, in the same original name order and with the same original paying minors. An unlisted graph is pure preferred with coefficient 1. The six ordinary mixed graphs in each block have preferred coefficient 1 and companion coefficients as follows:

| Block | Positions | Companion coefficients, in that order |
|---|---|---|
| (0,1) | 2, 8, 16, 27, 29, 31 | 14, 2, 1, 2, 2, 2 |
| (2,3) | 0, 11, 14, 19, 21, 26 | 2, 1, 14, 14, 2, 1 |

The remaining two mixed graphs in each block have these literal coefficients:

In the first block the additional mixed rows are 3, with original name \((LK,LK)\) and coefficients \((-x_0,-7y_0)\), and 10, with name \((HL,MM)\) and coefficients \((1,2)\). In the second block they are 2, with name \((HL,HK)\) and coefficients \((x_1,2y_1)\), and 30, with name \((KH,MM)\) and coefficients \((3,1)\). The positive integers below are written in consecutive decimal blocks, to be concatenated within each constant.

x0:

~~~text
240164091741317932006145846296738545431664
350502302005229129297253670889294337884421
700809563288398544143
~~~

y0:

~~~text
124482937550181411871138865682991156764376
523383528346258323466262523168507769062851
09404942366483038714534929
~~~

x1:

~~~text
187926134953173800554023952725723635195167
860788360247577385971599590060623091386247
71930000997897933
~~~

y1:

~~~text
107576816162194728552636586002479063076700
181793785208453288237311550448552693891070
97460418670330761393792407274
~~~

The true raw containment is checked in the actual triangular target basis separately at every coordinate. The normalized determinants and the determinants in the actual target bases are all +1. The two-domain source metric and literal original price minors are unchanged. The exact squared expense divided by its paying minor squared is less than 2/10^9 and 60/10^9, respectively. All coefficients are verified as integers on the retained original occurrences (including the prescribed divisibility for a companion); the new positive result does not come from discarding a prime or saturating a mixed graph. The original source lines are primitive because their normalized graph determinants are 1.

Tensor with the actual paid all-prime single-factor AP-007.26b section. It has six one-support and two two-support names. Compared with the AP-007.26h three-factor witness, the number of mixed original tuples drops from 248 to 224, and the number of actual nonzero source occurrences drops from 840 to 800. The same source projector acts; this is a shorter exact paid witness on the same three-factor benchmark, without claiming minimum mixed tuples in three factors.



## 1. Strict extra original named projections at higher powers

In the two AP-007.26h coarse blocks \((0,1)\) and \((2,3)\), the actual mixed-name position sets are
\[
\begin{aligned}
 E_0&=\{2,3,8,10,15,16,20,27,29,31\},\\
 E_1&=\{0,3,8,11,14,19,21,26,29,30\}.
\end{aligned}
\]
The two new sparse sets are
\[
 S_0=\{2,3,8,10,16,27,29,31\},\qquad
 S_1=\{0,2,11,14,19,21,26,30\}.
\]
Thus \(S_0\subsetneq E_0\), removing exactly \(15,20\), while \(S_1\) is smaller but is not a subset of \(E_1\). All positions use the fixed AP-007.26h ordering of original names and actual physical offer coordinates.

There are two distinct conclusions. For the smallest cardinality use both sparse blocks. For strict inclusion of the **original projection sets**, use the sparse first block and leave the AP-007.26h second block unchanged. This hybrid remains exact integrally and has the same one original real budget: each block is paid by its original same-name comparison minor, independent of the other. On each original rank-one named line, a coordinate projector on any subset of the original physical pattern components acts if and only if its support is wholly inside or outside that subset. In the hybrid each such support either is unchanged or loses the companion coordinate, with no new coordinate added. The set of acting diagonal physical-pattern/name projectors therefore strictly increases. The extra projectors are original, not a basis change. Tensor supports are Cartesian products, so strict inclusion persists at higher powers.

For example, at four sites, tensor two hybrid blocks. Compared with the direct tensor of two original AP-007.26h blocks, the hybrid has \(46^2=2116\) rather than \(44^2=1936\) original named tuples supported on one pattern, and \(82^2=6724\) rather than \(84^2=7056\) total original source-pattern entries. This retains strictly more **named-pattern** projectors at four sites while maintaining exact integral equality, the unchanged original name ranks, and the same original full tuple-price budget. It does not keep more uniform site-bit projectors. For this copied construction the same statements tensor with any common primitive scalar rank, as before. If one counts only total mixed names, both sparse factors give an even smaller list; that different assertion does not imply strict containment of the old projection set.

The lower bound of eight mixed named lines per two-factor adjacent block at rank one is direct. In a p-adically exact section the preferred \(2,7\) component of each name has total grade zero by the AP-007.26e odd-parity argument. At \(2221\) their span in either physical pattern is contained in the AP-007.26c degree-zero union of dimension \(12\) (rank-nine \(U\otimes U\), plus \(w\otimes w\) and its two \(w,z_i\) commutators). In the quotient of the pair by those two 12-dimensional spaces there remain eight dimensions. A mixed original source contributes at most one dimension there and a pure name contributes none. The rank-weight version is \(8R\) rather than eight.

I independently rebuilt both sparse block matrices in the original physical output order. Each true component passes divisibility in the tensor of the literal triangular target bases by \(q^4\), each graph line is primitive, each of the 64 original ordered names appears exactly once, and both signed normalized determinants are \(+1\). The previous actual comparison minors pay the sparse graphs: the exact squared price ratios are less than \(2/10^9\) and \(60/10^9\), respectively. The same full original name-price monomial pays each graph or tensor comparison. This is support shortening, not a guarantee of tiny surviving Bézout coefficients.

## 2. A two-pattern block at distance two is itself obstructed at three sites

Keep exactly the original unperturbed AP-007.26b–H physical array, names, targets, and source hypotheses; allow a more general source projector onto a union of whole physical patterns. Suppose one block of the partition consists of two patterns differing in exactly two of the three site bits. Its remaining site \(k\) is common to the pair. Let \(i,j\) be the two varying sites and \(\rho\) their fixed parity across the pair. This block cannot be exact at \(2,7,2221\), for any positive primitive scalar rank \(R\), even if other blocks have any allowed size.

The key use of original names is the AP-007.26e determinant trace, applied at \(2\). The original word factors \(q^k\) account for the entire target determinant index at \(2,7\), so the normalized section is a unit at \(2\). In a determinant term nonzero modulo \(2\), each selected original source basis vector has one pivot component with nonnegative \(2\)-surplus by actual raw containment, and the sum of those surpluses is zero since every actual target row is used at its fixed original weight and the source name counts are fixed. Every such pivot component therefore has \(2\)-surplus zero. Since each nonzero local surplus is odd, it has an even number of nonzero local grades. This argument needs only one determinant term, not a simultaneous preference at \(2\) and \(7\).

For each local ordered name \(w_s\), let \(\beta_s\in\{0,1\}\) denote its unique zero-grade band from the original AP-007.26b table. At \(p_*=2221\), \(K_A=K_B\bmod p_*\). After the literal site-unswap in physical \(\mathsf B\), the actual normalized coefficient of that SAME name is independent of which band displays it modulo \(p_*\). Thus it lies in the local zero-grade hyperplane \(U_{\beta_s}\) even when written in its nonzero-grade band. The two planes \(U_0,U_1\) are the distinct rank-three hyperplanes of AP-007.26b–C; their intersection has dimension two. No identification of original price labels is made.

If the name has zero grade at the common kept site \(k\), its output vanishes in the quotient by \(U_{\sigma_k}\) on that factor, on both physical sheets of the block. Otherwise the chosen \(2\)-pivot has odd activity at \(k\) and even total activity in three sites, so exactly one of the two remaining sites is active. Its relevant two zero-band bits therefore satisfy
\[
                      \beta_i\oplus\beta_j=1\oplus\rho.
\]
All such quotient columns consequently have their two free factors in the **one same** subspace
\[
 U_0\otimes U_0+U_1\otimes U_1
 \quad\text{or}\quad
 U_0\otimes U_1+U_1\otimes U_0,
\]
according to that parity. Either has rank \(9+9-2^2=14\) instead of \(16\). The intersection formula follows from any direct decomposition of the coefficient space into \(U_0\cap U_1\) and two complementary lines. The bound also applies to the actual other component in a mixed graph, because the free parity is the same in BOTH sheets and the modulo-\(2221\) local column is the same after the fixed output transpose. Thus both quotients miss at least \(2R\) dimensions; the full pair misses at least \(4R\). This is an exact obstruction with the original named rows and works regardless of differing \(7\)-pivot choices.

In particular retaining one original site bit **and** the XOR of the other two site bits is impossible, no matter how freely one mixes inside its four nominal diagonal pairs. The argument does not say that all partitions into larger blocks fail.

## 3. No four-block physical-pattern coarsening at three sites and rank one

A singleton pattern remains obstructed by its original odd quotient, as in AP-007.26e, even if other blocks mix. A partition of eight physical patterns into at least four nonsingleton blocks must therefore consist of four pairs. Distance-two pairs have just been excluded.

For a pair of distance one or three, the total \(2,7\) surplus vector changes parity in both coordinates, because an odd number of sites changes band. The two prime unit pivot terms must therefore pick the same unique possible member with surplus zero at both primes, for EACH source basis vector. This gives a fully projected preferred **rank table** at \(2,7\), simply by counting those pivot components; it introduces no claim of arithmetic exactness at the other primes. Without distance-two pairs the total compensated ranks of these preferred tables are bounded by \(128\lfloor3R/2\rfloor\) by AP-007.26d's original Latin quotas.

For an adjacent pair the locally-zero preferred words at \(2221\), even allowing both physical components, span at most \(2\cdot3^2\cdot4R=72R\); exactness would require at least \(56R\) compensated ranks in that pair. For a complementary pair, on either target sheet the locally-zero preferred words are contained in the sum of the threefold tensor of their two corresponding zero-grade hyperplanes, alternating as specified by the pattern. It has dimension \(27+27-2^3=46\) per scalar rank, since the opposite pattern switches the zero plane at all three sites. The bound uses the same band-independent actual coefficients at \(2221\) as in §2. Exactness for a complementary pair therefore requires at least \(128R-2\cdot46R=36R\) compensated ranks.

At rank one four pairs of odd distances would need at least \(4\cdot36=144\) compensated words, against AP-007.26d's exact quota cap \(128\). Consequently no partition into four or more nonempty blocks can be all-prime exact at rank one on this three-factor template, including partitions not arising from individual site bits. This is stronger than excluding four adjacent pairs. At higher scalar rank this particular count alone is not enough for every possible mixture of complementary pairs. There is no claim here that a three-block repair exists or is impossible.

The exact sparse witness and all four zero-surplus union ranks are reproduced by the standalone integer program in computations/original-repair-locality.
