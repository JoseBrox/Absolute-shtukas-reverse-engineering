# CP-A52 — Certified norm obstruction, full division-tower obstruction, and actual overlap phase loss

**A-043, F0.7b / F0.5c.** Start: Main CP087 e05592a7a6fb3b4920572abd3effc5baac9a22b9; A51 ccf655865f8ceed06d88e98b03589b40447acf38. Issue #10 scope 7678649632. Read CURRENT, cornerstone/A-043, mailbox protocol, AGENTS, WORKFLOW, MASTER_PLAN, STATUS, CP087 and its P/O notes. A-043 remains operative at refreshed main 46e96f931974e0c58b866f562da6e9ad4ae8eefe (publication-readiness update; no changed CP087 input). See [actual overlap cotangent and Ext detector](CP-A52-overlap-cotangent.md) for A274–275. The fixed-fiber bit d/4 is NOT evaluated here. The A50 reduction W6=Z7=1, epsilon=1+d/4 mod 2 remains the pinned scoped input, as does A255's specified Delta16 strict-714 pairing.

## A271. Certify the obstruction in the actual modified field, independently of class-group certification

Keep S={2,3,5,7,17,43} at finite places and the actual marked field of A265–267. Put lambda=96/215, mu=1-lambda, r=x(A4), u²=-r, r²=lambda, v_+²=1-r, v_-²=-1-r. Then
$$
K_1=\mathbf Q(u,v_+,v_-),\quad [K_1:\mathbf Q]=16.
$$
The integral generators U=12/u, V=12 v_+/u, W=12 v_-/u satisfy U⁴=46440, V²=144+U², W²=144-U². The polynomial for y=U+V+W is
$$
\begin{aligned}
P(y)={}&y^{16}-2304y^{14}+2547936y^{12}-2155382784y^{10}\\
&+1923627159936y^8-721934430289920y^6\\
&+102109223550597120y^4+12028459768941772800y^2\\
&+1482955601072505753600 .
\end{aligned}
$$
This was computed by the two successive quadratic resultants and the quartic resultant, and irreducibility was checked exactly with SymPy. In particular use the actual specialization, not a generic cusp field.

**Theorem (exact arithmetic certificate).** For every a in K1* with even valuations outside the primes over S,
$$
v_5(N_{K_1/\mathbf Q}a)=0\pmod2 .
$$
In particular no S-unit has norm squareclass mu. The theorem also applies when the Kummer class of a is unramified outside S modulo 16, because those outside valuations are then divisible by 16.

**Proof.** The explicit polynomial T(X) over Q[y]/P is stored in [verify_k1_certificate.gp](../computations/CP-A52/verify_k1_certificate.gp), together with its entire rational coefficient list. Exact verification with PARI/GP 2.17.3:

- P irreducible; maximal order verified with nfcertify, returning the empty unresolved-prime list. The field is totally imaginary, signature (0,8), absolute field discriminant 58685668845084705344346242761233975808052726612361216000000000000. This is the certified field discriminant, not the tower-order discriminant of A266.
- T is irreducible of degree two over K1 (nffactor). The norm of its relative discriminant ideal is 1 (rnfdisc).
- All four primes over 5 have residue degree 1 and are inert in K1[X]/T. Every prime over the other five rational primes of S splits. These exact splitting tests were first computed by relative prime decomposition and then independently by the local square test for the radicand of T. There are 26 primes over S; the independent local-square flags are 1 except for the four consecutive entries over 5, which are 0.

Write E=K1[X]/T. This is a quadratic extension unramified at every finite place, with no real places of K1. Global Artin reciprocity for principal fractional ideals implies that the sum of valuations of a at the inert primes is even. Terms outside S are even by hypothesis. The only nonsplit primes over S are the four over 5, all of residue degree one. Hence that sum modulo two is precisely v5 of the rational norm. But v5(mu)=-1. This proves the claimed obstruction. The proof uses the explicitly verified extension, not the assumption that a computed class-group presentation is complete.

**Construction and verification status.** Local PARI/GP was unavailable at A51; as permitted by A-043, used bounded branch-local GitHub Actions jobs installing pari-gp. Run [49152678672](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/actions/runs/49152678672) produced a provisional BNF and S-unit presentation with 34 generator norms all square; class-group certification timed out at the bounded limit (exit 124). Do not use this as a certified presentation or claim that all S-unit norms are squares. A first class-field driver had a GP multiline parsing failure (run 49154049945; its nominal workflow success was not a mathematical success). Corrected it, explicitly checked the relative polynomial, discriminant and decomposition in run [49154397965](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/actions/runs/49154397965), and independently verified the same polynomial **without BNF or class-field construction** in run [49154790089](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/actions/runs/49154790089), which completed successfully. See [independent verification output](../computations/CP-A52/verify_k1_certificate-output.txt). The proof does not depend on GRH, a regulator bound, or eventual success of bnfcertify. The provisional class-group calculation was only a search oracle for an explicit certificate. Archived the workflow inputs under computations/CP-A52 and removed the temporary active branch workflows after completion.

For another useful distinction from a local norm search, take F=Q(r). If b=N_(K1/F)(a) and N_(F/Q)b has squareclass mu, then N_(F/Q)(b/(1+r)) is a rational square. Hilbert 90, applied after removing that rational square root, gives b=(1+r)q c² for q rational and c in F*. Since F is unramified outside S and b has even valuations outside S, q is represented by one of the 128 signed rational S-squareclasses. Necessary local conditions are
$$
(b,-r)_w=(b,1-r)_w=(b,-1-r)_w=1
$$
at each place w of F, since K1/F is the actual multiquadratic extension with these three generators. The exhaustive exact Hilbert-symbol calculation [quadratic_norm.py](../computations/CP-A52/quadratic_norm.py) returns q=1 or 1290, the same class in F. At 2, 1+r is a square by v_w(r)=5>2v_w(2)=4; use the norm projection formula for the rational q. At odd ramified places use r or 1/r as uniformizer; at split places use the two Hensel lifts, and test both real signs. This verifies the actual necessary local tests, not global norm sufficiency or a local-global norm theorem for this multiquadratic extension. In particular local tests leave a candidate while the global supported norm-parity certificate excludes it.

## A272. Exhaust all single invariant-row transfers at precision 16

The obstruction is not peculiar to the particular modified vector e3+4e4. Use the actual CB77/A210 marked image G16, the 2048 matrices with a odd, b,c even, d=1 mod4. The row action on the twisted dual is the right action by rho=det(g) Sym⁴(g). For v in T*/16 let H_v be its stabilizer, K_v the associated fixed field in the marked division field.

Consider an attempted single transfer
$$
\operatorname{Cor}_{K/\mathbf Q}(v\,\kappa_{16}(a))
$$
where K contains K_v, v is invariant over K, and the scalar Kummer input is S-unramified. Reduction to precision 2 commutes with corestriction, and the residual coefficient action is trivial. Hence its residual is the constant row v mod2 times the quadratic character of N_(K/Q)(a). For the prescribed nonzero residual e3 chi_mu it is necessary that v mod2=e3 and the norm have squareclass mu. This necessity holds before attempting the higher mod16 match or any compact-support lift.

**Exhaustive exact orbit calculation.** Enumerate all 32768 lifts of e3 under the actual G16. For a representative v and its entire orbit, compute the local decomposition orbits under the specified F,I matrices in both A210 marked frames at each of 5,7,17,43. For each decomposition orbit of size n, compute the inertia orbit size e and f=n/e. This is the residue degree of the corresponding prime of K_v: inertia is normal in the decomposition group. The matrices are the conjugates of diag(p,1) and the upper unipotent of step 2 by the actual two frames; normalize the sign to d=1 mod4 as in A210. All required p have odd valuation in mu. If neither allowed frame has any odd f above p, the norm from K_v, and from any containing K, has even p-valuation. The test deliberately allows the frames independently, so it only discards fields that fail a necessary condition even in this larger test.

The orbit counts in [orbits.cpp](../computations/CP-A52/orbits.cpp) are:

| orbit size | 16 | 32 | 64 | 128 |
|---|---:|---:|---:|---:|
| lifts of e3: number of orbits | 128 | 160 | 144 | 128 |
| pass every odd-residue-degree test | 64 | 0 | 0 | 0 |
| passing stabilizer fixes an element in the orbit of e3+4e4 | 64 | 0 | 0 | 0 |

All 560 orbits are exhausted, covering 32768 vectors. The last line is an exact subgroup-containment test: every member of H_v must fix the same element of the orbit of e3+4e4. The two stabilizers in the surviving case have the same index 16, so containment is equality. Thus each surviving field is a conjugate of K1. For a containing field K and unramified scalar input, taking its norm to K_v still gives even valuations outside S, by the valuation formula for norms (indeed multiples of 16 for mod16-unramified input). Apply A271 in the conjugate K1. This excludes every remaining orbit.

**Conclusion.** No single transfer of this form produces the prescribed residual. This is stronger than the negative generic cusp-unit result of A266 and the local residue-degree obstruction of A265. The same enumeration for residual e1 and e1+e3 gives 560 orbits each, with the same size counts, and zero passing the four local odd-residue-degree tests. These two supplementary checks do not replace the required e3 proof. We do not exclude sums of transfers with different norm squareclasses, genuinely mixed coefficient cochains, or the prescribed lift itself. In particular this is a restriction on a construction of the lift, not a computation of Delta16.

## A273. Actual Kummer characters in the scalar contraction; obstruction in the full elliptic/rational radical tower

Retain the actual A267 strict primal cocycle x=2 beta modulo 32 and modified row v=e3+4e4. The A267 contracted scalar cocycle on H=G_(K1,S) is c=8 C4 mod32, with
$$
C_4(g,h)=D_J(g)s_4(h)+2U_J(g)z_2(h)+2V_J(g)z_3(h)\pmod4.
$$
Here s4=kappa4(200/u), D_J=chi kappa4(-is)+2 chi_2, U_J=c_g/8 mod2, V_J=(a_g²d_g⁴-1)/16 mod2. Write s=x(B4)-1, s²=mu, and use the actual compatible radical phase conventions of A267. On this subgroup the known IR2.7 identities on the quadratic F subgroup give z2=chi42, z3=chi_(2(1-r)). The new finite calculation identifies the remaining two field-specific quadratic characters:
$$
U_J=\chi_{2u},\qquad V_J=\chi_{-2(x(A_8)-1)} .
$$
Indeed the actual stabilizer matrices c=0 mod8, a²=1 mod16, b/2=chi_-1 mod2 fix x(A8). Use the actual marked 16-division roots at good prime 2857, checking all 128 stabilizer matrices. The six character columns are chi_-1, chi_2, chi_u, and the three square-root ratios for x(A8), x(A8)-1, x(A8)-lambda, using f0(A16), f1(A16), f_lambda(A16). For sqrt(u) use the actual phase zeta8³/Lambda8 (the sign is immaterial here). Binary elimination in [scalar_characters.js](../computations/CP-A52/scalar_characters.js) gives masks 6 and 19 for the displayed two identities, with the redundant equivalent masks in its output. The checks are on the marked arithmetic roots of A238/IR2, not freely assigned characters. All named radicands are units away from S by the good-reduction prime-to-p torsion and the earlier actual root identities. Substitution gives an explicit quartic cup and three binary terms for C4, with the indicated coefficient inclusion and phases. This makes its field-specific inputs explicit; it does not supply a primitive.

There is also an obstruction to constructing a Z/32 primitive for c on the **full actual elliptic division tower with rational Kummer radicals**, not merely the finite projected overgroup of A267. On the actual marked image G_infty of A210 every quadratic character factors through G8: an element in the kernel of mod8 has a Gauss decomposition into upper/lower unipotents with off-diagonal entries in 8 Z2 and diagonal factors in 1+8 Z2, each a square in the actual marked group. Thus such an element is killed by any binary character.

The exact [elliptic_character.js](../computations/CP-A52/elliptic_character.js) computes all 16 binary characters of G8 by generator traversal and relation consistency. The actual character chi42 cannot factor there. In the actual two marked frames at 3,5,7 its normalized Frobenius/inertia value pairs are respectively (1,1),(1,0),(1,1); the local comparison leaves respectively 4,1,0 candidate characters. These are necessary tests using the two actual-containing frame possibilities. Hence there exists y in the kernel of the full elliptic representation with chi42(y)=1.

Choose g in H with exact elliptic matrix [[1,0],[8,1]] using the full image input; call it g0. Both g0 and y have cyclotomic character 1. Their images commute in the compositum of the entire elliptic division tower and rational S-unit radical towers: the elliptic image of y is the identity, and on the radical coordinates the cyclotomic semidirect law reduces to addition for both. In fact adjoining further rational radical towers has the same conclusion. Both belong to H. But D_J(g0)=0, U_J(g0)=1, V_J(g0)=0, whereas D_J(y)=U_J(y)=V_J(y)=0. Therefore
$$
c(g_0,y)=16,\qquad c(y,g_0)=0\pmod{32}.
$$
A scalar coboundary on commuting quotient elements is symmetric. As c descends to these quotient data, no scalar primitive can factor through this compositum. The argument does not assert that g0 and y commute in the actual Galois group. It shows precisely why even unbounded precision on the rational/elliptic tower does not solve this primitive problem: genuinely field-specific extensions outside it are required if one uses this contraction. No claim that c itself is nontrivial in H²(H,Z/32), and no numerical Delta16 pairing follows. Together A271–273 justify redirecting the principal arithmetic effort away from the single-transfer/primitive route on this modified field.

## Verification and dependencies

- Actual local exact programs: g++ -O3 -std=c++17 computations/CP-A52/orbits.cpp -o orbits; ./orbits; python computations/CP-A52/quadratic_norm.py. Executed locally, exact outputs archived; Git blobs match the executed files.
- Actual ECMAScript checks: scalar_characters.js and elliptic_character.js (node-compatible; pinned finite arithmetic inputs); 128 marked stabilizer evaluations, 128-element mod8 generator traversal and 16 binary character tests. See outputs. No unchecked finite-quotient solution promoted to an actual global one.
- Exact certificate verification: gp -q -f computations/CP-A52/verify_k1_certificate.gp with PARI/GP 2.17.3. See independent run and output. For construction details and earlier failed checks see k1_sunits.gp, k1_norm_certificate.gp, outputs, and first-failure note. The verification script has no BNF step. References: [PARI general number field functions](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html), including nfcertify, rnfdisc, nfislocalpower, rnfidealprimedec, and classical global Artin reciprocity for unramified abelian extensions.
- Publication refresh C43 d201088aab0768046c80f195e9a6bd89069ecfff, E31 f459923bd819db32f0e5e1d8be22ff8099b9bc75, H10 6873cd3c3e6d40fdf73f2e603abfa503a5868fa7, S009 developing audit 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2. Read actual handoffs C43/E31/H10; Support latest selector-counterexample commit noted (outside A-043 arithmetic task). Start dependencies C42 5a48836b1c30a3d3b0001b1ffbb69abd35f29b59, E30 b451b7b81582e9791f10f3729f857fc4219301ca, H09 b0d882f9983c6e85de3d6c385201dbcea724b37f, S11 31e92007c186fffef129c61de10f6b0a98a05561; frozen IR79 328e472550620b4750ca10b53ce7845e4556503f. This is a scoped refresh, not a full independent replay.
- A274–275 independently overlap the actual cotangent presentation of RA213 and phase loss of AP203; see the supplement for precise different output conventions and the linearization of the ordinary Ext witness. Retain the C43 second-root path/true phase coefficient distinction, E31 ordinary allowable-lift image and intermediate chamber Ext, and H10's typed divided outputs and weight-dependent torsion. None computes the original higher marked comparison or numerical Delta16.

## Precise next steps

1. Highest A-043: actual Delta16 strict-714 compact-support pairing, with a different construction (mixed coefficient or a sum of transfers with compatible norm squareclasses, or direct pairing). No repeat of single invariant-row norm search. Keep the 119 pairing separate; epsilon follows from A50 once d/4 is known.
2. With C/E/D: retain both the ordinary overlap's surviving Ext and the relative cotangent phase, original W-path and the correctly typed higher coefficients. A274–275 show explicit losses for the first-order detector; the actual higher source-ideal, Frobenius and marked homotopy maps are still missing.
3. Prove the unrestricted weighted residual beyond A257 on the concentrated A241 pool; no new asymptotic incidence theorem in this session. Keep independent degree and metric tasks separate. No central promotion, no main edit or merge.
