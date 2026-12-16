# CP-115. A strict harmonic gap and its arithmetic consequences

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-114-random-flags-flat-triples.md) · [Sources](../references.md#cp-115)

Starting main and D head ef198e938684dcbd43052af2048b4f16abc9ec81. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

**Decision.** Retire the proposed rational lower bound from CP-114. It fails on the entire strict low region of the harmonic model. The same calculation gives a stronger finite arithmetic estimate. The all-prime problem must address the difference between characteristics. The mixed-alphabet obstruction of CP114-X is unchanged.

## 1. What disproves the proposed equality

Let $F$ denote the standard normal upper tail. Take standardized cutoffs $a,b,c$ with all pair sums positive. For the raw balanced harmonic packet let $R_K$ count the independent relations among its three marked subspaces over a field $K$, and let $d$ be ambient dimension. [CP115-D](../research/intrinsic-comparison/strict-tail.md) proves
$$
          \limsup_n \mathbb E\,\sup_K R_K/d < F(a+b+c).
$$
This includes the rationals and even allows a different worst characteristic at each sample. When $a=b=c=1$ the left side is below $0.00116$, whereas $F(3)>0.00134$. In contrast, [CP114-G](../research/intrinsic-comparison/flat-triples.md) gives equality with the tail for flat weights. At a zero pair sum on the boundary of the low region the equality also holds in the harmonic limit by the pair splitting.

The cause is visible on two positions. Filtering their four-dimensional tensor by a particular complete flag gives four scalar triples. Passing to the associated graded can only increase the kernel dimension. For weights $A>B>0$, each of the three quotient score lists has variance $A^2+B^2$. The sum has variance
$$
               A^2+B^2-2(A-B)(2B-A).
$$
The saving is positive when $B<A<2B$. Sorted harmonic positions $j,2j$ provide ratio $\sqrt2$ on any small fixed fraction of the total variance. After conditioning on the scalar quotients of these pairs, apply the old reflection bound to the remaining packet. The saving is first order in the fraction used. The cost of crossing a pair-sum boundary is exponentially small in its reciprocal. This is a limiting contradiction, independent of the existence of any finite weighted counterexample.

## 2. Consequences on the actual arithmetic labels

For the group $T$ of [CP113-T](../research/intrinsic-comparison/three-cut-cost.md) the prime generator number is $R_{\mathbf F_p}-R_{\mathbf Q}$. An upper bound below the old target on **both** terms gives no evidence that their difference is positive. Using the elementary rational lower bound from dimension and retaining the strict saving in the upper bound gives [CP115-A](../research/intrinsic-comparison/gap-prices.md). In the ordinary test with unrestricted integral scalar columns on one triple, the following are sufficient ranges.

| Starting rows | Every threshold triple | Three cutoffs at one standard deviation |
| --- | --- | --- |
| One of each color | $\log M\le19.5$, including every $M\le294\,000\,000$ | $\log M\le1130$ |
| Arbitrary repetitions | $M\le25$ | $\log M\le282$ |

In the high region the first uniform range also covers repetitions. These are simultaneous composite-modulus inequalities. For $n$ repeated low rows with the scalar multiplicity $k$ of CP113-T, projection onto one active block reduces the coefficient of the possible generator charge from $2n$ to $n+k$. The all-modulus inequality for an arbitrary fixed harmonic triple remains open.

**Comparison record.** The source is the integral direct sum of the three word marks and the target their common tensor lattice. The triple kernel is taken on scalar extension. The saturation quotient is computed before reduction. In the successive price test the preceding state is saturated before each column. The real budget is the sum of initial binary entropies and the ordinary residual allowance of CP111-R (3). Associated grading is used only for the rank bound. No equality of integral indices under that grading, no new Witt or Frobenius transport and no comparison of full stage totals with the limiting supremum is asserted. The flat case and the index-two control of CP112-M test the split and nonsplit behavior respectively.

## 3. Replacement target

[CP115-B](../research/intrinsic-comparison/flag-balance.md) gives a sufficient theorem about finite flags. Given three positive masses $u_i$ summing to one, use the three density values $\lambda_i=\phi(F^{-1}(u_i))$. Seek a finite weighted tensor of the three lines and an auxiliary complete flag for which the quotient scores $T_i$ have
$$
                  \mathbb E\big(\textstyle\sum_i\lambda_i T_i\big)^2
                  \quad\text{arbitrarily small}.
$$
The weights have unit squared sum. This is open. If it holds in each residue characteristic, one can spend small fractions of the harmonic variance successively while keeping the total residual mass near one. The resulting relation dimensions reach the elementary dimension lower bound, implying zero harmonic torsion cost with truncation before the limit. The flags can depend on the prime.

At the balanced point the standard deviation of the unweighted sum cannot fall below one on any flat template, even with inactive positions. The proof uses the sharp flat triple theorem. CP115-B §6 gives a quantitative exclusion around every flat subcollection. The unequal two-position calculation strictly improves on the flat minimum, but repeating a fixed choice independently does not drive its variance to zero.

## 4. Verification and continuation

Run from the root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python computations/CP-115/check.py
python computations/CP-115/finite.py
~~~

[Exact certificate](../computations/CP-115/check.py) · [Finite controls](../computations/CP-115/finite.py) · [Output](../computations/CP-115/output.txt).

The certificate uses unit minors for the three score tables, rational Taylor enclosures for normal integrals and densities, a geometric remainder for logarithms, and all 42 rectangles of CP115-A §3. It also checks the variance identity on 231 integer pairs. The finite controls check 260 graded inequalities over the rationals and characteristics 2, 3 and 5, with 83 strict cases, and 30 repeated low tests at nine moduli using the CP-113 Smith routines. The proof of strictness in the Gaussian limit is analytic. These finite controls do not certify the open condition.

1. Test the balanced finite flag infimum in CP115-B using unequal weights away from all flat subcollections. A positive lower bound would limit this method of proving minimal relation dimension.
2. Keep [CP114-H (2)](../research/intrinsic-comparison/pascal-boxes.md) for a direct estimate of the truncated lengths. It needs no assertion of minimal rank.
3. Retain the mixed move, disjoint-quarter and longer flag problems of CP-114. The strict separation prevents transferring their three-arm arithmetic by the two-direction normal laws alone.
