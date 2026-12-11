# RA193 — Explicit binary global primitives for the A234 cocycles, without class-field computation

E-034 / CP-E26. Input A42 adc4c6d2b8c97064f58e08ff07bff316e123d017, especially A234–235, using their actual fixed-fiber A210 strict representative and marked quartic frame. This gives a global cochain construction for every one of the sixteen candidate binary primitives in A234. It does NOT identify the actual alpha,beta/frame or evaluate the remaining Artin sum. We keep A42's exact actual-cocycle formulas and the genuine F7/F9 stopping criteria. All computations below are explicit rational norm identities and binary linear algebra; no number-field class group is postulated.

## 1. An elementary cochain primitive from a norm identity

Let S={2,3,5,7,17,43,infinity}, G=G_Q,S, and chi_a the binary Kummer character of an S-squareclass a. Suppose nonzero squarefree signed a,b have an identity

    x^2-a y^2=b c^2

with x,y integers, positive c supported on the finite S, and b nonzero. Fix all roots in one algebraic closure, including r_a=sqrt(a), r_b=sqrt(b). Choose u=sqrt(x+y r_a) and put v=c r_b/u; thus v^2=x-y r_a. Both radicands are nonzero. Write u_0=u,u_1=v. For g in G set

    g(u)=(-1)^h(g) u_(chi_a(g)).
    g(v)=(-1)^(h(g)+chi_b(g)) u_(1+chi_a(g)).

The second equality follows from the actual product u v=c r_b. Composition proves

    d h(g,g')=chi_b(g) chi_a(g').

Consequently N_ab=h+chi_a chi_b (the last product is pointwise) satisfies d N_ab=chi_a cup chi_b. The formulas specify a global primitive with actual algebraic roots. They do not invoke a vanishing theorem to select independent local primitives.

All roots used here are unramified outside S: over Q(r_a,r_b), the two algebraic integers x +/- y r_a have product b c^2, an S-unit. They are therefore units at every prime outside S. The square-root extensions of such units are unramified at those odd residue places. The compositum of both square-root fields is Galois by the displayed conjugation identities. In particular N_ab is a well-defined continuous cochain on the **actual** G_Q,S. The choice of signs for the algebraic roots affects a primitive by a genuine global binary character. Arbitrary unrelated local root signs would not be a valid choice of a global cochain.

For distinct S-squareclasses the commutation cochain chi_a chi_b satisfies d(chi_a chi_b)=chi_a cup chi_b + chi_b cup chi_a. These are exact ordered cochain identities; no commutativity at the cochain level is assumed.

## 2. A complete small basis of actual zero cup cochains

Order the squareclass generators as (-1,2,3,5,7,17,43). Use the 49 binary tensor coordinates e_i tensor e_j, in row-major order (index 7i+j, starting at zero). For each pair i>j, in increasing i and then j order, use a commutation vector e_i tensor e_j+e_j tensor e_i with its primitive above. There are 21 such columns (indices 0..20). Append the following 22 norm columns, in exactly this order, with coordinates chi_a tensor chi_b:

    (a,b,x,y,c)
    (-2,2,0,1,1)
    (-1,2,1,1,1)
    (-3,3,0,1,1)
    (-2,3,1,1,1)
    (5,-1,1,1,2)
    (-5,5,0,1,1)
    (-7,7,0,1,1)
    (-7,2,1,1,2)
    (-5,6,1,1,1)
    (-6,7,1,1,1)
    (17,-1,1,1,4)
    (-17,2,1,1,3)
    (-5,14,3,1,1)
    (-17,17,0,1,1)
    (43,-3,4,1,3)
    (43,-2,5,1,3)
    (-17,21,2,1,1)
    (34,-15,1,2,3)
    (-43,43,0,1,1)
    (-7,43,6,1,1)
    (-86,10,2,1,3)
    (-34,43,3,1,1)

Every identity and the S-support of c are checked exactly in the accompanying script. The exploratory search over signed squarefree a supported on S, 0<=x<=80, 0<=y<=19 with gcd(x,y)=1, found 807 distinct ordered nontrivial squareclass norm pairs; Gaussian elimination in the 49 coordinates gave the displayed 43 columns including commutations. The search is not necessary to verify the result, since the finite list itself is a certificate.

The 43 columns are linearly independent. The map of ordered cup tensor coefficients to the seven local Hilbert-symbol values has rank 6 (exact calculation of the 49 basis columns, with reciprocity checked on each). Its kernel has dimension 43, and each of the above columns lies in it. Thus they form a full basis of the kernel of this local scalar-symbol map. In particular every tensor expression in the seven rational S-characters whose total Hilbert class vanishes has a specified global cochain primitive given by linear combination of these 43 cochains. This establishes the cochain statement directly, even without appealing to injectivity of global H^2 localization. The actual scalar Poitou–Tate injection used in A42 is consistent with it.

## 3. Application to the sixteen actual A234 alternatives

The squareclasses of lambda=96/215 and mu=119/215 are respectively 1290 and 25585. For each of the A234 alternatives define the ordered tensor expression

    J = chi_mu tensor chi_alpha + chi_beta tensor chi_lambda
          + chi_gamma tensor chi_gamma.

The following hexadecimal masks are coefficients on the ordered 43-column list above; bit j equal to one means include primitive j. All tensor identities were checked by exact elimination and multiplication back into the original 49 ordered coordinates. Thus the specified cochain sum xi has d xi=J as a cochain equality, including the order of its cups. A zero gamma character for gamma=1 is treated as zero.

| A42 case | alpha | beta | gamma | mask |
|---:|---:|---:|---:|---|
|2|-51170|-17|1|4c49f5de651|
|2|-51170|17|129|4449d9fe659|
|2|51170|-17|301|44415556611|
|2|51170|17|21|4c4179d6719|
|2|-357|-42|129|4c49938e66d|
|2|-357|42|1|4449bfae665|
|2|357|-42|21|444133a672d|
|2|357|42|301|4c411f26625|
|3|-51170|-42|129|10f7e3d65f4|
|3|-51170|42|1|18f7cff65fc|
|3|51170|-42|21|18ff43fe4b4|
|3|51170|42|301|10ff6f7e5bc|
|3|-357|-17|1|10f785865c8|
|3|-357|17|129|18f7a9a65c0|
|3|357|-17|301|18ff250e588|
|3|357|17|21|10ff098e480|

These are global radical cochains on G_Q,S, not solutions of another auxiliary overgroup relation test. Every actual A234 candidate has such an explicitly specified primitive. The input A42 proves that the true alpha,beta belong to this list, not that any particular row is the true one. Thus in A234.3

    f=F_0+4(Theta+xi)+2 tilde_chi_gamma mod 8

the xi step can now be performed algebraically for every candidate with no ray-class group computation. The remaining Theta=H_M+(A+1)Z uses A42's actual w_ij square roots with their row and column products in the genuine elliptic division field. Those products and the actual A210 cochain values must still be matched. In particular the existence of explicit xi for every candidate does not prove that the local sign pattern of an arbitrary candidate is compatible with the original strict class.

A235's exact four-place Artin formula for d mod2 remains the desired value. It depends on the local restrictions of this global f and the true A210 local primitives. Changing xi by a single global binary character does not change it, by reciprocity. But varying individual local sign choices without imposing their relations in the common arithmetic splitting field is not justified by this observation. We have not made that substitution. We have not determined the actual alpha,beta candidate or evaluated the local compatible w_ij, norm-radical and elliptic frame signs. Consequently no new d parity, F7/F9 lift or next b digit is asserted.

This is a constructive removal of the A234 residual binary class-field/embedding computation, not of all arithmetic evaluation. A42 already supplies the non-binary F_0 and Massey primitive, the actual candidate reduction and the Artin formula. The degree-16 and later degree-4/8 ray-class algorithms of A231/A234 remain valid alternative methods, but the explicit norm identity construction can replace the binary primitive step for this particular S. It neither gives the class group of those fields nor applies automatically to the F9 stable-basis lift.

## 4. Verification and continuation

The exact checker check_e26_norm_and_rows.js (same script also checks RA191/192/194 algebraic identities) constructs and verifies the 43-column basis, computes the rank-six seven-place Hilbert map, verifies the Hilbert kernel for the columns and all sixteen masks, and checks multiplication of each mask back into the ordered tensor coordinates. The proof in §1 verifies the cochain law for each norm identity uniformly, including the sign. No black-box class-field existence theorem is used to construct the primitives. The initial local PARI/GP/cypari2/Sage check found none available; an attempted package-index refresh failed DNS resolution, so no class-group calculation was performed. The finite norm certificates avoid that software blocker for the binary primitive.

Next arithmetic task: identify the actual A210/A234 frame/candidate and compute the restrictions of the specified global radical cochains on the *same* local Galois embeddings as the actual elliptic and strict cochains. Use A235's four-place formula. A complete compatible local sign solver or actual field calculation is needed; we do not infer a bit by allowing independent local embeddings of each norm field. The first canonical b digit zero, F6 existence and F7/F9 tests remain as in A42.

## Publication refresh: independently overlapping CB106

During this continuation Main CP080 adb70887a6a3c0533b3d169d1b91439bb3ed592a published CB106 (research/grh-comparison/104-explicit-steinberg-primitives-for-massey-correction.md), independently solving exactly this binary primitive subproblem via 22 Steinberg tensors and 21 cup swaps of rank 43. Credit that overlap. Its two- or three-norm-pair candidate expressions are sparser than the present general basis algorithm, and should be preferred for actual local evaluation. RA193 is an independent explicit norm-identity certificate and cochain proof; it does not count as a second solved arithmetic milestone. C35/AP178 has provisional degree-eight ray data and an independently audited CB106 sparse list; its class-group certification/Artin values remain uncomputed. For A-037 prefer the actual CB106 local sign computation. No parity or F9 lift is claimed.
