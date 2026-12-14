# CP092-R — Simultaneous arithmetic routing and exact amplified Hodge comparison

**F0.7b/G-Amp/independent finite-real comparison.** Main/D, baseline main abbd96f757aee1642c4050acd9508500ab3764ea, 14 December 2026. Direct inputs: H12/AHE54 actual Hodge multiplication, H13/AHE56–57 (pin daba25ea55c9b3ddc53587cd8bd8f6e0e92a3e4a), T03/T15–16 ([originating proof](../../checkpoints/CP-T03-joint-nonsplit-derived-and-hodge-adelic.md), pin 2787cedfbd2d64084089090267d4ad3db98dcf5a). Credit H/T for the actual evaluated lattice diagrams, true metrics, local carry, joint route lower bound and conflicting-jump counterexamples. We give a general sharp asymptotic characterization of integral right inverses and a finite-scale characterization of the optimal simultaneous finite-real rational right-inverse budget, up to polynomial factors at fixed arithmetic data. The construction uses actual compatible global maps, not independent local returns. The field is fixed; varying-field and growing-degree constants must be charged. These are comparison theorems on the genuine ordinary evaluated pure Hodge multiplication domain, not an asserted original higher marked realization, general independent-factor restriction theorem, independent lower bound on critical S, or completed absolute-shtuka theory. No external ATG/ACH inequality is assumed.

## R1. The actual arithmetic diagram and its route data

Fix a number field K of degree d, R=O_K, and the actual semistable Hodge-lattice hypotheses of AHE41–54 with a genuine global primitive splitting s_0:B->U of the Hodge quotient. Here B is the quotient line (not the root base ring). Keep W, the finite ideal/conductor data, and the original Hermitian quotient Hodge metrics. At each finite bad place v fix the allowed jump theta_v; c_(i,v)=ceil(i theta_v), with zero exponents at good places. In the actual rational splitting W⊕s_0(B), the evaluated degree-zero free lattices M_l have monomial line summands of the stated powers of W,B with finite ideal exponents c_(i,v). Coherent specialization torsion of AHE45 is a separate datum; this theorem does not delete it or apply its degree cancellation to the evaluated free lattice.

Fix positive degrees k_1,...,k_r with total k. The actual multiplication
$$
\mu:\bigotimes_{a=1}^r M_{k_a}\to M_k
$$
is the AHE54 map. For each output Hodge degree i, let R_i be its finite set of routes t=(i_a), 0<=i_a<=k_a, sum i_a=i. Define the actual carry ideal and reference metric ratio
$$
\mathfrak a_t=\prod_{v\ {\rm finite}}\mathfrak p_v^{d_v(t)},\quad
d_v(t)=\sum_a c_{i_a,v}-c_{i,v},\quad
A_t=(N\mathfrak a_t)^{1/d},\quad
R_t=\sqrt{\binom{k}{i}/\prod_a\binom{k_a}{i_a}}.
$$
All carries are nonnegative, A_t>=1, R_t>=1. These are the *actual* local monomial inclusions and Hermitian symmetric quotient monomial factors in the split reference metric. The reference metric declares the rational section frame orthogonal with the same line norms; it is not the true metric unless the section is orthogonal. At embedding sigma the actual unit shear is y_sigma. Write L_y=d^-1 sum_sigma log(1+|y_sigma|), counting complex conjugate embeddings separately.

For m tensor powers use the actual tensor of the **evaluated ordinary** lattices. The common rational splitting gives target words I=(i_1,...,i_m) of output degrees. A route word consists of one route at each position. The corresponding source line is canonically the same rational line as the target word under multiplication, even when W and B are nonprincipal line bundles: use the actual multiplication/reordering identification in each position. The coefficients of a map on matching multidegrees are therefore genuine scalars in K, independent of choices of generators of these lines. For a route word \nu the finite requirement on an integral matching coefficient is membership in the ideal product a_\nu, and the reference norm contribution is its archimedean absolute value times R_\nu, the product of the route ratios.

Group all route words for a fixed target I by the counts n_(i,t) of its chosen routes at each output degree i. Let m_i be the counts of that output degree in I. A type \nu satisfies sum_(t in R_i) n_(i,t)=m_i. Its actual data are
$$
\mathfrak a_\nu=\prod_{i,t}\mathfrak a_t^{n_{i,t}},\quad
A_\nu=(N\mathfrak a_\nu)^{1/d},\quad
R_\nu=\prod_{i,t}R_t^{n_{i,t}},\quad
h_\nu=\prod_i\frac{m_i!}{\prod_{t\in R_i}n_{i,t}!}.
\tag{R1}
$$
There are h_\nu distinct route positions of that type, not h_\nu added copies of an arithmetic object. In a reference-orthogonal target/source frame all source routes in a fixed matching column are orthogonal; matching routes of different target words have disjoint support and are orthogonal. The multiplication maps a matching route to its target with scalar one and preserves the actual reference coisometric metric (ordinary symmetric averaging on the two orthogonal lines). For a general right inverse off-target entries cannot help the necessary sum of the matching coefficients, nor diminish the reference norm lower bound contributed by them. We can set them to zero in a construction. This is a genuine tensor power of the actual arithmetic relation, not an arbitrary matrix with a chosen inequality.

## R2. Fixed-field ideal rounding and low-cost type connectivity

We record the exact input needed for constructing one global map.

**Fixed-field lattice fact.** For a fixed number field, there exists a constant depending on K alone so that every nonzero fractional ideal J has a Z-basis in its Minkowski space with house at most C_K (NJ)^(1/d), and the inverse coordinate map has norm at most C_K (NJ)^(-1/d). Consequently any coset modulo J in K, or in the full compatible real Minkowski space, admits a representative within house C_K (NJ)^(1/d) of zero; there is a nonzero element of J with house at most that bound (enlarge the constant if necessary).

Proof: choose once a fractional ideal representative B_c of each ideal class and an integral Z-basis for each. Write J=a B_c. Dirichlet's unit lattice in the weighted zero-sum real logarithmic hyperplane permits replacing a by a unit multiple with all |sigma(a)| comparable within field constants to (NJ/N B_c)^(1/d). Scale the fixed bases by that a. Their inverse coordinate maps have the corresponding bound, since multiplication by a and its inverse are diagonal in the embeddings. Centered parallelepiped rounding proves the coset assertion. This uses exactly class-group finiteness and Dirichlet's unit theorem over a fixed K; it is not a uniform-in-field lattice constant. The same unit balancing applies to any tuple of positive conjugation-compatible archimedean operator norms, making all at most C_K times their geometric mean. Complex coordinates use the usual conjugate-pair real Minkowski space and the same weights as the product formula. Q has no unit-balancing loss.

For any budget X>=1 let U_I(X) be the allowed types \nu for a target word I satisfying
$$
A_\nu R_\nu\le X.
$$
Define adjacency by moving one count from a route to another for the same output degree. The graph on these allowed types is connected whenever nonempty: for each degree choose a route minimizing A_t R_t; moving one count toward these chosen minima never increases the product weight, and connects every type to the all-minimum type. This is exact also when weights are tied, and does not rely on arbitrary convex lattice connectivity. In particular enumerate U_I(X) starting at a type of least R_\nu, with every later node having an earlier adjacent parent. Let T_I be its cardinality. For fixed degrees T_I <= (m+1)^R, where R is the total number of routes over all output degrees. The number of target count vectors is also polynomial in m.

The fixed route ideals give a constant C_edge such that for adjacent types \nu,\nu'
$$
[\mathfrak a_\nu:\mathfrak a_\nu\cap\mathfrak a_{\nu'}]\le C_{\rm edge}.
$$
Indeed their ideal exponent differences are those of a single route exchange, from a finite fixed set. This holds even though the ideal norms themselves grow exponentially with m. Constants in all results below include this actual edge cost.

**Bounded ideal Bezout construction.** Set g_I(X)=sum_{\nu in U_I(X)} a_\nu. For any residual epsilon in g_I(X) with house <=C A_{\nu_*} for some allowed type \nu_*, there is a representation
$$
\epsilon=\sum_{\nu\in U_I(X)} u_\nu,\qquad
u_\nu\in\mathfrak a_\nu,
$$
using at most one route word of each type, whose weighted reference column norm at every embedding is <=C_{K,chart}(T_I+1)X.

To prove this, use the connected order above, with root type 1 of least R. Write g_j=sum first j ideals. At stage j>=2, the current residual z_j lies in g_j=g_{j-1}+a_j, so choose u_j in a_j with z_j-u_j in g_{j-1}. Replace it by a representative modulo a_j∩g_{j-1} of house <=C_K (N(a_j∩g_{j-1}))^(1/d). Since g_{j-1} contains the parent ideal, this is <=C_K C_edge^(1/d) A_j. Hence |sigma u_j| R_j<=C X, with actual membership preserved. End with u_1=epsilon-sum_{j>=2}u_j in a_1. Because the first R is least among allowed types, |sigma u_1| R_1<=C A_{\nu_*} R_{\nu_*}+C sum_{j>=2} A_j R_j<=C (T_I+1)X. The triangle bound over the contributions gives the asserted column bound (sum of the individual bounds plus the first bound); using orthogonality could improve polynomial factors but is unnecessary. This is one K-linear construction respecting all ideals simultaneously, not gluing independently chosen local rational maps. No exponential loss from iterated extended gcd is hidden here.

## R3. Exact integral asymptotic reference norm

Suppose every local multiplication is integrally surjective (equivalently min_{t in R_i} d_v(t)=0 for all i,v, by AHE54). This is exactly the criterion that the sum of all route ideals at each target degree is O_K. If it fails, no integral right inverse exists at any positive tensor exponent, by the repeated target monomial in that degree and place.

Let V_f be the finite set of places with nonzero carry for any route, and include a dummy place * where every route has carry zero. Define
$$
\boxed{C_{\rm int}=
\max_{i,\ v\in V_f\cup\{*\}}
 \min_{t\in R_i:\ d_v(t)=0} A_tR_t .}
\tag{R2}
$$
It is computable from the actual route ideals and true reference monomial norms, not from separately optimal local Smith exponents.

For every integral right inverse J_m to mu^tensor m, let X(J_m)=exp(d^-1 sum_sigma log||J_m||_{ref,sigma}). Then
$$
 C_{\rm int}^{\,m}\le
 \inf_{J_m\ {\rm integral}}X(J_m)
 \le C_{K,chart}(m+1)^{R} C_{\rm int}^{\,m}
\tag{R3}
$$
with a harmless enlargement of the constant for m>=1. In particular the exact asymptotic logarithmic reference norm per copy is log C_int.

Proof of necessity: for the repeated output i at a prime v, matching coefficients of an integral section sum to 1. At least one is a unit at v, so all its route positions have d_v(t)=0. Its geometric-mean norm contribution is at least A_\nu R_\nu by integrality in the actual ideal and the product formula. Thus X(J_m)>= (min_{v-free t} A_tR_t)^m. The dummy place uses merely the existence of a nonzero coefficient. Maximize over i,v. This lower bound works even if the global inverse mixes all monomial degrees.

For sufficiency, for each target word I choose at each prime v a least-weight v-free route at each position. The resulting type has A_\nu R_\nu<=C_int^m and v-free ideal. Hence g_I(C_int^m)=O_K. The bounded ideal Bezout construction with epsilon=1 gives matching coefficients summing to one, with reference norm at every embedding <=C_{K,chart}(T_I+1) C_int^m (A_{\nu_*}>=1 makes the residual hypothesis automatic). Construct all columns by the same global rule, independently over the finitely many target words; their supports are disjoint by multidegree, so the operator norm is the maximum column norm, not the sum over exponentially many columns. The maps descend on the original line bundles because each coefficient is in its actual carry ideal on its canonical matching line. This proves R3. QED.

Transferring to the true Hodge metric changes log X(J_m)/m by at most 2k L_y, by the explicit degree-k source and target shears with norms/inverses bounded by (1+|y_sigma|)^k per copy. The true metric integral norm has an asymptotic rate by subadditivity of tensor product norms (Fekete); it belongs to [log C_int-2k L_y,log C_int+2k L_y], also nonnegative. On actual increasingly near-split families the discrepancy tends to zero per copy, retaining the actual fixed-field and chart overhead. This is not a uniform varying-field statement.

**Applications.** T16's two-input conflicting half/two-thirds jumps recover its exact reference rate max(sqrt(10),A sqrt(5/2),B sqrt(5/3)) via R2 on the indicated chart (when both products exceed one); the primewise forced routes yield the latter two terms and weight three's only zero-carry route at the second jump yields sqrt(10). H13/AHE57's actual degrees (1,4,6), jump 2/3 on P and 3/4 on Q, have at degree nine the forced cheapest primewise choices with costs Q sqrt(55/4) and P sqrt(55/15), respectively. At other degrees a common zero route exists, whose ratio is at most 2^(11/2). Hence when these two terms dominate that fixed bound, the exact integral reference rate is log max(Q sqrt(55/4),P sqrt(55/15)). On the actual N=53130, P=210,Q=253 control it is log(253 sqrt(55/4)), as independently enumerated in the checker (squared value 3520495/4). The actual true rate differs by at most 22 log(1+|y|), with the pinned |y|<0.005. This is stronger than merely showing a global integral cost grows. In particular local integral surjectivity does not bound the true simultaneous cost. The arbitrary allowed jumps are stipulated data, not a canonical selection, and full native convolution before degree zero has its different integral routing.

## R4. Joint norm/finite-clearing criterion, including rational scalar sections

The integral result alone does not determine the optimum of the total finite-real cost if arbitrary rational denominators are permitted. Multiplicity of routes can help real norm after a common scalar clearing; a minimum route weight alone is not generally sufficient. We give a precise finite-scale criterion for that actual cost, up to a polynomial factor in norm.

For a target word I and allowed types U_I(X) as above put
$$
\begin{aligned}
B_I(X)&=\sum_{\nu\in U_I(X)}
 \min\left(\frac{X\sqrt{h_\nu}}{R_\nu},
                \frac{X^2}{A_\nu R_\nu^2}\right),\\
\mathfrak g(X)&=\bigcap_I g_I(X),\qquad A_g(X)=(N\mathfrak g(X))^{1/d}.
\end{aligned}
\tag{R4}
$$
We use these only when all U_I(X) are nonempty. The sum of ideals in one column is its common divisibility requirement for the scalar; intersection of these sum ideals is the actual simultaneous requirement over all target columns. The capacity B_I is the available archimedean room in the multiplicity types. Both are given by the actual data (R1); all dependence on I is by target counts. In particular only polynomially many types are needed at fixed degrees/field/chart, even though the tensor power itself has exponentially many columns. This is not a claim about a polynomial-time construction of the whole enormous matrix.

Let X_m be the least X>=1 satisfying the following two conditions:
$$
U_I(X)\ne\varnothing\quad\text{for all }I,\qquad
A_g(X)\le \min_I B_I(X).
\tag{R5}
$$
It exists: for sufficiently large X all types are allowed and the capacities increase without bound. There are finitely many type thresholds, the allowed sets expand at the thresholds inclusively, the norm of the sum/intersection ideal is nonincreasing, and the capacities are nondecreasing. Thus the least threshold is attained. One can equivalently use the infimum without affecting any estimate.

For a rational right inverse J of the actual multiplication power, let d_v(J)>=0 be its least local scalar clearing exponent, \mathfrak C(J)=prod p_v^d_v(J). Define its joint reference cost
$$
{\cal C}_{ref}(J)=d^{-1}\log N\mathfrak C(J)
             +d^{-1}\sum_\sigma\log||J||_{ref,\sigma}.
$$
The reference multiplication is a coisometry and any right inverse has operator norm >=1 at every embedding, as does the actual multiplication in its true metric. We prove
$$
\boxed{\quad
\inf_{\mu^{\otimes m}J=1}{\cal C}_{ref}(J)
       =\log X_m+O_{K,chart}(\log(m+1)).
\quad}
\tag{R6}
$$
The lower bound has only a fixed-field constant error. The upper is constructive and uses a single scalar and one global rational map, no extra tensor copies. All constraints are for the ordinary evaluated Hodge lattices of R1, not for unbuilt higher marked maps.

### Necessity

First consider an arbitrary integral K_m with mu^tensor m K_m=alpha id, alpha in O_K nonzero. Put X=exp(d^-1 sum log||K_m||_{ref,sigma})>=1. For a fixed target column every matching coefficient u_w lies in the route ideal of its type; its weighted absolute value is |sigma u_w| R_\nu. The sum of the matching coefficients is alpha. By Hölder across all embeddings,
$$
\sum_{w\ {\rm nonzero}} R_\nu^2 |\mathrm N_{K/\mathbf Q} u_w|^{2/d}
\ \le\ \prod_\sigma
       \left(\sum_w R_\nu^2|\sigma u_w|^2\right)^{1/d}
\ \le\ X^2.
\tag{R7}
$$
The inequality holds for the actual column coefficients, even with other off-route terms. If a coefficient is nonzero its norm is at least N a_\nu, since (u_w)⊂a_\nu. Thus all used types are allowed at X, and the number z_\nu of used positions in a type satisfies
$$
z_\nu\le \min(h_\nu,(X/(A_\nu R_\nu))^2).
$$
In particular alpha belongs to every g_I(X), hence to g(X).

Balance the actual operator norms at all embeddings by multiplying the entire map and alpha by one suitable unit, as in R2; this preserves every integral ideal condition and the support. All these norms are now <=C_K X. At each embedding use Cauchy-Schwarz on the used positions of each type, then sum over types:
$$
|\sigma(\alpha)|\le C_K X\sum_{\nu\in U_I(X)}\frac{\sqrt{z_\nu}}{R_\nu}
                 \le C_K B_I(X)
$$
(for the unit-adjusted alpha). Since alpha belongs to g(X), its norm gives A_g(X)<=C_K min B_I(X). Enlarging X to C_K X ensures (R5): each original capacity term increases by at least C_K, additional allowed types may enter, and the common ideal can only enlarge. This proves X_m<=C_K X.

For an arbitrary rational J, choose a nonzero a in its actual clearing ideal \mathfrak C(J) with house <=C_K N\mathfrak C(J)^(1/d) by R2. Then K_m=aJ is integral with scalar a, and its geometric norm is <=C_K exp(C_ref(J)). Therefore C_ref(J)>=log X_m-O_K(1). The argument is not a determinant of an unrelated output and does not independently choose local return maps.

### Sufficiency: one global scalar, capacity, and ideal correction

Let X satisfy R5. Choose a nonzero alpha in g(X) with house <=C_K A_g(X), by R2. This scalar is fixed for all columns. For each target I choose an allowed type \nu_* of largest capacity term in (R4), writing A,R_*,h for its ideal norm, ratio and multiplicity. There are T=T_I allowed types. Since alpha has house <=C_K B_I(X), it satisfies both
$$
|\alpha|_{\infty}\le C_K T X\sqrt h/R_*,
\qquad
|\alpha|_{\infty}\le C_K T X^2/(A R_*^2).
\tag{R8}
$$
Round alpha in the balanced ideal lattice a_{\nu_*} to beta in that ideal with residual epsilon=alpha-beta of house <=C_K A. In the chosen balanced Z-basis of the ideal, the integer coordinates of beta have size O_K(1+|\alpha|_\infty/A). Express beta as a sum of h ideal elements by distributing each of these integer coordinates as evenly as possible among h slots, with its sign. For an integer coordinate q with absolute value q_0, the sum of squared distributed coordinates is <=q_0^2/h+q_0: if q_0=ah+b with 0<=b<h, use a+1 at b slots and a at the others. Applying the bounded balanced basis norms and the triangle inequality over its fixed d elements, the weighted l2 norm of these h coefficients, on the h actual route positions of type \nu_*, is
$$
\ll_K R_*\left(A+\frac{|\alpha|_{\infty}}{\sqrt h}
                        +\sqrt{A|\alpha|_{\infty}}\right)
\ll_K (T+1)X .
$$
Here A R_*<=X and both capacity bounds (R8) are essential. This step distributes the large scalar across actual equal-type routes; taking just one coefficient could incur an exponential real cost. There are no extra source copies.

The residual epsilon lies in g_I(X) (alpha in g(X), beta in its type ideal), and has the house bound required by the bounded ideal Bezout construction in R2. Correct it by one chosen route position of each allowed type, with column norm <=C_{K,chart}(T+1) X. Even if a correction uses a slot used in the bulk distribution, add the coefficients and use the triangle inequality. Every coefficient stays in its own ideal, and the complete column coefficients sum to alpha. Perform this construction for every target word, using the same scalar alpha. All these columns have disjoint matching source supports in the reference metric. This defines one global integral map K_m with mu^tensor m K_m=alpha id and norm at every embedding <=C_{K,chart}(m+1)^R X (enlarge the fixed constant). The line maps are the actual rational monomial identifications in R1 with coefficients in the carry ideals, so are genuine maps of the original evaluated Hodge lattices. No generic splitting field is adjoined.

Take J=K_m/alpha. Its actual clearing ideal has d_v(J)<=v(alpha), so
$$
{\cal C}_{ref}(J)\le \log X+C_{K,chart}' + R\log(m+1)
$$
because the common scalar's finite and archimedean norms cancel by the product formula. This proves R6 with X=X_m. QED.

The infimal cost is subadditive under tensor product (operator norms multiply and local clearing exponents add at most), so its normalized rate exists by Fekete. R6 characterizes that rate by the explicit joint budget thresholds log X_m/m. We do not assume interchange of any continuum optimization and limits. For the true Hodge metric the corresponding asymptotic cost exists for the same reason and is within 2k L_y of this rate, by the actual shears as in R3. The finite cost is unchanged. This quantifies precisely the genuine simultaneous obstruction and constructive finite-real budget for the specified fixed evaluated diagrams, including arbitrary permitted incompatible jumps on a fixed field. It is not a uniform bound when the field, degrees, jumps, or coefficient maps change with m. In particular the fixed constants contain ideal class representatives, the unit-log lattice, the maximum adjacent ideal index and the finite degree system; none is silently uniform in growing geometry.

R6 is stronger than the routewise necessary lower bound T15.2; it accounts for both a common principal scalar representing the simultaneous ideal condition (bounded class overhead at fixed K) and the capacity of many equivalent tensor routes. Neither independently optimized local Smith data nor a selected determinant controls those two conditions. The comparison still concerns actual right inverses of a specified multiplication, not arbitrary morphisms with all original marks, all intrinsic spectra, or a full proof of the desired Diophantine lower degree.

## Verification and further work

[Exact Q checker](../../computations/CP-092/check_hodge_routes.js) and [output](../../computations/CP-092/output.json) verify actual route weights and ideal powers in T16 and H57 patterns, connectivity of low-cost type sets, bounded adjacent gcd ratios, centered backward Bezout and integral column sums, and common-scalar capacity constructions with exact squared rational norms. 152 route profiles, 997 integral target count cases, 104893 allowed integral type nodes, 106071 backward gcd/congruence steps and connectivity edges, 207 common-scalar capacity columns. The actual H57 N=53130 example gives the exact integral squared rate 3520495/4. The capacity test uses floored integer capacities, a sufficient stronger finite test; the resulting feasible integer budgets are not claimed exact minima. Finite tests over Q verify the elementary combinatorics/constructions; the general fixed-number-field theorem is the above ideal-basis, Hölder, unit and product-formula proof. No fresh Hodge period computation or Lean kernel check.

Next actual goal: connect the genuine higher supported coefficient/marks to an intrinsically justified tensor comparison with these real metrics and charge the coherent specialization torsion. Establish useful field/degree-dependent bounds or a canonical native jump/metric regime rather than optimizing an arbitrary pure-output substitute. Use the fixed-data exact theorem only where its hypotheses and actual maps apply. The actual independent critical Hodge-size bound, original marked trace comparison and major analytic/Diophantine theorems remain open. No qualifying breakthrough alert under current policy.
