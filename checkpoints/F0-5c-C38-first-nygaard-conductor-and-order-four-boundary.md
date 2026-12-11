# CP-C38 — First derived Nygaard conductor defect, truncated descent and order-four reference boundary

C-039 acknowledged, Main CP-082 `a8adec04d058dcc97df31891845b288eeced5bef`. Start C37 `8c28caa73ce5a704bb1fdbbff031faa50ed86fe0`; scope issue #8 comment 7623511645. Initial A44 `bd7a3fe31397eece725adf5ec09abcc1f6fed639`, E26 `7e6ff83ca03c718f100e364259b7736fd7bf13e4`, H04 `9023275dc5c911d5e0707719c6fe87a3a8198d02`. Publication refresh: main and E unchanged, A45 `ad742051d4e3005e7faf8f459f7cb9d446658b93`, H05 `3185b14c88e6aaf33e7a283df496f46a78d64ef6`. Read CURRENT, C-039, CP-082, AKS39–40 and the refreshed A/H checkpoints. No main edit, merge or promotion.

## 1. AP186 — Actual first-grade conductor excision failure

[Proof](../research/additive-period-geometry/120-first-nygaard-conductor-and-derived-reduction.md), [check](../research/additive-period-geometry/check_c38_conductor_quadrics.js). The actual finite two-root row, after specialization of the relative parameter at its given marked value, has B a root DVR with r^M=5, b=r^v, E=B[Z,W]/(Z^M-b^M a,W^M-(1-Z)), F=B[V,W]/(V^M-a,W^M-(1-bV)), Z=bV. Here M=5 or 25, v=1,5,2, a the actual unit. The conductor is I=b^(M-1)F=(b,Z)^(M-1)E. Write E0=E/I, F0=F/I and A_W=(B/b)[W]/(W^M-1).

The raw conductor reduction contains a genuine quadratic ideal relation kernel. With m=M-1, the ordinary relative cotangent square has H^-3 of its total cofiber equal to A_W^(m(m-1)/2). Use the actual smooth ambient B[W], the ideal (b,Z)^m, the standard degree-two André–Quillen identity and the independent equal-index-sum quadratic relations killed by b,Z. The W factor has not been removed.

On the inherited relative log prelog charts of RA187, the unreduced cotangent base change E->F is exact. Nevertheless the total cofiber of the four-vertex log cotangent square is (tau_<=-2 L_{E0/E})[1]. The conductor conormal map is an isomorphism; the surviving degree-two AQ kernel is the symmetric multiplication kernel of F over E. Its H^-3 is A_W^(M(M-1)/2). In the overlap F tensor_E F the augmentation ideal is killed by b, and swap invariants (2 is a unit) give precisely the kernel in the symmetric square.

These are not merely cotangent analogies: use the actual bounded Breuil–Kisin prism (Z_p[[r]],r^M-p), phi(r)=r^p, with integral prelog chart lifting the actual base chart, or its ordinary counterpart. The first derived Nygaard graded comparison, using the divided Frobenius and first two conjugate stages of Koshikawa–Yao, has H^-2 of total cofiber equal to these respective modules (with the stated common twists). The grade-zero conductor square is cartesian, so its contribution cancels. In particular:

| M | ordinary B/b-rank | relative log B/b-rank |
| --- | ---: | ---: |
| 5 | 30 | 50 |
| 25 | 6900 | 7500 |

Each length over B is the displayed rank times v. The groups survive reduction at the original finite precision p^n. This is a typed first-grade failure of naive conductor excision for the actual *relative* derived prismatic test. It is not a failure theorem for all unfiltered prismatic or syntomic cohomology, and not a computation of the whole original absolute supported weighted transfer. It is also not a contradiction to AKS39 ordinary finite-flat cohomology excision.

## 2. AP187 — The correct animated saturated reduction

The actual derived base change is F0der=E0 tensor_E^L F, not the discrete conductor quotient F0. Its inherited relative log cotangent base change and completed derived log-prismatic algebra base change hold by the prelog pushout and the stated derived functor hypotheses. The Tor calculation from 0->I->E->E0->0, using RA187's actual periodic resolution, gives

* pi_0(F0der)=F0=F/b^(M-1)F;
* pi_(2i)(F0der)=F0 for i>=1;
* pi_(2i+1)(F0der)=(F/b)^(M-1) for i>=0.

Every positive group has B-length M^2(M-1)v. Replacing F0 by F0der restores the actual derived saturation base change, but the resulting underlying module square has total cofiber fib(F0der->F0), not zero. Thus one may not borrow ordinary conductor cartesianness for this replacement. The assertion of derived prismatic algebra base change does not assert base change separately at every Nygaard level or for higher gauge maps.

## 3. AP188 — Positive truncated descent and a precise simultaneous-fiber interface

[Proof](../research/additive-period-geometry/121-first-grade-class-descent-and-joint-fiber.md). On the same literal relative log conductor square let X be the first derived Nygaard grade, P_X=holim(X_F->X_F0<-X_E0). The comparison cofiber of X_E->P_X is (tau_<=-2 L_{E0/E})[-1], concentrated in strictly negative degrees; H^-1(P_X)=G=A_W^(M(M-1)/2), while H^-1(X_E)=0. H^0(X_E)=E up to the common twist is B-torsionfree. Hence the comparison is an isomorphism on H^j for every j>=0, integrally and after every derived reduction modulo p^N. In the latter case the first extra negative cohomology is G/p^N.

In particular the first-grade comparison preserves degree-one classes and their first homotopy group. It does not preserve all higher homotopies or give a multiplicative split. If actual shifted source/target complexes for the two marked cups are identified with comparisons of this type, with their *genuine* maps, write J=fib(X->Y1⊕Y2). Then H^j(J_E)->H^j(P_J) is an isomorphism for j>=1 and the H^0 correction is a naturally split module extension by coker(G_X->G_Y1⊕G_Y2). The same holds for the stated finite reductions. This is a conditional, typed interface for E-037, not an assertion that the original source or marked cup targets already have these identifications. It specifies which extra map on the negative groups must be retained. No replacement of either original integral marked cup homotopy is authorized.

## 4. AP189 — New reference boundary: order-four projected correction

[Proof](../research/additive-period-geometry/122-order-four-scalar-reference-boundary.md), [check](../research/additive-period-geometry/check_c38_order_four_projection.js). A45/A243 establishes b/2=0 mod2, so b is divisible by 4, while d is even. A244 defines the new actual mod-eight reference y8* and its fine boundary Delta8, with d/2 given by the strict 714 pairing. Credit A45 for the new b digit and reference; no duplicate evaluation of b/2. C36/A43/CB107's prescribed mod-four integral boundary vanishing remains settled.

On A210's actual case-3 strict primal cocycle x=2 beta mod32, use E=d(tilde beta)/32. The m3 row mod8 of rho is (0,4chi_lambda,4chi_lambda,1,0), so E3 mod4 is a scalar 2-cocycle. In a local strict primitive its class equals B_4(q3)+2 chi_lambda cup(q1+q2), with B_4 the order-four Bockstein of a binary character. Local class field theory and the actual rational places show that some signed product a of 3,5,7,43 kills all odd and real local classes by B_4(chi_a); the dyadic class then vanishes by mod-two reciprocity and the local reduction isomorphism. Global localization injectivity follows from Poitou–Tate and the rational fourth-power test. Replace beta by beta+16m3 chi_a without changing the strict x. There is an actual Z/4 scalar primitive h for the corrected E3. Neither the correcting a nor h is explicitly computed.

This gives a second explicit cochain route to A244's new reference-boundary pairing, with the original strict local primitives and invariant sum retained. Divide the integral cup cochain by 8 using its verified mod-four contraction; subtract the corrected scalar nullhomotopy in the compact-support fiber. The resulting local mu_32 cocycles give the required invariant sum; no assumed local independence of choices. The finite fallback uses the actual stable scaled lattice with Q of moduli (4,4,4,16,16) and Q' of moduli (4,4,4,4,16), central kernel Z/4 in m3. The action factors through mod32 and has order 1024. The 32 possible rational corrections give ambient affine images of order 32768 or 65536, hence a possible central extension of the actual image of order at most 262144. Actual Galois image is not asserted equal to the ambient image; global existence comes from duality, not group enumeration. No number field realization or local invariant evaluation is supplied. This is a fallback to A244's direct route or CB108, not a claim that the fallback is computationally cheaper.

## Verification and limits

Both new scripts were actually executed in the ECMAScript tool isolate, not claimed local Node or Lean execution. Reproduce in a checkout:
```sh
node research/additive-period-geometry/check_c38_conductor_quadrics.js
node research/additive-period-geometry/check_c38_order_four_projection.js
```
First: 18 exact finite presentation checks, M=5,25, v=1,5,2, L=1,2,3 and R=min(M,v+1), all passed; they test the relations of the presented ideal powers/symmetric squares after reduction, not a newly invented truncated ideal or prismatic-stack evaluation. Log symmetric kernel unit-pivot checks included. Second: all 32768 mod32 action matrices, kernel generators, 163840 section edges, and all 32 correction-mask affine kernel counts passed. These establish the stated finite algebra, not the actual invariant sum.

The mathematical proofs and their dependencies are in AP186–189. Koshikawa–Yao's relevant text and PDF page images were inspected (the theorem statements on the log cotangent pushout, derived prismatic multiplicativity and derived Nygaard comparison); the Planas-Vilanova low-degree AQ identity was checked in the text, but the requested PDF screenshot was inaccessible. No independent proof review of the entire derived comparison or kernel certification is claimed. Preserve AP176, AP181, AP185, AKS38/40 and A240 as distinct actual obstruction tests; do not identify their coefficient categories. RA192's saturated row mixing does not need to be redone.

H05/AHE24–29 read at publication interface: restricted growing-shadow/CM separation, exact three-isogeny parity-coset changes, secondary one-conductor obstruction and differentiated coherent residue correction are retained within their scope. In particular AHE29's exact horizontal costs (3,5,4) and (5,8,6) at the six p=5 rows concern the particular coherent monomial section, not the raw higher supported mapping spectra. They are additional constraints, not a cost-free substitution for either marked cup. No independent audit of H05 or uniform lower bound is claimed.

Original logistic high-order scarcity remains open; no new asymptotic incidence theorem in this round. AP184's arbitrary-lift counterexample to formal Fourier inference is binding. A241's concentrated-family envelope and H's stronger ambient density/exceptional count concern different sets. AP179 and all determinant/metric costs are retained, but do not supply an independent degree sign.

## Ordered next steps

1. C-039/E-037: use the actual AP177 trace-specific ambient transfer and identify its original total-Cartier supported mapping spectra, both endpoint arrows and both source ideals. Test the first-grade AP188 interface on the genuine shifted cup complexes and compute their induced maps on G; retain AP187's full animated overlap, AP181's total Cartier correction, AP176/A240/AKS40 cup/unit defects, AP185 and AHE29. Do not demand a whole-residue section or invoke arbitrary conductor excision.
2. With A-039/Main: evaluate d/2 using A244's new reference boundary or CB108's actual primal globalization; AP189 supplies the order-four scalar-correction fallback. Then pursue remaining digits/exact scalar. b/2 is already settled by A243.
3. Prove actual original logistic high-order scarcity beyond finite tests, using the distinguished paired arithmetic representatives rather than arbitrary paired lifts, and keep the concentrated-family incidence separate.
4. With D/E/H seek an independent comparison/degree on the actual marked object, preserving all finite and real costs, both endpoint/source data, and the actual secondary operation. No central gate passed.
