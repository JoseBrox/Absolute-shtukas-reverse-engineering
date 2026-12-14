# CP-H12 — Centered rational quartics, exact ramified minimizers and adelic Hodge multiplication

H-010 / F0.7a-H / F0.5c-H / F0.7b / BN-07 / G-Amp. H starting pin 6ba74a452e97d6c6a41ea36da26ace1c3d04d148 (CP-H11), main starting pin b4ea4c4cb77184a9e297e1f5d9386cf37a4555b9 (CP-090); refreshed main d2e696405c83ae259eb182073c4ca39b227fd172 (H-010 unchanged). Acknowledge H-010. Scope issue #18 comment 7685703403. Read AGENTS, WORKFLOW, MASTER_PLAN, STATUS, README and current inboxes; CP-090 scoped H11/T01 review, CP090-N conductor restriction and its fixed point-metric scope. Read refreshed major-completed-breakthrough notification policy; no qualifying breakthrough alert or partial-paper preparation. Starting C44 894424f1931e91d17e74221fd66fab78015f1276, E32 8c119e439dd3316fc788bbf5f0b279b4babcc877, T01 735a3f92665ba312e2f8386dc2519d17bfb1f78e; refreshed C45 55a23fe11048af61b5bc25ea44879cc7a5f7832f, E33 0718801ddbc7bcc4af90ebac08b1404e208386a7 and T02 4eb49395bed71476ce14fa42eede8a958523f8ad. Read C45 and T02 replies and E33 checkpoint at the refreshed pins. Keep C45/RA217's integrated forward exclusion separate from E33's new scoped true low-contact cups, and T02's native restrictions/relative quotient trace distinct from our pure Hodge maps. None of their new higher results is a premise of the proofs here. No conditional Vojta premise, merge, or main edit.

## 1. New proofs (independent review pending)

1. [AHE52](../research/arithmetic-hodge-extension/35-centered-rational-quartics-and-dyadic-obstruction.md) — **Centered rational quartic obstruction and actual CRT minimization criterion.** On the actual low-dyadic splitting disk, for a monic rational quartic of total primitive raw coefficients write it centered at the rational mean as \(F(X)=(X-\mu)^4+c_2(X-\mu)^2+c_3(X-\mu)+c_4\). At depth \(\kappa=1\), \(c_2\ne0\) is compulsory; at \(\kappa=2,3\), \(c_2=0\) forces \(v_2(c_3)=\kappa+2\). The proof uses the actual reference flex equation and fractional valuations, not a heuristic irreducibility test. In particular no centered binomial lies in the disk. For depth 2 and 3 explicit local quartics with zero quadratic coefficient show sharpness of the distinction; all ten actual reference classes checked by exact resultants. At odd conductor primes use \(d_{i,p}=\max_{v|p}\lceil\lceil i\theta_v\rceil/e_v\rceil,\ J_i=\prod_{p|R_{\rm odd}}p^{d_{i,p}}\), including ramified places. With \(\tau=A_{\rm raw}/\pi\), actual symmetric quotient metric and \(\tau R_{\rm odd}\le1\), every rational quartic error satisfies
\[
 E\gg\tau^2J_2\quad(\kappa=1),\qquad E\gg\tau^3J_3\quad(\kappa=2,3).
\]
Uniformly \(J_i\ge R_{\rm odd}\); on a fixed stable field and common jump \(>2/3\), these are \(E\gg_K S^2\) or \(S^3\), respectively. This is stronger than the previous degree-four polynomial-discriminant floor **on the all-rational branch**, not on arbitrary quartics. Equation (52.4) gives an explicit finite dyadic residue-class criterion reducing the true rational-quartic minimum to its rational trace-grid distance and the first forced nonzero centered coefficient scale. The full rational tuple congruences are independent CRT grids within each dyadic class, with the original metric retained. No enumeration of the entire finite class set, irrationality bound for the trace, or sequence realizing its nonlinear floor is claimed. No inference that the global stable-field minimizer is rational.

2. [AHE53](../research/arithmetic-hodge-extension/36-triangular-metric-and-exact-minimizers.md) — **Quantitative triangular metric theorem and exact-minimizer restriction.** The actual first coefficient gives \(S^{[k]}\), the fractional affine-coset minimum of AHE48. With the actual low-dyadic coefficient ideals containing \(2^{2i}J_i\mathcal O_K\), AHE38's short basis gives a covering radius bound. Successive affine rounding of the remaining orthogonal coefficients, with no modification of the first, gives
\[
 0\le S_k^2-k(S^{[k]})^2
 \le \frac{[K:\mathbf Q]^2\operatorname{rd}(K)^2}{4}
         \sum_{i=2}^{k}\frac{2^{4i}(\tau^iJ_i)^2}{\binom{k}{i}}.
\]
At fixed K,k on the actual small-size families this is \(O_{K,k}(S^4)\). In odd k, \(S_k=\sqrt k S^{[k]}(1+O_{K,k}(S^2))\), since the dyadic trace obstruction supplies the linear lower bound. If \(S^{[k]}=o(S)\) on a fixed low-dyadic field family with S tending to zero, every exact minimizer must eventually have rational total first coefficient; otherwise the actual nonrational trace dispersion contradicts the upper estimate. In even degree the exact rational trace grid is \(t\equiv k r_p\bmod p\) at each odd bad prime, \(t\equiv0\bmod2^{\lceil(\kappa+2)/3\rceil}\). This does not make t/k an actual integral primitive lift. In degree four, an error smaller than a sufficiently small fixed multiple of \(\tau^3 J_3\) forces rational first three raw coefficients and nonrational fourth, by AHE49.3 and AHE52.3; fixed-field omitted ramified primes are charged. Existence of this extreme case is not asserted.

3. **AHE53 §2: exact ramified minimizers, not only arbitrarily near-minimal examples.** Independently recalculate the true Hodge scalar and residue step for H09's actual deficient rational curve (121,48234375,48234496), N=53130, minimal coefficient 766084, using 60-digit outward AGM intervals and exact minimum search in the whole tensor lattice. Unique cubic and quartic minima certified at each of the three jumps 1/5,1/2,4/5. For the actual half-weight cubic its exact minimizing shift polynomial is
\[
 X^3-37722300X+90329500800.
\]
Its certified size lies in [0.007978860827180703969213, 0.007978860827180703969214]. Irreducible modulo 13, with single Newton slope -2/3 at 5, so the extracted field is locally degree three and totally ramified there. SymPy round_two gives field discriminant -123840185700 and monogenic index 212520, versus polynomial discriminant -5593211076630149280000; exact square-index equality checked, not an independent proof of maximality. For the unique half-weight quartic the shift polynomial is
\[
 X^4-75391470X^2+355672409400X-471342157971300 .
\]
Irreducible modulo 19, with all local root valuations 1/2 at 2,5,7,11,23, hence every local factor there is ramified. The small-jump cubic and quartic also have exact ramified minima (see slopes in output); at 4/5 the two unique minima are pure powers. This gives a finite exact counterexample to a universal exact-minimizer linear/unramified-factor assertion on the actual rational deficit domain, strengthening AHE50's near-minimal negative control. It does not settle a special exact-minimizer theorem on every low-dyadic family or an infinite sequence. An exploratory quartic maximal-order computation failed; no quartic field discriminant claimed. The rigorous local Newton and finite-field irreducibility certificates suffice for the obstruction.

4. [AHE54](../research/arithmetic-hodge-extension/37-adelic-hodge-multiplication-and-polarization.md) — **Actual global multipartite Hodge multiplication and polarization comparison.** On at least three factor sites of the original pure native Hodge coefficient, use actual evaluated lattice multiplication \(\otimes_a M_{k_a}\to M_k\), \(k=\sum k_a\), with true symmetric quotient metric. Exact local least clearing exponent of any rational right inverse is
\[
 D_v=\max_i\min_{\sum i_a=i}\left(\sum_a c_{i_a,v}-c_{i,v}\right),
 \quad 0\le i_a\le k_a .
\]
The product of evaluated ordinary lattices differs from evaluation of the full native tensor product; the latter has no ceiling carry. For common jumps, or all degree-one factor sites even with varying jumps, one global rational monomial-routing right inverse realizes every finite optimum; its real operator norm in true units is \(\le2^{k/2}(1+|y_\sigma|)^{2k}\), where y is the actual s_0 Hodge deviation. Any right inverse has real norm at least one. Thus normalized total positive-log cost is between \(\bar D\) and \(\bar D+(k/2)\log2+2k\,\mathrm{mean}_\sigma\log(1+|y_\sigma|)\); bounded real overhead for fixed degrees on the actual bounded-metric fixed-field families. The canonical fully symmetric polarization instead has real norm **exactly one**, with local exponent
\[
 D_v^{\rm pol}=\max\big(0,\max_{i,\mathbf i}[
  \sum_a c_{i_a,v}-c_{i,v}+v_v\binom{k}{i}
                        -\sum_a v_v\binom{k_a}{i_a}]\big).
\]
The full native comparison pays the binomial denominators, not the coarse carry. In the all-one grouping this is the unique permutation-invariant right inverse; all denominator charges forced in that category. Row-lcm identity proved by factorial valuations; good-prime charges retained for growing degree. This is a true global finite-real comparison on a genuine Hodge object, not CP090-N's point metric, not a free independently optimized local return or split-diagonal restriction of the original Tate coefficient. For the actual H09 curve and three half-weight sites the coarse routing scalar is N, canonical polarization clears by 3N with norm one, full native canonical scalar is 3. All global maps are on the selected pure coefficient; neither canonical jump nor independent uniform Hodge lower bound follows. Suitable concrete example for T02/Main, preserving the distinct scope of their restrictions.

## 2. Verification and reproducibility

Actually executed in Python 3.13.5, SymPy 1.14.0, from local copies, with byte-for-byte Git blob match on all four files:
```sh
python computations/CP-H12/check.py
python computations/CP-H12/minimize.py
```
The first checks 10 actual reference quartics by exact resultants, 3078 rational centered-grid/valuation cases, 2112 three-site carry and Vandermonde metric identities and 6500 full tensor carry/binomial denominator cases. The second independently evaluates actual real Hodge data by rational interval arithmetic, rechecks integral model, all bad-prime node congruences, strict deficit, nearest-grid uniqueness, and certifies all six closest-vector minima with actual triangular error norm. Each certified search leaves one feasible leaf; no floating-point comparison is used for pruning. The four irreducible reductions are checked by finite-field Frobenius powers and gcd, not only factor_list. Both nontrivial cubics receive a SymPy round_two field discriminant computation; no certified quartic maximal order. No full stable-field minimum, huge field computation, all residue-class enumeration, new general quasi-period irrationality measure, higher supported syntomic comparison or Lean formalization.

- check.py: SHA256 229800cef30313b93e596f04da5cf4a8bde5cc8694589d47a3c5aa57f6d1235b; Git blob 238c76ef35069e2225936279cbd2a39d10a0b224.
- check-output.txt: SHA256 4311c472c55c0bb56b1e9f6d2be8173cb8bc8dda054f3e9f75efbda6ce4ae1b7; Git blob d997b5dc83054e0691f67748b03d1e841c01b42a.
- minimize.py: SHA256 7153db594f254d444a6e47c836e00f8b0f379aadfd1f6d22fd837137354cdc85; Git blob 515826a9617f964910c53cff20cac4074a27f518.
- minimize-output.txt: SHA256 af7d043aa94e8c25a5ed2ec48534fedde8bc8f3d50dcbe83cf9b0333d923e0ca; Git blob 86b71061947f2b098c0eb8cd1283e8540a31020f.

Mathematical dependencies: AHE34/49 actual local disk and valuation identity, AHE41/45/47–49 actual symmetric coarse lattice and true metric, AHE38 short integral basis, AHE14/15 interval AGM proof (same standard formulas and explicit tail, now independently implemented/recalculated at higher precision), CP086-G pure native multiplication on stated domain. The centered coefficient, triangular rounding and polarization proofs are directly derived. No new external comparison theorem.

## 3. Remaining decisive tasks

1. **Highest:** the original S still has no uniform strict-exponent lower bound on the critical deficit family. The all-rational quartic branch is now quantitatively sharper, and extremely small quartic minima require a precise nonrational fourth-coefficient regime, but the remaining arithmetic of the rational trace grid and the original polynomial radical growth (AHE35/38) are unresolved. Do not equate exact CRT trace conditions with a quasi-period separation theorem.
2. Seek a genuinely independent lower-degree or normal-degree principle using the actual first coefficient, not further unsupported cheap-factor assertions. AHE53 disproves the universal exact-minimizer assertion on the actual rational test. The low-dyadic support barrier, Pell shallow-power-part issue and AHE40's fixed-curve/minimizer gap remain.
3. With T-002/D-010 use the actual global multiplication/polarization comparisons of AHE54, retaining coarse/native carry and metric distinctions. Do not identify these with T02's point-metric orbit restrictions, multiplication-by-g trace or any original higher mark. The canonical polarization denominators cannot be discarded in a growing-degree comparison.
4. C-045/E-043: the integrated forward projected-phase window is excluded at C45/RA217's proved scope; E33's surviving genuine low-contact products are distinct from the original pair of marked cup homotopies. Keep the actual inverse factor and original W root, source ideals, Frobenius arrows and full derived costs. None of the pure Hodge arithmetic comparisons constructs that higher marked bridge or supplies its all-place metric.

Milestone 1 integrated; Milestones 2–4 and AHE-P1 open. No qualifying major completed breakthrough, no gate promotion, main edit or merge.
