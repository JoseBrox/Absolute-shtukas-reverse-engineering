# RA178 — Ordinary relative prismatic correction and multiplicative adjacent jets

Status: proved local statements on the actual three-channel Tate domains, using AKS28, RA173–174 and AP152–154. This is a relative correction, not the asserted equality of the original and good-model higher supported gauges.

## 1. The change of the actual Kummer coefficient is ordinary

Use the half-nome convention of AKS22 and AKS28. At a fixed active matching prime p the original cusp coordinate x has the three genuine endpoint values x, x^p and 1-(1-x)^p. Write q_i=t_i^2 for the corresponding periods, i=*,0,1. Work only where these three are in the Tate domains. In the dyadic chart this requires v_2(x)>=5; it does not cover the potentially good charts. Vary x to x(1+s), with s formal, keeping the three actual endpoint formulae. By AKS28 and the integral inverse-nome product, the ratios

$$
W_i(s)=q_i(x(1+s))/q_i(x)
$$

belong to 1+s Z_p[[s]]. In particular their vertical log degrees are zero, although the original periods have positive, possibly different, log degrees.

For j>=1 let R_j=Z_p[s]/(s^{j+1}), with its vertical log structure. This is p-complete, p-flat and lci over Z_p, hence quasisyntomic. On R_j the ordinary unit W_i gives a genuine p-divisible group extension of Q_p/Z_p by mu_{p^\infty}. For clarity, its order M=p^n finite group is the disjoint union indexed by v in Z/M of the root algebras w^M=W_i^v. Multiplication uses w w' W_i^{-floor((v+v')/M)}, with the representatives between 0 and M-1. These are finite locally free group schemes; the inclusion from order M to order pM sends v to pv and leaves w unchanged, and the multiplication-by-p transition onto order M is obtained by taking w^p and the unit factor for reducing the label modulo M. Surjectivity holds fppf by adjoining a root of a unit. The kernel and height give the p-divisible group axioms (the rank at order p^n is p^{2n}).

On the log-flat site the actual Baer difference between the two log Kummer extensions for q_i(x(1+s)) and q_i(x) is exactly this ordinary unit extension. Indeed the product and ratio of root coordinates implement the Baer sum and difference, including the wrap factors. Their root atlases may be different, but the ratio has degree zero and its root equation is the ordinary unit equation. This proves an identification of extensions, not just equality of their generic dimensions. All the constructions commute with the finite base changes and retain the original constant log extension.

The common-bottom three-channel version uses three ordinary unit extensions. On AT-1 let r be the primitive relation of AKS23, frozen at s=0. Taking its linear combination gives the ordinary extension with unit W(s)=prod_i W_i(s)^{r_i}; exponents are defined by the integral binomial expansion on each R_j. At order p^n they agree as Kummer classes with the integer representatives of r_i modulo p^n, since changing a representative contributes a p^n-th power. Thus this is a genuine relative extension with the actual coefficients of the relation. At s=0 the relation was split in the Tate realization (including the squared periods at 2). The correction is not obtained by ignoring the unit part of the relation.

Already R_1 detects the obstruction. By AKS28,

$$
W(s)=1+c s,\qquad c=2\kappa_p\quad (s^2=0),
$$

with v_p(c)=0 at the odd matching places on AT-1 and v_2(c)=5 at the matching dyadic place. The class of this unit in H^1(R_1,mu_{p^n}) has exact order p^{max(n-v_p(c),0)}. Indeed, any p^n-th root of (1+cs)^a is w_0(1+bs), with w_0^{p^n}=1 and p^n b=ac; conversely this condition constructs a root. Kummer injectivity for units modulo powers gives the stated order. The same calculation holds after any fixed finite flat DVR scalar extension using its normalized valuation. In the strict vertical log chart a root of a degree-zero unit must itself have degree zero: its characteristic group has no torsion. This calculation concerns a global class on these bases, not the claim that the torsor is nonsplit on all root covers. The correction is nonsplit at the p-divisible-group level, and no fixed multiplication by a nonzero power of p splits all its levels. Over the p-inverted dual numbers the unit roots do exist; the statement is integral infinitesimal deformation data, not a new rational global Galois class.

### Raw prismatic consequence

Apply ordinary filtered prismatic Dieudonné theory to these classical p-divisible groups over R_j. The input is Anschütz–Le Bras, *Prismatic Dieudonné theory*, Forum Math. Pi 11 (2023), e2, DOI 10.1017/fmp.2022.22, Proposition 4.72 (exactness), Proposition 4.73 (duality), Theorem 4.74 (equivalence on the stated quasisyntomic bases). Use the theorem's contravariant convention, or apply it to the Cartier dual throughout for the covariant convention. In particular these are actual admissible filtered prismatic coefficients, not a filtration postulated from their Galois dimensions.

Their pullbacks to the ordinary quasisyntomic tests have their native inclusion and Frobenius maps. On the cyclotomic qrsp tests in Proposition 4.83, the two maps from the indicated Nygaard level are the inclusion and divided Frobenius, whose difference realizes the Tate module in that proposition's convention. We do not apply that formula on arbitrary tests without its hypotheses. Pullback, the extension maps, and the exact Baer operation are compatible with the AP153 finite syntomic bridges after base change to R_j: the actual unit root and both ramified root coordinates remain in the bridge. The literal tensor intersections, not a normalized product of fields, are the tests for the ordinary correction. At any test on which the original log Kummer groups become ordinary by the specified log-root trivialization, their difference is the pullback of precisely this ordinary correction. This is a nontrivial piece of the desired raw coefficient comparison.

It does NOT identify the constant log coefficient with an original-model ordinary crystal; nor does it identify arbitrary original supported theta-moment sheaves with the above ordinary coefficients. Even on this infinitesimal chart one needs the actual extension of the two source-ideal diagrams, their respective endpoint arrows and the marked cup homotopies. AP152's obstruction to one ordinary BK chart and AP149's nonabelian wild inertia obstruction at potentially good places remain. We use RA174's saturated realization at its pinned scope, not an unverified extension of that theorem.

## 2. A multiplicative adjacent-jet complex

On the actual relative de Rham Kummer coefficient of AKS28 write B for the bottom vector and E_i for the top vectors. Its connection is

$$
\nabla B=0,\qquad \nabla E_i=-B\,d\log q_i(x(1+s)).
$$

In the chosen constant frame let Z=sum_i r_i E_i+gamma B be the frozen relation with its constant bottom correction. Then

$$
\nabla Z=-B\,d\log W(s).
$$

The coefficient algebra is the full ordinary symmetric algebra S of this joint module, not a truncated relation quotient. Put I=(Z). The Leibniz rule gives \nabla I^a \subset I^{a-1}\otimes\Omega^1 for a>=1. On the de Rham differential graded algebra define a decreasing multiplicative filtration by

$$
F^a DR^j=I^{\max(a-j,0)}DR^j,\qquad a\ge0.
$$

Here the formula means I-powers on the coefficients, with ordinary exterior forms; weights in S are kept separately. The differential preserves F^a, since it increases form degree by one and lowers the coefficient ideal order by at most one. The inequality for the two nonnegative exponents proves F^a F^b \subset F^{a+b}. In particular each F^a is a differential graded ideal. The actual quotient DR/F^{L+1} is a differential graded algebra whose degree-zero coefficients are J_L=S/I^{L+1} and whose degree-one coefficients are J_{L-1}\otimes\Omega^1 (for L=0 the latter are zero). It retains the adjacent-jet operation of AKS28: the differential on the ideal's next layer is

$$
Z^{L+1}B^{k-L-1}\longmapsto
-(L+1)Z^L B^{k-L}\,d\log W .
$$

This describes both the obstruction term and the compatible product on the filtered complexes. The construction is functorial for the chosen connection and relation and its genuine endpoint pullbacks; it does not assign a connection to a fixed truncated coefficient J_L with unchanged degree-one target.

In fact on the rational local formal disk of AT-1 the coefficient of ds in dlog W is a unit. A connection-stable quotient in weight k which kills I^{L+1} in that weight, for 0<=L<k, must kill the common bottom B^k. Apply the connection in the s direction to the displayed monomial, divide by the nonzero integer L+1 and the unit derivative, then repeat. Each step removes one Z, leaving B^k at the end. Thus retaining the full coefficient or the actual adjacent filtration is essential; there is no connection-stable fixed relation truncation retaining the bottom on this disk. This obstruction is in rational de Rham connection algebra, not a nonexistence theorem for a derived filtered prismatic object. In particular the form-shifted filtration above is not identified with a Nygaard filtration.

## 3. Exact support test on the radical overlaps

On a pure radical refinement B=A[z]/(z^N-pi) the actual q-fold overlap map from the literal tensor product to the root action algebra has, as a left B-module map, diagonal entries z^{a_1+...+a_q}, indexed by the root monomials 0<=a_i<N. This follows by sending each later root to z times its ratio variable. On a B-flat chart R, write f for a genuine pulled-back principal source Cartier equation in one of the known diagrams, without changing its chosen endpoint. Derived tensoring the comparison by R/(f) yields the cone

$$
\bigoplus_{a_1,\ldots,a_q}
R/(z^{a_1+\cdots+a_q})\otimes_R^{\mathbf L}R/(f).
$$

In this formula terms with exponent zero vanish. On a DVR evaluation where f and z are nonzero, the two cohomology groups of a summand in degrees -1,0 both have length min(v(f),(sum a_i)v(z)). This follows from the one-equation resolution of R/(f). Their signed lengths cancel, but the positive torsion lengths need not vanish. This supplies a separate source-ideal test for either actual Cartier equation on an already-defined flat pullback diagram, as in AP154; the multiplication maps in that diagram pull back by the actual ring maps. There is no inverse cup comparison for free, nor equality of the two endpoint ideals. The raw overlap is not its root-action normalization, and tensoring by a supported quotient does not turn it into one.

Remaining highest-priority problem: extend the actual original higher supported FW–Nygaard diagram to the relative coefficients just constructed, with both unmodified source ideals, the adjacent relation-jet term, and the two genuine marked cup homotopies. The statements above identify an ordinary relative correction and its multiplicative de Rham control, not that full supported identification.
