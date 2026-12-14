# AP210–211 — Divided monic norm cutoff for the actual weighted trace; the CP090 forward window closes

C45 / C-045, F0.5c-C, G-Amp. Main CP090 b4ea4c4cb77184a9e297e1f5d9386cf37a4555b9, start C44 894424f1931e91d17e74221fd66fab78015f1276. Use AP164–166, AP171, AP197–199, AP204, AP209 at their pinned ordinary finite-gauge scopes, with E32/RA216 (8c119e439dd3316fc788bbf5f0b279b4babcc877) for the actual row/relative transfer interface. This is a new cutoff for the FINAL BASE-INTEGRATED individual positive factor, with its actual weight and coefficient inclusion. It is not a cutoff for the literal Kummer class before the final trace, nor for the original independent higher marked supported maps.

## AP210. Divisibility, weight reduction, then another actual monic transfer

Use one actual endpoint of AP171 (p=5, k_weight=4, c_s=13), with its own unit u and half-nome t_nome=5^d u, d=1,5,2. Keep the actual fixed geometric level M=5^n, r^M=5, output L=5^N, g=M/L, and actual row V^M=a=eps u^ell, 0<ell<2M. Use B for the p-flat root base with the actual splitting roots T_M (all three if needed), T_M^M=u^2 on this channel. All constructions are over the actual marked disk or its flat base changes. The coefficient is not replaced by a collection of generic characters.

For j=1,...,N let
    Y_j=V^(M/5^j), A_j=B[Y_j]/(Y_j^(5^j)-a),
with A_0=B, Y_0=a. The genuine monic maps A_(j-1)->A_j have Y_j^5=Y_(j-1) and rank 5. The section s_j at precision 5^j has top 2ell mod 5^j, bottom point Y_j^4/T_j^(2ell), T_j=T_M^(M/5^j). Thus its reduction is literally the pullback of s_(j-1), including the wrap and actual root action. The fourth symmetric powers and their five Tate sectors are compatible because 4! is a unit. This is AP197/AP171's actual coefficient transition at FIXED geometric M, not a division of a weight by 5.

Use any actual positive factor of AP198, X=lambda V^e, lambda=r^w times its specified base unit, e in {1,-1,13,-13}, w>0. The regular monic factor trace to A_N is exactly s_N^4 K_(5^N)(U_N) where U_N=1-lambda^g Y_N^e; its final trace to B is denoted F_N. Define x=w/5^N (normalized p-depth of the norm argument).

**Claim AP210.** If x>5/4, then F_N=0 in the actual ordinary integrated coefficient at modulus 5^N, on the pinned AP164–198 diagrams. This improves the sufficient final-output cutoff w>5^N(N+1/4) of AP198 to w>(5/4)5^N. It does NOT assert the vanishing of the intermediate class K_(5^N)(U_N) or of the raw cup. All maps below are actual monic maps, not a scalar re-normalization of trace.

### Coefficient-compatible division

For any p-flat complete algebra here, write K_m for the genuine finite weight-one Kummer map at m=5^j. Suppose U=R^5 in A_j, with R an actual unit. The Kummer identity is
    K_(5^j)(U)=i_* K_(5^(j-1))(R),       j>1,
where i is the true inclusion of the lower coefficient (multiplication by 5 on the compatible reductions of the integral coefficient); this is not equality to the primitive lower coefficient. Equivalently K_(5^j)(U)=5 K_(5^j)(R), and multiplication by 5 factors through reduction then inclusion. The inclusion is a module map, not an algebra homomorphism of coefficient rings. Use the actual compatible derived coefficient reductions of AP166/171. Cup bilinearity gives
    s_j^4 K_(5^j)(U)=i_*((s_j mod 5^(j-1))^4 K_(5^(j-1))(R)).
This also follows sectorwise by the actual fourth symmetric section formula. Trace is coefficient-linear and natural in these maps by AP164's integral trace tensored with the pulled-back dualizable gauge. Since the reduced section descends to A_(j-1), the projection formula and monic norm give
    Tr_(A_j/B)(s_j^4 K_(5^j)(U))
      = i_* Tr_(A_(j-1)/B)(s_(j-1)^4 K_(5^(j-1))(Norm_(A_j/A_(j-1))(R))).
At j=1, U=R^5 gives zero K_5(U) by the actual Kummer exact sequence. No arbitrary division of a finite cohomology class was used: the root R is constructed before reducing the coefficients.

For clarity the norm identity here is needed for an analytic principal-unit root, not merely a linear polynomial. It follows at the stated AP164/165 scope as follows. Use the actual complete Eisenstein DVR B0=Z_5[r]/(r^M-5) and the universal p-complete Laurent polynomial base over B0 with invertible parameters for the base unit and Y_(j-1). The degree-five source with Y_j^5=Y_(j-1) is again a Laurent polynomial completion. These are p-flat regular normal domains: r is regular, every maximal ideal contains r by completeness, and the quotients by r are regular Laurent polynomial rings. Their Picard groups vanish by reduction modulo r (Laurent polynomial UFD) and complete Nakayama. Invert 5 to obtain the ordinary finite etale norm identity for arbitrary units under AP164's genuine normalized trace. The finite weight-one Kummer comparison and normality (a unit's generic root and inverse are integral) then give the equality on this universal base. Continuous norm identity paths can be taken as in AP165: the finite H^0 groups of roots of unity are finite, so lim^1 vanishes, and the compatible infinite p-power root-of-unity group is zero. Indeed evaluate the Laurent parameters at 1 in the finite local field of B0; on roots of unity this is injective by their cyclotomic polynomials in characteristic zero. Negative cohomology is zero. Thus the continuous norm equality has contractible path space. Pull its finite reductions back along the actual parameters and root equations, including nilpotent charts; no normality/generic injectivity is inferred on A_j itself. All principal-unit roots used below converge on these universal bases with the indicated r-depth. This extends the AP165 argument to precisely the analytic units needed here, not to an arbitrary singular support. The same argument supplies power and multiplicative Kummer paths; the finite path changes on the full W nerve are tracked in AP211.

### Explicit root and norm iteration

For t=0,...,N-1, put j=N-t and
    U_j^(t) = exp(5^(-t) log(1-lambda^(g 5^t) Y_j^e)).
At t=0 this is U_N. With normalized p-units, the argument of the exp has depth
    D_t = 5^t x - t
on a root DVR evaluation, and belongs to the corresponding r-power ideal on the full p-flat monic algebra. The leading log term controls that depth (initial x>5/4); the series are convergent integrally. Since x>5/4,
    D_t-1>1/4
for all t>=0: D_0>5/4, and D_(t+1)-D_t=4*5^t*x-1>0. Hence there is an actual principal-unit fifth root
    R_j^(t)=exp(5^(-(t+1)) log(1-lambda^(g 5^t) Y_j^e)).
The division is integral by depth, even on the full coefficient algebra, not just pointwise over a splitting field. Since e is prime to 5, the genuine determinant norm of 1-beta Y_j^e is 1-beta^5 Y_(j-1)^e. Moreover norm commutes with the convergent exp/log by the identity det(exp A)=exp(tr A) for the multiplication matrices after inverting 5, and p-flatness. This proves the literal unit equality
    Norm_(A_j/A_(j-1))(R_j^(t))=U_(j-1)^(t+1).
Use the preceding coefficient reduction and projection formula, iterating with the actual s_j, until j=1. The unit there has its own actual fifth root, so its K_5 class is zero. Compose the true coefficient inclusions to the initial precision. This proves AP210, simultaneously for all five sectors, without multiplying the original output by an auxiliary degree or adding a new factor. The proof uses the actual reduced weights before each norm, not a constant weight on the original high row.

As a simpler one-step version, after extracting a 5^t-th root (t<N, x-t>1/4) the reduced weighted output at 5^(N-t) transfers along the monic degree 5^t map A_N->A_(N-t) in the geometric direction (algebra map reversed). The norm of that root is the displayed U_(N-t)^(t); it is null at the reduced coefficient if 5^t x-N>1/4. The iterative argument needs no such one-step choice. For the entire positive factor packet the count of factors not excluded after final trace is bounded as in AP198 with B_N replaced by floor(5L/(4d)); at most 4 B_N per sign and endpoint. This is an O(L) bound at varying output N, rather than O(NL). Keep every pre-integration factor when its source/homotopies are required. The log monomial, isolated cyclotomic row and signed reference summands have their distinct costs; no assertion of vanishing of the complete theta moment follows.

## AP211. Actual first feasible window, W path quotient, and sharp separation of detectors

Use CP090's precise candidate M=15625,N_1=5,N_2=1,L=3125,g=5,G=3125,k=625,d=1,ell=v=15627, eps either allowed moving sign. The actual forward norm on A_5 is
    U=1-r^(5v)Y_5.
Here x=15627/3125=5+2/3125. AP209's true mixed coefficient L_2 A_ell=5*128 ell^3 has order exactly 5 in the stated S test (ceil(v/M)=2, s=4). The former AP198 cutoff does not exclude the norm. Nevertheless
    R=exp(5^(-4) log U),   R^(625)=U
is an actual unit on A_5; its depth is 3127/3125>1/4. Thus the actual intermediate Kummer class at L has order at most 5. The fifth logarithmic division of U itself is not in the guaranteed exp-convergence range; we do NOT claim exact order or nullity of that class on the whole actual A_5 or on its further root covers.

The genuine coefficient inclusion mu_5 -> mu_3125 now allows the ACTUAL reduced section s_1^4 on A_1 (Y_1=Y_5^625) and projection formula. The degree-625 norm of R is literally
    R_1=exp(5^(-4) log(1-r^(3125v)Y_1)).
It has an actual fifth root exp(5^(-5) log(1-r^(3125v)Y_1)), whose logarithm has depth v/5-5=15602/5. Hence the final weighted forward output at L, not just its top or first-bottom sector, is zero on AP197's ordinary two-step transfer. No arbitrary lift of a residue root was used. The four basic positive factor contacts of this row are 15627,15623,15651,15599, all >5L/4. The same final-output argument excludes each of those and their subsequent nome shifts individually (not the monomial/reference). This is an exact further obstruction to the CP090 candidate.

### Native coordinate compatibility on the ordinary transfer diagram

For each of AP198's actual factor exponents one has w-e v=0 mod M (including the negative and smoothed exponents with their actual nome shifts). Under the native root change r->xi r, xi^M=1, V->xi^(-v)V and Y_j->xi^(-v M/5^j)Y_j, the argument lambda^(g5^t)Y_j^e (j=N-t) is invariant by this congruence. All the indicated integral log/exp roots are therefore invariant as actual unit formulas, including on the nonreduced deck algebra: the series are defined by r-power divisibility, and equality follows by p-flatness from their rational expressions, not by checking split points. Changes of T_M affect the weight by the genuine finite-gauge transition; reduction of that section commutes with the transition, and the scalar norms are independent of T_M. Hence the operation is compatible with the native root/coordinate changes on the specified ordinary monic diagrams, using AP164's normalized coordinate-compatible trace. This is not a new excision theorem for the raw conductor, nor a proof that a vanishing on the ordinary integrated coefficient chart forces every class or every prescribed homotopy on the original supported totalization to vanish.

### The original W path is not a chosen principal-unit path

Keep the original W^M=1-Z, Z=r^v V. On the genuine Weil restriction of its reduced L-root torsor W^g along the actual degree-g monic source, let w_N=Norm(W^g). Then w_N^L=U. This is the AP165 determinant-norm torsor morphism and its actual path; no assumption of a global section of the Weil restriction is made. For an actual unit U=R^(5^t) as above, the identity of finite Kummer classes is realized by the canonical pushout
    mu_(5^N) x^{mu_(5^(N-t))} {z : z^(5^(N-t))=R}
            -> {w : w^(5^N)=U},   [h,z] -> h z .
It is an isomorphism of torsors fppf locally and hence globally on the actual base, including nonreduced points. It does NOT identify w_N with a particular lower root. Its actual quotient coordinate is
    delta=w_N^(5^(N-t))/R,     delta^(5^t)=1 .
For t=4 in the candidate this retains a genuine mu_625 coordinate w_N^5/R, not a free choice to set it to 1. Under a deck change W -> WH on the full Weil-restricted W diagram, delta changes by Norm(H^g)^(5^(N-t)). The root and norm morphisms retain both the original W and H coordinates and these transformations. At the final norm stage the analogous path ratio between the determinant-normed original root and the analytic root is a genuine torsion point, not automatically the identity. More generally the displayed pushout applies at each step of AP210. It is precisely why the coefficient-inclusive integrated vanishing does not identify the original marked nullhomotopies, even though it provides a particular ordinary nullhomotopy after integration. Do not equate this torsor-level comparison with a comparison of arbitrary higher mapping spectra on the conductor. The actual second-root nerves, original ideal actions, separate native Frobenius arrows and their two marked paths are not removed.

### Entire same-forward-output projected-phase mechanism is excluded

AP210 strengthens AP209 beyond the first candidate. For every strict pair G>g>=5,L_2>=5, a potentially nonzero forward factor after final integration requires
    v<=5L_1/4, hence v/M<=5/(4g)<=1/4.
Then ceil(v/M)=1 for v>0. The true mixed coefficient L_2 A_ell of AP204/209 is ZERO even in the conormal projection BEFORE reducing by k=G/g: L_2 divides it by 5, and the coefficient D/(Z,L_1) has exponent at most 5. Conversely nonzero of that specified true projected cup requires v>M(N_2+3 v_5(ell))>=M, already more than enough to trigger AP210. This excludes every strict schedule for the conjunction of nonzero specified true projected phase and nonzero SAME forward-factor final weighted output, not merely the robust chamber or minimally broad jumps. It does not exclude a different full syntomic detector with zero Hodge projection, or a mixed comparison with different factor outputs and separately proved costs. In particular it is invalid to pair the original high-row W(1-Z) defect with an inverse-factor norm as if they were the same unit.

The distinct AP199 low-contact inverse factor remains: its actual reindexing has w=d (and its weight-four section is unchanged under sign), and its known mod-five nonzero output on the pinned IR40/RA204 test is not contradicted by AP210. Its own unit and original row W roots must be distinguished. The AP204 ordinary low Ext/path map can survive there, but the specified true mixed Hodge projection is zero and still not that map. The next viable task is an independently typed detector of this surviving actual low-contact trace (or a different full higher operation not requiring the above projection), with the original two source/endpoint ideals and both independently prescribed marked homotopies. Keep the AP199 raw return cost, AP207 wrapped cost and full positive Tor. No new cheap return, independent all-place norm, nondegeneracy theorem, central gate, or original-logistic scarcity result follows. The new cutoff does not imply a bound on AP196's separate prime-weight incidence.

Verification: check_c45.py (Python 3.13.5) tests 72 exact rational multiplication-determinant norms, including all four exponents, and 1320 exact rational stage-depth tests; it verifies the candidate's true projected order, former cutoff, explicit root depths and all four basic contacts. These are diagnostics, not evaluations of actual syntomic cohomology; the cutoff is proved via the pinned transfer and explicit convergent units. No new external theorem or independent kernel review claimed. Internal negative result for the specified mechanism; not proposed as a standalone publication priority.
