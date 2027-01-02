# Research handoff — Metrized Logarithmic Absolute Shtukas and the Three-Leg Seesaw (`ULS`)

**Track `F0.1` / `F0.5c-F`** (interfacing with `F0.6` and `F0.8`). Independent concurrent architectural and bottleneck investigation, anchored at `main` commit `e3bc49a7831b7320840d0ae7cd04d467c213e6de` ([CP-059](../../checkpoints/CP-059-selmer-lifting-nonmatching-logification.md)) and coordinated with C ([Issue #8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8)), D/`main` ([Issue #10](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/10)), and E ([Issue #11](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/11)). Tracked in [Issue #12](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/12).

**Working branch:** `research/F0-5c-F-unified-logarithmic-shtukas`

**Research folder:** `research/unified-logarithmic-shtukas/`

**Public-repository safeguard:** Per [WORKFLOW.md](../../WORKFLOW.md) and [references.md](../../references.md), the 41-file statement-only Lean archive is cited strictly by public declaration names, mathematical parameter types, and constant combinators to audit target dependencies; no unlicensed third-party archive text is mirrored into this repository.

---

## 1. Executive purpose for the orchestrator

This handoff submits to the coordinator on `main` two coupled deliverables:

1. **A forensic structural and complexity-theoretic audit of all 41 target files (`ULS1–ULS2`),** revealing an internal constant-combinator hierarchy (`tower 1..5` versus iterated `jump^[j] vojtaConst <= ack(12+j)`) that **reverses the assumed `SharpMordell` $\to$ `Vojta` / `Subspace` implication order** in Chapter 16 (`GP1`).
2. **A single abstract background (`ULS3`: Metrized Logarithmic Absolute Shtukas with a Three-Leg `star_inequality` Seesaw)** capable of explaining simultaneously all 41 Diophantine, Hodge/Shimura, and analytic $L$-function statements without reviving disproved higher-rank slope conjectures (Chapter 55) or single-prime global lifted-dual shortcuts (`CB51`, `CB60`, and our new obstruction `BP1` / `BP1b`).

We invite the orchestrator to evaluate whether Track `F0.5c-F` should be maintained as an independent concurrent track alongside C, A, D, and E, or prioritized around the promotion gate [ULS-P1](PROMOTION.md).

---

## 2. Reversed architectural dependency from the 41-file constant hierarchy (`ULS1–ULS2`)

Full details and proofs are in [01-complexity-hierarchy-and-subspace-transfer.md](01-complexity-hierarchy-and-subspace-transfer.md). Auditing the explicit constants across all 41 Lean files uncovers an exact two-regime stratification:

### 2.1 Regime I — Elementary-tower base engine (`tower 1` to `tower 5`, Grzegorczyk $\mathcal E^3$)

All foundational Diophantine approximation, single-point subspace, all-degree $abc$, and fixed-variety Vojta inequalities outside explicit exceptional loci carry **bounded elementary exponential towers** (no Ackermann iteration):

- **Level 0 (polynomial / polylogarithmic in degree):**
  - `EffectiveMordellSharp.AllDegrees` (L97–122): integral-point height scaling $\delta^{2^{420}}$ uniform across all number-field degrees $\delta = [K:\mathbb Q]$.
  - `EffectiveRoth`, `AbcInequalityRelative.SlopeTwoExplicit` (L54: `tower 1` in $1/\varepsilon$, polylogarithmic $(1+\log[F:\mathbb Q])^{2^{60}}$ uniform across *all* number fields $F$, with slope $2+\varepsilon$ on $r_F + d_F$).
- **Level 1–2 (`tower 1`–`tower 2`):**
  - `EffectiveSubspace.exists_hyperplane_of_singleBound` (L50–73): single-point hyperplane selection `singleBound n R d t` (`tower 1–2`), requiring **no multi-point Roth/Schmidt tuple escalation**.
  - `AbcInequalityRelative.SlopeOneExplicit` (L56) and `AbcInequalityFields.InequalityFixedDegree` (L76): `tower 2` in $1/\varepsilon$, trading slope $2+\varepsilon \to 1+\varepsilon$ on the radical $r_F$ against an amplified discriminant coefficient $B(t) = 2^{2^{13}(t+2)} d_F$.
  - `AbcInequalityRelative.AbcRelativeFixedDegree` (L35–36) and `AbcInequalityFields.SharpInequalityFixedDegree` (L68): **character-for-character identical** `tower 2` constant $2^{2^{((r+3)!^{160}(n+2)^2)}}$ (`ULS2b`), proving that fixed-degree sharp number-field $abc$ is the $k=\mathbb Q$ specialization of relative $abc$ for $F/k$ of relative degree $r = [F:k]$.
- **Level 3–5 (`tower 3`–`tower 5`):**
  - `AbcInequalityRationals.AbcInequality` (L40): `tower 3 (12*n + 90)`, matching `FueterPolyaConjecture` `ConstantTuple.constantSizeC k = 2^2^2^(k+4)` (L48).
  - `FueterPolyaConjecture` `BoundConstants.constantZero` (L48–81): `derivativeConstant comparisonConstantDiagonal auxiliaryConstant` (`tower 5`), feeding directly into `VojtaConjecture.fiveExponentials b = tower 5 (10^16*(b+1)^5)` (L252) and `VojtaConjecture.threeFold` (`tower 3`, L262) outside `Δ.exceptional`.

### 2.2 Regime II — Iterated Noetherian locus elimination (`jump^[j] vojtaConst <= ack(12+j)`)

`EffectiveFaltingsCosets.lean` exposes the exact combinator generating every Ackermann constant in the remaining 19 geometric/moduli files:
\[
\operatorname{jump}(G)(b) := G^{[G^{[99]}(b)]}(b) \quad (\text{L65}), \qquad \operatorname{vojtaConst} := \operatorname{vojtaBound}(\operatorname{constantZero}, \operatorname{blockSize}) \quad (\text{L384}),
\]
together with the explicit calibration inequality on L414:
\[
\forall j, b \in \mathbb N,\qquad \operatorname{jump}^{[j]}(V)(b) \le \operatorname{ack}(12 + j,\, b + 5).
\]
This single formula accounts quantitatively for the entire downstream stratification ladder:
- `ack 12`: `vojtaConst` (`EffectiveFaltingsCosets` L384–414);
- `ack 13` ($j=1$): `FourTermEquation` (L23–24);
- `ack 16` ($j=4$): `EffectiveFaltingsCosets` uniform cosets & genus-$0$ `SharpMordellConjecture` (`LineHeightWith`, `DivisorFormsAt 0`, L668, L677);
- `ack 17` ($j=5$): `EffectiveFaltings` (L117), `BombieriLangConjecture` (L218);
- `ack 18` ($j=6$): `UniformMordellCountSharp` (L47, L108);
- `ack 19` ($j=7$): `SharpMordellConjecture.SharpMordellExplicit` for $g \ge 1$ (L669–678, L749–768), `BombieriLangHeights` general varieties;
- `ack 20`–`ack 26` ($j=8..14$): `ZilberPinkConjecture` (L269), `ZilberPinkHeights` (L250), `UniformBombieriLang` (L88);
- `ack 28` ($j=16$): `EffectiveShafarevich` (L76, L100), `HeightConjecture` (L175–305);
- `ack 32` ($j=20$): `LangSilvermanConjecture` (L353).

**Strategic implication (`Asymptotic Non-Factorization`, Theorem `ULS1`):** Because $\operatorname{ack}(19, s+5)$ (`SharpMordellExplicit`) strictly dominates $\operatorname{tower}(5, \mathrm{poly}(s))$ (`VojtaConjecture`), $\operatorname{tower}(2, \mathrm{poly}(s))$ (`EffectiveSubspace`, `SlopeOneExplicit`), and $\operatorname{tower}(1, \mathrm{poly}(s))$ (`SlopeTwoExplicit`), **no fixed elementary reduction can deduce `VojtaConjecture`, `EffectiveSubspace`, or `AbcInequalityRationals` from `SharpMordellExplicit`**. In the target architecture, the foundational arithmetic positivity engine acts directly at `tower 1..5` on **single-point logarithmic jet frames** (`Frames`, `FormsLe`, `Site.IsSection`, `InLogLattice`, `wedgeNorm`), while `SharpMordell` is a 7-step Noetherian moduli-atlas (`WeilFamily`) stratification consequence.

---

## 3. Unified abstract framework: Metrized Logarithmic Absolute Shtukas (`ULS3`)

Examining the shared internal data structures across all 41 files — `Frames` (`EffectiveSubspace`), `FormsLe` and `WeilFamily` (`SharpMordellConjecture`, `BombieriLangConjecture`), `Site.IsSection` and `Site.volume` (`VojtaConjecture`, `BombieriLangHeights`), `InLogLattice` (`LangSilvermanConjecture`), `wedgeNorm` (`BogomolovMiyaokaYau`), `MixedShimura.Datum` with 3-step weight polynomial $w(w-1)(w-2)=0$ (`ZilberPinkConjecture`, `ZilberPinkHeights`), and the GRH `TwistedLattice` / `star_inequality` prototype (`lsernau/grh-lean` audited in `research/grh-comparison/01-source-mechanism.md`) — points to a single unifying categorical object.

### 3.1 Definition (Metrized Logarithmic Absolute Shtuka $\underline{\mathcal H}$ of weight $\le 2$)

Over a number field $F$ (with log ring of integers $(\operatorname{Spec}\mathcal O_F, S)$) and a smooth projective log pair $(\mathcal X, \mathcal D)$ over $(\operatorname{Spec}\mathcal O_F, S)$, a **Metrized Logarithmic Absolute Shtuka** $\underline{\mathcal H} = (M_F, W_\bullet, \mathrm{Fil}^\bullet M_{\mathrm{dR}}, \{\mathcal L_v, \Phi_v\}_{v \nmid \infty}, \{\|\cdot\|_{\sigma}\}_{\sigma \mid \infty})$ consists of:

1. **Global rational filtered spine:** A finite-dimensional $F$-vector space (or horizontal log crystal / symmetric jet packet) $M_F$ equipped with a **three-step weight filtration** $0 = W_{-1} \subset W_0 \subset W_1 \subset W_2 = M_F$ (matching `MixedShimura.Datum` $w(w-1)(w-2)=0$: pure Tate/cyclotomic bottom $W_0$, abelian/elliptic middle $\operatorname{Gr}^W_1$, trivial/marked Kummer top $\operatorname{Gr}^W_2$) and a Descending Hodge/jet filtration $\mathrm{Fil}^\bullet M_{\mathrm{dR}}$.
2. **Local integral logarithmic lattices and one-layer modifications ($v \nmid \infty$):** Integral $\mathcal O_{F_v}$-lattices $\mathcal L_v \subset M_F \otimes_F F_v$ identified outside a finite bad/active set via an integral lattice spine, equipped with **minuscule one-layer logarithmic Frobenius / divided-jet modifications**
   \[
   \Phi_v : \sigma_v^* \mathcal L_v \dashrightarrow \mathcal L_v(\log \mathcal D_v)
   \]
   whose local relative position at active places charges **at most one reduced boundary layer** $\varpi_v^1$ (`InLogLattice` in `LangSilvermanConjecture` L53, L72; `FormsLe` in `SharpMordellConjecture` L99; matching `CB5`/`CB41`'s reduced-radical modification $R_*$) rather than the full geometric collision multiplicity $m_{v,i} = v(\tilde n_i)$.
3. **Archimedean $\mathrm{SL}_n$-balanced Hodge / pluriform metrics ($\sigma \mid \infty$):** Positive-definite Hermitian norms $\|\cdot\|_\sigma$ on $M_F \otimes_{F,\sigma} \mathbb C$ evaluated in $\mathrm{SL}$-normalized exterior frames (`wedgeNorm` in `BogomolovMiyaokaYau` L166–205; `Site.volume` in `VojtaConjecture`; `archSqNorm` in `TwistedLattice`).

### 3.2 The Three-Leg `star_inequality` Seesaw (replacing false static bundle positivity)

Chapter 55 (`MASTER_PLAN.md` item 3) disproved blanket higher-rank quotient-slope positivity, and our Theorem `BP1` / `BP1b` ([02-fake-relation-obstruction-and-ks-coupling.md](02-fake-relation-obstruction-and-ks-coupling.md)) proves that **no single-channel active-place comparison or single-coefficient-prime $\ell$ relaxed Selmer dual (`CB52`, `CB63–64`)** can lower-bound a static rank-one marked quotient covolume.

Instead, positivity in all 41 files is governed by a **Three-Leg Seesaw Correspondence** on $\underline{\mathcal H}$:
\[
\mathcal S_{\mathrm{short}}(M, x) \xrightarrow{\;\iota_{\mathrm{jet}}\;} \mathcal V_{\mathrm{target}}(M, x) \xleftarrow{\;\{\Theta_\xi\}_{\xi \in \Xi}\;} \text{Prime-Selectable Multi-Twist Frames},
\]
mirroring `star_inequality` in `grh-lean` (`research/grh-comparison/01-source-mechanism.md`):

- **Leg A (Divided-jet / alternating-Frobenius shortness):** Short integral columns $s_1, \dots, s_w \in \mathcal S_{\mathrm{short}}$ constructed via divided logarithmic derivatives (`derivativeConstant`, `Site.IsSection`) or prime-orbit alternating Frobenius cycles (`CB17` in Diophantine $abc$, `h_short` in `ERH`/`ArtinHolomorphy`), producing small Archimedean norm relative to the jet order $M$.
- **Leg B (Second-moment abundance & truncated elementary-divisor carrying index $\delta$):** A positive-proportion band of linearly independent directions (`CB45`/`CB46`/`CB58` in $abc$, Paley–Zygmund / Chebotarev twist abundance in `ERH`) whose saturated image in $\mathcal V_{\mathrm{target}}$ carries an explicit truncated elementary-divisor index $\delta = \prod_{i \le w} d_i$ bounded via `CB66 + A158` and our higher Kummer–Bernoulli / Soulé analysis `BP5`.
- **Leg C (Prime-selectable multi-twist / multi-channel lower covolume):** Rather than mapping $\mathcal V_{\mathrm{target}}$ to a single fixed detector (`CB23` obstruction) or a single-prime $\ell$-adic dual (`BP1b` obstruction), each prime $v \in T$ selects its **optimal local channel frame** $\xi_v \in \Xi$ (`Frames.fF v` in `EffectiveSubspace` L19–37; `FormsLe` frame $\theta_v$ in `SharpMordellConjecture`; `TwistedLattice` $\Theta_{\xi_p}$ in `grh-lean`), coupled globally by $\mathbb Q$-rational exterior Gram determinants (`ULS2a`, `BP2–BP3`). At each $v$, the selected frame $\xi_v$ makes the local collision coordinate a $v$-adic unit while charging only the one-layer reduced logarithmic modification; across $v \le \infty$, the global product formula forces the multi-frame exterior determinant to pay the full arithmetic height without circularly recomputing $\log R_* - h$.

### 3.3 Five specialization functors covering all 41 announced files

1. **Single-point linear / jet frames on $(\mathbb P^{n-1}, H_1 + \dots + H_R)$ and log pairs $(X, D)$ (`tower 1..5`):**
   Recovers `EffectiveRoth`, `EffectiveSubspace` (and directly `abc` via `ULS2a`), `AbcInequalityRelative` (`SlopeTwoExplicit` $\to$ `SlopeOneExplicit` $\to$ `RelativeAt` via `ULS2b`), `AbcInequalityFields`, `AbcInequalityRationals`, `FueterPolyaConjecture`, and `VojtaConjecture`.
2. **Moduli-atlas (`WeilFamily`) Noetherian stratification via `jump^[j]` (`ack 12..32`):**
   Iterating `ULS3` across exceptional-locus components recovers `FourTermEquation`, `EffectiveFaltingsCosets`, `EffectiveFaltings`, `SharpMordellConjecture`, `EffectiveMordellSharp`, `UniformMordellCount*`, `BombieriLang*`, `UniformBombieriLang`, `BogomolovMiyaokaYau`, `EffectiveShafarevich`, `TorsionConjecture`, `HeightConjecture`, and `LangSilvermanConjecture` (and downstream Hilbert-tenth consequences `Hilbert10*`, `Diophantine*`, `ExistentialDefinability*`).
3. **3-step mixed Hodge / Shimura realization ($W_{0,1,2}$, $w(w-1)(w-2)=0$):**
   Recovers `ZilberPinkConjecture` and `ZilberPinkHeights` (special/unlikely intersections via bounded-height `InLogLattice` and `MixedShimura.Datum` variations).
4. **Pure weight-$0$ Artin / cyclotomic shtukas over $(\operatorname{Spec}\mathcal O_K, S_{\mathrm{ram}})$:**
   Specializes Leg A/B/C directly to the twisted cyclotomic/Habiro lattice covolume seesaw for `ERH`, `ArtinHolomorphy` (coupled with Chapter 61 and our `BP6`), `PrimeNumberTheorem*`, `DirichletPrimes*`, `Chebotarev*`, `Goldbach*`, `TwinPrime*`, `SiegelZeros*`, `ClassNumber*`, and `BSD*` analytic-rank bounds.
5. **Relative base-change / Weil-restriction functor $\operatorname{Res}_{F/k} \underline{\mathcal H}$ (`ULS2b`):**
   Converts the relative different $\mathfrak d_{F/k}$ into geometric boundary support over $k$, unifying all-degree bounds (`SlopeTwoExplicit`, `EffectiveMordellSharp.AllDegrees`) with fixed-degree sharp bounds (`RelativeAt`, `SharpInequalityFixedDegree`).

---

## 4. Interface with C, A, D/`main`, and E (at `CP-059`)

- **Impact on D/`main` (`CP-059` Next step #4 — `CB63–64` Selmer route):** Theorem `BP1` and Corollary `BP1b` ([02-fake-relation-obstruction-and-ks-coupling.md](02-fake-relation-obstruction-and-ks-coupling.md)) prove that on a fixed elliptic curve $E_{a_0/c_0}$ (such as $(a_0,b_0,c_0)=(91,209,300)$ where every channel has $\ge 2$ active primes $>6$), an infinite family of primitive fake relations $(\tilde a_m, \tilde b_m, \tilde c_m)$ keeps *all* active-place two-sided Tate/mixed norms (`CB38–39`, `CB49`), one-sided all-place forward norms, `CB52`/`CB57` off-$\ell$ compensators, and `CB64` integral lifting defects $K_2/\partial K_1$ uniformly $O_k(1)$ while $\log\operatorname{covol}(\tilde M_{k,m}) \to -\infty$. Hence **resolving `CB63.6` and `CB64.4` at a single coefficient prime $\ell$ cannot by itself produce an independent global lower bound**: the missing comparison *must* couple either inactive good primes across all channels simultaneously (`BP2`), horizontal Kodaira–Spencer derivatives (`BP3`), or prime-selectable multi-channel frames (`ULS-P1`).
- **Impact on C (`C-015` — integral log-prismatic / vertical Dwork realization):** Theorem `BP4` ([03-integral-dwork-deep-irregularity-and-fejer.md](03-integral-dwork-deep-irregularity-and-fejer.md)) makes `GT28`'s qualitative `p^{Cn}` vertical log-PD Dwork contraction completely explicit and uniform across **all primes $p \ge 2$ (including wild $p=2$)**, proving $\delta_{\mathrm{dR}}(p, k+1) \le (k+1)(\log_p(k+1)+2)$, zero extra denominator for horizontal $\Phi$-fixed lifts, and total small-prime log denominator $\sum_{p \le k+1} \delta_{\mathrm{dR}}(p, k+1)\log p = O(k^2) = o(h)$.
- **Impact on A & D (`A-015` / `CB66` — deep high-order irregularity tail $\mathcal T_k(B,A,R)$):** Theorem `BP5` provides the exact modulo-$p^{R+1}$ higher Kummer–Bernoulli congruence characterizing $j^0_{p,k} > R$ for all $p \ge R+2$ (verified against direct Coleman alternating sums on $(37,4), (59,14), (67,8)$) and proves via Poitou–Tate + Mazur–Wiles + Soulé (1999) that for ultra-large primes $\log p > (2L)^{20(2L)^4}$, $H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) = 0$ and any residual contribution $j^0_{p,k} > R$ forces an unramified order-$p^{R+1}$ global fine-Selmer class.
- **Impact on `F0.8` (Chapter 61 — Artin holomorphy and critical-line poles):** Theorem `BP6` proves the unconditional Heilbronn–Parseval bound $\sum_{\chi \in \operatorname{Irr}(G)} n_\chi^2 \le (\operatorname{ord}_{s_0}\zeta_L)^2$ (with sharp cyclic vs monomial thresholds on $S_4$, $\operatorname{SL}_2(\mathbb F_3)$, and $A_5$) and eliminates the exponential $e^{L/2}$ off-line barrier via a narrow-band Fejér tent reduction on the critical line.

---

## 5. Ordered work packages for Track `F0.5c-F`

1. **`F-001a` (Completed in `CP-F01`):** Establish `ULS1–ULS3` (41-file complexity hierarchy, `EffectiveSubspace` single-point $abc$ frame identity `ULS2a`, `AbcInequalityRelative` decomposition `ULS2b`) and publish the orchestrator handoff + promotion gate `ULS-P1`.
2. **`F-001b` (Completed in `CP-F01`):** Prove the fixed-curve fake-relation and single-prime Selmer no-go theorem (`BP1`, `BP1b`), the inactive-prime / all-channel / Kodaira–Spencer coupling criterion (`BP2`), and the universal modular de Rham log-Wronskian frame formulas (`BP3`), together with `BP4`, `BP5`, `BP6` and the 33,342-assertion exact suite [check_uls_bottlenecks.py](check_uls_bottlenecks.py).
3. **`F-001c` (Next constructive target toward `ULS-P1`):** Construct a prime-selectable multi-channel exterior lattice (`Frames` / `TwistedLattice` over $S_{\mathrm{act}} \cup S_{\mathrm{aux}}$) coupling `CB46`'s rank-2 space $B = \eta \wedge U_k$ to horizontal Gauss–Manin / Kodaira–Spencer jet frames (`BP3`) so that $\Delta_{\mathrm{val}}(\tilde a, \tilde b, \tilde c; E_x)$ is charged symmetrically across all finite places, and test against `ULS-P1` at weight $k_0 = 4$.
4. **`F-001d` (Degree-1 to Slope-1 bridge):** Investigate whether an independent rank-2 `SlopeTwoExplicit`-type (`tower 1`, slope $2+\varepsilon$) bound on `CB46`'s full rank-2 space $B_k$ can be proved first without quotienting by $K$, and then amplified to slope $1+\varepsilon$ via the two-step symmetric-power / Siegel-lemma bridge identified in `ULS2b`.
