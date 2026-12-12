# IR39 — A prismatic trace bound for a ramified binomial equation

**BN-03/04.** The individual generic branches used in [IR35](37-branch-periods.md) can be forgotten when one asks for a lift of a single cohomology class. We give an obstruction test that retains only their **sum**. Its local input below is a theorem on ordinary absolute syntomic cohomology, independent of any proposed logarithmic support comparison.

## 1. Statement

Let $p\ge5$ be prime. Normalize $\operatorname{ord}(p)=1$. Let $O$ be the integers in a finite totally ramified extension of $\mathbb Q_p$ of index $e$ divisible by $p$. Take a uniformizer $\pi$, a primitive $p$-th root $\zeta\in O$ and $2\le i\le p$. Let $z\in O$ have $\operatorname{ord}(z)\ge i/p$. Set

$$
 Q=O[Z]/(Z^p-z^p),\qquad
 g_k:Q\to O,\qquad Z\mapsto z_k=z\zeta^k\qquad(0\le k<p).
$$

**Theorem IR39.1.** If the complete valued extension $L'$ contains compatible systems of all $p$-power roots of $\pi$ and of every $z_k$, the composite

$$
 H^1_{\rm syn}(Q,\mathbb F_p(i))
   \xrightarrow{\sum g_k^*} H^1_{\rm syn}(O,\mathbb F_p(i))
   \longrightarrow H^1_{\rm syn}(O_{L'},\mathbb F_p(i))
 \tag{1}
$$

is zero. Hence the generic étale image there vanishes. The weight $i=p$ is included.

We test an absolute class on three relative presentations. Two copies of the input must agree on an overlap. One coefficient of this agreement gives a strict extra divisibility. It is needed at the exact valuation $i/p$. Only after this step do we sum the $p$ actual substitutions. For use as an obstruction one must exhibit a prescribed class surviving the extension $L'$. This is a separate arithmetic requirement.

## 2. Presentations and orientation

The inputs on relative syntomic cohomology are the following results of Antieau, Krause and Nikolaus.

* [AKN, *Prismatic cohomology relative to δ-rings*](https://arxiv.org/abs/2310.12770v2), Theorem 1.2(2), (3), (8), Corollary 6.11, Definition 7.8 and Remark 7.9 give functorial relative syntomic fibers for bounded $\delta$-pairs, relative comparison over a prism, absolute comparison over $\mathbb Z_p$ and invariance under relatively perfect changes of the $\delta$-base.
* [AKN, *On the K-theory of $\mathbb Z/p^n$*](https://arxiv.org/abs/2405.04329v1), Construction 3.21, Lemmas 3.24, 3.26 and Proposition 3.30 give the relative quotient presentations below. We use Lemma 4.14 and the example following it for the orientation, and Definition 4.23 and Proposition 4.24 for its naturality and the divided map on the Frobenius twist.

Scale the Eisenstein equation $d(T)$ of $\pi$ so $d(0)=p$. Modulo $p$ one has $d=\gamma T^e$ with $\gamma\in\mathbb F_p^\times$. Put

$$
                 a=ie/p,\qquad C=ipe/(p-1).
$$

The zero case $z=0$ in (1) is immediate. Otherwise take polynomials $P(T)=T^a U(T)$ and $W(T)$ over $\mathbb Z_p$ representing $z,\zeta$ respectively. Use the power basis for $z/\pi^a$ and for $\zeta$, taking $\deg W<e$. Thus $W-1$ modulo $p$ has $T$-order $e/(p-1)$. Write $P_k=P W^k$.

Use the following three pairs. Each $\delta$-base is a power series ring over $\mathbb Z_p$ with Frobenius sending every variable to its $p$-th power. Each equation column lists the relations in addition to $d$.

$$
\begin{array}{c|c|c}
 R & A & \text{relations}\\ \hline
 Q & A_Z=\mathbb Z_p[[T,Z]] & J=Z^p-P^p\\
 Q & A_{ZZ'}=\mathbb Z_p[[T,Z,Z']] & J,\ f=Z'-Z\\
 O & A_Y=\mathbb Z_p[[T,Y_0,\ldots,Y_{p-1}]] & f_k=Y_k-P_k
\end{array}
$$

These are bounded prisms on $(d)$, complete for $(p,d)$, with the same Breuil–Kisin orientation pulled back from $\mathbb Z_p[[T]]$. Regularity modulo $d$ follows by monic division for $J$ and by elimination of the extra variables in the linear equations. The same holds after reduction modulo $p$. The quotients are the indicated $p$-flat rings by completeness, since the substituted elements are topologically nilpotent. The two $\delta$-pair maps from the first presentation to the second send $Z$ to $Z$ and $Z'$ and induce the identity on $Q$. An absolute source class projects to the **same class** by these two maps. The $p$ maps from the first to the third send $Z$ to $Y_k$ and induce $g_k$. In particular no $\delta$-map sending $Z$ directly to $P_k(T)$ is required.

## 3. Weights in the relative calculation

For each pair let $D$ denote Nygaard-completed Frobenius-twisted relative prismatic cohomology reduced modulo $p$, and $N^m$ the filtration step of level at least $m$. In these regular quotient presentations the completed terms and their finite Nygaard quotients are discrete and $p$-torsion-free before reduction. Indeed the graded pieces are free over the $p$-flat quotient $R$ by Proposition 3.30, and the finite quotients form a surjective tower. Thus we can work in ordinary rings and submodules after reduction. By Proposition 4.24 the relative degree-one group in weight $i$ is

$$
     \operatorname{coker}\big(\mathrm{can}-\varphi_i:N^iD\longrightarrow D\big),
 \tag{2}
$$

where the divided map on this twist is Frobenius divided by $\varphi(d)^i$ before reduction.

For any additional equation $\rho$, the generator $f_{0,\rho}=\rho$ has level one, and $f_{j,\rho}$ has level $p^j$. On the grades take monomials in $d$ and the $f_{j,\rho}$, with each exponent on the latter strictly below $p$, over $R/p$. Lift the coefficient basis by $T^t Z^l$ for $Q$ and $T^t$ for $O$, with $0\le t<e$, $0\le l<p$. The resulting monomials below level $m$ form a prime-field basis of $D/N^m$, by induction on the grades. We can combine the powers of $d$ with $T$ after reduction, each full block of $e$ contributing one level.

It suffices to compute (2) modulo $N^{p+2}$. For $m\ge p+2$ one has $\varphi_i(N^m)\subset N^{p(m-i)}$ since $\varphi_i=\varphi(d)^{m-i}\varphi_m$ on that step and $\varphi(d)=d^p$ modulo $p$. The new level is strictly greater than $m$. Completeness gives invertibility of $1-\varphi_i$ on this tail by geometric series. In the finite quotient all $f_{j,\rho}$ with $j\ge2$ disappear.

For the proof only, assign an additional weight to each monomial by adding the following weights on factors.

$$
 w(T)=1,\quad w(Z)=w(Z')=w(Y_k)=w(f)=w(f_k)=a,
 \qquad w(J)=pa=ie,\qquad w(f_{1,\rho})=p w(\rho).
$$

Thus $w(d)=e$. On a sum take the minimum over nonzero basis terms. We work **through** weight $C$, retaining equality. The following verifications justify the estimates after every reduction.

The two cited structure lemmas give, modulo $p$,

$$
 \varphi_1(\rho)=\lambda_0 f_{1,\rho}+R'_0,\qquad
 R'_0=\delta(\rho)/\delta(d),\qquad \lambda_0=-1/\delta(d),\qquad
 \rho^p=d^p\varphi_1(\rho).
 \tag{3}
$$

Here $\delta(x)=(\varphi(x)-x^p)/p$ on the coefficient power series ring. The series $\delta(d)$ is a unit. Each integral monomial of the chosen lifts has at least its assigned weight, so applying $\delta$ on this coefficient ring multiplies the lower weight bound by $p$. In particular $w(\varphi_1(\rho))\ge p w(\rho)$. For $f=Z'-Z$ the second summand of (3) is explicitly

$$
           \frac1{\delta(d)}
             \sum_{b=1}^{p-1}\frac{\binom p b}{p}\,Z^{p-b} f^b .
 \tag{4}
$$

For $f_k$ use $P_k$ in place of $Z$ and add $(P_k^p-\varphi(P_k))/(p\delta(d))$, also of weight at least $pa$. For $J$ the estimate is $p^2a$. Further $\varphi_p(f_{1,\rho})$ has weight at least $p^2w(\rho)$. Indeed modulo the cutoff on levels, its $f_{2,\rho}$ term has disappeared. The rest is

$$
       \frac{\delta(R'_0)+w_1(\lambda_0 f_{1,\rho},R'_0)}
                      {1-\delta(d^p\lambda_0)}
$$

with $w_1$ integral homogeneous of degree $p$, and the displayed denominator a unit by evaluation at $T=0$. No assertion about preservation of Nygaard levels by an unrestricted $\delta$ on the twist is needed.

The substitutions cannot decrease these lower bounds when reduced to the basis. The replacement $Z^p=J+P^p$ preserves the bound. Formula (3) replaces a $p$-th power of a level-one equation by terms of weight at least $pe+p w(\rho)$. These terms already carry $d^p$, so a second such reduction is zero modulo $N^{p+2}$. Two level-$p$ factors are also zero there. This verifies multiplicativity of lower weight bounds. On a basis term of level $m\ge i$, weight $w$ and displayed $d$-exponent $b$ after collecting the $T$ powers, the image under $\varphi_i$ has weight at least

$$
                         p\big(w-be+(m-i)e\big)\ \ge\ p(w-ie).
 \tag{5}
$$

Indeed $\varphi_1(d)=1$, every other factor under the level-$m$ divided map multiplies its weight bound by $p$, and we then multiply by $\varphi(d)^{m-i}$. Above $C$, the last bound strictly increases the weight.

In the **target**, every monomial of weight $>C$ belongs to $N^i$. The weights per level of the equation generators are at most $e$, and the residual $T$ power contributes less than $e$. Thus by (5) all those terms vanish in (2) by finite iteration. In the **source** choose a representative without $f_{1,J}$. That generator belongs to $N^p$ and its divided image at level $p$ is zero in the finite quotient, since its weight lower bound $p^2 i e$ exceeds $(p+1)ie+(p-1)a+e$, an upper bound on the weights of the basis there. The same holds for multiples by the divided map formula. The source representative is therefore polynomial in $T,Z,J$. The substitutions from §2 preserve lower weight bounds on these polynomials. For example $J$ goes to $J+f^p$ on the overlap, or to $f_k^p+P_k^p-P^p$ in the target. We need no vanishing of arbitrary large-weight terms in the source cokernel.

## 4. The constraint from the overlap

Retain the source polynomial through weight $C$, writing it as

$$
 h(T,Z)=\sum_{l=0}^{p-1}h_l(T) Z^l
                  +J\sum_{l=0}^{p-1}b_l(T) Z^l .
$$

Indeed $2ie>C$. Write $\operatorname{ord}_T0=+\infty$. We claim that the **retained** coefficients satisfy

$$
 \operatorname{ord}_T h_l\ge(i-1)e\quad(1\le l<p),\qquad
 \operatorname{ord}_T h_1>(i-1)e+\frac{ie}{p(p-1)} .
 \tag{6}
$$

The difference in the second presentation under substitution of $Z+f$ and $Z$ lies in the image of $\mathrm{can}-\varphi_i$. Terms discarded above $C$ cannot enter this comparison through $C$, by §3. Since $f^p$ has weight at least $pe+ie>C$, the element $J$ is unchanged at this precision. The coefficient of $f$ with no $J$ or higher generator in the difference is

$$
                  \sum_{l=1}^{p-1}l h_l(T)Z^{l-1}.
$$

In the image of inclusion on $N^i$ the same coefficients have $T$-order at least $(i-1)e$ by the basis description. In the image of $\varphi_i$ the only possible contribution to this coefficient comes from an input

$$
                  d^{i-1} f G(T),\qquad \deg G<e .
$$

It contributes $G(T)^p Z^{p-1}/\delta(d)$ by (3) and (4). To see the exhaustiveness, a term free of $f$ and its higher generator has Frobenius image independent of $f$. A level-$p$ generator already has divided image of weight at least $p^2a>C$. With an $f$ factor, a further $J$ or $f$ raises the divided weight bound to at least $2pa>C$. A single $f$ with an extra $Z$ in the coefficient also costs at least $2pa$, while increasing the level above $i$ adds at least $pe$. These estimates survive reduction to the basis.

The derivative of the representative has no $Z^{p-1}$ term. The inclusion term with $Z^{p-1} f$ has weight at least $(2i-1)e>C$. Hence

$$
                       p\operatorname{ord}_T G + ie > C .
$$

Here $\delta(d)$ is a unit. The coefficient tested really occurs in the basis through $C$. A single $f$ with the other factors $T^u Z^l$ of total weight at most $C$ has level at most $p+1$, since $u\le C-a=ie+ie/(p(p-1))<(i+1)e$. Thus no term needed for this comparison was lost at level $p+2$. The terms with $Z^{l-1}$ for $1\le l<p$ now come only from the inclusion, proving the first assertion of (6). In particular $h_1$ below $T$-exponent $ie$ agrees with $\gamma^{i-1} T^{(i-1)e} G$ there. The strict estimate on $G$ gives the second assertion.

## 5. The sum and the return to absolute cohomology

In the target presentation the images of $J$ have weight at least $C$, since

$$
 f_k^p+P_k^p-P^p=f_k^p+P^p(W^{pk}-1).
$$

The first term has weight at least $pe+ie$, and the second at least $ie+pe/(p-1)\ge C$. The **sum** has weight strictly greater than $C$, by

$$
             \sum_{k=0}^{p-1}W^{pk}=(W^p-1)^{p-1}
$$

in characteristic $p$, of weight at least $pe$. Hence all terms involving $J$ disappear from the sum through $C$, including the equality case $i=p$. The term constant in $Z$ cancels modulo $p$.

Expand $h_l(T)(P_k+f_k)^l$ for $l\ge1$. The sum of the terms free of $f_k$ is

$$
                 h_l(T)P^l (W^l-1)^{p-1},
$$

of weight at least $\operatorname{ord}_T h_l+la+e$. This is greater than $C$ for $l\ge2$ by (6), and for $l=1$ by its strict estimate. Each remaining term has factor $f_k^b$, $1\le b\le l$, and coefficient of order at least $\operatorname{ord}_T h_l+(l-b)a$. It belongs to $N^i$ since this order is at least $(i-1)e$. By (5) its divided image has weight at least

$$
                  p\big(\operatorname{ord}_T h_l+la-(i-b)e\big).
$$

This is at least $2ie>C$ for $l\ge2$. For $l=b=1$ it is strictly greater than $C$ by (6). Replacing those terms by their divided images therefore leaves only terms of weight above $C$, zero in the target cokernel. This proves relative vanishing.

Finally let

$$
                    A_\infty=\left(\varinjlim_{\varphi} A_Y\right)^\wedge_p .
$$

The colimit is $p$-flat and so is its completion. The reduction is the perfection of the characteristic-$p$ power series ring, so this is a perfect $\delta$-ring. Evaluating $T,Y_k$ at the chosen roots of $\pi,z_k$ of order $p^j$ at stage $j$ gives compatible maps to $O_{L'}$ by the Frobenius transition. At each stage the substituted elements are topologically nilpotent. Thus we have a map of $\delta$-pairs from the target presentation to $(A_\infty,O_{L'})$. By the first reference in §2 the comparison from absolute syntomic cohomology of $O_{L'}$ to the relative theory over $A_\infty$ is an equivalence. Here relative perfection is used for $\mathbb Z_p\to A_\infty$. Functoriality of the unoriented relative fibers therefore proves (1).

The argument only uses agreement on one overlap as a necessary condition on an absolute source class. It requires neither injectivity of the intermediate projection over $A_Y$ nor a reconstruction of the absolute source by the overlap. See [CP-IR39](../../checkpoints/CP-IR39-prismatic-trace.md) for the precise scope.
