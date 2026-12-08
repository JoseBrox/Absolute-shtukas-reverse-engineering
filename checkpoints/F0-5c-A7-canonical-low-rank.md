# F0.5c-A7 — Explicit boundary-character selection and a fixed-family obstruction

**Track:** F0.5c-A / S001, issue #4, PR #6. Continues [A6](F0-5c-A6-dense-mixing.md), initial base 0e01328cf3f0f08742fcdde703128b5bceb15966. **Status:** an actual rank-one, trace-nonzero comparison selected from three geometrically specified boundary characters, with explicit constants uniform in the auxiliary Kummer prime; an explicit bounded trace-one section without a class-group or regulator constant; and a specialization obstruction for every finite library of fixed algebraic Kummer comparisons of arbitrary rank. The independent sharp global norm estimate remains OPEN. This does not prove GP or abc.

A6's matching theorem and TN2 already describe unrestricted linear optimization. We do not optimize the matrix entries again. Instead we fix the three boundary characters of the projective Fermat cover, normalize their saturated lattices by their actual divisors, and test the resulting rank-one operator. We also isolate why an entirely algebraic family construction, without any dependence on arithmetic specialization beyond evaluation, cannot meet the reduced local pole requirements. The latter is a Kummer-source extension of the earlier GP3 obstruction, not a new proof of GP.

## A35. Explicit principal frames and their uniform Archimedean bound

Let a,b,c be positive primitive rational integers with a+b=c>2, h=log c and R=rad(abc). Fix a prime ell>=5, F=Q(mu_ell) with a chosen primitive root zeta, D=ell-1, and
$$A=F[x,y]/(x^\ell-u,y^\ell-v),\quad u=a/c,\quad v=b/c,\quad N=\ell^2.$$
Use the actual integral closure B, trace codifferent M=B^vee, reduced base radical R_F, reduced radical R_A on B, and transverse lines of A16–18:
$$T_F=c R_F^{-1},\qquad T_A=c R_A^{-1}M,\qquad \operatorname{Tr}_{A/F}T_A=T_F.$$
The mean-square orbit metric on A is fixed, and the transverse norm of W is its RMS norm divided by kappa=sqrt(3)c/sqrt(a²+b²+c²), as in A6. All finite norms are the actual lattice norms. Neither generic independence of the Kummer classes nor an integral character decomposition at ell is assumed.

For any integer character label chi=(i,j), use the rational monomial z_chi=x^i y^j (negative powers are allowed on this etale algebra). Let s_v=(i ord_v(u)+j ord_v(v))/ell. The field F is unramified at every rational prime p different from ell, and s_v then depends only on p. Write this value s_p. At ell there is one prime with uniformizer pi=1-zeta, and s_pi=(ell-1)(i v_ell(u)+j v_ell(v))/ell. Define
$$b_\chi=\ell^q\pi^r\prod_{p\ne\ell}p^{-\lfloor s_p\rfloor}\,z_\chi,\qquad
(\ell-1)q+r=-\lfloor s_\pi\rfloor,\quad 0\le r<\ell-1.$$
This is an actual generator of B intersect F z_chi over O_F: the floor intersection formula of K3 gives exactly these base-prime exponents, and ell has valuation ell-1 at pi. No ideal-class representative or fundamental unit is chosen. It is determined by the labeled cover and the chosen primitive root of unity.

The same recipe gives a generator m_chi of M intersect F z_chi by replacing each floor by floor(s_v+delta_v/e_v), where e_v,delta_v are the relative local index and different exponent of a field factor. These are identical across the factors and primes above a given v by Kummer torsor symmetry; the prescription includes arbitrary wild ramification. The choice of actual different is important.

**Lemma A35.** For every embedding sigma of F and every label chi,
$$\log\|b_\chi\|_\sigma\le b_\chi^{\rm tame}+\frac{\log\ell}{\ell-1}+(\ell-2)\log2,\qquad
\|m_\chi\|_\sigma\le 2^{\ell-2},$$
where
$$b_\chi^{\rm tame}=\sum_{p\ne\ell}\{s_p\}\log p.$$
The source line norms use the mean-square orbit metric.

**Proof.** The absolute values of z_chi at all geometric points over any sigma are u^(i/ell)v^(j/ell), since u,v are positive rationals. The rational factors p and ell also have equal absolute values at all infinite embeddings. Only the remaining exponent r of pi produces variation between embeddings. The mean log |sigma(pi)| is log(ell)/(ell-1) by the cyclotomic norm formula, and |sigma(pi)|<=2. Thus for either generator its maximum log norm is at most its mean log norm plus (ell-2)log2. The mean for b_chi is exactly b_chi^tame+{s_pi}log(ell)/(ell-1), by the product formula as in K3. The mean for m_chi is nonpositive by KS1: each local contribution to its arithmetic degree is floor(s_v+delta_v/e_v)-s_v>=0 because e_v s_v is integral and delta_v>=e_v-1. These give the bounds. ∎

In particular the constants are explicit even for ell varying with the triple. The possible large valuations of the rational factors, including at the wild prime, are accounted for by the exponent q; they do not occur in the Archimedean variation estimate.

## A36. Geometrically selected rank-one comparison, with explicit bounds

In the homogeneous Fermat model X^ell+Y^ell=Z^ell, the three distinguished cyclic inertia directions at X=0, Y=0, Z=0 are (1,0),(0,1),(1,1) in the affine group labels. Choose the three specific monomial ratios Z/X, Z/Y, XY/Z², whose labels are
$$\chi_a=(-1,0),\quad\chi_b=(0,-1),\quad\chi_c=(1,1).$$
These are fixed by the labeled projective geometry, not selected by minimizing the character degrees. Their total character is zero and each has a negative valuation contribution at only one of the three boundary types. Form the integral element
$$Z_{\rm bd}=1+b_{\chi_a}+b_{\chi_b}+b_{\chi_c}\in B.$$
The subscript distinguishes this element from the homogeneous coordinate. Its trivial-character component is exactly 1; the other three characters are distinct and nontrivial.

In the base transverse line take the explicit generator
$$w_F=c/\left(R_{\rm tame}\pi^{I}\right),\quad
R_{\rm tame}=\prod_{p|abc,\ p\ne\ell}p,\quad I=1_{\ell|abc}.$$
This is the actual reduced base radical generator, not the scalar extension of the rational radical (A6 normalization correction). Define the arithmetic operation
$$\boxed{\Phi_{\rm bd}:M\longrightarrow T_A,\qquad
w\longmapsto w_F\operatorname{Tr}_{A/F}(Z_{\rm bd}w)\,1_A.}$$

**Theorem A36.** This is an integral, genuinely non-A-linear comparison of rank one with nonzero transverse trace. It uses all three specified boundary characters and transports along the prime-to-ell power isometries of A17 by carrying the selected monomials and their saturated frames. At every embedding sigma, independently of class numbers and regulators, its logarithmic operator norm satisfies
$$\boxed{\log\|\Phi_{\rm bd}\|_\sigma\le
h-\log R+\max_{n=a,b,c}\log\operatorname{rad}(n)+
\frac{2h}{\ell}+\ell\log2+5\log\ell.}$$
The same upper bound holds for the normalized total signed log norm. In particular with ell chosen of size sqrt(h) for large h, the additional error is O(sqrt(h)+log(h)), with absolute implied constants. The bound is subpower on explicit families where the sum of the two smallest coordinate-radical logs is at least h-o(h). It does not assert such a bound for all triples.

**Proof.** Since Z_bd is integral, trace duality gives Tr(Z_bd M) subset O_F. By A18, T_A=T_F tensor J_A with B subset J_A, so the scalar output is integral in T_A. The trace of the map is N w_F Tr(Z_bd w), nonzero by nondegeneracy and Z_bd nonzero. Its rank is one, and it cannot be A-linear: on the split generic algebra the output is constant on all N geometric points while the nonzero functional mixes coordinates (in particular its sum over coefficients is N). It is nonzero on each of the three opposite character directions by trace orthogonality. These statements also hold for split factors. The canonical choice here is relative to the labeled homogeneous coordinates and fixed zeta, not a claim of invariance under arbitrary relabeling.

At a tame prime dividing a, the weights of chi_a,chi_b,chi_c are respectively -k/ell,0,k/ell; at b they are 0,-k/ell,k/ell; at c they are k/ell,k/ell,-2k/ell. Thus
$$b_{\chi_a}^{\rm tame}\le\log\operatorname{rad}(a)+h/\ell,\quad
b_{\chi_b}^{\rm tame}\le\log\operatorname{rad}(b)+h/\ell,\quad
b_{\chi_c}^{\rm tame}\le\log\operatorname{rad}(c)+2h/\ell.$$
These inequalities follow termwise from fractional parts: at a negative direction use <=1 and elsewhere use the nonnegative weight itself. Orthogonality of the four characters at infinity gives
$$\|Z_{\rm bd}\|_\sigma^2=1+\sum_{i=a,b,c}\|b_{\chi_i}\|_\sigma^2.$$
The operator norm of the trace functional in the RMS metric is exactly N||Z_bd||_sigma, by trace duality over the complex split algebra. Hence the map has norm N |sigma(w_F)| ||Z_bd||_sigma/kappa. For every sigma, |sigma(pi)|=2|sin(pi j/ell)|>=4/ell, and
$$\log|\sigma(w_F)|\le h-\log R+2\log\ell.$$
Also kappa>=sqrt(3/2). Combine these bounds with Lemma A35, log N=2 log ell and the factor at most 2 from the four orthogonal summands to obtain the displayed explicit estimate. Integrality makes every finite log norm nonpositive. Bertrand's postulate permits a prime between max(5,ceil(sqrt(h))) and twice that integer. This proves the claimed variable-degree error. ∎

This map does not improve the unrestricted optimum TN2; the three nontrivial source directions can cost more than ordinary trace. Its purpose is an explicit, low-rank selection with uniform auxiliary-degree accounting rather than a new choice of optimal matrix entries. For example on balanced squarefree triples the two smallest radical logs sum to at least 2h-O(1), so the smallness is independent of any conjecture. The independent lower bound for that sum (or the height-minus-conductor deficit of the actual line) on general triples is not supplied.

### A37. Explicit bounded test section, also when the auxiliary prime varies

A20 obtained a trace-one codifferent element with a fixed-field constant. The principal frames above give a quantitative version.

**Theorem A37.** There is alpha in M with Tr(alpha)=1 and
$$\|\alpha\|_\sigma\le 2ND\,2^{\ell-2}+1/N$$
at every embedding sigma. There is such a section with Tr(Phi_bd(alpha)) nonzero after increasing this upper bound by at most 2^(ell-2). Thus the logarithmic input cost is O(ell+log ell) even if ell grows.

**Proof.** Let Lambda be the sum of the N saturated character lines of M. Character idempotents give N M subset Lambda subset M. By Lemma A35, Lambda has a Z-basis of ND vectors m_chi zeta^j, 0<=j<D, with norm at most 2^(ell-2) at every embedding. Trace M onto O_F is surjective by relative trace duality (A17/KS3); take alpha_0 with trace 1. Subtract an element of Lambda so that the coordinates of the resulting beta in this basis lie in [0,1). Then ||beta||<=ND 2^(ell-2). Since 1-Tr beta belongs to Tr Lambda, which equals N times its trivial-character line lattice, (1-Tr beta)/N belongs to M. Add this scalar to beta. The inequality |Tr beta|<=N||beta|| gives the asserted bound. This can be made deterministic by enumerating the finite cosets of M/Lambda using N-division lattice coordinates and choosing a representative whose trace is 1 modulo Tr Lambda, then performing the same correction.

If Tr(Z_bd alpha)=0, add m_{-chi_a} to alpha. This vector has trace zero, bounded norm, and its pairing with Z_bd has exactly one nonzero term, N b_{chi_a} m_{-chi_a}. Thus the adjusted alpha has the claimed nonzero transverse trace. The proof did not choose a small element of the target transverse quotient. ∎

## A38. Fixed algebraic-family comparisons cannot meet the reduced local pole bounds

There is a useful distinction between the preceding arithmetic normalization (which depends on actual valuations) and a purely geometric fixed-family map. We now extend the fixed-map obstruction GP3 to this precise Kummer codifferent setting.

Let lambda be a variable and C_ell the smooth projective Fermat curve over F, with lambda=X^ell/Z^ell. Its generic field F(C_ell) is a Galois extension of F(lambda) of degree ell², with group G=mu_ell². The generic W-coordinate of the transverse object is just this algebra, since every finite lattice is inverted generically. A fixed rational family comparison is any nonzero F(lambda)-linear map from the generic Kummer algebra to this W-coordinate algebra. Equivalently it has crossed-product form
$$P(w)=\sum_{\sigma\in G}c_\sigma\,\sigma(w),\qquad c_\sigma\in F(C_\ell),$$
by the generic version of A27. It can have any rank and its coefficients need not be regular on the compactification. Specialize at lambda=a/c (positive primitive rational triples) away from the finite excluded locus of the map and its generic rank.

**Theorem A38.** No such nonzero fixed map, nor any finite library of such maps, can give the uniform per-place reduced-distortion condition
$$\log\|P_\lambda:M_v\to T_{A,v}\|_v\le C_v$$
at every place v outside a fixed finite set, with C_v finite and independent of the rational specialization lambda. The same holds if a bounded extra term times the reduced bad-prime indicator is allowed. For a finite library the choice of a map can depend arbitrarily on the whole triple, but one chosen map must work at all places. The statement even allows arbitrary fixed exceptional specializations. It does NOT exclude global cancellation of unbounded positive and negative local norm terms; it concerns a uniform local upper bound.

**Proof.** Pick one nonzero coefficient c_sigma as a rational function on C_ell. If it has a pole at some geometric closed point Q, choose an odd rational prime p outside the prescribed finite set, p different from ell, splitting completely in a finite Galois extension containing F and Q and all relevant model data. Infinitely many such p exist by Chebotarev. Exclude also finitely many primes to ensure the pole and smooth local chart retain their orders and unit leading coefficients. Work at one chosen place over p. The point Q and all ell-th roots of unity are then rational over Q_p.

We can approach Q through fibers of rational cross-ratios lambda in (0,1) which split completely over this Q_p. At an interior point use Hensel on the two nonzero roots x,y and rational lambda tending to lambda(Q); the map to the base is etale there, and both defining equations have all roots in Q_p for lambda sufficiently close. At the X=0 or Y=0 boundary use the smooth coordinate x or y: take local parameter p^n (or arbitrarily close values) and the other root obtained by Hensel, then approximate its base lambda rationally. At the infinity boundary use z=Z/X as local parameter, lambda=z^(-ell); the remaining root is a unit with ell-th power z^ell-1, hence again lifts by Hensel. For each n the p-adic conditions define an open neighborhood of lambda in Q_p on which the entire fiber splits, the chosen point remains as close to Q as required, and the contact depth (if a boundary) is ell n. Weak approximation with the real interval (0,1) gives rational cross-ratios in these neighborhoods; any fixed finite exclusions are avoided. Thus the pole forces the valuation of the chosen coefficient evaluated in its selected output factor to tend to -infinity. This also works for a pole at a branch point, since we used the actual local coordinate of the covering curve.

For these split fibers the local integral closure and relative codifferent are both the product of DVRs. In this basis each matrix entry of the crossed product comes from exactly one c_sigma evaluated at an output point, with no possible sum cancellation. The transverse lattice at the base prime is the product lattice multiplied by p^(v_p(c)-I_p), I_p the indicator of p|abc. (Here p is unramified in F.) Its exponent is always at least -1. Consequently a pole of that coefficient forces the logarithmic operator norm to infinity at this one fixed prime.

If c_sigma has no pole, projectivity of C_ell makes it a nonzero constant. At a split tame prime approaching any point over lambda=infinity in the same manner, v_p(c)=ell n is unbounded, whereas this constant coefficient has fixed valuation. The required transverse exponent ell n-1 again forces the log norm to infinity. Thus every nonzero fixed map has a local obstruction.

For a finite library choose a distinct splitting prime for a witness coefficient and boundary/interior point of each map. Impose all their finitely many open approximation conditions simultaneously on the single rational lambda, together with the real interval. At each designated prime the corresponding map violates its own bound, and the depth or closeness can be arbitrarily large simultaneously. This proves the finite-library statement. ∎

One need not invoke any conductor conjecture in this obstruction. The crucial choice is to make the Kummer fiber split locally even at arbitrarily deep collisions; the codifferent then cannot hide a local pole or provide any ramification allowance. The divisor-normalized map of A36 depends on the arithmetic tuple and is therefore not a member of this fixed-family class.

## A39. Remaining task

1. A36–37 provide a geometrically specified rank-one operation and bounded trace-one section with explicit uniform auxiliary-degree constants. They eliminate the previous fixed-field unit-balancing ambiguity. They do not prove subpower smallness on arbitrary triples; the explicit bound still involves the coordinate radicals.
2. A38 rules out using fixed algebraic maps (even a finite adaptive menu, or arbitrarily high rank) to achieve pointwise reduced finite distortion in this precise source/target geometry. A successful construction needs a genuinely arithmetic operation or a globally compensated comparison. Seek additional constraints from arithmetic Frobenius/cyclotomic descent, not another unrestricted matrix optimization or a family map that ignores saturation.
3. Prove an independent global estimate on the actual transverse norm/degree. TN2/A31 continue to account for every linear map's total signed norm; this checkpoint does not derive the missing height-minus-conductor inequality, GP, or abc.

## Verification

Run [check_canonical_low_rank.py](../computations/check_canonical_low_rank.py). The exact Python standard-library script was actually executed in the research container: 398 primitive positive ordered triples with a,b<=25 (excluding (1,1)), 21,138 tame floor checks, 12,276 wild normalization checks for the indicated possible indices/differents, and 45 split three-character rank-one checks in finite fields. All passed. These are finite checks of the local arithmetic and Fourier identities, not verification of the asymptotic norm estimate or numerical evaluation of all codifferent fields. The proofs use KS1, A17–18, the elementary product formula and trace pairing, Chebotarev for infinitely many completely split primes, and ordinary weak approximation. No independent review or Lean verification.
