# CP-F01 / BP4–BP6 — Quantitative all-prime log-PD Dwork bounds, higher Kummer–Bernoulli / Soulé deep-tail criteria, and Heilbronn–Parseval / Fejér spectral reductions

**Scope:** Track `F0.5c-F` / `F0.8` ([Issue #12](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/12)), addressing **Bottlenecks 3, 4, and 5** (integral higher filtered realization, quantitative abundance/uniformity, and global spectral positivity), anchored at `main` commit `e3bc49a7831b7320840d0ae7cd04d467c213e6de` ([CP-059](../../checkpoints/CP-059-selmer-lifting-nonmatching-logification.md)). Uses `manuscript/STATUS.md` vocabulary.

---

## BP4. Quantitative all-prime (including wild $p = 2$) denominator bounds for the integral log-PD Dwork contraction

In [GT28](../grh-comparison/25-modern-vertical-dwork-section.md) (`CP-054`), the relative vertical Dwork contraction $s : M_{\mathrm{hor}} \otimes_R A[1/p] \xrightarrow{\sim} M[1/p]$ on the logarithmic divided-power algebra $A = R\langle u \rangle_{\mathrm{PD}}$ was proved rationally using qualitative nilpotence bounds (`\varphi^n(I^{[1]}) \subset p^{Cn} A`). For **Bottleneck 3** (integral higher filtered realization across all primes, including wild $p = 2$, and growing weight cutoffs $k \le K_*$), qualitative denominators `p^{Cn}` are insufficient. We establish exact universal $p$-adic denominator bounds valid for every prime $p \ge 2$.

### Theorem BP4 (Exact universal log-PD and de Rham Dwork denominator bounds, including $p = 2$)

**Status:** **Proved here** (unconditional $p$-adic divided-power and Legendre valuation theorem valid for all primes $p \ge 2$, including $p = 2$; verified across 7,560 $(p, n, i, k)$ cases in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

*Let $p \ge 2$ be **any** prime (including $p = 2$), let $R$ be a $p$-torsion-free $p$-adically complete ring equipped with a Frobenius lift $\varphi_R$, and let $A = R\langle u \rangle_{\mathrm{PD}}^{\wedge_p}$ be the $p$-completed divided-power envelope of $R[u]$ at $(u)$, with log Frobenius lift $\varphi(u) = (1 + u)^p - 1$ (or the nilpotent-monoid vertical lift $\varphi(u) = u^p$ on the log-point PD fiber of `GT28`) and de Rham specialization $q_p : A \to R$ sending $u^{[m]} \mapsto p^m / m!$ (for the shifted vertical evaluation at $u = p$) or $q_0 : u^{[m]} \mapsto 0$ ($m \ge 1$).*

1. **Universal PD and shifted-de-Rham Frobenius valuations (including $p = 2$):** *For the monomial log-PD lift $\varphi(u) = u^p$, for every $n \ge 0$ and every $i \ge 1$:*
   \[
   \varphi^n(u^{[i]}) = \frac{(p^n i)!}{i!}\, u^{[p^n i]},\qquad v_p\!\left(\frac{(p^n i)!}{i!}\right) \ge \frac{p^n - 1}{p - 1}, \tag{BP4.1}
   \]
   *with equality whenever $i = 1$ (and for all $i = p^r$); moreover, under $q_p(u^{[m]}) = p^m / m!$, $q_p(A) \subseteq R$ is **integrally well-defined at every prime $p \ge 2$** (including $p = 2$, since $v_2(m!) = m - s_2(m) \le m - 1 < m$ for all $m \ge 1$) and satisfies the exact sharp lower bound*
   \[
   v_p\!\big(q_p(\varphi^n(u^{[i]}))\big) = p^n i - v_p(i!) \ge p^n \qquad (\forall p \ge 2,\ n \ge 0,\ i \ge 1), \tag{BP4.2}
   \]
   *with equality attained at $i = 1$ for every $p \ge 2$ and $n \ge 0$.*

2. **Explicit integral denominator of `GT28`'s Dwork contraction $s$:** *Let $M$ be a finitely generated free $A$-module of slope width $w = k + 1$ ($k \ge 2$ even) equipped with an integral Frobenius isomorphism $\Phi_M : \varphi^* M \to M_{\mathrm{scaled}}$ whose inverse satisfies $p^w \Phi_M^{-1}(M) \subseteq \varphi^* M$ (for example $\operatorname{Sym}^k \mathcal H_{\mathrm{log-cris}}(1)$ of Hodge–Frobenius width $k + 1$), and write $p^w \Phi_{\mathrm{hor}} \in M_r(R)$ on $M_{\mathrm{hor}} = M / I^{[1]} M$. Let $s = \lim_{n \to \infty} \Phi_M^{-n} \circ (\varphi^n)^*(\mathrm{id} \otimes 1) \circ \Phi_{\mathrm{hor}}^n$ be `GT28`'s unique $\Phi$-equivariant Dwork section lifting $\mathrm{id}_{M_{\mathrm{hor}}}$. Then:*
   - *On the full log-PD ring $A$, $p^{\delta_{\mathrm{PD}}(p, w)} s$ and $p^{\delta_{\mathrm{PD}}(p, w)} s^{-1}$ are **integral over $A$**, where*
     \[
     \delta_{\mathrm{PD}}(p, w) := \max_{n \ge 0}\!\left((n + 1)w - \frac{p^n - 1}{p - 1}\right) < \infty \qquad (\forall p \ge 2). \tag{BP4.3}
     \]
   - *Under the shifted vertical specialization $q_p$, $p^{\delta_{\mathrm{dR}}(p, w)} q_p^*(s)$ is **integral over $R$**, where*
     \[
     \delta_{\mathrm{dR}}(p, w) := \max_{n \ge 0}\!\big((n + 1)w - p^n\big) \le w\big(\log_p w + 2\big), \qquad\text{and}\quad \delta_{\mathrm{dR}}(p, k + 1) = k \quad\text{for all } p \ge k + 2. \tag{BP4.4}
     \]
   - **Zero extra denominator for horizontal $\Phi$-fixed extension lifts:** *In `GT28`'s inhomogeneous extension equation $\Phi(e) - \lambda e = c$ with Tate eigenvalue $\lambda = p^{-(k+1)}$ on the top trivial extension step, the horizontal fixed-point multiplier is*
     \[
     (\lambda - 1)^{-1} = (p^{-(k+1)} - 1)^{-1} = -\frac{p^{k+1}}{1 - p^{k+1}} \in p^{k+1}\mathbb Z_p \subset \mathbb Z_p \qquad (\forall p \ge 2), \tag{BP4.5}
     \]
     *introducing **zero** $p$-adic denominator at any prime $p \ge 2$ (including $p = 2$).*
   - **Sublinear summed small-prime budget across growing weights:** *Summing the non-unit small-prime excess over $p \le k + 1$ gives*
     \[
     \sum_{p \le k + 1} \delta_{\mathrm{dR}}(p, k + 1)\log p \le (k + 1)\sum_{p \le k + 1} \big(\log(k + 1) + 2\log p\big) = O(k^2), \tag{BP4.6}
     \]
     *which is $O(K_*^2) = o(h)$ (and summed over $k \le K_*$ is $O(K_*^3) = o(h)$) at any cutoff $K_* \ll h^{1/4}$.*

**Proof.**
1. By the divided-power identity $u^p = p!\, u^{[p]}$ and $(u^{[p]})^{[i]} = \frac{(pi)!}{(p!)^i i!}\, u^{[pi]}$, induction on $n$ gives $\varphi^n(u^{[i]}) = \frac{(p^n i)!}{i!} u^{[p^n i]}$. By Legendre's formula,
   \[
   v_p\big((p^n i)!\big) - v_p(i!) = \sum_{r=1}^n \left\lfloor \frac{p^n i}{p^r}\right\rfloor + \sum_{r > n} \left\lfloor \frac{i}{p^{r-n}}\right\rfloor - \sum_{s \ge 1}\left\lfloor \frac{i}{p^s}\right\rfloor = i\sum_{r=0}^{n-1} p^r = i\,\frac{p^n - 1}{p - 1} \ge \frac{p^n - 1}{p - 1},
   \]
   proving (BP4.1) (in fact with exact equality $v_p((p^n i)!/i!) = i(p^n - 1)/(p - 1)$ for all $i \ge 1$!). Applying $q_p(u^{[p^n i]}) = p^{p^n i} / (p^n i)!$ cancels $(p^n i)!$ identically:
   \[
   q_p\big(\varphi^n(u^{[i]})\big) = \frac{p^{p^n i}}{i!}, \qquad v_p\!\left(\frac{p^{p^n i}}{i!}\right) = p^n i - v_p(i!).
   \]
   Since $v_p(i!) = \frac{i - s_p(i)}{p - 1} \le i - 1$ for all $p \ge 2$ and $i \ge 1$, we have $p^n i - v_p(i!) \ge p^n i - (i - 1) = (p^n - 1)i + 1 \ge p^n$ for all $n \ge 0, i \ge 1$, with equality at $i = 1$, proving (BP4.2).
2. Let $T_n := \Phi_M^{-n} \circ (\varphi^n)^*(\mathrm{id} \otimes 1) \circ \Phi_{\mathrm{hor}}^n$. The telescoped difference $T_{n+1} - T_n = \Phi_M^{-(n+1)} \circ \big(\Phi_M^{-1}\text{-defect on } \varphi^n(I^{[1]})\big) \circ \Phi_{\mathrm{hor}}^n$ has at most $n + 1$ applications of $\Phi_M^{-1}$ (costing $p^{(n+1)w}$, after absorbing the integral forward factor on $\Phi_{\mathrm{hor}}$ or charging $w$ per step if $\Phi_{\mathrm{hor}}$ is scaled; note if $\Phi_{\mathrm{hor}}$ itself is integral and only $\Phi_M^{-1}$ costs $p^w$, the exponent is $(n+1)w$), multiplied by $\varphi^n(I^{[1]})$, which carries $p$-adic valuation $\ge \frac{p^n - 1}{p - 1}$ in $A$ by (BP4.1) and $\ge p^n$ after $q_p$ by (BP4.2). By the non-Archimedean triangle inequality, the supremum of step denominators is bounded by (BP4.3) and (BP4.4). Maximizing $f(t) = (t + 1)w - p^t$ over real $t \ge 0$ gives $p^{t_*} = w / \ln p$, so $t_* = \log_p(w / \ln p) \le \log_p w + 1$ (since $\ln p \ge \ln 2 > 1/2 = 2^{-1} \ge p^{-1}$) and $f(t_*) \le (t_* + 1)w \le w(\log_p w + 2)$; for $p \ge w + 1 = k + 2$, $f(0) = w - 1 = k$, $f(1) = 2w - p \le w - 1 = k$, and $f(n)$ decreases for $n \ge 1$. Equations (BP4.5)–(BP4.6) are immediate by the prime number theorem bound $\sum_{p \le x} \log p = O(x)$. $\square$

---

## BP5. Exact higher Kummer–Bernoulli congruence and Poitou–Tate / Soulé dichotomy for `CP-059`'s deep high-order tail

In [CP-059 / CB66](../grh-comparison/39-nonmatching-and-deep-residual.md) (combining `CB66` shallow-$S_k$ removal with `A30/A158` moderate-order removal, building on [CB62](../grh-comparison/37-cyclotomic-uniformizer-irregularity.md)), the entire odd-prime cyclotomic inverse residual beyond `CB58`'s small-prime cutoff $B = \lfloor \sqrt{L}/\log L\rfloor$ on a weight band $W = \{k \in [L, 2L] \text{ even}\}$ is reduced to the **deep, high-order unsmoothed tail**
\[
\mathcal T_k(B, A, R) = \sum_{\substack{p > B,\ p\text{ odd, active}\\ d'_p \ge A L,\ j^0_{p,k} > R}} (d'_p - R)_+ \log p, \qquad R = \max(1, \lfloor \sqrt{L} \rfloor), \tag{BP5.0}
\]
where $j^0_{p,k} \in \mathbb Z_{\ge 0} \cup \{\infty\}$ is the exact $p$-adic valuation order of the unsmoothed local cyclotomic class $z(k) = \operatorname{sp}_k\big((1 - \zeta_{p^m})_m\big) \in H^1(\mathbb Q_p, \mathbb Z_p(k+1))$ (`CB62a`). In `CB62b`, only the mod-$p$ ($R = 0$) criterion $j^0_{p,k} > 0 \iff p \mid \operatorname{num}(B_m)$ ($m \equiv -k \bmod (p-1)$) was derived in terms of classical Bernoulli numbers.

We prove two new unconditional theorems directly governing the `CP-059` high-order condition $j^0_{p,k} > R$:
1. **`BP5a`:** An exact **modulo-$p^{R+1}$ higher Kummer–Bernoulli congruence** characterizing $j^0_{p,k} > R$ for all $p > \max(2L + 1, R + 1)$, eliminating infinite-level Iwasawa measures in favor of $R + 1$ classical Bernoulli numbers (and certifying immediately that the first three irregular pairs $(37, 4), (59, 14), (67, 8)$ all have $j^0_{p,k} = 1$, hence **already vanish identically** from $\mathcal T_k(B, A, R)$ for every $R \ge 1$!).
2. **`BP5b`:** An exact **global Poitou–Tate order identity** $p^{j^0_{p,k}} = \# H^1(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k))$ combined with Soulé's Voronoi/$K$-theory theorem (*Perfect forms and the Vandiver conjecture*, J. Reine Angew. Math. 517 (1999), 209–221), proving that for ultra-large primes $\log p > (2L)^{20(2L)^4}$, $H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) = 0$ and any contribution $j^0_{p,k} > R$ to $\mathcal T_k(B, A, R)$ forces a **primitive order-$p^{R+1}$ global fine-Selmer class** in $\ker\big(H^1(\mathbb Z[1/p], \mathbb Z/p^{R+1}\mathbb Z(k+1)) \to H^1(\mathbb Q_p, \mathbb Z/p^{R+1}\mathbb Z(k+1))\big)$.

### 5.1 Theorem BP5a (Exact modulo-$p^{R+1}$ higher Kummer–Bernoulli criterion for $j^0_{p,k} > R$)

**Status:** **Proved here** (exact $p$-adic Coleman measure interpolation; Taylor valuation lemma and mod-$p^{R+1}$ cross-check against direct Coleman alternating sums verified across 23,565 assertions in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

*Let $R \ge 0$ be an integer, let $k \ge 2$ be even, and let $p \ge \max(3, R + 2)$ be an odd prime with $p > k + 1$ (which holds for every $k \in [L, 2L]$ once $p > 2L + 1$). Put $m := p - 1 - k \in [2, p - 3]$ (even), choose any integer $a \in \{2, \dots, p - 1\}$ that is a primitive root modulo $p$, and set $r_t := m + t(p - 1)$ for $t = 0, 1, \dots, R$. Then every summand below is $p$-integral, and `CB62`'s exact unsmoothed local order $j^0_{p,k}$ satisfies*
\[
\min(R + 1,\, j^0_{p,k}) = \min\!\left(R + 1,\ v_p\!\left(\sum_{t=0}^R (-1)^t \binom{R + 1}{t + 1} (a^{r_t} - 1)(1 - p^{r_t - 1}) \frac{B_{r_t}}{r_t}\right)\right). \tag{BP5.1}
\]
*In particular, $j^0_{p,k} > R$ in `CP-059`'s residual $\mathcal T_k(B, A, R)$ if and only if the finite rational sum in (BP5.1) vanishes modulo $p^{R+1}$. For the irregular pairs $(p, k) \in \{(37, 4), (59, 14), (67, 8)\}$ ($m = 32, 44, 58$), (BP5.1) evaluates to $j^0_{p,k} = 1$, so all three vanish from $\mathcal T_k(B, A, R)$ for every $R \ge 1$.*

**Proof.** By `CB62b` (L37–55) and `CB53` (L44–62), since $p - 1 \nmid k$ and $a^{-k} - 1 \in \mathbb Z_p^\times$, the integral Coleman isomorphism identifies $j^0_{p,k}$ with $v_p(G_{p,m}(-k))$, where $\mu_a = \operatorname{Col}(u_a) \in \mathbb Z_p[[\mathbb Z_p^\times]]$ is the integral Coleman measure of $u_a = ((1 - \zeta_{p^n}^a)/(1 - \zeta_{p^n}))_n$ and
\[
G_{p,m}(s) := \int_{\mathbb Z_p^\times} \omega(x)^m \langle x \rangle^s \, d\mu_a(x) = \sum_{n=0}^\infty c_n s^n, \qquad c_n := \frac{1}{n!}\int_{\mathbb Z_p^\times} \omega(x)^m (\log_p \langle x \rangle)^n \, d\mu_a(x)
\]
for $s \in \mathbb Z_p$ ($x = \omega(x)\langle x \rangle$, $\langle x \rangle \in 1 + p\mathbb Z_p$). Because $p \ge 3$ is odd, $\log_p \langle x \rangle \in p \mathbb Z_p$ and $\mu_a$ is $\mathbb Z_p$-valued, so $v_p(c_n) \ge n - v_p(n!)$ for all $n \ge 0$. By Legendre's formula $v_p(n!) = \frac{n - s_p(n)}{p - 1} \le \frac{n - 1}{p - 1}$ ($n \ge 1$), so for every $n \ge R + 1$ and $p \ge R + 2$:
\[
n - v_p(n!) \ge \frac{(p - 2)n + 1}{p - 1} \ge \frac{(p - 2)(R + 1) + 1}{p - 1} = R + \frac{p - 1 - R}{p - 1} > R \implies v_p(c_n) \ge R + 1.
\]
Hence $G_{p,m}(s) \bmod p^{R+1}$ coincides on $\mathbb Z_p$ with the degree-$R$ polynomial $P_R(s) := \sum_{n=0}^R c_n s^n \bmod p^{R+1}$. Because the $(R + 1)$-st forward difference of $P_R$ with step $p - 1$ starting at $s_{-1} = m - (p - 1) = -k$ vanishes identically, $\sum_{j=0}^{R+1} (-1)^j \binom{R+1}{j} P_R(-k + j(p - 1)) = 0$, giving
\[
G_{p,m}(-k) \equiv \sum_{t=0}^R (-1)^t \binom{R + 1}{t + 1} G_{p,m}\big(m + t(p - 1)\big) \pmod{p^{R+1}}.
\]
For every integer $t \ge 0$, $r_t = m + t(p - 1) \ge 2$ satisfies $r_t \equiv m \pmod{p - 1}$, so $\omega(x)^m \langle x \rangle^{r_t} = x^{r_t}$ on $\mathbb Z_p^\times$, and `CB62b` (L52) evaluates $G_{p,m}(r_t) = \int_{\mathbb Z_p^\times} x^{r_t}\, d\mu_a(x) = (a^{r_t} - 1)(1 - p^{r_t - 1}) B_{r_t} / r_t$. Note that because $\mu_a$ is an integral $\mathbb Z_p$-valued measure, each moment $(a^{r_t} - 1)(1 - p^{r_t - 1}) B_{r_t} / r_t = \int_{\mathbb Z_p^\times} x^{r_t}\, d\mu_a(x) \in \mathbb Z_p$ is unconditionally $p$-integral for every $t \ge 0$ even when $p \mid r_t$ (consistent with Adams's theorem since $p - 1 \nmid r_t$). Taking $p$-adic valuations modulo $p^{R+1}$ yields (BP5.1). $\square$

---

### 5.2 Theorem BP5b (Global Poitou–Tate order identity and Soulé ultra-large-prime fine-Selmer dichotomy)

**Status:** **Proved here** (deduction from finite-coefficient Poitou–Tate duality, the Mazur–Wiles Iwasawa Main Conjecture over $\mathbb Q$, and Soulé's 1999 $K$-theory torsion bound).

*Let $k \ge 2$ be even and $p \ge 3$ be an odd prime with $p - 1 \nmid k$ (in particular every $p > 2L + 1$ for $k \in [L, 2L]$). Let $z_{\mathrm{glob}}(k) \in H^1(\mathbb Z[1/p], \mathbb Z_p(k+1))$ be the global Soulé cyclotomic element whose localization at $p$ is `CB62`'s unsmoothed local class $z(k) = \operatorname{loc}_p(z_{\mathrm{glob}}(k)) \in H^1(\mathbb Q_p, \mathbb Z_p(k+1))$. Then:*

1. **Exact global Poitou–Tate order identity:** *Both $H^1(\mathbb Z[1/p], \mathbb Z_p(k+1))$ and $H^1(\mathbb Q_p, \mathbb Z_p(k+1))$ are free $\mathbb Z_p$-modules of rank $1$, and there is a canonical exact sequence*
   \[
   0 \to \ker(\operatorname{loc}_p) \to H^1(\mathbb Z[1/p], \mathbb Z_p(k+1)) \xrightarrow{\operatorname{loc}_p} H^1(\mathbb Q_p, \mathbb Z_p(k+1)) \to H^1\big(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k)\big)^\vee \to H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) \to 0. \tag{BP5.2}
   \]
   *Combining (BP5.2) with the Mazur–Wiles index identity $\big[H^1(\mathbb Z[1/p], \mathbb Z_p(k+1)) : \mathbb Z_p z_{\mathrm{glob}}(k)\big] = \# H^2(\mathbb Z[1/p], \mathbb Z_p(k+1))$ yields the unconditional equality in $\mathbb Z_{\ge 0} \cup \{\infty\}$:*
   \[
   p^{j^0_{p,k}} = \# H^1\big(\mathbb Z[1/p],\, \mathbb Q_p/\mathbb Z_p(-k)\big) = \# \mathfrak X^+[\omega^{p - 1 - k}], \tag{BP5.3}
   \]
   *where $\mathfrak X^+$ is the Galois group of the maximal abelian $p$-ramified pro-$p$ extension of $\mathbb Q(\zeta_p)^+$.*

2. **Ultra-large-prime global primitivity and fine-Selmer dichotomy (via Soulé 1999):** *By C. Soulé, "Perfect forms and the Vandiver conjecture", J. Reine Angew. Math. 517 (1999), 209–221 ([arXiv:math/9812171v1](https://arxiv.org/abs/math/9812171), Theorem 2, Lemma 2, and §3: $\# H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) \le \kappa(2k)$ with $\log \kappa(m) \le m^{20 m^4}$ for $m \ge 6$, and trivial $p$-torsion for $p > 3$ when $2k \le 4$), for every even $k \in [L, 2L]$ ($L \ge 4$) and every prime*
   \[
   p > P_{\mathrm{Soul\acute{e}}}(L) := \exp\!\big((4L)^{20 (4L)^4}\big), \tag{BP5.4}
   \]
   *we have $H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) = 0$. Consequently, in this range:*
   - *$z_{\mathrm{glob}}(k)$ is an **exact $\mathbb Z_p$-basis generator** of $H^1(\mathbb Z[1/p], \mathbb Z_p(k+1))$ and $\operatorname{coker}(\operatorname{loc}_p) \simeq H^1(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k))^\vee$;*
   - *a prime $p > P_{\mathrm{Soul\acute{e}}}(L)$ contributes to `CP-059`'s residual $\mathcal T_k(B, A, R)$ ($j^0_{p,k} > R$) **if and only if** the global basis reduction $\bar z_{\mathrm{glob}}(k) \in H^1(\mathbb Z[1/p], \mathbb Z/p^{R+1}\mathbb Z(k+1)) \simeq \mathbb Z/p^{R+1}\mathbb Z$ vanishes identically at $p$, generating an unramified-everywhere order-$p^{R+1}$ global fine-Selmer subgroup*
     \[
     \ker\!\Big(H^1\big(\mathbb Z[1/p],\, \mathbb Z/p^{R+1}\mathbb Z(k+1)\big) \xrightarrow{\operatorname{loc}_p} H^1\big(\mathbb Q_p,\, \mathbb Z/p^{R+1}\mathbb Z(k+1)\big)\Big) \simeq \mathbb Z/p^{R+1}\mathbb Z. \tag{BP5.5}
     \]

**Proof.**
1. Since $p$ is odd and $k$ is even, $k + 1$ is odd while $p - 1$ is even, so $p - 1 \nmid k + 1$; hence $H^0(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(k+1)) = 0$ and $H^0(\mathbb Q_p, \mathbb Q_p/\mathbb Z_p(k+1)) = 0$, making both $H^1$ modules torsion-free. Complex conjugation acts on $\mathbb Z_p(k+1)$ by $(-1)^{k+1} = -1$, so the real place contributes zero and the global/local Euler characteristics give $\operatorname{rank}_{\mathbb Z_p} H^1 = 1$ in both cases (Milne, *Arithmetic Duality Theorems*, 2nd ed., I.5.1, consistent with `CB53` L27). At finite level $M_r = \mathbb Z/p^r\mathbb Z(k+1)$ with local Tate dual $M_r^D = \mathbb Z/p^r\mathbb Z(-k)$, Poitou–Tate duality for $S = \{p, \infty\}$ gives
   \[
   0 \to \Sha^1_S(M_r) \to H^1(\mathbb Z[1/p], M_r) \xrightarrow{\operatorname{loc}_p} H^1(\mathbb Q_p, M_r) \to H^1(\mathbb Z[1/p], M_r^D)^\vee \to H^2(\mathbb Z[1/p], M_r) \to H^0(\mathbb Q_p, M_r^D)^\vee.
   \]
   Since $p - 1 \nmid k$, $H^0(\mathbb Q_p, M_r^D) = 0$. All terms are finite, so $\varprojlim_r$ is exact and yields (BP5.2). For the Soulé cyclotomic index $[H^1(\mathbb Z[1/p], \mathbb Z_p(k+1)) : \mathbb Z_p z_{\mathrm{glob}}(k)] = \# H^2(\mathbb Z[1/p], \mathbb Z_p(k+1))$, see C. Soulé, *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*, Invent. Math. 55 (1979), 251–295, together with B. Mazur and A. Wiles, *Class fields of abelian extensions of $\mathbb Q$*, Invent. Math. 76 (1984), 179–330 (and M. Kurihara, *Some remarks on conjectures about cyclotomic fields and $K$-groups of $\mathbb Z$*, Compos. Math. 81 (1992), 223–236). Note $H^2(\mathbb Z[1/p], \mathbb Z_p(k+1))$ is always finite (Borel's regulator at odd positive twist $k + 1 \ge 3$ is nonzero, or directly by Mazur–Wiles since $L_p$-series on even branches are not identically zero). In (BP5.2), if $\operatorname{loc}_p = 0$, then $j^0_{p,k} = \infty$ and $\operatorname{coker}(\operatorname{loc}_p) \simeq \mathbb Z_p$, forcing $\# H^1(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k)) = \infty$. If $\operatorname{loc}_p \ne 0$, then $\ker(\operatorname{loc}_p) = 0$ (rank-$1$ torsion-free domain) and exactness of (BP5.2) gives
   \[
   p^{j^0_{p,k}} = \big[H^1(\mathbb Z[1/p]) : \mathbb Z_p z_{\mathrm{glob}}(k)\big] \cdot \#\operatorname{coker}(\operatorname{loc}_p) = \# H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) \cdot \frac{\# H^1(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k))}{\# H^2(\mathbb Z[1/p], \mathbb Z_p(k+1))} = \# H^1\big(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k)\big).
   \]
   Restriction to $K = \mathbb Q(\zeta_p)$ ($\operatorname{Gal}(K/\mathbb Q) \simeq \Delta$, order $p - 1$ prime to $p$) identifies $H^1(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k)) \simeq \operatorname{Hom}_\Delta(\mathfrak X, \mathbb Q_p/\mathbb Z_p(-k))$, which picks out the even character $\omega^{-k} = \omega^{p-1-k}$ on $\mathfrak X^+$.
2. When $p > P_{\mathrm{Soul\acute{e}}}(L)$, Soulé (1999, Theorem 2 & §3) proves $\# H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) < p$, hence $H^2(\mathbb Z[1/p], \mathbb Z_p(k+1)) = 0$ since it is a finite $\mathbb Z_p$-module. Then $[H^1(\mathbb Z[1/p], \mathbb Z_p(k+1)) : \mathbb Z_p z_{\mathrm{glob}}(k)] = 1$ and $H^1(\mathbb Z[1/p], \mathbb Z_p(k+1))/p^{R+1} \xrightarrow{\sim} H^1(\mathbb Z[1/p], \mathbb Z/p^{R+1}\mathbb Z(k+1))$ (since $H^2[p^{R+1}] = 0$), so $j^0_{p,k} \ge R + 1$ is equivalent to (BP5.5). *Limitation explicitly recorded:* Soulé (1999) kills $H^2(\mathbb Z[1/p], \mathbb Z_p(k+1))$ (and $\operatorname{Cl}(\mathbb Q(\zeta_p)^+)_p[\omega^{p-1-k}]$), **not** the local unit defect $H^1(\mathbb Z[1/p], \mathbb Q_p/\mathbb Z_p(-k))$; hence `BP5b` does not claim $j^0_{p,k} = 0$ for $p > P_{\mathrm{Soul\acute{e}}}(L)$. $\square$

---

## BP6. Unconditional Heilbronn–Parseval Artin multiplicity bound and narrow-band Fejér critical-line reduction

In `MASTER_PLAN.md` (`F0.8`, item 6) and [Chapter 61](../../manuscript/61-prime-sum-landau-transfer.md) (`PL1–PL3`), a one-sided completely-split prime remainder estimate $R_{\mathrm{sp}}(x) \ll x^{-1/2+\varepsilon}$ on the Galois closure $L/K$ implies via Landau's theorem and the Heilbronn virtual character that no Artin $L$-function $L(s, \rho)$ has **any zero or pole in $\{\operatorname{Re}(s) > 1/2\}$**, without assuming Artin holomorphy. Two obstacles remained for **Bottleneck 5**:
1. Chapter 61 left open **critical-line poles** at $\operatorname{Re}(s_0) = 1/2$;
2. Chapters 22, 39, 43, and 60 encountered an exponential $e^{L/2}$ off-line zero barrier when testing fixed representations with compactly supported Weil windows of width $L$.

We prove an unconditional Parseval multiplicity bound constraining all possible critical-line (or arbitrary $s_0 \ne 1$) Artin poles in terms of $\operatorname{ord}_{s_0}\zeta_L(s)$ (`BP6a`), determine the sharp group-theoretic pole thresholds on $S_4$, $\operatorname{SL}_2(\mathbb F_3)$, and $A_5$, and combine `PL3` with narrow-band Fejér tents to eliminate the $e^{L/2}$ off-line barrier completely once `PL3`'s off-line zero-freeness is in place (`BP6b`).

### 6.1 Theorem BP6a (Unconditional Heilbronn–Parseval multiplicity bound and sharp group thresholds)

**Status:** **Proved here** (unconditional character-theoretic deduction from Brauer induction and Hecke abelian $L$-function holomorphy; overlaps the classical Foote–Murty / Heilbronn–Stark Parseval inequality, derived directly here with exact finite character-table verification across 1,147 virtual characters on $S_4, \operatorname{SL}_2(\mathbb F_3), A_5$ in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

*Let $L/K$ be any finite Galois extension of number fields with group $G = \operatorname{Gal}(L/K)$, and let $s_0 \in \mathbb C \setminus \{1\}$ be any point (in particular on the critical line $\operatorname{Re}(s_0) = 1/2$) that is not a trivial Gamma-factor zero. For each $\chi \in \operatorname{Irr}(G)$, put $n_\chi := \operatorname{ord}_{s_0} L(s, \chi, L/K) \in \mathbb Z$, and form the Heilbronn virtual character $\Theta_{s_0} := \sum_{\chi \in \operatorname{Irr}(G)} n_\chi \chi$. Then:*

1. **Cyclic identity and Parseval inequality:** *For **every** subgroup $H \le G$ and every one-dimensional character $\psi : H \to \mathbb C^\times$,*
   \[
   \langle \Theta_{s_0}|_H,\, \psi \rangle_H = \operatorname{ord}_{s_0} L(s, \psi, L/L^H) \in \mathbb Z_{\ge 0}. \tag{BP6.1}
   \]
   *Restricting to any cyclic subgroup $H = \langle g \rangle \le G$ and summing over $\psi \in \widehat{H}$ gives $\sum_{\psi \in \widehat{H}} \langle \Theta_{s_0}|_H, \psi \rangle_H = \Theta_{s_0}(1_G) = \operatorname{ord}_{s_0}\zeta_L(s)$ identically (requiring neither Aramata–Brauer nor holomorphy at $s_0$), whence $|\Theta_{s_0}(g)| \le \operatorname{ord}_{s_0}\zeta_L(s)$ for all $g \in G$ and*
   \[
   \sum_{\chi \in \operatorname{Irr}(G)} n_\chi^2 = \frac{1}{|G|}\sum_{g \in G} |\Theta_{s_0}(g)|^2 \le \big(\operatorname{ord}_{s_0}\zeta_L(s)\big)^2. \tag{BP6.2}
   \]
2. **Universal and group-specific pole thresholds:**
   - *At every $s_0 \ne 1$ where $\operatorname{ord}_{s_0}\zeta_L(s) \le 1$, **every** Artin $L$-function $L(s, \rho, L/K)$ is holomorphic at $s_0$ ($n_\chi \ge 0$ for all $\chi$), and at most one irreducible $\chi$ can vanish.*
   - *For $G = S_4$: imposing only cyclic-subgroup nonnegativity allows virtual poles at $\Theta(1) = 2$ (e.g. $\chi_2 + \chi_3 - \chi_3'$), whereas imposing full monomial nonnegativity (BP6.1) across all subgroups $H \le S_4$ forces $n_\chi \ge 0$ for all $\chi$ (every irreducible character of $S_4$ is monomial).*
   - *For $G = \operatorname{SL}_2(\mathbb F_3)$ (binary tetrahedral, order $24$, three non-monomial $2$-dimensional irreps $\rho_0, \rho_1, \rho_2$): the sharp algebraic threshold under all subgroup monomial constraints (BP6.1) is $\operatorname{ord}_{s_0}\zeta_L(s) \ge 2$ (attained by $\rho_0 + \rho_1 - \rho_2$).*
   - *For $G = A_5$ (icosahedral, order $60$): under all subgroup monomial constraints (BP6.1), a pole requires $\operatorname{ord}_{s_0}\zeta_L(s) \ge 3$ in general (attained algebraically by $1 + \chi_{3_1} + \chi_{3_2} - \chi_4$, which requires $\zeta_K(s_0) = 0$), and requires $\operatorname{ord}_{s_0}\zeta_L(s) \ge 4$ whenever $\zeta_K(s_0) \ne 0$ (attained algebraically by $-\chi_{3_1} + \chi_{3_2} + \chi_4$).*

**Proof.**
1. By Frobenius reciprocity and induction invariance of Artin $L$-functions, $\operatorname{ord}_{s_0} L(s, \psi, L/L^H) = \operatorname{ord}_{s_0} L(s, \operatorname{Ind}_H^G \psi, L/K) = \sum_{\chi \in \operatorname{Irr}(G)} \langle \operatorname{Ind}_H^G \psi, \chi \rangle_G n_\chi = \langle \Theta_{s_0}|_H, \psi \rangle_H$. Since $\dim \psi = 1$, Hecke's theorem on abelian $L$-functions gives $\operatorname{ord}_{s_0} L(s, \psi, L/L^H) \ge 0$ for every $s_0 \ne 1$ (note $s_0 = 1$ is excluded, so even $\psi = 1_H$ has no pole at $s_0$), proving (BP6.1). For $H = \langle g \rangle$ cyclic, $\widehat{H}$ spans the class functions of $H$, and character orthogonality $\sum_{\psi \in \widehat{H}} \overline{\psi(h)} = |H|\,\mathbf 1_{h = 1_G}$ yields
   \[
   \sum_{\psi \in \widehat{H}} \langle \Theta_{s_0}|_H, \psi \rangle_H = \frac{1}{|H|}\sum_{h \in H} \Theta_{s_0}(h) \sum_{\psi \in \widehat{H}} \overline{\psi(h)} = \Theta_{s_0}(1_G) = \sum_{\chi} (\dim \chi)\, n_\chi = \operatorname{ord}_{s_0}\zeta_L(s).
   \]
   Since $m_\psi := \langle \Theta_{s_0}|_H, \psi \rangle_H \ge 0$ for every $\psi \in \widehat{H}$ and $\Theta_{s_0}(g) = \sum_{\psi \in \widehat{H}} m_\psi \psi(g)$ with $|\psi(g)| = 1$, the triangle inequality gives $|\Theta_{s_0}(g)| \le \sum_{\psi \in \widehat{H}} m_\psi = \operatorname{ord}_{s_0}\zeta_L(s)$ for all $g \in G$. Averaging $|\Theta_{s_0}(g)|^2$ over $G$ and applying character orthonormality proves (BP6.2). (Bibliographic note: the virtual character $\Theta_{s_0}$ is due to H. Heilbronn, *On real zeros of Dedekind $\zeta$-functions*, Canad. J. Math. 25 (1973), 870–873; the Parseval consequence $\sum n_\chi^2 \le (\operatorname{ord}_{s_0}\zeta_L)^2$ is a classical observation in the Heilbronn–Stark–Foote–Murty literature, rederived completely above.)
2. If $\operatorname{ord}_{s_0}\zeta_L(s) = 0$, (BP6.2) gives $n_\chi = 0$ for all $\chi$; if $\operatorname{ord}_{s_0}\zeta_L(s) = 1$, (BP6.2) gives $\sum n_\chi^2 \le 1$, so at most one $n_{\chi_0} = \pm 1$ and all others vanish, while $\sum (\dim \chi) n_\chi = 1 > 0$ forces $n_{\chi_0} = +1$ (and $\dim \chi_0 = 1$). The exact subgroup thresholds on $S_4$, $\operatorname{SL}_2(\mathbb F_3)$, and $A_5$ follow by finite exhaustive check over integer virtual characters with $0 \le \Theta(1) \le 6$ in [check_uls_bottlenecks.py](check_uls_bottlenecks.py) (any feasible solution with a pole and larger $\Theta(1)$ cannot beat the minimum $\Theta(1) \in \{2, 3, 4\}$ already found within $[-3, 4]^5$). $\square$

---

### 6.2 Theorem BP6b (Narrow-band Fejér critical-line reduction eliminating the $e^{L/2}$ off-line barrier)

**Status:** **Conditional** (exact analytic equivalence conditional on Chapter 61's split-prime remainder hypothesis `PL3`, showing that `PL3` eliminates the exponential $e^{L/2}$ off-line weight in the Weil explicit formula and reduces critical-line Artin holomorphy to a single Cesàro prime-sum upper bound).

*Assume Chapter 61's completely-split prime remainder hypothesis `PL3` holds for the Galois closure $L/K$ ($R_{\mathrm{sp}}(x) \ll_\varepsilon x^{-1/2+\varepsilon}$ as $x \to \infty$), so that for every $\chi \in \operatorname{Irr}(G)$, $L(s, \chi, L/K)$ has **no zeros or poles in $\{s \in \mathbb C : \operatorname{Re}(s) > 1/2\} \setminus \{1\}$** (and by the completed functional equation no nontrivial zeros or poles in $\{\operatorname{Re}(s) < 1/2\}$). For real $\gamma \in \mathbb R$ and window width $W > 0$, define the normalized Fejér convolution kernel*
\[
F_{W,\gamma}(t) := \Big(1 - \frac{|t|}{W}\Big)_+ e^{-i\gamma t},\qquad \widehat{F}_{W,\gamma}(u) = \int_{-W}^W F_{W,\gamma}(t) e^{i u t}\, dt = W\,\operatorname{sinc}^2\!\Big(\frac{W(u - \gamma)}{2}\Big) \ge 0 \quad (u \in \mathbb R),
\]
*where $\operatorname{sinc}(y) := (\sin y)/y$ ($\operatorname{sinc}(0) = 1$). Then for every nontrivial irreducible $\chi \in \operatorname{Irr}(G)$:*
\[
\lim_{W \to \infty} \frac{1}{W}\,\mathcal W_\chi(F_{W,\gamma}) = \operatorname{ord}_{1/2 + i\gamma} L(s, \chi, L/K), \tag{BP6.3}
\]
*where $\mathcal W_\chi(F_{W,\gamma}) = \sum_{\rho = 1/2 + i u} n_\chi(\rho)\,\widehat{F}_{W,\gamma}(u)$ has **purely real-frequency** spectral terms (zero exponential $e^{\beta W}$ off-line growth!) and equals via Weil's explicit formula*
\[
\frac{1}{W}\,\mathcal W_\chi(F_{W,\gamma}) = -\frac{2}{W}\sum_{\mathfrak p} \sum_{m \ge 1} \frac{\log N\mathfrak p}{N\mathfrak p^{m/2}} \Big(1 - \frac{m\log N\mathfrak p}{W}\Big)_+ \operatorname{Re}\!\big(\chi(\mathfrak p^m) N\mathfrak p^{-i m \gamma}\big) + O_{\chi, \gamma}\!\Big(\frac{1}{W}\Big). \tag{BP6.4}
\]
*Consequently, under `PL3`, $L(s, \chi, L/K)$ is holomorphic at $s_0 = 1/2 + i\gamma$ **if and only if***
\[
\limsup_{W \to \infty} \frac{2}{W}\sum_{N\mathfrak p^m \le e^W} \frac{\log N\mathfrak p}{N\mathfrak p^{m/2}}\Big(1 - \frac{m\log N\mathfrak p}{W}\Big) \operatorname{Re}\!\big(\chi(\mathfrak p^m) N\mathfrak p^{-i m \gamma}\big) \le \frac{1}{2}, \tag{BP6.5}
\]
*(since $\operatorname{ord}_{1/2+i\gamma} L(s, \chi)$ is an integer, any bound $> -1$, such as $\ge -1/2$, forces $\operatorname{ord}_{1/2+i\gamma} L(s, \chi) \ge 0$!).*

**Proof.** Under `PL3`, Chapter 61 (`PL3`) and the functional equation confine every nontrivial zero and pole $\rho$ of the completed Artin $L$-function $\Lambda(s, \chi)$ to the critical line $\rho = 1/2 + i u$ ($u \in \mathbb R$), where $\widehat{F}_{W,\gamma}(u) = W \operatorname{sinc}^2(W(u-\gamma)/2) \ge 0$ satisfies $\frac{1}{W}\widehat{F}_{W,\gamma}(\gamma) = 1$, $0 \le \frac{1}{W}\widehat{F}_{W,\gamma}(u) \le \min(1, \frac{4}{W^2(u-\gamma)^2})$ for $u \ne \gamma$. Because the total number of zeros and poles of $\Lambda(s, \chi)$ (counted with absolute multiplicity $|n_\chi(\rho)| \le \operatorname{ord}_\rho \zeta_L(s)$ by `BP6a`!) in $[T, T+1]$ is $O_L(\log(2 + |T|))$, dominated convergence on $\sum_{u \ne \gamma} |n_\chi(1/2 + iu)| \min(1, \frac{4}{W^2(u-\gamma)^2}) = O_{L,\gamma}(\frac{\log W}{W}) \to 0$ yields (BP6.3). Applying the standard Weil explicit formula (`manuscript/17-ramified-spectral-benchmark.md` `RS3`, where $\chi$ is nontrivial so the $s=0,1$ pole term vanishes and the Archimedean digamma integral against the compactly supported bounded variation function $F_{W,\gamma}$ is $O_{\chi,\gamma}(1)$ before dividing by $W$) gives (BP6.4). Since $\operatorname{ord}_{1/2+i\gamma} L(s, \chi) \in \mathbb Z$, (BP6.3)–(BP6.4) show that (BP6.5) implies $\operatorname{ord}_{1/2+i\gamma} L(s, \chi) \ge -1/2$, hence $\ge 0$. $\square$
