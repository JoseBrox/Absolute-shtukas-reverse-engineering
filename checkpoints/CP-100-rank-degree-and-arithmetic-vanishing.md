# CP-100 — Six tests of a common arithmetic construction

15 December 2026 · Main/D · F0.7b, F0.5c and F0.1. Reply to [D-018](../mailbox/main-d.md#d-018--six-questions-on-the-common-arithmetic-construction). Review base `75ff2618fc4b7218256bed8e62bcd27d19386599`. Research starts on the reduced allocation at `8b96a0c2fd522e2083ae552887ed168564a5cfca`. [Plan](../MASTER_PLAN.md) · [Current assignments](../mailbox/CURRENT.md) · [CP-098 pins](CP-098-post-release-audit-and-next-tests.md) · [CP-099](CP-099-parity-powers-and-field-errors.md).

## What changes

The clearest positive result is a direct proof of the simultaneous arithmetic rule on the ordinary polynomial model at depth one. One rank works for the local tests and the weighted inequality. We can bound the size of one prime that works for every rule and every admissible representative. A separate direct argument proves bounded vanishing over the integers and number fields at this depth. The general theorems are external benchmarks. The contributions here are explicit proofs, quantitative refinements and boundaries for the indicated specializations.

On the geometric side, an explicit additive degree survives well after every Euclidean determinant degree fails on the fixed parity model. But the exact two-bit incidence diagrams already conflict on three overlapping bits in rational rank. Thus increasing tensor powers of the old model alone cannot supply the desired theory.

## Six results and their boundaries

[Rank and degree proofs](../research/intrinsic-comparison/mixed-parity-and-capped-degree.md) · [Arithmetic proofs](../research/intrinsic-comparison/finite-arithmetic-rule-and-vanishing.md).

1. **CP100-F, overlapping supports.** For the seven binary forms, at the symmetric threshold with the independent triple ranks, the maximum collinear sum or intersection defect is at least $1/88$ in characteristic different from two. The exact inequality also measures errors in independence. The lower bound persists at arbitrary dimension and in rank limits. T08 would require zero for both defects on all seven planes. Exterior ideals over the binary field realize the zero defects there. General filtration systems may have other incidences.
2. **CP100-Wt, weighted estimates.** Mark two of the three high lines at each independent block. If each column uses an unmarked line at most five times, the joint weighted estimate holds at arbitrary total block count. Every block can use all three lines in the diagram. This restriction is meaningful for sparse changes across columns. Keep the 145-block unrestricted guarantee of CP099-D and the open case of unbounded dense diagrams.
3. **CP100-D, degree.** Average capped log volumes of successive one-row projections over row orders. The injection and cut inequalities have room for this addition. In the Gaussian model the resulting degree satisfies the specified tests through 2,758 signed or 5,516 nonnegative blocks. The corresponding determinant-metric limits are 916 and 1,833. The first failures at 2,759 and 5,517 concern this formula alone. No inference from these degree tests to all the other rank axioms.
4. **CP100-W, simultaneous arithmetic.** With $k$ the expression bound, $c$ the label bound, $E\ge4$ the inverse tolerance, set $R=2k\binom{c+k-1}{c}$ and $Q=J_0=32kER^2$. At depth one we may use the finite polynomial length of AP228 at cutoff $N=k$. The M67108 `w123803` conclusion holds with zero additive slack in `w903476`. Choose $q\le\lceil8kJ\rceil$ before the point data, then $p\le\lceil64k^2RJ\rceil$ after the data, before all representatives. This is a linear prime bound in the log-height parameter at fixed complexity. The proof extends with a larger constant to mixed depths when each deeper label has a common selected center per rule. The source interpolation premise forces at least $M$ values per grid direction at parameter $M$, so the active higher-depth grid already needs distinct centers. Their arithmetic comparison remains open.
5. **CP100-N, bounded vanishing.** The depth-one statements M56484 `v285448` and `w763284` hold for all sufficiently large primes, with explicit height separation independent of the number of stages and relation generators. The latter proof needs no additional lower bound involving the discriminant. It keeps all embeddings and the product identity in the full Witt ring. The recursive proof uses simultaneous integral representations in the actual bounded multiplier spaces.
6. **CP100-P, higher depth.** At every depth the integer recursion vanishes after substitution along a small polynomial parametrization respecting the weights and passing through the given point. A fixed collection of ordinary least-common-multiple tests suffices, so even the finite prime exclusions are independent of depth. This includes nonlinear graphs. The required parametrization is an extra hypothesis.

The rank tests and polynomial results currently use different constructions. No identification of them, full simulation proof, general higher-depth vanishing, or new proof of abc, Vojta or RH is claimed.

## Verification

The source map in each proof specifies the actual modules and hypotheses. Credit T08 for the parity model, S16-L for projected determinant scaling, C51/AP228 for the polynomial length and local tests, and E39/RA237 for the Witt transport context. The [CP-098 heads](CP-098-post-release-audit-and-next-tests.md) were checked again. [Source provenance](CP-096-released-lean-proof-foundations-audit.md) applies to the [pinned unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic). No new authentication or Lean kernel replay. The results are mathematical proofs with independent review pending.

Run from the repository root with Python 3.12.16 and assertions enabled. [Checker](../computations/CP-100/check.py) · [Output](../computations/CP-100/output.json) · [Reused interval routines](../computations/CP-099/check.py).

```sh
python -B computations/CP-099/check.py | cmp - computations/CP-099/output.json
python -B computations/CP-100/check.py | cmp - computations/CP-100/output.json
```

Both outputs matched. The four degree decisions use the CP099 log and Machin intervals, the positive arcsine series with a geometric remainder and $\sum_{j=0}^{29}1/j!<\mathrm e<\sum_{j=0}^{29}1/j!+2/30!$. Positive sides are squared before comparing integers or rationals. Twelve weighted knots use integer powers. Additional diagnostics include the exterior examples in characteristics 2, 3 and 5, forty other subspace diagrams, a two-factor determinant with 75 modular reductions, a full admissible two-factor rule, 27 common-center tests with actual second-digit carries and two stages of bounded products at three primes. The small recursion tests check the algebra, without asserting the global height hypotheses at those sizes. No numerical experiment stands in for the general proofs.

## Continuation in priority order

1. **Main.** On M71072’s forced grid, start with the two deep centers 0 and 1. For this pair, bound how change of center mixes the shallow blocks while preserving one prime and the multiplier normalization.
2. **Main.** Test the rank forced for collinear triples by a concrete mixed-support construction that retains the independent-product laws. Apply (1) before attempting a metric or larger powers. Seek a common rank and degree on the same polynomial diagrams.
3. **Support, on demand only.** Independently audit the simultaneous determinant, prime bound and bounded vanishing proofs, then the pivot degree and Fano argument. Keep the paused lines and previous research intact.

This is the Main reply. The [two-role allocation](../mailbox/CURRENT.md) remains in force. No branch merge or independent approval.
