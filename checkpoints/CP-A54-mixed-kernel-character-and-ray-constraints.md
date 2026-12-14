# CP-A54 — Mixed kernel restriction and certified order-eight ambiguity

A-044, F0.5c-A/F0.7b. Start A53 d67fb8c452c1c76f5038dfa4ca5bcde2099ae44b; Main CP088 892a78a4d96190986512de07efebb37f242a85eb (scope issue #10 comment 7684516919). Publication Main 3fe39185e2eed1923e1a927bb6f2b238c837d42f, A-044 unchanged; new T-001 has separate ownership. Refreshed C44 894424f1931e91d17e74221fd66fab78015f1276, E32 8c119e439dd3316fc788bbf5f0b279b4babcc877, H11 6ba74a452e97d6c6a41ea36da26ace1c3d04d148, S-Struct 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8, S-Dyn e0a9b916c838b321e10769211b99b2e700853399, S009 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2. Independent IR79 frozen 328e472550620b4750ca10b53ce7845e4556503f. Read CURRENT, assignments, AGENTS/WORKFLOW/MASTER_PLAN/STATUS, CP088, CP088-R/O and refreshed specialist handoffs. No merge or central gate promotion.

**Result on the pinned arithmetic inputs:** an actual mixed-coordinate restriction at modulus 256 gives a scalar cochain on the quartic cyclic-kernel field, with explicit cup defect and an ordinary order-eight restriction on the degree-eight kernel field. The projected affine ambiguity has precisely two squareclass alternatives there. A *certified* quartic ray calculation proves an ordinary order-eight character whose binary reduction exchanges them. Thus these scalar constraints, even considered together, cannot determine d/4. This is a new restriction/obstruction, not another scalar-transfer search and not a numerical evaluation of the bit. A further coordinate coupling remains necessary.

## A278. Actual mixed scalar restriction on the two cyclic kernel fields

Use A253/A255, IR15–17 and the actual integral lift Y of the prescribed y8*. Write g=(a,b;c,d), chi=det g, D(g)=Sym^4(g^{-1})^t in the marked coordinates, B=b/2 mod2, A=c/2 mod2, j=(d-1)/4+chi_2 mod2, a0=(a^2-1)/8 mod2, m=kappa_16(mu), with the compatible root extending the actual M8 of IR16. Here lambda=96/215, mu=119/215. All cochains use the marked phases, including the norm-pair sign h15 of IR16/A255. The pinned formulas are
$$
\begin{aligned}
Y_4&=-4m^2+32(jB+j+\chi_2 B+h_{15}+\alpha_4)\pmod {64},\\
Y_3&=m+4\kappa_4(30)+8jB+8\epsilon_3\pmod {16}.
\end{aligned}
$$
In the second formula epsilon_3 denotes the binary odd-coordinate correction, not IR18's precision-boundary epsilon. The other coordinates have Y0 divisible by16, Y1,Y2 divisible by4. The phase relation is ab/2-chi*m=4a0 mod8, with a0=j+AB mod2. The rational binary alpha4 here is the same coordinate in A254–255. On the pinned marked readout the unknown bit is (alpha4,2)_2 in additive Hilbert-symbol notation.

Use H0={b=0 mod8}, H={b=0 mod16} in G_Q,S (preimages under the actual representation). These are the stabilizers of the cyclic B8 and B16 kernels, of indices4 and8; H normal in H0. The associated fields are
$$
F_0=\mathbf Q(u),\qquad u^4=\mu,\quad s=u^2=\sqrt{\mu},
\qquad F=F_0(v),\quad v^2=2u(1+u^2).
$$
The marked values are u=M8^2=f1(B8) and v=sqrt(2) f0(B8) M8 from the B cyclic-isogeny chain (A231, IR16); no choice of new independent radical signs. The quartic polynomial is irreducible by the valuation at7. The degree-eight formula can also be checked by the actual stabilizer and explicit polynomial below. On H0 write B8=b/8 mod2. Since u is fixed and v transforms by (-1)^B8, B8=chi_{2u(1+u^2)}. The phase relation gives m/4=j+B8 mod2, and chi_u=m/4 mod2. Hence j=chi_{2(1+u^2)} on H0. The sign of v was checked on all 512 marked mod16 matrices in H0, directly using the actual finite-field B chain from A51.

For h in H0 the displayed formulas give Y3(h) divisible by4 and Y4(h) divisible by32. Put
$$
\eta=\chi_{30u},\quad \beta=\chi_{2u(1+u^2)},\quad
q(h)=Y_4(h)/32\pmod8 .
$$
Here beta is a scalar field character, not the strict-714 cochain named beta in A51. From Y3/4 mod2=eta and the actual row of D(g)-1,
$$
e_4(D(g)-1)=\chi^{-4}(b^4,-4b^3a,6b^2a^2,-4ba^3,a^4-\chi^4)
$$
one obtains, for g,h in H0,
$$
q(gh)-q(g)-q(h)=4\beta(g)\eta(h)\pmod8.                 \tag{278.1}
$$
Indeed the row contracted with the divisibilities (16,4,4,4,32) is zero mod256 except for the third coordinate (index3), whose contribution is 128*(b/8)*(Y3/4) mod256. The higher elliptic congruences do not affect this calculation. Since h15 on this field is chi_{160+215s} (the chosen sqrt25585 is 215s), the exact binary reduction is
$$
\bar q=\chi_{A_0\alpha_4},\qquad A_0=2(1+s)(160+215s).
\tag{278.2}
$$
The radicands are S-units, e.g. (160+215s)(160-215s)=15, and (1+s)(1-s)=lambda. Field characters and cup factors are unramified outside S.

Consequently psi=q|H is an ordinary Z/8 character of G_F,S, with
$$
\bar\psi=\chi_{A_F\alpha_4},\quad A_F=u(160+215s).
$$
The equality holds because A0/A_F=2(1+s)/u=v^2/u^2 is a square in F. This is a consequence of an actual mixed-coefficient cocycle, **not** an attempt to express Y as a sum of scalar invariant-row transfers. It needs no scalar-transfer span membership and does not contradict A277.

The replay of the rank26 affine system of A255 gives the following 9 homogeneous generators as packed 35-bit masks (hex): 2dc04e,1818500,284850c,4448542,841854e,100dfc00,c0018500,360003c00,420018500. The two affine base points are 120858602 and 1209bba02. Project onto the second seven-bit slot (alpha4), using basis (-1,2,3,5,7,17,43). The resulting masks are 6,12,116,126, representing the exact necessary list
$$
\alpha_4\in\{6,15,15351,153510\}\quad\bmod\mathbf Q^{*2}.
$$
Their additive Hilbert bits against 2 are 1,0,0,1. Since 25585 is a square in F0 (215s)^2, these collapse over F0 to classes 6 and15, respectively bits1 and0. The two affine tuples in full are not asserted to be realizable by integral cocycles. Only the necessary list from the actual A255 equations is used.

The mixed_readout.js replay checks the 8192 H0 matrices modulo32, including 4096 H matrices, 40960 row-generator contractions modulo256, 8192 quartic phases, 512 kernel signs, the older 30720 phase/defect tests and 163840 edge tests. The affine basis was extracted from the A255 finite system during this run and the projection/digits replayed independently from those packed masks. This is finite exact arithmetic using the pinned representation, not a reconstruction of Y.

## A279. Conjugation, inert-prime and local Bockstein constraints

Let tau be the nontrivial automorphism of F/F0, represented by any r in H0-H. Since beta(r)=1 and beta|H=0, (278.1) implies
$$
\psi(rhr^{-1})-\psi(h)=4\eta(h)\pmod8\qquad(h\in H).       \tag{279.1}
$$
For example, compare q(rh) and q((rhr^{-1})r) using (278.1). On abelian Artin characters this is the tau-conjugation constraint. In particular at an inert prime of F/F0 outside S, with r a Frobenius of its prime downstairs, the Frobenius upstairs is r^2 and
$$
\psi(r^2)=2q(r)+4\eta(r)\pmod8,\qquad
\psi(r^2)\equiv2\chi_{A_0\alpha_4}(r)\pmod4.               \tag{279.2}
$$
Both follow directly from the mixed law, not from separately matching Kummer radicals.

Also q4=q mod4 is a Z/4 character of G_F0,S, and its connecting Bockstein for 0->Z/2->Z/8->Z/4->0 is beta cup eta by (278.1). At every completion w above S, the local dual connecting map sends -1 in mu2 to kappa_4(-1) in H^1(mu4). By local Tate duality (modified at real places), reciprocity and the cup pairing,
$$
q_4(\operatorname{rec}_w(-1))=
2[2u(1+u^2),30u]_w\pmod4,                               \tag{279.3}
$$
where brackets denote the additive quadratic Hilbert symbol. There is no sign ambiguity because the value has order at most two. The same relation can be seen as the exact obstruction to lifting the local order-four character to order eight. Conditions (279.1–3) are necessary consequences of the actual mixed-coordinate equation. They do not assert local-global sufficiency of independent scalar systems.

## A280. Exact ray computations and a certified obstruction to this whole scalar route

Use the narrow modulus supported on S and all real places, with rational finite modulus M=32*3*5*7*17*43. It suffices for exponent8 characters: at odd primes principal units are pro-odd, at dyadic w the depth5e principal units are eighth powers (log above depth e and divide by8), and positivity at real places is retained. The quartic field is presented by X^4-119*215^3 with X=215u. For F use W=215v/2, polynomial W^8-119*215^3 W^4-119*576*215^5. Indeed v^4=4(1+mu)s+8mu, which recovers s and then u=v^2/(2(1+s)). The code verifies the field identities exactly.

All calculations below ran with PARI/GP installed on GitHub Actions Ubuntu runners using the branch's bounded workflows. Archive the scripts, exact selected arithmetic log lines (including the full printed compact relation and complete small-prime matrices), and workflow descriptions in computations/CP-A54. These are not local PARI runs. Active temporary workflows were removed after all runs completed.

**Degree-eight provisional and partial exact results.** P is irreducible; signature [2,3], discriminant -4133523705095809516433488785000000 and empty nfcertify list. A_F in W is 11W^6/1712819301000+151W^2/861720. The BNF class factors [8,8,4,2] and ray factors mod8 (8^9,4^3,2^6) were computed but full bnfcertify timed out. The first large-generator run failed with overflow in lg(); replacing the expanded generator by a compact factored principal generator gave one checked ray relation of order4 with quadratic evaluations [1,0,0,1,0,0,0,0] on (A_F,-1,2,3,5,7,17,43). Its ideal equality, local unit congruences and real signs were checked without expanding its enormous powers. It forces the alpha4 coefficient at3 to be odd, already true for all four candidates. The compact-relation run and the subsequent large-generator diagnostic timed out later; they are not completeness certificates. The large-generator conjugation run likewise timed out. Computing instead on small prime ideals through139 gave rank18 mod2, and provisional order-eight character solutions for *both* candidates, also after imposing tau-conjugation (279.1) and the additional inert-prime readings (279.2). Those runs timed out only in subsequent bnfcertify; no certified full degree-eight ray result or exclusion is claimed. They are retained for further verification, not used to decide the bit.

**Certified quartic test.** F0 has discriminant -66990968306500, signature [2,1], class factors [4,4,2]. The degree-four run quartic_bockstein.gp computes the exponent4 ray group (4^6,2^7) with nfcertify empty and bnfcertify=1. It constructs actual CRT ideles for -1 at each individual finite/real place, checking the residue congruences and signs, and computes (279.3). The local symbols are recorded completely in ray-quartic-output.txt. Both candidate binary reductions admit order-four characters satisfying all these necessary Bockstein readings. The prime ideal parity sample spans rank13 mod2. Neither solution is asserted to be q4 coming from the original mixed cocycle Y.

**The decisive positive difference certificate.** A separate certified quartic calculation computes the exponent8 ray group
$$
C_8\simeq(\mathbf Z/8)^6\oplus(\mathbf Z/2)^7 .
$$
The character vector
$$
(5,3,0,7,0,7,0,4,0,4,0,0,0)
$$
on the PARI ray coordinates respects every cyclic order relation. It reduces to chi_10: on the 36 sampled small prime ideals the parity of its Artin log equals the quadratic residue character of10, and the sample generates the mod2 quotient (rank13). Hence the equality of binary characters is global, not merely a match at some primes. nfcertify returned the empty unresolved-prime list (required by the script) and bnfcertify(B)=1. The script explicitly checks the solution congruences; check_quartic_difference.js separately replays the finite order, rank and all 36 parity checks from the archived arithmetic output. Thus, using the certified PARI number-field/ray computation and class field theory, there exists a continuous ordinary character
$$
\theta:G_{F_0,S}\longrightarrow\mathbf Z/8,\qquad
\bar\theta=\chi_{10}.                                    \tag{280.1}
$$
This is a class-field existence certificate, not an explicit defining polynomial of its cyclic extension and not an independent proof of PARI's algorithms. Unlike the degree-eight exploratory calculation, the BNF certification did finish.

**Consequence.** Take the actual q from (278.1), known to exist by the pinned actual integral Y. The scalar cochain q+theta has exactly the same order-eight defect and exchanges the two squareclass alternatives in (278.2), since 6*15=10 mod squares. Its restriction to H satisfies (279.1) because an ordinary character of H0 is invariant under conjugation by r. The inert-prime condition (279.2) holds for the changed binary character because theta(r^2)=2theta(r). Also (279.3) is unchanged because the reduction mod4 of any Z/8 character evaluates to zero on rec(-1). Therefore **the scalar mixed law and all its indicated consequences over F0 and F are compatible with both bit values**. This follows unconditionally on the pinned existence and arithmetic inputs from (280.1), without any completeness assumption on the degree-eight ray group. In particular improving those scalar ray computations alone, at this precision with this isolated equation, cannot distinguish the bit. The shifted scalar cochain is *not* shown to come from an integral L-valued cocycle, to match the other four coordinates, or to respect all global marked readouts. That is precisely the remaining issue. This does not exclude higher precision or a joint restriction carrying additional coordinates.

Reproduction records (all paths under computations/CP-A54):
- mixed_readout.js and mixed_readout-output.json; node mixed_readout.js.
- quartic_bockstein.gp, run 49193949792, job 151335385413, succeeded with BNF certification1; ray-quartic-output.txt.
- quartic_difference.gp, run 49194476270, job 151337086242, succeeded with BNF certification1; ray-difference-output.txt and node check_quartic_difference.js.
- ray_readout.gp (initial overflow run49192417774 and compact corrected run49192599077), ray_diagnostic.gp run49192999239, ray_conjugation.gp run49193273607, ray_small_primes.gp run49193363913, ray_inert_primes.gp run49193768569. Their archived logs identify the failures/timeouts explicitly. No ongoing job or claimed eventual result.
- Commands gp -q -f SCRIPT for the GP sources. References: standard local/global class field theory, local Tate duality and connecting-map compatibility of cup pairings; PARI/GP online manual, general number field functions, bnfinit, bnfcertify, nfcertify, bnrinit, bnrisprincipal, nfhilbert, nfislocalpower. No reliance on GRH in the two certified quartic tests; no claim that the uncertified degree-eight group is unconditional.

## A281. Actual root/deck character refinement and the loss under moving specialization

Apply CP088-R to the actual compensated Tate action of CP087-P3/A268–269 (not to a hypothetical global Frobenius flow). On the three-top split Kummer diagram at p=5 the phase character of top i is xi^(-2gd_i) kappa_i^(-g) from mu_M^4 to mu_L, with g=M/L, d=(1,5,2). On the identity cotangent conormal it is the column (-2d_i,-e_i); the differential column is g times that. Under compatible root refinements the phase characters at changing output level are compatible with the embeddings on character groups. Taking the p-primary divisible character towers and CP088-R's derived completion gives the shifted free completed modules and the actual integral matrix
$$
\widehat A_p^3[1]\longrightarrow\widehat A_p^4[1],
\qquad a\longmapsto(-2\sum_i d_i a_i,-a).
$$
It is split injective by minus projection onto the deck factors; its cokernel is free rank1. Restricting to the fixed-deck root alone loses the rank2 kernel of the root row (-2,-10,-4). Along the moving lift kappa_i=xi^(-2d_i) the whole phase map cancels. The latter is a specialization of the full root-and-deck action, not an equality of its conormal with zero. These statements follow directly from the native character map and CP088-R; they are statements about the specified actual multiplicative diagrams, not an identification of all original gauge operators with the derived cotangent.

Keep the nonabelian Galois action on the Tate points separate: in a compatible splitting it is (a,b)->(a,chi(g)b+a kappa_N(q)(g)), with the valuation and unit parts of kappa_N(q) both retained as in A268. The root/deck conormal matrix above is not this Galois action, and multiplying the root level is not a semilinear Frobenius operator of the original syntomic gauge. CP088-O's strict fixed-M transition and C44/E32's newer actual refinement/wrapped monic transfer must keep their actual W path, true torsion product factor and the low Ext class; do not identify their bounded module factorization with either original cup or eliminate the coefficient charge. In particular C44's new positive projected true product can have zero integrated output, a reason not to infer same-output amplification. No new higher marked comparison or independent degree lower bound follows here.

## Remaining work

1. Highest A-044: evaluate A255's actual Delta16 pairing against strict x714, now avoiding both scalar-transfer span searches (A277) and this isolated scalar restriction (A280). Seek a joint mixed-coordinate extension constraint which the explicit theta shift cannot preserve, or direct compact support. Retain the separate 119 pairing for full liftability. The exact ideal from IR17/A253 remains zero; the numerical d/4 and epsilon=1+d/4 remain unresolved.
2. C44/E32/H11 and Main/D/T: keep the actual refined root/deck and Galois distinctions and true cup/output constraints. No invented cup identification from the ordinary cotangent or pressure theorem.
3. Prove the unrestricted weighted residual beyond A257 on the concentrated A241 pool, separate from C's original logistic pool. No new asymptotic incidence estimate in this continuation.
