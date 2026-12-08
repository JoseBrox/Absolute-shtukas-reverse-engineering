# AP54–56 — Unconditional directional arithmetic estimates

**Scope.** CP-C13, C-005. Use the actual class identities AP34b/AP42a, AP35's first projected logarithm, and the actual bottom cyclotomic class AP48/CB24. None of the following arguments uses the disputed higher-coordinate evaluation of AP38. The target lattice throughout is the image of actual integral local cohomology. These are arithmetic estimates, not estimates of a newly postulated geometric period lattice.

## AP54. A logarithmic bottom saturation exponent and a growing-weight dyadic bound

Write H_q for the integral Tate Kummer extension, q=t² in Q_p, T=Sym^k H_q(1), and B=Z_p(k+1) for its bottom. We assume q has positive valuation. Write Lambda for the image of H^1(Q_p,T) in H^1(Q_p,T[1/p]). Use the inherited lattice on the zero-projected-valuation subspace. The inclusion of the rational bottom H^1 is injective by H^0((T/B)[1/p])=0.

**Lemma.** In a compatible integral Kummer basis there exists a single Galois element g acting diagonally on H_q, with cyclotomic character:
- for p odd, a unit with primitive reduction modulo p and principal part 1+p;
- for p=2, 25.

Proof. The actual p-adic Kummer class of q is nonzero in the free quotient of H^1(Q_p,Z_p(1)). It has no torsion component at 2 because q is a square; for odd p the group is free. Express it as p^b c_0 with c_0 a primitive free class. Choose a cocycle representative of this equality, changing the integral lift of the quotient basis if necessary. Let J=ker chi. The image of c_0 on J is a closed additive subgroup p^s Z_p (allow zero). If the restriction is zero modulo p^s, the reduced class inflates from Gamma=Z_p^times, with coefficients Z/p^s(1). For a central a in Gamma, the cocycle relation gives
$$
(\chi(a)-1)c(g)=(\chi(g)-1)c(a).
$$
Hence chi(a)−1 annihilates its cohomology. At odd p a primitive residue unit gives an invertible multiplier; at 2 take a=−1, which gives multiplier −2. The exact coefficient sequence and primitivity of c_0 in the free quotient imply s=0 at odd p and s≤1 at 2. The zero-image case is excluded by applying the same argument for arbitrarily large s. At odd p lift the prescribed cyclotomic unit (the character is surjective), then compose on the left by an element of J to cancel its cocycle. At 2 take a lift with chi=5 and square it: its cocycle is multiplied by 6, hence is even. Compose by an element of J to cancel this even value. The resulting chi is 25. This gives the asserted diagonal action also for p^b c_0.

Consequently define
$$
 A'_{p,k}=
 \begin{cases}
 \max_{1\le j\le k,\ p-1\mid j}(1+v_p(j)),&p>2,\\
 3+\lfloor\log_2 k\rfloor,&p=2,
 \end{cases}
$$
where the maximum over the empty set is zero. On T/B the chosen element has eigenvalues chi(g)^j, j=1,...,k, in an integral monomial basis. By the lifting-the-exponent formula their differences from 1 have valuation at most A'_{p,k}. Thus invariants in (T/B)[1/p]/(T/B) are annihilated by p^{A'}. Since H^0((T/B)[1/p])=0, this bounds the torsion of H^1(T/B), and the actual cohomology sequence yields
$$
 \Lambda(B)\subseteq\Lambda(T)\cap H^1(B[1/p])
 \subseteq p^{-A'_{p,k}}\Lambda(B).
$$
In particular this improves AP50's sum of exponents and CB24's dyadic adjugate exponent to a maximum, without a period-ring comparison. At odd p>k+1 it is zero, and the sum over p of A'_{p,k} log p is O(k): the odd primes occur only up to k+1, each contributes at most log p+log k, and the elementary Chebyshev bound for their number suffices. The dyadic contribution is O(log(k+2)).

**Application at an unselected active dyadic cusp.** Retain CB24's orientation and normalization: alpha=1/[b_k(1−r_k)], beta=1/[b_k(1+2r_k)], psi_0=alpha−beta, Q_k=psi_0 2^{k−2}/k!, and W=xi−rho(xi)eta. In the actual lattice Lambda_{q,0},
$$
 Y=-W/Q_k=\iota s_{k+1,2}+2X,\qquad X\in\Lambda_{q,0}.
$$
Here s is AP48's primitive bottom cyclotomic moment. To recall the integrality, AP42 cancels the reference monodromy class and leaves the constant plus the positive-order moment sum. Each pure map in that sum is divisible by 2 as an integral rank-two Kummer map: its diagonal coefficients are 2l and 4, and the sign-root contribution after the fourth power is even. Its symmetric power is therefore divisible by 2^k. The scalar coefficients of the positive-order terms have valuation at least v_2(psi_0), since v_2(alpha)=v_2(beta)+1. The factor 1/(2k!) in AP42 leaves the displayed 2 after division by Q_k. The integral tails are divisible by 2^r if d=v_2(t)>2^r(r+1), by the root-logarithm/exponential estimate of AP34b. This proves X in 2^r Lambda_{q,0} in that range.

Put A=3+floor(log_2 k) and H_k=2^A(A+1)≤8k(4+log_2 k). If d>H_k, the constant dominates in Lambda_{q,0}, because its order lies between 0 and A and the other term lies in 2^{A+1} Lambda_{q,0}. Thus the order of Y is at most A. If d≤H_k, AP35 and CB24's exact scalar normalization give v_2 of the projected log(Y) equal to d+2. The integral Kummer unit logarithm lies in 4Z_2, so the order of Y is at most d. Always Y is integral and nonzero. We obtain the unconditional bound
$$
 0\le \operatorname{ord}_{\Lambda_{q,0}}Y\le H_k=O(k\log(k+2)).
$$
The exact normalization v_2(Q_k)=v_2(k+2) is CB24's Bernoulli calculation (von Staudt–Clausen). At this unselected active cusp the CRT source of CB16 has generator 2e_k; (rho wedge res_2)/2 sends this generator to W. With the actual saturated intersection lattice in its rank-one image, the sum of forward and inverse positive log costs on the actual J_k is bounded by
$$
 [v_2(k+2)+H_k+2v_2(D_k)+2v_2(G_*)]\log 2 .
$$
Thus the exponential-in-k unconditional CB24 constant can be replaced by O(k log(k+2)), without discharging AP47. Summing this bound across weights ≤K at the existing cutoff K≤(1+h)^{1/5} costs O(K² log(K+2)+K log(2+h)), sublinear in h. This is a genuine unconditional local improvement at the dyadic unselected cusp. It does not cover the selected dyadic cusp or the original-model potentially good higher geometry.

## AP55. A stronger actual finite-level cancellation estimate at odd p

Suppose p>k+2, and use M=p^r, r≥1, t of integral depth d>0. All the cohomology statements below refer to the actual integral coefficient T_q of q=t². For each l≥1 and sign epsilon consider the pushed moment (Psi_l^epsilon)_*P_k(epsilon t^l) of AP34b/AP42a, before any rational weight normalization.

**Claim.** Its image in Lambda is divisible by p^r whenever
$$
 (p-1)d>p^r+kp . \tag{55.1}
$$
For r=1, d≥k+2 suffices. The same divisibility holds for the convergent sum of positive-order moments. The denominators of the fixed rational coefficients in AP42 must still be paid.

### The weighted root product

Over F=Q_p(zeta_M,X), X^M=t, choose the Tate coefficient basis e=(1,X²), b given by zeta_M. The roots of epsilon t^l are epsilon X^l zeta_M^a (M odd), and the actual pure map sends the coefficient vector to 2l e+4a b. Upon restriction the j-th coefficient of the pushed moment modulo M is the Kummer class of
$$
 D_{M,j}(Y)=\prod_{a=0}^{M-1}(1-\zeta_M^a Y)^{a^j},
 \qquad Y=\epsilon X^l ,
$$
multiplied by binom(k,j)(2l)^{k-j}4^j. Use 0^0=1. This follows by splitting the actual finite étale trace and expanding the symmetric power. No passage through a scalar period occurs.

Put S_{M,j}(z)=sum_{a=0}^{M-1}a^j z^a. For z^M=1 and z≠1, applying (z∂_z)^j to (1−z^M)/(1−z) shows that S=0 when j=0 and otherwise
$$
 v_p(S_{M,j}(z))\ge r-jv_p(1-z).
$$
Indeed every nonvanishing term contains a differentiated numerator, contributing M, and a denominator of degree at most j. For z=1, S_{M,j}(1) is divisible by M for 0≤j≤k<p−1. For r=1 use the power sum in F_p, including the j=0 count; inductively group the integers into p lifts of a class mod p^{r−1}, using that p is odd and the sum of the p lift indices is divisible by p.

In the weighted Gauss algebra on |Y|≤p^{-d/M}, form log D formally with zero constant term. Its term of degree n is −S_{M,j}(zeta_M^n)Y^n/n. If v=v_p(n)<r, the valuation of that term after division by M is at least
$$
 d/p^{r-v}-v-jp/[p^{r-v}(p-1)] .
$$
For v≥r the bound is d p^{v-r}−v. Condition (55.1) makes both strictly greater than 1/(p−1). For the first bound use
max_{0≤v<r} p^{r-v}(v+1/(p−1))=p^r/(p−1) (v=0 and v=1 tie when both are allowed). For the second, the minimum is d−r, since d≥1 and p>2. The same condition implies d>r+1/(p−1). The original termwise bound contains nd/M (rather than only p^v d/M); it tends to infinity as n→∞ at fixed M and d, since v_p(n)≤log_p n. Hence exp(log D/M) converges in the weighted Gauss algebra and its Mth power is D by the formal identity at zero. This last step avoids any ambiguity from the kernel of the scalar p-adic logarithm. Evaluating at epsilon X^l proves that every D_{M,j}(epsilon X^l) is an Mth power in F. The restricted coefficient-valued class modulo M vanishes.

### Descent of this vanishing without dividing by the field degree

Let G=Gal(F/Q_p), P=Gal(F/Q_p(mu_M)), cyclic of order p^{r-a} for some 0≤a≤r. The quotient Gamma=(Z/M)^times acts by the cyclotomic character. Write R=Z/M and C=T_q/M. For a<r choose a generator of P whose action on the pure coefficient shifts e by a unit times p^a b and fixes b. The image of g−1 on C is exactly p^a C_{bot}, where C_{bot} is spanned by the monomials with at least one b. This follows by triangular elimination: the first superdiagonal of the shift is p^a times the numbers k,k−1,...,1 times a unit; higher terms are divisible by p^a. The cyclic norm is p^{r-a} times identity modulo M. For its higher terms sum the powers of the shift index, using the same power-sum congruence with degrees <p−1 and the factor p^a for every positive-degree shift. Hence ker(norm)=p^a C, and
$$
 H^1(P,C)=p^a C/p^a C_{bot}
 \ \xrightarrow{\sim}\ H^1(P,R(1))
$$
by top projection. If P is trivial both groups are zero. On C the tame cyclotomic eigencharacters are chi^1,...,chi^{k+1}, none trivial modulo p on a generator of F_p^times. A lift of that generator has g−1 invertible on C, hence on C^P as well; on C^P the action factors through the abelian Gamma. The same holds for the top coefficient. The elementary central-element cohomology argument therefore gives H^i(Gamma,C^P)=0 for i>0 (equivalently average over the prime-to-p subgroup). Inflation-restriction now shows that H^1(G,C) injects under top projection into H^1(G,R(1)), by the preceding isomorphism on P. These arguments do not require F/Q_p(mu_M) to have its maximal possible degree.

The class killed by restriction to F is inflated from H^1(G,C). Its top projection in the actual G_Qp cohomology is (2l)^k times the Kummer class of 1−epsilon t^l, which is an Mth power already over Q_p since d>r+1/(p−1). The injection of H^1(G,R(1)) under inflation and the preceding top test kill the original inflated class. Thus the original finite class is zero. The coefficient exact sequence proves the claim of actual integral divisibility. Taking the convergent integral sum retains it.

For AP42's A(W), at either cusp type, write L_{p,k} for the nonnegative weight-denominator allowance of AP50b (or enlarge it to clear the selected coefficient alpha/(2k!) as well). We have
$$
 \operatorname{ord}_\Lambda A(W)\ge r-L_{p,k}
 \quad\text{if (55.1) holds}.
$$
This strengthens AP50's threshold d>p^r(r+1/(p−1)). At p>k+2 away from the finite scalar exceptions and with the primitive bottom constant of AP48b, d≥k+2 already makes the unselected W primitive in actual cohomology, by AP54 saturation. At selected cusps the constant is absent: the same estimate gives an upper bound on the positive forward cost of the favorable undivided detector e_k↦xi on the CRT generator, namely max(0,d−1−r+L_{p,k}) log p at odd p, with the original carrying-sandwich overhead. For fixed p,k this finite-moment bound remains logarithmic in d, not linear-in-depth division of the full class.

## AP56. Shallow primitivity and a balanced-family obstruction

Continue at p>k+2 away from primes dividing the rational normalizations and the fixed D_k. In particular alpha, beta, psi_0 and the relevant factorials and 2-powers are p-units; at a selected cusp only alpha is needed. We prove:
- at a selected cusp of any depth 1≤d≤k+1, the actual xi is primitive;
- at a nonselected cusp of depth 1≤d≤k, W is primitive; for d≥k+2 it is primitive under the bottom primitivity criterion AP48b.

For d=1 use AP35: the actual projected logarithm has valuation 1 and the integral projected unit logarithm has lattice p Z_p. For 2≤d≤k+1 put j=d−1. Work with M=p, F=Q_p(zeta_p,X), X^p=t. Since d<p and p∤d, the valuation of t over Q_p(zeta_p) is prime to p. The extension is totally ramified of degree p over the cyclotomic field, so the integer valuation v_F equals p(p−1)v_p. Put pi=zeta_p−1. For p∤n, the sum S_{p,j}(zeta_p^n) has exact pi-order p−1−j: expand (1+pi)^{an} and sum a^j times its coefficients. Before degree p−1−j every polynomial in a has degree <p−1 and its sum vanishes mod p. At degree p−1−j the leading coefficient gives −n^{p−1−j}/(p−1−j)! modulo p. Errors divisible by p have pi-order ≥p−1. Thus this leading coefficient is a unit.

For the root polynomial D_{p,j}, the coefficients of degrees 1 through p−1 in its logarithm have pi-order at least p−1−j (the denominators are p-units), with equality at degree 1. Exponentiating modulo degree p gives the same bound on these positive-degree coefficients of D, with first coefficient −S_{p,j}(zeta_p). All later coefficients of the polynomial D are integral. Consequently D(±X)−1 has exact integer valuation
$$
 (p-1)d+p(p-1-j)=p^2-d.
$$
The leading terms at ±X have opposite sign. Every other term is of strictly larger valuation, since d≥2. For Y=±X^l with l≥2 all terms have strictly larger valuation too, by the same coefficient bounds.

Consider now the j-th component of the restriction of the actual class W modulo p. The l=1 moving-pair terms have coefficients with difference a p-unit: at the selected cusp they are opposite nonzero coefficients; at an unselected cusp the sum contribution cancels in their difference, leaving ±alpha times the nonzero common symmetric-power factor. All l≥2 contributions have strictly greater valuation in their root polynomials. The sums modulo p are finite because for sufficiently large l their factors are pth powers, by AP34b. Multiplication with exponents representing the finite scalars therefore gives a single unit U in F with exact v_F(U−1)=p²−d. In the selected case there is no constant; in the unselected case this argument uses j<k, where the bottom constant does not contribute. A unit of this valuation cannot be a pth power: its hypothetical pth root can be taken to have residue 1. For z of positive integer valuation below p the valuation of (1+z)^p−1 is p v_F(z), divisible by p; for valuation ≥p it is ≥p². Here p²−d<p² and p∤d. This proves nonzero restriction modulo p. The actual integral cohomology H^1(T_q) is torsion-free at these primes, since H^0(T_q/p)=0 by the tame character test, so nonzero reduction proves primitivity in the rational integral image. This proves the shallow claims. The deep unselected claim is AP55 plus AP54. At the single remaining unselected depth d=k+1 the bottom constant might cancel; we do not claim primitivity there. If both retained weights k and k+4 are available, p>k+6, and the lower weight has primitive bottom, then use weight k+4 at that one exceptional depth, where its component j=k is not bottom. This is a two-weight **local selection** result, not a simultaneous global map. If the bottom fails the mod-p primitivity criterion, use AP49's actual finite precision and AP55 with r greater than its integral divisibility plus the normalization allowances; no uniform fixed-weight nonvanishing or valuation bound follows from these local arguments.

**Unconditional obstruction to a literal full-class global forward estimate.** At selected depth d=k+1 the primitive xi just proved makes the reduced source p^{1-d}xi have order 1−d in the actual lattice. Even the favorable detector without the additional division by p therefore costs at least k log p. This cost cannot be avoided by a different basis of the same saturated image line. To test the aggregate, take N a square-free product of arbitrarily many odd primes outside all the fixed exceptional sets, a=N^{k+1}, b=a+1, c=2a+1. These triples are primitive and balanced; a is the selected channel, and all three channels are active once N is large (an integer with no active prime factor is at most 16). For every p|N the selected depth is k+1. The known lower inclusion in the actual CB16 J_k supplies the reduced generator with p-unit D_k. Summing the forward costs gives at least
$$
 k\log N=\frac{k}{k+1}h-O_k(1).
$$
This is an unconditional linear obstruction for a specified ordinary full-cohomological detector at a fixed retained weight, even without the extra /p convention. It explains why proving all higher filtered coordinates and then literally dividing the ordinary full class does not automatically give a common sublinear comparison. It is not a counterexample to AP4, and we have not proved these triples lie in the large-deficit regime. A different relative arithmetic target with an independently justified metric is still required. Preserve the AP36/A90 source ideal and both other cusp residues in any such construction.

**Inputs.** AP34b/AP35/AP42a/AP48–50, and main CB24–26 (CP-049); all new saturation, root-product, descent and shallow estimates above are independent elementary arguments in actual Galois cohomology. The primitive dyadic bottom computation is independently present in AP48 and CB24. No AP38 higher bad-point filtered formula is used. The obstruction is narrower than a statement excluding all relative detectors.

**Coordination note:** Main CP-050/CB27–30 and A21/A106–108 independently overlap AP55–56. Read before publication; no priority claim. CB28 also gives the critical-depth cancellation test and exact first surviving grade. The proof here provides an independent descent via the cyclic norm, and an aggregate fixed-weight square-free numerator test. The unconditional logarithmic saturation bound AP54 is a separate refinement of CB24.
