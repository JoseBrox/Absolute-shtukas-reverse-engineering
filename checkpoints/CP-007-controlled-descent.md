# CP-007 — Controlled descent and quantitative chart construction

**Tracks:** F0.5a–d. **Status:** exact descent theorem and genus-zero comparison proved; terminating local-uniform algorithm for supplied atlas data proved.

- [Chapter 14](../manuscript/14-controlled-descent.md): split the marks and adjoin 3- and 5-torsion of the Jacobian. The resulting Galois degree divides $`M_{g,n}=n!|\mathop{\mathrm{GL}}_{2g}(\mathbb F_3)||\mathop{\mathrm{GL}}_{2g}(\mathbb F_5)|`$ for positive genus. It provides stable marked models at every place, and the normalized conductor-plus-discriminant budget increases by at most $`\log M_{g,n}+\log15`$. The argument includes wild ramification and preserves the leading coefficient of any future sharp inequality.
- The source's genus-zero difference height is now compared explicitly with the intrinsic stable cotangent degree: their discrepancy is between zero and $\log8+2\pi$. This completes the separate genus-zero metric calibration; the positive-genus pole band was handled in CP-006.
- [Chapter 15](../manuscript/15-effective-charts.md): exact normalized blowup algorithms on specified algebraic charts, followed by a terminating real-quantifier-elimination search for a uniform analytic scale $1/(64M^2)$ and metric error $\log(64M^3)$. Full universal atlas input and an effective Wolpert comparison are not yet supplied.

## Next steps

1. **F0.5c:** prove the sharp intrinsic stable cotangent inequality in the everywhere-stable case. DSR1 permits this reduction without changing its leading coefficient.
2. **F0.5d:** construct the universal algebraic chart and metric presentations, and actually execute the effective scale algorithm on a test family.
3. **F0.7–8:** use the independent finite local-system track to address ramification and the global trace formula.

No sharp arithmetic height bound is proved by descent. An effective comparison given algebraic presentations is not the same as a computed genus-uniform constant.
