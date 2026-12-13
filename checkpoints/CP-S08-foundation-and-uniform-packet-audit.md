# CP-S08 — Uniform local packet transport and adelic trace-lifting audit

S-006 / BN-11 / F0.5d / F0.6. Started and checked against main c62783876819e311faf8730f06d6e0cf69c45078 (CP-085); S07 4d39ac0a589535681dd117daefca7a4d997e4a9c; IR79 frozen at 328e472550620b4750ca10b53ce7845e4556503f. Actual dependency-head refresh: A 1f777d80ccf8636f25ef046a02a8b0325d388bf1, C b5fdc5cb4ff16501f10e49de711573f981c4e91d, E 768c8971a6fe04b15722aee9906f4684ddbedb12 (newer than E28), H 64cf0ca844a184b471d5ada12ae038b2b882880a. No reliance on new specialist claims. This is separate from the attributed S-Alex PR #27.

**Result.** Prove a new weighted integral-basis/rounding estimate and apply it to the randomized archimedean lift in ACH A6, with a sufficient explicit extension degree and chunk length. Independently derive the local nonlinear packet interpolation bound for arbitrary finite degree, both Fourier and additive denominator/height estimates, and the helper Taylor row correction. Check the optimized intermediate-field schedule. Audit ACH A.1(1)–(3) through its actual source proof and identify the remaining imported foundational proofs. The finite packet argument is on W's specified normal-form, packet and dimension assertions; the controlled-tower and proof-search results remain conditional on the matrix exclusion, polarization/decoding, finite arithmetic and geometric witness package. No practical computation of a Vojta constant or exceptional locus, full external proof certification, or Lean verification.

## 1. New anisotropic short-basis lemma (S08-R)

Let L be any number field of degree d, delta_L = log|disc L|/d, and I a nonzero fractional O_L-ideal, with r_I = log N(I)/d. Given positive conjugation-symmetric radii R_sigma, put R = (prod_sigma R_sigma)^(1/d), counting both complex embeddings. Use the real Minkowski space and weighted norm ||x|| = max_sigma |sigma(x)|/R_sigma, with disks at complex places. There is a Q-basis b_1,...,b_d in I (not necessarily an integral basis of I) such that

$$
 |\sigma(b_j)|\le e^{2\delta_L+r_I}R_\sigma/R. \tag{R1}
$$

In particular every conjugation-compatible tuple y has a probability distribution of finite support on I, with mean y and coordinatewise error at most

$$
 d e^{2\delta_L+r_I}R_\sigma/R. \tag{R2}
$$

Deterministic nearest rounding gives half this error. The distribution is not asserted independent between embeddings; independent choices for separate target tuples are possible.

**Proof.** This is a weighted strengthening of [CP084-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c62783876819e311faf8730f06d6e0cf69c45078/research/all-degree-vojta/CP084-short-relative-generators.md)'s product-basis argument, not an assertion that all fractional ideals have a short unimodular basis. In a number field of signature (r_1,r_2), the weighted body has volume 2^{r_1} pi^{r_2} prod_sigma R_sigma and I has covolume 2^{-r_2}|disc L|^{1/2} N(I). Minkowski's second theorem yields, for its d successive minima,

$$
 \prod_{j=1}^d \lambda_j
 \le (2/\pi)^{r_2}e^{d(\delta_L/2+r_I)}R^{-d}
 \le e^{d(\delta_L/2+r_I)}R^{-d}.
$$

Each nonzero x in I satisfies |N(x)| >= N(I), since x O_L is contained in I; hence every minimum is at least e^{r_I}/R. Set m=floor(d/2)+1. Bounding the first m-1 minima below and the last d-m+1 by lambda_m gives

$$
 \lambda_m\le (e^{r_I}/R)\exp\{d\delta_L/(2(d-m+1))\}
 \le e^{r_I+\delta_L}/R .
$$

Apply this twice with radii sqrt(R_sigma), first to O_L and then to I. In each ideal select m independent elements. Their spans U,V over Q have dimensions m, with 2m>d. Products uv span L: otherwise a nonzero rational functional f annihilating the product span gives the nondegenerate bilinear form f(xy) vanishing on U times V. Nondegeneracy follows because multiplication by any nonzero x is surjective. Thus dim U+dim V <= d, contradiction. Select d independent products of the chosen elements; they belong to I and satisfy (R1). Their real embedding vectors form a real basis. Express y in it and round each real coefficient independently to its adjacent integers with probabilities giving its original mean. Error is at most the sum of the coordinate sizes in (R1), proving (R2); nearest integer rounding gives the deterministic version. All bounded target tuples use only finitely many possible outputs in the discrete lattice. This proof includes d=1 and negative r_I.

**Explicit strip bound.** Write rho=d e^{2 delta_L+r_I}/(2R). For rho<1 and 0<=u<=1, the proportion of points of I in the weighted unit box that lie outside the box scaled by 1-u is at most

$$
 \min\{1,d(u+2\rho)\}. \tag{R3}
$$

Indeed use the sublattice J=sum Z b_j and its centered half-open parallelepiped, contained in the rho-box. In each coset of J, cell volumes sandwich the count in the t-box between vol B(t-rho)/covol J (when t>=rho) and vol B(t+rho)/covol J. Sum the same inequalities over all [I:J] cosets. For u+rho<1 the ratio of the inner count to the outer count is at least ((1-u-rho)/(1+rho))^d, and Bernoulli's inequality yields (R3); for u+rho>=1 the stated bound is trivial. Thus these are actual full-lattice counts, even without an integral basis. In an ordinary isotropic box one may take covering radius <= (d/2)e^{2delta_L+r_I}. This makes the field-degree and root-discriminant dependence in IR60's strip estimate explicit. It also supplies representatives modulo any integral ideal by applying (R1) to that ideal. No class-number bound or unit-lattice covering radius is needed for these statements.

### ACH application: centered random lifts

Use the coefficientwise lifting step of [ACH A6, lines 1302–1501](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1302-L1501), notably its choice of distinguished embeddings and small unbiased entries. Given base K, positive B', delta0, choose a prime ell with (ell-1)/(2[K:Q]) > 1+B'/delta0 and use L=K Q(zeta_ell+zeta_ell^{-1}). Its relative degree m exceeds 1+B'/delta0. Every real embedding of K has m real extensions; complex ones are paired by conjugation. The different base-change inequality and cyclotomic discriminant bound give delta_L <= delta_K+log ell. The extension is fixed before the chunk length j grows. Distinguish one lift of each base embedding, compatibly with conjugation. At distinguished lifts prescribe the original matrix entry, elsewhere zero; the error tolerances are exp(-B'j) and exp(delta0 j), respectively. Their geometric mean is exp(eta j), where eta=((m-1)delta0-B')/m>0. Apply (R2) with I=O_L. The explicit sufficient condition is

$$
 j\ge \frac{2\delta_L+\log[L:\mathbf Q]}{\eta}.
 \tag{R4}
$$

Then the lifted entry is integral, approximates the original at each distinguished embedding, has mean exactly zero at each other embedding and there has absolute value at most exp(delta0 j). Entries of the bounded original matrices admit a finite set of possible lifts for fixed j. A prime ell can be chosen by search (or Bertrand's postulate for an explicit bound).

For the second moment in A6, round each distinct map entry independently, not each embedding independently. At a nondistinguished embedding, expand a contraction of the lifted maps with the small tensor. Distinct tuples of input indices of the lifted maps have at least one centered matrix entry present only once in the product with the conjugate of the other summand. Independence makes that cross expectation zero. The surviving diagonal terms are bounded by the squared Frobenius norm of the small tensor times the product of the entry-size second-moment bounds. Unlifted chunks are contracted first, with their ordinary norm bounds; the final sum uses Cauchy–Schwarz and the source's union bound. This is the randomization required by A6, including complex coefficients. The field trace is **unnormalized**: the one distinguished lift contributes the prescribed tensor once. Dividing by m here would change that target. The remaining nondistinguished contractions and finite-place divisibility errors still require A5/A6's actual tensor comparisons. R1–R4 independently discharge the small random integral lifting interface; they do not prove the height estimate alone.

## 2. Variable-degree horizontal packet proof (S08-P)

Sources: [IR60 §§2–5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/62-fourier-towers.md), [IR67 §§2–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/69-mean-height.md), [W normal form and packets](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L2385-L2522), [S07-U §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/tower-transport.md#1-local-transport-interface-including-its-tolerance-dependence). We keep the original W packet section, common projection pi, small and Carnot weights, and ordinary normal form. All degrees, apertures and finite masks may vary; all are fixed before the split certificate prime p. This proof checks the extra local lemma, not W's entire polarization and decoder.

Let s>=2, P=p^{s-1}, W_0=binom(s+2,3), L_0=4s^2. In a contiguous block of w+1 rows, 2<=w<=s, use the group (x,F)(y,J)=(x+y,F(T+y)+J(T)) with deg F<w, and

$$
 g_Q(X)=(aX,[a^{w-1}Q(X+T/a)]_{<w}),\qquad \deg Q\le D.
$$

Here a is an integer and the formula is polynomial after expansion. Subtract the truncated expansion after shifting T by aV from the new full expansion truncated at T-degree w-1. Thus the top-row T^j coefficient in g_Q(X)^{-1}g_Q(X+V) is

$$
 a^{w-1-j}\sum_{h\ge w}[U^h]Q(X+U)\binom hj V^{h-j}.
$$

The lower translation block has step-k entries divisible by V^k as well. If V has zero Witt base, V^k belongs to I_k, by the pure-slot product rule. Consequently the difference belongs to W's normal-form subgroup H and N(g_Q(X)) depends only on the base, including over nonreduced algebras.

For a packet basis functional v_I(t) at g_Q([t]), the weight bound gives ordinary degree at most D L_0 qP. At a variable increment u around x write

$$
 g_Q([x+u])=g_Q([x])d(u)h_u,\quad
 d(u)=g_Q([x])^{-1}g_Q([x]+[u]),\quad h_u\in H .
$$

Crucially one must not assume [x+u]=[x]+[u]. The carry has zero base and the preceding step divisibility puts it in H. In N(g_Q([x+u]) Delta), move h_u to the right by conjugating Delta. Each slot j of d(u) off the identity has u-order >=p^j, by weighted Witt addition and multiplication. Each slot of the conjugated increment has small weight >=p^j, assigning weight one to u, by the full-increment/conjugation assertion of W Lemma 6.2. Extracting u^h Delta^I therefore uses only the full-increment coefficients of weight <=h+|I|, and hence lies in the packet at x enlarged by h/(qP). This applies to any constant linear combination of v_I.

For a prime-field node t_0, extend such a functional v by

$$
 W_v(Z)=\sum_{j\ge0}[t^{jP+P-1}]\big((t-t_0)^{P-1}v(t)\big) Z^j.
$$

It has degree <=D L_0 q. Extraction of residue P-1 commutes with shifts by x in F_p: decompose a polynomial uniquely as sum_{h<P} t^h f_h(t^P), use (t+x)^P=t^P+x and note that only h=P-1 contributes to this residue. In the coordinate centered at t_0 it follows that W_v(t_0)=v(t_0). At another node x, its jet coefficient of order h is a linear combination of the ordinary Taylor coefficients of v at x through (h+1)P-1. In particular with nu=floor(alpha q), the first nu coefficients belong to the packet with aperture a_0+alpha. Nonzero scalar rescaling of a node's local coordinate preserves this fact.

Assume 0<alpha<=1/4, 2W_0 alpha/a_0<=1, q alpha>=2W_0+2. Use two lists of M nodes, each separately distinct after reduction, with M>=2D L_0/alpha^2. Reserve R=ceil(D L_0 q/nu) input nodes. Since nu>=alpha q/2, R/M<=alpha+1/M<=2alpha. On the other M-R nodes use Hermite cardinal polynomials for each jet, multiplied by W_v for each packet basis vector at the corresponding node. Their degrees are <(M-R)nu+D L_0 q<=Mnu. The retained input jets give a triangular independence proof: on a node the first nonzero scalar jet multiplies the prescribed basis vector, and all other retained nodes vanish. We obtain (M-R)nu b independent lists, b=packet dimension at a_0, with jets at *both* node lists in the enlarged packets. Intersect with the two original packet direct sums; the loss of dimension is at most twice Mnu times the difference of the enlarged and original packet dimensions. The dimension ratio in W Lemma 6.2 is at most (1+(alpha+W_0/q)/a_0)^{W_0}. Using W_0/q<=alpha/2 and 2W_0 alpha/a_0<=1, the normalized loss is bounded by

$$
 (2+8W_0/a_0)\alpha. \tag{P1}
$$

Use the common splitting projection: the intersection dimension is exactly the kernel dimension of the discrepancy in V, since the output coordinates are forced by pi. This proves the claimed discrepancy rank, not merely a bound on each packet separately. It holds in either direction and for common left translates. D appears in the node count, **not** in the leakage constant. With D=4sr and M least appropriate power of two this establishes S07-U's nonlinear jet/packet input uniformly, including arbitrary finite nonstandard dimensions once encoded.

## 3. Denominators, actual coefficient trace, and helper correction (S08-D)

**Nonintegral field generators.** In IR67, for K'=K(theta) of degree r>=2 and Z=1+log(2[K':Q])+delta_{K'}+r h(theta), use the explicit ordinary covering radius from R1. For the degree <2r relation, count coefficient lists of radius M>=2C, at least (M/(2C))^{2[K':Q]}. At each embedding the value is bounded by 2r M max(1,|theta|)^{2r-1}; the possible fractional-ideal cosets cost at most N(denominator ideal)^{2r-1}. In each coset points are separated by norm >=1. Volume packing and the height formula give at most (5r M)^{[K':Q]} exp((2r-1)[K':Q]h(theta)) distinct values. Taking M=64r C^2 exp(2rh(theta)) forces a nonzero difference polynomial f; deg f<2r excludes a double zero at theta. The relative divided difference b=f/(X-theta) is integral by multiplicativity of local Gauss norms. Synthetic division from the leading end if |theta|<=1, and from the constant end otherwise, gives coefficient house <=2r times that of f. Thus h(f'(theta))=O(Z) by the ordinary evaluation height inequality, even if its house is large.

For u in K' and any k>=0, weighted Minkowski on den(u)^k, with radii exp(kh(u)) max(1,|sigma u|)^{-k}, gives a nonzero z such that all zu^j, 0<=j<=k, are integral of log house <=kh(u)+delta_{K'}/2. The product of these radii is exactly the ideal norm; if desired an arbitrarily small extra factor followed by a lattice compactness limit gives the closed-body bound. For tau=f'(theta), k=2s-1, the coefficientwise relative trace

$$
 H_v(X)=\operatorname{Tr}_{K'/K}\left[zv\,b(X)^s
   \sum_{j=0}^{s-1}(-1)^j\binom{s+j-1}{j}
       \tau^{s-1-j}(b(X)-\tau)^j\right]
$$

is integral and has degree <=4sr, log house <=h_square(v)+O_s(Z). At the identity embedding the truncated inverse gives H_v(theta+T)=z tau^{2s-1} v mod T^s; all the other relative conjugates vanish to order s because their divided differences still have a factor X-theta. The nonzero common multiplier lambda=z tau^{2s-1} has log house O_s(Z). These are actual trace and multiplier bounds; no bound on a power basis or the other coefficients of the relative minimal polynomial was presumed.

**Fourier matrix.** With N=Mnu and all Mth roots of unity present in the old field, let Phi be the samples [V^h]f(omega(1+V)), 0<=h<nu. Its forward matrix has entries omega^j binom(j,h). To invert write f=sum_{b<M} X^b f_b(X^M), deg f_b<nu. Fourier inversion gives A_b(V)=(1+V)^b f_b((1+V)^M) modulo V^nu, where the coefficients of A_b are averages of the samples against omega^{-b}. Then

$$
 f_b(1+Z)=(1+Z)^{-b/M} A_b((1+Z)^{1/M}-1)\bmod Z^\nu .
$$

The coefficient sending V^h to Z^k is sum_{j=0}^h (-1)^{h-j} binom(h,j) binom((j-b)/M,k). At primes not dividing M the last binomial is integral, by continuity from integer values in Z_l. At primes dividing M its denominator valuation is <=k v_l(M)+v_l(k!)<=2k v_l(M). Including the Fourier factor 1/M, all denominators divide M^{2nu-1}; shifts back from f_b(1+Z) to f_b(X) are integral. The generalized binomial numerator bound by a rising factorial with initial argument <=nu+1 gives an exponential O(nu) logarithmic bound. Forward coefficients are bounded by (eM)^nu using binom(Mnu,h); the remaining shifts, sums and row counts give O(nu log(2M)). Apply the preceding Minkowski clearing to u=theta,k=N-1. The single nonzero scalar z_N clears both directed diagonal sequences theta^j and theta^{N-1-j}. Consequently both z_N Phi diag(theta^j) Phi^{-1} and the reverse directed version have joint row height

$$
 O(\nu\log(2M)+M\nu h(\theta)+\delta_{K'}). \tag{D1}
$$

For M a power of two their only denominators are supported at 2; no dependence on nu! at odd primes. The reverse directed matrix composes with the forward to a scalar (not necessarily a unit at simulation places). It is invertible over the field and at sufficiently large certificate primes; no inverse of that scalar is used at simulation places.

**Ordinary cardinal polynomial denominators.** For integer nodes i=0,...,m-1 (m>=2), multiplicity nu>=1, set F_i(X)=prod_{j!=i}((X-j)/(i-j))^nu and

$$
 C_{i,h}(X)=(X-i)^h F_i(X)
   \sum_{0\le k<\nu-h}[Z^k]F_i(i+Z)^{-1}(X-i)^k.
$$

These have degree <mnu and exactly the required Hermite jets. The denominator of F_i divides ((m-1)!)^nu, since prod_{j!=i}|i-j|=i!(m-1-i)!. The degree-k coefficients in the inverse Taylor expansion have denominator dividing ((m-1)!)^k, by expansion of the individual (1+Z/(i-j))^{-nu}. Thus all cardinal polynomials have a common denominator ((m-1)!)^{2nu-1}, also before specializing the translation parameter in R_t=Phi shift_t Phi^{-1}. Substitution t/ lambda followed by multiplication by lambda^{mnu-1} clears all powers of that denominator parameter for any nonzero integral lambda. It is integral at every prime above a rational prime >m, whether or not lambda is a local unit. The coefficient sums of the inverse expansions are bounded using binom((m-1)nu+k-1,k)<=2^{mnu}; the other products, shifts, and sample expansions cost exp(O(mnu log(2m))). Hence the joint row-height bound is

$$
 O(m\nu(\log(2m)+h_\square(\lambda)+\max h_\square(t))). \tag{D2}
$$

Constants in D1–D2 are absolute; in the tower their conversion to O_s(q L/alpha) uses Mnu<=C_s r q/alpha, mnu<=C_s q/alpha and the stated local scale condition U2.

**Taylor correction.** Independently checked [V Lemma 4.2, lines 1751–1868](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L1751-L1868). On the ordinary unscaled ring, let t0-t be divisible by the simulation prime ell. Choose integral coefficients c_u congruent to (t0-t)^u modulo ell^{b_sim}, with c_0=1, and truncate sum c_u[Z^u]R_{t+Z} at u<b_sim. At ell, all omitted terms are divisible by ell^{b_sim}; D2 ensures integrality at every other simulation prime >m. In monomial coordinates it is unitriangular, since only u=0 contributes to the leading monomial. The identity [U^h Z^u]f(j+t+U+Z)=binom(h+u,u)[U^{h+u}]f(j+t+U) shows that outside the last b_sim rows of each node the corrected discrepancy lies in the old row span: all repeated output sections within a node coincide. The extra rank <=m b_sim dim V, hence the extra normalized loss <=C_dim b_sim/nu. This argument works over number fields with the integral congruences and representative bounds of IR79b/S07-U. It does not assert a global permutation repair without the required literal equal-fiber and common-index construction.

## 4. Adaptive schedule audit

Read [S07-T](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/controlled-towers.md), [S07-U](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/tower-transport.md), [S07-F](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d39ac0a589535681dd117daefca7a4d997e4a9c/research/all-degree-vojta/tower-field-classes.md), and [CP085-T](../research/all-degree-vojta/CP085-local-adaptive-tower-cost.md). The following accounting is independently checked conditional on the ordinary whole-box moves and their shared indexing from IR60/67 (a fresh full ring-change simulation has not been implemented).

Let e_i=1+log(2[L_i:Q])+delta_i, E=e_l, B_c=1+log(2+l)+log(2+r_*), and G_loc=(sqrt E+sum_i sqrt(e_i+B_c+r_i h(theta_i)))^2. Put D0=U^4 B, c=exp(-D0), Z_i=e_i+B_c+D0+r_i h(theta_i), and S'=sqrt(E+D0)+sum sqrt Z_i. With alpha_i=c/4 (1/(1+l)+sqrt(Z_i)/S'),

$$
 \sum_i\alpha_i\le c/2,\quad \alpha_i\ge c/(4(1+l)),\quad
 \sum_i Z_i/\alpha_i\le4(S')^2/c
 \le4(1+D0)\mathcal G_{\rm loc}/c .
$$

No final-E multiplier is necessary on early steps. The power-of-two node field has log order O_s(B_c+D0) by the aperture floor and M<=C_s r/alpha_i^2; its addition to every local e_i has the same bound, by degree and different. At startup, when a_start<b, a_start=2 ceil(log_2(C_node b/c^2))+6 guarantees C_node (b/(ac^2))2^{a/2}<=2^a for every a>=a_start. Thus accelerated jumps a to min(b,floor(3a/2)) can use old roots. The startup sum of sqrt(a/b) is bounded by a geometric series and the sum of sqrt(ab) is O(b), so it does not incur b^2 on a later expensive step. For ordinary excursions with aperture exp(-c2 L)+alpha_i sqrt(L/L_peak,i), on a geometric scale grid sum L/aperture<=O_s(L_peak,i/alpha_i); sum aperture<=O_s(exp(-c2 L_base,0)+alpha_i). Base scales increasing with e_i ensure the ordinary move is used only in its actual field. Since the initial scale contains D0+log(2+l), the additional l exp(-c2 L_base,0) term is <=c with a sufficiently large fixed scale factor. This is essential when l is unlimited. At each field change its single ordinary reverse step returns to the peak in the new field; then return to the new baseline. It is not necessary to descend all the way to the old baseline. Empty and trivial steps fit these estimates. Consequently the common transport and its translated reverse obey CP085-T's cost bound q G_loc exp(B^2/2) and tiny leakage, with D0=o(B^2) and the displayed standard constants. The final field is unscaled.

In the two-scale proof all exp(c'X)=o(A_+) and G_loc A_+^{c'}=o(H) for every fixed c'>0 pay these bounds, including local generator costs. The final choice of T can enforce q alpha>=2W_0+2 and all floor conditions; no upper bound on T is imposed by these local estimates. Ordinary node counts and all finitely many cleared scalars are fixed before the split certificate prime. Distinguish the common initial quotient from later per-label leakage. Using P1 and D1/D2, a uniform proof of the additional *interpolation* estimates need not assume a fixed relative degree, fixed tolerance or integral theta. The remaining ring-wide matching, buffered helper insertion, simultaneous polarization and two-rank decoder conditions are still the explicit intermediate statements of the existing transfer chain.

S07-F's cyclic normalization uses the relative ramification support bound R_c<=2 delta_relative, weighted Minkowski representatives and the digit-factor identity; the relative normal closure construction uses the primitive group order bound and normalized permutation conductor comparison, not the degree of the absolute Galois closure. Checked the algebra and telescoping scope of those deductions and of bounded-index nilpotent quotient (F9–F12), including the use of motion of elements *outside* the quotient kernel. These field results remain on their stated classical group/order/conductor inputs; no independent classification computation. On A258's actual fixed-S 2-primary subfield towers this supports the conditional O_S(R^3) effective field cost, not the independent original marked degree.

## 5. ACH A.1(1)–(3): source-pinned proof audit

All source references below are at openai/math 0a7d702ba75db81ba09de7600adeefcd637588c1. Read the actual [ACH theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L425) and proof [A2–A9](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L504-L1906), rather than only the statement file. This is an inference/dependency audit, not a reconstruction of every imported spectral result.

* **A2 (504–834).** Blocked comparison is essential. For transitivity choose the outer comparison first, then the inner precision and prescribed seed partition; this bounds denominator and norm losses with bounded block sizes. The direct-sum step groups words by multiplicities; small groups use exact finite restrictions and large groups the comparison at their respective powers. Rational descent uses the integral coordinates of an integral basis with 1 included, and bounded block heights. Strict spectral separation and saturation of the preordered semiring invoke the Strassen/Wigderson–Zuiddam comparison. The midpoint insertion contracts equal target wire bundles and replaces the supply by capacity ceil((u+v)/2)>=min(u,v); it preserves the block restriction. The compactness/minimal homogeneous modular plane is chosen here, **before** the local norm parameter. This is the source of the same H for every lambda. Neither arbitrary regrouping of tensor powers nor separate spectral points for each tested tensor suffice.
* **A3–A5 (836–1301).** The norm-small and geometrically small decompositions have different duties. Unit normalization and rational plane approximation precede the grid scale. A4 uses the line scaffold and the microscopic Jensen/ultralimit argument in the CAT(0) spectral extension to bound grid error; A5 separates a neighborhood of the selected plane spectrum, then uses Gordan's lemma for the finite integral cone of boundary types. These require the actual modular/ordinary spectral comparison, the convexity and barycentric results, not just a scalar rank bound.
* **A6 (1302–1501).** S08-R proves its randomized integral lifting interface with explicit bounds. Nonidentity archimedean contributions are controlled by the norm-small terms and centered second moments, while local high errors use integrality. The single distinguished lift is kept once by the unnormalized trace. Chinese remaindering combines the divisibility conditions before the real approximation. Do not replace the field trace by a normalized integral retraction. The source's separation of fixed extension/chunks and growing tensor power is retained.
* **A7 (1503–1653).** The local envelope begins with the geometric functional plus lambda log local norm, takes a subadditive regularization, and groups types (subexponentially many classes of identical multiplicity vectors for fixed summand list) before taking tensor powers. The archimedean Frobenius norm/finite maximum norm are those of the theorem.
* **A8 (1655–1839).** Independent signs/flips and the unsigned finite abelian-code cut formula are used in parity-check removal. The sweep has a uniquely determined code state at each crossing; the entropy bookkeeping is tied to actual cut ranks, not to an arbitrary signed tensor. Additivity and the simultaneous product tests give one law on local functionals for the fixed lambda. Omitting nonnegative gaps preserves the required sign. The compactness step uses finite families of tests, with the functional common on those families before enlarging. It does not assert that one probability law works for all lambda.
* **A9 (1840–1906).** Completion, stationarity and plurisubharmonicity use the specified topology/regularization and local triangle bounds, with the same chosen H. This does not replace the independent H construction. A10's subsequent bridge is not needed to assert A.1(1)–(3) as used by W.

No concrete contradiction found in these proof interfaces. **Remaining foundational dependencies:** [Transfer, Proposition 3.1 and §5](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L619-L1310) and its cited ordinary Euclidean spectral geometry. In particular the existence of modular Euclidean flats (Theorem 5.8, source near 1279) is not an immediate corollary of the modular order: its proof uses the wire lower bounds, then the long cube-exclusion, compression and controller contradiction in later sections. The rank-monotonicity and two-error order arguments near 938–1100 and segment insertion near 1144–1310 were inspected. The full modular-flat construction, and the full proof of the Gaussian cut formula [Transfer A.1, near 7023](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7023-L7041), were not independently reconstructed. These are concrete high-priority inherited assumptions, along with ordinary CAT(0) spectral extension/convexity and the cited barycentric facts. We cannot promote ACH A.1 to independently proved without these. The new rounding lemma removes reliance on a qualitative unit-lattice approximation in just A6.

## 6. W/V and the proof-search boundary

[IR79a](../research/independent/81a-transfer-models.md) explicitly admits only intermediate matrix, finite packet/derivative and geometric statements, not final Diophantine inequalities. In W §§5–7 the finite pure-slot normal form, full increment and dimension assertions (source 2385–2522) have the weights needed in P1. The polarization, matrix assembly and robust decoder of W/IR53 remain required on actual probes. W §§9–10 must apply ACH A.1 over the fixed coefficient field before sending split certificate primes to infinity, with the local degrees and norm normalizations retained. That last-prime order survives S07.

For V distinguish the actual [matrix exclusion/rectangle proof §§5.1–5.5](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2158-L2786) from the sufficient thresholds of its original rational transport [lines 2788–2852](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L2788-L2852). S07-U3 uses K=ceil(exp(B^3)), not k>2^{B^4}, and H_obs>exp(10000X), not necessarily H>2^{X^2}. **It is invalid to justify the new schedule by the original full numerical transport threshold.** IR79a (A1) instead invokes the original rectangle proof *on the already constructed matrices*, with explicit independent constants and signed error/word estimates. Checked this distinction and the numerical interfaces of IR79a §2: the stated polynomial bounds for w,s_A,c_0^{-1},t^{-1},e_gap^{-1},L_c are absorbed by B>R_*^{1000}; the two Euclidean correction sizes are absorbed using h>=H_obs^2, log(rD)<=exp(-500X)h, m_*=ceil(exp(100X)) and log N=O(X). A1's final shared-position price/activation argument with normalized field place weights and the full enlarged stack has not been reproduced end to end here. Its uniform finite formulation must remain an explicit hypothesis, not a citation to V's stronger original thresholds. This is a scope guardrail, not a claimed counterexample to IR79a.

Inspected the actual V intermediate geometry: [derivative-ideal identity 3383–3549](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L3383-L3549), [substitution/symbol 6432–6537](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6432-L6537), [canonical-twist argument 6632–6752](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L6632-L6752), [multicone Koszul lift 8299–8417](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8299-L8417), and [retraction/truncation 8489–8604](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L8489-L8604). The geometric input of IR79a §4 is not supplied by the canonical twist alone: it also uses the lift, rational chart and truncation correction. Source bounds are on weighted degrees, with large characteristic after the finite choices. In IR79a numerical tests (A2),(A3), positivity follows by the indicated finite cut/cohomology certificates and the explicitly supplied integer parameters; existence of a nonstandard suitable geometric resolution cannot be substituted for an externally constructed standard finite presentation. Still required: independent full geometric witness implication and its coded finite certificates, including the actual coordinate changes and auxiliary lift, not merely the canonical twist.

The [V proof-search logic, lines 795–942](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L795-L942) and IR79a §1 separate (i) ordinary mathematics establishing intermediate axioms, (ii) universally coded finite statements used internally in a counterexample model, (iii) reflection for a fixed restricted fragment and standard success formula, (iv) enumerating candidates and proof search. A finite list of ordinary arithmetic statements may be admitted in a fixed effective package, as in R79-B; alternatively enlarge the fixed Replacement level for their finite proofs. The new local bounds P1/D1/D2 have uniform constants and the right order of finite choices for this convention. That does not justify replacing an unspecified threshold in H by a standard one in a model: H-dependent scale inequalities must be supplied, and the only unrestricted threshold used in P1 is on the *last prime*. The proof-search theorem is conditional on the truth of the intermediate assertions and their actual finite recursive encoding. No verification of that encoding or execution of the search on a nontrivial variety was performed. No practical bound on running time.

## 7. Exact checks and status

Ran exact BigInt rational/polynomial checks in a JS isolate, using the same function stored in [checker](../computations/support/s08-uniform-interpolation.js) (reproduce: node computations/support/s08-uniform-interpolation.js). [Recorded output](../computations/support/s08-uniform-interpolation-output.txt):

- 200 cardinal polynomials, 2,700 exact ordinary Hermite jet identities, 1,800 cleared shifts with nonunit parameter allowed, and 1,300 Taylor correction row identities.
- 8,928 generalized-binomial Fourier denominator tests for powers of two, 34 finite-field residue-class extraction shift checks, and 512 rational aperture allocations.

These are finite regression checks, not a machine proof of P1/D1/R1 or any external theorem. R1–R4 are new ordinary mathematical deductions; P1 and D1/D2 derive the local input on named packet/weight assertions; helper repair and whole-ring assembly still require their indexed constructions. The scope of conditional S07-T and CP085-T is strengthened, but not made unconditional. S-Alex attribution stays separate. CP085-M's horizontal sampler and A255/A256 arithmetic were deferred to avoid duplicating Main/A while doing the highest-priority foundational task; CP085-S arithmetic metric interface was not reaudited this session.

**Next steps:** (1) Main may integrate the standalone weighted rounding lemma and uniform local denominator/packet proofs; keep ACH and the transfer conditional. (2) Support next should audit the modular-flat proof (Transfer §§6–16) and Gaussian cut formula, then independently reconstruct A1's full matrix exclusion with its normalized place weights, checking the activation/shared-position inequality before claiming a complete external-chain review. (3) On the controlled tower line, instantiate the finite shared-index ring-change and helper-repair verification on explicit small nonintegral generators; do not invoke a normalized inverse to the cleared scalar at simulation primes. (4) For proof search, make the fixed intermediate-axiom encoder and finite trace verifier concrete only after the remaining mathematical inputs have been checked. General polylogarithmic field loss, higher supported comparison, independent arithmetic degree and the original scalar bits remain open.
