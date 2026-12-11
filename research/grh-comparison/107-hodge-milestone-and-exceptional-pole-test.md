# H review — Milestone 1 and a sharpened arithmetic pole-height criterion

CP-081 Main/D. H03 pin c2545f3e9acafcbe68222668b98c94f1bfeabaa3, PR #19. This is an independent restricted mathematical review of AHE1–2 and an elementary refinement of AHE13's pole arithmetic, not approval of the full evolving PR or a lower-size theorem.

## 1. AHE1–2 review

Read the actual AHE1–2 proof, AHE0 and the previously replayed H01 interval certificates. Cais, *Canonical integral structures on the de Rham cohomology of curves*, arXiv:0806.2688, Propositions 5.7–8, printed pp.18–19, was rechecked in text and page images. For the proper cohomologically flat semistable regular genus-one model with section, the Hodge sequence of the dualizing two-term complex is an exact sequence of free lattices, with the self-dual pairing. The special fibers are reduced, with a connected cycle or a smooth fiber; hence the needed cohomological flatness and absence of multiple fibers hold. This theorem concerns the dualizing complex and does not identify it with the untruncated ordinary de Rham complex.

Independently audit the actual integral lift v=xw. Near the zero section the parameter -x/y has a simple zero and the integral formal expansions x=t^-2-a1 t^-1+O(1), w=(1+a1 t+O(t²))dt have cancelling simple pole in xw. Subtract d(-1/t) on a neighborhood avoiding any other poles. The two local representatives and their overlap function give a genuine hypercohomology class, whose projection in H¹(O) has primitive Serre pairing by its residue. This proof does not require the complement of the zero section to be affine. The invariant differential extends and generates the dualizing line of the minimal regular semistable model. At each node the ordinary differential maps into the dualizing line by the nodal ideal, as can be checked in the regular semistable local chart xy=pi (unit or étale changes do not change the image). This map is injective; the skyscraper quotient is killed by pi. All nodes of a multiplicative fiber map to the unique singular point of the minimal plane cubic, including the nonsplit case after unramified descent. Thus the quotient image of xw is x_p times that of w. Exactness for the quotient of the two truncated complexes gives the single congruence r=-x_p mod p at every bad prime. This directly proves surjectivity to the quotient H¹(O), without assuming degeneration for the truncated ordinary complex. Together with Cais this proves the actual conductor lattice formula.

The real metric uses the positive Hodge norm, with A=(i/2) integral w wedge conjugate(w). For a symplectic period basis, the full quasi-period Legendre relation gives the cup trace 1 for w,v. The coefficient of conjugate(w) in v is -pi/A, so the quotient norm is pi/sqrt(A); the coefficient of w is exactly the E2-star formula of AHE2. Consequently the distance expression A/pi times min|alpha+m| is the full Bost–Künnemann extension norm over Q, not a distance in an arbitrarily rescaled circle. The upper size inequality includes the -log(2pi) normalization in this convention; no lower size bound follows. The modular certificate matches both invariants, not only j. The earlier independent H01 replay of the actual rational interval source/output is recorded at CP080. We find no blocking mathematical defect in AHE1–2 on their stated semistable Q domain.

**Review recommendation:** the mathematical content of Milestone 1 is satisfied on the semistable Q family, including the two independently replayed certificates. Recommend focused selective integration of AHE1–2 after the maintainer's explicit decision. This is a restricted proof review, not an approval of PR #19, which now includes AHE3–18 and has not been independently reviewed in its entirety. Do not merge the whole evolving branch on the strength of these two results. No promotion of AHE-P1 or Milestone 2 is warranted.

## 2. H03's actual arithmetic degree target and pole height

AHE12 realizes the actual high-dyadic splitting torsor as a relative Atiyah splitting at the arithmetic point on the partially blown-up P¹. Its local chart argument and the degree calculation retain the contact removed by blowup; the dyadic raw modulus 4N is from AHE6 and the evaluated rational comparison, not a universal integral moduli statement. Its exact normal-degree identity is the desired conductor-height deficit plus a convention constant. Neither generic regularity nor the identity is a positivity proof. AHE14's density estimate covers almost all triples in the counting sense and is a substantial independent lower-size result there; it does not cover the critical exceptional family. AHE16 and AHE18 are important negative controls: the reduced pointed FW operation can lose the residue at depth-divisible primes, and the logarithmic physical norm of the Chern deviation has no global bounded-curvature sign of the indicated kind. These findings support focusing on the actual exceptional grid rather than a naive arithmetic intersection positivity argument. H03's full finite scan and local checker have not been independently replayed here.

One exact improvement of the pole descent test is available, without assuming its observed numerical descent is uniform. In AHE13–14 put u/H=P/Q in lowest terms, 0<P<Q, with Q dividing H/d_H, d_L|P and d_R|(Q-P). Define s_L=gcd(L,P) and s_R=gcd(R,Q-P). Since the original gaps L,R,H=L+R are pairwise coprime, gcd(H,u)=H/Q, gcd(L,u)=s_L and gcd(R,H-u)=s_R. Thus the actual gcd in the pole triple is

$$
g=(H/Q)s_Ls_R.
$$

After cancellation, the two positive terms in the pole construction, before taking their difference, are exactly L(Q-P)/(s_Ls_R) and RP/(s_Ls_R). Its primitive additive triple has height

$$
H_\rho=\frac{\max\{L(Q-P),RP\}}{s_Ls_R}.
$$

The formula includes both signs of the pole, since the third signed entry is their difference. If Q<=d_L d_R, then s_Ls_R>=Q, and both numerator terms are strictly below HQ. Hence H_rho<H. More generally the exact descent condition is

$$
\frac{s_Ls_R}{Q}>\max\{t(1-P/Q),(1-t)P/Q\}.
$$

This proves an actual strict height descent on the indicated subfamily of interior lifts, not on all near-splits. The missing additional theorem is propagation of the near-splitting condition, or of a sufficiently strong arithmetic defect, from the original point to the pole triple. Its shape changes by a cross ratio: if P/Q>t, the ratio of the first positive pole term to the second is t(1-P/Q)/((1-t)P/Q); the reverse regime is the reciprocal. The actual splitting grids of the two triples involve different radical congruences, so neither the original admissibility nor the Hodge metric identifies the new pole's near-split status. Descent of height alone cannot prove a contradiction, and the lower-size problem remains open even on the descent subfamily. This is a precise optional test for H-003, not a proposed completed proof.

Keep H independent of the higher supported coefficient. Its next target is uniform separation on the actual exceptional grid or an independent arithmetic residue-degree theorem on its actual reduced-contact model. The low-dyadic AHE7 barrier remains; the high-dyadic density theorem cannot remove a possible sparse family of all difficult examples. No new central gate passed.
