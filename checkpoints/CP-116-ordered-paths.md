# CP-116. Three moving flags work, and a fourth flat cut forces infinite cost

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-115-strict-harmonic-gap.md) · [Sources](../references.md#cp-116)

Starting main and D head 7da92f604ecf7569e9c4d8ca17c414d61bb598ff. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

**Decision.** Move the common ordered comparison and the first repeated flag above the unequal-weight variance problem. [CP115-B](../research/intrinsic-comparison/flag-balance.md) would settle much more than one repeated triple by §1 below. But a theory allowing arbitrary shifts must handle two different thresholds of the same flag in one test. On the flat word lattice, every three-cut saturation group vanishes and that next requirement fails with **infinite** cost. This shows precisely the limitation of using three-cut arithmetic alone as the foundation. The unequal-weight question for the original harmonic law remains open.

## 1. Positive result

[CP116-P](../research/intrinsic-comparison/ordered-paths.md) proves a comparison on actual integral flags. In each tensor factor use three complete lists of levels. Process the lists in any order respecting their internal orders. The only required decompositions are local to adjacent states, and a three-mark splitting suffices for the stated opposite-layer transitions. A nonsplit plane can start when two singly marked lines acquire a third direction. When it ends, both outgoing lines have at least two marks and cannot start another plane. This gives one small-block model per order, preserving every successive Smith group. There is no global replacement of the actual arithmetic labels.

[CP116-L](../research/intrinsic-comparison/ordered-limits.md) applies this to all three flat Gaussian flags per packet, with arbitrarily many interacting packets and arbitrary full-row-rank integral scalar matrices. A column tests one packet, or is constant. Repetitions within a color on the same packet have to be synchronous. For each admissible grouped allocation one transport bounds the sum over all primes of the worst ordered polar costs, with **half** the usual row entropy. This coefficient is sharp. With one column per color every shift subgradient is covered. For synchronous repetitions an individual subgradient exists. The readings are the maximum positional slope of the placed two-site matrix, taken before the rank limit. The calculation uses no external existence theorem.

For the harmonic model it suffices for this conclusion that every fixed-prime generator proportion tend to zero in the three-cut tests, including their dual versions. This is equivalent to zero extra ordered loss on the corresponding one-row unit paths. Minimality of either relation space separately is unnecessary. The conditional implication of CP115-B applies. [CP116-S](../research/intrinsic-comparison/ordered-separation.md) explains why simply constructing a degree is insufficient in the abstract. Gaussian pairs with arbitrarily cheap starting cuts and the full quadratic ordinary tests can have arbitrarily large ordered loss at 5. They do not have the full project symmetries.

## 2. Negative result on the same flat labels

On a packet write $Y,Z$ for the opposite zero cuts on the axes, $P$ for projection onto $Y$ along $Z$, and $U\subset U'$ for the diagonal cuts at $a,-a$. Resolve ties as in [CP116-D §1](../research/intrinsic-comparison/flat-divergence.md). In raw units the thresholds are multiplied by $\sqrt n$. The obstruction is the finite torsion of
$$
                      U\xrightarrow{P} E/U'.
$$
This map is invertible rationally in the examples. [CP116-X](../research/intrinsic-comparison/fourth-cut.md) gives a self-contained positive normalized 2-rank at $a=1$ along $n=9\cdot4^j+1$. [CP116-D](../research/intrinsic-comparison/flat-divergence.md) proves that at $a=4$ and every prime $p\ge101$, the generator fraction is bounded below by the same positive constant whenever a power of $p$ lies between $2.9\sqrt n$ and $3.1\sqrt n$ and $n$ is sufficiently large. It uses the cited tilting module theorems, including the actual tensor decomposition, and an elementary comparison of two binomial layers.

Those windows occupy a fraction proportional to $1/\log p$ of logarithmic precision. The weight $\log p$ in the cost cancels this factor. **The sum after the rank limit diverges already at depth one**, also on the balanced signed plane of CP114-X §4. A single unaveraged subsequence gives divergence as well. This refutes the ordinary degree test with four starting rows and two added scalar columns, and the weighted comparison with a second shift of one flag. It leaves intact CP114-G for a fixed triple, CP116-P for synchronous flags and the abstract possibility of a different realization. The primewise resonance proof uses equal amplitudes. We have no such conclusion for harmonic weights.

## 3. Exact next arithmetic test on the harmonic packet

Take common opposite word amplitudes, threshold $a\ge0$, ties negligible, and the same four marks. Write $u=F(a)$ and let $\kappa$ be the limiting normalized rational kernel dimension of $P:U\to E/U'$ with the usual averaging. In the discrete formulas below take the finite ranks before averaging. We have $0\le\kappa\le u\le1/2$. Let
$$
 T_4=\operatorname{sat}_{E/U'}(PU)/PU
$$
where $PU$ denotes the image in the quotient. Use the actual primitive input steps throughout. In [CP111-D](../research/intrinsic-comparison/column-degree.md) start with $U,Y,Z,U'$ and use columns
$$
                (1,1,0,1)^t,\quad (1,0,1,0)^t,\quad e_4 .
$$
**Proved here.** The first and last charges vanish and the middle charge is exactly $D(T_4)$. Indeed $U,Y$ are direct in common word coordinates, so the first column already injects primitively into the first two row quotients. The first two columns are the full integral kernel of the array of CP116-X (1). After adding both columns before saturation the remaining quotient is $(E/U')/PU$ by elimination. The final unit column surjects even onto this quotient. The increments are $1,1-\kappa,\kappa$. There is just one transport. Rows two and three each pay $1/2$ to their sole column. Row four pays $\kappa$ to the last and $u-\kappa$ to the first, leaving row one to pay $1/2-u+\kappa$ to the first and $1/2-\kappa$ to the second. Thus the exact ordinary target for this test is
$$
 D(T_4)\le 2H(u)+2\log2+
 (1-u)H\left(\frac{1/2-\kappa}{1-u}\right)
              +u H\left(\frac{\kappa}{u}\right).
$$
Use continuous endpoints. This reduction does not assume rational injectivity for unequal weights. At fixed modulus $\log M$ the trivial cost bound is $(u-\kappa)\log M$. A useful first question is whether the prime generator excesses have summable weighted totals. Summability alone would still require deeper length estimates.

## 4. Verification and continuation

Run from the root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python computations/CP-116/check.py
~~~

[Source](../computations/CP-116/check.py) · [Recorded output](../computations/CP-116/output.txt). The check covers 432 flat triples through length four and 50 seeded interleavings. All 626 successive Smith lists agree between the original and the path construction, including 182 nontrivial cases and 35 changes of exiting color. It checks 100 primitive determinant pairs, 1785 exact partial binomial identities, the binary cube maps, probability bounds, and the rational ranks and binary nullities of three small fourth-cut examples. For $p=101,103,107,127$ it checks the character and kernel-bound arithmetic by exact integer subtraction starting from the binomial character. These last computations use the character formula. They do not certify the external representation theorem or the asymptotic statements.

1. Test §3 and the shifted duplicate on the same harmonic labels. Look for an all-modulus bound or a surviving characteristic obstruction before investing in a degree on an enlarged alphabet.
2. Seek a common model for arbitrary repeated flags, disjoint replications and mixed alphabet moves. Require both the CP114-X quarter-event test and the four-cut test above. A replacement has to preserve all required operations and price the actual integral transports.
3. Continue the unequal-weight variance route for the positive range of §1, alongside direct characteristic comparisons. Keep the two-site and full planar obligations distinct.
