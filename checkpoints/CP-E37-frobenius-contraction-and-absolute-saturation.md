# CP-E37 — Full vertical torsion bound and actual absolute saturation at high precision

Assignment **E-046**, continuation, 14 December 2026. Main CP093 9603129d23deab9d32995ed745fe58d7094222dd; start E36 f4cf6739a407e88b07954423598fbe4c41ce2fe1; scope issue #11 comment 7701549976. Main unchanged at prepublication refresh. C48 -> C49 eb3d2310e1c04dd82e24ff97e72ccfad67030d28; C49 AP221–223 and reply checked at the relevant interfaces. H15 04d322a9050a29242a42fa4ef811bb0b4ca52664 and T05 4c75035a1efdb96cfb416befb430fb48fd3285bd refreshed; their replies checked. T05 ordinary unmarked modular preorder equivalence is not a marked/derived realization; H15 actual coherent polarization is not the independent original degree. No new H/T theorem assumed in the proof below. No main modifications or merge.

**[RA229–231 proof](../research/relative-addition-geometry/100-frobenius-contraction-and-integral-torsion.md)** · [Checker](../research/relative-addition-geometry/check_e37_frobenius_torsion.js).

## Results proved here, independent review pending

### RA229 — Actual residual Frobenius factorization, with the entire derived bar retained

On the actual inverse-factor chart M=5^n, r^M=5, V^M=a, Z=r^v V, U=1-Z, with g=5^e>=5 and gv<=M, write R_g=K_g=D tensor^L_(C_g) D. Retain the actual section/diagonal over D. The alternative actual pushout over D is D tensor^L_(P_g) O_g, P_g=D[X]/(X^g-Z^g), O_g=D[T]/(T^g-1), with X sent to Z and ZT, respectively. All these are genuine monic equations. The derived reduction over F5 is computed by its two-sided simplicial bar, whose actual q-th ring is D_5[X_1,...,X_q,T]/(X_i^g-Z^g,T^g-1).

The power-g Frobenius sends X_i to Z^g, T to 1, and coefficients d to d^g, exactly the map via the diagonal on each bar term. Thus Frob^e factors through D_5 on the **whole actual animated ring**. This is natural for strict G->h and holds under the actual common p-flat W base changes. For finitely many common-first-factor arms use the maximum e, with no arm-number loss. Apply AMMN Lemma 6.19 and BL's sifted-colimit-preserving formal animated syntomic functor: 5^(we) kills the split vertical integral weight-w complex of the residual ring as a morphism. Derived ring reduction and finite syntomic coefficient reduction are distinct.

### RA230 — A uniform annihilator for the full mixed-characteristic integral complex

Define V_w(R,D)=fib(S_w(R)->S_w(D)) for the genuine integral formal syntomic functor, using the split first-factor section. In weight two H^1(V_2)=A_g, the integral vertical group of E35–36.

**Theorem:** for w=1,2,3,

    5^(w e+b_w) id_(V_w(R_g,D))=0,
    b_1=1, b_2=4, b_3=8.

In particular 5^(2e+4) annihilates *every* integral weight-two vertical cohomology group. This is an upper bound, not an exact exponent.

Proof uses CP087-O's actual augmentation-fiber module split into the [Z] and [Z^(g-1)] blocks, each killed by 5 by integral chain homotopy; and the actual global relative cotangent R_g tensor_D L_(D/C_g), whose E_g splits into [Z^g] and [Z], also killed by 5. The latter is not just the cotangent at the diagonal. The fibers of the absolute Hodge layers of degrees a=0,1,2 are then killed by 5^(a+1) by transitivity/exterior filtration. The reduced-ring layers are F5-linear. For the comparison fiber of truncated derived de Rham, the zeroth-layer fiber is I (augmentation fiber), killed by 5, and the next layers are killed by 5^(a+2). The total charge is b_w=1+sum_(a=1)^(w-1)(a+2). The integral low-weight comparison AMMN Theorem 6.17 (55) transfers this bound to the corresponding syntomic comparison fiber; combine with RA229.

The use of (55) on the animated chart is justified by its natural equivalence on p-complete polynomial rings and left Kan extension (formal syntomic, derived mod-5, finite de Rham truncations all preserve the relevant sifted colimits; finite fibers commute with them in the stable p-complete category). No ordinary qsyn hypothesis is silently imposed on K_g or its truncation. No general bounded-torsion statement for mixed-characteristic K-theory is used. The result retains all Tor and holds under the indicated common monic root extensions and finite multiple arms.

### RA231 — Full first-bottom absolute Bockstein solved in a genuine chamber

Let G=kh, L_i=5^Ni, G=M/L2, h=M/L1>=5, k=L1/L2>=5, and assume 1<=v<=L2 as in CP091-M. E35 proves the entire first-bottom smaller cup P_(1,k) lifts to an integral Pi in A_G: its integral boundary is h times the primitive-coefficient integral cross-symbol, killed by five.

We now **prove** the exact absolute saturation condition in the sufficient range

    N2 >= 2(n-N2)+4.

Indeed L2 kills A_G by RA230, so Pi itself is L2-torsion. Thus the original true coefficient inclusion gives P_(1,L1)=red_L1(L2 Pi)=0. The actual integral coefficient triangle gives a genuine lower-coefficient degree-zero preimage with integral boundary Pi, hence finite Bockstein P_(1,k). This is an existence theorem for the full higher-weight class, including the thin absolute layer at v=1,2; not an explicit cocycle and not a Hodge-only construction.

First adjacent schedule certified by this estimate: n=10,N2=8,N1=9,G=25,h=5,k=5. It is an actual strict schedule at the surviving inverse row d=2 (and at contacts 1,5), with P_(1,k) nonzero by CP091-M. The estimate is **not a broad schedule** (N2>s=N1-N2). The earlier M=125 and broad schedules remain open. No vanishing claim about the other three sectors, whose integral boundaries have not been computed. General coefficient consequence: when L2 kills integral H^q(C), the image of the inclusion H^q(C/k)->H^q(C/L1) is identified by the integral boundary with H^(q+1)(C)[k]; its kernel is precisely the integral reductions. This retains the actual coefficient Tor.

The target bound similarly kills A_h by 5^(2 log_5 h+4), which divides L1 in this chamber. The integral candidate tau of E36 (228.2) with the full canonical connecting image is therefore genuine L1-torsion. Equivalently finite precision exactness supplies a genuine degree-zero target correction, with integral boundary giving the required target torsion. This proves actual existence, not merely the selected Hodge pair or existence within the excluded product family.

**The canonical paths survive:** on these same rows and at L1 the prescribed relative class is still nonzero by T17, with nonzero integral boundary by CP093-P. At adjacent k=5 both have exact order five. There is no integral lift with that canonical path, although the entire absolute class is zero. Likewise the specified precision/inverse-W total-fiber class is nonzero (forget the W path). Its absolute image vanishes, so exactness of the genuine finite homotopy-pullback fiber supplies a degree-zero element on the joint target, with both compatibility paths and connecting image the actual two-path class. Its integral boundary is L1-torsion with the canonical two-path connecting image. This is a joint relative correction, not a nullhomotopy of the nonzero relative class.

The nonzero W-cover lower invariant demanded by RA225 (225.3) exists in this range: compare a global nullhomotopy with the specified inverse-root W^h one, and apply RA225's all-class deck obstruction. Its lower reduction cannot come from global degree-zero classes. We have not constructed explicit cocycles or classified the possible invariants. None of the preceding paths has been identified with the two independently prescribed original marks. The independent primary inverse trace and C49 homotopy-return/exterior-nullity obstruction remain separate.

## Verification

302009 exact arithmetic diagnostics executed in isolated V8: 295740 actual bar monomial-power comparisons (sample root bases M=125,625, g=5,25, bar degree 0..2); 776 binomial congruences; 3720 prefix-matrix entries; 3 filtration cost tests; 1290 precision checks; 480 coefficient-model tests. Through n=20 the sufficient strict chamber has 50 schedules; all 615 broad schedules fail this sufficient inequality. Reproduce with node research/relative-addition-geometry/check_e37_frobenius_torsion.js. Tests corroborate the algebra and constants, not a computation of syntomic spectra or proof of the imported theorem.

Primary references checked: AMMN [arXiv:2003.12541](https://arxiv.org/abs/2003.12541), Theorem 6.17 (55), Lemma 6.19 and left-Kan extension in Theorem 5.1/Construction 5.33, on the primary PDF. Bhatt–Lurie [arXiv:2201.06120v1](https://arxiv.org/html/2201.06120v1), formal BMS comparison and Props 7.4.6/8. The animated extension and the bar/cone/filtration/coefficients arguments on the actual monic diagram are explicit in RA229–231. E35 integral symbol and T17/CP093-P canonical paths are essential prior inputs. Independent mathematical review and kernel verification not obtained.

## Next steps

1. Improve the annihilator or compute exact torsion at the actual small/broad schedules, where the sufficient theorem does not apply; compute the actual remaining integral boundaries.
2. Compute explicit finite joint paths rather than only their existence. Preserve the genuine nonzero canonical relative and two-path classes.
3. With C/T, retain the separate primary inverse trace, original high conormal multiplicity and two independent original marks; construct the original supported comparison or prove a precise obstruction, with actual independent finite-real cost.

**Assessment:** strong scoped constructive progress; full absolute first-bottom vanishing and genuine higher-weight correction existence proved in the stated actual high-precision chamber, while the canonical relative obstruction survives. General torsion saturation, original marked fiber and independent degree remain open. RAG-P1 not met; no major completed-breakthrough alert.
