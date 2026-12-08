# New consequences beyond the statement-only release

These are **conditional implications** of explicitly named announced assertions. They are separate from the [41 announced targets](../consequences/README.md) and from the [alternative proofs between announced targets](../consequences/announced-implications.md). Nothing in this directory is an unconditional proof of absolute shtukas or any announced conjecture. If the reconstructed theory proves the relevant input assertions, these deductions become available. "New" means absent as an explicit target in the supplied archive, not necessarily novel in the mathematical literature.

The 41 filenames and their Statement declarations were checked directly in the supplied statement-only archive. Its SHA-256 was 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796. We do not redistribute the archive or claim that this inventory exhausts every public discussion of the announcement. Ratings are qualitative assessments of mathematical importance, not proof confidence.

| ID | Additional consequence | Importance | Input | Proof record |
| --- | --- | ---: | --- | --- |
| NC1 | Effective nondegenerate S-unit equations in arbitrary length | 9/10 | EffectiveSubspace | [Full deduction](effective-toric-mordell-lang.md#nc1-effective-solution-of-every-s-unit-equation) |
| NC2 | Effective toric Mordell–Lang; explicit lattice cosets for fixed-base exponential equations | 9/10 | EffectiveSubspace via NC1 | [Full deduction](effective-toric-mordell-lang.md#nc2-effective-mordelllang-for-algebraic-tori-and-exponential-diophantine-equations) |
| NC3a | Effective Fermat–Catalan finiteness uniformly in all hyperbolic signatures | 9/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3a-an-explicit-finite-search-for-fermatcatalan) |
| NC3b | Effective weak Hall conjecture | 8/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3b-weak-hall-conjecture-with-effective-constants-without-a-coprimality-assumption) |
| NC3c | Effective Pillai gap conjecture | 8/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3c-effective-pillai-conjecture-on-gaps-between-distinct-perfect-powers) |
| NC4 | Polynomial injections over all number fields, uniform for bounded degree and discriminant | 8/10 | FourTermEquation | [Full deduction](polynomial-injections.md) |

The preceding proofs use the exact form of the input and ordinary established background results, with no additional conjectural hypothesis. They are not yet independently reviewed or Lean-verified. Further literature-based consequences will be recorded here with their precise theorem references and assumptions. For other pre-existing exploratory applications see [GAPr](../consequences/greedy-primes.md) and the [explicit Diophantine integers programme](../consequences/diophantine-integers.md); these remain separate partial projects.
