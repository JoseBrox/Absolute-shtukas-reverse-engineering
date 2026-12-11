# CP-A45 — Next b digit zero; explicit next-d boundary and thick overlap profile

Cornerstone A, F0.5c-A/F0.7a. Start CP-A44 bd7a3fe31397eece725adf5ec09abcc1f6fed639; Main CP081 4143d1b471c0f00defeb73490ae6334aae79337b, A-038, issue #10 scope comment 7622944169. Live main at publication CP082 a8adec04d058dcc97df31891845b288eeced5bef, A-039 acknowledged (CB108's separate smaller primal Artin test and AKS39–40). Read C36 b3095e3ae84294149809f33b8adf2184a955aa66, E26 7e6ff83ca03c718f100e364259b7736fd7bf13e4 and the CP081/082 H/D interfaces. Credit A43/CB107 and the independent C36/AP182–183 replays for the prescribed integral lift, and A44/A242 for the single-column normalization. No main edits, merge or promotion.

## A243. The second canonical digit of b is zero

**Theorem on the pinned arithmetic inputs of A210/A214/A223/A238–242, independently scoped audited in CB107 and AP182–183.** On the actual E_(96/215), weight four and coefficient prime two, the canonical b of A211 satisfies b in 4 Z2. This computes the next bit b/2 modulo2. The same calculation leaves d/2 modulo2 undetermined. It does NOT prove exact b=0 or construct the complete prescribed F8 cocycle. The proof uses genuine global projected cochains of the integral preimage whose existence was proved in A43, rather than assuming that any of the necessary local assignments gives an actual lift.

### 1. Five reference scalar cochains on the actual elliptic matrix quotient

Keep S, L=(Sym^4 T_2 E)^*, T=L^*(1), K=H^1(G_Q,S,L), F_n=H^1(G_Q,S,L/2^n), lambda=96/215, mu=119/215 and the actual marked basis of A210. Choose the A242 pointwise normalized integral representative Y with Y mod4=e3 kappa_4(mu). Let g=(a,b_g;c_g,d_g) denote the marked elliptic matrix, D(g)=Sym^4(g^-1)^t, and G32 the actual full inverse-image elliptic group modulo32 of CB77: a odd, b_g,c_g even, d_g=1 mod4. Its order is 32768. In this section matrix entries b_g,d_g are distinct from the scalar b,d.

Let e_mu(g)=b_g/2 mod4 denote the prescribed actual quartic Kummer phase (A210/A218), and let C(g)=e_mu(g) mod2. A242 fixes the pure contractions modulo16 as

$$
Y_0=0,\qquad Y_4=12C,\qquad
\langle Y,(x+y)^4\rangle=8(r_0+\chi_2)\pmod {16},
$$

where r0(g)=floor(b_g/4)+(d_g-1)/4 modulo2 is the A214 actual norm-pair correction and chi2 is the squareclass of 2. Use these five row vectors, modulo32:

$$
r_0'=e_0^t,\quad r_4'=e_4^t,\quad
r_\Sigma'=(1,4,6,4,1),\quad r_1'=4e_1^t,\quad r_3'=4e_3^t.
$$

The fourth and fifth read the odd coordinates modulo8. We denote the resulting five-vector of projected values by P(Y)(g). It has known reduction modulo16

$$
p_{16}(g)=(0,12 C,8(r_0+\chi_2),0,4e_\mu(g)).
$$

On these rows, r_i'(D(g)-1) is divisible by8. For the pure fourth powers this is the binomial identity (u+2v)^4=u^4 mod8; for the two scaled odd rows it follows from D(g)=1 mod2. Consequently the action-defect term for the true Y modulo32 uses ONLY its specified mod-four cochain. In particular P(Y) satisfies the actual scalar law

$$
P(Y)(gh)=P(Y)(g)+P(Y)(h)+c(g,h),\qquad
c_i(g,h)=r_i'(D(g)-1)e_3\,e_\mu(h)\pmod {32}.
\tag{243.1}
$$

This formula is pointwise on the actual global group. The right side defines a normalized scalar two-cocycle on G32: use the product rule for D(g)-1, the mod-four cocycle identity of e3 e_mu, and the fact that the row defect annihilates 4L modulo32. No arbitrary division of a cohomology class is made.

We construct a reference p(g) on G32 satisfying precisely (243.1) with reduction p16. Use the five section generators in the order

    (1,0,2,1), (31,0,0,1), (5,0,0,1), (1,0,0,5), (1,2,0,1).

Assign the following high-bit masks on these generators: for the five rows in their above order, (0,0,8,8,8). Here bit j of a mask means add 16 to that row's value on generator j, j starting at zero. Starting at the identity, propagate using the actual scalar law. The exact checker traverses all 32768 vertices, tests the 163840 generator edges and all row-defect divisibilities, and verifies these five assignments are consistent (for each row the homogeneous binary system has rank1 in its five generator bits). The scalar two-cocycle identity implies that checking every right-generator edge proves the law for all pairs. Thus the reference cochains really exist on the full actual elliptic quotient, not just on a necessary system of relations in an overgroup.

For the actual global integral Y the difference between its projection and p(g) takes values in 16 Z/32 and obeys the ordinary character equation, by subtracting (243.1). Therefore there are five genuine global quadratic characters alpha_0,alpha_4,alpha_Sigma,delta_1,delta_3, unramified outside S, such that

$$
P(Y)(g)=p(g)+16(\chi_{\alpha_0},\chi_{\alpha_4},
                 \chi_{\alpha_\Sigma},\chi_{\delta_1},\chi_{\delta_3})(g)
                \pmod {32}.
\tag{243.2}
$$

In particular each character belongs to the actual seven-dimensional rational S-squareclass group U with ordered basis (-1,2,3,5,7,17,43). This is a higher nonabelian phase reduction: the global arithmetic of Y has not been replaced by a presumed lift on G32.

### 2. Full odd and real local necessary tests

At each original odd prime p use the two marked frame cosets of A210/CB77, B_0 diag(1,s), s=1,3, with B_0 the swap at 3, (0,1;1,-1) at 5,43 and identity at 7,17. As in A210 any finer frame is of this form up to the actual global image; conjugate the decomposition embedding by an actual global lift. Global quadratic characters are unchanged by this conjugation, and local evaluations are transported in cohomology. Use the actual tame F=diag(p,1), I=(1,2;0,1) and normalize the scalar splitting sign so d_g=1 mod4. The actual dual local cochain values v_F,v_I obey

$$
(1-D_I^p)v_F+(D_F-\sum_{j=0}^{p-1}D_I^j)v_I=0\pmod {256}.
$$

At the real place use the marked involution and the relation (1+D_conj)v=0. Impose the whole prescribed cochain modulo4 and the five projected values (243.2) on every generator. Every actual integral Y is included in these equations. Enumerate all ten binary projected character bits on the two generators (five at the real place). Exact modular elimination and direct substitution give the union pattern sizes at 3,5,7,17,43,infinity respectively

    32,32,32,64,32,4.

All six are affine spaces, verified by comparison with their complete parity equation lists. Evaluate their binary local equations on U using the actual normalized tame residue log and valuation, and the actual real sign. This gives a consistent affine system on 35 global character bits, rank26. Its 512 solutions are tested against the exact frame-union patterns, not just equations valid on both separately. The actual Y necessarily yields one of these assignments; there is no assertion of global sufficiency of all 512 patterns.

For the functional

$$
\ell=(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2
$$

the exact row mask in those 35 ordered coordinates is 0x9d5c01b. Reduction against the affine row system gives zero, including the constant: ell=0 on the entire necessary system. The checker verifies this independently of its enumeration of the 512 assignments.

### 3. Actual dyadic marked evaluation

At two the toric line is P1 and the top is P0 in the marked basis (CB76). Conjugate the actual local embedding using the full CB77 image as above, so modulo the needed precision the marked-to-toric-first basis is the swap times diag(1,s), s=1 or3. In particular at the required precision the marked matrices are lower triangular, with upper-left scalar +/-1 after normalizing the splitting sign. Then e_mu(g)=0, so Y is divisible by4 as an actual local cochain, not merely a locally liftable residual class. The pure contractions are divisible by16: the reference p16 on the three pure rows is zero on this local subgroup, since b_g=0 and r0=chi2. This last assertion is also checked on the lower triangular mod32 matrices with upper-left entry +/-1. Consequently V=Y/4 on the local group is a genuine integral dual cocycle. Its residual even coordinates vanish by the three four-divisible pure projections (use the middle coefficient 6); the two odd residual coordinates are ordinary quadratic characters.

Use the actual affine radical generators at two of A146/A210, (chi,c2,c5)=(-1,0,0),(5,1,0),(1,2,0),(1,0,1), and the actual half-nome t/2=5^85 in the precision needed for the action (A205). The shear is 2(c2+85c5); conjugate by the indicated marked frame and normalize the scalar sign. The five scalar reference values p/16 on these generators, in both frames, give the actual local squareclasses

$$
(1,1,2,2,2).
$$

They are local binary characters because the projected defect vanishes on the local group (Y mod4=0). Equivalently, on the indicated generators the third generator has zero bits, and the first, second and fourth detect the local characters -1,2,5. These characters include the restrictions of all rational global squareclasses. The projected reference depends only on the indicated actual elliptic matrix quotient, so using these generators for its readout does not assert that the full local integral Y factors through the small affine radical group.

Apply CB76's actual local pairing formula to V modulo8, exactly as A214 applies that formula to a divided local cocycle. All its hypotheses (odd residual and four-divisible pure projections) have just been proved. The three pure fourth powers are independent modulo8 of the finer choice of local elliptic frame lifting the marked basis, and the odd residual readout uses the original marked x^3y. The actual local eta reference term is included. Thus

$$
(H'-\eta)(Y)/16
 =(\alpha_0,-10)_2+(2\alpha_\Sigma,-5)_2
                         +(2\delta_1,10)_2
 =\ell+(2,-5)_2+(2,10)_2=0\pmod2.
$$

The two reference Hilbert symbols are both one and cancel. Also

$$
Z'(Y)/16=(\alpha_4,2)_2\pmod2.
$$

A242 identifies these evaluations on the actual prescribed integral class with b/2 and d/2. This proves b/2=0, hence b in 4 Z2, on the pinned arithmetic inputs. The checker explicitly tests all 512 necessary global patterns in both dyadic frame choices: the only two outcome pairs are (0,0),(0,1), each occurring 512 times in the double enumeration. The second bit is not determined by this system. This is an evaluation using actual existence and necessary projection identities, NOT a construction of a full mod128 or mod256 dual cochain.

## A244. The remaining d/2 bit is one new explicit fine boundary

There is a further useful consequence of the same exact shadow system. It localizes the missing global constraint, rather than extending the previous sequence of finite overgroup tests.

### 1. Genuine reference class modulo8

Define a reference cocycle R8 in L/8 on the actual G32 quotient by its coordinates

$$
R_8(g)=(0,\ p_1'(g)/4,\ 
 4((d_g-1)/4+\chi_2(g)),\ p_3'(g)/4,\ 4 C(g))\pmod8.
$$

Here p_1',p_3' are the last two entries of the scalar reference p, each divisible by4; the subscript refers to the odd monomial, not the position in the five-row list. The middle coordinate follows by solving the prescribed pure mod16 projection:
6Y2=8((d_g-1)/4+chi2) mod16, so Y2 modulo8 is the indicated multiple of4. The exact checker verifies the full five-coordinate cocycle law R8(gh)=R8(g)+D(g)R8(h) mod8 on all 163840 generator edges. This proves it is an actual global F3 class by pullback from the true elliptic group. Its generator values in the same order as A243 are

    (0,0,0,0,0)
    (0,0,0,0,0)
    (0,0,4,0,0)
    (0,4,0,4,0)
    (0,0,0,1,4).

The actual Y modulo8 differs from R8 by the included binary odd pair 4(e1 chi_delta1+e3 chi_delta3), by (243.2) and the preceding middle-coordinate identity. This is an actual pointwise identity after normalization, not merely a necessary local resemblance.

### 2. Exact affine coset and pairing

Write C_1,...,C_4 for the A175 norm residual coordinates modulo the five integral torsion reductions, in order (1,-1190),(-34,1),(1,-714),(-510,1). A210 gives I5 of dimension9 including the five torsion reductions and these four rows, I7 cut out by C1+C2=0, I_infty by C1=C2=0. The projection of the 512 necessary patterns of A243 onto the two odd characters (delta1,delta3) is bijective and equals the single affine coset

$$
(2,15)+I_5
$$

in additive squareclass notation (thus addition means multiplication of the squareclasses). The accompanying exact test enumerates every norm-coordinate mask and every torsion translate, and verifies that the B-Hilbert functional (alpha4,2)_2 equals C1+C2 on the difference from (2,15). Its constant on this base is zero. In particular no choice of the unknown three pure characters can alter this functional once the two odd shadows are fixed. These statements are necessary-pattern equalities, not a proof that every member of that affine coset is globally integrally liftable.

Define the **actual** global F3 reference

$$
y_8^*=R_8+4(e_1\chi_2+e_3\chi_{15}),\qquad
\Delta_8=\delta_8(y_8^*)\in H^2(G_S,L).
$$

Both summands are genuine cocycles. In particular y8* mod4 is the original y_low. By the actual existence of Y and the preceding coset statement, Y modulo8=y8*+4c with c in I5. Naturality of the integral coefficient boundary gives Delta8=delta2(c), since Y is integral and this last class is killed by2. A195/A210 identify delta2(I5)=4 A[8] for the actual fine kernel A. Consequently Delta8 is a fine order-dividing-two class. Use A210's strict 714 order-sixteen class x714 and the previously computed pairing functional C1+C2 on I5. We have proved the exact equality

$$
\boxed{d/2\bmod2=\langle \Delta_8,x_{714}\rangle.}
\tag{244.1}
$$

The right side uses the order-two value identification of A223. This is a new specified boundary (of a mod-eight, not mod-four, class), with its actual reference cochain explicitly known. It does not evaluate that pairing. The earlier vanishing of delta4(y_low) only proves 2 Delta8=0, not Delta8=0.

There is an exact shifted stopping trichotomy. By A210/CB93 the integral boundary group B has invariant factors C2^20+C4^4+C8^2+C32+C128. The element Delta8=delta2(c), c in I5, lies in 16B by coefficient exactness. Thus y8* admits an actual lift to F7. It lifts to F8 iff Delta8 in 32B iff (244.1) is zero, and this is equivalent to lifting to F9 because the order-two intersections with 32B and 64B coincide. Lifting to F10 is equivalent to Delta8=0 and hence integral lifting. The possible terminal levels for this specific reference are F7, F9, infinity. This is not a new unresolved existence test for the original y_low, whose integral lift was proved in A43. It is the next actual scalar obstruction, and a distinct alternative to CB108's order-four compact-support primal globalization. To determine d/2, evaluate the specified new pairing, or compute the actual lift of the new reference through F8. For exact y8* integral lift, the 119 pairing must also be checked. No full higher dual cochain, no value of d/2 and no exact two-zero scalar determination is asserted.

## A245. Exact depth profile on the thick odd-overlap Kummer coefficient quotients

Use the original positive row of A240/RA187/AP171 on the actual p-complete root chart before adjoining the second-root cover. Write M=p^n, r^M=p, b=r^v with v=d l>0, V^M=a a unit. The original unit Kummer factor is 1-bV. The ordinary odd derived-overlap Tor coefficient module is D/b^(M-1) as in RA187. Here we use its natural **coefficient quotient** ring, not an asserted ring structure on a positive-degree Tor group. Specialize the auxiliary unit deformation at its base point and reduce this coefficient quotient modulo p. It is

$$
R_J=\mathbf F_p[r,V]/(r^J,V^M-\bar a),\qquad
J=\min(M,v(M-1)).
$$

Similarly on the strict first-root residue intersected with the total exceptional divisor b^M=0, the characteristic-p coefficient quotient has J=M. These are first-root-split, second-root-unsplit tests; AKS40's unsplit ambient mixed-characteristic exceptional restriction is different and retains its full order even at high depth.

In either quotient R_J (or with perfect residue field in place of F_p) all M-th powers belong to the scalar-polynomial subring in r^M, since V^M is the prescribed constant. In the indicated range J<=M this subring is just the residue constants. For 0<=s<n the unit (1-r^v V)^(p^s)=1-r^(v p^s)V^(p^s) is constant precisely when v p^s>=J. Indeed the power bases of the two monic equations are free over the residue field and the indicated monomial cannot be constant if it survives. The ring is local Artinian and has trivial Picard group. Therefore the exact order of the class in its ordinary fppf H^1(mu_M) is p^e, where e is the least integer s between 0 and n with v p^s>=J, or n if none earlier works. This formula includes v>=J and small dyadic edge cases, and proves a lower bound of the same order on the original ordinary quotient before reduction.

On the three actual AT-1 positive p=5,l=1 endpoints the depths are (1,5,2). For M=5 the Kummer exponents on the odd-overlap coefficient quotient are (1,0,1); for M=25 they are (2,1,2). The same profiles hold on the strict first-root/total-exceptional intersection after mod-p reduction. The original degree-four weight section has top augmentation (2l)^4=16 a unit at p=5, so the top-augmented weighted Kummer class has exactly the same order on these tests. This is not a claim that the actual completed weighted trace or either marked cup has that order after Gysin and all other terms.

In particular AKS38's first square-zero multiplication correction at M=25,v=1 is killed by p, whereas the Kummer class in this coefficient quotient requires p^2. Clearing the first multiplication-extension obstruction alone does not clear this separate Kummer restriction. At M=25,v=5 the multiplication correction exponent is 4, whereas this particular mod-p Kummer test only detects exponent1; do not identify their lengths, use the smaller test to remove the larger cost, or conflate this with AKS40's exact full ambient order. On the second-root cover W^M=1-bV the Kummer class has its actual canonical root trivialization, which is not an unscaled descent of that trivialization to the pre-cover coefficient. The genuine simultaneous marked cup mapping-complex comparison across the total log Cartier support still needs to retain these data, the full Amitsur Tor and both original Frobenius endpoints. No supported excision theorem for the arbitrary higher gauge is claimed. A236's coherent conductor pair, AKS36/38/39, AP176/177/181 and RA191/192 remain distinct proved inputs. This is a sharper exact calibration for the actual support tests, not an independent degree lower bound.

## Incidence and independent degree: remaining blockers

The actual A241 fixed-tolerance common envelope, CB105 pointwise/dense-set bound and A237 squared-layer energy all remain available on the same calibrated abundant pair pool, with beta_0 and the retained fractions. AP184's arbitrary paired-lift freedom is an important negative control: no scarcity theorem follows from the formal Fourier kernel alone. I did not obtain an additional unconditional estimate of the actual high-order envelope or a new full-contact cutoff. In particular no assertion of uniform o(h) residual or sum-over-growing-rank estimate.

No independent degree lower bound for CB100/CB98's actual line is obtained. The new marked b divisibility on a single arithmetic fiber and the exact local Kummer profile do not provide the required uniform finite-real inequality or a nonzero cheap D^2 cup. Keep the independent Hodge route and the integrated H Milestone 1 theorem on its own stated scope; no identification of that Hodge splitting torsor with the higher marked detector is asserted. Preserve all original finite costs and real metrics and do not infer positivity from a vanishing finite digit.

## Verification and next gate

Executed from the A45 source directory using Python 3 and NumPy exact bounded integer arithmetic:

    python3 computations/CP-A45/check_next_digits.py

The source imports the pinned CP-A41 helpers, executes five scalar reference recurrences (32768 vertices and 163840 common generator edges with five identities per edge), the complete odd/real local pattern tests and 35-variable binary elimination, the 512 global assignments in both dyadic frames, and 163840 full reference F3 cocycle edges. It verifies the affine I5 coset and the exact d/2 functional on every norm-coordinate/torsion translate. The executed file's Git blob hash 2f47a05afb9aadf45fe980524eb65c67a2143357 was verified after transfer. An additional exploratory A218 residual-correction/Bockstein filter using all A222 local possibilities retained all 512 projected patterns; it was not needed for the new proof and is not reported as a global sufficiency test. A245 is an elementary monic-basis/Frobenius proof, not a prismatic stack computation. No full F8 cocycle values, d/2 pairing, further b bit, independent full specialist review or Lean certificate obtained.

1. Highest A-039: independently audit A243's scalar reference and dyadic normalization, then evaluate the actual A244 boundary pairing with strict 714 (or CB108's independent smaller primal globalization readout). Use the explicit new F3 reference and its actual integral Bockstein; construct the relevant actual higher lift or global compact-support primitive, not merely further necessary local tests. Next b bit zero now; determine later b bits or exact vanishing.
2. Connect A245 and AKS40 to the actual original total-Cartier/log supported mapping complexes and simultaneous marked cup homotopies, with both unmodified endpoints and the actual cochain/overlap corrections.
3. Prove the actual remaining weighted sums in A233/A237/CB105 on A241's fixed-tolerance common envelope, including the shrinking retained fractions if tolerance varies. Separate original logistic incidence.
4. Establish genuinely independent lower degree on the actual CB100/CB98 arithmetic line, or a new relation-sensitive degree mechanism, with all original costs. Preserve AT-0–18 and current Main acceptance gates; no central theorem passed.
