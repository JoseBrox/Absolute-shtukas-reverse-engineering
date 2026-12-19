# CP-F01 / BP1–BP3 — Fixed-curve fake-relation obstruction, single-prime Selmer no-go, and Kodaira–Spencer / multi-channel Wronskian coupling

**Scope:** Track `F0.5c-F` ([Issue #12](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/12)), addressing **Bottlenecks 1 and 2** (independent global positivity and global relative arithmetic comparison), anchored at `main` commit `e3bc49a7831b7320840d0ae7cd04d467c213e6de` ([CP-059](../../checkpoints/CP-059-selmer-lifting-nonmatching-logification.md)). Uses `manuscript/STATUS.md` vocabulary and pinned `CB38–41`, `CB46`, `CB49–52`, `CB57`, `CB59–60`, and `CB63–64` definitions without modifying shared hypotheses.

---

## BP1. Fixed-curve primitive fake-relation obstruction and single-prime Selmer no-go

Earlier [CB50](../grh-comparison/29-mixed-extension-lower-bound-test.md) showed on a fixed elliptic curve that pulling back the fixed three-top ambient extension along $(0, N, -1)$ drives the quotient covolume to $-\infty$, while explicitly noting (L75, L86) that local comparison costs were *not* asserted uniform in $N$ and that $(0, N, -1)$ did not arise from a primitive additive triple $a + b = c$. Meanwhile, `D/main` in `CP-056` through `CP-059` (`CB52`, `CB57`, `CB60`, `CB63–64`, `CP-059` Next step #4) formulated a global lower-bound candidate via a single-coefficient-prime $\ell$ global relaxed pure-dual Selmer class $y \in H^1(G_{\mathbb Q, S}, T_\ell^D)$.

We now exhibit an infinite family of **genuine primitive additive triples** $\tilde a_m + \tilde b_m = \tilde c_m$ on a **single fixed elliptic curve $E_{x_0}$** for which **every active-place two-sided Tate/mixed comparison norm, the all-place one-sided forward source maps, the two-sided active-and-Archimedean norms of channel $c$, and every single-prime $\ell$ relaxed global Selmer dual lifting invariant of `CB52`/`CB57`/`CB60`/`CB63–64` remain uniformly $O_k(1)$ in $m$, while $\log\operatorname{covol}(\tilde M_{k,m}) \to -\infty$ linearly in $m$**.

### 1.1 Theorem BP1 (Active-supported primitive fake-relation obstruction)

**Status:** **Refuted / obstruction** (unconditional disproof of any lower-bound strategy for $\log\operatorname{covol}(M_k)$ relying solely on two-sided active-place Tate/mixed comparisons, crystalline good reduction outside $S_{\mathrm{act}}$, and one-sided all-place forward source comparisons; algebra cross-checked across 34 parameter instances in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

*Fix an even weight $k \ge 4$ and a primitive positive integer triple $a_0 + b_0 = c_0 > 32$ ($1 < a_0 < b_0$, $\gcd(a_0, b_0) = 1$) such that every prime $p \mid a_0 b_0$ satisfies $p > k + 2$ and $v_p(a_0 b_0) = 1$ (for example $(a_0, b_0, c_0) = (11, 13, 24)$ for $k \in \{4, 6, 8\}$, or $(a_0, b_0, c_0) = (91, 209, 300) = (7\cdot 13,\ 11\cdot 19,\ 2^2\cdot 3\cdot 5^2)$ for $k = 4$). Fix the Legendre curve $E_{x_0}$ ($x_0 = a_0/c_0$), its active bad-prime set $S_{\mathrm{act}} = \{p \text{ prime} : p \mid a_0 b_0 c_0\}$, its reduced radical $R_* = \prod_{p \in S_{\mathrm{act}}} p$, its indexed rational class space $U_k = \operatorname{span}_{\mathbb Q}(g_a, g_b, g_c)$ (`AP19`/`CB38`), its rank-two exterior lattice $B_{\mathbb Z}$ (`CB50`) equipped with `CB46`'s positive-definite real exterior metric $\|\cdot\|_{B,\infty}$, and its fixed ambient three-top Galois extension $\mathcal E_\ell$ (`CB50`).*

*Fix an integer precision $K \ge 2$ exceeding the fixed finite $q$-adic orders of $(X_q, Z_q, \eta_q, D_k G_*)$ at each $q \mid c_0$ on $E_{x_0}$ (whenever $X_q, Z_q$ are rationally independent). For every integer $m \ge 1$, put $E_m := 1 + \varphi(c_0^K) m$ and define*
\[
\tilde a_m := a_0^{E_m},\qquad \tilde b_m := b_0^{E_m},\qquad \tilde c_m := \tilde a_m + \tilde b_m. \tag{BP1.1}
\]
*Let $\tilde K_m := \mathbb Q(\tilde b_m e_a - \tilde a_m e_b) \subset B$, $\tilde Q_m := B / \tilde K_m$, $\tilde Q_{m,\ell}^0 := \operatorname{im}(B_\ell \to \tilde Q_{m,\mathbb Q_\ell})$, $\tilde M_{k,m,\ell} := \ell^{\mathbf 1_{\ell \in S_{\mathrm{act}}}} \tilde Q_{m,\ell}^0$ equipped with the quotient real metric $\|\cdot\|_{\tilde Q_m, \infty}$ (`CB41`/`CB46`), and let $\mathcal E_{\ell, m}$ be the pullback two-top mixed Galois extension (`AP70`/`CB50`). Then for all $m \ge 1$:*

1. **Primitive triple and inactive-prime localization:** *$\gcd(\tilde a_m, \tilde b_m) = 1$, $\tilde a_m + \tilde b_m = \tilde c_m$, $(\tilde a_m, \tilde b_m, \tilde c_m) \equiv (a_0, b_0, c_0) \pmod{c_0^K}$, and*
   \[
   \gcd\!\left(\frac{\tilde c_m}{c_0},\, a_0 b_0 c_0\right) = 1, \qquad\text{so } v_p(\tilde c_m) = v_p(c_0) \text{ for every } p \in S_{\mathrm{act}}. \tag{BP1.2}
   \]
2. **Fixed ramification and crystallinity outside $S_{\mathrm{act}}$:** *For every coefficient prime $\ell$, $\mathcal E_{\ell, m} \subset \mathcal E_\ell$ is unramified at all finite places outside $S_{\mathrm{act}} \cup \{\ell\}$ and crystalline at $\ell$ whenever $\ell \notin S_{\mathrm{act}}$ (in particular at every prime dividing $\tilde c_m / c_0$).*
3. **Uniform two-sided active-place Tate and mixed-saturation comparisons:** *At every $p \mid a_0 b_0$, the local Tate/mixed comparison $\bar W_p : \tilde M_{k,m,p} \to p L_{p,m}^{\mathrm{quot}} = p L_{p,m}^{\mathrm{mix}}$ (`CB38–39`, `CB49`) has exact vanishing inverse orders $\tilde s_{p,m} = b_{p,m}^{\mathrm{quot}} = e_{p,m} = b_{p,m}^{\mathrm{mix}} = 0$ and two-sided operator norm bounded by $O_k(1)$ independently of $m$ (exact unit norm in both directions when $p \nmid 3 D_k G_*$). At every $q \mid c_0$, $\tilde u_{q,m} \equiv u_{q,0} \pmod{q^K}$, so the local forward norm is $O_k(1)$ and the local inverse order equals that of the fixed base triple $(a_0, b_0, c_0)$ independently of $m$.*
4. **Uniform all-place forward source maps and two-sided active+Archimedean isomorphism on channel $c$:** *For every channel $i \in \{a, b, c\}$, the rational source-to-quotient isomorphism $F_{i,m} : J_{k,i}(E_{x_0})[1/\mathbb Z] \to \tilde Q_m$, $e_i \mapsto \bar e_{i,m}$, satisfies*
   \[
   \sum_{v \le \infty} \log^+ \|F_{i,m,v}\|_v \le 2\log D_k + 2\log G_* + \log 6 = O_k(1) \quad\text{uniformly in } m. \tag{BP1.3}
   \]
   *Furthermore, on channel $i = c$, **both** $\log^+ \|F_{c,m,v}\|_v$ and $\log^+ \|F_{c,m,v}^{-1}\|_v$ are $O_{k, E_{x_0}}(1)$ uniformly in $m$ at $v = \infty$ **and** at every active prime $v = p \in S_{\mathrm{act}}$.*
5. **Unboundedly negative target covolume:**
   \[
   \log \operatorname{covol}(\tilde M_{k,m}) = -E_m \log b_0 + O_{k, E_{x_0}}(1) \xrightarrow{m \to \infty} -\infty. \tag{BP1.4}
   \]

**Proof.**
1. Since $\gcd(a_0, b_0) = 1$, $\gcd(a_0^{E_m}, b_0^{E_m}) = 1$ and $\gcd(a_0, c_0) = \gcd(b_0, c_0) = 1$. By Euler's theorem, $a_0^{\varphi(c_0^K)} \equiv 1 \pmod{c_0^K}$ and $b_0^{\varphi(c_0^K)} \equiv 1 \pmod{c_0^K}$, giving $(\tilde a_m, \tilde b_m, \tilde c_m) \equiv (a_0, b_0, c_0) \pmod{c_0^K}$. Writing $\tilde c_m = c_0 + M c_0^K = c_0(1 + M c_0^{K-1})$ with $K \ge 2$, we have $\tilde c_m / c_0 \equiv 1 \pmod{c_0}$, so $\gcd(\tilde c_m / c_0, c_0) = 1$. Since $\tilde c_m = \tilde a_m + \tilde b_m$ is also coprime to $a_0$ and $b_0$, (BP1.2) holds.
2. Since $\gcd(\tilde a_m, \tilde b_m) = 1$, the top relation $(\tilde b_m, -\tilde a_m)$ is primitive in $\mathbb Z^2$, so $\mathcal E_{\ell, m}$ is an actual subobject of the fixed ambient three-top extension $\mathcal E_\ell$ of $E_{x_0}$ as in `CB50` (L62–68). Subobjects of unramified (resp. crystalline) $G_{\mathbb Q_{\ell'}}$-representations remain unramified (resp. crystalline).
3. Let $\bar z_m \in \tilde Q_m$ satisfy $\tilde f_m(\bar z_m) = 1$, where $\tilde f_m(e_a) = \tilde a_m$, $\tilde f_m(e_b) = \tilde b_m$, $\tilde f_m(e_c) = -\tilde c_m$. Since $\gcd(\tilde a_m, \tilde b_m) = 1$, the standard-basis image values $\tilde f_m(\eta \wedge g_i)$ in `CB41` (L120) are $\frac{1}{3}(-\tilde a_m - 2\tilde b_m, 2\tilde a_m + \tilde b_m, \tilde b_m - \tilde a_m)$, whose numerators have gcd $u_{0,m} \in \{1, 3\}$; hence (41.1) holds uniformly in $m$:
   \[
   D_k u_{0,m}^{-1} \mathbb Z_\ell \bar z_m \subset \tilde Q_{m,\ell}^0 \subset G_*^{-1} u_{0,m}^{-1} \mathbb Z_\ell \bar z_m.
   \]
   At any active prime $p \in S_{\mathrm{act}}$, at least two of $(\tilde a_m, \tilde b_m, -\tilde c_m)$ are $p$-adic units; choosing $j$ with $\tilde f_m(e_j) \in \mathbb Z_p^\times$, we have $\bar z_m = \tilde f_m(e_j)^{-1} \bar e_{j,m}$ and $D_k W_p(e_j) \in L_p$, so $D_k G_* \bar W_p(\tilde M_{k,m,p}) \subset p L_{p,m}^{\mathrm{quot}} \subset p L_{p,m}^{\mathrm{mix}}$ uniformly in $m$. At $p \mid a_0 b_0$, the geometric depth of $E_{x_0}$ is $d_p(E_{x_0}) = v_p(a_0 b_0) = 1$ and $p > k + 2$. Since $2 d_p = 2 \le k$, `CB39` (L125) gives linear independence of $X_p, Z_p$ modulo $p L_p$, hence $\operatorname{ord}_{L_p}(X_p) = 0$ and $\operatorname{ord}_{\wedge^2 L_p}(X_p \wedge Z_p) = 0$. In `CB39` (L135), the local kernel generator is $\tilde H_{p,m} = X_p - \tilde u_{p,m} Z_p$ with $v_p(\tilde u_{p,m}) = E_m \ge 1$. Because $Z_p \in L_p$, $\tilde H_{p,m} \equiv X_p \pmod{p L_p}$ is primitive ($\tilde s_{p,m} = 0$), and $\tilde H_{p,m} \wedge Z_p = X_p \wedge Z_p$ gives $b_{p,m}^{\mathrm{quot}} = 0$ by (39.6). Moreover $\eta = g_a + g_b + g_c$ on the fixed curve $E_{x_0}$ has $v_p(\eta) = d'_p(E_{x_0}) = 1$ coprime to $p$, so `CB49` (L31) gives $e_{p,m} = 0$ and $b_{p,m}^{\mathrm{mix}} = 0$. At $q \mid c_0$, $(\tilde a_m, \tilde b_m) \equiv (a_0, b_0) \pmod{c_0^K}$ forces $\tilde u_{q,m} \equiv u_{q,0} \pmod{q^K}$, preserving the local kernel modulo $q^K$.
4. For $i \in \{a, b, c\}$, write $(n_{a,0}, n_{b,0}, n_{c,0}) = (a_0, b_0, c_0)$ and $(\tilde n_{a,m}, \tilde n_{b,m}, \tilde n_{c,m}) = (\tilde a_m, \tilde b_m, \tilde c_m)$. In `CB41` (L135), the $\ell$-adic valuation shift of $F_{i,m}(e_i) = \pm \tilde n_{i,m} \bar z_m$ from $J_{k,i}(E_{x_0})_\ell$ to $\tilde M_{k,m,\ell}$ is $v_\ell(\tilde n_{i,m}) - v_\ell(n_{i,0}) + O(v_\ell(3 D_k G_*))$. Since $n_{i,0} \mid \tilde n_{i,m}$ in $\mathbb Z$ for all $i \in \{a, b, c\}$ (item 1), $v_\ell(\tilde n_{i,m}) - v_\ell(n_{i,0}) \ge 0$ at every prime $\ell$, and at $\infty$ the orthogonal quotient norm satisfies $\|\bar e_{i,m}\|_{\tilde Q_m, \infty} \le \|e_i\|_{B,\infty}$; summing positive logarithms gives (BP1.3). For $i = c$, (BP1.2) ensures $v_p(\tilde c_m) - v_p(c_0) = 0$ at every $p \in S_{\mathrm{act}}$, giving $O_k(1)$ two-sided active-place norm. At $\infty$, since $a_0 < b_0$, $\tilde a_m / \tilde b_m = (a_0 / b_0)^{E_m} \to 0$ and $e_a \ne 0$ in `CB46`'s positive-definite metric on $B_{\mathbb R}$, so $\|\tilde \kappa_m\|_{B,\infty} = \tilde b_m (\|e_a\|_{B,\infty} + o(1))$ and by `CB41` (L146):
   \[
   \|\bar e_{c,m}\|_{\tilde Q_m, \infty} = \frac{\tilde c_m v_B}{\|\tilde \kappa_m\|_{B,\infty}} = \frac{(1 + (a_0/b_0)^{E_m}) v_B}{\|e_a\|_{B,\infty} + o(1)} = \Theta_{k, E_{x_0}}(1).
   \]
5. By the exact metrized lattice sequence $0 \to B_{\mathbb Z} \cap \tilde K_m \to B_{\mathbb Z} \to \tilde Q_m^0 \to 0$ (`CB41` L165–176, `CB50` (50.1)), since $\tilde \kappa_m = \tilde b_m e_a - \tilde a_m e_b$ is primitive in $\mathbb Z e_a \oplus \mathbb Z e_b$ (index $3$ in $B_{\mathbb Z}^{\mathrm{std}}$):
   \[
   \log \operatorname{covol}(\tilde M_{k,m}) = \log R_* + \log \operatorname{covol}(B_{\mathbb Z}) - \log \|\tilde \kappa_m\|_{B,\infty} + O_k(1) = -E_m \log b_0 + O_{k, E_{x_0}}(1),
   \]
   proving (BP1.4). Observe via the product formula on $F_{c,m}$ that $100\%$ of the covolume loss $\log(\tilde c_m / c_0) = E_m \log b_0 + O(1)$ resides in $\sum_{r \notin S_{\mathrm{act}}} \log^+ \|F_{c,m,r}^{-1}\|_r$ at the **inactive good-reduction primes** $r \mid (\tilde c_m / c_0)$. $\square$

---

### 1.2 Corollary BP1b (No-go for single-coefficient-prime $\ell$ relaxed Selmer dual lower bounds)

**Status:** **Refuted / obstruction** (direct structural consequence for `CB52`, `CB57`, `CB60`, and `CB63–64` / `CP-059` Next step #4).

*Choose $(a_0, b_0, c_0)$ in Theorem `BP1` so that every channel $i \in \{a, b, c\}$ contains at least two distinct active primes (for instance $(a_0, b_0, c_0) = (91, 209, 300) = (7\cdot 13,\ 11\cdot 19,\ 2^2\cdot 3\cdot 5^2)$ at $k = 4$, where $S_a = \{7, 13\}$, $S_b = \{11, 19\}$, $S_c = \{2, 3, 5\}$), and fix $\ell \in S_a$ (say $\ell = 7$). Let $S = S_{\mathrm{act}} \cup \{\infty\}$. Then:*

1. *Every pure Galois object of `CB63–64` — $V_\ell = \operatorname{Sym}^k H_\ell(1)$, $T_\ell$, $C_\ell = \operatorname{res}_\ell(\ker R_{\mathrm{off}}) \subset H^1(\mathbb Q_\ell, V_\ell)$, and the finite integral lifting defect $K_2 / \partial(K_1)$ of `CB64` (64.4) — depends only on $(E_{x_0}, k, \ell)$ and is strictly independent of $m$.*
2. *Even if `CB63`'s transversality condition (63.6) holds in the limiting configuration $Z_\ell \notin C_\ell + \operatorname{span}_{\mathbb Q_\ell}(\eta_\ell, X_\ell)$, then for every sufficiently large $m \ge m_0$ there exists an actual integral global relaxed pure-dual class $y^{(m)} \in H^1(G_{\mathbb Q, S}, T_\ell^D)$ (`\mathcal I` of `CB64`) such that:*
   - *$y^{(m)}_\ell$ annihilates the fake marked plane $\tilde P_{\ell, m} = \operatorname{span}(\eta_\ell, \tilde H_{\ell, m})$ at $\ell$;*
   - *the off-$\ell$ reciprocity compensators (`CB52` (52.1)) satisfy all three `CB57` integral conductor constraints with $O_k(1)$ $\ell$-adic cost uniformly in $m$;*
   - *the detecting pairing satisfies $0 \le v_\ell(\langle y^{(m)}_\ell, Z_\ell \rangle_\ell) \le \operatorname{ord}_\ell(\exp(K_2 / \partial K_1)) + O_{k, E_{x_0}}(1)$ uniformly in $m$;*
   *while $\log \operatorname{covol}(\tilde M_{k,m}) = -E_m \log b_0 + O_{k, E_{x_0}}(1) \to -\infty$.*

**Proof.** Fix $\ell \in S_a$ (note $\ell \ge 7 > 3$). On the fixed curve $E_{x_0}$, $S_i \setminus \{\ell\} \ne \emptyset$ for all $i \in \{a, b, c\}$ because $|S_i| \ge 2$. Since $v_\ell(\tilde u_{\ell, m}) = E_m \to \infty$, the plane $\tilde P_{\ell, m} = \operatorname{span}(\eta_\ell, X_\ell - \tilde u_{\ell, m} Z_\ell)$ converges $\ell$-adically in the Grassmannian of $H^1(\mathbb Q_\ell, V_\ell)$ to $P_{\ell, \infty} := \operatorname{span}(\eta_\ell, X_\ell)$. If $Z_\ell \notin C_\ell + P_{\ell, \infty}$, pick a primitive integral functional $\psi_\infty \in (C_\ell + P_{\ell, \infty})^\perp \cap \Lambda_\ell^D$ (`CB63.5`) with $v_\ell(\langle \psi_\infty, Z_\ell \rangle_\ell) = c_\infty < \infty$; by openness of nonvanishing modulo $\ell^{c_\infty + 1}$ in the compact lattice $\Lambda_\ell^D$, for all $m \ge m_0$ we obtain $\psi_m \in (C_\ell + \tilde P_{\ell, m})^\perp \cap \Lambda_\ell^D$ with $v_\ell(\langle \psi_m, Z_\ell \rangle_\ell) = c_\infty$.

In `CB38–39` at $\ell \in S_a$, channel $b$ has $\tilde f_m(e_b) = \tilde b_m \in \mathbb Z_\ell^\times$ ($\gcd(b_0, \ell) = 1$) and $W_\ell(e_b) \equiv \pm (1 - \tilde u_{\ell, m}/2) Z_\ell \pmod{\tilde P_{\ell, m}}$ with $1 - \tilde u_{\ell, m}/2 \in \mathbb Z_\ell^\times$. Pairing $\psi_m$ with $W_\ell(e_b) = \operatorname{res}_\ell(g_c - g_a - \rho_\ell(g_c - g_a)\eta)$ gives $\lambda_m \tilde b_m = \pm (1 - \tilde u_{\ell, m}/2)\langle \psi_m, Z_\ell \rangle_\ell$, so $v_\ell(\lambda_m) = c_\infty$. Now inspect `CB52` (52.1):
\[
\lambda_m \tilde f_{i, m} + \sum_{p \in S_i \setminus \{\ell\}} d'_p \lambda_{p, m} = 0,\qquad \tilde f_{i, m} \in \frac{1}{3}\mathbb Z \subset \mathbb Z_\ell \quad (\ell > 3).
\]
Because $|\tilde f_{i, m}|_\ell \le 1$ in $\mathbb Z_\ell$ for all $m \ge 1$ and $D_k d'_p \in I_p$ is fixed on $E_{x_0}$, scaling $\psi_m$ by the fixed $m$-independent factor $2 D_k \operatorname{lcm}_{p \in S_{\mathrm{act}}}(d'_p)$ produces an integral annihilating tuple in $\mathcal A$ (`CB64` (64.2)), and scaling once more by the fixed finite exponent $\exp(K_2 / \partial K_1)$ lifts it to an actual global integral dual class $y^{(m)} \in H^1(G_{\mathbb Q, S}, T_\ell^D)$ with $m$-uniform $\ell$-adic detecting valuation, despite (BP1.4). $\square$

**Diagnosis for `D/main`:** An $\ell$-adic class $y \in H^1(G_{\mathbb Q, S}, T_\ell^D)$ is non-de-Rham at $\ell$ (`CB60`) and carries no Archimedean metric. Its off-$\ell$ reciprocity scalars $\lambda_{p, m} = -\lambda_m \tilde f_{i, m} / d'_p$ have bounded **$\ell$-adic** size $|\tilde f_{i, m}|_\ell \le 1$ while their **$\mathbb Q$-rational / Archimedean** heights $|\tilde f_{i, m}|_\infty \asymp b_0^{E_m}$ diverge exponentially. Any genuine lower bound must couple the finite primes to $\mathbb Q$ (across all primes or via horizontal de Rham / Kodaira–Spencer data).

---

## BP2. Exact all-place multi-channel and Kodaira–Spencer coupling criteria

**Status:** **Proved here** (exact valuation and differential identities isolating the two mechanisms that eliminate the `BP1` fake-relation family).

### Theorem BP2 (Two-sided all-channel valuation coupling and horizontal Kodaira–Spencer rigidity)

*Let $E_{x_0}$ ($x_0 = a_0 / c_0$) be associated to a primitive positive triple $a_0 + b_0 = c_0$, with geometric collision multiplicities $(m_{p,a}, m_{p,b}, m_{p,c}) := (v_p(a_0), v_p(b_0), v_p(c_0))$ at every prime $p$. For any primitive positive additive triple $(\tilde n_a, \tilde n_b, \tilde n_c) = (\tilde a, \tilde b, \tilde c)$ ($\tilde a + \tilde b = \tilde c$, $\gcd(\tilde a, \tilde b) = 1$) defining the marked quotient $\tilde M_k$ on $E_{x_0}$, define the **all-place multi-channel valuation-depth defect***
\[
\Delta_{\mathrm{val}}(\tilde a, \tilde b, \tilde c; E_{x_0}) := \sum_{p\text{ prime}} \max_{i \in \{a,b,c\}} \big|v_p(\tilde n_i) - m_{p,i}\big| \log p. \tag{BP2.1}
\]
*Then:*

1. **Exact characterization by all-place two-sided channel switching:** *$\Delta_{\mathrm{val}}(\tilde a, \tilde b, \tilde c; E_{x_0}) = 0$ if and only if $(\tilde a, \tilde b, \tilde c) = (a_0, b_0, c_0)$. Moreover, the maximum over $i \in \{a, b, c\}$ of the **two-sided all-finite-place** comparison cost of $F_i : J_{k,i}(E_{x_0}) \to \tilde M_k$ satisfies*
   \[
   \max_{i \in \{a,b,c\}} \sum_{p\text{ prime}} \big(\log^+ \|F_{i,p}\|_p + \log^+ \|F_{i,p}^{-1}\|_p\big) \ge \frac{1}{3}\,\Delta_{\mathrm{val}}(\tilde a, \tilde b, \tilde c; E_{x_0}) - (2\log D_k + 2\log G_* + \log 6). \tag{BP2.2}
   \]
2. **Horizontal Kodaira–Spencer characterization:** *On $\mathbb P^1 \setminus \{0, 1, \infty\}$ with coordinate $x$, define the marked logarithmic vector field*
   \[
   \mathcal K_{(\tilde a, \tilde b)} := \tilde b\, x \partial_x + \tilde a\, (x - 1)\partial_x. \tag{BP2.3}
   \]
   *Evaluating the coefficient of $\partial_x$ at the moduli point $x_0 = a_0 / c_0$ gives $\mathcal K_{(\tilde a, \tilde b)}(x_0) = \frac{\tilde b a_0 - \tilde a b_0}{c_0} \partial_x$, which vanishes **if and only if** $(\tilde a, \tilde b, \tilde c) = (a_0, b_0, c_0)$.*

**Proof.**
1. Since $a_0, b_0, c_0, \tilde a, \tilde b, \tilde c \in \mathbb Z_{>0}$, $\Delta_{\mathrm{val}} = 0 \iff v_p(\tilde n_i) = v_p(n_{i,0})$ for all primes $p$ and all $i \iff (\tilde a, \tilde b, \tilde c) = (a_0, b_0, c_0)$. By `CB41` (L135), at each prime $p$ the two-sided log norm of $F_{i,p}$ is $|v_p(\tilde n_i) - m_{p,i}|\log p$ up to $(2 v_p(D_k) + 2 v_p(G_*))\log p + v_p(6)\log p$. Since $\max_{i} |v_p(\tilde n_i) - m_{p,i}| \le \sum_{i \in \{a,b,c\}} |v_p(\tilde n_i) - m_{p,i}|$, averaging over $i \in \{a, b, c\}$ and taking the maximum yields (BP2.2).
2. At $x_0 = a_0 / c_0$, $x_0 - 1 = -b_0 / c_0$, so $\tilde b x_0 + \tilde a (x_0 - 1) = (\tilde b a_0 - \tilde a b_0)/c_0$. For coprime positive pairs $(a_0, b_0)$ and $(\tilde a, \tilde b)$, $\tilde b a_0 = \tilde a b_0 \iff (\tilde a, \tilde b) = (a_0, b_0) \iff (\tilde a, \tilde b, \tilde c) = (a_0, b_0, c_0)$. $\square$

---

## BP3. Universal modular de Rham polynomials $(P_k, Q_k)$ and three-cusp Wronskian symmetry

**Status:** **Proved here** (exact rational modular polynomial and Rankin–Cohen / logarithmic Wronskian derivation refining `CB19–20`; verified exactly in $\mathbb Q[[T]]$ and $\mathbb Q[x]$ for $k = 4, 6, 8, 10$ in [check_uls_bottlenecks.py](check_uls_bottlenecks.py)).

To couple `CB46`'s arithmetic exterior space $B_k$ to the horizontal Kodaira–Spencer derivative of `BP2.2` without leaving rational algebraic coordinates on $X(2) = \mathbb P^1_x$, we determine the exact polynomial structure and three-cusp Wronskian law of `CB19`'s universal modular de Rham pair $(f_\eta, f_\xi)$ ([12-modular-exterior-detector.md](../grh-comparison/12-modular-exterior-detector.md)).

### Theorem BP3 (Exact rational polynomials $(P_k, Q_k)$ and $S_3$-balanced three-cusp logarithmic Wronskian)

*Let $k \ge 4$ be even, $m = k + 2$, $d = m/2 = k/2 + 1$, and $r_k = 2^{-k-1} - 1$. In the ring of modular forms $M_*(\Gamma(2)) = \mathbb C[A, B]$ generated by $A(\tau) = \theta_2^4(\tau)$ and $B(\tau) = \theta_3^4(\tau)$ with Legendre coordinate $x(\tau) = A(\tau)/B(\tau)$, write `CB19`'s normalized weight-$m$ modular forms as*
\[
f_{\eta, k}(\tau) := E_m(\tau),\qquad f_{\xi, k}(\tau) := \frac{2^{2-m}}{1 - r_k}\Big(E_m(\tau/2) - (1 + 2^{m-1}) E_m(\tau) + 2^{m-1} E_m(2\tau)\Big),
\]
*where $E_m(\tau) = 1 - \frac{2m}{B_m}\sum_{n \ge 1} \sigma_{m-1}(n) q^n$ ($q = e^{2\pi i \tau} = T^2$, $T = e^{\pi i \tau}$). Then:*

1. **Exact rational polynomial representation:** *There exist unique polynomials $P_k(x), Q_k(x) \in \mathbb Q[x]$ of degree $\le d = k/2 + 1$ such that $f_{\eta, k}(\tau) = B(\tau)^d P_k(x(\tau))$ and $f_{\xi, k}(\tau) = B(\tau)^d Q_k(x(\tau))$, with $P_k(0) = 1$ and $Q_k(0) = 0$. Explicitly, for $k = 4$ and $k = 6$:*
   \[
   \begin{aligned}
   P_4(x) &= 1 - \frac{3}{2}x - \frac{3}{2}x^2 + x^3, &\qquad Q_4(x) &= -x + x^2 - x^3,\\
   P_6(x) &= 1 - 2x + 3x^2 - 2x^3 + x^4 = (1 - x + x^2)^2, &\qquad Q_6(x) &= \frac{1}{17}\big(4x - 6x^2 + 36x^3 - 17x^4\big).
   \end{aligned} \tag{BP3.1}
   \]
2. **Degree-$k$ reduced Wronskian and three-cusp residue law:** *Define the reduced rational Wronskian*
   \[
   w_k(x) := P_k(x) Q_k'(x) - Q_k(x) P_k'(x) \in \mathbb Q[x]
   \]
   *so that the logarithmic jet Wronskian is $W_k^{\log}(x) := P_k(x)\,(x(1-x)\partial_x Q_k(x)) - Q_k(x)\,(x(1-x)\partial_x P_k(x)) = x(1-x)\,w_k(x)$. Then $\deg w_k \le k$ (the top degree-$2d - 1 = k + 1$ term cancels identically), and whenever $Q_k'(0) \ne 0$, the three cusp evaluations at $(0, 1, \infty)$ satisfy the exact balanced symmetry*
   \[
   \big(w_k(0),\ w_k(1),\ [x^k]w_k(x)\big) = Q_k'(0) \cdot \Big(1,\ -\frac{1}{2},\ -\frac{1}{2}\Big), \tag{BP3.2}
   \]
   *with $Q_4'(0) = -1$, $Q_6'(0) = 4/17$, $Q_8'(0) = -1/31$, $Q_{10}'(0) = 2/691$. In particular, $W_k^{\log}(x)$ vanishes to **exact order $1$** at all three cusps $x \in \{0, 1, \infty\}$ (in local uniformizers $x$, $1-x$, $1/x$ relative to the weight-$k$ bundle $\mathcal O_{\mathbb P^1}(k)$) on every verified weight.*

**Proof.**
1. Both $E_m(\tau)$ and $f_{\xi, k}(\tau)$ lie in $M_{2d}(\Gamma(2)) = \bigoplus_{j=0}^d \mathbb C A^j B^{d-j}$ (`CB19`, using $\Gamma(2) \subset \Gamma_0(2)$ conjugated by $\tau \mapsto \tau/2$). Since $A(T), B(T), E_m(T^2), f_{\xi,k}(T) \in \mathbb Q[[T]]$ and $A^j B^{d-j} = 16^j T^j + O(T^{j+1})$ is upper-triangular with rational invertible diagonal $16^j$, the unique complex coefficients $(p_j, q_j)$ lie in $\mathbb Q$. Evaluating at $T = 0$ ($x = 0, B(0) = 1$) gives $P_k(0) = f_{\eta,k}(0) = 1$ and $Q_k(0) = f_{\xi,k}(0) = \frac{2^{2-m}}{1-r_k}(1 - (1+2^{m-1}) + 2^{m-1}) = 0$. The explicit polynomials (BP3.1) (and $k = 8, 10$) follow by exact triangular elimination in $\mathbb Q[[T]]$ through $T^{16}$.
2. Differentiating $f_\eta = B^d P_k(x)$ and $f_\xi = B^d Q_k(x)$ via Jacobi's identity $\frac{1}{\pi i}\frac{dx}{d\tau} = x(1-x) B(\tau)$ gives the first Rankin–Cohen bracket
   \[
   [f_{\eta,k}, f_{\xi,k}]_1(\tau) := \frac{1}{2\pi i}\big(f_{\eta,k} f_{\xi,k}' - f_{\xi,k} f_{\eta,k}'\big) = \frac{1}{2} B(\tau)^{2d + 1} x(1-x)\, w_k(x).
   \]
   Since $[f_{\eta,k}, f_{\xi,k}]_1 \in S_{4d+2}(\Gamma(2))$ vanishes at all three cusps of $\Gamma(2)$ and $\Delta_{\Gamma(2)}(\tau) = A B (B - A) = B^3 x(1-x) \in S_6(\Gamma(2))$ has simple zeros at the three cusps, the quotient $[f_{\eta,k}, f_{\xi,k}]_1 / (\frac{1}{2}\Delta_{\Gamma(2)}) = B^{2d-2} w_k(x) = B^k w_k(x)$ lies in $M_{2k}(\Gamma(2))$, forcing $\deg w_k \le k$. Under the $\mathrm{SL}_2(\mathbb Z)$-action on $X(2)$ permuting $\{0, 1, \infty\}$, $f_{\eta,k} = E_m$ is $\mathrm{SL}_2(\mathbb Z)$-invariant while the three $\mathrm{SL}_2(\mathbb Z)$-conjugates of $f_{\xi,k}$ sum to zero (`CB19`: $E_m(\tau/2) + E_m((\tau+1)/2) + 2^m E_m(2\tau) = (1 + 2^{m-1} + \dots)$ after removing the $(1,1,1)$ trace) and $f_{\xi,k}$ is symmetric under the involution exchanging the cusps $1$ and $\infty$ (via $x \mapsto 1/x$). Accounting for the Jacobian orientation reversal of $x(1-x)\partial_x$ between $0$ and $\{1, \infty\}$ forces the cusp-value vector of $B^k w_k(x)$ at $(0, 1, \infty)$ to be invariant under $1 \leftrightarrow \infty$ and traceless, hence proportional to $(1, -1/2, -1/2)$, with first coordinate $w_k(0) = P_k(0) Q_k'(0) - Q_k(0) P_k'(0) = Q_k'(0)$. $\square$

**Constructive role toward [ULS-P1](PROMOTION.md) (`F-001c`):** Theorem `BP3` shows that the logarithmic Wronskian frame $(P_k, Q_k)$ and its Kodaira–Spencer derivative (`BP2.2`) carry nonzero, $S_3$-symmetric unit boundary values $(1, -1/2, -1/2)$ simultaneously at all three cusps $\{0, 1, \infty\}$ (up to the fixed weight scalar $Q_k'(0)$). Pairing this horizontal 2-jet frame with prime-selectable local channel choices $\xi_p \in \{a, b, c\}$ (`ULS2a`) defines the candidate multi-channel comparison for `F-001c` designed to charge $\Delta_{\mathrm{val}}(\tilde a, \tilde b, \tilde c; E_x)$ across all finite primes without relying on single-prime $\ell$-adic Selmer duals.
