# CP-A51 supplement — Native graded Tate coefficient and actual precision-adaptive monic packet

Companion to [CP-A51](CP-A51-modified-field-and-native-packet.md), A-042 / F0.7b. Use [AKS18–19](../research/grh-comparison/86-global-kummer-root-stack-and-degree.md), [AKS22–23](../research/grh-comparison/87-three-channel-kummer-compression.md), [CP086-G](../research/intrinsic-comparison/graded-lattice-chains.md), S10.2–3/6 and C41/AP197–199. Credit these for the root stack, periodic chain/dual laws, original monic packet and scalar norm, common order, actual period columns and phase/Fourier calculations. The new realization is on the *unsplit finite flat root algebras and group schemes*. Selecting a splitting-field point or a generic matrix is not a substitute. No external ATG/ACH comparison inequality, or conclusion of a conditional Vojta theorem, is used.

## A268. Actual finite Tate coefficient, native Cartier phase and split-point comparison

Fix a local Tate chart, A=Z_p (or an actual complete DVR with the indicated uniformizer), actual half-nome t=p^d u_0 with u_0 a unit, q=t^2=p^D U, D=2d, U=u_0^2. Work with the untwisted Tate 1-motive of AKS23. If a quadratic splitting twist of the elliptic curve is needed, use the actual split Tate chart and retain the twist on the elliptic representation; the even symmetric fourth coefficient is insensitive to that twist. No assertion that a nonsplit curve's full rank-two torsion is the untwisted one over the original field.

At finite coefficient level N, use the actual root stack [Spec B_N/mu_N], B_N=A[r]/(r^N-p), r of grade1, as in CP086-G. The original Kummer extension H(q)[N] on the generic field is the group of pairs (a,w) with w^N=q^a, modulo (a+N,q w)=(a,w). On the chart define a finite flat group scheme with components a=0,...,N-1,
$$
\mathcal H_{q,N,a}=\operatorname{Spec} B_N[x_a]/(x_a^N-U^a).
$$
All x_a are units. In multiplicative representatives use w=r^{Da} x_a. The group law on the two components a,b is multiplication of x_a x_b followed by U^{-c}, where c=floor((a+b)/N), with target component a+b-Nc. The action of the *divisor stabilizer* is
$$
r\mapsto r g,\qquad x_a\mapsto g^{-Da}x_a\quad (g^N=1).
\tag{268.1}
$$
This is a morphism of schemes/group-scheme actions, not just of geometric points. The powers in the group law match because g^N=1, including wild nonreduced mu_N. Unit root coordinates retain their actual algebraic relations. This is the unit-twisted version of AKS18's positive prime root construction. The descent fixes w over the generic torsor. Thus its generic object is the **original** Kummer extension, not a split representation with valuation phase deleted. A generic section with top a exists iff q^a is an Nth power; its chart representative is equivariant precisely with this stripped-coordinate action.

The coordinate Hopf algebra C is finite free over B_N with homogeneous monomial basis e_(a,k)=delta_a x_a^k, 0<=a,k<N, of grades -Dak modN. Multiplication respects the grading, and the actual coproduct given by the above carries is graded (on a pair of components its monomial coefficient is U^{-ck}, grade0). Antipode and counit are graded by the same component law. CP086-G now gives its genuine periodic lattice chain, all tensor/dual laws, and its actual invariant lattice. This statement concerns the finite flat group scheme and its coordinate algebra; it is NOT an identification of the ordinary symmetric-power Z_p Galois lattice with a finite free B_N-module.

### Retain actual Galois action and phase

On the generic field choose compatible roots of p and U, hence q^(1/N)=r^D T, T^N=U, and a primitive zeta_N. The actual point representation has coordinates (a,b) in (Z/N)^2, with action
$$
\sigma(a,b)=(a,\chi(\sigma)b+a\kappa_N(q)(\sigma)),\qquad
\kappa_N(q)=D\kappa_N(p)+\kappa_N(U).
$$
This includes inertia and the cyclotomic/Frobenius action. It follows directly by applying sigma to the multiplicative representative q^(a/N) zeta_N^b. Formula (268.1) is the descent action compensating the divisor root, not this Galois action. In particular removing the unit Kummer cocycle would change the actual representation. The precision maps for N'=gN, r_N=r_N'^g, T_N=T_N'^g, are the genuine Kummer multiplication/reduction maps on the top and root coordinates; their degrees scale by g. This is a precision/refinement law and not an asserted Frobenius arrow of the original syntomic gauge.

On the group scheme the usual alternating Tate/Weil pairing in one orientation is
$$
e_N(P_a,Q_b)=x_a^b/x_b^a.
$$
It is an Nth root of unity since the Nth powers cancel. It is independent of the original top representatives after the period equivalences, bilinear by the carry law, and of grade0 by (268.1). On a faithfully flat unit-root splitting of U it is the standard perfect pairing of the constant top and mu_N, so is perfect in Cartier duality. There is also a direct coordinate proof requiring no extra split-point cover: its kernel element in C tensor C is
$$
P=\sum_{a,b} e_{(a,b)}\otimes U^{-b\,1_{a>0}} e_{(b,-a\bmod N)} .
$$
Each term has total grade zero. Contraction of P by the dual basis vector for (a,b) is the indicated monomial of (b,-a) with a unit scalar. Thus this is a genuine graded B_N-linear isomorphism C^vee -> C, with the original phase retained. Its perfectness and the Hopf pairing can be checked directly from the group law. This is a positive native Cartier phase, not a free trace pairing on arbitrary arithmetic coefficients.

The comparison to the ordinary dual of the coarse invariant C_0 is nevertheless not always perfect. The native Cartier map identifies C_0 with (C^vee)_0, and the next natural injection into (C_0)^vee has elementary exponent1 exactly for the nonzero grades, by CP086-G G4/G6. Write n0=#(a,k) with N|D a k. The exact length of this comparison is N^2-n0. For N=p^n and m=n-min(n,v_p(D)),
$$
n_0=p^{2n-m}(1+m(1-1/p)).
$$
Indeed for a of valuation r<m there are (p-1)p^(n-r-1) choices and p^(n-m+r) allowed k, and for a divisible by p^m all k work. The age is (N^2-n0)/2 by grade negation. Thus the per-rank finite cost of this native coarse duality is at most one prime uniformly in the wild level; the unit factors have not been replaced by 1. This is an exact B-module comparison on the Hopf algebra, not the global Hodge metric or supported cup degree.

For comparison only, over a field containing the actual split points the matrix of their Weil phases has entries zeta_N^(b a' - a b') on the group (Z/N)^2 in each slot. This is the *actual* perfect cross-character phase of S10.2 with m=N^2, not an unsigned code. Its rational rank is N^2 and all nonzero singular values in standard coordinate metrics at infinity are N. By S10.3 it is a permutation of a product of two Fourier matrices, with elementary exponents the pairwise sums of the two cyclic Fourier exponents. At N=p^n its residue rank is one, maximum Smith exponent 2 ord(N), and total Smith length N^2 ord(N). Thus native graded Cartier duality and the split-point phase matrix are genuinely different integral maps, even though they encode the same generic perfect pairing. No cheap split-point replacement follows from equality of ranks. This calculation uses the indicated standard metrics, not the project's original CB100 line metric.

## A269. Native graded realization of C41's actual monic packet and exact coarse costs

Use AP197–198 on the actual p=5,k=4 charts with depths d=1,5,2, smoothing C_s=13, geometric precision M=5^n, output L=5^N, g=M/L, r^M=5. The proof of the graded cost identity works at every odd p with its same monic data. Use the full actual unit-root algebras before evaluating at a splitting-field component:
$$
T_M^M=u_0^2,\quad V^M=a=\varepsilon u_0^l,\quad
b=r^{v},\ v=dl,\quad Z=b V,\qquad
T_L=T_M^g,\quad Y=V^g .
$$
Here a is the actual signed row radicand. The correct native grades relative to the divisor action of mu_M are
$$
\deg r=1,\quad \deg T_M=-2d,\quad \deg V=-v,\quad
\deg Z=0,\quad\deg Y=-gv,\quad\deg T_L=-2dg
\quad\bmod M .
\tag{269.1}
$$
These are forced by retaining the original Kummer periods under generic descent: T_M is the stripped coordinate of the root of q, and V is that of the signed root of t^l. Indeed if T_M were assigned grade b_0, the generic descended invariant generator would be r^(-b_0 mod M) T_M and its Mth power would have valuation (-b_0 mod M) modulo M. Thus the original period q forces b_0=-2d; the row period forces deg V=-v. This is not permission to change the original unit class or to choose a different Galois phase. The choice with grade zero on unit roots is a different descent of the period, except when the prescribed valuations vanish modulo M.

Every monic equation in C41 is now homogeneous. Include T_M on both sides throughout. In the notation of AP197,
$$
 A_L=B_M[T_M,Y]/(T_M^M-u_0^2,Y^L-a),\quad
 C_g=A_L[Z]/(Z^g-b^gY),\quad D=A_L[V]/(V^g-Y).
$$
The original raw order C has Z^M=b^M a; the maps C->C_g->D are graded. The second root W^M=1-Z has grade0 and extends these actual maps. All these are finite free graded B_M-modules, even when their unit-root algebras are nonreduced in the special fiber; CP086-G applies without evaluation or division by M. This provides periodic chains on the actual monic **order** diagrams, not a replacement by their normalizations.

The reduced section of the original Tate coefficient is
$$
\text{top}=2l\bmod L,\qquad \eta_L=Y^4/T_L^{2l}.
$$
Its root-of-unity factor has grade0 by (269.1), and eta_L^L=1 by the prescribed radicands. This is precisely the finite Tate point obtained from the multiplicative representative Z^(4g), whose Lth power is q^(2l). Reducing the top representative uses the usual period carry; it changes the stripped coordinates by the corresponding unit power and not the phase. Thus the section map to the actual finite Tate group scheme of A268 is equivariant under the pulled-back divisor action (the L-level grades are refined by g). The nonzero section is retained, not an average of its unweighted root orbit.

Every one of AP198's actual ordinary positive theta factor arguments has the form X=lambda_j V^e with
$$
\lambda_j=r^{w_j}\cdot\text{the specified base unit},\qquad
(w_j,e)=(dl,1), (d(2M-l),-1), (dl_s,13),
              (d(2M-l_s),-13),
$$
or the indicated q^m translate; l_s=13l mod2M. In each case w_j-e v is a multiple of M. Hence all X have grade0, and the actual Kummer units 1-X are invariant, including the q-shifted factors. Their root torsors have grade-zero root variable. The monic sources
$$
C_{(\lambda_j,e)}=A_L[X]/(X^g-\lambda_j^g Y^e)
$$
and their maps to D are graded. The positive factor norms in AP197–198 are now actual equivariant norm identities:
$$
N(1-X)=1-\lambda_j^gY^e.
$$
Finite-free trace and determinant norm commute with the action by functoriality under base change; this uses the actual algebras and group-scheme action, not split characters. The scalar Kummer norm path is the AP165 path on these same monic diagrams and is functorial. The root-section map just constructed and its generic symmetric-four weight are preserved by this pre-integration realization. The integrated scalar weighted formulas follow on AP171/AP197's existing evaluated gauge hypotheses, wherever that actual pulled-back gauge is supplied equivariantly. No claim is made that the Hopf algebra is itself the symmetric-four dualizable gauge.

This argument also gives a grade on the genuine AP198 common intermediate order with all factor coordinates. Its homogeneous basis over A_L is r^(m_i) V^i, where m_i is the shortest-path exponent in AP198 (i modulo g). It is stable under the action since the generating X's are invariant and all of A_L is graded. Adjoining W again uses its original monic relation of grade zero. All original log-monomial/reference and isolated terms remain separate, as in C41; the positive packet result does not supply their higher support comparison.

### Exact normalized index and both derived quotient lengths on the native invariant orders

There is a stronger cost statement than a uniform bound. Include the full T_M algebra of rank M, with the correct grade in (269.1), not a chosen root in a splitting field. All four orders C,C_g,H,D over B_M (H the AP198 common order) have homogeneous monomial bases, indexed by i,j in [0,M-1], of the form
$$
r^{e_j} T_M^i V^j,\qquad
e_j=vj,\quad v(j\bmod g),\quad m_{j\bmod g},\quad 0
$$
respectively (using the indicated monic identifications). These e_j are nonnegative and decrease along the successive inclusions. Their grades are e_j-2di-vj modM.

For any of these inclusions write a_j for the difference between source and target exponent e_j. On B_M the elementary exponent is a_j repeated M times. On the invariant A-lattices the elementary exponent on (i,j) is exactly
$$
\left\lfloor\frac{(2di+vj-e_j^{\rm source}\bmod M)+a_j}{M}\right\rfloor.
\tag{269.2}
$$
Indeed multiply source and target monomial by the least nonnegative complementary grade; their difference in r-exponents is the indicated multiple of M. This is the actual coarse comparison diagonal, not an upper bound on a different matrix.

Put delta=gcd(M,2d). For odd p and M a p-power, delta divides d, v and every m_i (the actual nonnegative costs in AP198 are all divisible by d). Hence delta divides a_j and all grade shifts. As i runs through the full T_M basis, the residue 2di+vj-e_j is uniformly distributed on the multiples of delta modulo M, each with multiplicity delta. Write a_j=M q_j+r_j, 0<=r_j<M. For each fixed j, the actual coarse elementary exponents are
$$
q_j\text{ with multiplicity }M-r_j,\qquad
q_j+1\text{ with multiplicity }r_j .
\tag{269.3}
$$
The divisibility by delta makes this floor-count exact. Thus their total sum is a_j. For every integer auxiliary precision P>=0 their truncated sum is exactly
$$
(M-r_j)\min(P,q_j)+r_j\min(P,q_j+1)=\min(PM,a_j).
$$
Consequently the full coarse index and **both** H^{-1} and H^0 quotient lengths after derived reduction modulo p^P are exactly the original B_M lengths normalized by M, with the full unit-root rank multiplier included. The proof uses the actual diagonal multiplication resolutions; degree-zero invariants are exact and p is homogeneous of degree0, so derived reduction of these quotient diagrams is compatible with taking invariants. This does not imply equality of full higher self-overlap Tor, which C41/E29 retain.

For example with the T_M rank multiplier the normalized lengths of C->C_g and C_g->D are M v(M-g)/2 and M v(g-1)/2; C->D is their sum M v(M-1)/2. Both raw costs remain, including AP197's nonzero raw return charge at fixed L. With H replace the differences by the actual m_i as above. Adding the original W^M=1-Z multiplies ranks, lengths and truncation counts by M, since its powers have grade0. Thus the native passage neither incurs a split-point Fourier overhead nor cancels these original finite costs. There is no independent archimedean cost bound here.

native_packet.js verifies the grades on all four actual positive factors for 2562 rows at M=5,25,125, all indicated L and three original depths, and the shortest-path costs, 2,649,150 coarse exponent/cost checks (full T-index enumeration at M<=25 and selected l=1,2,13 at M=125), 97,740 truncated sums, 48,825 Cartier/dual phase cases. The preceding formulas prove all levels, not extrapolation from those checks.

### Negative control: grade-zero unit roots give a false equivariance test

The correct action (269.1) is essential. For comparison, give the unit roots V,T_M degree zero while retaining r of grade1. This is not the original generic Kummer descent of q and the row unless its valuation is zero modM. On the reduced action ring in characteristic p
$$
R=k[r,V,g]/(r^M,V^M-\bar a,g^M-1),
$$
the ratio of the transported unit to the old unit is (1-g^v r^v V)/(1-r^v V). All Mth powers in this Artinian local coefficient ring are constants (over a perfect residue field), and its Picard group is zero. Its Kummer class has exact order p^s, where s is the least nonnegative integer with v p^s>=M. Indeed its p^j power differs from1 by the nonzero term (1-g^(v p^j)) r^(v p^j) V^(p^j) divided by a unit whenever v p^j<M. In g=1+h, h^M=0, the lowest exponent in g^(v p^j)-1 is p^(v_p(v)+j), at most v p^j; hence the product is nonzero in the monic power bases. For v p^j>=M the ratio is1. Its nonzero powers are not constants. This proves an obstruction even to an equivariant Kummer torsor without assuming its second-root variable homogeneous. On the actual l=1 full positive smoothed product the factor at w=d is unique (l_s=13 mod2M and the negative partner are both greater than1); its multiplicity is prime to5. All other terms have higher r-depth, so the same lowest-term proof gives the exact same obstruction on that characteristic-five action test. The negative control is not a no-go for (269.1): with the correct inverse divisor weights X is invariant and the ratio is literally1. It is also not a vanishing assertion on A240/RA206's *different* ordinary thick-overlap obstructions, which are retained.

## A270. Actual flag maps, common-bottom relation and precise remaining Frobenius gap

There is an exact native map criterion for two of the original local Tate Kummer extensions. For H(q_i)[M]->H(q_j)[M] preserving the specified bottom/top, with top multiplier a and bottom multiplier b modulo M, the generic necessary and sufficient condition is
$$
 a\kappa_M(q_j)=b\kappa_M(q_i).
\tag{270.1}
$$
This is the ordinary comparison of extensions. It is also exactly sufficient for extension to the native root-stack group schemes just constructed. To prove this without guessing a grading, take a root C^M=q_j^a/q_i^b in the original local field, and write C=p^k C_0 with C_0 a unit, k=(aD_j-bD_i)/M an integer. In multiplicative representatives the actual map is (t,w)->(a t,w^b C^t). Changing t by M changes the representative by q_j^a, as required. In stripped coordinates the formula is x_j=x_i^b C_0^t, followed by the unit-period factor for reducing a t modulo M. The r-powers cancel because aD_j-bD_i=Mk, and the grade agrees by that same equality. Thus it is a genuine morphism of finite flat equivariant group schemes over the original chart. Choices differ by Hom(top,bottom)=mu_M(K); the converse follows from the generic extension identity. The integral map is determined by the generic fiber since the coordinate algebras are torsion-free. This criterion does not identify a general higher gauge morphism with a rank-two flag map.

Recompute the original AT-1 half-nome columns (d,log) from the exact Tate equation in AKS22 using the original cusp coordinates, not arbitrary local S-unit surrogates. actual_periods.js uses BigInt at depth d+16, convergent integral iteration of the actual product f(t), and independent principal-unit discrete exponent extraction mod p^4 (base1+p at odd p, base5 at2). Dividing the exponent of the (p-1)st power by p-1 gives the normalized unit coordinate up to the common p-adic unit relating that exponent to the normalized log. All determinant valuations agree with AKS23:
$$
\begin{array}{c|c}
p&\text{valuations of signed half-nome minors }(0,1),(*,1),(*,0)\\
2&(1,0,2)\\
3&(0,1,0)\\
5,7,17,43&(0,0,0)
\end{array}
$$
The checker verifies the exact relation mod p^4 and the minimum entry valuation zero for every pair. For q_i=t_i^2 the connecting columns are twice the half-nome columns; at2 the sign disappears. Thus the two-column Smith exponents in that pair order are
$$
\begin{array}{c|ccc}
2&(1,2)&(1,1)&(1,3)\\
3&(0,0)&(0,1)&(0,0)\\
5,7,17,43&(0,0)&(0,0)&(0,0).
\end{array}
$$
For modulus p^n the number of admissible multiplier pairs (a,b) in (270.1) is p^(min(n,s1)+min(n,s2)) for the indicated pair of exponents. This is just the kernel size of the actual two-column map over the DVR. 19191 bounded exact scalar-pair tests independently verify those counts where p^n<=49. For odd p, Hom(top,bottom) is zero over Q_p at p-power precision; for p=2 its order is two. Therefore **at p=5,7,17,43 there is no nonzero flag-preserving map between any two distinct original endpoint Tate extensions at any positive p-power precision**, over that original local field. This exact obstruction includes native graded maps (even permitting finite scalar multipliers). It is not a no-go for a common higher coefficient, a trace-specific higher operation, or semilinear Frobenius on the original supported base. Extra field/cover enlargements must retain their costs and are not included in this no-go.

There is also a positive genuine joint diagram on the native category: the common-bottom three-top Kummer scheme of AKS23. Use components a in (Z/M)^3 with stripped coordinate satisfying x^M=product_i U_i^(a_i), grade -sum_i D_i a_i, and componentwise period carries in the group law. The three individual original extensions and their root sections embed as their original top coordinate lines. At odd p the joint valuation/unit map on the finite top (Z/M)^3 is onto (Z/M)^2, because some actual minor is a unit. Its exact kernel is the reduction of the primitive integral relation, a free rank-one Z/M module. At two the joint image is (2Z/M)^2, with the sign zero, and exact kernel order 2^(n+2) when M=2^n. This gives an S10.6 joint-kernel calculation for the actual valuation and principal-unit maps: the image is the product of their individual images (no correlation defect), not a claim about the two original marked cup maps. At odd p the invariant lift of the relation is unique on the generic field (no nontrivial p-power roots of unity), and extends to the native chart by the same root formula as (270.1). In particular at5 the native two-top quotient of AKS23 can be realized using a unimodular pair of actual period columns and the actual unit root solving the remaining relation. Explicitly apply the generalized formula (270.1) with top map from Z/M^3 to Z/M^2 given by that relation, bottom identity; the root compatibility of each column and degree compatibility prove the map of group schemes. Its kernel is the constant primitive relation and its other two channel maps are the actual ones. It does not split the original rank-two Kummer extensions or suppress their nonzero unit phases.

### Precise remaining equivariance and cost obligations

The actual group-scheme/coordinate-algebra realization, all specified positive unit factors, monic maps, scalar norm paths, root sections and refinement maps above are native on CP086-G's root chart. The degree assignments are not freely tunable: changing them changes the generic Kummer descent. In particular the naive grade-zero choice on stripped unit roots cannot serve as a negative control against the correct native packet. Conversely the actual *two* original Frobenius arrows are not the precision reduction or divisor action. Their realization requires a genuine higher gauge on the actual supported base with compatible grading and semilinear arrows (for a stabilizer power map the corresponding degrees must multiply by that power), and the actual two marked cochain maps/nullhomotopies with their original theta/total-Cartier ideals. None of the preceding finite flat group-scheme results identifies the higher symmetric-power syntomic coefficient or its marked mapping fiber with C or its ordinary Hopf dual. The exact S10.6 kernel above concerns the available degree-one Kummer relation only. A map induced solely by a flag map between the original endpoint Tate extensions is excluded at p5; this motivates a genuine trace-specific or larger derived operation. Preserve AP197's original conormal return, AP198's common-order/full Tor and E29's mixed overlap, S-Alex.2–3 and all finite-real metric obligations. No central F0.7b/P0/degree gate passed.
