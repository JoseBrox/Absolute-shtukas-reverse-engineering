# F0.5c-A3 — Noncontractible ramified specialization and trace of the transverse complex

**Track:** F0.5c-A / S001, issue #4, PR #6. Continues [A2](F0-5c-A2-coherent-defects.md) on base 7f07883670b27db3f5089dcb4d869d4922c7ba79. **Status:** an actual noncontractible specialization cone, exact transverse cohomology and surjective trace with controlled operator norm, and exact slope estimates relative to the original transverse degree are proved. The independent lower slope/Archimedean smallness estimate remains OPEN. This is not a proof of GP or abc.

The concurrent main-branch [Chapter 30, KS1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c95017c57c1aa3aabd4a2844e2d9ac1e47eb8cd3/manuscript/30-kummer-codifferent-slopes.md) proves nonnegative minimum quotient slope of the actual Kummer trace codifferent. [Chapter 24, NF1–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c95017c57c1aa3aabd4a2844e2d9ac1e47eb8cd3/manuscript/24-number-field-quotients.md) computes the arithmetic quotient and its conductor/different budget. We integrate those inputs into the initially additive horizontal quotient of the A2 Frobenius graph. The key distinction is that the reduced-denominator complex after ramified extension is NOT the ordinary tensor base change. Their cone is genuinely noncontractible. The trace and slope accounting below show exactly how much of the source codifferent positivity survives this correction.

## A16. The transverse complex and its ramified specialization

Let F be a number field, D=[F:Q], and a,b,c nonzero algebraic integers with a+b=c and (a,b,c)=O_F. Thus the three principal ideals are pairwise coprime. This includes every positive rational primitive triple and any fixed field F containing the auxiliary roots of unity. Write R_a,R_b,R_c for the reduced radical ideals of the three entries, R=R_a R_b R_c, J_n=R_n^{-1}, and let S be the union of their supports. Write r_F=(1/D) log N R.

Use the three-term complex in degrees -1,0,1
$$C_F=[\,O_F\xrightarrow{\Delta}J_a\oplus J_b\oplus J_c\xrightarrow{\delta_1}O_F\,],\quad
\Delta z=(z,z,z),\quad\delta_1(l)=a l_a+b l_b-c l_c.$$
This is the initial horizontal additive constraint of A2, with the radial line divided out. The row is onto, since at every finite place at least two of a,b,c are units, and each summand maps into O_F. The diagonal is injective and its intersection with the generic diagonal is O_F, by disjoint supports. As in NF1 the transverse functional W(l)=l_a-l_b identifies the only cohomology with the rank-one lattice
$$H^0(C_F)=T_F\simeq c R^{-1}.$$
For completeness: at a good prime all integral differences occur by solving for l_c; at a prime of a or b the difference can have a simple pole, and solving for the third coordinate keeps it integral; at a prime dividing c to depth k, the equality aW=c(l_c-l_b) forces valuation at least k-1, and setting l_b=0 attains every such value. Its kernel is the radial line. The proof works locally even when R is not principal.

At infinity equip the middle term with the Euclidean or Hermitian norm on the logarithmic coordinates, and H^0 with its subspace/quotient norm. In the W coordinate it is |W|/κ_σ, where
$$\kappa_\sigma=\frac{\sqrt3\,|\sigma(c)|}{(|\sigma(a)|^2+|\sigma(b)|^2+|\sigma(c)|^2)^{1/2}}.$$
This follows by projecting the row (1,-1,0) orthogonally to the Hermitian kernel of the additive row. The rational positive case has κ bounded above and below by absolute positive constants. The known degree identity is deg_norm T_F=r_F-h_2(a:b:c)+(1/2)log3. If desired tensor all complexes over F by the absolute inverse different of F, with ordinary metric; every rank-one degree then includes d_F. This does not change the relative calculations.

Let A/F be a finite etale algebra of rank N, B its integral closure (product of the rings of integers of its field factors), and M=B^vee the trace codifferent relative to F. Thus M is componentwise the inverse relative different. This covers the actual Kummer algebra A=F[x,y]/(x^ell-u,y^ell-v) with u=a/c,v=b/c, F containing mu_ell, without assuming independent Kummer classes. At a finite prime w of a factor over v of F write e_w,f_w,δ_w for the ramification index, residue degree and relative different exponent. Let R_{n,A} be the reduced inverse-image radical in B (not the extension of R_n), and R_A their product.

Define the actual reduced-denominator, codifferent-twisted complex
$$C_A=[\,M\xrightarrow{\Delta}\bigoplus_{n=a,b,c}R_{n,A}^{-1}M\xrightarrow{\delta_1}M\,].$$
The maps are the same diagonal and additive row, now with actual ideal lattices in A. The row is onto and the diagonal saturated by the same local argument, after tensoring by the locally principal fractional ideal M. Hence its only cohomology is
$$T_A=H^0(C_A)\simeq c R_A^{-1}M.$$
Give every coordinate of A the fixed mean-square orbit norm, i.e. at an embedding σ of F, the square is N^{-1} times the sum over its N geometric points of the squared absolute values. Quotient the direct sum of three such Hermitian spaces as above. Pointwise orthogonal projection shows that the W coordinate on T_A has the norm (N^{-1}sum_j |W_j|²)^{1/2}/κ_σ; the metric is not adjustable. All lattices are actual integral lattices, not free metric assignments.

Compare with the ordinary tensor-base-change complex
$$\widetilde C_A=C_F\otimes_{O_F} M.$$
The middle terms include canonically $R_{n,A}^{-1}M\subset J_n M$, since at w over a prime of n the former exponent is -1-δ_w and the latter is -e_w-δ_w. The other terms and the two differentials agree.

**Theorem A16 (noncontractible correction cone).** There is an exact sequence of complexes
$$0\longrightarrow C_A\longrightarrow\widetilde C_A\longrightarrow Q_A[0]\longrightarrow0,$$
where
$$Q_A=\bigoplus_{n=a,b,c} J_n M/(R_{n,A}^{-1}M).$$
The cone of the inclusion is quasi-isomorphic to Q_A in degree zero. At each w its length is e_w-1 if w lies above S, and zero otherwise. Thus it is genuinely noncontractible whenever a bad prime ramifies. Unlike the augmented graph direction of A2 this cone is not the graph of a freely chosen defect variable or an identity differential.

The only induced cohomology sequence is
$$0\longrightarrow T_A\longrightarrow T_F\otimes M\longrightarrow Q_A\longrightarrow0.$$
In particular the correction acts on the actual transverse quotient. Its length normalized by the extension rank and absolute base degree is precisely
$$\frac{\widehat{\deg}Q_A}{N}
=\frac1{ND}\sum_{v\in S}\sum_{w\mid v}f_w(e_w-1)\log Nv
=r_F-r_A,$$
where $r_A=(ND)^{-1}\sum_{v\in S,w|v}f_w\log Nv$. For a torsion lattice its degree here is the logarithmic order divided by D. There is no contact-depth contribution to this correction.

**Proof.** The middle-term quotient and its lengths follow immediately from the DVR exponents. The other two terms of the quotient complex are zero. Since M is projective over the Dedekind base, ordinary tensoring commutes with the cohomology of C_F. Both complexes have only H^0, so the cohomology sequence gives the displayed exact sequence, without assuming a splitting. The degree formula uses $\sum_{w|v} e_w f_w=N$. The cone is not acyclic when Q_A is nonzero and hence not contractible. ∎

## A17. Exact trace of the corrected transverse complex and refinement

We use the following elementary trace identity, valid also in wild local extensions. For a finite extension of local fields E/L with ramification index e and relative different exponent δ, and integer j,
$$\operatorname{Tr}_{E/L}(P_E^j)=P_L^{\lfloor(j+\delta)/e\rfloor}.$$
Indeed inclusion of the left side in $P_L^k$ is equivalent, by ideal stability under multiplication by $O_E$ and the definition of the codifferent, to $P_E^j\subset P_L^k P_E^{-\delta}$; this is exactly j≥ek-δ. The largest such integer k gives equality. No monogenic assumption is needed.

**Theorem A17.** Componentwise trace gives a chain map $C_A\to C_F$ which is surjective in every degree, and its cohomology map
$$\boxed{\operatorname{Tr}_{A/F}:T_A\twoheadrightarrow T_F}$$
is also surjective. At infinity its operator norm on transverse cohomology is exactly N with the specified mean-square source norm and ordinary target quotient norm. The same holds for any constant-rank finite etale refinement A'/A, with relative rank in place of N. The maps compose exactly.

**Proof.** On M the formula with j=-δ gives exponent zero. On $R_{n,A}^{-1}M$ use j=-δ-1_{v|n}; the trace exponent is -1_{v|n}, so each middle summand traces onto J_n. On $T_A$ take j=e_w v(c)-1_{v∈S}-δ_w; the trace exponent is $v(c)-1_{v∈S}$, exactly the base W lattice. Taking the sum of the factor traces does not change these local image ideals. The maps commute with the row and diagonal since a,b,c are in F. Local surjectivity of lattices implies the stated global surjectivity. In the W-coordinate at infinity all embeddings have the same κ_σ, and Cauchy–Schwarz bounds the sum of N values by N times their mean-square norm, with equality on constant vectors. For refinements use transitivity of the different and trace. In detail the exponent of the original relative codifferent at an upper prime is $-\delta_{A'/A}-e_{A'/A}\delta_{A/F}$; applying the local trace identity gives exactly the earlier exponents including the newly reduced radical. The Archimedean estimate on each fiber has the same proof. ∎

It follows that the kernel of the trace chain map is a further noncontractible relative complex whenever N>1: its only cohomology is the trace-zero lattice in T_A of rank N-1 over F. This follows from the long exact cohomology sequence and the actual surjectivity just proved. The trace-normalized map $N^{-1}\operatorname{Tr}$ is an Archimedean contraction of norm one, but its image lattice is exactly $N^{-1}T_F$, NOT T_F. Thus the finite denominator cost is exact, rather than a rough estimate that might disappear under refinement.

### Compatibility with the A2 power and cyclotomic diagram

Use the coefficient algebras $A_m=F[X,Y]/(X^\ell-u^m,Y^\ell-v^m)$ for m prime to the fixed prime ell. As in A6, the power map $A_{mn}\to A_m$ for n prime to ell is an F-algebra isomorphism identifying integral closures, relative codifferents, reduced radicals of a,b,c, and the mean-square metrics. It carries the A16 exact sequence and its cone isomorphically to the corresponding sequence. On the initially additive complex keep the ORIGINAL row δ_1 (the constraint on initial horizontal values, not the falsely imposed additive equation at the powered tuple). Transport coefficients covariantly by the inverse of this isomorphism, and multiply all three terms by $\alpha_{m,n}=[n]_{q^m}$. This gives integral chain maps of the reduced and pullback complexes and their noncontractible cones with exact cocycle law, compatible with every polynomial cyclotomic reduction and finite thickening. At q=1 their norm is n at infinity, at most one at finite integral places. On horizontal graph representatives before radial quotient, this is precisely the A2 transition $l_m\mapsto n l_m$, $z_m=\delta_m(l_m)\mapsto\delta_{mn}(n l_m)$, now with the genuine Kummer lattices. The radial line is transported coherently. The polynomial version has the identical statement with n replaced by α. Trace refinements commute with these transports for compatible root systems.

This construction does not impose δ_m=0 for m>1; the additive defects of A2 are retained. The noncontractible cone is at the initially additive relative quotient, with actual ramified specialization, not a new claim of a full absolute shtuka over arbitrary primes. Power maps at multiples of ell are not full-rank coefficient isomorphisms.

## A18. The precise surviving source slope: the tame cancellation theorem

The effect of A16 can be computed completely as a metrized tensor product. Set
$$J_A=R B\cdot R_A^{-1}M\subset A.$$
Its local exponent at w|v is
$$j_w=(e_w-1)1_{v\in S}-\delta_w\le0.$$
Thus $B\subset J_A\subset M$; the inclusions use $\delta_w\ge e_w-1$ and the obvious good-prime case. There is a canonical isometric identification
$$\boxed{T_A=T_F\otimes_{O_F}J_A}$$
using multiplication in the W coordinate. At infinity this is exactly the scalar κ_σ quotient metric calculated above, not a change of metric.

In particular, if the extension is tame at S and unramified outside S, $J_A=B$. The nonnegative source character degrees of the codifferent do not simply transfer to the true transverse complex: the correction has consumed the tame different exactly. The inclusion $B\subset J_A$ is enlarged only by the wild/outside-boundary different excess of L3, not by contact depths. More generally
$$\frac{\widehat{\deg}(J_A/B)}N
=\frac1{ND}\sum_w f_w\big(\delta_w-(e_w-1)1_{v\in S}\big)\log Nv.$$
This is an exact equality including wild primes.

Now specialize to the rank $N=\ell^2$ Kummer algebra in A1/K3, F containing mu_ell and ell prime. All local factors have common e_v,δ_v by Galois symmetry. Put
$$\lambda_v=\frac{\delta_v-(e_v-1)1_{v\in S}}{e_v}\ge0.$$
For each monomial character line $A_\chi=F x^i y^j$, let $s_{\chi,v}=(i v(u)+j v(v_{\rm arg}))/\ell$ (here $v_{\rm arg}=b/c$; the first v denotes the prime valuation). Since a scalar multiple belongs to J_A exactly when its extension valuation is at least j_w, its saturated character degree is
$$\boxed{\widehat{\deg}_{\rm norm}(J_A\cap A_\chi)
=\frac1D\sum_v(\lfloor s_{\chi,v}+\lambda_v\rfloor-s_{\chi,v})\log Nv.}$$
The proof is the floor calculation of KS1 applied to the new local exponent. Archimedean norms on the monomials are unchanged and the product formula cancels their unrounded valuations. At v not over ell, K1 gives tameness and ramification only in S; thus λ_v=0. At v over ell use the local different bound $\delta_v/e_v\le1-1/e_v+v(e_v)$ and $e_v|\ell^2$. The total normalized excess $\sum_v\lambda_v\log Nv/D$ is at most $3\log\ell$. For all characters we obtain
$$-r_F\le\widehat{\deg}(J_A\cap A_\chi)\le3\log\ell.$$
In contrast to KS1 there are negative contributions from the tame ramified support. This is the exact fate of the source positivity under the noncontractible correction.

### All quotient slopes, not only the determinant average

Write μ_min for the minimum normalized quotient slope with induced Hermitian quotient metrics, as in KS2. Set $m_A=\min_\chi\widehat{\deg}(J_A\cap A_\chi)$, and note
$$m_A\le\mu_{\min}(J_A)\le m_A+\log N.$$
For the lower bound choose independent character images in a quotient of rank k, as in KS2. Their orthogonal direct sum maps integrally with determinant norm at most one, so the quotient slope is at least the minimum character degree. For the upper bound project onto a minimizing character. The quotient lattice is the image of J_A by the character idempotent and contains the saturated character intersection. Multiplying the projector by N makes it integral on J_A, because J_A is Galois-invariant and the roots of unity are units. Thus the index of the projected line above its saturated intersection has normalized log norm at most log N. The projection is orthogonal and its quotient metric is the original character metric. This proves the bracket without assuming an integral eigenspace decomposition at the wild prime.

Consequently
$$\deg T_F+m_A\le\mu_{\min}(T_A)\le\deg T_F+m_A+\log N.$$
There is also a sharp direct trace upper bound independent of the character calculation:
$$\boxed{\mu_{\min}(T_A)\le\deg T_F+\log N.}$$
Indeed the integral trace in A17 has quotient lattice T_F, and its induced infinite quotient norm is exactly the original norm divided by N: the minimal complex lift of a value is the constant value divided by N. Its degree is therefore deg T_F+log N. Changing to an unnormalized sum-of-squares metric shifts the source slopes and trace cost correspondingly; there is no gain from renormalization.

There is even a negative tame contribution to the upper slope bound. Let $r_{\rm tr}$ denote the normalized sum of log Nv over v not over ell at which e_v=ell. At each such prime the fractions of the ell² character valuations are uniformly distributed among $0,1/\ell,\ldots,(\ell-1)/\ell$, by the elementary finite-field linear map from the two labels. At all other v not over ell they are zero. Averaging the exact character degrees and using the upper excess bound above ell gives
$$m_A\le-\frac{\ell-1}{2\ell}r_{\rm tr}+3\log\ell.$$
Thus, unconditionally,
$$\deg T_F-r_F\le\mu_{\min}(T_A)
\le\deg T_F-\frac{\ell-1}{2\ell}r_{\rm tr}+5\log\ell,$$
as well as the direct trace upper bound. The lower bound is not the desired independent semipositivity; it still depends on the unknown base transverse degree.

**Consequences for the research route.** The noncontractible correction is real, functorial and has reduced conductor cost, and its transverse trace is nonzero and has bounded Archimedean norm for fixed ell. But the source of the trace is the corrected transverse cohomology T_A, not the original semipositive codifferent M. The slope of the former retains the base degree. Neither arbitrary refinement nor a trace-zero cohomology class by itself repairs this. In an arbitrary tower the exact trace upper bound implies that a proof of nonnegative least slope of this cohomology in degrees N=c^{o(1)} would already imply the desired base lower slope. Enlarging the degree until the trace denominator pays for the whole defect is not a proof. These are obstructions to the specific base-change/trace mechanism, not to all noncontractible geometric complexes.

## A19. Remaining construction

1. Construct a new weight-changing map from a source with **independently** nonnegative minimum quotient slope (the actual M of KS2 is one such source) to the transverse cohomology, rather than assume that positivity of the middle term descends to its kernel modulo radial. A small nonzero map $M\to T_A$ followed by trace must have nonzero trace; a trace-zero class cannot prove the desired bound.
2. Seek an additional cohomological differential or a constrained nonlocal interpolation geometry that is not just the ramified reduction cone of A16, or a trace/coinvariant of it. Account for the exact tame cancellation and the negative tame slope term of A18. For fixed auxiliary degree the remaining comparison must have subpower total norm, not merely the already bounded Frobenius and trace operator norms.
3. Preserve the A2 polynomial cocycle and the A17 trace refinement identities, but require a new independent estimate on the actual transverse class. Test the proposal on arbitrary-depth tame primes and on the wild correction. The target remains $\deg_{\rm norm}T_F\ge-\epsilon h-C_\epsilon$ (with the absolute different in the number-field version). No independent proof of this estimate, of GP, or of abc has been found here.

## Verification

The exact ideal and trace identities were checked locally with the accompanying standard-library script [check_ramified_transverse.py](../computations/check_ramified_transverse.py), actually run with Python 3.13.5. Output: 555 primitive positive ordered triples with a,b≤30; 23,310 local correction/trace cases; 7,070 trace ideal computations using the actual monogenic Eisenstein model $\pi^e=p$ (trace of $\pi^j$ is zero unless e divides j and otherwise equals $e p^{j/e}$); 6,440 character degree checks and 17,220 different/trace tower composition checks. All passed. These checks cover arithmetic identities, not the missing slope theorem. The abstract trace argument and all cohomological/metric calculations are proved above. No independent review or Lean verification.
