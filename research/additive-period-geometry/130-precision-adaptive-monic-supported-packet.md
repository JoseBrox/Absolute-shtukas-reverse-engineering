# AP197 — Precision-adaptive monic replacement carrying the actual reduced weighted trace

C41 / C-041. Main CP085 c62783876819e311faf8730f06d6e0cf69c45078, start C40 b5fdc5cb4ff16501f10e49de711573f981c4e91d. Inputs AP164–166/171/177/195, RA187/192/196/203/205 (E28 1ddf14964b1b69805d27f1ccf7f0313ad357d385), S-Alex.1 (cddcb9bc282d7e141296f5f846d0efb9b2abfa6f), IR36/40/41. This constructs a different, actual regular two-equation source at higher geometric precision and fixed output precision, with an exact weighted monic transfer. It is not a map to the excluded original single-Cartier logarithmic support. AP198 extends its positive theta factors and computes their common order. The original source-ideal and two-mark comparison remains a separate requirement.

## 1. Actual precision-adaptive order

Work on one of the three original p=5 Tate charts, with the actual varying t=5^d u, nome q=t^2, d in (1,5,2). All equations below may be used over the actual first-order p-flat disk of AP171 and its finite flat root extensions; specialize to the given marked value only to take DVR lengths. Set M=5^n, L=5^N with 1<=N<=n, g=M/L, r^M=5 and r_L=r^g. At geometric row index l, 0<l<2M, sign eps, write
    v=d l, b=r^v, a=eps u^l,
    C=B[Z]/(Z^M-b^M a), D=B[V]/(V^M-a), Z=bV.
Include the actual finite flat coefficient-splitting base T_M^M=u^2, with T_L=T_M^g. All three top coordinates have their own corresponding units; we display the row for the chosen channel. Nothing sets the three endpoint periods equal.

Put Y=V^g. Define the actual intermediate source
    A_L=B[Y]/(Y^L-a),
    C_g=A_L[Z]/(Z^g-b^g Y).
The maps from C to C_g to D are the genuine polynomial maps Z->Z->bV, Y->V^g. In particular C_g is finite free of rank g over A_L; A_L is finite free of rank L over B. The first is a monic power row over the unit-root lower algebra, and the second is a monic unit-root row. The saturated D is also finite free of rank g over A_L via V^g=Y. The common base B includes any needed actual splitting parameters.

The C_g basis over B is Y^i Z^j, 0<=i<L, 0<=j<g. Its inclusion into D is diagonal in the corresponding V^(gi+j) basis, with entries b^j. It follows directly, or by S-Alex.1 (credit Alex for the general reconstruction), that C_g is the smallest intermediate algebra containing the raw C and the reduced root section (V^4/T_M^(2l))^g: gcd(M,4g)=g. This is a minimum among algebras required to contain that actual element, not among arbitrary cohomological representations of the integrated cup. At N=n it is exactly D; at N<n it is a genuinely intermediate source.

## 2. The actual reduced weight section is pulled back from A_L

The reduction of the original M-torsion section to L has top 2l mod L and bottom
    eta_L=Y^4/T_L^(2l),    eta_L^L=1.
This is the actual p^n to p^N map of the split truncated group: the unit-root coordinate is raised to g, the component label is reduced, and the T_M splitting root becomes T_L. In particular no extraction of a nonunit root on C is used. Retain the three original top lines and their common bottom. Write X_i for the selected top and B_tate for the bottom; the reduced section is
    s_L=(2l mod L) X_i + [eta_L] B_tate.
Brackets denote actual finite Tate sections, not multiplication by an ordinary unit. It is defined on A_L and pulls back to C_g and D. The weight-four symmetric product s_L^4 is an actual finite gauge map by AP171, since 4! is a unit. The equality is of genuine ordinary finite group/gauge maps before taking cohomology. For the other endpoints use the other actual u_i and their own roots, keeping their original split-gauge transition maps. No new classification of higher weights by finite flat group schemes is used.

The literal first unit 1-Z is a unit on C_g, since Z^g=b^gY is topologically nilpotent. Its actual weighted cup at L is therefore defined on C_g with the same pulled-back base gauge as on D. The ordinary finite scalar Kummer class is the original one, not an interpolation of generic branch values.

## 3. Exact integrated equality on the two monic sources

On the specified ordinary solid syntomic gauge and regular scalar evaluation tests of AP164/165, take the normalized monic trace for C_g over A_L and that for D over A_L. The actual norm identities are
    N_(C_g/A_L)(1-Z)=1-b^gY=N_(D/A_L)(1-bV).
They follow directly from the monic equations. The corresponding syntomic Kummer traces, with their actual norm paths, are the AP165 universal normal-base identity pulled back along the actual parameters. In particular the statement does not infer generic injectivity on C_g. One may prove it first over the universal p-complete polynomial base with Y invertible, b a parameter and 1-b^gY inverted, where the normal-base weight-one argument of AP165 applies. Both normalized trace identities are continuous there, with the specified homotopies; their finite reductions and pullbacks give the identity here.

Since s_L^4 is pulled back from A_L, the actual projection formula gives equality of the two transferred weighted classes:
    Tr_(C_g/A_L)(s_L^4 K_L(1-Z))
     = s_L^4 K_L(1-b^gY)
     = Tr_(D/A_L)(s_L^4 K_L(1-bV)).
The formula means an equality in the actual finite base coefficient cochains (with the norm homotopy obtained as above), including each of the five Tate sectors and the common final Tate twist. Composing with the monic trace A_L->B gives precisely the reduction of the prescribed strict integrated row output at modulus L. No scalar division, no auxiliary degree normalization by g or M, and no new choice of weights. The trace on the unit is g on each intermediate monic map.

There is an actual regular support realization of this operation **over B**, different from the original support over P^1_B(Z): first use the regular degree-g monic divisor of P^1 over A_L, then the degree-L unit-root divisor of P^1 over B. Equivalently the two original equations are a regular sequence in the affine product chart with coordinates Y,Z (their monic equations justify the Tor-independent presentations). Each scalar regular Cartier Thom/Gysin and projective-line integration is the specified one of AP125/164 on its verified ordinary relative tests. Their composite gives the actual iterated proper supported transfer and its two native maps at those tests. Tensor with the actual dualizable coefficient pulled back from A_L or B only using the verified projection formula. This uses the genuine normal orientation, and realizes the weighted output in a higher, two-equation source; it is not a claim that the original one-generator logification has that source or the same Gysin shift. In particular it does not produce a natural proper-source lift over the old X required by IR36, or a class on its old raw support with IR41's prohibited trace. It changes the support and (when N<n) the geometric division level. This is why the construction does not contradict those tests.

The common second-root torsor on C_g is the actual W^M=1-Z, not a new unrelated unit. Its reduction W_L=W^g gives W_L^L=1-Z. The norm on the genuine L-root torsor under a monic degree-g map can be defined by determinant norm on its Weil restriction: N(W_L)^L=N(1-Z)=1-b^gY. The unit-root torsor is finite locally free and the norm on its Weil-restricted points is multiplicative by determinant. The actual Kummer trace identity and its path are supplied by AP165's universal normal-base argument; we do not need to assert that the Weil restriction itself has a local section over every base or gives descent of every higher map. It does NOT turn the source with W adjoined into the old source without W, nor infer descent merely from the triviality of a cup after adjoining W. Keep the actual W-root diagram, both coefficient endpoints and the norm paths. In a nonflat higher mapping problem their descent is an additional condition.

## 4. Actual mixed division rows and lower source equations

For fixed L and higher M write the original index l=l_0+2L j, 0<=l_0<2L, 0<=j<g. This is the actual division-row indexing of RA192, for either moving sign or the isolated even rows. The low normalized coordinate is
    Y_0=u^(-2j)Y,    Z_0=r_L^(d l_0) Y_0.
Indeed Y_0^L=eps u^(l_0), and Z^g=q^j Z_0 on C_g. The reduced section on A_L becomes exactly the lower section: eta_L=Y_0^4/T_L^(2l_0), because the numerator acquires u^(8j) and the denominator the same unit via T_L^L=u^2. The top label reduces correctly. This verifies the actual nonunit wrap and retains the original two Frobenius endpoint parameters individually. At fixed L we can compare the monic integrated outputs on their COMMON lower unit-root divisor, including the mixed indices; we do not need an integral raw map Z=q^(-j)(Z')^p between successive unsaturated rows. AP198 applies this comparison to the full positive theta factors and the norm transitions.

Here is an exact source-ideal interface, not an identification of all original higher ideals. If a specified lower source equation F(Z_0)=sum_(m=0)^e f_m Z_0^m has degree e, its actual integral homogenized expression on the mixed source is
    Fhat(Z)=sum_(m=0)^e f_m q^(j(e-m)) Z^(gm) = q^(je) F(Z_0).
This is RA196's factor, now an actual identity on C_g with its genuine map to the lower unit-root chart A_L. If an evaluated scalar/coefficient map with that actual ideal action is supplied, projection formula along C_g->A_L carries its action with precisely this factor. A source equation pulled back from the common base requires no such extra factor. The inclusion C->C_g also retains any specified original raw polynomial as its genuine pullback, without reducing multiplicity. But there is no assertion that either original theta/source ideal is one of these specified polynomials or that a general ideal multiplication is a syntomic weight-zero operation. The actual two marked maps and their homotopies are not identified by the displayed coherent equation.

## 5. Exact cost, second-root comparison and higher ordinary Tor

For the lattice comparisons, at a root DVR with r^M=5 the normalized p-valuation lengths (not divided by rank) are
    length(D/C_g)=v(g-1)/2,
    length(C_g/C)=v(M-g)/2.
Indeed C_g has coefficient r^(v(j mod g)) in the V^j basis, while C has r^(v j). Both lengths are exact, and their sum is the original raw-to-normalized cost. Per rank M the cost of the new source relative to C is v(1-1/L)/2. Thus at fixed L it has not made the original residue comparison cost negligible by taking n large. The residual conductor (C_g:D) is b^(g-1)D, by multiplication by V shifting every residue to g-1. The raw inclusion remains injective, not flat.

With the **actual original** monic W^M=1-Z adjoined to both orders (and the same base change on C), each module quotient has M copies of its original power-basis factors. The conductor extends to the indicated W-ring, by the coefficientwise test in S-Alex.1. At coefficient reduction p^P, P>=1, the comparison D/C_g contributes two groups, degrees -1,0 of the derived reduction, each with normalized length
    L sum_(j=0)^(g-1) min(P,vj/M)
before the W root, and M times this after it. The comparison C_g/C analogously has both lengths
    sum_(j=0)^(M-1) min(P,v(j-j mod g)/M)
and M times this after W. The use of P distinct from N is deliberate: all reductions are derived, even when P=N. For clarity these lengths are at a specified flat root-DVR evaluation of the coefficient equations, with ord(p)=1 and r^M=p. If one keeps the full finite free splitting algebra over the root DVR instead of evaluating in a common splitting DVR, the same actual cyclic B-module factors contribute its free rank as an additional length multiplier; no global field or discriminant cost is omitted by this local normalization. The decompositions before taking lengths are D/C_g = direct sum_{j=0}^{M-1} B/(b^(j mod g)) and C_g/C = direct sum_{j=0}^{M-1} B/(b^(j-j mod g)) in the indicated bases. These costs cannot be canceled because they occur in different degrees.

The ordinary derived self-overlap D tensor^L_Cg D has all the positive Tor of RA187 with g and b in place of M and b (base A_L). Explicitly
    Tor_0 = D + (D/b)^(g-1),
    Tor_(2i+1) = D/b^(g-1)       (i>=0),
    Tor_(2i) = (D/b)^(g-1)      (i>=1).
To check, use the actual g by g monic companion matrix for V^g=Y and the matrix factorization of Z^g-b^gY; after tensor with D and unit rescaling the two maps are b V(1-S) and (b V)^(g-1) sum S^j, where S is the cyclic permutation of g positions. No division by g. This is RA187's actual periodic resolution over A_L, which is p-flat and b-regular. For g=1 the comparison is identity and the positive groups vanish. With the common W-root these formulas flat base change to the W-ring (the root equation is monic over C_g). Thus there is no erasure of persistent higher Tor simply because the reduced weight section descends. For the raw C->D comparison retain RA187 with M unchanged; we have not computed a higher-excision theorem factoring through C_g.

## 6. Exact conormal test of a normalized return to the original support

On the actual two-variable ambient chart over B let
    f_1=Z^g-b^g Y,    f_2=Y^L-a,    t_raw=Z^M-b^M a.
The original total Cartier equation is retained by the exact identity
    t_raw=G f_1+b^M f_2,
    G=sum_(h=0)^(L-1) (Z^g)^(L-1-h)(b^gY)^h.
On C_g, G=L(b^gY)^(L-1). The actual relative conormal map from the original single quotient to the two-equation quotient, relative to their common ambient ring, is therefore
    e_t -> L(b^gY)^(L-1) e_1 + b^M e_2.
This follows from the functorial regular-quotient cotangent presentation (conormal shifted [1]), and remains true after the common monic W-root extension and the relative base changes of the displayed equations. No assertion about absolute base differentials follows; they are retained separately. The two equations are not replaced by a single reduced factor.

At the actual root DVR test the ideal of coefficients has normalized p-valuation
    delta = min(v, N+v(1-1/L)).
Indeed Y is a unit, v_p(L)=N and v_p(b)=v/M, so the first coefficient has valuation N+(L-1)g v/M. This is an exact principal ideal on the common chart since L=p^N=r^(MN). A normalized linear return on this conormal, required to send the displayed image to p^j times the original generator, is possible integrally exactly when j>=ceil(delta); at finite modulus p^P it requires j>=min(P,ceil(delta)) (allowing the zero normalization). In particular at the required reduced output precision P=N the entire map on these degree-zero conormal modules is zero whenever v>=N. For v<N its possible scalar returns have exact p^v divisibility. This is a distinct source-ideal cost: the new source carries the reduced weight and trace but does not give a primitive ordinary inverse on the original Cartier direction. It is a test of that stipulated linear conormal return, not an obstruction to every higher trace-specific comparison after extra Gysin integration.

The construction therefore delivers an actual different iterated supported source with the prescribed integrated finite row output and complete monic local cost, at geometric level M and output L. It is not yet a fully admissible comparison to the original higher total-Cartier/log problem. In particular IR36/41 and AP194/RA205 remain binding for a return to their stipulated realization. The two original endpoint/source ideals and actual simultaneous marked mapping fiber need a new map, not just equality of normalized integrated output. No central promotion.
