# ULS-P1 — Sufficient condition for promotion and prioritization of Track `F0.5c-F`

**Decision rule for orchestrator evaluation, not a proved theorem.** Paralleling [RAG-P1](../relative-addition-geometry/PROMOTION.md), this file defines a concrete, falsifiable mathematical milestone under which the coordinator on `main` may promote the **Unified Logarithmic Absolute Shtukas / Prime-Selectable Seesaw** track (`F0.5c-F`, [Issue #12](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/12)) from an independent research branch to a primary foundational route alongside C and D/`main`. Individual proved theorems and obstructions (`ULS1–2`, `BP1–6`) may be audited and integrated into `main` independently of full track promotion.

---

## The promotion milestone (`ULS-P1`)

At a fixed nontrivial even weight $k_0 \ge 4$ (preferably $k_0 = 4$), or on a fixed rank-$2$ base block realizing the `SlopeTwoExplicit` regime (`ULS2b`), construct a **prime-selectable multi-channel or Kodaira–Spencer-coupled global arithmetic comparison** satisfying all four conjunctive criteria below:

1. **Immunity to the `BP1` / `BP1b` fake-relation test (mandatory structural gate).**
   Let $(\tilde a_m, \tilde b_m, \tilde c_m) = (a_0^{1+\varphi(c_0^K)m}, b_0^{1+\varphi(c_0^K)m}, \tilde a_m + \tilde b_m)$ ($K \ge 2$) be the fixed-curve primitive fake-relation family of Theorem `BP1` on $E_{a_0/c_0}$. The proposed global comparison object and norm budget must **detect the valuation-depth / Kodaira–Spencer coupling defect** $\Delta_{\mathrm{val}}(\tilde a_m, \tilde b_m, \tilde c_m; E_{a_0/c_0}) \asymp m \log b_0$ across all places $v \le \infty$ (rather than remaining uniformly $O_{k_0}(1)$ on $(\tilde a_m, \tilde b_m, \tilde c_m)$ as single-channel active-place comparisons and single-prime $\ell$ relaxed Selmer duals do), while evaluating to $o(h)$ or $\varepsilon h + C_{\varepsilon, k_0}$ on the **true** geometric triple $(a_0, b_0, c_0)$ of $E_{a_0/c_0}$ uniformly as $(a_0, b_0, c_0)$ varies over all primitive positive triples with all three channels active.

2. **Genuine multi-twist / frame-selection lower covolume (`star_inequality` Leg C).**
   Construct a family of prime-indexed rational frame transformations $\{\Theta_{\xi_v} : \mathcal V_{\mathrm{target}, \mathbb Q} \to \mathcal W_{\xi_v, \mathbb Q}\}_{v \in T}$ (analogous to `EffectiveSubspace.Frames` `fF v` in `ULS2a` and `TwistedLattice` in `grh-lean`) such that:
   - Each $\mathcal W_{\xi_v}$ carries an **independently defined** integral lattice spine and Archimedean exterior metric (not transported from `CB16` or `CB41` to force the answer);
   - At each active place $v \in S_{\mathrm{act}}$, the selected channel $\xi_v \in \{a, b, c\}$ makes the local boundary unit $v$-adically invertible while paying only the one-layer reduced logarithmic modification (`InLogLattice`);
   - Across all places $v \le \infty$, the global product formula yields an **explicit lower bound on $\log\operatorname{covol}(\mathcal V_{\mathrm{target}})$** (or on the unquotiented rank-$2$ block $B_{k_0}$ at slope $2+\varepsilon$, `ULS2b` Step 1) that is **not** a restatement of $\log R_* - h$.

3. **Uniform all-place comparison budget.**
   Every carrying, saturation, log-PD Dwork (`BP4`), cyclotomic irregularity (`CB66 + A158`, `BP5`), inactive-prime, and Archimedean Wronskian/Hodge (`BP3`) cost must be explicitly charged, yielding a proved error $\le \varepsilon h + C_{\varepsilon, k_0}$ (for fixed-weight slope $1+\varepsilon$, or slope $2+\varepsilon$ on the unquotiented rank-$2$ `SlopeTwoExplicit` benchmark provided a noncircular amplification bridge to slope $1+\varepsilon$ is also specified). No target Diophantine inequality (`abc`, `Vojta`, `EffectiveSubspace`, `GP`, `AP4`) or unproved Selmer/Iwasawa vanishing conjecture may be assumed.

4. **Auditability and specialist compatibility.**
   Retain compatibility with C's higher Eisenstein realization, A's nonabelian/mixed saturation formulas (`CB65`/`A157`), and D's all-weight real regulator (`CB46`). Provide complete mathematical proofs, exact finite verification scripts, and survive independent review on `main` under [WORKFLOW.md](../../WORKFLOW.md).

---

## Current status

**Not yet satisfied** at `CP-F01`. Theorems `ULS1–2` and `BP1–6` establish the architectural hierarchy, refute the uncoupled active-place and single-prime $\ell$ relaxed-Selmer lower-bound shortcut (`BP1`, `BP1b`), isolate the exact coupling defects (`BP2–BP3`), and prove sharp quantitative bounds on Bottlenecks 3, 4, and 5 (`BP4–BP6`). Constructive realization of Criterion 2 is the task of `F-001c` and `F-001d`.
