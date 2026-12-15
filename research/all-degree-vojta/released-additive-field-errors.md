# Vojta before the last majorization

Main/D · D-017 / I-004 · F0.1, F0.5d and F0.6 · 15 December 2026. [CP-099](../../checkpoints/CP-099-parity-powers-and-field-errors.md) · [conditional IR dossier](README.md).

**Status.** The deductions here take two precise intermediate bounds of Alpöge, Anonymous and Claude as external inputs. We read the pinned [project-06 source](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src) and the statement conversions. [CP096](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md) records the mirror and verification limits. No independent proof of those inputs, authentication of the unpacked mirror, kernel replay or priority claim. In particular the following stronger error estimates are mathematical corollaries of intermediate formulas. They are not additional statements reported as kernel checked.

## 1. CP099-V1. An additive field error with one exceptional set

For the precise domain use the [public definitions](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/VojtaConjecture.lean) and [conversions](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/VojtaConjectureDefinitions.lean). Fix a number field $k$, a smooth proper integral variety over it, a canonical divisor $K$, an effective normal-crossings divisor $D$ in the stated local sense, a big divisor $A$ and one valid `Data` presentation $\Delta$ of size $g$. Take the specified Weil functions and a common positive integer $N$ satisfying the three `HasModulus` conditions at $G(g)!$. They are the first three parts of `IsModulus`. For $0<\epsilon\le1$ the remaining part is vacuous. Existence for legitimate inputs is supplied separately by the released result. Use
$$
 \begin{aligned}
 d&=[F:\mathbf Q],\qquad \delta_F=d^{-1}\log|\operatorname{disc} F|,\qquad
 S_k=\frac1{[k:\mathbf Q]}\sum_{v\in S,\ v\ \mathrm{finite}}\log Nv,\\
 G(g)&=\operatorname{tower}_5(10^{16}(g+1)^5),\\
 T(g,j)&=\operatorname{tower}_3\left((j+2)^{\,2^{2\cdot10^{15}(g+1)^5}}\right),\\
 B_j&=T(g,j),\qquad E_j=\max(G(g), B_j).
 \end{aligned}
$$
Here $\operatorname{tower}_0(x)=x$ and $\operatorname{tower}_{h+1}(x)=2^{\operatorname{tower}_h(x)}$. All logs are natural. Divide the source local height sums and truncated count by the absolute degree in total. In particular $N^{(1)}_S$ in this section denotes the actual source sum of $\min(l_D(w),\log Nw)$ outside places over $S$, with the second argument zero at infinity. Arbitrary local heights can give negative summands. We do not silently replace this convention by a geometric contact count.

For every integer $j\ge0$, all finite extensions $F/k$, every finite omitted set $S$ of places of $k$ and every point outside $\Delta.\mathrm{exceptional}(E_j)$,
$$
 \boxed{\quad h_K+h_D\le N^{(1)}_S+\frac{h_A}{j+1}
       + B_j\big((1+\log d)^{B_j}+\delta_F\big)+8\log N+S_k .\quad}        \tag{V1}
$$
For the **same** data, outside the possibly larger cut with parameter $\max(G(g),T(g+d,j))$, the field term can instead be
$$
 \delta_F+\frac{T(g+d,j)}{d}.                                         \tag{V2}
$$
A degree ceiling gives a common cut here by monotonicity. One may take the smaller error wherever both cuts are avoided.

**Proof and dependency check.** The critical common type is [M95354 `w534514`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/P/M95354.lean#L25-L41). Its first two alternatives are bounded polynomial relations at the point. The third is a height inequality with an error divided by $[F:k]$, and a local term multiplied by $[k:\mathbf Q]$. Instantiate it with

- [M45611 `w620065`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/P/M45611.lean) using second cutoff $B_j$ and numerator $B_j(d(1+\log d)^{B_j}+\log|\operatorname{disc} F|)$.
- [M23771 `w571057`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/P/M23771.lean) using cutoff $T(g+d,j)$ and numerator $\log|\operatorname{disc} F|+T(g+d,j)$.

[M11458 `w436141`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/P/M11458.lean#L155-L164) gives chart membership and removes both polynomial alternatives on the asserted open set. Apply the remaining estimate **first at the empty omitted set** with auxiliary integer $R=1$. Its nonunit test is vacuous. Divide by $[k:\mathbf Q]$. The two successive degree divisions give $d$, and the remaining local term is $8\log N$. To omit places now, the finite contribution over $v$ lost from the count is at most
$$
 \frac1d\sum_{w\mid v}\log Nw=\frac{\log Nv}{d}\sum_{w\mid v} f_{w/v}
 \le \frac{\log Nv}{[k:\mathbf Q]} .
$$
At archimedean places the contribution removed is nonpositive. For clarity the finite-support condition of the source sums is essential here. For a fixed point off the supports choose a Weil chart at its image. Outside finitely many places all finitely many coordinate values are integral, the local equation value is a unit, and the bound in the Weil condition at input 1 is 1 in multiplicative units. Thus the local height vanishes there. This justifies subtracting the finite omitted set from the source sum. The estimates follow.

The source itself goes from the additive numerator to a convenient coarser all-degree form via [`w063107/w844133`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/P/M11458.lean#L242-L285). Its public all-degree error is
$$
 2^B(B+\mathrm{weilTerm}(S,\epsilon,N))(\log(2d))^B(1+\delta_F).
$$
Formula (V1) keeps the discriminant linear with a coefficient independent of $d$ and the local term additive. The fixed-degree version keeps the division by $d$ in the tower term. The [final wrapper](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-06/src/Statements/VojtaConjectureProved.lean) uses `w681323` and `w334699` through `w873921.iff`. The argument here deliberately stops earlier.

**Continuous tolerances without a sign assumption on the height.** Let $0<\epsilon\le1$, $j_-=\lfloor\epsilon^{-1}\rfloor-1$, $j_+=\lceil\epsilon^{-1}\rceil-1$. If they are equal use just that index. Otherwise write $\epsilon=\theta/(j_-+1)+(1-\theta)/(j_++1)$, $0<\theta<1$. On the larger cut take the same convex combination of the bounds. This gives exactly $\epsilon h_A$ and the interpolated field costs, including for negative $h_A$. At $\epsilon=1/m$ this uses $j=m-1$ in place of the public $\lfloor\epsilon^{-1}\rfloor=m$. The cut is fixed before $F,S$ and the Weil functions in (V1). For $\epsilon>1$ one may instead use $j=0$ and the additional lower-height clause of `IsModulus`, paying $(\epsilon-1)\log N$. In the projective example below $h_A\ge0$.

## 2. CP099-V2. An explicit projective input and a single equation

Take $k=\mathbf Q$, $V=\mathbf P^n$, $n\ge1$. Let the nonzero primitive homogeneous integer form $f$ of degree $r\ge1$ define a reduced divisor $D$ satisfying the source normal-crossings condition. Examples include products of rational hyperplanes in general position and squarefree binary forms. Use $A=(X_0=0)$ and $K=-(n+1)A$. Fix
$$
 g=\max\{2n,n+1,r+1,\lceil\log_2(1+\|f\|_1)\rceil\},\quad
 M=G(g)!,\qquad N=M^{\max(n+1,r)} .
$$
The integer ceiling here may be found by binary length. We verify the presentation and modulus, both of which enter (V1).

1. Use the $n+1$ standard charts with the $n$ ratios $X_j/X_i$ for $j\ne i$, and $\tau=(X_1/X_0,\dots,X_n/X_0)$ from chart zero. These are nonzero rational functions generating each affine coordinate ring in the corresponding chart, and $\tau$ is an independent generating set of the function field. In the source $q+s=2n$. Take $m=1$ and sections $1,\tau_1,\ldots,\tau_n$. The latter ratios witness bigness, also immediate from the dimensions of homogeneous polynomials. The form $d\tau_1\wedge\cdots\wedge d\tau_n$ has divisor $K$ by the coordinate Jacobian, with coefficient $\phi=1$ in this presentation.
2. With $\tau_0=1$, the equations in chart $i$ for $K,D,A$ are $\tau_i^{n+1},f(1,\tau)/\tau_i^r,1/\tau_i$. Clearing denominators gives nonzero integer relations in an extra unknown $Y$, of degree at most $g$ and coefficient sum at most $2^g$. For instance use $Y\tau_i^r-f(1,\tau)$. The coordinate ratios use $Y\tau_i-\tau_j$ and 1 uses $Y-1$. Each equation represents the correct divisor on that chart, and overlap ratios are units. This verifies `Data`.
3. For a homogeneous equation $F_0$ of degree $s$ use local height $s\log\max_j |X_j|_w-\log |F_0(X)|_w$ off its support, with the source norms, including squared moduli at complex places. Use $F_0=f$ for $D$, $X_0$ for $A$, and $-(n+1)$ times the latter height for $K$. Values on the respective supports may be assigned arbitrarily. Adding log norm of the chart equation gives $s\log\max_j |X_j/X_i|_w$ with the signed degree. A chart bound by $\mathrm{bound}_w(M)$ gives a discrepancy at most $\log\mathrm{bound}_w(N)$. This calculation for every positive integer chart bound verifies the Weil condition as well. The global heights are the signed degrees times the usual absolute projective height $h$ by the product formula. At finite places the truncated term is exactly one $\log Nw$ for contact with $f=0$ after local primitive scaling. At infinity it is at most zero and can be dropped.

Write $N^{\mathrm{fin}}_S(f,x;F)$ for that normalized finite count. Then
$$
 (r-n-1-1/(j+1))h(x)
 \le N^{\mathrm{fin}}_S(f,x;F)+B_j((1+\log d)^{B_j}+\delta_F)+8\log N+S_{\mathbf Q}.
                                                                    \tag{V3}
$$
One explicit homogeneous exceptional equation is the product
$$
 f(X)\left(\prod_{i=0}^n X_i\right)
 \prod_{\substack{0\ne H\in\mathbf Z[T_1,\dots,T_n]\\
                  \deg H\le E_j,\ \|H\|_1\le 2^{E_j}}} H^{\mathrm{hom}}(X).
$$
Indeed on the complement of the coordinate hyperplanes and $D$ the section 1 is a unit and the only remaining excluded points are zeros of the indicated polynomials in $\tau$. The product is finite and nonzero. Its degree is at most
$$
 r+n+1+E_j(2^{E_j+1}+1)^{\binom{n+E_j}{n}} .
$$
This gives a terminating symbolic construction for these inputs. It does not require enumeration of extensions or proof search. Expanding these integers or the equation is not practical. For (V2) replace $E_j$ by its degree-dependent counterpart.

**No auxiliary exceptional set on the line.** For $n=1$, any finite nonzero excluded affine root $\alpha$ of an $H$ as above satisfies $h(\alpha)\le E_j\log 2$. Indeed at every finite place where $|\alpha|_w>1$ compare the leading term with the others to obtain $|\alpha|_w\le |a_{\deg H}|_w^{-1}$. At infinity use the ordinary absolute value before applying the archimedean multiplicity, obtaining the same bound times $\|H\|_1$. At $|\alpha|_w\le1$ the corresponding majorant of $\max(1,|\alpha|_w)$ is still valid. Sum by the product formula. The two coordinate points have height zero. Thus for **all** $x\notin D$ replace the error after the count in (V3) by its maximum with
$$
 \max(0,r-2-1/(j+1))\,E_j\log2 .                                    \tag{V4}
$$
This covers arbitrary squarefree binary forms, arbitrary number fields, and points presented over nonminimal fields. At a general tolerance in $(0,1]$ interpolate the two resulting bounds. Use the corresponding larger parameter for (V2). For $r=3$ there are much better specialized constants in the released abc formulas. No such removal for arbitrary varieties is inferred.

## 3. CP099-V3. Descent of the field charge to the point field

For these projective presentations, let $E\subset F$ contain the point, in particular take the field generated by its coordinate ratios. Put $d_E=[E:\mathbf Q]$. Let $T$ be the contact primes in $E$ outside the omitted set. Define
$$
 \mathcal R_T(F/E)=\frac{1}{d}\sum_{v\in T}\sum_{w\mid v}
                    (e_{w/v}-1) f_{w/v}\log Nv .
$$
Here $e,f$ denote local ramification and residue degrees. The count satisfies the equality and inequality
$$
 N^{\mathrm{fin}}_S(f,x;E)=N^{\mathrm{fin}}_S(f,x;F)+\mathcal R_T(F/E),
 \qquad 0\le\mathcal R_T(F/E)\le\delta_F-\delta_E.                      \tag{V5}
$$
Indeed, a primitive coordinate tuple at $v$ remains primitive at $w$, and positive valuation is preserved precisely. Use $\sum_{w\mid v} e_{w/v}f_{w/v}=[F:E]$. To verify the last bound locally, reduce the relative trace pairing on the integral algebra modulo $v$. Its radical contains the nilradical, since multiplication by any element of that ideal has nilpotent product with every multiplication operator, hence trace zero. The residue algebra has dimension $\sum e f$ and its reduced quotient dimension $\sum f$. Thus at least $\sum (e-1)f$ Smith exponents are positive. Take norms of the relative discriminant and use discriminant transitivity. Equivalently, on each local integral basis the absolute trace matrix factors through the relative trace matrix and a copy of the ground trace pairing per basis element, giving $|\Delta_F|=|\Delta_E|^{[F:E]}N_{E/\mathbf Q}\mathfrak d_{F/E}$ for the relative discriminant ideal $\mathfrak d$.

Apply (V3) over $E$. Heights are absolute, and the same rational exceptional equation tests the point. In (V3) over $F$ one may consequently replace the field term by
$$
 B_j((1+\log d_E)^{B_j}+\delta_E)+\mathcal R_T(F/E)
 \ \le\ B_j(1+\log d_E)^{B_j}+\delta_F+(B_j-1)\delta_E.                \tag{V6}
$$
The exact correction vanishes when the extension is unramified at all counted contacts. This is coefficient one on the **additional** discriminant, with the original coefficient at the point field. For (V2) the corresponding field term is at most $\delta_F+T(g+d_E,j)/d_E$ on the appropriate cut. For (V4) apply the maximum over $E$ before adding $\mathcal R_T$. This descent uses the concrete finite contact count.

### Descent also holds without functorial Weil functions

**Selection argument.** In fact the same upper bound in (V6) holds in (V1) for **every** input there, with the original heights and count over $F$. Assume $k\subseteq E\subseteq F$ and the point descends to $E$ (the residue field of its image suffices, via the given embedding in $F$). The underlying scheme point and hence the exceptional test are unchanged. At a finite place $w$ over $v$ of $E$ put $c_w=\log Nw$, and write $l_w=l_D(F,P,w)$. The exact correction for the argument is
$$
 \mathcal L_S=\frac1d \sum_{\substack{w\ \mathrm{finite}\\ w\ \mathrm{outside}\ S}}
  \left(\min(l_w,e_{w/v}c_w)-\min(l_w,c_w)\right),
 \qquad 0\le \mathcal L_S\le\delta_F-\delta_E.                         \tag{V7}
$$
This specializes to $\mathcal R_T$ for the projective counts above. For (V1) use the field term of $E$ plus $\mathcal L_S$. For (V2) use the cutoff for $E$ and the field term $\delta_E+T(g+d_E,j)/d_E+\mathcal L_S$. There is no new modulus or enlargement of the uniform exceptional set.

Here the quantifiers in M95354 matter. After the alternatives are removed it requires **only** the three chart modulus predicates at the stated input, even for the local heights we are about to modify. Let $n_w=[F_w:E_v]$ including the archimedean multiplicities, so $\sum_{w\mid v}n_w=[F:E]$. For each $v$ select one extension $w$. At the point over $E$, use the three values
$$
                     l_B(F,P,w)/n_w,\qquad B=K,D,A,
$$
at $v$. Elsewhere leave the original local functions unchanged. For the selected point, chart coordinates and local equations evaluate compatibly under $E\to F$, and the norm of an $E$-value at $w$ is its norm at $v$ raised to $n_w$. The same identity holds for the integer bounds. Every active chart inequality at $v$ thus follows by division by $n_w$ from the one at $w$. The modified functions have finite support at the point since the three originals do there. The proof of (V1) and (V2) now works over $E$ for **every** such selection. This use of the intermediate theorem avoids any assumption that the Weil functions themselves commute with extension.

Average the inequalities, selecting $w$ with probability $n_w/[F:E]$ at each $v$. Only finitely many places have nonzero contributions for any choice. Each normalized height becomes precisely its original value over $F$. The cap at infinity is zero. At finite places the new averaged truncated summands, after normalization by $d$, have numerator
$$
 n_w\min(l_w/n_w,\log Nv)=\min(l_w,e_{w/v}c_w).
$$
This proves the formula. Its upper bound follows from (V5)'s trace argument at *all* primes since each difference is bounded by $(e_{w/v}-1)c_w$. Only ramification at a place with $l_w>c_w$ can contribute. Taking the minimum of the resulting estimates over applicable point fields and the two intermediate bounds is legitimate. In particular this descends the degree dependence even for height systems which differ on different presentations of the same point. The additional discriminant cost cannot in general be lowered for the count change alone. A tamely totally ramified local extension at an integral contact attains the local discriminant cost, for example $F=\mathbf Q(\sqrt5)$ at 5, $f=X_1$, $x=[1:5]$ over $\mathbf Q$, with empty omitted set. Here the count falls by $(\log5)/2=\delta_F-\delta_{\mathbf Q}$, using the integral basis $1,(1+\sqrt5)/2$. This example concerns the count identity only. [Exact tests](../../computations/CP-099/check.py) check the cap calculation with signed heights, partial truncation and full loss.

## 4. CP099-V4. A modulus and exceptional equation from finite chart data

Here is a wider effective class. Start with **valid** `Data`, given over a computable number field, explicit finite affine presentations on the specified coordinates and the following presentations of the three local heights. For each divisor $B$ and chart equation $b_i$ assume
$$
 l_B+\log|b_i|_w=\log\max_j |p^+_{ij}(t_i)|_w-\log\max_j |p^-_{ij}(t_i)|_w ,
$$
where each family of polynomials generates the unit ideal on that chart, and the ratios give consistent heights on overlaps. For example take a difference of two globally generated line bundles with finite generating sections, in local frames whose quotient is the chosen divisor frame. On overlaps the two maxima scale by the absolute values of the transition factors and their ratio scales by $|b_i/b_{i'}|_w$. Values on the support are irrelevant.

Find polynomial witnesses $\sum_j q_{ij}^\pm p_{ij}^\pm=1$ modulo the chart equations. Search by increasing degree for the witnesses and ideal multipliers, solving linear systems over $k$. The unit-ideal assumption ensures termination. Choose $L$ bounding the degrees of the $p,q$. Take an integer $C\ge1$ simultaneously clearing all coefficients into $\mathcal O_k$ and bounding the sums of absolute coefficients for each family of $p$ or $q$ at each embedding. Use multiples of a common denominator and certified rational upper bounds, so no equality test at a real threshold is needed. With $M=G(g)!$ one may take
$$
                          N=C^2 M^{2L}.                              \tag{V8}
$$
Indeed, when each coordinate is bounded by $\mathrm{bound}_w(M)$, each maximum is at most $\mathrm{bound}_w(C M^L)$. At finite places this follows by integrality after clearing denominators. At infinity use the ordinary absolute value first, then raise to the archimedean multiplicity. The unit identity gives the reciprocal lower bound by the same calculation with the $q$ family, summing over all $j$ at infinity. Now subtract the two logarithms. This proves the three modulus clauses and, by the same argument for arbitrary positive $M$, the Weil condition. For $0<\epsilon\le1$ it is all that `IsModulus` requires.

For a **projective** model with explicit homogeneous equations for the complements of the charts, the divisor supports and the complement of the unit locus of $\sigma_0$, take one nonzero homogeneous element modulo the variety from the ideal of each excluded set (1 for the empty set). Their product $u$ is nonzero by integrality. Restrict further, if needed, by multiplying by the nonzero homogeneous denominators of the given rational functions $\tau_i$. On this principal open each $\tau_i$ is a ratio of homogeneous forms of equal degrees with denominator a unit in the corresponding trivialization. For each of the finitely many $H$ in `Data.exceptional` clear these denominators in $H(\tau)$ and multiply $u$ by the resulting numerators. They are nonzero on the generic point by algebraic independence over $\mathbf Q$. The one resulting homogeneous equation contains the full exceptional set in its zero locus and is nonzero on the variety. The choices and equality tests use polynomial ideal membership or direct given representatives. This is a finite construction with the uniform cut in (V1), with the same caveat on size as (V3).

This procedure takes presentations and consistency witnesses as input. For an arbitrary IR79 description one still needs to produce the released atlas with its size and differential data, and either such a metric presentation or certified local discrepancies for the actual heights and counting rule. The existence of a modulus alone supplies no algorithm for a height given as an arbitrary function.

## 5. Earlier estimates and the abc wrappers

[IR77–79](README.md) give conditional subpower losses under separately named OpenAI intermediate results, with the IR78 one-point correction and the IR79 proof-search encoding. On a common presentation, for fixed $g,j$ and increasing $d$, the displayed field allowance in (V1) divided by $1+\delta_F$ is $O((1+\log d)^{B_j})$. This is asymptotically smaller than the displayed IR77 and IR79 allowances divided by $1+\delta_F$ since their exponential exponents dominate every fixed multiple of $\log\log d$. This comparison does not imply pointwise smaller constants at ordinary degrees, containment between the exceptional sets, or a proof of the IR assumptions. The IR effective input includes a model for the contact test. The released formulation quantifies over the indicated Weil functions and gives the estimates relative to valid data and modulus. Sections 2 and 4 bridge those conventions for specific classes. An algorithm translating an arbitrary IR79 presentation with its local heights is still a separate problem.

Be careful with the names in the [field abc statement](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityFields.lean). Write $R_F$ for its logarithmic radical, $t$ for the nonnegative precision index and $a_t=1+1/(t+1)$. Set
$$
 C(s,t)=2^{2^{((s+3)!)^{160}(t+2)^2}},\qquad
 A_t=2^{\,2^{13}(t+2)},\qquad U_t=2^{2^{\,2^{16}(t+2)}}.
$$
The following are upper bounds for the given absolute logarithmic height of $x\ne0,1$. Use $d=[F:\mathbf Q]$, $e=[k:\mathbf Q]$, $s=[F:k]$. The radical counts every finite prime at which either $x$ or $x-1$ is a nonunit, weighted by log norm and divided by $d$.

| Source wrapper | Bound and dependence |
| --- | --- |
| [Project-13 FieldsProved](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityFieldsProved.lean), fixed absolute degree | $a_t(R_F+\delta_F)+C(d,t)$. The separately named `SharpInequalityAllDegrees` still indexes a larger constant by the exact degree. |
| [Project-13 RelativeProvedA](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityRelativeProvedA.lean), fixed relative degree | $a_t(R_F+\delta_F)+C(s,t)\big(\delta_k+(1+\log e)^{\log_2 C(s,t)}\big)$. |
| [Project-02 RelativeProvedB](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/AbcInequalityRelativeProvedB.lean), all fields, slope one | $a_t R_F+A_t\delta_F+U_t(1+\log d)^{A_t}$. |
| Same wrapper, slope two | $(1+a_t)(R_F+\delta_F)+2^{(4096(t+1))^{864}}(1+\log d)^{2^{60}}$. |

The two [relative](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-02/src/Statements/AbcInequalityRelative.lean) [declarations](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/Statements/AbcInequalityRelative.lean) at the pin agree. The two parts are proved in different projects. Project-13's `AllDegreesForm.BoundedDegree.InequalityFixedDegree` also quantifies over **all** fields. Its displayed version pays $U_t$ on the discriminant too. Use the tighter project-02 coefficient where applicable. These are external benchmarks. The min over applicable formulas and intermediate base fields is legitimate, preserving each formula's own constants and coefficient. In particular a sharp fixed-degree coefficient cannot be combined for free with a different all-degree remainder.

**Point-field version of the slope-one formula.** Let $E=\mathbf Q(x)$ and let $T$ now be the radical primes in $E$. The nonunit tests for $x$ and $x-1$ are unchanged at every extension of a prime. Consequently $R_E=R_F+\mathcal R_T(F/E)$ by exactly the same sum as in (V5). The absolute height is unchanged since the local terms $\log\max(1,|x|_v)$ scale by the local degrees and are normalized by the absolute field degree. The project-02 slope-one formula over $E$ therefore gives
$$
 \begin{aligned}
 h(x)&\le a_t(R_F+\mathcal R_T(F/E))+A_t\delta_E+U_t(1+\log d_E)^{A_t}\\
     &\le a_t(R_F+\delta_F)+(A_t-a_t)\delta_E+U_t(1+\log d_E)^{A_t}.
 \end{aligned}                                                        \tag{V9}
$$
This is at least as strong as applying that wrapper over $F$ directly, since $\delta_E\le\delta_F$, $a_t\le A_t$ and $d_E\le d$. It also shows precisely where a small discriminant coefficient remains to be earned. For the relative wrapper one may first apply it to $E/k$ for any $k\subset E$, then use $R_E+\delta_E\le R_F+\delta_F$. The relative constant then depends on $[E:k]$.

## 6. Scope for the next comparison

1. Construct the input to Section 4 directly from IR79 models, including explicit changes of height presentations and truncated counts.
2. Seek a smaller discriminant coefficient **at the minimal point field** with polynomial logarithmic degree dependence. Formula (V5) isolates what base enlargement alone can achieve.
3. Independent transfer of IR77–79 or of the native tensor theory still requires the corresponding proof ingredients on its own objects.
