# CP-C42 — Native equivariant relative transfer, graded overlap and exact phase obstruction

C-042 / F0.5c-C / F0.7b. Main CP086 pinned at a8c4c53b60641be7427f438bde2c82a71be6ca76. Starting C41 0145dc1ce106ac583f2cb8e4a5a3babeafd64039. Assignment acknowledged in issue #8, comment 7676148411. Read live CURRENT, C-042, AGENTS/WORKFLOW/MASTER_PLAN/STATUS, CP086-G/B, F0.7b admission criterion, AP164–166/171/197–199, AKS33 and the actual RA187/192/196/206–207 interfaces. Initial E29 68fb1b2791dfb84db3963228457ea4ae011ff9a3, A50 90b1031bc68bd6a997325c56457c421f8938c187, H08 4ec0a090953c76ad3f5e1b2ccc6c543ccd936b1c, S10 24b0f3fc83af6688506e3df806f66c3c6e222465. Publication refresh: main and A unchanged; E30 b451b7b81582e9791f10f3729f857fc4219301ca, H09 b0d882f9983c6e85de3d6c385201dbcea724b37f, Support S11 work-in-progress 723b04c96beac9f79eb03b34a9a72d4d5a780a7f. Read the new E30/H09 checkpoints and the relevant E30 proof; inspect S11's fixed-cut note and latest changed-file list, not a full audit of its evolving work. Frozen IR79 remains 328e472550620b4750ca10b53ce7845e4556503f. Main CURRENT still C-042. No main edit, merge or promotion.

## 1. AP200 — actual equivariant packet and relative two-term trace

[Proof](../research/additive-period-geometry/133-native-equivariant-relative-monic-transfer.md).

At M=5^n, L=5^N, g=M/L, r^M=5, actual v=d ell and b=r^v, retain the actual monic intermediate packet
```
C=B[Z]/(Z^M-b^M a)
A_L=B[Y]/(Y^L-a)
C_g=A_L[Z]/(Z^g-b^g Y)
D=B[V]/(V^M-a),  Y=V^g, Z=bV.
```
All original endpoint periods remain distinct. The actual group-scheme root action has grades r:1, V:-v, Y:-gv, Z:0 and W:0 for W^M=1-Z. The actual positive theta factor coordinates X=lambda V^e are invariant. Retain the original finite flat group and its reduction to L, with the gauge translation [xi^(-2gd_i)] of the i-th top into the common Tate bottom. In the fixed unit-root splitting cover used here the splitting roots T_i are held fixed and this translation is mandatory. The reduced section on A_L transforms exactly as required by its actual top label and root Y^4/T_L^(2ell). Take the genuine ordinary finite gauge tensor and symmetric-four product (4! is a unit) on the full action diagrams, not a scalar in a split-point character basis.

AP164–165's honest monic norm/trace paths and projection formula are natural for these actual unit scalings and base changes; thus the trace of s_L^4 K_L(1-X) is s_L^4 K_L(1-lambda^g Y^e), equivariantly. No division by g. The original prescribed scalar endpoint maps are retained on the previously verified regular Cartier and strict full-inverse-image-support tests, and supplied evaluated dualizable coefficient maps and homotopies transport there. This is a new packet realization, not the original excluded proper-source map. The actual homogenized lower polynomial source equation retains its q^(je) factor; no arbitrary coherent multiplication is declared a gauge morphism.

**New relative construction.** In one actual AKS33 endpoint deformation, t_1=t_0 U with contact unchanged, use the actual full-precision ratio R_01, R_01^M=U^ell as an invariant base parameter. On the common lower monic packet put Y_1=Y_0 R_01^g, Z_1=Z_0 R_01 (or V_1=V_0 R_01 on the saturated source). Both second roots W_i^M=1-Z_i and the actual ratio W_1/W_0 are retained. The trace is taken along the degree-g monic source, **holding the ratio fixed**, not also tracing over its degree-M cover. With A_i=s_i^4, K_i=K_L(1-Z_i), and bar K_i=K_L(1-b^gY_i), the actual trace identity is

$$
\operatorname{Tr}(A_1 K_1-A_0 K_0)
 = A_1(\bar K_1-\bar K_0)+(A_1-A_0)\bar K_0.
$$

It carries BOTH terms of the weighted difference with the actual Kummer norm paths. On the genuine three-point ratio test R_02=R_01 R_12, the transferred cross differences of the two terms are (A_1-A_2)(bar K_1-bar K_0) and its negative. They cancel by the original distributivity identity in the actual common tensor/Kummer diagram. This proves an operation and its relative composition identity on the native replacement, not the identification or vanishing of the independently specified two global marked homotopies. It compares a deformation inside one endpoint; it does not identify the distinct original arithmetic Frobenius parameters.

E30/RA208 independently obtains the overlapping equivariant packet, and RA209–210 compute the sharper inverse-graph conormal/dual and balanced lower-rank phase-algebra costs. AP200 §5 reconciles the presentations: the full G×K action (vertical root group and independent unit-root deck groups) admits the fixed splitting lift with affine gauge translations and the moving lift used by RA208 with deg T_i=-2d_i. They differ by an explicit Hopf-monomial reparametrization of G×K. The translations on the independent splitting deck group must survive. With moving T_* of primitive degree -2 its M powers select all M graded components, so the normalized moving-split invariant lengths recover the actual upstairs cost exactly. No identification of the two restricted invariant functors after discarding deck descent. Preserve RA209–210's large raw-return costs.

## 2. AP201 — actual relative scalar groupoid and invariant Tor

[Proof](../research/additive-period-geometry/134-native-graded-prism-and-invariant-overlap.md).

On each actual marked-value BK test A=Z_5[[r]], I=(r^M-5), lift the full root groupoid by the finite-free delta algebras A[xi_j]/(xi_j^M-1), phi(xi_j)=xi_j^5. I is invariant, the two base maps are r and xi r, and the log action extends the base by the actual group of unit monomials. The successive logged monic relations of C_g form genuine derived monoid-algebra pushouts. The log row cotangent has relation columns g dlog Z-dlog Y, L dlog Y, and the original ordinary W relation Z dlog Z+M W^(M-1)dW. Cancel the coefficient -1 integrally to obtain the primitive common two-column relative complex, with first relation M dlog Z and second the full W relation. Its saturation comparison, derived exterior grades and exact base-change cone are homogeneous of degree zero on the displayed bases. The primitive log row relation is not the ordinary total Cartier conormal: AP197's old conormal column still vanishes at L when v>=N.

Use KY's actual base-change and Hodge–Tate formulas and the explicit common-unit-product exactification argument of §1 on this specified finite-free prism groupoid. The filtered scalar relative base changes and both natural inclusion and divided-Frobenius maps are retained there. Frobenius acts on grades by multiplication by 5 with the actual linearized pullback. This is a restricted relative scalar filtered model, not an absolute higher F-gauge evaluation or a claim that arbitrary base changes commute with finite Nygaard levels.

In the genuine fixed-action invariant lattices before the optional moving splitting extension, put j=gi+k. The two successive comparison exponents are floor(vi/L) and floor(vj/M)-floor(vi/L). Thus the first invariant length is g[v(L-1)-L+gcd(v,L)]/2 and the total is [v(M-1)-M+gcd(v,M)]/2. Their difference gives the residual length, and the missing exponents are exactly CP086-G's age correction. Actual W-root copies and both relative W_i roots give the respective M and M² free-rank multipliers. With a full splitting algebra retain its actual action and rank, as clarified in AP200 §5.

The genuine monic periodic resolution is graded; after normalization its matrices are Z(1-S) and Z^(g-1) sum S^j, no division by g. Consequently
```
Tor_0 = D + (D/Z)^(g-1)
Tor_(2i+1) = D/Z^(g-1)
Tor_(2i), i>=1 = (D/Z)^(g-1).
```
All positive Tor generators in the displayed decomposition have no extra character shifts. Degree-zero invariants of D/Z^h have elementary exponents max(0,ceil((vh-[vj]_M)/M)), j=0,...,M-1. Summing these gives exactly vh, and their truncation at P sums to min(PM,vh). Thus every positive integral invariant Tor degree has length v(g-1). For the actual derived reduction of the entire overlap at p^P, write O_P=min(PM,v(g-1)) and E_P=(g-1)min(PM,v). Every positive homological degree has invariant length O_P+E_P, and degree zero has MP+E_P. These are exact lengths, not a claimed splitting of the derived coefficient triangle. Include the W multiplier (M) or the two W_i roots (M²).

Calibration at M=25,L=5,g=5, before W:

| v | C to C_g invariant length | C_g to D | C to D | each positive invariant Tor |
|---:|---:|---:|---:|---:|
|1|0|0|0|4|
|5|50|0|50|20|
|2|10|2|12|8|

At v=1 all three ordinary invariant orders are literally identical, yet the derived overlap has nonzero positive invariant Tor (length 100 with W). Thus exact degree-zero invariants are not strong monoidal for this derived tensor over the actual row orders. The native graded tensor must be taken before invariants. No contradiction to CP086-G's convolution/Hom theorem. Neither these ordinary Tor lengths nor the scalar relative prism identify the missing higher syntomic joint fiber.

## 3. AP202 — a specific lost native phase and sharp weight-four projected cost

[Proof](../research/additive-period-geometry/135-native-phase-obstruction-coherent-evaluation.md).

At the actual closed point r=0, T_i=4, marked parameter zero, k=F_5, retain the fixed-action root group scheme on the split finite coefficient. A constant top label a=(a_i) lifts equivariantly precisely if sum d_i a_i=0 mod L. The actual point [xi^g] has exact order L in the action ring, despite the lack of nontrivial geometric residue points. The resulting equivariant top/bottom sequence is nonsplit, even though its underlying ordinary finite coefficient over k splits.

On the first two grades of the actual joint Sym^4, the top is rank 15 and the first bottom rank 10. The change of a top polynomial P under the native root action has first-bottom component

$$
-2[\xi^g]\bigl(\partial_{X_*}+5\partial_{X_0}+2\partial_{X_1}\bigr)P.
$$

Use the unimodular variables U=X_*, A=X_0-5X_*, B=X_1-2X_*. The derivative is partial_U, whose coefficients 1,...,4 are 5-units. Its kernel is free rank five, all degree-four polynomials in A,B; its image is (Z/L)^10, index of the invariant top-section submodule L^10. The ten nonzero obstruction factors have exact order L. On pure top X_i^4 the order is L/gcd(L,8d_i), hence (5,1,5) at L=5 and (25,5,25) at L=25. This is an actual projected phase cost, NOT either of the original two marked obstruction images.

The precise ordinary coherent evaluation test uses the closed crystalline action-prism lift H_s=Z_5[xi_j]/(xi_j^M-1), phi(xi_j)=xi_j^5, ideal (5), and either indicated open restriction of MM's syntomification. In the pulled-back base-line bases the evaluated torsion-point family [xi^(ga)] is a scalar f(xi) satisfying f(xi_1xi_2)=f(xi_1)+f(xi_2), by its actual gauge group law. Comparing diagonal Hopf monomials forces every coefficient of f to vanish, including the constant one. The genuine phase arrow has order L/gcd(L,a) and need not vanish. This supplies a nonfaithfulness test on actual diagrams, not just an abstract dimension comparison. A fully faithful exact realization of the indicated nonsplit finite sequence in just the coherent graded category, with free top and bottom as stated, is impossible.

The phase also has the actual p-flat relative Hodge conormal detector: on G=Z_5[xi^±1]/(xi^M-1), the torsion-point image is a e_(xi^M-1) mod L, via the universal torsion-unit Bockstein and (xi^(Ma)-1)/(xi^M-1) modulo the relation. It retains exact order L/gcd(L,a) on that p-flat test. Further closed specialization need not detect every higher digit. A richer derived filtered/Frobenius or syntomification-based native tensor category remains possible; taking ordinary coherent tensor powers alone cannot recover the lost arrow. No external tensor restriction theorem invoked.

## 4. Verification and provenance

The new exact checker is [check_c42_native_packet.js](../research/additive-period-geometry/check_c42_native_packet.js). Reproduce with:

    node research/additive-period-geometry/check_c42_native_packet.js

Both functions were executed in isolated ECMAScript with exact bounded integer arithmetic. Actual counts: 79 row cases, 23,435 basis-entry tests, 762 Tor truncation cases, 90 phase order cases, 120 wrap/grade cases, 155 primitive coefficient pivots, 60 transformed derivative identities. The actual 10×15 derivative matrix has mod-five rank 10, with kernel calculation over all L=5^N proved by the integral variable change. The finite cases cover n<=4, N<=n, v in {1,2,5,7,10,M-1,M,2M-1}, the indicated h and P=1,2,3. All checks passed. These diagnose exact algebra, not the uncomputed higher gauge mapping spectrum; no local Node/Lean or independent kernel review claimed. The moving-splitting averaging supplement is proved by the homogeneous monomial basis; it is not included in the above checker count.

Relevant theorem text and actual page images rechecked: Koshikawa–Yao, Logarithmic prismatic cohomology II, arXiv:2306.00364v1, Thm.2.11, Prop.4.5/4.7, Thm.5.1, Prop.5.7/Remark5.8, Lem.5.10, Construction5.11/Definition5.13 and (5.12); Madapusi–Mondal, Perfect F-gauges and finite flat group schemes, arXiv:2509.01573v1, Remark3.1.9, Def.3.2.5, Remarks3.2.7–8/3.3.9, Thm.4.3.1/5.1.1 and Prop.8.1.1. Scope and page references in the individual proofs. AP125/164/165/194's previously pinned regular Thom, monic transfer/norm and multiplicative Hodge inputs are not independently re-certified in this round.

Cross-line dependencies: credit E30 RA208 for the independent overlapping packet and graded resolution, RA209–210 for its new inverse-graph conormal/dual and balanced costs. H09 supplies actual pure Hodge tensor/contraction realizations and a sharp costly joint-retraction example, not the original two marked maps. A50's reported W6=Z7=1 and epsilon=1+d/4 mod2 are not replayed; d/4 remains A-042's task. Support S11 is still an evolving independent audit; no broad certification of its unproved external inputs or of A1 is inferred.

## 5. Precise remaining tasks and status

1. **Highest, C-042/E-040:** use the actual native packet relative difference and scalar groupoid to construct a trace-specific comparison of the two original source ideals and both native endpoint maps, rather than a normalized inverse to the costly raw conormal/phase algebra. Type the genuine finite F-gauge's higher relative evaluation and both actual marked cup paths. Compute the single simultaneous derived mapping fiber, with the full W-root, periodic Tor and actual induced costs; do not identify AP202's projected top obstruction with that fiber.
2. Seek an enriched F0.7b realization retaining the exact phase morphisms and true tensor/dual operations. The coherent graded evaluation alone is refuted on the given test; do not bypass by split points or forgetting the deck changes. Keep E30/RA209–210, AP194–195, RA205–207 and IR36/41 as distinct tests of proposed raw returns.
3. Continue AP196 original-logistic weighted incidence separately from A's concentrated family. The actual arithmetic capped average and asymptotic scarcity remain unproved; this round supplies no new bound. The fixed-precision theta output cutoff is not that arithmetic estimate.
4. With D/H/E seek an independent finite-real inequality on the actual same marked output, retaining all derived, real, field and normalization charges. A-042 owns d/4; no duplicate fixed-fiber search.

The new packet operations are genuine on the specified relative ordinary gauge and scalar filtered diagrams, but original higher admissibility, the joint marked comparison, independent degree and global tail gates remain open. No external tensor theorem used as a foundation, no central promotion.
