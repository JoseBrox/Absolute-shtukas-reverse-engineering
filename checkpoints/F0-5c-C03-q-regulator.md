# CP-C03 — Global finite q-jets and rational mixed regulator saturation

**Scope:** F0.5c-C only. Base head 913aea79be53b53a459a214455b814942051a517 (CP-C02). No integration with main or A/B. The branch-local README, handoff and research ledger are updated; independent proof review, priority search and formal verification remain pending.

## Results and exact boundaries

- [AP10](../research/additive-period-geometry/05-global-q-transport.md) constructs a rank-three formal q-difference transport with exact horizontal all-power cocycle, integral p-Frobenius at each formal q=1 neighborhood, and a finite integral jet repair of the other cyclotomic poles by $C_N=\prod_{d=2}^N\Phi_d$. The normalized transports at q=1 act with finite norm one and infinite log-positive norm $O(\log(2+\log N))$ on a source of nonnegative minimum quotient slope. The comparison to the unsaturated coefficient lattice costs $2\log\operatorname{lcm}(1,\ldots,N)=O(N)$ in operator log norm. This is a genuine finite **formal** object over the original coefficient ring, chartwise; no rational-point evaluation, q-chart gluing, infinite refinement descent or AP4 multiplicity relation is proved. Raw Frobenius weights remain present.
- The primary Gestalten passages (Lecture XIII, Conj. 13.3 through Conj. 13.7) and Lahoti–Manam v3 (Thm. 1.7.4, Rem. 1.7.8, §5.4) were reviewed. Neither supplies the requisite all-place Tate descent and metric comparison. The relevant Aoki direction is not taken as an unpublished theorem. See AP10 for scope.
- [AP11](../research/additive-period-geometry/06-mixed-regulator-and-residue-saturation.md) uses Asakura's established Legendre $K_2$ symbol and identifies the degree-two pushforward in his syntomic formula with twice that symbol, by an exact Steinberg identity. The class is defined on the original rational curve with good integral support outside the primes of abc. This is a mixed elliptic–Tate regulator (not AP9's vanishing cup-square), with a nonzero real regulator on every positive rational fiber and a proved $O(\log(2+h))$ cost in the specified real cycle coordinate. At good ordinary primes the projected syntomic regulator is integral in the actual quotient of the good de Rham lattice by the saturated unit-root line. Asakura's continuation theorem is applied on its genuine Hasse-invertible domain, with the lift fixing the rational point.
- AP12 computes the actual depth of the residue divisor of that doubled symbol at the main component of the nodal fiber at each odd prime dividing b: it is $2v_p(b)$ times a primitive divisor. AP13 proves the common denominator for all such depth divisions (even for all formal contact depths at primes dividing abc) has logarithm $O(\sqrt{1+h})$, sharp in this normalization. This is a **positive independent sublinear estimate for a specific globalization loss**, not merely a lower-bound obstruction. The minimal enlarged rational source line has nonnegative degree, the collected global residue map has sublinear total positive log norm, and the good ordinary quotient regulator maps acquire at most the same denominator budget in total. The real norm is unchanged. The global residue target is a trivial-degree divisor space, not the AP4 Hodge target.

## Exact checks

Executed from the script now included in the repository:

~~~sh
python3 research/additive-period-geometry/check_c03.py
~~~

Python 3.13.5, SymPy 1.14.0, integer and rational arithmetic only. Script SHA-256:
0489814ee002461293f982d532b1761e93e9b8e368e53cb0e770d31ec0b6e137.
Git blob: 6acc44786af897db41c70011be35b7b651b85d3d (matches the tested local file).

~~~
{'cocycle': 2592, 'horizontal': 648, 'jet': 135, 'periodic': 240, 'hasse': 253, 'hypergeometric': 256, 'depths': 1582, 'symbolic': 4}
total 5710
~~~

These are coefficient identities at q=1,2,3 through the indicated finite orders and Frobenius powers, exact polynomial divisions for N<=10, modular periodic approximants, Hasse polynomial comparison with exact point counts at odd primes through 43, coefficient majorants, and exact rational symbolic calculations. Depth divisibility/minimality checks include coprime a,b<=50, a=1 high 2-power families, the exceptional triple (2,3^10*109,23^5), and the prime-exponent construction for the sharpness example. The uniform bound is proved analytically for every triple, not inferred from tests. The script does not numerically evaluate the p-adic regulator or verify the source papers; those are cited theorems with their hypotheses checked. Nor does it constitute independent proof review.

## Priority assessment: partial positive milestone; full gate open

CP-C02 had only local positive transport and a linear-loss obstruction. CP-C03 obtains an actual globally compatible finite formal system and, separately, a global arithmetic regulator on the original rational base with a sharp sublinear estimate for residue-depth saturation and controlled ordinary quotient/real norms. This is a substantial restricted advance toward the user-specified globalization objective and merits explicit reassessment of the regulator route's priority. It is not a new all-place controlled absolute comparison or an AP4 map. The published regulator construction is credited to Asakura; the new use and common-lattice estimates are limited to the propositions proved here. Keep this branch independent, with no merge or promotion decision made by the agent.

## Next tasks (F0.5c-C; in order)

1. Complete AP11–13 on all boundary charts and all components of the bad models. Compute the actual log-crystalline/syntomic Frobenius-extension comparison, not just its tame residue. Determine whether depth saturation suffices for that comparison or whether a new linear loss appears.
2. Remove the ordinary-projection restriction: analyze the full Frobenius defect, including the unit-root component and supersingular points where the Hasse polynomial vanishes. Prove a nonzero operation in the actual filtered comparison category and relate the target metric to the stable Hodge line.
3. Identify the AP10 q-transport with a motivic/absolute realization if possible, with actual chart and refinement descent, or prove that this cannot supply the needed regulator extension. Do not equate compatible finite formal jets with an evaluation at a rational point.
4. Only with a nonzero AP4 map, combine independent source slopes and all-place norm estimates, including the AP3c lower-bound constraint. F0.6 number-field and F0.8 spectral consequences remain downstream, not current claims.

See the [live track README](../research/additive-period-geometry/README.md).
