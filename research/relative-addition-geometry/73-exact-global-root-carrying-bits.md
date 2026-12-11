# RA185 — The two residual global root-carrying bits vanish on AT-1

F0.5c-E / CP-E24, Main CP-078 050aa5d9dfa7a2e21d02e59fc25c146299f22b7a. Use the actual fixed curve E_(96/215), coefficient ell=2, weight four, and the original three local periods of FL19/AKS23. Inputs: CB72's global mod-two reduction restriction, AKS32's primitive full-joint/root-zero obstruction formulas, AKS35's exact smaller-layer local groups, RA176/180. This determines the remaining two global bits in those comparisons. It does NOT compute A223's distinct higher marked boundary pairing.

## 1. Statement

Let U be the rank-13 common-bottom pure-channel coefficient, J_(<=t) the actual AP161 primitive mixed-degree subobject for t=2,3,4 (rank 16,23,35 respectively), and R the original root channel. Keep the actual global root dual complex and all common localization maps of FL19; denote its coupled cochain complexes with U and J_(<=t) by C_U and C_t. The degree-one cokernel of the actual relative comparison C_t -> C_U is exactly

    t=2:  C_4 + C_2^3,
    t=3:  C_4^2 + C_2^10,
    t=4:  C_8 + C_4^3 + C_2^10,

where C_n denotes the cyclic group of order n, and + denotes direct sum. The respective lengths are 5,14,19. The first is AKS35's result; the new assertion is that its two unknown binary global contributions for t=3,4 are both zero. The same coefficient and actual local phases are used throughout; in particular this is not A224's carried-bottom calculation.

## 2. Identify the actual residual dual obstructions

For a fixed local inclusion R -> U -> J=J_(<=t), use the free quotient lattices W=J/R, A=U/R, Q=J/U and the notation M_div=M tensor Q_2/Z_2. By integral local Tate duality (as in AKS32) the full degree-one restriction cokernel C_p has dual inv(Q_div)/im inv(J_div). The image C_p^0 of root-zero local H^1 classes has dual inv(Q_div)/im inv(W_div). Consequently

    (C_p/C_p^0)^dual = im inv(W_div) / im inv(J_div).       (185.1)

These are the actual invariant groups with their original maps. The cochain-level connecting map sends q in inv(Q_div) to a class in H^1(U_div); its pairing against H^1(U^D) is precisely the obstruction functional, by the naturality of finite local Tate duality followed by the direct/inverse coefficient limits. If q comes from a W_div invariant, take a lift j to J_div of that invariant. The cocycle (g-1)j is then valued in R_div, and its image in U_div is the indicated connecting class. Hence the residual functional in (185.1) can be tested using this actual root cocycle and the localized original root dual.

AKS32/35 compute the lengths of (185.1). For t=2 all are zero. For t=3,4 there is a one-dimensional binary quotient at each of p=2 and p=5, and zero at all other places. We now produce an explicit generator of each and compute its root cocycle.

Use B for the common bottom and X=X_*, Y=X_0, Z=X_1 for the three top lifts; all degree-four monomials have the common final Tate twist (1). At p=2 the four actual affine Kummer generators in the two free Kummer coordinates are as in RA176/A146/AKS32:

    (chi,c_2,c_5)=(-1,0,0), (5,1,0), (1,2,0), (1,0,1).
    half-depths=(1,6,2), principal exponents=(6741,5706,11489)
      at the known precision.

Thus at precision 32 the shears on X,Y,Z are respectively (0,0,0), (2,12,4), (4,24,8), (10,20,2). At p=5 use the actual uncarried-bottom frame of AKS32 (arithmetic Frobenius fixes X and Y, and the nontrivial relative unit phase is retained):

    F: chi=5, shears=(0,0,2);
    tau: chi=1, shears=(2,10,4).

The same monomial representatives work in both layers t=3 and t=4. In J_div take

    p=2:  j = B X^2 Z /4;
    p=5:  j = B X^2 Z /4 + B^2 X Z /2.

We claim that their images w in W_div are invariant and their images q in Q_div are **not** images of inv(J_div). Indeed expand the three shears and the cyclotomic factor chi^(d+1) on a monomial of bottom degree d. At two all the nonroot coordinates of (g-1)j vanish modulo integers. Its only nonintegral root coordinate occurs for the last generator, where it is B^2 X^2/2. Subtract the root coboundary of 3 B X^3/4. The resulting cocycle has the single value B^2 X^2/2 on the generator (5,1,0), and zero on the other three. At five all the nonroot coordinates again vanish modulo integers, and the single nonintegral root value is B^2 X^2/2 on F (zero on tau). These identities can be checked directly by expanding the two short displayed polynomials. They are also substituted on all original degree-four monomials in the checker below.

For nonliftability, at two the simultaneous diagonal element chi=25 kills all invariant torsion in J_div by 32: the weights 1,...,5 have v_2(25^j-1)<=5. At five the sum of the five diagonal Frobenius orders is 13, so 8192 kills all invariants in J_div by the positive Tate filtration, whether or not F is diagonal integrally. Thus one may test invariant lifts of q at moduli 32 and 8192 respectively, without missing an invariant of larger order. Any lift differs from the displayed j by pure-channel U_div; in those moduli the lift equations are exactly

    (g-1)u = -(g-1)j mod M,    u in U/M, all indicated generators.

The exact checker constructs the 140 or 70 equations on the 13 pure monomials (including rows with zero entries for clarity). Modular elimination with least-valuation pivots yields 13 pivots, and a zero coefficient row with nonzero right side M/2, in each case. Thus no invariant lift exists, even in the full J; a fortiori none exists in J_(<=3). By the AKS32/35 order-two result these q generate the two nontrivial quotients (185.1). This computation is a fixed actual local invariant test, not a reconstruction of any global splitting field.

We have exhibited for each of the residual obstruction functionals a root-valued representative at order two, namely

    p=2:  B^2 X^2 times a binary character (chi_2 in the indicated affine frame);
    p=5:  B^2 X^2 times the unramified binary character,

embedded in R_div by division by 2. The exact character at two is immaterial for the following argument; the actual monomial, not a choice of its pairing value, is what matters.

## 3. Vanishing on every genuine global root class

Let L=(Sym^4 T_2 E)^* be the original global root dual. CB72 proves

    image[H^1(G_S,L) -> H^1(G_S,L/2)]
       contained in U_S e_1 + U_S e_3,

where U_S is the seven-dimensional S-unit squareclass space and e_1,e_3 are dual to the ordinary odd monomials in the original global mod-two elliptic basis. The containment includes the actual integral torsion classes. We do not assume any lift of a larger residual space or only the free part of this theorem.

Since all elliptic 2-torsion is rational, the mod-two coefficient action is trivial. In any actual local frame the monomial B^2 X^2 reduces, in the original global elliptic basis, to a combination of **even** monomials only: in characteristic two each square is the sum of the squares of its linear terms. This is independent of the change of local frame in GL_2(F_2) and of the Tate twist at order two. Consequently the reduction of every genuine global root dual cocycle vanishes on this monomial, as a scalar cocycle. Its local cup against either of the actual root obstruction cocycles in §2 is zero already at the cochain level modulo two. In particular no unresolved mod-four/mod-eight digit, Hilbert sign or global frame-selection assumption is needed to deduce the vanishing.

Under (185.1) and the pairing description of §2 this proves that the image of the genuine global root localization contributes zero to both residual binary quotients at 2 and 5, for both layers. The cokernel of the relative H^1 comparison injects into the local sum of C_p by the actual homotopy-pullback cofiber triangle. Its image therefore lies in the sum of the C_p^0. Conversely it contains this sum: take actual root-zero local H^1 representatives, use zero global component and the matching root nullhomotopies, and lift via the actual homotopy pullback, precisely as in AKS32/35. These are statements about actual complexes, not independent choices of local values. This proves equality with the root-zero sum, and gives the groups in §1 using the previously computed local groups. In particular the previously ambiguous s in the AKS32/35 lengths is zero for both larger layers. All finite cohomology contributions and all free quotient directions of AKS30/34, RA181 remain.

## 4. Verification and limitations

Run from the branch root:

    node research/relative-addition-geometry/check_e24_root_obstructions.js

The executed exact BigInt script verifies the two monomial cocycles and their reduction after the root coboundary on all 210 generator rows, and computes the two inconsistent invariant-lift systems. It additionally checks 1080 binomial-denominator/telescoping identities for RA184 and 20 residue-exponent cases of the section obstruction in RA183. The global annihilation argument above uses the actual CB72 odd-coordinate theorem, not the numerical local checks as a substitute for that theorem. The previously established local orders of the residual quotients and root-zero sums are AKS32/35's results, credited rather than recomputed here.

This is a new exact global constraint on the **relative carrying** comparison. It is not a new actual canonical b or d digit for the original two-zero marked scalar. In particular the mod-two argument here cannot evaluate A223's boundary pairing with the specified strict 714 class, which involves a higher global lift and its compact-support homotopy. Current pinned CB97/101/AP163 gives first b digit zero and the prescribed F6 existence for y_low=e3 kappa_4(mu); the F7/F8 lift decision (d parity) and F9 integral lifting/next b digit test remain open. A40's additional necessary overgroup failures do not decide actual Galois liftability. The complete finite reduction CB102 uses the actual maximal unramified-outside-S Kummer extension including class-group torsion over a splitting field of degree already 2^22 (M=128) or 2^30 (M=512). We did not execute those field/class-group computations and do not claim a higher global cocycle. The earlier failed strict primal T/128 route of A223 is not retried as if the obstruction were absent.

The coefficient-defined real Deligne norm of CB100 and the exact matching graded auxiliary regulator accounting AKS34 are retained. The new sharper finite carrying lengths do not produce a nonzero common supported finite-real comparison to the independently metrized compact-support line. In particular the BP1 fake-relation negative control and the positive marked-line charge RA175 remain; the auxiliary graded determinant (with its explicit matching and off-coefficient factors) is not the distinguished degree-two evaluation line. We have no independent lower bound of the required form, and no new actual real regulator inequality. RAG-P1 remains unmet.
