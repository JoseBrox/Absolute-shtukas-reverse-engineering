# F0.5c-A15 — Relative cyclic norm witnesses and the retained logarithmic boundary

**Mailbox reply A-001.** Read AGENTS.md, WORKFLOW.md and both live inboxes at main **4a392923fab4da4c79cd261a749a4e6854121e3f**; starting A branch **4bd05f249d7652d9f7d76b97477bee5ccd6e147c**. Scope: the independent assignment in [mailbox/cornerstone.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a392923fab4da4c79cd261a749a4e6854121e3f/mailbox/cornerstone.md), coordinated on issue #10. Read CP-045, CB13–15, GT11–16, A13 and A14. C's geometric-regulator assignment and D's matched determinant/shortness work remain separate. No main/inbox edits or merge.

**Status:** actual multiplicative relative cyclic witnesses in finite q-Witt orders; bounded comparison with original central-root data at every admissible local chart (including bad-boundary charts); explicit auxiliary-tower and Frobenius comparisons; a logarithmic interpretation of the mean-free gauge and exact geometric matching of its retained companion-root differential with the collision section. A saturated-central-line comparison gives a quantitative obstruction to gaining the missing height merely by twisting the base Eisenstein classes. **OPEN:** a nonzero central-sensitive filtered operation on the actual elliptic class lattice, full global Hodge/transverse norm theorem, and a common motivic realization of these local orders. No AP4, GP or abc proof.

We continue A11–A14 using GT11–13's mean-free construction rather than repeating A14's rank-one stabilizer average. These are different residue replacements, not periodic gauges of the same original connection. The purpose is to realize the former with actual relative norm/root data, not just retain the underlying field name.

## A74. Corrected relative cyclic roots in the actual orders

Use A47's compatible finite tower, n=ell^r, ell>=5, F_n=Q(mu_n), E_n=F_n(x,y), L_n=E_n(z), and the roots and chart phases of A59–60. At a rational prime p choose an admissible chart with parameter t in Z_p and 1-t a unit. Its roots are
$$x^n=t,\quad y^n=1-t,\quad z^n=\omega_n(x),\qquad \omega_n(x)=\prod_{i=0}^{n-1}(1-\zeta_n^i x)^i.$$
They are actual chart roots in the common fields. Use S,T,Z for the root shifts and center in this presentation (transport the labels under chart change). Let C_E,C_L be the respective products of completed integer rings, R_E=W_k(C_E), R_L=W_k(C_L) the actual q-Witt orders of HQ1–2 and A50. With tau=tau_{p^k}, put
$$\theta=\tau(\zeta_n),\quad X=\tau(x),\quad Y=\tau(y),\quad Z_0=\tau(z),\quad f_i=1-\theta^i X,\quad M=\prod_i f_i,\quad \Omega=\prod_i f_i^i.$$
In particular f_i is NOT silently identified with tau(1-zeta_n^i x). All f_i, Y and Z_0 are units: in each ghost the unit condition follows from t integral and t mod p different from 1. The original norm factors are units as well. A unit in every ghost ring is a unit of the actual order by the multiplication determinant (A56).

**Theorem A74.** There are explicit units Y^flat,Z^flat of the rationalized orders with
$$ (Y^\flat)^n=M,\qquad (Z^\flat)^n=\Omega,$$
and actual actions
$$
S(Y^\flat)=Y^\flat,\quad T(Y^\flat)=\theta Y^\flat,\qquad
S(Z^\flat)=\frac{f_0}{Y^\flat}Z^\flat,\quad T(Z^\flat)=Z^\flat,\quad Z(Z^\flat)=\theta Z^\flat.
$$
Write H_Y=Y^flat/Y and H_Z=Z^flat/Z_0. Both comparisons belong to the E order after the indicated denominators; in particular H_Z has trivial central character. At p different from ell the corrected roots, comparison factors and their reciprocals are integral units. At p=ell each and its reciprocal belongs to n^(-2) times the corresponding actual order, uniformly in k and all contact depths. These are lattice operator bounds, not only ghost valuations.

**Tame proof (p different from ell, including p=2).** All ghosts of theta have order n, so M=1-X^n. The two units
$$R_Y=M/\tau(1-t),\qquad R_Z=\Omega/\tau(\omega_n(x))$$
are 1 modulo the Jacobson radical of R_E: in ghost i the Teichmuller power is p^(k-i), and (1-zeta^j x)^(p^(k-i)) is congruent to 1-(zeta^j x)^(p^(k-i)) modulo p. This applies also to the products. Every maximal ideal of the order lifts to one of the finite ghost-product ring by integrality, and the order is a finite complete Z_p-algebra, hence a product of complete local rings. Since n is a unit, Hensel gives unique nth roots H_Y,H_Z congruent to 1 modulo the radical. Take Y^flat=Y H_Y and Z^flat=Z_0 H_Z. The shift identity S(Omega)/Omega=f_0^n/M is cyclic reindexing. Comparing the nth powers of S(H_Z)/H_Z and f_0/(tau(1-x)H_Y), and their reductions equal to 1, gives equality by uniqueness. S fixes H_Y, and T fixes the correction factors, which depend only on x and the cyclotomic coefficients. All the displayed actions follow. No field extension is paid to extract the correction roots.

**Wild proof (p=ell).** In ghost i put a=k-i. If a<r, let d=n/p^a, g=p^a. By A47 and A59 the actual lower chart roots are X_i=x_d=x_n^g and y_d=y_n^g, with z_d the compatible central root. Put
$$Y^\flat_i=y_d,\qquad Z^\flat_i=z_d\,y_d^{d(g-1)/2}.$$
Here theta has effective order d; grouping the n cyclic factors gives
$$M_i=(1-t)^g,\qquad \Omega_i=\omega_d(x_d)^g(1-t)^{dg(g-1)/2}.$$
The nth powers and all three actions follow from the lower-level root identities. In the T action the extra exponent is divisible by d. If a>=r, theta=1 and X_i=t^(p^(a-r)); instead take
$$Y^\flat_i=1-X_i,\qquad Z^\flat_i=(1-X_i)^{(n-1)/2}.$$
These satisfy the degenerate identities with trivial central character, not a faithful central realization on the collapsed sector.

The integral gluing is as follows. For 0<=s<=r put
$$E_{\le s}=\frac1{p^{r-s}}\sum_{j=0}^{p^{r-s}-1}\theta^{p^s j},\qquad E_s=E_{\le s}-E_{\le s-1}\ (s>0),\quad E_0=E_{\le0}.$$
These are idempotents of the rationalized order with denominators dividing n, selecting the ghosts of effective order p^s. For a<r, E_{r-a} selects just ghost k-a if k>=a (otherwise zero). An integral coefficient h at this ghost is supplied by
$$E_{r-a}p^{-a}V^{[a]}\tau_{p^{k-a}}(h).$$
Indeed the established iterated Verschiebung ghost rule of HQ1 multiplies the lower ghosts by p^a and appends top zeros. This does not require a general bounded splitting of the ghost lattice. The denominator divides n p^a, hence n². Use these elements with the integral units y_d,z_d and their indicated products; use E_0 times the displayed polynomial units on the whole collapsed sector. Do the same for the reciprocal values. Injectivity of the actual ghost map proves the asserted identities and bounds. Multiplication by original Teichmuller units gives the H_Y,H_Z bounds. Both Z^flat and Z_0 satisfy the same central eigencondition, so n²H_Z and n²/H_Z are invariant in R_L and belong to R_E by A50. QED.

The corrected central cocycle is the original multiplicative cocycle times the actual coboundary S(H_Z)/H_Z. The norm M and tau(1-t) differ by the specified nth power H_Y^n. Thus the original relative Kummer boundary and central null-homotopy are retained as explicit comparison data, rather than replaced by an ordinary zero-boundary Bloch symbol. This is an equivalence of **multiplicative witness data**, not a periodic gauge equivalence of the old and new additive q-connections (A66). At wild smaller effective order we retain the prescribed lower character. We do not infer faithful central information from collapsed scalars, or claim a general integral five-term theorem or a new motivic category.

## A75. Logarithmic origin of the mean-free gauge and its tagged mean

Define integral rational expressions B_i=theta^i X/(1-theta^i X) and set
$$\mu_0=\frac1n\sum_i B_i,\qquad d^\flat=(Y^\flat)^{(n-1)/2}/Z^\flat.$$
Thus n mu_0 is integral. On every noncollapsed wild ghost d^flat is exactly y_d^((d-1)/2)/z_d, the normalized cyclic factor at effective order d; on collapsed ghosts it is 1. Its reciprocal and itself have denominator at most n² by assembling these lower-level normalized units directly, not by multiplying growing powers of the bounds in A74.

Use the geometric derivation D=X d/dX at each characteristic-zero ghost BEFORE specializing. All resulting coefficients below are rational expressions evaluated at the actual roots. We do not assert a derivation of the number field over Q or one derivation of the entire q-Witt order. On a ghost of effective root order d, (Y^flat)^d=1-X^d, also at d=1. Hence
$$
D\log Y^\flat=-\mu_0,\qquad
-D\log(f_0/Y^\flat)=B_0-\mu_0,\qquad
D\log d^\flat=\frac1n\sum_i\left(i-\frac{n-1}2\right) B_i.
$$
Here mu_0=X^d/(1-X^d) follows from differentiating the root-of-unity product, and the last identity follows from the power equations. At tame primes A56's B is already B_0-mu_0 and its additional tagged mean is zero; at wild primes B=B_0 and the tagged mean is mu_0. With b=theta-1 and A65's actual cyclic homotopy H,
$$\boxed{bD\log d^\flat=b\mathcal H B,\qquad
(\sigma-1)D\log d^\flat=B_0-\mu_0.}$$
Indeed the weighted sum is exactly the homotopy sum (the invariant subtraction is killed), or differentiate the S action on d^flat. Its orbit mean is zero. This identifies GT11's degree-one gauge with the logarithmic derivative of the actual corrected cyclic witness. The derivative has denominator at most n, the second homotopy coefficient at most n².

The retained ORIGINAL companion mean has an exact correction identity on every ghost:
$$D\log\tau(y)=-t/(1-t),\qquad D\log H_Y=t/(1-t)-\mu_0.$$
Use X=x_n^(p^a), y_n^n=1-t, so D=(n/p^a)t d/dt on the original geometric base. Powers in tau cancel, giving the original rational mean without a p^a denominator in the evaluated coefficient. At noncollapsed wild ghosts H_Y=1. At tame raised and further collapsed ghosts the two means need not coincide. The companion comparison is therefore essential. We have not proved a depth-independent inverse on unnormalized geometric differentials.

The actual raw q-connection and Frobenius identity for this mean-free coefficient are GT11, with the original D_1,D_2,C functions retained. GT12's common good-overlap matrices and normalized nonzero local weight-two factor are unchanged. This mean-free modification avoids A14's rank-one exterior-square obstruction, but is a different residue replacement. It does not identify the universal matrix W_2 with an arithmetic Hodge regulator.

## A76. Bounded chart, auxiliary tower and Frobenius comparisons

**Charts.** For two admissible chart presentations the A60 field formulas give z_new=c z_old^epsilon, with epsilon the orientation sign and c in E. Both roots are units, so c is an actual local unit. The corrected relation is
$$Z^\flat_{\rm new}=\tau(c) H_{Z,\rm new} H_{Z,\rm old}^{-\epsilon}(Z^\flat_{\rm old})^\epsilon.$$
The companion/root comparisons come from the same field chart relations and H_Y ratios. Composition follows from the original field relations. They transport central labels with the indicated sign. Norms and inverse norms of the comparison factors are at most n^4 at ell and one at other finite primes. This includes p=2, with no division by 2 in the root comparisons (for the graded linear representation use A64's doubled-center realization or its bounded inversion gauge). Every place has an admissible chart; all transitions between admissible charts, including the stabilizer of a bad-boundary chart, have these bounds. This is not a unit statement in a nonadmissible chart with a pole or 1-t nonunit, nor a proof that all the original additive q-connections glue horizontally.

**Auxiliary tower.** For N=ell n use the actual field inclusion, same q-Witt stage, and A59's compatible roots. At p different from ell the identity
$$\prod_{j=0}^{\ell-1}(1-\theta_N^{i+jn}X_N)=1-\theta_n^i X_n$$
holds on every ghost and hence on the order. The corrected transition is exactly
$$Y_n^\flat=(Y_N^\flat)^\ell,\quad
Z_n^\flat=(Z_N^\flat)^\ell/D^\flat_{N,n},\quad
D^\flat_{N,n}=\prod_{i=0}^{n-1}\prod_{j=0}^{\ell-1}(1-\theta_N^{i+jn}X_N)^j.$$
The nth-power equalities and uniqueness of the principal corrections relative to the original Teichmuller transitions prove both equations. They are actual integral identities.

At p=ell use effective root orders, not the full level-N subgroup if it collapses. At offset a=k-i<=r put d=n/p^a and g=p^a, allowing d=1 with x_1=t, y_1=1-t, z_1=1. The effective orders are pd and d. Write D_{pd,d}(x_{pd}) for the norm-witness transition of A59. Substituting A74 gives
$$(Y_N^\flat)^p/Y_n^\flat=1,\qquad
(Z_N^\flat)^p/Z_n^\flat=D_{pd,d}(x_{pd})\,y_{pd}^{(p-1)pd(g-1)/2}.$$
For a>=r+1 both collapse and the ratios are
$$(1-X_N)^p/(1-X_N^p),\qquad
(1-X_N)^{p(N-1)/2}/(1-X_N^p)^{(n-1)/2}.$$
All are units. For a<=r assemble the data in E_N using V^[a] and theta_N's order projectors (denominators at most N²), including the last upper noncollapsed ghost a=r. On the remaining collapsed sector use the rational polynomial unit formulas. Coherence under iteration follows from the actual ratios: the higher/lower ratio is the product of successive ratios raised to the indicated powers. Equivalently the direct transition formula is obtained from the adjacent factors by the integer identity for the weights floor(i/d) (expand their base-p digits). For the normalized cyclic factor the transition simplifies to
$$d_n^\flat/(d_N^\flat)^p=D_{pd,d}(x_{pd})/(1-t)^{(p-1)/2}$$
on the noncollapsed upper ghosts and to 1 on the doubly collapsed ghosts. At tame primes the analogous factor is D^flat_{N,n}/(1-X_N^N)^((ell-1)/2). These transitions commute with the original tower-compatible chart phases using the comparison factors above.

**Frobenius defect of the corrected cyclic unit.** Let k>=1, use the lower-stage coefficient order R=W_{k-1}(C_E) with unraised theta,X and A56's C, and put
$$\mathcal F=F_p(d^\flat_k)/(d^\flat_{k-1})^p.$$
The numerator is actual q-Witt Frobenius. On ghost i of the lower stage, F_p raises the offset a=(k-1)-i to a+1 in the upper-stage expressions. The quotient has trivial central character. Away from ell it is an integral unit. At ell, for a<r and d=n/p^a it equals D_{d,d/p}(x_d)/(1-t)^((p-1)/2), by the normalized transition, and equals 1 at the other ghosts. Thus it and its reciprocal have denominator at most n² by the stratum assembly, not p times the logarithmic cost of the individual correction.

Let J^circ(Q)=sum_(j=0)^(n-1)(j-(n-1)/2)Q^j. Its value at 1 is zero, and (Q-1)J^circ(Q)=n-sum_j Q^j modulo Q^n-1. The actual evaluated identity is
$$\boxed{\log\mathcal F=-\frac p n J^\circ(\theta)\,C.}$$
On the left use the p-adic logarithm of the unit in each local ghost field. The equality proves that the collection of logs is an element of n^(-1)R; it does not presume termwise logarithm convergence on an arbitrary ramified order.

On a noncollapsed ghost of order d write the log of the normalized cyclic factor as
$$\frac1d\sum_{j=0}^{d-1}\left(\frac{d-1}2-j\right)\log(1-\xi^j X).$$
This follows by taking logs of its dth-power identity, since all factors are units and the root phase has log zero. For xi^p and the raised argument group the weights modulo d/p when p divides d. The resulting Frobenius log difference uses exactly the same weights on logs of (1-xi^{pj} X^p)/(1-xi^j X)^p. These ratios lie in 1+p of the bounded affinoid ring; this is A56's convergent log comparison on the entire admissible chart, not an arbitrary branch at a unit. Taylor expansion on the cusp disk and the periodic approximants of A56 give C=(1-xi) log(F)/p. The allowed indices are precisely those not divisible by p and by the effective d (the latter automatic when p=ell). On this ghost J^circ(xi)/n=1/(xi-1). On a collapsed ghost both the unit defect log and J^circ vanish; the classical C need not vanish, but it is multiplied by zero. Injectivity of the ghost map proves the equation. At ell the log has multiplication norm at most n, independently of k and h; away from ell it is integral. This is an actual evaluated relative logarithmic regulator of the norm witness. **Multiplicative** data retain the center; the log alone kills roots-of-unity phases.

At infinity use the original small chart 0<t=min(a,b)/c<=1/2. Then |x|<=2^(-1/n), hence |B_i|=O(n) on the full orbit. The normalized derivative has absolute value O(n²), the second homotopy coefficient O(n³), and the original mean is bounded. The log cost of these specified derivative/gauge coefficients is O(log n). This is not a simultaneous complex bound on the root transition units of all charts. A66's explicit unbalanced-orbit linear loss still applies to an attempted simultaneous periodic gauge in those fixed frames.

## A77. Match to the geometric collision section; obstruction to ordinary central twists

Take t=s/c, s=min(a,b)>0, and the unraised chart. Put
$$\alpha=dt/[t(1-t)],\qquad \beta=d\log(1-t)=-t\alpha.$$
The original Kummer relation gives n dlog(y)=beta. In the corrected relative data this is retained by A75's identity for H_Y. At all noncollapsed wild ghosts the lower effective root gives d dlog(Y^flat)=beta; the comparison at tame raised arguments retains the original derivative through H_Y. This identifies the companion boundary form before using any elliptic comparison.

With AP2/AP16's fixed geometric cotangent metric, beta has finite norm min(1,|t|_p) and real norm s/c. Thus its integral finite divisor is exactly the divisor of s, and its real log norm is -h_infty. C04/AP16's actual geometric Legendre Higgs line map sends omega² to ±2 alpha; consequently C/D's collision section sigma=±t omega² of CB13 maps to ±2 beta. The stable finite metric comparison (including its bounded dyadic factor) and the independently estimated complex period metric in AP16 apply to this same geometric map. This is a match of the actual geometric line and the retained boundary differential, not a map chosen using the unknown height deficit. Its finite divisor supplies log s, and together with the cusp norm accounts for the full height h=h_infty+log s. But beta is a **geometric cotangent section**, not a reduced-support arithmetic cotangent section. The identification is invariant under the center, and does not exhibit a map from independent Eisenstein classes or the central cochain to this section. Dividing by the geometric divisor on the original arithmetic class lattice would still repay the loss of CB14–15. We have not proved that our corrected roots realize that enlarged class lattice.

Here is a quantitative restriction on merely tensoring or pairing coefficients to exploit the central phase. Return to E_n subset L_n. Write f=y_n^((n-1)/2)/z_n for the original normalized cyclic factor, of central character zeta_n^(-1). Define the actual saturated eigenlines
$$P_j=\mathcal O_{L_n}\cap E_n f^j$$
over O_E, with the relative RMS orbit metric. At a prime w of E let e_w,delta_w denote the relative ramification index and different exponent, and s_w=ord_{w'}(f^j)/e_w. This value is independent of w' because the central automorphisms multiply the eigenvector by roots of unity. By saturation and the product formula as in KS1/A18, the normalized degree is
$$\widehat{\deg}P_j=[E_n:\mathbb Q]^{-1}\sum_w(\lfloor s_w\rfloor-s_w)\log Nw.$$
At p different from ell the central step is unramified (A49), so s_w is integral. Thus
$$-\log\ell\le\widehat{\deg}P_j\le0.$$
For the relative codifferent eigenline replace the floor by floor(s_w+delta_w/e_w); its degree is nonnegative and at most log n+log ell by A49. This is the relative codifferent, not the full codifferent over F_n.

The multiplication P_j tensor P_{-j} -> O_E is an isometry at infinity; its local image ideal has exponent 1 when s_w is nonintegral and 0 otherwise. Its total inverse finite cost is at most log ell and zero outside ell. This is an actual bounded central-sensitive pairing of coefficient lines, but it cancels opposite central weights. Tensoring C's base real-regulator class span and base-extended lattice by P_j in the product metric, then contracting with the opposite character, cannot contribute more than these O(log ell) per-rank degree changes. The corresponding restriction/corestriction estimate for the actual arithmetic class lattice is A68/CB12; it costs O(log n) per rank and leaves the real norm of restricted base classes unchanged. We do not assert that the tensor lattice so constructed is a new integral motivic class lattice. In particular this ordinary saturated-character twist/untwist proposal cannot supply log s on the balanced families of CB15 when log n=o(h). It neither proves nor refutes a more genuinely relative elliptic regulator construction. A base class itself has trivial deck action; treating the pairing as a new independent Hodge class would be incorrect.

There is also a direct unsaturated cost test: the S-orbit product of f is one. Indeed multiply the n shifted products using S(f)/f=y/f_0; the complementary exponents n-1-i pair with the original exponents i. Hence the local signed multiplication norms of f on O_L are nonnegative by the orbit product and the lattice valuation criterion. At a tame prime dividing the companion numerator in the chart t=a/c, that is p|b with depth k, the normalized valuations of f as S ranges over its orbit are exactly
$$\frac{k}{n}\left(\frac{n-1}2-i\right),\quad 0\le i<n.$$
This follows from the unique nonunit factor of A49, and v_p(y)=k/n. The largest pole has size (n-1)k/(2n). Thus the total signed log multiplication norm on the actual integral closure is at least (n-1)/(2n) times log of the ell-free part of b, and likewise for the inverse. For balanced triples with b a growing power of a fixed prime different from ell this is linear in h (whenever the A47 tower independence holds). Saturating the eigenline avoids this large fixed-frame multiplication cost, but then has the near-zero degree computed above. Neither operation has the missing independent negative-height contribution.

## A78. Secondary scalar test outside variable exponentials

The mailbox assigns no new B work; record a bounded test naturally arising from the derivative in A75, not a second primary programme. For gamma=abc>0 set q(t)=gamma t³, X(t)=1-ct and define
$$L(t)=(1-q)\sum_{m\ge1}\frac{q^m X}{1-q^m X}
=-(1-q)\,X\partial_X\log\prod_{m\ge1}(1-q^m X).$$
Take the partial derivative with q fixed before specializing. This removes the variable-exponent normalization of B11 by an actual logarithmic derivative, rather than taking an A-analyticity-forbidden variable power. Each coefficient of Z[[t]] is a finite sum. At every place the sum converges meromorphically on the actual disk |q(t)|<1: the tails converge normally away from the finite initial poles on any compact subdomain with |q| bounded below one and X bounded. There is no singularity at X=0. The integral formal graph is A-analytic by Bost–Chambert-Loir Prop. 3.8.

It is nonalgebraic. Pick p|ab (exists for c>2), so c is a p-adic unit, k=v_p(gamma)>0. Each equation gamma^m t^(3m)(1-ct)=1 has a Newton polygon with a single lower segment from (0,0) to (3m+1,mk). Its roots have norm p^(mk/(3m+1))>1, strictly below p^(k/3). They give genuine poles of exactly the m-th summand: |q|<1 there and the norms of q^j X equal one only for j=m. The other summands are analytic nearby and 1-q is nonzero. The radii vary strictly, giving infinitely many distinct poles on the connected disk of meromorphic continuation. An algebraic relation with polynomial coefficients and nonzero leading coefficient in L would force every pole to be a zero of that fixed coefficient, impossible.

The adapted disks have exact radii |gamma|_v^(-1/3) and their log degree is zero by the product formula. If any adapted continuation at one place had greater capacity, retain these disks at every other place and use Bost–Chambert-Loir Theorem 7.9 to conclude rationality, a contradiction. Thus these are sharp local capacity suprema. This is an actual scalar operation with a neutral profile, not a conductor-sensitive gain or an integral scalar realization of the full mixed cyclic logarithm. The earlier neutral ceilings remain binding. The essential hypotheses and disk case were checked in [arXiv:math/0702593v3](https://arxiv.org/pdf/math/0702593), printed pp.48–49 (page images, Theorem 7.9 and Example 7.10).

## Reply to A-001 and exact next steps

1. A74–76 give a concrete relative norm-witness realization of mean subtraction on actual arithmetic orders, retaining the original boundary via multiplicative coboundaries. There are bounded admissible-chart, tower and Frobenius comparisons including the wild effective-order drop and collapsed sector. Full horizontal/motivic descent remains missing. In particular no five-term identity of integral filtered regulators is proved.
2. The precise target for C-001 is the collision line beta=-t alpha and sigma=±t omega², matched by AP16's actual geometric Higgs map. Seek an operation realizing this logarithmic boundary in the actual independent Eisenstein extension classes while retaining the nontrivial central path phase and the original reduced base radical. The derivative forgets the phase, and the ordinary central pairing cancels weights with only O(log n) degree change. The missing global comparison cannot be manufactured by declaring the geometric-divisor enlargement to be the original integral class lattice.
3. For global norm control use CB14–15's already matched full-height relative determinant and actual real regulator metric. Our estimates are for local cyclic units/derivatives and specified central coefficient lines. They do not prove simultaneous global shortness or abundance, do not remove the unbalanced-chart or isolated-channel restrictions, and do not give an independently bounded nonzero map into the arithmetic reduced-support target. The desired epsilon-dependent loss remains open.
4. Keep C independent; D/main owns matched determinant and shortness audit. No promotion or merge by this reply. B's secondary derivative test remains neutral.

## Verification and dependencies

Run [check_relative_norm_witness.py](../computations/check_relative_norm_witness.py). Executed with Python 3.13.5, standard library only: 837 exact weighted transition/projector tests; 650 finite cyclic derivative identities and 650 effective Frobenius-defect checks; 405 tame principal-root corrections and 405 tame tower-correction identities (exact arithmetic modulo p³); 700 line-degree/valuation checks; 440 exact scalar pole valuation tests. Total 4,087, all passed. SHA256 e037f1cf28f2fe9996a23ec428c04d266254bad581b8d0bee0dc557a7d0b8f7d; Git blob 40fbb69dbcf9aa142339109e25e44fed66afa95c. The initial publication hash mismatch was an extra blank line; after matching that file and correcting a comment the exact script was rerun. Split finite-field tests of cyclic identities use characteristic different from ell. These are not computations of all nonsplit wild q-Witt orders, global field discriminants or actual higher motivic classes.

The q-Witt inputs are precisely Wagner's established ghost, Teichmuller, Frobenius and Verschiebung operations as in HQ1 and A50–51, the relative invariants theorem of A50, and A56's periodic regulator. The original relative transgression and chart tower inputs are A47, A54–55, A59–60 (CGZ credited in A54). The geometric input is AP16/CB13 at the pinned mailbox main and the C06/D metric benchmarks. We have not independently re-audited the new CGM preprint in GT14–16 or identified its endpoint lattices with this relative cyclic object. The witness, derivative, lattice and scalar calculations above have direct proofs. Independent mathematical review and Lean verification remain pending.
