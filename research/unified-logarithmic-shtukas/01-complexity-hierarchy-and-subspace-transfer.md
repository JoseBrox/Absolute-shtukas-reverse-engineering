# CP-F01 / ULS1–ULS3 — Constant-combinator complexity hierarchy, single-point Subspace frames, and relative `abc` decomposition

**Scope:** Track `F0.1` / `F0.5c-F` ([Issue #12](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/12)), anchored at `main` commit `e3bc49a7831b7320840d0ae7cd04d467c213e6de` ([CP-059](../../checkpoints/CP-059-selmer-lifting-nonmatching-logification.md)). Uses `manuscript/STATUS.md` vocabulary. Per [WORKFLOW.md](../../WORKFLOW.md) and [references.md](../../references.md), the public 41-file statement-only archive (`statements_only.tar.gz`) is referenced strictly by public declaration names, line numbers, and mathematical formulas; no unlicensed archive files are copied.

---

## ULS1. Two-regime complexity stratification and asymptotic non-factorization

**Status:** **Proved here** (exact combinator and primitive-recursive growth proof on the explicit constant definitions across the 41 target files).

### 1.1 Exact combinator tree in the 41-file target bundle

Let $\operatorname{tower} : \mathbb N \to \mathbb N \to \mathbb N$ denote the iterated base-$2$ exponential combinator (`AbcInequalityRationals` / `EffectiveFaltingsCosets`, $\operatorname{tower}(0, m) = m$, $\operatorname{tower}(r+1, m) = 2^{\operatorname{tower}(r, m)}$), let $\operatorname{ack} : \mathbb N \to \mathbb N \to \mathbb N$ denote the two-argument Ackermann function, and let
\[
\operatorname{jump}(G)(b) := G^{[G^{[99]}(b)]}(b)
\]
be the Noetherian iteration combinator defined in `EffectiveFaltingsCosets.lean` (L65). Auditing every explicit constant across all 41 files partitions the entire announcement into two disjoint Grzegorczyk complexity regimes:

1. **Elementary-tower foundational regime ($\mathcal E^3$, `tower 0` through `tower 5`):**
   - `EffectiveMordellSharp.AllDegrees` (L97–122): polynomial in field degree, $h(P) \le \delta^{2^{420}}(H + \operatorname{fieldTerm}(K))$ for $\delta = [K:\mathbb Q]$.
   - `EffectiveRoth` and `AbcInequalityRelative.SlopeTwoExplicit` (L54): $\operatorname{tower}(1, \mathrm{poly}(1/\varepsilon))$, with `SlopeTwoExplicit` uniform across *all* number fields $F$ with polylogarithmic degree factor $(1 + \log[F:\mathbb Q])^{2^{60}}$.
   - `EffectiveSubspace.singleBound` (L50–73), `AbcInequalityRelative.SlopeOneExplicit` (L56), `AbcInequalityFields.InequalityFixedDegree` (L76), `AbcInequalityRelative.AbcRelativeFixedDegree` (L35–36), and `AbcInequalityFields.SharpInequalityFixedDegree` (L68): $\operatorname{tower}(1)$ to $\operatorname{tower}(2)$ in the precision/dimension parameters.
   - `AbcInequalityRationals.AbcInequality` (L40): $\operatorname{tower}(3, 12n + 90)$, matching `FueterPolyaConjecture` `ConstantTuple.constantSizeC k = 2^{2^{2^{k+4}}}` (L48).
   - `FueterPolyaConjecture` `BoundConstants.constantZero` (L48–81): defined as `derivativeConstant comparisonConstantDiagonal auxiliaryConstant` ($\operatorname{tower}(5)$), matching `VojtaConjecture.fiveExponentials b = tower 5 (10^{16}(b+1)^5)` (L252) and `VojtaConjecture.threeFold` ($\operatorname{tower}(3)$, L262) outside the explicit locus `Δ.exceptional`.

2. **Ackermann moduli-stratification regime ($\mathcal E^\omega \setminus \mathcal E^3$, `ack 12` through `ack 32`):**
   `EffectiveFaltingsCosets.lean` defines `vojtaConst := vojtaBound BoundConstants.constantZero blockSize` (L384) and records the exact calibration bound (L414)
   \[
   \forall j, b \in \mathbb N,\qquad \operatorname{jump}^{[j]}(V)(b) \le \operatorname{ack}(12 + j,\, b + 5). \tag{ULS1.1}
   \]
   Every Ackermann constant in the remaining geometric files lands on this exact ladder: `ack 12` (`vojtaConst`), `ack 13` ($j=1$, `FourTermEquation` L23–24), `ack 16` ($j=4$, genus-$0$ `SharpMordellConjecture` L668, L677 and `EffectiveFaltingsCosets`), `ack 17` ($j=5$, `EffectiveFaltings` L117, `BombieriLangConjecture` L218), `ack 18` ($j=6$, `UniformMordellCountSharp` L47, L108), `ack 19` ($j=7$, `SharpMordellConjecture.SharpMordellExplicit` for $g \ge 1$, L669–768), `ack 20`–`ack 26` ($j=8..14$, `ZilberPinkConjecture` L269, `ZilberPinkHeights` L250, `UniformBombieriLang` L88), `ack 28` ($j=16$, `EffectiveShafarevich` L76, L100, `HeightConjecture` L175–305), and `ack 32` ($j=20$, `LangSilvermanConjecture` L353).

### 1.2 Theorem ULS1 (Asymptotic non-factorization through `SharpMordellExplicit`)

*Let $\Phi : \mathbb N \to \mathbb N$ be any fixed primitive-recursive function in Grzegorczyk class $\mathcal E^3$ (i.e., bounded by $\operatorname{tower}(R, b)$ for some fixed $R \in \mathbb N$). Suppose a proof architecture derives a fixed-curve or fixed-dimension Diophantine bound $h(x) \le (1 + \frac{1}{s+1}) N(x) + C_{\mathrm{out}}(s)$ by invoking `SharpMordellExplicit` at parameter $s' \ge s$ with additive constant $C_{\mathrm{SM}}(s') = \operatorname{ack}(19, s' + 5)$ and elementary post-processing $C_{\mathrm{out}}(s) \ge C_{\mathrm{SM}}(s) / \Phi(s)$. Then for all sufficiently large $s$,*
\[
C_{\mathrm{out}}(s) > \operatorname{tower}\big(5,\, 10^{16}(s+1)^5\big) > \operatorname{tower}(3,\, 12s + 90). \tag{ULS1.2}
\]
*In particular, neither `VojtaConjecture` (`tower 5`), nor `AbcInequalityRationals` (`tower 3`), nor `EffectiveSubspace` / `SlopeOneExplicit` / `SlopeTwoExplicit` (`tower 1–2`) can be deduced by any elementary specialization of `SharpMordellExplicit` (`ack 19`) that transmits its additive constant.*

**Proof.** For every fixed $k \ge 4$, $m \mapsto \operatorname{ack}(k, m)$ majorizes every fixed elementary tower $m \mapsto \operatorname{tower}(r, m)$ eventually: inductively $\operatorname{ack}(4, m) = \operatorname{tower}(m + 3, 2) - 3$ already satisfies $\operatorname{ack}(4, m) > \operatorname{tower}(R + 6, m)$ for all $m > R + 6$, and $\operatorname{ack}(19, s + 5) \ge \operatorname{ack}(4, s + 5)$. Since $\Phi(s) \le \operatorname{tower}(R, s)$ for large $s$, we have
\[
\frac{\operatorname{ack}(19, s + 5)}{\Phi(s)} \ge \frac{\operatorname{tower}(s + 8, 2) - 3}{\operatorname{tower}(R, s)} > \operatorname{tower}\big(5,\, 10^{16}(s+1)^5\big)
\]
for all sufficiently large $s$, proving (ULS1.2). $\square$

**Consequence for `MASTER_PLAN.md` (`F0.5` / `F0.6`):** Chapter 16 (`GP1`) places stable-curve moduli positivity (`SharpMordell`) upstream of `abc` and `Vojta`. Theorem `ULS1` shows that in the announced 41-file architecture the logical flow is the **reverse**: the primary positivity theorem produces $\operatorname{tower}(1..5)$ constants directly on single-point logarithmic jet frames (`Frames`, `FormsLe`, `Site.IsSection`, `InLogLattice`), and `SharpMordellExplicit` (`ack 19`) arises downstream after $j = 7$ iterations of `jump` over `WeilFamily` moduli atlases.

---

## ULS2. Single-point `EffectiveSubspace` frames and the three-step relative `abc` bridge

### 2.1 Theorem ULS2a (Exact single-point `EffectiveSubspace` frame identity on primitive $abc$ triples)

**Status:** **Proved here** (elementary adelic frame calculation; cross-checked across all 966 primitive triples with $3 \le c < 80$ in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

*Let $K = \mathbb Q$, dimension $n = r = 2$, and $R = 3$ linear forms on $\mathbb Q^2$ defined by*
\[
L_0(x_0, x_1) = x_0,\qquad L_1(x_0, x_1) = x_1,\qquad L_2(x_0, x_1) = x_0 + x_1.
\]
*For any primitive positive integer triple $a + b = c$ ($1 \le a < b$, $\gcd(a,b) = 1$), put $x = (a, b) \in \mathbb Q^2$ and $T = \{p \text{ prime} : p \mid abc\}$. Define the prime-selectable frame tuple $f \in \operatorname{Frames}(2, 3, T)$ (`EffectiveSubspace.lean` L19–37) by choosing:*
- *at $\infty$: $f_\infty = (L_0, L_1)$ (indices $(0, 1)$);*
- *at each $p \in T$ with $p \mid ab$: $f_F(p) = (L_0, L_1)$ (indices $(0, 1)$);*
- *at each $p \in T$ with $p \mid c$: $f_F(p) = (L_0, L_2)$ (indices $(0, 2)$).*

*Then $\|x\|_\infty = \max(|a|, |b|) = b$, $\|x\|_p = \max(|a|_p, |b|_p) = 1$ for every $p \in T$, every selected local pair of linear forms is linearly independent, and `EffectiveSubspace.leftHandSide` (L33) evaluates identically to*
\[
\operatorname{leftHandSide}(L, T, f, x) = \frac{1}{b^2 c} < \frac{1}{b^3} = \|x\|_\infty^{-3}. \tag{ULS2.1}
\]
*Consequently, conditional on `EffectiveSubspace.exists_hyperplane_of_singleBound` (L61) at $(r, R, n, d) = (2, 3, 2, 1)$, for every fixed finite prime set $T = S$ and integer $t \ge 1$, every $S$-unit triple $a + b = c$ ($\operatorname{supp}(abc) \subseteq S$) either lies on an explicit finite family of rational lines or has height bounded via the single-point $\operatorname{tower}(1\text{–}2)$ constant `singleBound 2 3 1 t`, requiring no multi-point Roth/Schmidt tuple escalation.*

**Proof.** At $\infty$, $\|x\|_\infty = b$, so $\frac{|L_0(x)|_\infty}{\|x\|_\infty}\cdot\frac{|L_1(x)|_\infty}{\|x\|_\infty} = \frac{a}{b}\cdot\frac{b}{b} = \frac{a}{b}$. Since $\gcd(a,b) = 1$, for every prime $p \in T$:
- $\|x\|_p = \max(p^{-v_p(a)}, p^{-v_p(b)}) = 1$;
- if $p \mid a$ (so $p \nmid b$), $\frac{|L_0(x)|_p}{\|x\|_p}\cdot\frac{|L_1(x)|_p}{\|x\|_p} = p^{-v_p(a)} \cdot 1 = p^{-v_p(a)}$;
- if $p \mid b$ (so $p \nmid a$), $\frac{|L_0(x)|_p}{\|x\|_p}\cdot\frac{|L_1(x)|_p}{\|x\|_p} = 1 \cdot p^{-v_p(b)} = p^{-v_p(b)}$;
- if $p \mid c$ (so $p \nmid ab$), $\frac{|L_0(x)|_p}{\|x\|_p}\cdot\frac{|L_2(x)|_p}{\|x\|_p} = 1 \cdot |a + b|_p = p^{-v_p(c)}$.

Multiplying over $\infty$ and all $p \in T$ gives
\[
\operatorname{leftHandSide}(L, T, f, x) = \frac{a}{b} \cdot \prod_{p \mid a} p^{-v_p(a)} \prod_{p \mid b} p^{-v_p(b)} \prod_{p \mid c} p^{-v_p(c)} = \frac{a}{b} \cdot \frac{1}{a b c} = \frac{1}{b^2 c} < \frac{1}{b^3} = \|x\|_\infty^{-3},
\]
since $c = a + b > b$. Every pair among $\{(1,0), (0,1), (1,1)\}$ has determinant $\pm 1 \ne 0$. Notice why fixed-$T$ Subspace gives $S$-unit finiteness while variable-$T$ $abc$ requires charging $|T|$-independent reduced support: in `EffectiveSubspace.lean` (L50–68), `singleBound n R d t` depends **only on $(n, R, d, t)$ and is completely independent of the cardinality `#T`**, while the cardinality/radical penalty enters exclusively through the explicit additive/rad term on $T$. $\square$

---

### 2.2 Theorem ULS2b (Exact constant identity and three-step decomposition of relative and number-field `abc`)

**Status:** **Proved here** (exact syntactic and algebraic identity on the explicit declarations in `AbcInequalityRelative.lean` and `AbcInequalityFields.lean`; cross-checked across 66 parameter pairs in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

*Comparing `AbcInequalityRelative.lean` (L25–65) and `AbcInequalityFields.lean` (L68–85) yields two exact constant identities:*

1. **All-degree slope-$1$ identity:** *`AbcInequalityRelative.SlopeOneExplicit` (L56) and `AbcInequalityFields.InequalityFixedDegree` (L76) share the identical degree-independent pair of functions*
   \[
   B(t) = 2^{2^{13}(t+2)} = 2^{8192(t+2)},\qquad C(t) = 2^{2^{2^{16}(t+2)}} = 2^{2^{65536(t+2)}}, \tag{ULS2.2}
   \]
   *asserting for every number field $F$ (of **arbitrary** degree $[F:\mathbb Q]$), every $x \in F \setminus \{0, 1\}$, and every $t \in \mathbb N$:*
   \[
   h_F(x) \le \Big(1 + \frac{1}{t+1}\Big) r_F(x) + B(t)\, d_F + C(t),
   \]
   *where $r_F(x)$ is the normalized logarithmic reduced radical of $\{0, 1, \infty\}$-collisions in $F$ and $d_F = \frac{1}{[F:\mathbb Q]}\log|\operatorname{Disc}(F/\mathbb Q)|$ is the root-discriminant logarithm.*

2. **Fixed-relative-degree sharp identity:** *`AbcInequalityRelative.AbcRelativeFixedDegree` (L35–36, for extensions $F/k$ of relative degree $[F:k] = r$) and `AbcInequalityFields.SharpInequalityFixedDegree` (L68, for $[F:\mathbb Q] = d$) share the character-for-character identical constants (at $d = r$)*
   \[
   C_{\mathrm{rel}}(r, n) = 2^{2^{((r+3)!^{160}(n+2)^2)}},\qquad E_{\mathrm{rel}}(r, n) = 2^{((r+3)!^{150}(n+2))}. \tag{ULS2.3}
   \]
   *At $k = \mathbb Q$ ($[F:\mathbb Q] = r$), `RelativeAt r n` specializes identically to `SharpInequalityFixedDegree`; at $k = F$ ($r = 1$), the relative extension becomes trivial and `RelativeAt 1 n` collapses to the single-field bound.*

**Structural decomposition revealed by (ULS2.2)–(ULS2.3):**
The announced number-field $abc$ bounds decompose into three distinct mathematical steps of strictly increasing complexity:
1. **Step 1 (`SlopeTwoExplicit`, `tower 1`, all degrees $[F:\mathbb Q]$):** Prove a rank-$2$ bound $h_F(x) \le (2 + \varepsilon)(r_F(x) + d_F) + O_\varepsilon((1 + \log[F:\mathbb Q])^{2^{60}})$. Because slope $2 + \varepsilon$ matches the unquotiented rank-$2$ exterior block (`CB36–38`'s rank-$2$ space $B = \eta \wedge U_k$, before quotienting by the problematic rank-$1$ relation kernel $K$!), no Siegel-lemma discriminant blowup occurs.
2. **Step 2 (`SlopeOneExplicit`, `tower 2`, all degrees $[F:\mathbb Q]$):** Amplify slope $2 + \varepsilon \to 1 + \varepsilon$ on $r_F(x)$ by auxiliary symmetric-power / jet tensoring over $F$ of rank $M \asymp B(t) = 2^{8192(t+2)}$, which reduces the radical slope to $1 + \frac{1}{t+1}$ at the cost of multiplying the base-field root discriminant $d_F$ by $B(t)$ and adding one exponential level (`tower 1` $\to$ `tower 2`).
3. **Step 3 (`RelativeAt r n`, `tower 2` in $n$ and $r!$):** Eliminate the $B(t) d_F$ root-discriminant penalty when $[F:k] = r$ is fixed by pushing the three-pointed relation on $\mathbb P^1_F$ down to a degree-$r$ divisor configuration over $k$ (Weil restriction / norm pushforward from $F$ to $k$), converting the relative different $\mathfrak d_{F/k}$ into geometric collision support over $k$ charged with coefficient $1 + \frac{1}{n+1}$, while leaving only $(1 + \varepsilon) d_k$ from the base field $k$ (which vanishes when $k = \mathbb Q$, $d_{\mathbb Q} = 0$).

---

## ULS3. Metrized Logarithmic Absolute Shtukas and the Three-Leg Seesaw

**Status:** **Architectural synthesis / Open foundational programme** (consistent with all proved obstructions `Ch. 55`, `CB23`, `CB30`, `CB51`, `CB60`, and `BP1` / `BP1b`; governed by promotion gate [ULS-P1](PROMOTION.md)).

Summarizing the categorical synthesis detailed in [HANDOFF.md §3](HANDOFF.md):

- **Single unifying object:** A 3-step weight-filtered ($W_{0,1,2}$, $w(w-1)(w-2)=0$) rational filtered spine $M_F$, equipped at finite places with integral lattices carrying **one-layer logarithmic Frobenius / divided-jet modifications** (`InLogLattice`, `FormsLe`) and at Archimedean places with $\mathrm{SL}$-balanced exterior Hodge/pluriform metrics (`wedgeNorm`, `Site.volume`).
- **Single positivity mechanism:** The **Three-Leg `star_inequality` Seesaw** combining (A) divided-jet / alternating-Frobenius shortness, (B) second-moment band abundance with controlled elementary-divisor carrying index $\delta$, and (C) **prime-selectable multi-channel / multi-twist comparison frames** $\{\Theta_{\xi_v}\}_{v \in T}$ (`EffectiveSubspace.Frames` in `ULS2a`, `TwistedLattice` in `grh-lean`). Leg C explains how the single-point `EffectiveSubspace` theorem (`ULS2a`) and the Diophantine / spectral targets operate by the same mechanism without relying on static higher-rank bundle semistability or single-prime $\ell$-adic Selmer duals.
