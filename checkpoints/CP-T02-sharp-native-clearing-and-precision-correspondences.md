# CP-T02 — Sharp native clearing rates, nonsplit precision correspondences and adelic norms

**T-002 / F0.7b-M/T, supporting F0.7a-R and G-Amp. Status: proved here on the specified finite coefficient categories; independent review pending.** Start live main b4ea4c4cb77184a9e297e1f5d9386cf37a4555b9 (CP090), start T 735a3f92665ba312e2f8386dc2519d17bfb1f78e. Claim [issue #39 comment 7685699040](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/39#issuecomment-7685699040). Publication refresh main d2e696405c83ae259eb182073c4ca39b227fd172: T-002 unchanged; the major-completed-breakthrough notification policy supersedes partial-publication flags. No qualifying overall breakthrough asserted here. No main edits, self-approval or merge.

Direct inputs: A268 [actual finite Tate Hopf coefficient](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf655865f8ceed06d88e98b03589b40447acf38/checkpoints/CP-A51-native-graded-packet.md); [CP-T01](CP-T01-native-hopf-conductor-and-pressure.md), T1–T6; Main's [CP090-N](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b4ea4c4cb77184a9e297e1f5d9386cf37a4555b9/research/intrinsic-comparison/conductor-restriction-pressure.md), N1–5; CP086-G and CP087/088 derived character/overlap calculus. The proofs below use classical interpolation, free-module duality, trace, elementary monic resolutions, Hölder and the product formula. No ATG/ACH general theorem or target arithmetic inequality is a premise.

## T7. Audit of CP090-N and sharp rectangular restriction over a splitting DVR

Keep the notation and admissible morphisms of T1/CP090-N: A=Z_p, N=p^n, n>=1, B=A[r]/(r^N-p), q=p^D U with D=2d and actual unit U=u_0^2. The actual coordinate algebra of A268's group H(q,N) is
$$
E=\prod_{a=0}^{N-1}B[x_a]/(x_a^N-U^a).
$$
Use its actual perfect Cartier pairing to identify the dual Hopf algebra with E, so T_k(E), k>=2, is the actual k-input multiplication tensor dual to the iterated group law. Its k+1 sites are (E^vee)^tensor k and E. Set ell=k+1, and take scalar clearing in v(p)=1 units. Native maps are independently chosen grade-zero coefficient maps preserving the joint tensor equality (not necessarily every individual Hopf map). The source is not the original higher marked gauge.

**Audit.** In N1 the Frobenius-order conductor equality follows from perfection and primitive characters: lambda(e_j) has valuation -d_j, and unimodularity of the Gram matrix gives twice the evaluation determinant valuation equal to the sum of d_j. N2 correctly saturates low slices before cancelling the scalar, then applies the residue diagonal slice lemma over arbitrary fields. In N2's Tate application, the actual Newton column valuation minimum follows by counting multiples of each p^a in consecutive intervals; the normalized triangular matrix is unimodular. N3's selected row/column normalized submatrix stays unit triangular, even if the subset is not a down-set. N4's Galois-invariant intersection requires no Galois-invariance of an ordering; the sum of conjugate maps, primitive unit on each orbit and one extra p on each coarse/native comparison have precisely the stated directions and charges. N5's use of the common scalar and point metrics is valid, including the fixed ideal-class overhead. No blocking flaw found in these scoped arguments. The quantitative gap in N10 was real, not a mistake. We close it constructively without a Galois-invariant Newton ordering.

### T7.1. Opposite interpolation on one actual antichain

Let O be the integer DVR of a finite splitting field containing r, an Nth root of U and zeta_N. On component a write the actual roots beta_(a,j)=beta_a zeta_N^j, 0<=j<N. On each component use two monic polynomial systems:
$$
P_{a,j}^+(X)=\prod_{i<j}(X-\beta_{a,i}),\qquad
P_{a,j}^-(X)=\prod_{i>j}(X-\beta_{a,i}).
$$
Their values at the designated root are d_(a,j)^+ and d_(a,j)^-, respectively. N2 gives v(d_(a,j)^+)=s_j with
$$
s_j=\varphi(N)^{-1}\sum_{h=1}^j p^{v_p(h)},\quad
s_0=0,\quad s_j+s_{N-1-j}=n.
$$
The product of the two denominators is the derivative N beta_(a,j)^(N-1), so v(d_(a,j)^-)=n-s_j. Both systems retain the actual unit root and top component. After m native tensor copies use products of these polynomials on each top tuple and zero on other components.

Fix a type of root words, specified by integer counts t_j>=0 with sum m. Let S consist of every top tuple and all lower root words with those counts. On each top tuple S is an antichain for coordinatewise order of the lower root indices: comparable words of the same type have equal sum of indices and thus are identical. Its size and common forward weight are
$$
s=|S|=N^m \frac{m!}{\prod_j t_j!},\qquad
w=\sum_j t_j s_j.
$$
The reverse weight is mn-w. For x in S let J_+(x) be the forward product polynomial in its top tuple, divided by its own product denominator and multiplied by A_+=p^ceil(w). Let J_-(x) be the reverse product analog with A_-=p^ceil(mn-w). These are actual elements of E^tensor m tensor_B O: the scalar divided by the product denominator is integral. They are supported on the upper and lower coordinatewise cones of x, respectively, in the generic point realization. Neither support claim replaces the integral monic lattice by split points.

Use lambda_a equal to top-monomial coefficient extraction, lambda=sum_a lambda_a, and lambda_m=lambda^tensor m. The associative Gram pairing is perfect, since the antidiagonal is unit and lower sums vanish. It identifies the output site with a dual site integrally, as in N1. For a primitive point idempotent e_x,
$$
\lambda_m(e_x)=u_x/N^m,\qquad u_x\in O^*,
$$
by T2.3. Replace each reverse column J_-(x) by u_x^-1 J_-(x); this is integral and does not change supports.

Take the dual maps of J_+ on each of the k input sites, and the dual map of the adjusted J_- after lambda_m's output identification. The coefficient at a tuple of output labels x_1,...,x_k,y in S is exactly
$$
\lambda_m\big(J_+(x_1)\cdots J_+(x_k)\,u_y^{-1}J_-(y)\big).
$$
If a generic point z contributes, all top tuples coincide and x_i<=z<=y for each i. The antichain forces x_i=z=y for every i. Conversely that one point contributes for a diagonal tuple. Thus the tensor equality is exact, with no error term, and is
$$
T_k(E^{\otimes m}\otimes_B O)\longrightarrow
\alpha_m D_s^{(\ell)},\qquad
\alpha_m=A_+^k A_-/N^m\in A,\qquad
c_m=k\lceil w\rceil+\lceil mn-w\rceil-mn.
\tag{T7.1}
$$
In particular 0<=c_m-(k-1)w<k+1. This is a one-copy restriction over O. Unlike N3, output interpolation participates, and the factor N^-m in the actual perfect pairing saves one entire denominator. The mixed off-diagonal coefficients vanish because the opposite supports meet at exactly one point, not because of asymptotic approximation.

For a balanced type (all t_j differ by at most one), the multinomial count is maximal among types: moving one count from a larger to a smaller one increases it when their difference is at least two. There are at most (m+1)^N types. Consequently
$$
|S|\ge N^{2m}/(m+1)^N,\qquad
w=mn/2+O(Nn)
$$
(the weight mean is n/2 by N2; each count differs from m/N by at most one). In particular for m divisible by 2N the weight is exactly mn/2, with no scalar rounding. The scalar rate is (k-1)n/2. For other types converging to a probability vector P on [0,N-1], the same construction gives rate pair
$$
(\log s/m,\ c_m/m)\ \longrightarrow\
\left(\log N+H(P),\ (k-1)\sum_j P_j s_j\right).
\tag{T7.2}
$$
Here H is ordinary finite-alphabet entropy (multinomial bounds, or Stirling's formula, prove the asserted limit). This is a constructive part of the rectangular tradeoff, not a full characterization below maximal dimension rate.

## T8. Arithmetic descent without an orbit collapse: sharp native rate, even with one copy

**Finite-free descent lemma.** Let R be a commutative ring, O a finite free R-algebra of rank H, with an R-linear functional L:O->R satisfying L(1)=1. Let T and S be ell-way tensors in finite free R-modules, and suppose an integral independent-factor restriction over O takes T_O to alpha S_O for alpha in R. Then H^(ell-1) copies of T admit an integral R-restriction to alpha S, with no additional scalar. No Galois, etaleness or compatible choice of bases of points is assumed.

Proof: choose an R-basis b_d of O. Write the first ell-1 factor maps, on the original R-modules, as sum_d b_d f_(i,d). For each tuple (d_1,...,d_(ell-1)), use these coefficient maps on one direct-sum block of T; on its last leg use the R-map obtained by applying L to b_(d_1)...b_(d_(ell-1)) times the original last O-map, entrywise. Summing the resulting tensors is precisely L applied to the original equality. Since L(alpha)=alpha, it is the claimed equality. All maps have integral entries; the number of copies is H^(ell-1). This is an elementary bounded-copy statement for an actual restriction, not a new general asymptotic-spectrum theorem. It also works with a fixed finite dual frame instead of a basis for a finite projective extension with an R-module retraction of 1, replacing H by the number of frame elements.

Apply it over A=Z_p to the actual integer ring O of K'=Q_p(r,U^(1/N),zeta_N). Its rank H=[K':Q_p]<=N^2 phi(N); 1 is primitive (not divisible by p), so extends to a free A-basis and has an A-linear retraction. The actual coarse convolution order L_m=(E^tensor_B m)_0 is A-free. On O there are the T3 inclusions
$$
pM_m\subset L_m\otimes_A O\subset M_m,\quad
M_m=E^{\otimes_B m}\otimes_B O .
$$
For each of k input sites use the dual of the p-multiple map from M_m to L_m tensor O, and on the output the inclusion into M_m. This gives p^k T_k(M_m) from the coarse tensor. Compose with T7.1. The scalar p^k alpha_m is in A. The descent lemma gives h=H^k copies of the actual coarse tensor over A, of size |S| and scalar p^k alpha_m. Its maps are not evaluations at a rational point; they are A-linear coefficient combinations of the actual extension maps, and target labels need not be Galois orbits.

Now return to the native graded chart: the actual homogeneous inclusion B tensor_A L_m -> E^tensor m has p-multiple return. Restrict on all input duals and use p-multiple return on output, giving p times the coarse scalar-extended tensor. This is the same comparison direction checked in N4, with all target grades zero. On h copies compose the descended maps. The resulting **native** restriction has scalar
$$
p^{k+1}\alpha_m,\qquad c_m=(k-1)w+O(k+1),
\tag{T8.1}
$$
where the extra k+1 is explicit and the rounding error is less than k+1. No auxiliary point field remains in the final domain or codomain. The coefficient extension was used only to construct actual integral maps.

For fixed N,k this already has subexponential copy overhead. In fact one copy suffices at the same asymptotic rate: choose t>=0 with N^t>=H^k, e.g. t=ceil(log_N(H^k))<=3k. T1's native top-component diagonal of size N, obtained by keeping only component idempotents, gives a zero-clearing restriction of T_k(E^tensor t) to a size-H^k diagonal (discard excess labels). Tensor it with T_k(E^tensor m). The product with this diagonal is exactly h direct-sum blocks, up to permuting tensor sites. The previous restriction now comes from one copy of T_k(E^tensor(m+t)), with no extra scalar. For every sufficiently large total tensor exponent use m equal to total exponent minus t. All charges are explicit; the field degree H, h, t, and type-count overhead are not free if the coefficient level, number of sites or base field varies. The theorem below fixes N,k,U,D.

**Theorem T8 (exact full exponential clearing rate).** For the actual A268 finite Tate tensor with k>=2 inputs, N=p^n, the infimum of limsup c_m/m over native graded integral independent-factor restrictions with log s_m/m tending to 2 log N and log h_m=o(m) is
$$
\boxed{(k-1)n/2.}
\tag{T8.2}
$$
The same value holds if only one source copy is allowed at each tensor exponent. The lower bound is CP090-N6, valid even after splitting; T7–T8 attain it. The theorem also holds for the actual coarse convolution tensors, by the bounded comparisons in T3 and the descent lemma. The sharp full-dimension one-copy cost kn per tensor factor from T2 is not contradicted: the antichain has subexponential rank loss (polynomial at fixed N), rather than exact full dimension. Exact scalar comparison before any generic splitting may fail at full dimension by T5. The split diagonal target does not preserve all original marks, although the final factor maps are genuinely on the original graded coefficient.

The construction replaces the N4 orbit-collapse proof only for the allowed independent-factor restriction problem; it does not turn individual splitting maps into equivariant maps or a Hopf isomorphism. It can transfer (T7.2) with the same constant costs and auxiliary factors. Neither N2 nor T7.2 supplies the complete low-rate spectrum.

## T9. Actual nonsplit precision correspondences with marked pairing and exact transfer cost

We now change target: keep the actual Tate nome and all its original unit phase. Let M=p^n, L=p^l divide M, g=M/L, l>=0, on the common chart B=A[r]/(r^M-p). At l=0 take L=1 and the trivial group. Pull the L-chart back by r_L=r^g. Denote the actual A268 group schemes by G=H(q,M), G'=H(q,L) on this chart, and coordinate algebras by E_M, E_L. The grade of e_(a,j) at M is -Daj, and of e'_(b,j) at L is -Dgbj, both modulo M.

### T9.1. Quotient and subgroup are genuinely different arrows

The multiplication-by-g precision quotient pi:G->G' has, on top a=b+Lh, the actual stripped-coordinate formula
$$
b=a\bmod L,\qquad y_b=x_a^g U^{-h},\qquad h=(a-b)/L .
\tag{T9.1}
$$
Indeed y_b^L=U^b. In multiplicative representatives w=r^(Da)x_a it is exactly w^g q^-h. The generic map on compatible Kummer point coordinates is (a,j) -> (a mod L,j mod L) and commutes with the actual affine cyclotomic/Kummer Galois action by reduction of its two characters. The formula is homogeneous since a-b is a multiple of L. The group-law identity follows generically from the Tate multiplication and hence integrally by flatness of the coordinate rings. Its pullback is
$$
\pi^*e'_{b,j}=\sum_{a=b+Lh}U^{-hj}e_{a,gj}.
\tag{T9.2}
$$
Over each lower component its source is the product of g monic rank-g extensions x_a^g=U^h y_b, so pi is finite faithfully flat of rank g^2. Its actual kernel acts on fibers by translations; these are the usual torsor fibers of a faithfully flat group homomorphism, not an assumed split set of points.

The actual torsion-subgroup inclusion iota:G'->G is different: b -> gb and x_(gb)=y_b. It is a homogeneous closed immersion, with coordinate quotient given on selected components by x_(gb)^L=U^b and vanishing of the other components. Generic representatives are unchanged (and the compatible point coordinates embed as (gb,gj)). Thus pi iota=[g] on G', not the identity in general. The actual pairing satisfies
$$
e_L(\pi P,\pi Q)=e_M(P,Q)^g,\qquad
e_M(P,\iota Q)=e_L(\pi P,Q)
\tag{T9.3}
$$
with the same orientation as A268. Over the actual splitting field these are the standard characters zeta_M^(j a'-a j') and zeta_L=zeta_M^g. Since the identities are between morphisms on finite free coordinate rings, they hold integrally as group-scheme identities. The quotient and inclusion commute with the actual divisor and Galois actions. We use the canonical Cartier identification at each level, not an unsupported identification of higher gauge Frobenius maps with these precision arrows.

**Subgroup restriction.** The coordinate quotient iota^*:E_M->E_L has a degree-zero integral B-module section J(e'_(b,j))=e_(gb,j), 0<=j<L. Its composition with the quotient is the identity. Taking J^vee on the k input sites and iota^* on output gives T_k(E_L) exactly from T_k(E_M), with scalar 1, because the quotient is an algebra map. This retains the actual nonsplit target and every marked evaluation on the included subgroup: for a section P of G', iota(P) is the corresponding source section and evaluation of J followed by iota(P) is evaluation at P. It need not retain marks outside that subgroup, and J itself is not a Hopf homomorphism.

### T9.2. Optimal quotient transfer with kernel-invariant factor operations

For the quotient pi, define the actual relative trace Tr=Tr_(E_M/E_L) and R_g=Tr/g. This division is integral on the entire indicated order: in each degree-g monic relative power basis, trace of 1 is g and trace of x^j for 0<j<g is zero (multiplication permutes the monomial powers with no diagonal entry). Hence
$$
R_g(e_{a,j})=
\begin{cases}
U^{h j/g}e'_{b,j/g},&g\mid j,\\
0,&g\nmid j .
\end{cases}
\tag{T9.4}
$$
It is degree-zero, E_L-linear, surjective and satisfies R_g pi^*=g id. It is equivariant for the original group translations through pi: trace is natural under automorphisms/base change; the claimed equality of maps holds over the generic field and hence over the finite free coordinate rings, also for the nonsplit kernel action. No division by g after reduction modulo p is needed: the formula above defines the integral map first.

Take (pi^*)^vee on the k inputs and R_g on the output. The tensor equality is exactly
$$
T_k(E_M)\longrightarrow g\, T_k(E_L).
\tag{T9.5}
$$
It follows by multiplying pullbacks of all inputs then taking the trace. It is a genuine relative correspondence to the actual target with its own group law and Weil pairing. It does not merely select an unrelated split diagonal. It keeps the original Tate extension data under precision reduction.

There is an exact optimality result in a natural more constrained category. Require input factor maps to be duals of E_L-linear sections J_i:E_L->E_M whose images are invariant under kernel translations (section here means a module map, not necessarily a retraction). Require the output R:E_M->E_L E_L-linear and invariant under those translations. All maps integral and optionally homogeneous. Then
$$
J_i=\pi^*\circ m_{a_i},\quad R=m_b\circ R_g,\qquad a_i,b\in E_L .
\tag{T9.6}
$$
Proof: generically on each fiber, invariants are constant functions, and invariant linear returns are scalar multiples of the sum over that fiber (over a splitting field, the kernel acts regularly and transitively). Descent of this statement to the generic base gives a_i,b in the generic E_L. The inclusion pi^* is integrally saturated, since for each b one can extract the coefficients in the relative basis on the top lift a=b, with unit coefficients, giving an integral module retraction. Thus integral invariant J_i implies a_i integral. Since R_g is surjective, integral R implies b integral as well. Generic equalities of integral maps extend by flatness. This proves T9.6; conversely the formulas have the required properties.

If these maps give scalar alpha times T_k(E_L), evaluation at all unit inputs gives the exact equation alpha=g b product_i a_i in E_L. Since the unit is primitive as B-vector, alpha is divisible by g in B (and in A if alpha is in A). The least normalized scalar valuation is v_p(g)=n-l, attained by T9.5. This is sharp for the kernel-invariant, relative-linear class, not a claim about all independent maps: the subgroup route, and a noninvariant relative retraction by choosing one top lift, demonstrate why the class matters.

For m native tensor copies, the quotient has degree g^(2m), relative trace divided by g^m is still integral and surjective by the tensor monic bases, and the same proof gives least scalar g^m up to a unit. Thus the exact invariant-return cost is m v_p(g), regardless of the number k of inputs. For K|L|M the actual quotient maps compose, the normalized traces compose by transitivity of finite free trace and the normalization factors multiply, with no extra charge. The formulas for inclusions also compose. All of these statements refer to fixed nome precision maps, not a free comparison of different nomes. A270's flag-compatible maps between distinct unit classes are a subsequent possible extension.

**Marked limitation.** T9.5 retains the actual quotient phase and Weil-pairing arrow, but no nonzero invariant return can simultaneously be a specified individual-point evaluation on every source function in a nontrivial fiber. For g>1 the relative power x on a selected component has zero relative normalized trace, while its value at a point in that component is a unit. Evaluation of the unit under the return is nonzero whenever the scalar equality has nonzero alpha. Thus requiring, for a chosen source lift P of a target point Q, evaluation at Q after return to equal the same nonzero scalar times evaluation at P is impossible. This is already true over the splitting field. An ordinary subgroup restriction can preserve its chosen marks at zero cost, but it does not give a kernel-invariant quotient. These distinctions are essential for the original higher marked comparison.

## T10. Derived precision geometry on the actual arrows, and an addition-sensitive negative test

For the quotient pi, on top component a=b+Lh the relative algebra is monic with x^g/(U^h y_b)-1=0 and x a unit. The relative cotangent complex over the lower component is the actual two-term complete-intersection presentation (cohomological degrees -1,0)
$$
\mathbb L_{E_M/E_L}\simeq [E_M\xrightarrow{g}E_M],
\tag{T10.1}
$$
using the normalized conormal generator and dlog x. The other top branches are disjoint, so the componentwise formulas give the displayed global E_M-module complex. This is a relative cotangent calculation on the actual finite precision correspondence, not a generic formal root group with the unit parameter discarded. At auxiliary coefficient modulus p^P the derived reduction has both H^-1=Ann(g) and H^0=E_M/(g,p^P), where Ann is in E_M/p^P. Their normalized B-lengths are rank_B(E_M) min(P,v_p(g)), since the two free terms are exact free resolutions over B. On m tensor powers use the direct sum of m such complexes over E_M^tensor m, giving m times the per-coefficient rank contribution. These are genuine integral torsion terms even though generic relative cotangent vanishes.

For K|L|M, put f=L/K, g=M/L. The actual logarithmic equations of successive quotient maps give the transitivity triangle
$$
[f]\ \xrightarrow{(1,g)}\ [fg]\ \xrightarrow{(f,1)}\ [g]
$$
after base change to the top coefficient; [d] denotes the two-term differential d. To see the first map, substitute y=x^g times its prescribed unit carry into the first normalized equation: the conormal generator becomes the composite equation and dlog y=g dlog x relative to the bottom. For the second, the composite equation is (1+F_g)^f-1, whose conormal coefficient is f, and the log differential is unchanged. The composite (f,g) has the explicit nullhomotopy 1 from degree 0 of [f] to degree -1 of [g]. Cancelling the identity summand in the cone gives [g], with this homotopy; this is also the usual cotangent transitivity triangle. The unit factors in the carries are accounted for by the actual component equations. Thus precision transition and its homotopy are compatible with all derived reductions. R_g acts componentwise as an E_L-linear chain map to [E_L --g--> E_L] and the pullback/return composite on that relative complex is g id, already nullhomotopic by 1. In particular it cannot be called a nonzero split return on the g-torsion phase merely because the ordinary scalar restriction is nonzero before reduction.

### T10.1. The zero-cost subgroup has a genuinely unbounded derived self-intersection

On an included component of iota, write
$$
C=B[x]/(x^M-U^{gb}),\qquad C'=B[x]/(x^L-U^b).
$$
Normalize the smaller relation F=x^L/U^b-1, so the larger relation is (1+F)^g-1=F H, with H=sum_{i=0}^{g-1}(1+F)^i. Modulo F, H=g. The actual quotient C->C' is the one above, and all other top components have zero target. The two absolute logarithmic cotangent presentations [M] and [L], base changed to C', have map (g,1) (conormal and log differential); the relative cone is, after cancelling the identity summand, [C' --g--> C'] in degrees -2,-1. This displays the wild conormal term missed by the ordinary zero-clearing section.

More strongly, the actual C'-module has a free C-resolution with alternating multiplication by F and H,
$$
\cdots\xrightarrow{F}C\xrightarrow{H}C\xrightarrow{F}C\to C'.
$$
Exactness follows by cancellation of the nonzero F and H in the polynomial ring B[x] (the defining ideal is (FH)); the normalized relations differ from monic ones only by units. Tensor over C with C' to compute the genuine derived self-intersection. It has a free B-complex model with one C' in every nonpositive degree and alternating maps 0,g. Thus before finite reduction
$$
\operatorname{Tor}_{2j+1}^{C}(C',C')=C'/g,\qquad
\operatorname{Tor}_{2j+2}^{C}(C',C')=0\quad(j\ge0).
$$
After derived reduction modulo p^P the odd groups are C'/(g,p^P) and the positive even groups are Ann_(C'/p^P)(g). Both have normalized length rank_B(C') min(P,v_p(g)) in every indicated degree. If g=1 the positive groups vanish, as they must. If g is a nontrivial p-power, the actual residue-field derived self-intersection has nonzero homology in all nonnegative homological degrees. Its identity cannot factor through a bounded perfect B-complex after derived residue-field base change. We do not exclude every bounded nonflat intermediate, or assert a theorem about the original higher gauge. This is an intrinsic derived geometry of the actual subgroup restriction, not an arbitrary extra torsion marker. It follows directly from the monic equations and agrees with the general CP087-O overlap mechanism on its analogous two-factor domains. Ordinary scalar cost zero emphatically does not justify forgetting this nerve.

### T10.2. Why the actual second-root norm cannot be replaced by the trace return

The same normalized trace calculation on the actual unwrapped AP208 monic step D[X]/(X^5-Z) over D sends 1 to 1 and X to 0; consequently its value on 1-X is 1. The actual determinant norm of 1-X is 1-Z (monic characteristic polynomial). More generally for a monic degree-g step the same equality holds. Thus even a canonical integral kernel-invariant linear return does not implement the multiplicative Kummer norm. For AP208 the genuine two paths differ by the unit
$$
(1-X^5)/(1-X)^5=1-5S(X)/(1-X)^5,\quad
S(X)=-X+2X^2-2X^3+X^4 .
$$
On the actual positive chart the numerator discrepancy has v_5=1+v_5(X), since S(X) has unit initial coefficient. The norm is an exterior determinant of the actual multiplication operator, whereas the tensor return is linear. They are different maps on the same arithmetic order; retaining the full multiplication/norm relation and the prescribed W-root path is necessary. Neither this calculation nor T10.1 resolves the higher W/deck homotopies or the actual two marked maps. C45 (publication head below) now excludes the previously proposed AP209/CP090 simultaneous forward-phase and integrated-output strategy using a stronger actual divided monic norm cutoff; do not infer its forward nonvanishing from T7 or T9. The low-contact inverse factor remains a concrete later target, with its own unit and original trace-specific marked source.

## T11. Simultaneous adelic comparison: a strict extra norm obstruction and an actual upper

Use the actual global root-group order R[X]/(X^N-1) over a fixed number field K containing zeta_N, R=O_K, or its product of N copies giving the split Tate-type group. Here any fixed N>=2 is allowed. All places use the same maps over R. The metric is exactly T6/N5's intrinsic point-coordinate Euclidean/Hermitian metric and its dual, not an adjustable metric or the Hodge metric. We strengthen N11 and give an actual global upper construction. Denote b=N for the single component, b=N^2 for the product.

### T11.1. A stronger finite-real lower bound from integral coefficients

Let h copies of the m-fold tensor admit global integral independent maps f_i (ell=k+1 sites) to alpha D_s, s>0, with alpha nonzero. Fix one diagonal output label. In the actual monomial bases (including block and top labels) let r_(i,sigma) be the Euclidean norm of the coefficient row of f_i for that label at embedding sigma. The primal monomial bases in the point metric are orthogonal with norms N^(m/2) (finite character orthogonality); their duals have norms N^(-m/2). Thus, writing d_K=[K:Q], L_i=d_K^-1 sum_sigma log r_(i,sigma),
$$
\mathcal C_m:=d_K^{-1}\sum_\sigma\log\prod_i\|f_i\|_\sigma
\ \ge\ (k-1)m\log N/2+\sum_i L_i .
\tag{T11.1}
$$
The row is nonzero in every embedding, since alpha is nonzero. No inequality about an unrelated determinant is used.

The diagonal coefficient equality is a sum of products of these rows, with coefficient 1 precisely where block labels and top tuples agree and j_1+...+j_k=j_out in (Z/N)^m. For any two of the ell sites, fix all remaining indices. There is at least one remaining site because k>=2. Its labels fix the block and top tuple, and the group equation is a bijection between the two remaining lower indices. Cauchy-Schwarz for this matching, then the triangle inequality summing all other indices, gives at each embedding
$$
|\sigma(\alpha)|\le r_{i,\sigma}r_{j,\sigma}\prod_{a\ne i,j}\|\text{row}_{a,\sigma}\|_1 .
\tag{T11.2}
$$
This works for any pair, including two input legs or one input and output, and any number of copies.

For a nonzero integral row with t nonzero coefficients, the geometric mean of its squared Euclidean norms is at least t. In fact Hölder across all embeddings gives
$$
t\ \le\ \sum_{u\in\mathrm{supp}}\prod_\sigma|\sigma(u)|^{2/d_K}
\ \le\ \prod_\sigma\left(\sum_u|\sigma(u)|^2\right)^{1/d_K}.
$$
The first inequality uses the norm of every nonzero algebraic integer, at least one. Hence the average log l1 norm is at most L_a+(log t)/2<=2L_a, by Cauchy-Schwarz within each embedding. Put A_alpha=d_K^-1 log|Norm_(K/Q)(alpha)|. Average the logarithm of T11.2 over embeddings and then all pairs. Each site is chosen in a pair with frequency 2/ell, so
$$
A_\alpha\le (2-2/\ell)\sum_i L_i .
$$
Combining with T11.1 gives the exact same-output finite-real inequality
$$
\boxed{\mathcal C_m\ge (k-1)m\log N/2+\frac{k+1}{2k} A_\alpha.}
\tag{T11.3}
$$
In particular integrality and the common scalar product formula link the *actual* finite divisibility to an additional real norm cost, beyond the product-norm lower bound of N11.

If log h_m=o(m) and liminf log s_m/m>=log b, CP090-N3 at every prime above p|N gives liminf v_p(alpha_m)/m >= (k-1)v_p(N)/2. Sum the normalized ideal valuations using the product formula, as in N5; all other finite valuations are nonnegative. It follows that
$$
\boxed{\liminf_m\mathcal C_m/m\ge
\frac{(k-1)(3k+1)}{4k}\log N.}
\tag{T11.4}
$$
This is strictly larger than N11's (k-1) log N/2 for k>=2. It shows why attaining the local scalar rate does not automatically give an equally cheap adelic operator norm. The bound is valid for the actual integral point-metric root order, fixed field and any integral rectangular restrictions with the stated dimension rate. It does not claim optimal real cost or a bound on original Hodge metrics.

### T11.2. An actual global full-rate upper with explicit operator norms

For the same global root order take the type and both opposed monic systems of T7 with beta_a=1. All polynomial coefficients and denominators lie in R. For each p|N the normalized valuation of a root difference is independent of the prime above p and of conjugation: a root of unity with nontrivial prime-to-p part cannot reduce to 1 (the geometric-sum equation is a unit at 1), whereas a primitive p^a root has v_p(1-zeta)=1/phi(p^a) by its cyclotomic norm and conjugate symmetry. The derivative product implies D_j^+ D_j^-=N zeta^(j(N-1)), so all denominator prime support lies above N; reverse weights complement forward ones. In particular for a type of counts differing by at most one, the forward product weight w_(p,m) is independent of the word and equals m v_p(N)/2+O(N v_p(N)). Indeed reversing the order exchanges j and N-1-j and gives complementary weights, so their uniform mean is half.

Choose the actual rational integers
$$
A_+=\prod_{p|N}p^{\lceil w_{p,m}\rceil},\qquad
A_-=\prod_{p|N}p^{\lceil m v_p(N)-w_{p,m}\rceil}.
$$
Then the opposed product interpolants with these scalars have integral R-coefficients at every prime simultaneously; local divisibility proves membership in R. The reverse unit adjustment has modulus one at all embeddings, since lambda(e_x)=u_x/N^m with u_x a root of unity. The exact support proof of T7 yields one global scalar alpha=A_+^k A_-/N^m, a rational integer. The output size is b^m/(m+1)^N or greater (for the single-component order omit the N^m top labels). Its normalized finite scalar rate is (k-1)log N/2, simultaneously at all bad places, without independent local maps or additional fields.

To charge the actual norms, define the N by N complex matrix V_sigma whose row i, column j is sigma(P_j^+(zeta^i)/d_j^+), and C_sigma=||V_sigma||_op. It is a fixed finite computable matrix, triangular with unit diagonal, C_sigma>=1. Reverse ordering gives the conjugate matrix up to row and column permutations (the common zeta^(N-1) factor cancels in each ratio), so has the same norm. On the chosen type the forward interpolation matrix is A_+ times a restriction of V_sigma^tensor m to its selected columns. Distinct top components form orthogonal blocks. Hence each input map has norm <=A_+ C_sigma^m in the prescribed point metric (dualization preserves the norm). The reverse output map after the actual Frobenius pairing has norm <=A_- C_sigma^m/N^m, since that pairing as an operator in point metrics has norm N^-m and the column unit adjustment is isometric. Thus the *same global maps* give
$$
\limsup_m\mathcal C_m/m\le
\frac{k-1}{2}\log N+(k+1)d_K^{-1}\sum_\sigma\log C_\sigma.
\tag{T11.5}
$$
For a completely explicit elementary bound, every nonzero factor in a denominator has modulus >=2 sin(pi/N), and every numerator factor has modulus <=2; hence C_sigma<=N(sin(pi/N))^(-(N-1)) by the Frobenius matrix norm. The finite-real upper is not claimed sharp, and the positive extra term is not discarded. For N=2 one has V=[[1,0],[1,1]], C_sigma=(1+sqrt(5))/2. This supplies an actual global rectangular comparison, complementing N5's obstruction. The prescribed field and its degree are fixed; no conclusion for varying-field discriminant budgets or for an arbitrary local Tate nome globalized without justification follows.

### T11.3. A different, exact adelic comparison that retains the target relation

There is a sharp global same-output statement for the precision correspondence itself. On the actual global split group scheme (Z/M) x mu_M over R with K containing zeta_M, use the actual quotient to (Z/L) x mu_L, g=M/L. The formulas T9.2–T9.6 hold globally with U=1 (or the same actual unit equations for a globally given unit and splitting field); trace/g is integral at every prime. Use only the global split group case here so the point metrics are prescribed without a new field construction. Each fiber has exactly g^2 points. The actual pullback duplicates every lower point value across that fiber, so has operator norm g. The normalized trace R_g sums the fiber divided by g and has norm 1. Consequently the k input dual maps and the output map of T9.5 have product norm g^k, with scalar g, at each embedding. For m powers these are g^m, 1, and g^(km), respectively.

Within the kernel-invariant relative-linear class of T9.6, the input maps have norms g^m max_x|a_i(x)| and the output map has norm max_x|b(x)| in the same point metrics (disjoint constant fibers). The tensor equality at each point is alpha=g^m b(x) product_i a_i(x), so the product norm is at least g^((k-1)m)|sigma(alpha)|. The scalar is divisible by g^m integrally: T9.6 holds over every finite local DVR, the unit is primitive, and the global scalar has that divisor. The common-scalar product formula therefore gives normalized archimedean log cost >=km log g, attained by the displayed canonical maps. This is exact for this phase-compatible relative category, not for all rectangular comparisons to an arbitrary split target. Subgroup restriction and quotient transfer are genuinely different. The result is a same-output divisibility/nondegeneracy and norm theorem on actual native group schemes; it does not give the true Hodge metric or independent degree lower bound for the original marked object.

## Exact verification, references, scope and next decisive research

[Exact ECMAScript checker](../computations/CP-T02/check.js), executed in the current ECMAScript environment; reproduce with node computations/CP-T02/check.js. [Output](../computations/CP-T02/output.json). Verified exact cyclotomic polynomial quotient arithmetic, not numerical complex approximations: 2,818 opposite Newton point/support tests, 107 derivative identities, 7,327 antichain intersection cases and 7,327 exact contractions, 135 local-weight symmetries; 1,457 coefficient-expansion checks in finite free cyclotomic rings; 209,753 symbolic unit-exponent multiplication and 209,753 normalized relative trace-linearity checks; 260,555 grade checks, 11,037 trace compositions, 504,468 phase-reduction arithmetic checks and 8,304 cotangent chain/reduction diagnostics. The finite phase checks use the ambient affine characters, not a claim of full actual Galois images. The subgroup Tor and finite-real inequalities have the displayed symbolic proofs; no enumeration of all allowed maps, kernel proof, original W-path computation or real Hodge certificate was performed. No finite sampling is used for the asymptotic theorems.

Provenance: the exact evaluation weights and lower bound in T8.2, the original coarse comparison and determinant/point metric framework are Main CP090-N and T01 with A268 input, not new results here. Opposite-support interpolation, bounded-copy coefficient descent in this actual setting, relative precision transfer optimality, explicit derived subgroup defect, and the finite-real strengthening/upper are the new arguments. Sawin, *Bounds for Matchings in Nonabelian Groups* (2018), doi:10.37236/7520, and Sheshadri, *Coefficient-space computation and arithmetic tensor complexity*, arXiv:2612.00999 (1 Dec 2026), are relevant antecedents: the latter's abstract explicitly treats ring tensor cost and pure-extension asymptotic descent. Our finite-free descent is an elementary exact bounded-copy construction; no general novelty claim or external theorem from those sources is needed. Their full literature overlap was not resolved, and the refreshed major-breakthrough policy precludes a partial-paper campaign.

Dependency audit: initial A54 8f1c4d0a5121deb4cf4b95dead142ee44a94df9e (actual mixed scalar ambiguity; not used in proofs); C44 894424f1931e91d17e74221fd66fab78015f1276 (actual AP208 q-Witt carry and norm discrepancy), refreshed C45 55a23fe11048af61b5bc25ea44879cc7a5f7832f [checkpoint](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/55a23fe11048af61b5bc25ea44879cc7a5f7832f/checkpoints/F0-5c-C45-divided-monic-norm-and-forward-obstruction.md), AP210–211 decisive forward-output exclusion and surviving inverse-factor target (read at refresh; no assertion of new gauge result here). E32 8c119e439dd3316fc788bbf5f0b279b4babcc877 (RA214–216 actual broad/monic/wrapped diagram), H11 6ba74a452e97d6c6a41ea36da26ace1c3d04d148 (AHE51 actual output nondegeneracy and true metric, distinct from T11), Support S-Struct 61b4c4a9e1a50ae7f3fc137f5b025bf09d9dcbf8, S-Dyn e0a9b916c838b321e10769211b99b2e700853399, S12 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2. Other specialists' full new proofs not independently re-certified. Main's CP090 reviewed T01 on its specified ordinary domain, not the original weight-four comparison. No external conjecture, absolute arithmetic base or announced target assumed.

Atlas: AT-0 exact split controls and rectangular/full dimension distinction; AT-1 actual finite p-power Tate coefficients on each of the three genuine charts (arbitrary U retained, not actual higher Sym4 gauge); AT-2 wild torsion and precise refinement/subgroup defect (not the full dyadic marked representation); AT-5 wrong target/linear versus norm path; AT-6 derived relative cone and genuine common scalar. The higher original both Frobenius endpoints, supported ideals, both marked nullhomotopies, W/deck paths, true Hodge metrics, A54 remaining bit and independent arithmetic positivity are not supplied by these results. No parent gate passed. No major completed breakthrough under current notification threshold.

Next decisive objectives (remain within T charter):
1. F0.7b-M/T: broaden the sharp restriction rate beyond the split diagonal, using actual flag-compatible maps A270 and nonsplit targets. Determine the low-rate pressure tradeoff or a new complete subtheory on actual relations, rather than only repeatedly optimizing split interpolation. Audit T7–T8 first.
2. F0.7a-R/derived F0.7b: retain the norm determinant and both genuine W torsor paths as operations on the same relative tensor geometry; use C45's surviving low-contact inverse factor rather than the excluded forward-output strategy. Seek a marked derived tensor restriction with a nonzero true detector and precise transfer on the full overlap, or a decisive obstruction. T9–T10's derived phase and individual-mark failure explain why ordinary subgroup/quotient arrows alone are insufficient.
3. Adelic F0.7b: narrow the genuine real-norm gap T11.4–5 on the actual point-metric domain; then work with true equivariant Hodge/line metrics and fixed original marks, paying all field and auxiliary-rank costs. Use T11.3 relative transfer only where the actual target and norm are the same.
4. G-Amp/F0.5c: coordinate a genuinely nonzero surviving supported output with C/E/H, and establish an independent arithmetic lower estimate on that output, not on a substituted point metric. The original higher comparison and uniform critical size remain open.
