# F0.5c-A5 — Partial Kummer traces and a sparse crossed-product obstruction

**Track:** F0.5c-A / S001, issue #4, PR #6. Continues [A4](F0-5c-A4-trace-dual-weight.md) (initial base fa8472d9943bc898be7a8ba724b2d5cbdc7218ac). **Status:** an explicit genuinely non-A-linear, inertia-selective comparison, integral on the actual lattices and independently bounded on restricted families; a stronger obstruction for sparse sums of arbitrary Galois operators. Uniform subpower norm control remains OPEN. This does not prove GP or abc.

The concurrent [Chapter 34, TN1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ac2606ca83d20aee19fec2ef8c2f57d349b39fe2/manuscript/34-trace-norm-obstruction.md) proves the stronger codifferent slope bound for any finite etale algebra and independently obtains the exact unrestricted trace-dual optimum of A21. We do not count that optimum as new progress here. Our new question is how much genuine mixing of Kummer directions is required, and whether a partial trace can pay for an independently identifiable part of the conductor.

## A26. Actual non-A-linear partial traces

Keep A1/A3/A4's primitive rational triple a+b=c>2, u=a/c, v=b/c, F=Q(mu_ell) for a fixed prime ell≥5, A=F[x,y]/(x^ell-u,y^ell-v), G=mu_ell², N=ell². Let B be its integral closure, M=B^vee its trace codifferent, and
$$T_A=cR_A^{-1}M$$
the corrected transverse cohomology in its W-coordinate. Here R_A is the reduced radical of abc over the product algebra B. The base line is $T_F=cR_F^{-1}$, with $R_F$ the actual reduced radical in $F$, and $R=\operatorname{rad}(abc)$ the rational radical. These differ from scalar extension at ramified primes over ell; see the normalization correction A29 in [A6](F0-5c-A6-dense-mixing.md). The partial trace maps below involve only primes different from ell, so the displayed estimates remain unchanged. At infinity use the fixed mean-square orbit norms, with the transverse norm of W equal to its RMS norm divided by
$$\kappa=\sqrt3 c/(a^2+b^2+c^2)^{1/2}.$$
For a map Phi use the total signed log operator norm L(Phi) of A21, counting all places and dividing by [F:Q]. No denominator is discarded.

For each rational prime p different from ell dividing abc write k_p=v_p(abc). The tame inertia subgroup I_p of G is well-defined (G is abelian, also for the etale torsor with multiple factors). If ell divides k_p then I_p is trivial. Otherwise it is the line in the two-dimensional F_ell vector space G of direction (1,0) if p|a, (0,1) if p|b, or (1,1) if p|c. Indeed local Kummer inertia acts with character exponents proportional to the valuation pair of u,v, after extracting unit roots over an unramified extension. The ramification index is respectively 1 or ell.

For any subgroup H≤G put C=A^H and define the inertia-selective rational squarefree integer
$$R_H=\prod_{p|abc,\ p\ne\ell,\ I_p\subset H}p.$$

**Theorem A26.** There is an actual integral comparison
$$\boxed{\Phi_H:M\longrightarrow T_A,\qquad
\Phi_H(w)=\frac{c}{R_H}\sum_{\sigma\in H}\sigma(w).}$$
For H nontrivial it is not A-linear. Its composite with the full trace is nonzero and, for the bounded trace-one section alpha of A20, the transverse trace of Phi_H(alpha) is exactly |H|c/R_H. The independent norm estimate is
$$\boxed{\mathcal L(\Phi_H)\le \log(c/R_H)+\log|H|-\log\kappa.}$$
The Archimedean operator norm itself is exactly |H|c/(kappa R_H) at each embedding. The maps commute with the prime-to-ell power isometries of A17 (transport H and its captured inertia subgroups along them).

**Proof.** The finite etale invariant subalgebra C and its relative algebra trace from A have constant relative rank |H|, even for a split torsor. The trace of M onto the codifferent of C relative to F is surjective, by A17 or the defining trace duality. Fix a prime w of a factor of A above a prime w_C of C and a base prime over p. Write e_r and delta_r for the relative index and different of the upper step, and delta_C for the lower different exponent. The valuation of M at w is -delta_r-e_r delta_C. The codifferent of C embedded in A has valuation -e_r delta_C. Thus the trace sum lies in M at every prime.

If p is captured, the lower extension is unramified (inertia maps trivially to G/H), F is unramified over Q_p, and the upper step has e_r=e and delta_r=e-1. Multiplication by 1/p introduces valuation -e, exactly the allowed exponent -1-delta_r relative to the embedded lower codifferent. Multiplication by c then gives the exponent of $cR_A^{-1}M$. At uncaptured primes the scalar c/R_H has no new denominator and cM⊂T_A; this includes all wild primes over ell. This proves integrality. The sum of the H-action is the algebra trace to C and is not multiplication for nontrivial H, since over a splitting field it sends an input coordinate to a sum of distinct coordinates. At infinity every automorphism is an isometry and the operator norm of the sum is |H|, attained on constants. The full trace is invariant under every automorphism, so its composite is (|H|c/R_H)Tr. In particular alpha gives the claimed nonzero trace. Coherence follows because the coefficient power isomorphisms conjugate the group action and identify the integral closures, different, reduced support and RMS metric. ∎

This really gives independent smallness on restricted families. If H is the diagonal inertia line and c is squarefree, R_H≥c/ell, hence L(Phi_H)=O(log ell) from above, with no abc input. More generally with the same H,
$$\mathcal L(\Phi_H)\le \log(c/\operatorname{rad}(c))+2\log\ell-\log\kappa.$$
The comparison is small whenever the squareful excess of c is subpower. The other two inertia lines give analogous bounds using rad(a) and rad(b). Choosing the best subgroup can use the actual triple. However a proper nontrivial H can capture at most one of the three nontrivial inertia directions. The full subgroup captures all tame support and returns the usual trace-dual scale of A21/TN2, not a proof of its subpower bound. Combining subgroup maps by Bezout to obtain a primitive transverse trace does not bound the Bezout coefficients. This construction is therefore not a uniform proof of the required comparison.

## A27. Every sparse crossed-product comparison has a large independent lower bound

The non-A-linear map of A26 suggests more general mixing through a crossed product. In fact every F-linear endomorphism of the generic A can uniquely be written
$$\Phi(w)=\sum_{\sigma\in S_0} b_\sigma\,\sigma(w),\qquad b_\sigma\in A,$$
where S_0 is the support of nonzero coefficient elements. To see uniqueness and existence, split the torsor over an algebraic closure: multiplication by b_sigma is diagonal, each automorphism is a regular permutation matrix, and for each input/output coordinate pair precisely one automorphism contributes. Both vector spaces have dimension N². This reasoning is valid also if A is not a field. View Phi now as a generic map from M to T_A, with possible arbitrary finite poles. Let m=|S_0|≥1. We do not assume integrality, bounded coefficients, or a particular trace image.

For each finite prime v of F let n_v be the largest integer with $\Phi(M_v)\subset\pi_v^{n_v} T_{A,v}$. At a rational tame prime p≠ell fix an output local factor. After a faithfully flat unramified extension of the completed base splitting the unramified residue extensions, the algebra is a product of totally ramified tame factors of index e=1 or ell. Integral closure and codifferent commute with this unramified extension. For each input/output pair of factors the automorphisms that map that input to the output form an inertia coset. Thus at most m_0=min(m,e) nonzero summands can contribute to the output when we restrict inputs to one factor. For a bad p define $s_{\sigma,p}=|S_0\cap I_p\sigma|$, an integer between 1 and min(m,e) for sigma in S_0.

**Local coefficient lemma (tame).** At a prime w over v, for a nonzero coefficient b_sigma at w,
$$v_w(b_\sigma)\ge e(v(c)+n_v)-1_{p|abc}-(s_{\sigma,p}-1).$$
In the formula at an unramified good prime take s_sigma,p=1.

**Proof.** After the indicated unramified splitting take a uniformizer pi of the selected input factor on which inertia acts through distinct e-th roots of unity. Such a uniformizer exists in the tame extension: it is generated by an e-th root of a base uniformizer times a unit (after enlarging the unramified extension to extract unit roots). Choose one reference automorphism mapping the input factor to the output, and transport pi to the output. The different exponent is e-1 (zero for e=1). Apply Phi to the elements pi^(-delta+j) supported on the selected input factor, for 0≤j<s_sigma,p. These belong to M. The output valuation condition gives
$$v_w\left(\sum_{\tau\in S_0\cap I_p\sigma} b_\tau\,\zeta_\tau^{-\delta+j}\right)
\ge e(v(c)+n_v)-1_{p|abc}-j.$$
All the residue roots zeta_tau are distinct, since the extension is tame. The Vandermonde matrix in them has unit determinant; the fixed factors zeta_tau^(-delta) are units. Inverting it yields the claimed common weaker bound for each coefficient. If some coefficients vanish at the output, the same equations are valid with zeros. Unramified base change has not altered the valuations. ∎

**Wild coefficient lemma.** At every prime, including v|ell, one has
$$v_w(b_\sigma)\ge e(v(c)+n_v)-1_{p|abc}-\delta_w.$$

**Proof.** Choose a local basis m_i of M_v over the base DVR and the trace-dual basis b_i of B_v. The exact separability identity gives
$$\sum_i \tau(m_i)\sigma(b_i)=1_{\tau=\sigma}$$
in A_v; this can be checked after splitting the torsor, where dual bases are dual for the usual dot product. Hence
$$b_\sigma=\sum_i \Phi(m_i)\sigma(b_i).$$
The factors sigma(b_i) are integral. The target valuation condition on Phi(m_i) gives the bound. ∎

At every complex embedding the same regular-permutation representation shows that each orbit value of b_sigma is an individual matrix entry. Consequently
$$|\tau(b_\sigma)|\le \kappa\|\Phi\|_\infty$$
for every geometric point tau at that embedding: input and output RMS normalizations cancel, leaving the factor kappa. This is stronger than an uncontrolled triangle inequality on the coefficients.

**Theorem A27 (sparse-mixing lower bound).** For every sigma in S_0, with the notation above,
$$\boxed{\mathcal L(\Phi)\ge
\log c-\log\kappa-
\sum_{p|abc,\ p\ne\ell}\frac{s_{\sigma,p}}{e_p}\log p-3\log\ell.}$$
In particular
$$\boxed{\mathcal L(\Phi)\ge (1-3m/\ell)\log c-3\log\ell-\tfrac12\log3.}$$

**Proof.** Choose one field factor in which the chosen coefficient b_sigma is nonzero. Its product formula, the local coefficient lemmas and the matrix entry bound give the first lower bound, canceling the sum of n_v log Nv against the finite operator norms. In the tame part F is unramified over Q_p and the normalized sum over primes over p gives exactly the displayed s_sigma,p/e_p budget. There are no contributions at good tame primes. For wild v|ell the relative different bound delta_w/e≤1-1/e+v(e), with e dividing ell², shows that $(1_{p|abc}+\delta_w)/e≤1+2v(\ell)$. Its normalized total contribution is at most 3 log ell. The norm sum here is signed, so even arbitrarily large divisibility gains at other primes have already been accounted for.

At each bad tame p, e_pk_p≥ell by K1. Therefore s_sigma,p/e_p≤m k_p/ell. Sum and use log(abc)≤3log c and kappa≤sqrt3. This proves the second bound. ∎

In particular for a fixed ell>3m, no comparison supported on m automorphisms can have the arbitrarily small relative loss required by GP, even on triples for which abc itself is elementary. The bound also applies to the actual trace-nonzero maps of interest, but is independent of whether the trace is zero. It generalizes A23 (m=1), and says that increasing the Kummer degree while retaining a fixed number of arithmetic automorphism operations worsens this obstruction. It is not a no-go result for genuinely dense mixing.

The first inequality is more informative than the coarse second one. For each nonzero coefficient and each prime dividing one of the three coordinates, the permissible improvement is controlled by how many elements of its inertia coset the common operator actually uses. Simply choosing a different sparse sum at each prime would not be a single F-linear comparison. A dense operator, or new geometric operation not justified by a sparse crossed product, is required.

## A28. Remaining task

1. Preserve the actual A26 partial trace comparisons and their verified norm bounds. They are non-A-linear and work uniformly on explicit restricted families, but selecting the best H does not give a new uniform abc estimate.
2. Seek a geometric rule for the dense mixing of characters, with independently bounded image of the A20 trace-one test section and nonzero transverse trace. The rule must meet A27's inertia-coset occupancy requirements without just selecting the already optimal unrestricted trace map or paying for a full Bezout relation.
3. All arbitrary F-linear norm optimization is still governed by TN2. A successful construction needs genuinely new arithmetic geometry or an independent inequality for its induced transverse norm. No uniform subpower bound or GP proof has been obtained.

## Verification

Run [check_sparse_trace.py](../computations/check_sparse_trace.py). Actual execution in Python 3.13.5: 555 primitive positive ordered triples with a,b≤30; 88,968 exact local partial-trace/sparse-loss cases for ell=5,7,11,13 and all subgroup lines and the full subgroup; 2,205 residue Vandermonde determinant checks over finite fields for ell=5,7,11, enumerating every nonempty subset of the ell roots. All passed. These checks cover integer valuation and tame matrix identities, not the global conjecture. The proofs above use the classical local tame decomposition and different theory, the trace-dual identities A17 and KS3, and the ordinary product formula. No independent review or Lean verification.
