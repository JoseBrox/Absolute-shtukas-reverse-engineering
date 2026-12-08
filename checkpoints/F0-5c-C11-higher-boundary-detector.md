# CP-C11 — Higher cyclotomic boundary, adaptive weights, and relative determinant audit

**Mailbox C-004 / supplementary six-direction research request.** Read the live main C/A/E inboxes at initial main 3a2df469d5f600835cf15326170eeb7240b0372f and again at 57d6b781386732e41215bdd853741a25c86be602. C-004 remains active, with A-004 and E-001/E-002 interfaces. Starting C branch 73092559c983e5ed8959612aafabb6f578c3da5b. This is branch-local work, not a change to the main mailbox. E's RAG-P1 promotion gate and D's independent determinant/lower-bound argument remain distinct.

## New results and their precise status

1. **AP42, full arithmetic class and determinant.** Extend AP34b from moving differences to all three local level-four Eisenstein classes. In addition to the augmentation/monodromy class and the convergent positive-order moments, the isolated point has a genuine cyclotomic boundary term
   \(-\widetilde c_{k+1}(-1)/(4k!)\), in the bottom Tate line. The proof uses the actual finite theta product, the single zero-order row, and an independent monomial-moment argument on the algebraic parameter curve. For the CB16 alternating operation the monodromy reference cancels; the selected cusp has the previous AP32 full primitive and the two unselected cusps now have explicit full-coordinate formulas with a nonzero candidate constant in the last grade. This class decomposition is unconditional on the vertical filtered comparison. The bad-point filtered evaluation of the positive-order pieces retains the AP47 audit dependency. Conditional on it, (42.4) bounds inverse loss independently of contact depth wherever the bottom constant is nonzero and of controlled valuation.
2. **AP43, adaptive weights.** At odd p the cyclotomic bottom parameter is computable by the ordinary root-of-unity crystalline polylogarithm comparison, not the vertical specialization. Proved a finite-character criterion for a nonzero parameter of valuation k+1: some weight \(k\equiv0\bmod4,\ 4\le k\le2(p-1)\) works at every odd p. On the specified parameter/carrying frames this gives a conditional inverse-loss bound for individually selected tests at unselected active odd primes p≤P of O(P² log(2+P)+P log(2+h)). It is sublinear at the earlier cutoff P≤(1+h)^{1/5}. Selection differs from prime to prime; it is not the common CB16 shortness/abundance operation. The remaining large primes and the dyadic boundary constant are not controlled. Empirically weight 4 suffices at every odd prime ≤20000 except 37, where weight 8 works.
3. **AP44, higher-dimensional local map and relative Wronskian.** All two-row minors consist of W and s(eta) wedge W. Their max norms are equivalent up to explicit depth-independent eta-column bounds on the stated parameter frames. The full relative primitive satisfies the triangular connection \(\nabla_D W=f_v b_0\) with the actual normalized modular Eisenstein differential as coefficient. Exact osculating determinant formulas retain a factor \(f_v^k\) or \(f_v^{k+1}\) and therefore linear contact even when the last Tate constant survives. This does not produce free new independent global arithmetic columns.
4. **AP45, marked cone.** The pure and extension Frobenius cones are quasi-isomorphic (their quotient is contractible). The unmarked relative determinant cannot detect the extension column. Keeping the distinguished top lifts gives a nonzero obstruction class in the pure cokernel, of formal annihilator exactly (T^{p-1}). The evaluated integral parameter-lattice length is max(0,(p−1)d−v) with v the valuation of the normalized column. It is torsion and dies at rational fibers; it does not cancel the original ideal cost or supply the independent global lower bound.
5. **AP46, common arithmetic boundary map.** Residue contraction followed by actual universal cusp specialization maps the indexed exterior line to fixed global cyclotomic H^1 classes. The selected map is zero; the other two are nonzero at coefficient prime 3 (all even weights). This is genuine family-level arithmetic data, not a fixed rational scalar ansatz or a common norm-compatible realization of the evaluated CB16 line. Even its independently fixed target incurs linear forward loss on the balanced family (a,b,c)=(3^n,3^n+1,2·3^n+1). Taking their direct sum does not remove this obstruction.
6. **AP47, structural audit.** Rechecked ordinary/divided-power normalization, Tate product row indexing, actual cyclotomic cusp theorem, monomial cancellation, logarithm pro-system transitions, filtered splitting transport and monodromy. The corrected AP38 formulas survive the algebraic audit. However, the identification of the precise Tsuji/Faltings relative comparison ring with the logarithmic PD presentation used in AP38's vertical stalk map is **not independently certified** by the sources located. Keep AP38 as a candidate proof with this explicit comparison-preserving identification as an audit dependency, not as an independently closed result. For acceptance purposes the new higher filtered bad-point evaluations are conditional on that step. This does not affect the purely cohomological identity or the ordinary-point odd-prime adaptive nonvanishing. The higher integral original-model wild comparison remains open.

## Verification

Run the exact finite checks in research/additive-period-geometry/check_c11.js with Node. The actual executed environment was an ECMAScript isolate, using BigInt for integer coefficients and exact bounded integer arithmetic for the modular loop (products < 20000² < 2^53); not claimed local Node execution.

The run returned:
- parity 32320 (three parity coefficient expansions and sum);
- recurrence 16316 (two other-cusp coefficient identities and consecutive Gamma factors);
- wronskian 6288 (triangular support and pivot checks for monomial input);
- valuation 550000 (finite tests of the common beta bound);
- characters 2262 (individual tested character sums);
- adaptive 2261 (all odd primes through 20000);
- cones 1680 (evaluated annihilator-length arithmetic).

Total 611127 counted exact finite checks; maximum first successful weight 8; exceptions to weight 4: [[37,8]]. Script blob 2244eba98f77cb9e489b7db94fb8108f0aa9f465. These are consistency checks and finite evidence, not proof of period-ring or arithmetic-cohomology comparison, nor a uniform theorem about p-adic L-values.

Source audit: Kings arXiv:1304.7161v2 (Definition 3.2.3, Theorem 4.7.1, Corollary 6.3.5); Tsuji Caltech seminar notes (2001), printed pp.1,7–8,10–16; Andreatta–Iovita log-PD construction; references and exact source limitations in AP47. Independent expert review and kernel verification remain pending.

## Files

- research/additive-period-geometry/23-higher-boundary-detector.md — AP42–43.
- research/additive-period-geometry/24-relative-wronskian-cones.md — AP44–46.
- research/additive-period-geometry/25-vertical-comparison-audit.md — AP47.
- research/additive-period-geometry/check_c11.js.

## Next priorities

1. Independently discharge the precise AP38 comparison-ring identification and specialize the genuine higher integral log realization, including potentially good/wild 2. C-004's integral comparison task has not been superseded.
2. Investigate the dyadic cyclotomic row and fixed-weight size/nonvanishing of the odd-prime constants. Use the actual cusp classes in a relative construction retaining both other residues, rather than forcing each coordinate into a trivial lattice.
3. Work with A-004/E-001 on realizing a common arithmetic, not placewise selected, version of the higher boundary map. The marked cone and actual cusp maps supply concrete local/family inputs, with the original AP36/A90 costs retained. D/main still owns the global lower bound and abundance/shortness argument.
4. Attempt a varying-weight selection only if the global compatibility and target determinant are controlled independently. AP41, AP44 and AP46 are mandatory obstructions to the naive selections.

**Gate:** substantial new local boundary information and a limited adaptive estimate; no common nonzero *norm-controlled* arithmetic comparison, no uniform higher integral wild descent, no independent lower bound. No AP4, GP, abc, RAG-P1 promotion or merge claimed.
