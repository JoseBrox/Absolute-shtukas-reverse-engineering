# CP090-N — Conductor-weighted restriction pressure, interpolation and native descent

**F0.7b-M/T, supporting G-Amp and adelic comparison.** Main/D, baseline CP089 main 073246d15940255343820180f8755412f06e6383, 14 December 2026. Direct input: T's [CP-T01](../../checkpoints/CP-T01-native-hopf-conductor-and-pressure.md), originating pin 735a3f92665ba312e2f8386dc2519d17bfb1f78e, especially T1–T6; A268 [actual finite Tate Hopf coefficient](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf655865f8ceed06d88e98b03589b40447acf38/checkpoints/CP-A51-native-graded-packet.md); CP086-G and CP088-T. Credit T for the actual multipartite multiplication tensor, conductor formula, integral saturation argument, coarse convolution and nonsplit obstruction; A for the native group scheme/Cartier duality. We strengthen the arithmetic rectangular restriction bound and give an actual native descending full-exponential-rate construction. The general evaluation-lattice, interpolation and product-formula tools are classical; no priority claim. No external ATG/ACH or target conjecture is a premise.

## N1. A Frobenius-order pressure inequality from the actual evaluation lattice

Let O be a DVR, K its fraction field, with fixed normalized valuation v (in the actual applications v(p)=1). Let L be a commutative finite free unital O-order of rank b with split generic algebra K^b. Denote the actual evaluation inclusion by E:L->O^b, the primitive generic idempotents by e_j, the coordinate characters by chi_j. The characters are integral by normality and primitive by chi_j(1)=1. Let d_j be the conductor depths of e_j as in T2, d_* = max d_j. Let a_1,...,a_b>=0 be the normalized Smith exponents of E.

Assume L has an actual perfect associative Frobenius pairing, meaning an O-linear functional lambda:L->O with (x,y)->lambda(xy) unimodular. No chosen abstract equality of determinants can replace this hypothesis. Over K the Gram form is diagonal in the e_j basis with nonzero diagonal entries lambda(e_j). Perfection gives the **exact** ideal test

$$
u e_j\in L\iff u\lambda(e_j)\chi_j(L)\subset O
 \iff u\lambda(e_j)\in O .
$$

Since the character has image O, v(lambda(e_j))=-d_j. The Gram determinant in an actual integral basis is det(E)^2 times the product of lambda(e_j). Therefore

$$
2\sum_i a_i=\sum_j d_j.
\tag{N1}
$$

This is equality for the actual pairing and evaluation lattice, not a degree estimate on a different comparison.

For integer k>=2 put ell=k+1. Use T1's k-input multiplication tensor. Let m tensor copies of L's multiplication tensor, repeated in h direct-sum blocks, admit independent integral factor maps to alpha D_s^(ell), the size-s split diagonal, with scalar c=v(alpha)>=0. Then for every t>=0,

$$
\boxed{\quad
s\le \ell h \left(\sum_{i=1}^{b}e^{-t a_i}\right)^m
       \exp\left(\frac{t}{\ell}(m d_*+c)\right).
\quad}
\tag{N2}
$$

**Proof.** Diagonalize the actual lattice inclusion E over the DVR. In the adapted integral basis u_i of L every coordinate chi_j(u_i) has valuation at least a_i. Using lambda as an integral output-site identification of L with its dual, the entries of the resulting symmetric ell-way tensor are lambda(u_{i_1}...u_{i_ell}). Each is a sum over primitive points of products of the evaluations times lambda(e_j); hence its valuation is at least sum a_{i_r}-d_*. Under tensor powers this estimate sums exactly, with a_i word weights and -m d_*. For h direct-sum blocks the mixed-block entries vanish.

Let W=(m d_*+c)/ell. In each input or output site take the integral free submodule spanned by words of total weight at most W in each of the h blocks. Every coefficient with none of its factors in these low submodules has valuation strictly greater than c. Apply the integral factor maps, saturate the images of the low submodules in the target free modules, and project to their free quotients. In the quotient tensor the equality implies that alpha times the projected diagonal belongs to alpha times the maximal ideal. Cancellation in this free module followed by reduction is legitimate. The residue-field diagonal slice lemma of T4 gives s at most the sum of the ell saturated ranks, at most ell times the number of low words across h blocks. The proof of that lemma works in finite characteristic: a row-reduced basis of a covector annihilator has a sum with all its pivot coordinates nonzero, giving the induction on number of sites. The exponential Markov count of the low words gives (N2). QED.

In particular if log h_m=o(m) and liminf log s_m/m>=log b (full exponential output rate), differentiation of the log bound at t=0 gives

$$
\liminf_m c_m/m \ \ge\
\max\left(0,\frac{\ell}{2b}\sum_j d_j-d_*\right).
\tag{N3}
$$

Indeed the derivative of log(sum exp(-t a_i)) is -mean a_i at zero. On any subsequence with c_m/m below the indicated positive bound by a fixed amount, a sufficiently small fixed t>0 gives a strict exponential deficit. This uses (N1), not a sampled pressure inequality. If all conductors equal d, the rate is (k-1)d/2. For a generically nonsplit order with a perfect integral pairing, make one actual finite splitting extension in the proof of the **lower bound**; the normalized scalar valuation does not change. The lower bound therefore holds for any original integral restriction as well. This does not construct split-point maps before descent.

## N2. Exact evaluation weights for the actual Tate coefficient

For A=Z_p, N=p^n, B=A[r]/(r^N-p), q=p^D U, D=2d, use A268/T1's actual coordinate algebra (Cartier dual identified by the actual perfect Hopf pairing)

$$
E=\prod_{a=0}^{N-1} B[x_a]/(x_a^N-U^a).
$$

The monic algebra on each component has the coefficient functional of degree N-1; the pairing (x,y)->lambda_a(xy) is perfect, with a triangular unit-antidiagonal Gram matrix in the monomial basis. Take their sum on the product. This is an actual ungraded output-site isomorphism; no homogeneous lambda is needed for lower bounds on the smaller native graded class. Choose a splitting DVR O containing r, a root of U and zeta_N. Each primitive idempotent has coefficient of degree N-1 equal to (unit)/N. All d_j=n as in T2.

We can compute the whole evaluation spectrum rather than just its mean. For one component choose a unit root beta_a, enumerate the actual points beta_a zeta_N^i for i=0,...,N-1, and use the integral monic Newton basis

$$
u_j(X)=\prod_{i=0}^{j-1}(X-\beta_a\zeta_N^i),\quad 0\le j<N.
$$

Put D_j=u_j(beta_a zeta_N^j), and

$$
s_j=v_p(D_j)=\frac{1}{\varphi(N)}\sum_{d=1}^{j}p^{v_p(d)},\quad s_0=0.
\tag{N4}
$$

Here the valuation of 1-zeta_N^d follows from the cyclotomic polynomial at 1 for the exact order of that root, all primitive conjugates having the same normalized valuation. The evaluation matrix in this basis is lower triangular; its entire j-th column is divisible by D_j. Indeed for any nonzero entry at row i>=j the consecutive j differences i-j+1,...,i contain at least floor(j/p^a) multiples of each p^a, while 1,...,j contain exactly those minima. Summing the corresponding positive valuation increments gives the inequality. The normalized matrix after dividing columns by D_j is integral triangular with diagonal one. Thus it is unimodular, and the increasing s_j are exactly the evaluation Smith exponents. The top component label gives each weight multiplicity N. This is also the actual Fourier evaluation spectrum of S10.3, independently derived by monic interpolation.

The total valuation s_(N-1)=n follows from the derivative of X^N-1 at one root. The symmetry v(1-zeta^d)=v(1-zeta^(N-d)) gives

$$
s_j+s_{N-1-j}=n,\qquad
\frac1N\sum_{j=0}^{N-1}s_j=n/2.
$$

Consequently N2 becomes, for the actual T1 multiplication tensor,

$$
s\le (k+1)hN^m
   \left(\sum_{j=0}^{N-1} e^{-t s_j}\right)^m
   \exp\left(\frac{t}{k+1}(mn+c)\right).
\tag{N5}
$$

In particular the full exponential rate 2 log N for fixed N,k and subexponential copies requires

$$
\boxed{\liminf_m c_m/m\ge \frac{(k-1)n}{2}.}
\tag{N6}
$$

T4's earlier general lower slope rho≥1/N gave the weaker universal bound (1-1/N)(k-1)/2. Here the exact evaluation-lattice weights give linear growth in the wild root exponent n, regardless of the actual unit phase U. The two estimates are different: T4's monic shift lower bound is still a valid calculation without choosing splitting coordinates. N6 applies to actual original graded maps and to arbitrary ungraded maps after any finite splitting DVR extension. T3's actual coarse order L_m=(E^tensor m)_0 differs by the bounded comparison r^(N-g)E_m⊂L_m⊗B⊂E_m; using p instead of r^(N-g) costs at most one unit of normalized valuation and is homogeneous. Thus the asymptotic bound also applies to the actual ordinary coarse multiplication tensors (not the separate coarse tensor powers with growing carry). No full original marked gauge is inferred.

## N3. Constructive rectangular interpolation after splitting

A major distinction from T2's full-dimensional clearing is that subexponentially fewer output points need not force full interpolation on every point. Keep the actual unit roots and integral Newton bases of N2. On m factors use their products on each actual top tuple; the full point set has b^m=N^(2m) points. Label the lower root indices by a word j=(j_1,...,j_m), and its denominator weight w(j)=sum s_(j_i). The evaluation matrix on a fixed top tuple is the tensor product of the preceding triangular matrices. Its columns are divisible by the corresponding products of D_(j_i); the normalized matrix is triangular with diagonal one in any ordering extending coordinatewise order.

Let S be **any** subset of the actual split points, and let t bound w(j) on S. On each top component choose precisely the Newton columns with the indices of S in that component. The corresponding selected row/column submatrix of the normalized evaluation matrix remains triangular integral with diagonal one; its inverse is integral (finite triangular elimination). Between distinct top tuples evaluations vanish. Choose scalar a in O with valuation at least t. Solving this triangular system gives an actual O-linear map

$$
J_S:O^S\to E^{\otimes m}\otimes_B O,\qquad
\operatorname{ev}_S J_S=a\,\operatorname{id}.
\tag{N7}
$$

In detail the inverse of the normalized matrix is integral, and each required coefficient is multiplied by a/D_word, which is integral by the weight bound. This uses the real interpolation equations on selected points, not projection to the generic split diagonal of the full order. Taking on the k input sites the dual maps of J_S, and output evaluation at S, gives precisely a^k times the split diagonal tensor of size |S|. Products have the desired coordinate values because evaluation is an algebra map. Thus, over the splitting DVR, every threshold t gives a one-copy restriction with clearing at most k t if t is in the value group (otherwise round up to an allowable scalar). In particular one may take all top tuples and root words with w<=t; this gives an explicit rectangular lower construction in terms of the SAME spectrum as N5. It is not a full characterization of the asymptotic tradeoff.

## N4. Full exponential rate after actual Galois and divisor descent

The preceding interpolation uses a splitting chart. We now construct native restrictions before that final base extension, preserving the actual ordinary root grading, at a **strictly better asymptotic clearing rate than full-dimensional T2**.

Fix N,U,D throughout the amplification. Let K'=Q_p(r,U^(1/N),zeta_N), a finite Galois splitting field over K_0=Q_p, with O its integer ring and Gamma its actual Galois group. Its degree H=|Gamma| is fixed in m and at most N^2 phi(N), since over the cyclotomic field adjoining the two Kummer roots has degrees at most N each. It splits the generic *coarse* L_m=(E^tensor m)_0 as well: the integral basis of T3 identifies their generic spaces over K'. The actual generic point set is H(q,N)^m, with its arithmetic phase action as in A268 (a,b)->(a,chi b+a kappa_N(q)). In the proof any actual enumeration of primitive points by the Newton labels is allowed; the Galois group permutes this set and retains the actual coefficient extension. No assumption that the unit period U is a power or that the full ambient affine group equals the actual image is made.

For uniform random points of the full set, the weight W_m is a sum of m independent uniform variables from the list s_j in [0,n] of mean n/2. For t>0 convexity on [0,n] gives

$$
\mathbb E\exp(t(s_j-n/2))\le\cosh(tn/2)\le\exp(t^2 n^2/8).
$$

The last inequality follows by integrating tanh x<=x for x>=0. Markov's inequality and optimizing t give
Pr(W_m>mn/2+u)<=exp(-2u^2/(mn^2)).
Use the threshold

$$
w_m=mn/2+n\sqrt{m\log(2H)/2}.
$$

Let S_0 be the points of weight at most w_m. Define S as the intersection of all Gamma translates of S_0. It is Gamma-invariant, and the union bound gives |S|>=b^m/2. Crucially this does not assert that a Newton ordering or its weights is Galois-invariant. Each translate has the same cardinality, which suffices. The number s_m of actual Gamma-orbits in S satisfies

$$
b^m/(2H)\le s_m\le b^m .
\tag{N8}
$$

This is full exponential rate for fixed N and field.

**Integral descent.** Use the actual invariant order L_m over A. The map L_m⊗_A O⊂E^tensor m⊗_B O has the basis exponents in T3; multiplication by p carries the right lattice into the left. Therefore N7 with one extra p gives an O-linear interpolation map into L_m⊗O with scalar

$$
a_m=p^{\lceil w_m\rceil+1}\in A.
$$

On S form the sum of its conjugate maps under the actual Gamma actions on O^S and L_m⊗O. All maps are integral; the sum is equivariant and its evaluation on S is H a_m times the identity, because the evaluation map is equivariant and a_m is fixed. No division by H is used. Restrict to invariants. Since L_m is A-free, (L_m⊗O)^Gamma=L_m. And (O^S)^Gamma is the product over the actual orbits of O^{Gamma_x}, the integer rings of the corresponding local fixed fields. Each has a primitive unit 1 as an A-vector, hence has an A-linear functional sending 1 to 1 (extend the primitive vector to a free A-basis). In the invariant domain choose the vector 1 on one orbit and 0 on all others. Interpolate these vectors by the equivariant sum and restrict to the original order; their evaluations on the selected orbits are H a_m times the indicated constants. Output evaluation followed by the chosen A-linear functional on each orbit returns their exact products. This gives a **single actual A-linear independent-factor restriction** from the multiplication tensor of L_m to the split diagonal of size s_m with scalar (H a_m)^k.

Now lift to the full graded native B-coefficient. The actual inclusion B⊗_A L_m -> E^tensor m is homogeneous (the invariant basis has grade zero); p times E^tensor m lies in its image. Restrict all k dual input sites along that inclusion and use multiplication by p into B⊗L_m on the output. This sends the actual multiplication tensor to p times the scalar-extended coarse multiplication tensor. Then base change the just-constructed A-linear factor maps to B, with trivial target grades. All these maps are genuine degree-zero B-linear maps. The resulting comparison uses **one** copy and scalar

$$
\alpha_m=p(Ha_m)^k\in A,\qquad
c_m=1+k(\lceil w_m\rceil+1+v_p(H)).
\tag{N9}
$$

The temporary splitting extension was used to construct equivariant maps; the final maps are on the original coefficient and trivial-grade target, not on a substituted split field. The finite degree, orbit-count loss and norm-sum scalar charge are all explicit. No arbitrary Galois descent of the optimal full-dimensional T2 maps is assumed.

Combining N6 and N8–9, define the clearing rate as the infimum of limsup(c_m/m) over sequences of actual T1 native graded independent-factor restrictions with log(s_m)/m tending to 2 log N and log(h_m)/m tending to zero. For fixed k,N it lies between

$$
\boxed{\frac{(k-1)n}{2}\ \le\ \text{rate}\ \le\ \frac{kn}{2}.}
\tag{N10}
$$

Here the upper endpoint is a proved limsup construction; the lower bounds all admissible sequences. T2 requires kn for an actual full-dimensional one-copy split output after splitting. Thus full exponential rate is strictly different from exact full dimension, and the native construction realizes the distinction without replacing the original coefficient by a split one. The gap n/2 remains; neither endpoint is asserted optimal. In the upper construction H, its valuation, and w_m are explicit if root order/field vary; the asymptotic claim fixes them. The target collapses each Galois orbit to a constant output, with rank loss at most H; it does not preserve all original marks, coproduct or phase as an isomorphism of Hopf algebras. T5's exact full-rank nonsplit obstruction remains valid. This is a native arithmetic tensor restriction in the explicitly permitted T1 category, not an actual comparison of C/E's original higher supported objects.

## N5. Actual global finite-real lower bound for rectangular comparisons

Use T6's actual global root-group order R[X]/(X^N-1) over a fixed cyclotomic number field K containing all Nth roots, R=O_K, or its product of N copies giving the split Tate-type group scheme. Denote its rank by b=N or b=N^2. The generic point metric and dual metric at each embedding are the ones independently specified in T6. These are not the original Hodge metric; the statement is for this actual global root coefficient. Fix N>=2,k>=2. Let h_m copies of the m-fold tensor admit global integral independent factor maps f_(i,m) into a size-s_m diagonal with common scalar alpha_m. Suppose log h_m=o(m) and liminf log s_m/m>=log b. The scalar is integral since the tensor equality has an actual primitive diagonal coefficient.

At each prime over a rational p|N the monic coefficient pairing is perfect and every conductor depth, in v(p)=1 units, is v_p(N). N3 applies even when N is not a pure p-power; its proof uses only the actual evaluation determinant and conductor, not the special N4 weights. Thus

$$
\liminf_m v_{\mathfrak p}(\alpha_m)/(m e_{\mathfrak p})
\ge \frac{k-1}{2}v_p(N).
$$

At every embedding the multiplication map from the Hilbert tensor of the k point-coordinate spaces to the point-coordinate output has operator norm one: it keeps precisely the matching-index coordinates. The same holds for any tensor power and any direct sum of copies, with the point metrics. The nonzero target diagonal has the same norm. Hence the actual tensor equality and the tensor-product operator-norm inequality give product_i ||f_(i,m)||_sigma>=|sigma(alpha_m)| (dualizing the input maps does not change the norm). Applying the product formula to the common global scalar and summing the fixed finitely many bad primes yields

$$
\boxed{
\liminf_m\frac1{m[K:\mathbb Q]}
\sum_{\sigma:K\hookrightarrow\mathbb C}
\log\left(\prod_i\|f_{i,m}\|_\sigma\right)
\ \ge\ \frac{k-1}{2}\log N .
}
\tag{N11}
$$

Indeed the normalized weights of primes over a given p are [K_p:Q_p]/[K:Q] and sum to one; the contributions from other primes are nonnegative. This is a genuinely simultaneous finite–real obstruction to achieving full exponential output rate with sublinear arithmetic norm cost, on actual native global group coefficients. It strengthens the scope of T6, which considered only exact full dimension and no rectangular loss/copies. No archimedean upper bound for the Newton interpolation maps, no free global descent of the local construction N9, and no global comparison for an arbitrary local Tate nome or the original supported Hodge object is claimed. The prescribed field is fixed; varying fields require their actual overheads. This is an independent useful finite–real comparison theorem on its domain, not the missing Diophantine degree inequality.

**Additional precise T6 globalization fact.** For a fixed number field and any generically split locally free order of T6, let J=intersection of the primitive conductor ideals. The tensor power has intersection J^m, by the local pairwise-additive conductor profiles and taking the largest depth. Choose once finitely many integral ideals representing every class of the inverse ideal class group and a representative C_m of [J]^{-m}. Then J^m C_m=(a_m) is principal integral, with log norm of C_m bounded independently of m. Use a_m on each input idempotent row and evaluation on output, as in T6. The actual global full-dimensional comparison at scalar a_m^k is integral and attains archimedean log cost k log Norm(J^m C_m)/[K:Q]. Thus the sharp asymptotic signed log cost is k log Norm(J)/[K:Q] even for nonprincipal J: the class obstruction can persist at exact finite levels but contributes bounded overhead for fixed field/order. This uses the classical finiteness of the ideal class group, not a free principal generator at every place; no uniform varying-field bound without a representative norm budget.

## Verification and next task

[Exact focused checker](../../computations/CP-090/check_conductor_pressure.js) and [output](../../computations/CP-090/output.json): 15 prime-power profiles/determinants, 8202 Newton column valuation cases, 343 dual weight symmetries, 24287 selected product-grid interpolation zero/divisibility cases, 18 affine orbit intersection tests with 57516 member checks and 12 nontrivial invariant subsets. The orbit tests use the full ambient affine permutation group as a diagnostic, not a claim about a fixed actual Galois image. The proof of descent is the actual equivariant sum and integral invariants above. The checker also records the separate AP209 parameter-window tests. No finite sampling proves N2/N10/N11; the displayed general proofs do. No computation of an entire splitting field, formal kernel replay, all-place upper construction for the original Hodge metric or genuine higher supported comparison.

These results justify the T programme as a constructive native multipartite geometry. Next sharpen the rectangular cost gap in N10, seek genuine phase-preserving/derived marked restrictions rather than only orbit-collapsed outputs, and derive useful actual global upper or nondegeneracy bounds. The native restriction theorem applies to the specified finite Hopf and global root orders; it does not prove that the original weight-four marked maps admit such a realization. Independent review and a careful comparison with existing asymptotic ring tensor complexity and classical interpolation/conductor literature are needed before claiming novelty. No new major conjecture proved.
