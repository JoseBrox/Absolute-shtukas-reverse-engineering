# AHE23 — Literal reduced endpoint charts: exact finite costs and pure real comparison

CP-H04; H-002, interfacing C-037/E-035/D-002. Main pinned adb70887a6a3c0533b3d169d1b91439bb3ed592a, AKS28/31/33/36/37; H AHE8,12,16,17. This is a relative pure Hodge/Atiyah chart calculation. It is not a construction of the original higher supported FW–Nygaard complexes or their marked cup homotopies.

## 1. Both original endpoints on the reduced ordinary chart

Let p>=5, R=Z_p, and x_*=p^e v a unit times the e-th power, e>=1, in the actual small Legendre cusp coordinate x of AKS28. Use the two *unmodified* maps x_0=x^p and x_1=1-(1-x)^p. Their depths are pe and e+1 (the latter by the odd-prime binomial/LTE valuation). In the AHE12 reduced charts stop each of the three contacts at depth one, so coordinates are
\[
y=x/p^{e-1},\quad y_0=x_0/p^{pe-1},\quad y_1=x_1/p^e .
\]
Then the rational chart maps are exactly
\[
y_0=p^{1-p}y^p,\qquad
y_1=p^{-e}\{1-(1-p^{e-1}y)^p\}.
\tag{23.1}
\]
The first is not an integral morphism on the full reduced ordinary cusp chart. The second is integral if e>=2, but for e=1 its last coefficient has valuation -1. In particular neither endpoint may be silently replaced by the equal-depth or equal-monoid alternative.

For ordinary nilpotent displacement y=y_*+z, z^(m+1)=0, y_*=pv with v a unit, the first endpoint's coefficient at z^j has valuation 2-j for 1<=j<p and 1-p for j=p. Indeed it is p^(1-j) binom(p,j) v^(p-j). The exact least clearing power p^c for the map of ordinary m-jets at the evaluated point is
\[
 c_0(m)=
 \begin{cases}\max(0,m-2)&1\le m<p,\\ p-1&m\ge p.\end{cases}
\]
Here clearing refers to coefficients of the polynomial displacement, not a cleared map of rings preserving the endpoint. The constant term is integral. For the second endpoint the coefficient has valuation (e-1)(j-1) when 1<=j<p, and p(e-1)-e when j=p (1-x_* is a unit), so c_1(m)=0 for e>=2, or for e=1,m<p, and c_1(m)=1 for e=1,m>=p. These are exact on the specified ordinary chart, not only upper bounds. The checker verifies the coefficient formulas at seven odd primes and four depths. At the actual five odd AT-1 places AKS28 has e=1 (the odd-place half-nome has the same depth as x by its leading unit 1/16); in particular the p=5 order-five obstruction is p^4 for the first endpoint and p for the second. These are separate original endpoints, not different choices of a common corrected lift.

On the unit-relative log variation y=y_*(1+z) all coefficient maps are integral, exactly as in AKS28. Conversion from an unscaled ordinary displacement to the relative parameter divides by y_*; its coefficient of order j carries p^j before cancellation, so it is not a uniformly unscaled comparison. Actual relative log derivatives are
\[
d\log x_0=p\,d\log x,\qquad
d\log x_1=c_1\,d\log x,\quad
c_1=\frac{px(1-x)^{p-1}}{1-(1-x)^p}\in R^\times
\]
at the point. In each evaluated reduced connection-difference line the integral sublattice of the log line is pR dlog y_i. Pulling back the log differential gives a map of these evaluated lattices with index p at the first endpoint and index one at the second. This is a first-order pure line statement, even though (23.1) may fail to extend at higher ordinary order. It costs a full log p at the first endpoint and cannot be called a cost-free isomorphism.

In AHE8's enhanced cusp the distinct smoothing and residue directions D=c4³-c6² and Z=d-Tc have unit coordinate Jacobian at the admissible cusp (p>=5). Independently dilating D=p^(n-1)D' at depth n and Z=pZ' at an admissible residue gives the cotangent factors diag(p^(n-1),p) in ordinary coordinates and diag(1,p) if the first direction is logarithmic. This records the actual independent direction lost in ordinary reduced FW specialization (AHE16), not a new scalar equality D=Z. No endpoint map on the splitting-dependent coordinate Z has been constructed by (23.1); its affine splitting-torsor action must be specified separately. Neither this two-direction chart nor the pure derivative defines a comparison on the original relation ideal and its two marked cups.

Via AHE17/AKS37 use the genuine flat Tate basis on each original q_i=t_i²: nabla w_i=b_i dlog q_i. In the actual unit-relative deformation the ratios of the half-nomes are the original AKS28 ratios. Their log derivatives have orders 0,1,0 on the odd channels *,0,1, and the original frozen relation is differentiated by 2 sum r_i c_i with the appropriate inverse-nome unit factors G(t_i)^(-1). AHE17's symplectic transport and sharp log denominator bounds still apply. In particular a scalar carrying affects the symplectic cup and cannot be dropped. The new ordinary-coordinate factors above are distinct from AKS36's conductor-square two-root carrying, which must also be retained. No identification of the original raw non-strict supported mapping complex, monomial/reference/cyclotomic sum or both marked homotopies follows.

## 2. Independently controlled real pure-line operator cost

This calculation is for the literal real maps on the positive Legendre interval 0<x<1, with its hyperbolic cotangent norm in AHE12. It does not assert that all local marked x_i have a common such real representative, or replace a fixed arithmetic endpoint by a favorable one.

Write A_x=4K(x)K(1-x). Since ||dx/[x(x-1)]||=A_x/pi, let
\[
h(x)=\|d\log x\|=(1-x)A_x/\pi.
\]
The pure log cotangent operator norm for x->x^p is
\[
R_0=p h(x)/h(x^p),
\]
and for x->1-(1-x)^p it is R_1=R_0(1-x) by symmetry. There are absolute constants c,C>0 such that, uniformly in x in this real domain and p>=2,
\[
c\le R_i\le C(1+\log p).
\tag{23.2}
\]
Indeed the complementary cusp expansions of AHE19 and compactness give A_x/pi comparable to 1+log(1/(x(1-x))). With u=-log x>0, h(e^-u) is comparable to u for u>=1 and to u(1+log(1/u)) for u<=1. If u>=1 both arguments of h lie in the first case, giving bounded ratio. If u<=1<=pu the ratio is comparable to 1+log(1/u)<=1+log p. If pu<=1 the ratio is comparable to (1+log(1/u))/(1+log(1/(pu))), between 1 and 1+log p. This proves the estimate including the independent lower comparison constant.

Consequently over distinct odd primes, one pair of such real operators per prime has aggregate positive logarithmic cost
\[
O\big(\sum_p (1+\log(1+\log p))\big)\le
\epsilon\sum_p\log p+C_\epsilon
\]
for every epsilon>0, by separating finitely many small primes. In a Frey triple sum log p<=3log H+O(1). This supplies a sublinear *pure real-line* budget on this specified real domain, retaining the actual norm rather than an arbitrary normalization. It does not remove the finite first-endpoint index p, the raw source ideals, the higher two-root factors, the dyadic costs or the compact-support metric anomaly on CB100's actual marked D². In particular it cannot be summed as a higher supported comparison with zero or bounded costs by fiat.

**Handoff:** C/E can use the exact obstruction at p=5,m=5, the actual evaluated log maps, and the two independent local directions D,Z as calibration tests for the original supported comparison. The unsolved task is an actual map of the raw supported derived mapping complexes on both endpoint charts and a simultaneous homotopy carrying the two given cups with all conductor and log/ordinary factors. AHE23 provides no independent sign for the resulting degree. H remains independent on Milestone 2. No gate passed.
