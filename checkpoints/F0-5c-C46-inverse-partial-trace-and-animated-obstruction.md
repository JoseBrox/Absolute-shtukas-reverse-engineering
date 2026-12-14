# CP-C46 — Surviving inverse-factor partial trace and the animated extension obstruction

14 December 2026. Acknowledge **C-046** at Main CP091 abbd96f757aee1642c4050acd9508500ab3764ea, starting C45 55a23fe11048af61b5bc25ea44879cc7a5f7832f. Initial and prepublication dependency heads: A55 db1d2360a1615e76e567c9288db6e87e1b599e91; E33 b4b5c61aed32d527ebbc3dfc1a1a344d6a7cd02f; H12 7fed37e986e30eb11aee791caeee8608ff78bc8f; T02 4eb49395bed71476ce14fa42eede8a958523f8ad. Support S-Struct 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8, S12 developing 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2 per Main; relevant S10 branch 24b0f3fc83af6688506e3df806f66c3c6e222465. Main and the active dependency heads unchanged on refresh. IR40 pinned 328e472550620b4750ca10b53ce7845e4556503f. Issue #8 scope comment 7686912025. F0.5c-C/G-Amp. No main edits, self-approval, or merge.

## Results

[AP212–214](../research/additive-period-geometry/144-inverse-transgression-partial-traces-and-high-conormal.md) works on the actual AP199 reindexed inverse factor (not the excluded high-contact forward factor). Use adjacent strict output N1=N2+1, k=5, h=M/L1>=5, G=5h. On the genuine ordinary intermediate root overlap O=D tensor_A D, CP091-M's smaller-coefficient first-bottom transgression has representative c1 [T^(4h)]_5 cup K_5(1-Z1). The actual larger-coefficient representative is its true coefficient inclusion, not a division by L2.

- **AP212:** The first projection monic trace is exactly zero: both factors descend along the degree-h intermediate map T^h=R and the unit trace h kills the coefficient. The second projection gives the actual norm 1-Z2^h/R and a nonzero partial trace at the depth-two endpoint. At the actual branch with b2=0, it is -128 [zeta_5]_5 cup K_5(A_1(x)), x=Z2^h, v_5(x)=2/L1, A_1(x)=product_(b=0)^4 (1-x zeta_5^b)^b. Divide by the fifth power (1-x)^10; the normalized product has exact leading valuation 3/4+2/L1. In Q_5(x,zeta_5), ramification degree 4L1, the integer depth 3L1+8 is prime to five and below 5L1. Hence nontrivial Kummer class. The tame inverse character 3 is excluded from the kernel of restriction to the actual radical/cyclotomic tower by IR40 §2, so the class survives its actual generic splitting-field test (also IR40's L' by its pinned unit-survival lemma). True coefficient inclusion is injective on H^1 over these specific generic fields, where the finite Tate coefficients are constant. The ordinary partial trace at L1 has exact order 5, not a claim about injectivity on animated cohomology.
- **AP213:** The actual larger-coefficient partial comparison equals c1 b2 K_(L1)(1-Z2^G)-f^*J_(L1), with J the genuine strict D/A first-bottom partial trace. At b2=0 it is minus the partial trace on the same row. The two monic integration orders agree, and further integration kills this comparison exactly; never divide by G. The known surviving fully integrated mod-five output instead uses the primary norm and lower weight, which descends to A. On K_G=D tensor^L_(C_G) D the generic localization is diagonal T=1. Hence the ordinary second-projection trace cannot extend through O->K_G with its actual generic compatibility, even on this single class and at either coefficient. Scalar clearing would have to be divisible by 5, killing the tested signal. This excludes the stipulated transfer, not all vertical higher operations; no inference about the integral L1 animated transgression's nonvanishing. The first and second W root paths are retained with the actual determinant norm of the reduced W roots on the Weil-restricted diagram.
- **AP214:** For the original high row 2M-1, the actual inverse monic source contains its argument H(Y,Z)=r^(d(2M-G))u^2 Y^-1 Z^(G-1). Substituting H into the original high Cartier equation gives an exact relation in the two monic equations. The resulting high conormal coefficient ideal is exactly (5^(d(2M-1))), at all d=1,2,5 and N2>=1. Thus the original high Cartier direction has zero map at L1 and exact required integral clearing d(2M-1) for the stipulated conormal return. The original high W relation is pulled back literally with coefficient one; the inverse W relation is distinct. This is not a claim that the full two-root arrow vanishes or that the original independent source ideals/Frobenius maps are all identified.

This establishes nonzero partial comparison and exact obstruction on the actual ordinary same-row output, using the full coefficient inclusion, not a model over arbitrary units. It is not a nonzero fully integrated higher marked comparison or an independent degree estimate. No new direct forward window was attempted.

## Reproducibility

Run from the root:

    python3 research/additive-period-geometry/check_c46.py

Executed Python 3.13.5. Local script SHA256 47e2c645241c0599462d5af4c86e25762fcc144a7e2be11dd8d343a5c1460f15. The published blob a8b7685311b90d0bbd3adace843c18793ebcbcbb matches the locally executed file byte-for-byte. Output:

    normalized product lambda-valuations: [0, 3, 3, 3, 6, 5, 6, 7, 8, 9, 10]
    exact inverse monic norm determinants: 18
    strict schedules: 40
    dominance inequalities: 360
    coefficient arithmetic checks: 200
    high raw conormal exponent checks: 120
    first pair L1=25, e=100, exact uniformizer depth: 83

The determinant check uses exact rational multiplication matrices for the actual norm identity; the cyclotomic polynomial computation is exact in Z[lambda]/Phi_5(1+lambda). These are diagnostics, not computation of the full syntomic groups or actual marked fibers. The generic nonvanishing follows from the proof, with IR40's tower theorem and AP164–165 trace theorems used on their stated scopes, not independently re-certified in this round. No kernel verification or independent review of AP212–214 yet.

## Next decisive task

1. C/E/D: do not seek a localization-compatible lift of the ordinary second-projection trace on this phase cup. The primary surviving strict trace and a vertical comparison must be retained separately in any genuine new operation. Determine actual original source/endpoint ideal actions and two independent marked homotopies on that operation, retaining the original high and inverse W roots, actual norm paths, complete conductor Tor, and AP199/AP207/AP214 costs.
2. E-044's M8 actual syntomic lower-coefficient Bockstein realization remains distinct and unresolved here. The generic obstruction and exact ordinary L1 partial-trace order do not decide whether the full larger-coefficient animated cup is nonzero.
3. AP196 original-logistic scarcity unchanged; this round prioritized the highest mailbox task and did not pursue a new arithmetic incidence estimate. Do not substitute A's concentrated family.

See [C-046 reply](../mailbox/replies/C-046-CP-C46.md). AP4, original marked F0.5c transfer and independent degree remain open. No qualifying major-breakthrough alert under the standing policy.
