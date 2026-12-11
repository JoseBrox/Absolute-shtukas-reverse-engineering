# AP171–172 — The explicit p=5 finite gauge and its full two-root relative cotangent defect

C34 / C-036. Pins C33 9a1fdc4d1736e36c1ebd7ea838bfa922a1f686c9; Main CP-079 034aad07367f2936482a58effb79f72dffaf60cb; E24 9ca19bb320bdeadd6cd3a02fefa009ab6db552da. Credit AP160–166 and RA182–183 for the finite flat group and monic trace constructions, AKS31/33 and RA178 for the two-root and relative support inputs. The following completes an explicit split-gauge finite-row calibration and computes all its relative derived exterior defects. It is not the identification with the original independently given non-strict supported FW–Nygaard complex.

## AP171. Actual p=5 finite coefficient maps at M=5 and 25

Use the active AT-1 cusp x=215/96, and its actual three parameters x, x^5, 1-(1-x)^5. On the first-order disk R=Z_5[z]/(z²), replace x by x(1+z) in all three, and use the exact FL4/AKS28 inverse half-nome
    t_i = x_i f(t_i)^(-8)/16,
    f(T)= product_{j>=1}(1+T^(2j))/(1+T^(2j-1)).
The three depths are (1,5,2), and t_i=5^d_i u_i with actual units in R. The fixed point calculation in the companion checker works modulo 5^12 on this square-zero disk. Each omitted product factor is 1 modulo that precision; on the actual small chart the fixed point operator is a strict 5-adic contraction on the normalized units because t_i is divisible by 5^d_i. Thus the fixed point residues identify the actual units, not an arbitrary solution of a finite model. The relative derivative is u_i'(0)/u_i(0), not the derivative of an artificially equal-contact endpoint. The exact results are given below and in the checker output.

At M=5^n (n=1,2) put B=R[r]/(r^M-5), a genuine finite syntomic root atlas. The actual three-channel truncated log Kummer group is ordinary on this atlas with bottom mu_M, three constant tops and unit periods u_i²; its components and their wraps are those in AP166/RA182. To give explicit coefficient coordinates, use the common finite syntomic splitting cover
    B' = B[T_*,T_0,T_1]/(T_i^M-u_i²).
It is faithfully flat. Each T_i gives the actual section of top label 1; subtracting the appropriate power of T_i on each component yields the ordinary direct sum of the three constant tops and the common mu_M bottom. This is a genuine splitting of the truncated group over this cover, not an integral splitting of the original unsaturated log group. The changes of splitting on overlaps are translations by the ratios of the T_i, which are actual mu_M points. Under r -> xi r the group-coordinate changes are the prescribed xi^(-2 sum d_i v_i); keep their full fppf action, not merely their values on geometric residue points.

For the original row of index l>0 and sign eps=+/-1 use D=B[V]/(V^M-eps u_i^l), Z=r^(d_i l)V. Work over B' by base change. Set
    eta_i=V^4/T_i^(2l).
This is an actual mu_M-valued point, because eps^4=1. The original component section with label 2l and root Z^4, after dividing by the indicated log power and the actual wrap, becomes in the split coefficient
    a_i = (2l mod M) X_i + eta_i b.
The notation eta_i b denotes the morphism from the finite constant unit to the finite Tate bottom associated with the root-of-unity point, in additive gauge notation. It is not multiplication of a vector by the ordinary ring unit eta_i. If 2l=v+Mh, the ordinary component coordinate is V^4 u_i^(-2h), which divided by T_i^v is precisely eta_i. In particular every wrap is kept, for both signs and at both precisions.

By Madapusi–Mondal, Theorems 4.3.1, 5.1.1 and 7.1.1, Proposition 8.1.1, these ordinary truncated BT groups and the maps of sections give actual vector-bundle F-gauges over the mod-M syntomification, with their exact cohomology comparison and base changes. Theorem 7.1.1 and Proposition 8.1.1, including their scopes, were rechecked on [arXiv:2509.01573v1](https://arxiv.org/pdf/2509.01573) (printed pp.30,34–35, page images inspected for the cohomology and crystalline statements). We use the finite coefficient ring O_syn tensor^L Z/M and its locally free gauge modules. The tensor and symmetric operations are over this ring, not an underived tensor over Z_5 on killed modules. In this example 4!=24 is a unit, so the symmetrizer (1/24) sum of permutations is an actual idempotent on the fourth tensor power. Its image is the ordinary symmetric vector-bundle gauge. No classification of higher-weight gauges by finite flat groups is invoked.

In the displayed splitting chart the coefficient-valued row morphism of AP166 is now explicit:
    a_i^4 K = sum_(j=0)^4 binom(4,j)(2l)^(4-j)
                  X_i^(4-j) b^j eta_i^(tensor j) K,
where K is the actual degree-one Kummer map of the unit 1-Z (with its final Tate twist). This equality is a polynomial identity of gauge maps after the actual splitting, not an assertion that the cochains of a tensor product split. The gluing maps are the fourth symmetric powers of the genuine triangular changes of splitting. The coefficient on the original pure channel, all five of its terms, and the actual mixed joint coefficient maps are determined by these formulas. Their generic realizations are precisely the original AP34 sections and Kummer cups; no separate choice of a generic weight section is made. Reduction from level 25 to level 5 sends the unit roots T_i,V,r to their fifth powers, so the split section coordinates reduce by eta_i -> eta_i^5 and the top label reduces mod 5; these are the original transitions and preserve the wrap. The AP164/165 monic trace and RA183 construction apply here on the saturated row and on strict pulled-back full-inverse-image-support diagrams, with their already supplied scalar endpoint identifications and genuine perfect-coefficient projection formula. This transports the actual weighted cup map before any equalizer on those diagrams. It does not construct an unlagged target-linear transfer on the original different theta supports.

### A stronger weighted-section obstruction on the literal raw ring

Let C=B[Z]/(Z^M-eps t_i^l) and a=r^(d_i l). The map C->D is Z->aV, and is diagonal with entries a^j in the indicated monomial bases. These facts continue to hold after the faithfully flat splitting base B'. In the split fourth symmetric coefficient, the first-bottom projection of the actual section a_i^4 is the degree-zero morphism into the finite Tate line corresponding to the root-of-unity point
    eta_i^(4(2l)^3).
This projection is available over the raw splitting base because the same ordinary coefficient is pulled back from B'. For multiplication by 5^s the resulting point has reduced V-power exponent
    4 * 4(2l)^3 * 5^s mod M
and unit coefficient. It is in the image of C if and only if that exponent is zero: every positive reduced V-power requires its coefficient to lie in the proper ideal (a^j), and the monomial coefficient in question is a unit. The same test applies to the ring with the original second root W of 1-Z adjoined, since that is a common monic extension with a free W-basis. Thus the first-bottom projection has exact order 5^max(n-3 v_5(l),0) modulo the image of the raw degree-zero Tate-line morphisms. Here we used the finite-flat equivalence for the target mu_M and constant source, not a purported higher-weight full faithfulness theorem. In particular for every l prime to 5 **no nonzero 5-power multiple at level M of the weight-four section** itself lifts on the fixed ordinary raw coefficient. This strictly addresses the symmetric-power map, not just RA183's underlying rank-two section. The statement persists under any faithfully flat ordinary base change, by ideal membership descent. It is not a statement that the cup a_i^4 K or its trace cannot lift: a degree-one product can have additional cancellations or a different derived/logarithmic representative. At l divisible by 5 this calculation is only the first-bottom obstruction, not a classification of all higher components.

## AP172. Exact relative exterior corrections on the actual two-root chart

Let M=5^n, a=r^v with v=d_i l>0. To separate the two-root correction from the base cotangent, use the full ordinary rings
    E=C[W]/(W^M-(1-Z)),
    F=D[W]/(W^M-(1-aV)).
These are actual finite free complete intersections over B; V and W are units, and a and M are nonzerodivisors. E->F has the original raw first-root index and is the identity on the second unit root W. Its conductor ideal in F is exactly a^(M-1) F: write an element in the V,W power basis. Multiplication by the appropriate V-power, whose wrap is a unit, tests divisibility by a^(M-1) of each coefficient; conversely that multiple of every basis element lies in E and gives an ideal of F. This is the actual conductor, not just an upper bound on the normalization colength. The conductor square is the ring fiber product
    E = F x_(F/a^(M-1)F) (E/a^(M-1)F).
No flatness or syntomic excision for this square is asserted.

For the relative cotangent complexes over B, the complete-intersection presentations give the two-term complexes in degrees -1,0 with relation and variable bases. After pullback to F, rescale both the relation for the first root by V^(1-M) and the form dW by W^(M-1). These are compatible unit basis changes. The matrices (columns the two relation generators f,g; rows the forms) become
    A_raw = [[M a^(M-1), 1],[0,M]],
    A_sat = [[M,a],[0,M]].
The actual comparison in degree -1 is diag(a^M,1), in degree 0 is diag(a,1). In particular the cross term of the second unit equation is not dropped. The comparison is a chain map because the first polynomial relation pulls back to a^M times the new relation and the second relation pulls back literally. This description uses **relative to B**, so base derivatives of a and of the period units are not silently set to zero in an absolute comparison; they belong to the separate base cotangent triangle. The relative cone is the quotient complex [F/(a^M) -> F/(a)] with differential M up to a unit. In particular its two cohomology modules have lengths specified below and both can survive. This is also the relative transitivity cone L_(F/E). The unit factor rescaling and the complete intersection calculation work on the whole square-zero base and its flat test refinements.

There is an exact refinement at every finite derived exterior degree b>=1. Let R0=Z_5[r]/(r^M-5), a DVR with uniformizer r. Put mu=Mn so M=r^mu, m=min(mu,v),
    L0=2mu+(M-1)v,   L2=2mu-m,
    e_b=(b-1)((M-1)v+m),  I_b=max(L2-e_b,0).
All the normalized matrices are defined over R0; F is finite free over R0 on the stated chart. Work first over R0, then apply flat base change. For each b use the standard derived exterior complex of a two-term complex of free modules, with divided-power relation factors in negative degrees and ordinary exterior form factors. No division by b! is used. The induced map is degreewise diagonal in its monomial bases: on gamma_j(f) gamma_(b-h-j)(g) times an h-form monomial it is a^(Mj+epsilon), where epsilon=1 if the form contains dV (raw dZ), and zero otherwise. Thus it is termwise injective, and the cone is the ordinary quotient of these explicit complexes. The degree-zero and degree-minus-one relation maps are exactly the original ones. In the quotient, the differential is induced from A_sat; it includes the a entry in the second relation.

The complete cohomology profile of this relative exterior comparison cone over F is the flat base change of:
    degree -b:       R0/(r^(L0-I_b)),
    degree -b+1:     (R0/(r^m))^b direct sum R0/(r^min(e_b,L2)),
    degree -b+2:     (R0/(r^m))^(b-1),
with all other cohomology zero. A factor with exponent zero or multiplicity zero is omitted, including the last term when b=1. These decompositions are module isomorphisms in the indicated bases, not a canonical splitting of the full derived cone.

Proof: diagonalize the raw differential by taking g -> z+M w and f'=f-M a^(M-1)g -> -M² a^(M-1)w, in notation z=dZ,w=the rescaled dW. The first rank-one complex is contractible, so the raw b-th derived exterior has just H^(-b+1)=R0/(r^L0), represented by gamma_(b-1)(f') w. The saturated matrix has Smith factors r^m and r^L2. If v<mu, use g and f-(M/a)g, with forms dV+(M/a)w,w; the second relation maps to -M²/a w. If v>=mu, use f and g-(a/M)f, with forms dV,w; both differentials are M. The raw f' maps to a^(M-1)(a f-M g) in the saturated complex, hence to the generator of the chosen larger-factor relation with valuation (M-1)v+m (and possibly a sign). The form w is unchanged. Therefore the map on raw H^(-b+1) lands in the pure larger-factor summand of the saturated b-th derived exterior, with multiplier of valuation e_b. Its image has length I_b. The two pure rank-one exterior factors give H^(-b+1) of lengths m,L2. Each of the b-1 mixed factors is the tensor of two two-term rank-one complexes; its cohomology has the tensor and Tor groups R0/(r^m) in degrees -b+2 and -b+1. There is no other cohomology. The long exact sequence of the comparison yields exactly the displayed profiles (kernel and cokernel of that one explicit cyclic map). This also proves the formula when v=mu or b=1. Flat base change to F preserves the exact complexes and profiles. In particular the genuine second-root relative correction depends on both M and a even when the ordinary unit 1-Z is invertible and the generic rings coincide.

The formula gives an exact grade-by-grade test of any proposed raw-to-ratio prismatic comparison at finite relative derived exterior levels. On base-change charts with the Hodge–Tate/conjugate comparison of AP125 and its hypotheses, these are the relative cotangent factors; for an absolute comparison one must retain the actual base cotangent transitivity maps, and for a higher gauge one must retain its actual coefficient comparison. It is not an identification of the absolute Hodge–Tate filtration with these relative pieces alone. Nor does it identify the entire Nygaard correction by a signed Euler length. The two native endpoint Frobenius maps are not computed by these ordinary cotangent matrices. No uniform annihilator for the entire unbounded conjugate filtration follows: L0 grows with Mv, and the exterior maps themselves include powers a^(Mj+epsilon).

## Executed finite calibration

The exact checker check_c34_five_row_exterior.js works in Z/5^12[z]/z² for the actual three parameters and inverse nome. It checks the first-bottom section exponent over both precisions, and independently computes the exterior-cone cohomology lengths by taking determinantal indices of the actual finite quotient differential matrices over R0. It uses no numerical roots of p, no floating point arithmetic for valuations, and no claim to evaluate a prismatic stack. The determinantal check uses the relation r^M=5, exact integer coefficients and all maximal minors of the presentations with the diagonal quotient relations. The proof of the profiles is the preceding chain-level diagonalization, not extrapolation. Tested b=1..4, d=1,5,2, l=1,3,M+1 at M=5,25 (72 cases); includes v>=mu and wrap cases. The section tests include all l<=2M+1 and all 0<=s<=n. Exact output:

```
{
  "rows": [
    {
      "depth": 1,
      "unitMod125": 48,
      "unitMod5p12": "124574298",
      "unitDerivativeMod5p12": "238745958",
      "dlogMod125": 46,
      "dlogVal": 0,
      "unitExpMod25": 17
    },
    {
      "depth": 5,
      "unitMod125": 48,
      "unitMod5p12": "111021548",
      "unitDerivativeMod5p12": "54045240",
      "dlogMod125": 5,
      "dlogVal": 1,
      "unitExpMod25": 17
    },
    {
      "depth": 2,
      "unitMod125": 73,
      "unitMod5p12": "167636073",
      "unitDerivativeMod5p12": "228862908",
      "dlogMod125": 21,
      "dlogVal": 0,
      "unitExpMod25": 2
    }
  ],
  "exteriorCases": 72,
  "sectionTests": 175,
  "examples": [
    {
      "M": 5,
      "d": 1,
      "l": 1,
      "b": 1,
      "lengths": [
        5,
        1
      ]
    },
    {
      "M": 5,
      "d": 1,
      "l": 1,
      "b": 4,
      "lengths": [
        14,
        13,
        3
      ]
    },
    {
      "M": 5,
      "d": 5,
      "l": 1,
      "b": 1,
      "lengths": [
        25,
        5
      ]
    },
    {
      "M": 5,
      "d": 5,
      "l": 1,
      "b": 4,
      "lengths": [
        30,
        25,
        15
      ]
    },
    {
      "M": 5,
      "d": 2,
      "l": 1,
      "b": 1,
      "lengths": [
        10,
        2
      ]
    },
    {
      "M": 5,
      "d": 2,
      "l": 1,
      "b": 4,
      "lengths": [
        18,
        16,
        6
      ]
    },
    {
      "M": 25,
      "d": 1,
      "l": 1,
      "b": 1,
      "lengths": [
        25,
        1
      ]
    },
    {
      "M": 25,
      "d": 1,
      "l": 1,
      "b": 4,
      "lengths": [
        100,
        79,
        3
      ]
    },
    {
      "M": 25,
      "d": 5,
      "l": 1,
      "b": 1,
      "lengths": [
        125,
        5
      ]
    },
    {
      "M": 25,
      "d": 5,
      "l": 1,
      "b": 4,
      "lengths": [
        220,
        115,
        15
      ]
    },
    {
      "M": 25,
      "d": 2,
      "l": 1,
      "b": 1,
      "lengths": [
        50,
        2
      ]
    },
    {
      "M": 25,
      "d": 2,
      "l": 1,
      "b": 4,
      "lengths": [
        148,
        106,
        6
      ]
    }
  ]
}
```

## Remaining highest-priority lemma

Construct the actual **degree-one weighted cup and supported trace comparison** across this nonflat conductor square or an appropriate genuine log/derived alternative. It must compare to the original theta/source ideals on the literal ramified nerve, retain the two unmodified endpoint arrows and both original integral marked cup homotopies, and account for the full relative exterior corrections and actual base transitivity. The exact first-bottom obstruction excludes a direct same-frame lift of the weight section, but does not exclude a different derived transfer of its cup. AP170's exact raw-tail obstruction and saturated tail bound, AP158–159's nonabelian potentially good dyadic comparison, and RA182–183's strict ordinary projection formula remain binding. No central gate or independent degree lower bound is claimed.
