# CP-078 — Weighted-row correction, graded Tate determinants and route audit

Main base `92e672e1e732db10de6f344844d8217245a28688`. Issue #10 scope comment 7615769021. C32 `176c62e491d90cd38d90ac1ae793c7f9be85c188`, A40 `2bd23eb3d395f4c7099839ce9e540430e18863de`, E23 `ac0b741b75e9f5f0df81be282683fe4566702fcf`. Carbon F01 remains inactive; B12 is secondary. No specialist branch merge or PR approval.

## Results and limits

1. [AKS33](../research/grh-comparison/96-weighted-row-relative-correction-and-boundary.md): actual relative variation of each original weighted moment row, including the diagonal nonunit ratio index, actual ordinary unit-group corrections and both terms of the weighted cocycle difference. Triple variation has cancelling explicit cross terms. On RA179's characteristic-zero finite lisse boundary the comparison extends to finite étale transfers and completed cochains with given coherences. This does not construct the required coefficient-valued finite syntomic/log transfer in mixed characteristic, the source-ideal comparison or the two actual supported cup homotopies. It supplies a concrete next comparison theorem.
2. [AKS34](../research/grh-comparison/97-graded-tate-determinant-and-small-joint.md): apply the FKM syntomic logarithm theorem on matching Tate grades, combine with integral local Tate duality and RA181, and compute the indexed finite lattice in specified graded determinant coordinates. The full and first mixed-layer weight-four generators at residue p are

$$
\frac{(p^3-1)^3(p^2-1)^4(p-1)^5}{p^{35+3v_p(2)}},
\qquad
\left(\frac{p^3-1}{(p^2-1)p^{3+v_p(2)}}\right)^3.
$$

Their leading signed log lattice factors are respectively -13 log R_* and -6 log R_* at fixed weight, with explicit Euler and factorial corrections. This closes auxiliary graded determinant accounting, not the independent degree inequality for CB100. The fake-relation control continues to exclude an inference from those unmarked factors alone. No general filtered-gauge theorem is asserted.
3. [AKS35](../research/grh-comparison/97-graded-tate-determinant-and-small-joint.md): extend the actual root-fixed invariant calculations to AP161's smaller primitive mixed layers. The rank-16 first layer has exact global relative cokernel

$$
C_4\oplus C_2^3.
$$

All its local obstruction classes occur root-zero. There is no remaining global localization ambiguity for this layer. Rank 23 has exponent four and length 14+s, rank 35 exponent eight and length 19+s, with 0<=s<=2 in each applicable comparison. These s values need not agree. Retain omitted mixed quotient costs. No substitution for the full higher supported coefficient is claimed.
4. [CB102](../research/grh-comparison/98-exact-global-lifting-algorithm-and-route-assessment.md): all actual global cocycles at modulus M factor through the actual maximal exponent-M abelian Kummer extension of the coefficient/roots-of-unity splitting field, unramified outside S. The S-class-group torsion contribution matters. This is a complete finite reduction, not a rational-radical overgroup necessity test. On CB77's image inputs the initial splitting degrees are 2^22 at M=128 and 2^30 at M=512. The actual field/class-group computations are not executed. The prescribed F7 lifting test, the next b digit and exact scalar remain open. First digit zero.
5. [CB103](../research/grh-comparison/99-abundant-precursor-weighted-tail.md): on A229's abundant calibrated precursor group, use determinant separation of reduced ratios to bound the number of precursors with excessive contact at a fixed prime. Obtain an exact weighted mean upper bound and separate moderate/ultralarge sufficient tail estimates. The actual common weight envelope and its bounds are not proved. This is not a new unconditional prime cutoff.

## Scoped specialist audit

- **C32:** retain AP158–160; AP161's primitive smaller mixed-degree subobjects are useful without equating their higher diagrams. AP162's all-orders 32nd power at 2 follows from the actual product factorization with integral binomial factors and unit first derivative; the exact class has order 2^max(n-5,0) on each finite nontrivial infinitesimal disk (odd matching primes: p^n). AP163 overlaps CB101's F6 existence and F7 parity test. No raw supported comparison or new marked digit.
- **A40:** A226's extra norm-unit orbit overgroup failures do not decide actual Galois liftability. The strict short corrections remain subject to A223's obstruction. A227's uncarried jets and A228's finite connection threshold and hybrid signed determinant are kept distinct from a degree theorem. A229's abundant-precursor selection is a substantive improvement on the same calibrated family: the stated full-contact cutoff is h^(6/5)(log h)^9/(log log h)^2, with mass O(h/log log h) on the pinned sieve inputs. CB103 extends the sufficient weighted criterion, not that proved cutoff. The original logistic family is separate.
- **E23:** RA178's genuine relative unit correction and form-shifted relation-ideal filtration preserve the obstruction to horizontal truncation. Retain both supported overlap lengths even where signed cancellation occurs. RA179 provides the finite lisse boundary equivalence and given coherent cups, with signed finite correction Euler length zero; AKS33 extends the transfer/completion interface. RA180 supplies matching-prime all-depth results and an unbounded off-prime example; do not generalize fixed AT-1 clearing. RA181's off-prime graded determinant proof is used in AKS34. No independent marked positivity.
- Reviewed the indicated checkpoints and proof interfaces, not an independent full replay of every specialist script or every asymptotic and comparison theorem. Their stated hypotheses and proof status are preserved. No central gate promoted.

## Route assessment

See the [route-by-route assessment in CB102](../research/grh-comparison/98-exact-global-lifting-algorithm-and-route-assessment.md). C and E have concrete intermediate comparison targets; A has precise finite arithmetic decisions, with a complete but presently enormous finite algorithm. A/C/D prime incidence has a substantive new selection idea but needs further quantitative estimates. Main/D's global positivity still lacks its decisive independent inequality mechanism. The capacitary route is stalled within the existing scalar-germ architecture. Carbon is inactive; the separate spectral route still lacks a passage from bounded/twist-averaged estimates to unrestricted fixed-representation positivity. Preserve all acceptance gates. This is a research assessment, not a mathematical theorem or a change to the announced targets.

## Reproducibility

- Run `node computations/CP078/check_graded_determinants_and_rows.js`: executed 64,476 exact finite checks (224 determinant factors, 56 full telescopings, 16 weight-four formulas, 23,364 ratio multiplication identities, 6,000 cross-term identities, 34,816 small matrix kernel cases). These certify the algebraic calculations at the tested inputs, not the FKM or prismatic comparison theorem.
- Run `node computations/CP078/check_filtered_root_fixed.js`: executed all 18 local filtration cases, 2,716 generator rows and 1,164 direct modular kernel substitutions. Modulus 2^24, pivots at most 9, so the pinned mod-2^14 unit coordinates suffice. Uses the actual action inputs. Not a global Galois computation.
- External sources inspected: FKM Theorems 1.1.1, 7.2.3 and relevant limitation; Anschütz–Le Bras Theorem 4.6.10. No Lean certificate or independent review of the new proofs; no claim of live rendered-math inspection.

## Next steps

1. Main/D highest: investigate the genuinely coefficient-valued syntomic logarithm/finite supported transfer and an independent arithmetic positivity mechanism for the actual coupled extension with all CB100 costs. Do not substitute an auxiliary determinant for the marked degree.
2. C-035: prove the original weighted supported row transfer with actual ideals, both endpoint arrows and both cup homotopies on the raw/saturated comparison; carry the normalized limit and tails.
3. E-033: construct the integral higher secondary operation inducing the completed lisse boundary maps and coherences, retaining the positive correction index and all determinant costs; compare the actual compact-support dual.
4. A-035: compute the actual F7 obstruction or A223 pairing, then actual F9 stable-basis data. Use a feasible smaller actual quotient with a proof of completeness for the specific obstruction; pursue A229/CB103's remaining prime-tail estimates.
5. Preserve AT-0–15 and all acceptance criteria. Carbon remains inactive. B remains secondary; no spectral promotion.

Full supported KS realization, independent same-object degree lower bound, exact marked scalar and unrestricted prime tail remain open.
