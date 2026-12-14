# CP-T01 — Native Hopf correspondences, conductor spectrum and mixed-characteristic diagonal pressure

**T-001 / F0.7b-M, F0.7b-T; supporting G-Amp and finite-real comparison. Status: proved here by elementary arguments on the specified ordinary category; independent review pending.** Start main and T: 3fe39185e2eed1923e1a927bb6f2b238c837d42f; issue #39 claim [comment 7684929751](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/39#issuecomment-7684929751). Publication refresh main 073246d15940255343820180f8755412f06e6383 (CP089 optional tool, T-001 unchanged); T start unchanged. No main edits, self-approval or merge.

Direct inputs: A268, [CP-A51 native graded packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf655865f8ceed06d88e98b03589b40447acf38/checkpoints/CP-A51-native-graded-packet.md); [CP086-G](../research/intrinsic-comparison/graded-lattice-chains.md) G1–G6, [CP086-B](../research/intrinsic-comparison/balanced-comparisons.md), [CP088-T](../research/intrinsic-comparison/joint-lattice-pressure.md), S10 and Dyn-T for existing comparison distinctions. A268 supplies the actual compensated group scheme and perfect Cartier pairing, not the diagonalization theorem below. CP086-G supplies the root-stack coefficient/chain equivalence. We prove the new comparison arguments, without assuming any external ATG/ACH inequality, Vojta-type target, or absolute-base existence.

## T1. The native object and independent sites

Fix A=Z_p, N=p^n, n>=1, B=A[r]/(r^N-p), v(p)=1. Let t=p^d u_0 be an actual half-nome on a split local Tate chart, d>0, u_0 in A^*, q=t^2=p^D U, D=2d, U=u_0^2. The A268 actual finite flat group scheme H on the root chart has coordinate algebra

$$
C=\prod_{a=0}^{N-1} B[x_a]/(x_a^N-U^a),\qquad e_{a,j}=\delta_a x_a^j,\quad
\deg(e_{a,j})=-Daj\bmod N.
$$

The divisor stabilizer acts as r -> rg and x_a -> g^(-Da)x_a. The group law on components (a,b) is x_a x_b U^(-floor((a+b)/N)), with reduced top a+b mod N; its coproduct Delta is an actual graded arrow. The Weil pairing x_a^b/x_b^a is grade zero and perfect by the unit monomial permutation calculation in A268 (or by the faithfully flat unit-root splitting of U). Thus the finite free Hopf dual E=C^vee is isomorphic to C as graded Hopf algebras: bilinearity of the pairing gives the algebra map, and perfectness gives its inverse. In particular E has the displayed monic graded algebra presentation, not merely its generic point set. Its multiplication is the transpose of the actual coproduct Delta, not a freely chosen product.

For an integer k>=2 take the actual iterated coproduct, equivalently k-fold multiplication

$$
T_k(E)\in(E^\vee)^{\otimes_B k}\otimes_B E,\qquad
\mu_k(y_1,\ldots,y_k)=y_1\cdots y_k.
$$

There are k input sites (dual factors) and one output site, from the k independent variables of the group-law correspondence. The group scheme, divisor action, unit equations and top carries are part of the input. The relation is multilinear after applying the dualizable coefficient functor; no Euclidean placement, independent numerical gauges or auxiliary arrays are required. On the quotient root stack, every degree-zero B-linear factor map is an actual morphism of coefficient bundles by CP086-G. Allow independently chosen such maps, one on EACH site, and insist on the single tensor equality
$$
(f_1\otimes\cdots\otimes f_{k+1})T=\alpha S
\tag{T1.1}
$$
where alpha is a nonzero scalar in A for native maps. The scalar is charged, not inverted for free. These maps do not individually have to be Hopf homomorphisms; the tensor equation is the retained joint relation. This is a genuine restricted coefficient geometry, not yet the category of the marked F-gauges. All lower bounds below continue to hold for smaller admissible classes.

For comparison over a DVR O finite over a chosen chart B, allow all O-linear maps (forget the grading); normalize the extended valuation by v(p)=1, and charge c=v(alpha)>=0. Use the actual target diagonal D_s^(k+1)=sum_i b_i^(tensor(k+1)), i.e. the multiplication tensor of the split order O^s. This is also the dual group-law tensor of mu_s, with trivial divisor action when used natively. These are actual independent factor restrictions in the extended coefficient category. A diagonal of size zero is allowed as the vacuous lower bound. Composition adds scalar valuations, tensor products add valuations and multiply diagonal sizes, direct sums give the block tensor with independent block maps; to combine different scalars of valuations <=c one may multiply one map by their integral quotient to a common scalar of valuation c (in the value group). These assertions follow from the actual equalities, not a claimed Archimedean axiom or full Strassen spectrum.

Tensor amplification is forced here: after permuting factors, T_k(E)^(tensor m)=T_k(E^(tensor_B m)), the group-law tensor of H^m in Cartier dual coordinates. A direct sum of h identical tensors is the multiplication tensor of the product of h copies of E^(tensor m). In particular all these amplified objects remain actual free arithmetic coefficients. Refining only the root chart from N to lN by r=r'^l preserves the tensor, grades multiply by l, and normalized valuations remain the same; this is **not** the coefficient-level multiplication-by-p map or either original marked Frobenius.

**Marginal negative control.** Every single-site flattening is a split injection into the product of the other sites: for an input contraction this is multiplication by a variable with the other inputs set to 1; for the output contraction, dualize the split surjection mu_k, split by y -> y tensor 1 tensor ... tensor 1. The unit is graded. Thus all nonzero Smith exponents of all flattenings are zero, just as on the split diagonal of size rank(E)=N^2. The joint costs below cannot be read from these marginal profiles.

A native zero-clearing restriction of size N is obtained by keeping only e_{a,0} in all sites (the corresponding dual vectors on the k input sites): their product is the component idempotent, and products across components vanish. All these maps have degree zero. Hence the m-th power has diagonal restriction of size N^m without scalar clearing, even before a splitting extension.

## T2. Exact full-dimensional conductor theorem

Here is a general result (independently proved) for finite free commutative unital DVR orders L with generically etale algebra. Work over a DVR O over which the generic algebra is split, L_K=K^b, with primitive idempotents e_j and coordinate characters chi_j. The characters are integral on L, by integrality of finite algebras and normality of O; chi_j(1)=1 makes them primitive. Define the conductor exponents in the normalized valuation group by
$$
d_j=\min\{v(a):0\ne a\in O,\ ae_j\in L\},\qquad d_{\max}=\max_j d_j.
$$
They are the coordinate ideals of the conductor in O^b. All are >=0. The tensor is intrinsically
$$
T_k(L)=\sum_j \chi_j^{\otimes k}\otimes e_j
\tag{T2.1}
$$
over K. The rank-one lines in (T2.1) are forced by the relation, not a chosen basis of the integral lattice.

**Theorem T2.** For k>=2, the least scalar valuation for an integral independent-factor restriction T_k(L) -> alpha D_b^(k+1), with the same full dimension b and no extra copies, is exactly k d_max. More generally, an equal-dimensional scalar restriction from L to L' (both generically split) induces a single permutation sigma of primitive characters, with
$$
c\ \ge\ k(d_j(L)-d_{\sigma(j)}(L'))\qquad\text{for every }j .
\tag{T2.2}
$$
Consequently the conductor profile is a necessary joint comparison invariant. Under tensor product the profiles add pairwise, with multiplicities; under products of orders they concatenate. The maximum is additive under tensor product and takes the maximum under product of orders. These claims concern the full-dimensional cost; no completeness of (T2.2) or arbitrary rectangular comparison theorem is asserted.

**Proof.** Each factor map is invertible over K, because the target has full marginal ranks. The contraction space on any pair of legs of (T2.1) is precisely the span of the corresponding paired basis vectors. Its only nonzero rank-one lines are the individual paired lines (rank of a diagonal matrix is the number of its nonzero diagonal coordinates). Independent invertible maps carrying it to the target paired span must take these lines to paired lines, hence are monomial in the generic bases with a single common permutation, by using all pairs. This also covers b=1. Write their coefficients u_{i,j} on the k input character lines and u_{o,j} on the output idempotent line; product over i and o is alpha.

For a split diagonal target the row of the i-th input map evaluated on L^vee is phi -> u_{i,j} phi(e_j). Its integrality is equivalent to u_{i,j}e_j in L by finite free double duality. Hence v(u_{i,j})>=d_j. The output row is u_{o,j}chi_j; its integrality is equivalent to v(u_{o,j})>=0 by evaluation at 1. This proves necessity. For sufficiency choose a scalar a of valuation d_max, use phi -> (a phi(e_j))_j on each input, and x -> (chi_j(x))_j on the output. The tensor equality is exactly alpha=a^k; all maps are integral. For L' as target, the transpose of input map sends e'_{sigma(j)} to u_{i,j}e_j. Applying it to a minimal integral scalar multiple of e' proves v(u_{i,j})+d'_{sigma(j)}>=d_j. The output row chi'_{sigma(j)} composed with the output map is u_{o,j}chi_j, integral and primitive at 1, so v(u_{o,j})>=0 as before. Sum to obtain (T2.2). Finally, in arbitrary integral bases, the minimum valuation of the coefficients of e_j is -d_j; coefficients of e_j tensor e_l are products, so minima add. This proves all profile laws, and shows invariance under further extensions of DVRs with normalized valuation. QED.

**Application to actual Tate coefficients.** Take a finite splitting DVR O containing the chosen r, zeta_N and a root of U (hence all needed roots). This is an actual base extension of the chart, forgetting its stabilizer action. The field can be chosen independently of m and k for fixed N,U. Over O the component roots beta_{a,b} are units, and the primitive idempotent of each component monic algebra is
$$
e_{a,b}^{\rm prim}=\frac1N\sum_{j=0}^{N-1}\beta_{a,b}^{-j}e_{a,j}.
\tag{T2.3}
$$
This follows by evaluation at all roots (finite geometric sums). Every nonzero coefficient has valuation -n. All d_j=n, for all U and D, and tensor powers have d_j=nm. Thus **the exact scalar clearing valuation for a full-rank diagonal restriction of the amplified actual group-law tensor, after this base extension, is k n m**. In particular at three sites it is 2nm, even when A268's native Cartier pairing is perfect and all flattenings split integrally. The explicit diagonalization is by scaled interpolation on each input and evaluation on the output. It is not a cheap split-point replacement; the normalized lower bound is independent of the ramification of any larger splitting DVR. Without splitting the generic algebra there may be no full-dimensional restriction at ANY cost (T5). The optimal maps after splitting are not asserted to preserve the original divisor/Galois action.

## T3. Exact integral descent and the difference between two amplifications

Put E_m=E^(tensor_B m) with the actual grading, and L_m=(E_m)_0 (degree-zero invariant algebra). This is the ordinary coarse multiplication order, not a claim that ordinary tensor commutes with invariants or that its ordinary dual equals the coarse native dual. In the monomial basis on a tuple of top components a=(a_1,...,a_m), put
$$
s_{\mathbf a,\mathbf j}=(D\sum_i a_i j_i\bmod N)\in[0,N-1].
$$
Then the A-basis of L_m is r^s times the corresponding monomial. The ordinary multiplication on L_m is the actual restriction of mu_k to invariant elements. Its tensor uses the ordinary dual of L_m; its relation to the native dual and convolution is CP086-G (G4,G6). After scalar extension A -> O as in T2, L_m embeds into the native chart order E_m tensor_B O, with basis comparison diagonal r^s. This injectivity follows immediately in these bases.

For the primitive idempotent corresponding to a tuple (a,b), the coefficients relative to L_m have valuations -nm-s_{a,j}/N, by (T2.3) and tensoring. As j varies, the residues s range over exactly the subgroup of Z/N generated by D a_i (the domain of each j_i is all of Z/N). Thus the exact coarse conductor exponent of that idempotent is
$$
d_{\mathbf a,\mathbf b}(L_m)=nm+1-\frac{\gcd(N,D a_1,\ldots,D a_m)}N .
\tag{T3.1}
$$
The formula includes all-zero generators, with gcd=N. Put g=gcd(N,D). Maximize by choosing a_1=1. Applying T2 gives the exact full-dimensional clearing valuations on the splitting DVR:
$$
\begin{array}{ll}
\text{native chart E_m:}&knm,\\
\text{actual coarse L_m:}&knm+k(1-g/N),\\
\text{ordinary separate coarse power }(E_0)^{\otimes_A m}:&
knm+km(1-g/N).
\end{array}
\tag{T3.2}
$$
The last equality uses the profile tensor law, not a comparison of the two different orders for free. Formula T3.2 is a bounded carry penalty if one first amplifies natively and then descends, versus a linear carry penalty if one first forgets the full periodic chains. The wild interpolation penalty knm survives both. Root-chart refinement multiplies all residues and N by the same factor, leaving their ratios unchanged.

There is also a bounded comparison for **rectangular** restrictions, uniform in m. In the common O-space write M=E_m tensor_B O and L=L_m tensor_A O; choose a=r^(N-g), so aM subset L subset M, since each s<=N-g (a=1 when g=N). The restriction M^vee -> L^vee on the k inputs and multiplication by a from M to L on the output carry T_k(M) to a T_k(L). Conversely use a times generic extension of L^vee into M^vee on each input and the inclusion L -> M on the output, giving a^k T_k(M). The same holds for any number of identical direct-sum blocks. Thus arbitrary diagonal restriction at cost c for L gives one for M at cost c+v(a), and one for M gives one for L at cost c+k v(a). This bounded slack holds for the actual coarse multiplication tensor with its ordinary dual; it is not an assertion that coarse tensor or dual is strict. It proves stability of asymptotic cost rates for this descent and provides explicit charges. Lower bounds after extension also bound every admissible native map before extension.

For completeness the comparison L -> M has actual cokernel direct sum O/(r^s) in these bases. At auxiliary precision p^P, P a positive integer, both degree -1 and degree 0 homology of its derived reduction have normalized lengths sum_{a,j} min(P,s_{a,j}/N). (A quotient by a uniformizer power has a free two-term resolution.) If one descends factors separately first, the map to L_m before splitting has exactly the G6 exponents floor(sum_i s_{a_i,j_i}/N) in p-units; both derived reduced quotient lengths are the corresponding truncated sums. These are the derived costs of these **specific inclusions**, not the higher Tor of the individual overlap nerve or the original marked Ext. On the free Hopf coefficients themselves all tensor powers and base changes are derived-flat; no deletion of a derived phase is claimed as a comparison theorem.

**Actual channel example.** On A269/RA208's p=5 chart with d=1,5,2, respectively, D=2,10,4. For N=5, g=1,5,1. With k=2 the chart clearing is 2m; the first and third channels have coarse cost 2m+8/5, or 18m/5 if descended separately first; the middle channel has 2m in both models. For N=5^n, g=1,5,1 for n>=1. All results retain the actual unit periods and do not assume equal unit classes. This application concerns the actual finite Tate root coefficient, not the actual symmetric-four marked cup of C/E.

## T4. Positive mixed-characteristic joint pressure bound for near-full output

T2 is full-dimensional. It does not by itself exclude saving the cost through rectangular restrictions, many copies, or a vanishing exponential proportion of discarded dimension. We prove an additional bound with all of these allowed, uniformly under arbitrary further splitting field extensions. Fix N,k and E as in T1, and let ell=k+1.

Choose integer unit lifts c_a of the unique residue root of U^a in F_p (p-power Frobenius on F_p is the identity). On component a put y=x_a-c_a. Its monic equation is
$$
P_a(y)=y^N+\sum_{j=0}^{N-1}b_{a,j} y^j,\qquad
P_a(y)=(y+c_a)^N-U^a .
$$
Each b_{a,j} is in pA, since N is a p-power. Define
$$
\rho=\min_{a,j:b_{a,j}\ne0}\frac{v_p(b_{a,j})}{N-j}\ \ge\ 1/N.
$$
This is a chosen-basis lower slope; the comparison conclusion holds for every such choice of lifts. Define lambda_a on the monic basis by extracting the coefficient of y^(N-1). The pairing lambda_a(xy) is perfect over B: order one basis in reverse degree to get a triangular matrix with diagonal 1 (coefficients below degree N-1 vanish). On the product algebra take the sum of these pairings. This is an actual ungraded integral change of the output site to its dual, not a claim that lambda is homogeneous across all components. Hence proving a bound in this enlarged ungraded class is valid for native graded maps as well. If L_s=lambda_a(y^s), then L_s=0 for s<N-1, L_(N-1)=1, and for s>=N the monic recurrence gives L_s=-sum_j b_{a,j}L_(s-N+j). By induction, using the ultrametric inequality,
$$
v_p(L_s)\ge \rho(s-(N-1)).
\tag{T4.1}
$$
The zero case uses valuation +infinity. This is a **mixed-characteristic** degree-versus-valuation estimate, not simply nilpotence modulo p.

In the resulting symmetric ell-way tensor, every nonzero coefficient on one component is lambda_a(y^(i_1+...+i_ell)); entries mixing different components are zero. On the m-fold tensor, give a factor basis word weight w=sum of its monomial exponents (the top tuple is a separate label). A nonzero coefficient with total weight W across all ell sites has valuation at least rho(W-m(N-1)), by (T4.1) and multiplicativity of coefficients.

**Theorem T4 (arithmetic restriction pressure).** Suppose h copies of T_k(E)^(tensor m), after any finite DVR extension of the chart, admit independent integral factor maps to alpha D_s^(ell), c=v(alpha). For every real t>=0,
$$
s\ \le\ \ell h\,N^m \left(\sum_{j=0}^{N-1}e^{-tj}\right)^m
\exp\!\left(\frac{t}{\ell}(m(N-1)+c/\rho)\right).
\tag{T4.2}
$$
The infimum over t>=0 may be taken. In particular, if log h_m=o(m) and the target has full **exponential** rate log s_m/m -> 2 log N (or liminf at least 2 log N), then
$$
\liminf_m c_m/m\ \ge\ \rho(N-1)(\ell/2-1)
\ \ge\ (1-1/N)(k-1)/2.
\tag{T4.3}
$$
For zero or sublinear clearing there is a strict exponential deficit from full rate, even with subexponential copies. T4.3 is not claimed sharp for rectangular restrictions; it is weaker than T2 on full dimensions. There is a native lower construction of size N^m and no clearing from T1; over a splitting DVR, using the exact T2 maps on j of the m factors gives size N^(m+j) and cost kn j for any 0<=j<=m. These provide explicit lower bounds on the tradeoff, not a complete spectrum.

**Proof with saturation (important over a DVR).** Let W0=(m(N-1)+c/rho)/ell. In each factor, take the direct summand spanned by basis words of weight <=W0 (with arbitrary top tuple, and arbitrary copy label). Every coefficient with none of its legs in these low submodules has total weight >ell W0, hence valuation >c. Thus T belongs to the sum of the ell low-factor slice submodules plus alpha times the maximal ideal times the whole tensor product. Apply the integral factor maps. Saturate the image of each low submodule in its target free module, obtaining U_i, with rank no larger than the original low dimension. Over a DVR each is a direct summand. Project to tensor product of the quotients by U_i; the equality alpha D_s there has image in alpha times the maximal ideal. The quotient tensor is free, so cancel alpha and then reduce modulo the maximal ideal. Hence the diagonal tensor over the residue field lies in the sum of slices with low-factor dimensions rank U_i.

The following elementary diagonal slice lemma holds over every field: a diagonal ell-tensor of size s with nonzero diagonal coefficients cannot be in such a sum unless s<=sum_i dim U_i. For ell=2 this is matrix rank. For ell>2 choose a covector annihilating U_1 with at least s-dim U_1 nonzero coordinates: row-reduce a basis of the annihilator and sum its pivot-normalized rows. Contract and restrict the remaining legs to the coordinates where that covector is nonzero. The diagonal retains that many nonzero entries, and all remaining slice dimensions can only decrease. Induct. This proof includes finite fields and arbitrary characteristic. Saturation before cancellation was essential: reducing an equality alpha D_s directly would give zero when c>0.

The number of low words is bounded, for any t>=0, by exp(t W0)(sum_j exp(-tj))^m: each low word contributes at least exp(-t W0) to this sum. Multiply by N^m top labels, h blocks and ell slices to get (T4.2). Divide its log by m. At t=0 the right exponential rate is 2 log N; its derivative in t at zero is (N-1+c/(m rho))/ell-(N-1)/2. If c_m/m has a subsequence bounded strictly below rho(N-1)(ell/2-1), a sufficiently small fixed positive t yields a strict gap on that subsequence. This contradicts the assumed full rate when log h_m=o(m). The same reasoning gives a strict exponential gap for all sublinear clearing. QED.

All coefficient valuations and inequalities are normalized over A, not divided by an uncharged auxiliary field degree. By T3 the same asymptotic bound applies to the actual coarse convolution orders L_m (bounded extra scalar cost, fixed k,N). It need not survive unchanged for the separate coarse tensor order. This is a joint restriction/cost theorem on a real arithmetic group law, not only a distribution of valuations of unrelated matrices. It is deliberately an upper bound on all possible diagonal restriction sizes, not an asserted multiplicative spectral point for arbitrary tensors. Residue-field slice-rank nilpotence bounds are classical (Sawin et al.); the additional valuation budget and the saturated comparison are the present elementary argument.

## T5. Generic phase obstruction with identical conductor and marginal profiles

A full-dimensional tensor comparison of multiplication tensors over a field forces the algebras to be isomorphic, even without specifying the unit as part of the tensor. For k=2, after dualizing input maps and absorbing the scalar, write c(a(x)b(y))=xy, with a,b,c invertible linear, x,y in target algebra, a,b valued in source, c in the reverse direction. Substituting x=1 and y=1 shows multiplication by a(1) and b(1) is invertible, so they are units. Write d=a(1)b(1). Then c^-1(x)=a(x)b(1)=a(1)b(x); the unital linear bijection h(x)=d^-1 c^-1(x) satisfies h(xy)=h(x)h(y). Conversely an algebra isomorphism gives a tensor equivalence. For k>2 first set k-2 variables to 1; the product of their images is a unit since the resulting bilinear map is full-dimensional (fix one of the remaining inputs at 1 to obtain an invertible linear map), then absorb it in c. Thus the same obstruction holds for iterated products.

On the original base K=Q_p, take p odd, N=p, t_1=p^p, t_2=p^p(1+p). Both are legitimate local Tate half-nomes with the same depth D=2p and identical grades. The first q_1=t_1^2 is a pth power in K. The second q_2 has unit class (1+p)^2. For each 1<=a<p, q_2^a has no pth root in K: after removing its pth-power uniformizer factor, the unit is 1+2ap modulo p^2, whereas any pth power unit with residue 1 is 1 modulo p^2. For the actual generic H(q_i,p) with its phase, the number of K-rational points is respectively p and 1 (mu_p(K) has one point, and the top component a is nonempty exactly if q_i^a has a pth root). This also follows directly from A268 descent of w=r^(Da)x_a. The coordinate algebras are not isomorphic; the same holds for their Cartier duals by A268. Therefore **there is no full-dimensional generic comparison of their group-law tensors over the original K, even allowing arbitrary scalar and all independent linear maps**. The obstruction persists on equal tensor powers by rational point counts p^m and 1. Yet their conductor profiles after a common splitting extension, all grades, all flattening Smith data and the universal residue pressure gap agree (the refined slope rho need not agree). This shows why even the new conductor invariant is incomplete and why preserving the unsplit object matters. The example is an actual pair of local Tate curves, not a statement that these are the two fixed Legendre channels. For original A268 with arbitrary U, no full-dimensional comparison to a constant split diagonal is possible over K unless its generic coordinate algebra splits; in particular retaining phase requires the original point representation. Even when the generic algebra is split, the optimal O-maps in T2 need not descend integrally without accounting for the full chains. Tensor equivalence of multiplication tensors does not by itself identify Hopf comultiplication, all marked phases or higher gauges.

## T6. A global finite-real comparison on actual split root group orders, and a class obstruction

This is a separate restricted adelic extension of T2, not a globalization of an arbitrary local Tate nome or the project's Hodge metrics. Let K be a number field, R=O_K, L a finite locally free unital commutative R-order with generic algebra K^b. Use **the same** global maps on all sites, target R^b diagonal. At infinity prescribe the standard Euclidean/Hermitian point metric in the primitive idempotent basis of L_K, and its dual; it is intrinsic under permutation of the generic points. This metric is specified independently of the comparison. Put I_j={u in R:u e_j in L}, nonzero integral ideals; local d_j=v_mathfrakp(I_j) in integral ideal valuations. The generic rigidity proof and projective double duality show the exact global criterion:

For a specified nonzero alpha in R, a full-dimensional integral scalar restriction exists iff, for each j, there are k elements u_{i,j} in I_j and one u_{o,j} in R with product alpha. Indeed those conditions are necessary row by row as in T2 and sufficient via the explicit rows; a common permutation can be absorbed on the diagonal target. In particular local inequalities v_mathfrakp(alpha)>=k max_j v_mathfrakp(I_j) are necessary, and sufficient separately over each local DVR, but need not be sufficient globally.

For each embedding sigma, the maps are monomial in the prescribed point metrics, hence product_i ||f_i||_sigma >= |sigma(alpha)|. Apply the product formula for the actual global scalar:
$$
\frac1{[K:\mathbf Q]}\sum_\sigma \log\!\left(\prod_i\|f_i\|_\sigma\right)
\ \ge\ \frac1{[K:\mathbf Q]}\sum_{\mathfrak p}v_\mathfrak p(\alpha)\log N\mathfrak p
\ \ge\ \frac{k}{[K:\mathbf Q]}\sum_{\mathfrak p}(\max_j v_\mathfrak p I_j)\log N\mathfrak p .
\tag{T6.1}
$$
Embeddings counted with multiplicity (complex conjugates both counted), finite norms are ideal norms. The first inequality is same-output nondegeneracy in prescribed point metrics; no determinant of a different tensor used. If J=intersection_j I_j is principal, J=(a), use a on each input row and evaluation on output, attaining equality throughout with alpha=a^k. For actual global root-group order R[x]/(x^N-1) (or the split Tate-type group scheme Z/N x mu_N, product of N such monic orders) over K=Q(zeta_N), interpolation as in T2.3 gives I_j=(N) for all j. This yields the exact global lower bound k log N, attained by the stated one global comparison; on m powers it is k m log N. This is an independently metrized, real finite group-scheme calculation. K is the specified cyclotomic field of degree phi(N), not an uncharged rational splitting of the original object. We do not bound field/discriminant costs for the original height problem here.

**Class-group counterexample to simultaneous exact local optimality.** Let K=Q(sqrt(-5)), R=Z[sqrt(-5)], I=(2,1+sqrt(-5)). It has norm 2, is not principal since a^2+5b^2=2 has no integral solution, and I^2=(2): products 4,2(1+sqrt(-5)), -4+2sqrt(-5) generate an ideal contained in (2) and containing 4 and 6. The genuine finite locally free congruence order L={(x,y) in R^2:x-y in I} has generic split algebra K^2 and conductor I on both idempotents. For k=2 and alpha=2, the local criterion is satisfied at every finite place. If global integral maps existed, u_1,u_2 in I with u_1u_2u_o=2 would force (u_1)=(u_2)=I by comparing prime ideal valuations and I^2=(2), impossible. Thus even a common **specified scalar** with exactly the local budgets may not admit global maps. On the m-th tensor order all conductor ideals are I^m (check locally by T2 and patch ideals); the exact finite budget alpha=2^m is attainable for even m and impossible for odd m. For odd m choose both input row scalars 2^((m+1)/2), giving alpha=2^(m+1) and a bounded extra charge log 2 in (T6.1), attained with these point metrics. This illustrative arithmetic gluing order is not asserted to be an A268 Tate coefficient; it identifies a global obstruction to a naive local-to-global theorem. The theorem does not pay class, extension and metric costs in the full marked comparison automatically.

## Verification, provenance and boundaries

Exact ECMAScript diagnostics: [check.js](../computations/CP-T01/check.js), run in the current ECMAScript environment (reproduce with node computations/CP-T01/check.js). Output: 23,244 top-tuple residue profiles; 467,796 carry identities; 62,718 exact integer coefficient/valuation checks of T4.1 (p=2,3,5,7 and p-powers <=32, sampled square units); 1,465 exact Fourier contractions reduced by prime-power cyclotomic polynomials; 68 nonsplit unit phase cases modulo p^2. No float sampling or finite extrapolation is used in the proofs. No Lean formalization or independent peer audit yet. These checks cover arithmetic formulas, not enumeration of all allowed maps. T2/T4 proofs treat the latter universally.

Direct dependencies and coordination: initial A head 6070f53d00e2bc21623498a7034be864eacf4e60, refreshed 5a2b639273399f74678a178458e19e39716db245 (mixed quartic/ray tests in progress, not used). C44 894424f1931e91d17e74221fd66fab78015f1276 (AP206–209; issue #39 C pointer; broader monic refinement/true phase, not our Hopf tensor); E32 8c119e439dd3316fc788bbf5f0b279b4babcc877 (RA214–216; separate refinement and wrapped norm), earlier RA208–210 at b451b7b81582e9791f10f3729f857fc4219301ca supplies concrete channel presentation. H11 6ba74a452e97d6c6a41ea36da26ace1c3d04d148 (AHE48–51, true Hodge norms/eliminants; distinct point metric here). Support pressure e0a9b916c838b321e10769211b99b2e700853399, S12 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2, structural handoff 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8. CP089 optional tools acknowledged, no dependence on its small phase factorization or linking lemma. No claim to have audited every specialist's new proof, nor to have used the whole handoff's literature in this first bounded research session. Read the actual A268/CP086-G/B/CP088-T/Dyn-T proofs and concrete C44/H11/RA208 interfaces; other handoff readings remain relevant for the next marked extension.

Classical background and novelty screen: Will Sawin, *Bounds for Matchings in Nonabelian Groups*, Electron. J. Combin. 25(4), P4.23 (2018), [doi:10.37236/7520](https://doi.org/10.37236/7520), Lemma 1.2 (nonsemisimple finite-field multiplication tensor slice-rank saving; original lemma excerpt and abstract checked), and the earlier cap-set/slice-rank work of Blasiak–Church–Cohn–Grochow–Naslund–Sawin–Umans. The residue-field obstruction is not claimed new; our proof treats the actual p-adic scalar budget and saturation, and uses no imported slice rank theorem. K. Sheshadri, [arXiv:2612.00999](https://arxiv.org/abs/2612.00999), abstract and diagonal-DVR excerpt checked: ring tensor complexity and scalar costs are a directly relevant neighboring subject, requiring full comparison before novelty claims. Idempotent interpolation and the conductor are classical; T2 is an elementary reformulation in the independent-site comparison problem. T3 (native convolution versus separate descent), T4 (valuation-degree tradeoff), T5 (unsplit phase), and T6 (explicit global realization and ideal-class obstruction) form a plausible standalone restricted note **for independent expert review and novelty screening**, not a publication claim or an established general ATG/ACH theorem.

Applicable atlas controls: AT-0 split diagonal and same rank, AT-1 actual p=5 Tate channels on the finite Hopf coefficient only, AT-2 wild p-power and nonreduced group structure (not the full dyadic marked representation), AT-5 wrong/forgotten phase (T5), AT-6 exact coarse inclusion cones. Original two Frobenius endpoints, higher supported maps, marked homotopies, original Hodge metrics, and fixed AT-1 two-zero scalar are not realized by this coefficient tensor. AT-3/4/7 and the full original marked tests are not passed or replaced by T1–T6. The pressure obstruction concerns restriction TO a split diagonal, not an impossibility of all intrinsic comparisons. Its price says why one should seek intrinsically nonsplit targets. No central F0.7b or G-Amp gate, and no Diophantine inequality, ERH/GRH or absolute-base construction, is asserted complete.

## Next decisive lemmas (proposals for Main/Support)

1. F0.7b-M/T: construct an actual phase-preserving relation between two nonsplit finite Tate group-law diagrams with prescribed independent site maps, e.g. A270's flag-compatible maps plus the actual Weil pairing. Characterize the common allowed relations with marks and show a useful joint comparison beyond necessary conductor profiles; seek sharp rectangular cost-rate bounds on the native tensors, not just repeated split interpolation. Audit T2–T4 first.
2. Derived: use AP206/RA214–216 and CP087-P/O/CP088-R and CP089 on the actual root/deck actions to identify a tensor with an essential marked homotopy/Ext relation, not only the free Hopf factors. Compute the defect under the above comparison functor or construct a genuine graded derived enhancement; never identify root refinement with the two marked Frobenius maps.
3. Adelic: pass from the globally split root-group example to a genuine nonsplit arithmetic coefficient with its Galois-equivariant metric, simultaneous global maps and charged class/ramification/discriminant costs. Use T6's exact ideal obstruction before claiming local-to-global sufficiency. Aim for a quantitative comparison on the intrinsic target, not a cheaper auxiliary diagonal.
4. G-Amp/F0.5c: combine the surviving same-output relation with a metric/nondegeneracy lemma from H or an actual C/E trace-specific output. The present exact point-metric lower bound is a distinct calibration, not H's metric or independent positivity for the original weight-four line.
