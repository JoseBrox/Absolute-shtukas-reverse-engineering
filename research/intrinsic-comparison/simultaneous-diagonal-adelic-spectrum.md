# CP095-D1–4 — exact simultaneous adelic restriction on native shared-label diagonal tensors

F0.7b / D-014. Main 14 December 2026, baseline 5424fb5f2cf12c26c53321631d9df8d22c049423, scope #39 comment 7710693768. This theorem concerns an actual subcategory of ordinary free native arithmetic relations, not arbitrary marked/derived or nonaligned tensor geometry. It upgrades the finite-only CRT diagonal comparison of T28 and the one example of a real coupling obstruction, and uses the actual independent-site budget convention of T27. The bounded-adjacency argument is related to CP092-R's ideal routing; here it gives a uniform covering bound for the full relation kernel, not just a scalar Bezout construction. No external general ATG/ACH comparison theorem or desired Diophantine inequality is assumed.

## D1. Actual objects and finite necessary counts

Fix a number field K, O=O_K, number of sites s>=2, and nonempty lists x=(x_1,...,x_d), y=(y_1,...,y_e) of nonzero elements of O. The actual tensor D(x)=sum_j x_j e_j^{tensor s} has at each site the ordinary free arithmetic module O^d with the specified standard orthogonal unit metric at every embedding. The same holds for D(y). These are genuine rank-one arithmetic relations and matching block sums; in particular over Q the lists can be made out of actual constant-input trace relations (trace of multiplication by 1 on an actual finite root-group order), including tensor products of those relations. The theorem does not assign unit metrics to unrelated Hodge objects or to their quotient lines. They are trivial-grade free root coefficients on any of the fixed finite root stacks of CP086-G, so the constructed base maps give genuine graded maps on this subcategory.

At exponent n>=1 use actual grouped tensor powers. A word of source type t=(t_j) with nonnegative counts summing to n has coefficient X_t=prod_j x_j^{t_j} and multiplicity M_t=n!/prod t_j!. Define Y_u,N_u similarly for target types u. Distinct types may have identical coefficients; their labels remain distinct. Let T and U be the numbers of source and target types, respectively (T<= (n+1)^d, U<= (n+1)^e).

Prescribe h>=1 source copies, integral nonzero denominator ideals I_i at each site (entries of the factor map may belong to J_i=I_i^{-1}), and real bounds B_{i,sigma}>=1 on the true operator norms at each embedding, conjugation compatible. This is the actual map from the source line-ideal twist I_i to the target, with the original generic metrics; no arbitrary factorization of a chosen scalar into site resources. Put J=prod_i J_i, A_v=sum_i v(I_i) with integer normalized valuation v, and B_sigma=prod_i B_{i,sigma}. Fix an actual nonzero scalar alpha in K for the output and write z_u=alpha Y_u. We allow alpha=1, including a target that must be realized exactly.

**Necessary count tests.** For every target type u, at every finite place v and every embedding sigma, respectively,
$$
\begin{split}
 h\sum_{t:\ v(X_t)\le v(z_u)+A_v} M_t&\ \ge N_u,\\
 h\sum_{t:\ |\sigma X_t|\,B_\sigma\ge|\sigma z_u|} M_t&\ \ge N_u. \tag{D1}
\end{split}
$$
Indeed flatten across any nontrivial cut. Over the local DVR multiply each site map by the prescribed local uniformizer power to clear it; the grouped maps are integral, and the target flattening has coefficients pi^{A_v}z_u up to a common unit. Smith singular values cannot increase under left/right integral maps. This follows, for example, by counting the generators of the image after reduction at each precision, as in CP094-F2: submodules of a k-generated module over a principal local artinian ring are k-generated at most. At infinity use the ordinary singular-value bound for left/right multiplication by operators, and the Hilbert tensor metric on grouped sites. Both flattenings are diagonal (rectangular with extra zero rows/columns), with the indicated coefficients on the diagonal; copies repeat the singular values. This proves (D1), also for arbitrary nonaligned factor maps. Nothing in the necessary test requires using coordinate selections.

We now prove **sufficiency up to polynomial overhead**: under (D1) one global exact restriction to alpha D(y)^{tensor n} exists, using at most C h T U copies, the identical denominator ideals I_i (no additional finite clearing), and operator norms at each site and embedding at most C sqrt(T) B_{i,sigma}. The constant C depends on the fixed field, s and source list only, not n, alpha, h, denominator ideals or B. Consequently the discrepancy between necessary and sufficient logarithmic resources is O_{K,x,y,s}(log(n+1)), even when the denominator ideals grow exponentially. We give the construction, including simultaneous arithmetic and metric choices.

## D2. Connected multiplicity types and bounded kernel rounding

For a fixed target type u put
$$
 \mathcal A=\{t:\ h T M_t\ge N_u\}.
$$
Each finite test in (D1) supplies at least one t in A with its stated inequality, since at most T types contribute to the count. The same is true of each infinite test. We allow hT copies for this target type, so each t in A has at least N_u distinct source positions available, sufficient to serve every one of its target labels. No simultaneous matching across different target types is needed; assign them separate groups of copies, of which there are only polynomially many. This is a genuine copy resource, not new independent site labels.

The graph on A has edges between types differing by moving one count from one letter to another. It is connected, and has maximum degree d(d-1). Proof: if some two counts differ by >=2, moving one from the larger to the smaller increases M_t by the ratio of the larger to the smaller plus one. Thus one can walk within A to a balanced type (all counts differ by at most one). All balanced types have the same maximum multinomial count and connect by swapping which counts receive the extra one. The singleton/one-letter case has the same conclusion. This elementary connectedness is special to a single multiplicity superlevel; we do not assume arbitrary intersections of weighted constraints are connected.

Write x_t=X_t for t in A and z=z_u. The finite witnesses imply
$$
 z\in\sum_{t\in\mathcal A} x_t J .
$$
Indeed the ideal on the right has at each finite prime valuation min_t v(x_t)-A_v, and there is a t with this <=v(z). Dedekind ideal membership is characterized by those valuations. Hence some global vector c^0 with entries in J satisfies sum x_t c^0_t=z. Its size may be arbitrarily large; we will not charge that initial vector as a final map or assume a bounded Bezout algorithm.

Let K_R=K tensor_Q R with the standard real/complex place decomposition; conjugate embeddings are paired. At each infinite place choose a t maximizing |sigma x_t| and choose the continuous coefficient vector c^* so that its only nonzero entry there is sigma z/sigma x_t at that index. Make the conjugate choices together. The infinite tests give |sigma c^*_t|<=B_sigma for every t, and sum x_t c^*_t=z in K_R. This alone is not a rational map.

Choose any spanning tree of the connected graph A. On an edge p->t moving one count from letter v to letter w, x_t x_v = x_p x_w. The vector
$$
 \xi_{pt}=x_w e_p-x_v e_t
$$
has entries in O, bounded in all embeddings independently of n, and lies in the kernel of (x_t)_t. These T'-1 vectors (T'=|A|) are a K-basis of the kernel: independence follows by successively removing a leaf, and rank of the row is one. Hence they also span the real kernel over K_R. Express c^*-c^0 as sum ξ_e u_e with u_e in K_R. Round each u_e independently to an element q_e in O using any fixed Minkowski lattice fundamental parallelepiped, so at every place |sigma(q_e-u_e)|<=C_K. This rounding has no dependence on the (possibly huge) original c^0. Set
$$
 c=c^0+\sum_e \xi_e q_e.
$$
Since O⊂J, c has entries in J, and it solves the original equation exactly. At each coordinate only incident edges contribute rounding error, so
$$
 |\sigma c_t|\le B_\sigma+C_K\,d(d-1)\max_{j,\tau}|\tau x_j| \ \le C_{K,x} B_\sigma . \tag{D2}
$$
Here B_sigma>=1. The proof holds simultaneously at every embedding, including when the maximizing indices differ, and every prime; no independent primewise or archimedean map is asserted to be global. The kernel spanning tree (not a sequence of potentially badly conditioned global Bezout computations) is the decisive uniform estimate. It needs fixed source letter values. If field or source values vary, their actual constants must be charged.

## D3. Distribute the coefficients with the prescribed finite ideals and real budgets

We need an actual product of s independent-site maps, not a single coefficient in the product denominator ideal. The following elementary fixed-field factorization lemma supplies this step.

**Lemma.** Let J_i be nonzero fractional ideals containing O, let B_{i,sigma}>=1 be conjugation-compatible, and let c∈prod J_i satisfy |sigma c|<=C_0 prod B_{i,sigma} for all sigma. There is a decomposition into at most C_1 terms
$$
 c=\sum_{l=1}^{C_1}\prod_{i=1}^{s} c_{i,l},\qquad
 c_{i,l}\in J_i,\qquad |\sigma c_{i,l}|\le C_2 B_{i,sigma},
 \tag{D3}
$$
where C_1,C_2 depend only on K,s,C_0. In particular a scalar is not assumed to be a single product of elements in the specified ideals.

Proof, first all J_i=O. For i<s use Minkowski rounding to choose d_i∈O approximating a compatible vector of positive magnitudes C' B_{i,sigma}, with C' fixed large enough that B_{i,sigma}<=|sigma d_i|<=C'' B_{i,sigma}. For real places use the positive real vector; for each complex pair use identical positive real values. Round c/d_1 to q_1∈O. The remainder r_1=c-d_1 q_1 satisfies |sigma r_1|<=C_K |sigma d_1|. The quotient satisfies |sigma q_1|<=C_0 prod_{i>1} B_{i,sigma}+C_K. Repeat with d_2 and so on. Because all budgets >=1, the quotient bounds remain at most a fixed constant times the product of the remaining budgets. We obtain c=r_1+d_1 r_2+...+(prod_{i<s}d_i)q_{s-1}. This is a sum of s products with the required individual bounds: use unit factors in the unused sites. No fractional scalar division in the final maps.

For general J_i, choose once fixed fractional ideal class representatives L from the finite class group of O. Write J_i=a_i L_i. By Dirichlet's unit theorem, multiply a_i by a unit so that its absolute values are all within fixed positive factors of (N(J_i)/N(L_i))^{1/[K:Q]}. This is the usual lattice in the weighted zero-sum real logarithmic hyperplane, exactly the fixed-field balancing fact of CP092-R R2. Since J_i contains O, N(J_i)<=1, so |sigma a_i| is bounded above by a field constant. It is not assumed bounded below independently of J_i. Put c'=c/prod a_i, and use adjusted budgets B'_{i,sigma}=max(1,B_{i,sigma}/|sigma a_i|). They satisfy the required lower bound and are at most a fixed factor times B_{i,sigma}/|sigma a_i|. Then c'∈prod L_i and |sigma c'|<=C_0 prod B'_{i,sigma}.

Choose a fixed positive integer d_0 such that d_0 O⊂L⊂d_0^{-1} O for every class representative. The finitely many classes of prod L_i modulo d_0^s O have fixed representatives r; each r admits a fixed finite sum of products of elements of the L_i by the definition of product ideal. These finitely many decompositions have uniform finite bounds. Write c'=r+d_0^s u, u∈O. By the case already proved, u admits a bounded length sum of products of integral coefficients with individual archimedean bounds C B'_{i,sigma}, since the subtraction of the fixed r and division by d_0^s preserve a constant times the product bound. Multiply each factor in the decomposition of u by d_0, add the fixed representative decomposition, and finally multiply factors by a_i. These belong to J_i and obey (D3), with constants uniform over the finitely many class choices. This uses class-group finiteness and unit balancing only over fixed K. There is no permanent field enlargement or assertion that ideals are principal. QED.

Apply the lemma to each coefficient c_t from (D2). At most C_1 terms per type are needed, all with the actual ideal membership. For each of these terms, use its own batch of hT copies (pad by zero for unused terms). At every site, send the N_u distinct allocated labels of type t to the corresponding target labels of type u by a coordinate map with its prescribed factor coefficient c_{i,l}; set unused coordinates to zero. The same label assignment at all s sites means a diagonal source term maps to exactly one matching target diagonal, with coefficient x_t times the product of its site coefficients. No off-diagonal terms are introduced. Sum over the actual types and factorization terms, then over target types on separate batches of copies. Every target coefficient is exactly z_u. Thus the restriction is an equality over K of actual tensors, with entries in the specified J_i at all finite places.

At each site, different target rows use disjoint sets of input positions. Each row has at most C_1 |A|<=C_1 T nonzero entries, each of absolute value <=C_2 B_{i,sigma}; its true Hilbert length is <=C_2 sqrt(C_1 T) B_{i,sigma}. Disjoint row supports make the operator norm the maximum row length, not an exponential sum over targets. Source copy count <=C_1 h T U. This proves the claimed finite sufficiency with identical ideal budgets. It does not claim optimal constants or exact finite h. In particular it avoids the generally false assertion that one common assignment of source labels works locally at every prime and every embedding.

## D4. Complete explicit asymptotic resource region on this domain

Set alpha=1 (or absorb a fixed alpha_0^{n} into the fixed target list). Fix a finite prime support V containing every prime dividing the coefficients of both lists. Prescribe nonnegative copy log rate rho, per-site base-ideal exponents a_{i,v} and per-site log norm rates b_{i,sigma} (conjugation compatible). At exponent n allow h=exp(n rho+o(n)), ideal exponents at most n a_{i,v}+o(n) at V (zero elsewhere), and norm at most exp(n b_{i,sigma}+o(n)). Require one actual global restriction to the exact target at every sufficiently large n, not approximate congruence. Put A_v=sum_i a_{i,v} and B_sigma=sum_i b_{i,sigma}; these are now rates, not the finite bounds of D1.

**Theorem.** The closed region of feasible rates is precisely the following explicit family of half-spaces, for all real t>=0:
$$
\begin{split}
 \log\sum_{j=1}^e e^{-t v(y_j)}
       &\le \rho+t A_v+\log\sum_{j=1}^d e^{-t v(x_j)}
                    &&(v\in V),\\
 \log\sum_{j=1}^e |\sigma y_j|^t
       &\le \rho+t B_\sigma+\log\sum_{j=1}^d|\sigma x_j|^t
                    &&(\sigma\mid\infty). \tag{D4}
\end{split}
$$
The t=0 inequality is the rank/copy condition. Primes outside V give the same condition. The sums are at their actual places: normalized finite valuations and log norm costs may equivalently be weighted by log N(v)/[K:Q] and the normalized complex multiplicities as usual. For trivial-grade lines on a fixed root chart a root-ideal denominator budget of a root-uniformizer units gives the integer base-denominator exponent floor(a/m); hence the asymptotic version in root units divides by the fixed m and charges its bounded rounding. We do not apply this to arbitrary site grades.

Necessity follows from the singular-value monotonicity used for D1, or its power-sum version; the powers have product multisets, h copies multiply the sums by h, and ideals and norms shift them by the specified factors. Taking n-th log rates gives D4. This direction covers arbitrary nonaligned maps.

For sufficiency we record the uniform type-count identity. For a finite real cost list w=(w_1,...,w_d) put
$$
 F_w(u)=\max\{H(P): \sum_j P_j w_j\le u\}
       =\inf_{t\ge0}\left(\log\sum_j e^{-t w_j}+tu\right)
       \quad(u\ge\min_j w_j).
$$
Use H(P)=-sum P_j log P_j, with 0 log 0=0. For infeasible u the value is minus infinity. This is elementary Gibbs entropy duality: the optimizing mean moves continuously from the uniform mean to the minimum as t increases, with the uniform distribution on the minimum letters at the limiting boundary. If all costs coincide, the feasible endpoint is immediate. The number of source words with total cost <=nu has log n F_w(u)+O_d(log(n+1)) uniformly for feasible u: upper by the polynomial number of types, lower by rounding the counts down at all but one minimum-cost letter, and assigning the remainder to that minimum letter. The constraint remains valid and the change in entropy is O_d(log(n+1)/n), also at boundary probabilities zero. This argument works for negative costs, which are needed for w_j=-log|sigma x_j|.

Let P be any target type distribution. By the Gibbs bound for the target and D4 for every t, its entropy is <=rho+F_w(mean target cost + budget rate), at each place separately. This statement includes feasibility of the source cost constraint: otherwise letting t→infinity contradicts the corresponding inequalities. Apply it at every target type P_n of exponent n. Choose actual I_i,n=prod_{v∈V} p_v^{ceil(n a_{i,v})} and norm budgets exp(n b_{i,sigma}). At finite places the ceilings only enlarge the admissible source counts. The uniform type lower bound and N_u<=exp(n H(P_n)) imply D1 simultaneously with h=ceil(exp(n rho))(n+1)^C for one fixed C. At infinity use the cost list -log|sigma x_j| with the same argument. The finite theorem D1–3 then constructs one exact global restriction at these rates, with polynomial extra copies and polynomial individual norm factors, unchanged ideal exponents. This is the required sufficiency.

Thus on this specified subsemiring the explicit ordinary **single-place power sums** suffice even for the full cost-sensitive global problem with independently prescribed site budgets. Each is a genuine additive/multiplicative monotone there by diagonal direct sums, tensor product, and actual local singular-value tests; the comparison theorem proves no missing mixed-place constraints for this particular relaxed rate region. This is not a classification of all homomorphisms on the full T27 semiring, nor a proof that these separate tests suffice for non-diagonal multipartite tensors. S15/T31 demonstrate why genuine non-cut tests are required on the latter.

For X=p⊕q and Y=1⊕pq (coprime integers 1<p<q), all finite power sums agree, so the finite-only rate zero comparison in T28 is recovered. At infinity and rho=0 the forward minimum aggregate positive real budget is log p: for t→infinity necessity uses the largest label; sufficiency follows from 1+(pq)^t <= p^t(p^t+q^t) for all t>=0. Reverse budget zero works since p^t+q^t<=1+(pq)^t. The new theorem generalizes this exact example to arbitrary fixed coefficient lists, fixed number field, nonprincipal denominator ideals and separately prescribed site budgets; it does not extend it to T34's non-diagonal composite Tate multiplication without an actual further construction. For example trace-diagonal relations with any prime-support profile now have a complete simultaneous finite-real asymptotic comparison, not merely independent local estimates.

## Verification and limits

[Exact checker](../../computations/CP-095/check.js) with [output](../../computations/CP-095/output.json), executed in the available ECMAScript isolate; reproduce with node computations/CP-095/check.js. Counts include 1,555 comparison instances, 11,204 target types, 121,006 actual adjacency and 121,006 syzygy identities, 132,210 coefficient bound and 132,210 principal-ideal distributed factorization controls. Lists include repeated coefficients, gcd not one, different prime restrictions, principal fractional ideals at multiple sites. Additionally exact Q(sqrt2) arithmetic verifies 550 simultaneous-embedding coefficient bounds: x=2+sqrt2, y=3−sqrt2 (norms 2,7), with the maximizing type different at the two embeddings. A potentially large integral Bezout solution is constructed by expanding a fixed identity to the (2n−1)-th power; bounded adjacent-type syzygy rounding gives exact integral coefficients at both embeddings. The script tests n<=22 in this quadratic example, and n<=5 in the integer comparison samples. It is not a test of the ideal class group or a varying-field effective constant; nonprincipal ideals in the theorem are handled by the proof of D3. No Lean kernel verification.

Direct inputs: CP086-G, CP092-R (fixed-field balanced ideal fact), CP094-F2 (finite diagonal count necessity), T27–28 and T34's actual costed arithmetic category, local diagonal tests and simultaneous norm/copy budget convention. D1–4 is an independent proof within that domain, not invocation of an external general spectrum theorem. Classical inputs are Dedekind ideal membership, Dirichlet's unit theorem/class finiteness, elementary Minkowski lattice rounding, Smith/singular-value monotonicity, and Gibbs/type counting. Prior work not a claim of novelty for those ingredients. Arbitrary real Hodge metric changes, generic-zero/derived relations, independent Frobenius/source marks, original positivity, and arbitrary-field uniformity remain open.
