# RA188 — Compatible saturated positive and cyclotomic rows; actual reference and monomial terms

E-034, CP-E25. Credit C33/AP164–166 (45892fb0af4d40c369c5df5b6158ea7b69f9680e) for the coherent normalized finite power-row trace, its actual unit norm comparison and precision compatibility of the positive weighted rows. This note strengthens the saturated integral tail and treats the original isolated zero-order row, in particular its nonunit factor at two. It retains AP34/42's actual normalization and the original reference/monomial problem. All statements use the true row units and ordinary symmetric coefficients of RA182 and AP166, not a scalar replacement.

## 1. Integral positive-order tail, before generic restriction

Use the positive-order row and saturated chart D of RA187/AP166, with t=pi^d u, v_pi(p)=e (e=1 on the original Q_p chart), M=p^n, z^M=pi, Z=z^(dl)V. Define epsilon_p=1 for odd p and 2 at p=2. If

    d l >= e M(n+epsilon_p),

then Z belongs to p^(n+epsilon_p)D. On the specified p-torsionfree p-complete rings the usual log/exp power series converge integrally in these ideals, and

    W=exp(p^(-n) log(1-Z))

belongs to 1+p^epsilon_p D and satisfies W^M=1-Z. Division in this formula is legitimate by the indicated ideal inclusion; it is not division of a gauge morphism by M. The root is unique in 1+p^epsilon_p D because log and exp are inverses there and D is p-torsionfree. It is natural under the actual base changes and root-frame maps, because the element Z is preserved under them. It gives the actual trivialization of the ordinary mu_M-torsor, hence of its weight-one gauge Kummer map, before generic restriction. Multiplication by the given weight section and its proper trace preserves this nullhomotopy. The condition also holds after p-flat pullback of a genuine strict support diagram, by pulling back the specified root, even if the supported reduction itself has p-torsion.

This is a finite **integral gauge** cutoff, not just AP34's classical valuation test. At both M and pM beyond the respective cutoffs, the norm of the reduced higher-precision root equals the old canonical root: its M-th power is the original unit by the power-row norm, and it lies in 1+p^epsilon_p because the determinant norm of a unit congruent to 1 modulo p^epsilon_p is congruent to 1 modulo the same ideal. Uniqueness proves agreement. At any fixed level only finitely many positive l contribute, with this cutoff. AP166's exact weighted power-row distribution at each l, with its unit-norm homotopy AP165, compares the finite sums at successive levels, including the terms that vanish at the lower precision. Thus the finite classes define a compatible inverse system of integral classes on the saturated root/gauge diagrams. One may form a class in the homotopy inverse limit of their mapping spectra by the usual sequential-limit exact sequence; no uniqueness modulo lim^1 is asserted without an additional argument. All positive rows here are normalized only after the fixed AP34/42 clearing (including 2 k!); no denominator depending on the precision is introduced by this tail. This still does not identify a noncompleted original-model pushforward or its full tail with the constructed saturated limit.

## 2. The actual isolated cyclotomic row at odd p

The AP42 isolated label has exactly one additional row Z^M=-1 (the term with l=0 in the first half of the Tate product). Its weight is (Z^4)^k in the bottom Tate line with its final twist. If p is odd, both Z and 1-Z are units on the p-complete row algebra: reduction modulo p has Z=-1 on every geometric point. The actual row is therefore ordinary finite flat and its weight is the actual mu_M section Z^4. Apply the finite flat group/gauge comparison of RA182/AP166 to that section and the Kummer class of 1-Z, then the normalized proper power trace of AP164. Under M->pM the higher root maps to Z=(Z')^p, so the weight reduces exactly, and Norm(1-Z')=1-Z. AP165's ordinary Kummer norm and projection formula prove compatibility across precision, on the actual finite charts. These statements need neither odd-prime scalar polylogarithm evaluation nor an assumed integral specialization of AP43.

## 3. The dyadic row has an actual saturated quadratic transition

At p=2, the factor 1-Z on the zero row is not a unit. Set w=1-Z, M=2^n, n>=1, and

    E_M(w)=(1-w)^M+1=w^M+2 a_M(w).

Here a_M(w) is an integral polynomial of degree <M with a_M(0)=1, since the nonleading intermediate binomial coefficients of 2^n are even. Over the actual root base B_M=R[z]/(z^M-2), the saturated row is

    D_M=B_M[v]/(v^M+a_M(zv)),       w=z v.

This is finite free lci of degree M (monic equation), and v is a unit since the constant coefficient is 1. Also Z=1-zv is a unit. The ordinary map from the literal row B_M[w]/E_M(w) to D_M is diagonal with entries z^j in the power bases. The log relation M(w-z) is the unit -a_M(w) in multiplicative-coordinate notation: w has positive contact, a_M(w) is a unit. On fs tests the same saturation argument as RA187 makes v the log unit ratio w/z. It yields the displayed polynomial, not the unit equation with a falsely constant a_M(w). We do not apply the constant-monomial derived cotangent formula of RA187 to this variable-unit polynomial without further proof.

To represent the actual log Kummer class of w at precision M, refine the base root order to M^2, so z=r^M. On that ordinary atlas adjoin U with U^M=v. The root of w in the logarithmic group is rU. Under r->xi r with xi^(M^2)=1, z changes by xi^M, v by xi^(-M), U by xi^(-1), and rU is unchanged. These are the actual fppf root-frame maps, including the nonreduced group schemes; the unit-root ordinary Kummer group is the one to which the finite flat theorem applies. This constructs the log Kummer class on the saturated root diagram, retaining the vertical root-frame phase. In particular we are not asserting that kappa_log(z) is globally zero on the original row. The weight section Z^4 is already a unit mu_M section (Z^M=-1), and its k-fold product in the actual bottom coefficient is defined integrally.

For M->2M let z=(z')^2, (z')^(2M)=2, Z=(Z')^2. Then

    w=w'(2-w'),       v=v'(A-v'),       A=2/z'=(z')^(2M-1).

The notation 2/z' denotes the displayed integral polynomial, not inversion of z'. The map from the pulled-back D_M to D_(2M) has the exact monic quadratic presentation

    v'^2 - A v' + v = 0.

Indeed substitute v=v'(A-v') into E_M(z'^2 v)/2. The polynomial identity

    E_M(w'(2-w'))=E_(2M)(w')

shows that the resulting defining polynomial is v'^(2M)+a_(2M)(z'v'). This is an identity before imposing the row equations, in the p-torsionfree base. It proves the claimed finite free quadratic description by elimination. In particular the norm of v' is v, with no division by the degree.

For use with the original proper trace, the ordinary power-row normalization of AP164 extends to this monic polynomial: use the universal monic polynomial map on P^1, homogenized with its leading coefficient 1 (or use a unit coordinate change for a unit leading coefficient). The source and target over the smooth universal polynomial-parameter base have the same relative dimension; the oriented graph construction fixes the point at infinity. The same prim adjunction and weight-zero mapping-space discreteness argument as AP164 makes the normalized trace unique there. Compositions of monic polynomial maps fix the point class, so their normalized traces agree on the universal connected parameter base, with the unique homotopies there. The same applies to unit coordinate changes preserving the infinity section. Pull back these constructions by the actual finite flat monic polynomial presentations; this is the proper base-change construction of AP164, not a new general non-strict log transfer theorem.

For the quadratic unit norm use the universal ordinary base p-completion of Z_2[A,v^(+/-1)] and source v'^2-A v'+v=0. The source is smooth before completion by elimination of v, with v invertible; the base is regular normal and Pic=0 by the polynomial-localization and p-adic Nakayama argument of AP165. Generic étale norm of the actual unit v' is v. Thus AP165's weight-one injectivity on the universal base proves the integral norm there. Its continuous comparison path is unique by vanishing of the continuous weight-one H^0 (the universal domain embeds in its characteristic-zero fraction field; a compatible tower of p-power roots of unity would also specialize to the point A=0,v=1 over Z_2, where it is trivial; equality to 1 after specialization of a root of unity implies equality in the domain). Finite reductions and actual base changes of the universal homotopy give the required finite norm paths also on singular bases. The actual norm of root coordinates is compatible with unit changes: on a common further root atlas choose an M-th root r' of z', and r=(r')^2 of z. The norm of r'U' is (r')^2 Norm(U')=r Norm(U'), and the unit norm identity is the one just proved. This gives the vertical phase compatibility as well, rather than deleting the vertical factor. The polynomial normalization and these multiplicative torsor identifications are natural on the displayed root-frame diagrams.

It follows, by the projection formula and Z^4=((Z')^4)^2 under coefficient reduction, that the actual isolated cyclotomic row has a coherent integral saturated transfer system at two. This constructs the integral class with generic realization exactly the modified cyclotomic moment of AP42/AP48, retaining the single row and its coefficient -1/(4k!) after the fixed clearing. The odd and dyadic constructions do not claim a new primitive generator formula (AP48 already gives the dyadic generator in its true integral local lattice).

## 4. Actual reference and monomial terms, and what is not identified

At each finite precision on the saturated Kummer gauge the short exact sequence

    0 -> Sym^k H_M(1) -> Sym^(k+1) H_M -> Sym^(k+1) Top(H_M) -> 0

is the actual exact sequence of locally free coefficients over the mod-M ring, using ordinary multiplication by the common bottom for the left arrow (with the given twist). It is exact by the split local vector-bundle calculation. The connecting morphism of the actual polynomial top section e^(k+1) supplies the reference R after AP34/42's fixed normalization 1/(2(k+1)), not a division in the finite gauge. On synchronized nodes e=e_0+m e_r the cleared reference classes have the actual polynomial finite-difference identity. Taking the consecutive (k+1)-st difference of e^(k+1) gives (k+1)! e_r^(k+1), hence the RA158 uncentered secondary term (k!/2) delta_std(e_r^(k+1)) in the rational normalization. The integral equality before normalization is a polynomial identity of actual top sections and their connecting maps; no arbitrary scalar reference replaces the relative-unit contribution.

The original finite theta monomial factors in AP34/42 are q^a (-Z)^b times their actual signs, with integer exponents (the reindexing after multiplication by the smoothing integer also contributes such factors). Each is a genuine log element on its saturated row. In its root coordinates it is z^j times an actual unit v, with j possibly negative in the groupification. On a further root atlas z=r^M represent its log Kummer class by U^M=v, with logarithmic root r^j U; retain the corresponding root-frame action. It therefore has an actual finite higher weighted morphism and the corresponding normalized monic trace on this diagram, including the signs and weights. This constructs the finite monomial row maps, not just the residue of their logarithms.

There is an essential unresolved step here: AP42's full rational identity of the monomial moment with the normalized reference uses residue, monomial inversion and the characteristic-zero Tate product comparison. It does NOT identify the integral homotopies of that sum with this reference gauge connecting map. In particular a generic equality of the higher finite moments is not an injectivity theorem for their gauge mapping complexes on singular supports. Nor does the separate positive-row and zero-row compatibility prove the complete original theta moment distribution across all raw charts: transitions of the original torsion division scheme can mix rows, and the original nonunit ideal, log phases, and homotopies must be retained. No omitted monomial gauge correction is declared zero. This is the exact residual normalization/transfer lemma.

For the characteristic-zero lisse boundary where the original row restriction is defined, the constructed maps realize precisely the original finite étale row transfers by the above normalization. RA175/179 and AKS33 transport these finite lisse diagrams and their compatible product/transfer coherences to the algebraic torus witness. The reference/relative-unit and constant contributions must remain there; positive-order terms restrict trivially by the actual formal-unit roots in RA175. This uses the genuine row formulas on the arithmetic series antecedent, not a fictitious map specializing the formal Laurent field at an arbitrary classical p-adic point. We have not constructed the two original integral marked cup nullhomotopies or identified the whole original noncompleted higher supported gauge, including its nonflat comparison RA187. The finite signed determinant cancellation does not erase the positive marked-line charge or the free quotient of the joint coefficient.

### Publication refresh: scope of the zero row and AP170 overlap

The dyadic saturation of §3 is on the log chart recording the actual vertical element w=1-Z along with the base root. It is an explicit choice of logarithmic carrying chart and its universal unit ratio; it does not assert that the independently defined original raw theta gauge already has that log structure or that its source ideal is replaced by (w). Only actual pullbacks of the old source ideals are used. The C33 publication at 73df2e55bd94434ccc7ae684966b1aaf08eb5099 independently proves the integral positive-order tail (AP170, with e=1 on the original base) and its ordinary raw Kummer obstruction. Credit the overlap in §1. The dyadic quadratic unit-ratio transition and the above isolated cyclotomic construction are distinct contributions.
