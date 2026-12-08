# CP-047 / CB19–22 — Modular logarithmic jets as a relative exterior detector

**Status.** A nonzero algebraic relative de Rham detector of the selected exterior lines, with effective all-prime coefficient bounds and an independent two-sided real norm comparison. The detector realizes the collision enlargement geometrically, but does **not** give the independent arithmetic lower bound of CB16. In particular we do not identify a moduli-space differential with a fiberwise motivic period, and no AP4 or abc deduction is made. The arithmetic comparison with the full integral relative regulator remains open.

Use the notation of CB9, CB13–16, and the AP19 residue normalization on the indexed rational space. Distinguish the integral collision divisor A_col of CB14 from theta constants below. Write s=min(a,b), x=s/c, h_infty=log(c/s), and relabel the torsion points by the real chart, so that cusp 0 is the isolated channel s. The two other channels are active. In rank two let e_k=eta_k wedge xi_k, where eta_k is the sum of all three normalized residue directions and xi_k is the difference of the two colliding ones. In rank one let e_k=xi_k. Write r=dim W_k (1 or 2), m=k+2, d=m/2. All section computations use the even-weight, rational level-two quotient. They can equally be pulled back to a fine level-four curve; the formulas concern even tensor powers and descend through the sign.

## CB19. Normalization audit and actual relative de Rham section

**Correction to AP29's displayed scalar (not its valuation or nonvanishing conclusions).** Kings, arXiv:1304.7161v2, §2.2.3, the proof of Theorem 5.2.2, and Corollary 5.2.3 use the canonical rational conversion from TSym to ordinary Sym: the algebra map in the other direction sends the ordinary monomial e^k to k! e^[k]. Thus, in the ordinary Sym normalization of the published residue formula already used in AP19, the raw projected divided-power moment must be divided by k!. The AP29 calculation of the raw moment gives -2^(k+2) F_k(t) before division by the smoothing coefficient -4(C²-C^(-k)), after the appropriate smoothing factor has been separated. Inserting the tensor conversion in that calculation gives, with the orientation of xi_k fixed as in AP29,
$$
\log_p\kappa_{p,k}=\frac{2^k}{k!}F_k(t),\qquad
u_k^*=\frac{2^k}{k!\,b_k(1-r_k)},\qquad
F_k(T)=\sum_{n\ge1,\ n\ {\rm odd}}\frac{\sigma_{k+1}(n)}{n}T^n.
$$
Here b_k=-4^k B_(k+2)/(2k!(k+2)) and r_k=2^(-k-1)-1 are the **unchanged** AP19 Bernoulli constants. Accordingly the projected logarithm on xi_k is u_k^* F_k(t). The AP29 display with u_k lacking the k! denominator mixes the divided-power moment and the ordinary-power residue convention. One could instead keep divided powers throughout and rescale the residues too. The resulting normalized class is the same. The source pages (PDF indices 10, 36, 41) were inspected directly. This correction has O(k log(2+k)) weight cost; it does not change the unit F_k(t)/t, its valuation, the odd-prime depletion identity, the active dyadic offset or the determinant estimates. This is a normalization audit of the stated AP29 moment calculation, not a new verification of all its arithmetic trace/pushforward steps.

There is an independent way to see the corrected coefficient in the relative geometric class. Use Bannai–Kings, *p-adic elliptic polylogarithm, p-adic Eisenstein series and Katz measure*, Definition 3.4 and Proposition 3.8 ([PDF](https://epub.uni-regensburg.de/13818/1/MP67.pdf), pp. 16–17, inspected): the de Rham realization of the torsion Eisenstein class is represented by the holomorphic character Eisenstein series times the logarithmic differential and the k-fold invariant differential. We use this characteristic-zero theorem, not an ordinary-locus assertion about integral syntomic classes. The motivic Eisenstein symbol and its residue identify the rational normalization with AP19; all constant changes of level-four to level-two cusp parameters are accounted for by normalizing the coefficient of dT/T, where q=T² is the Tate parameter. Equivalently the coefficient of the isolated normalized residue at this cusp is 1.

Let tau be the upper half-plane coordinate, T=exp(pi i tau), and let E_m be the ordinary full-level normalized Eisenstein series of even weight m>=4. Its coefficient of exp(2 pi i n tau) for n>0 is -2m sigma_(m-1)(n)/B_m. Define
$$
f_\eta=E_m(\tau),\qquad
f_\xi=\frac{2^{2-m}}{1-r_k}\left[E_m(\tau/2)-(1+2^{m-1})E_m(\tau)+2^{m-1}E_m(2\tau)\right].
$$
These are the normalized holomorphic coefficients of the relative de Rham sections (orient xi_k consistently). To check this, write the absolutely convergent lattice sum with denominator (i+j tau)^m, summing over (i,j) != (0,0). The three nontrivial half-period characters are (-1)^j, (-1)^i, (-1)^(i+j). Their sum is 4 times the indicator of the even sublattice minus 1, hence its lattice sum is (2^(2-m)-1) times the unweighted sum. This is the row sum 1+2r_k of the residue matrix after the common scalar b_k. For the colliding difference, the character is (-1)^i(1-(-1)^j). Its parity sublattice expansion is 2^(2-m) times the lattice sum at tau/2, minus (2+2^(2-m)) times the sum at tau, plus 2 times the sum at 2tau. Normalize by 1-r_k, as prescribed by the residue difference in the other two channels. This proves the formulas without an unproved identification of a p-adic period with its real counterpart.

For n odd the coefficient of T^n in f_xi is
$$
-\frac{2m\,2^{-k}}{B_m(1-r_k)}\sigma_{k+1}(n)
=u_k^*\sigma_{k+1}(n).
$$
For even n it is zero by the divisor-sum recurrence at 2. Thus f_xi=u_k^* T (d/dT) F_k(T). Its formal scalar primitive with zero constant at this cusp is exactly the corrected AP29 expression. At each of the other cusps choose the relabeled half-period basis and the same width-two parameter. The sum has constant 1 and no odd coefficient. The difference there is isolated minus moving, or its negative: its constant is ±1, and its coefficient of the first power of the local parameter is ±u_k^*/2. Indeed the isolated character is invariant under tau -> tau+1, the other two exchange, and their difference has first coefficient u_k^*. The first coefficient in each chart is nonzero. These statements use the common Tate frame at that cusp, not a global split Tate frame.

For clarity, the geometric Hodge factor needed by A15 is also explicit. Put A=theta_2^4, B=theta_3^4 (not A_col); x=A/B and B-A=theta_4^4. The classical theta-constant identities give
$$
T\frac{dx}{dT}=B x(1-x),\qquad x=16T+O(T^2).
$$
For example the first equality also follows from the hypergeometric equation for K(x), the Wronskian of K(x) and K(1-x), and T=exp(-pi K(1-x)/K(x)), B=4K(x)^2/pi². On the compactified level-two parameter line X=P^1, the even Hodge weight-two line is O(1): B is a nonvanishing frame on the finite x-chart, and A is a frame at infinity. This follows from the theta transformation formulas, the simple cusp zero of B at infinity, and the lambda Hauptmodul. Hence
$$
f_\eta=B^d P_k(x),\qquad f_\xi=B^d Q_k(x),\qquad P_k,Q_k\in\mathbb Q[x],\quad \deg P_k,\deg Q_k\le d.
$$
In the chosen orientation P_k(0)=1, Q_k(0)=0, Q'_k(0)=u_k^*/16. The basis A^j B^(d-j), 0<=j<=d, and its triangular q-expansion (first coefficient 16^j T^j) show rationality. The uniformization of the Legendre differential omega=dz/y gives real period 4K(x), so the weight-two frame B corresponds to omega² up to the fixed sign in the 2 pi i invariant-differential convention. In particular the relative de Rham section in the Legendre chart is, up to that common convention-dependent sign,
$$
Q_k(x)\omega^k\otimes\frac{dx}{x(1-x)}
=-\frac{Q_k(x)}x\omega^k\otimes d\log(1-x).
$$
The second equality is the exact higher Hodge polynomial factor of the companion form beta of A77. Its divided coefficient has nonzero constant Q'_k(0). It identifies a genuine *relative differential*, not a horizontal splitting of the actual integral extension on every fiber. In particular integration in the scalar Tate quotient is not a construction of the global filtered primitive. It supplies A-003 with a more precise comparison target than a formal divisibility assertion.

## CB20. Actual algebraic logarithmic-jet exterior and finite saturation

Write D={0,1,infty} on X. Take the algebraic bundle of order-d logarithmic jets of O(d) for the pointed curve. Explicitly, on the finite chart use the vector of differential operators
$$
j_d H=(H,D_xH,\ldots,D_x^d H),\qquad D_x=x(1-x)\partial_x,
$$
on the polynomial coefficient in the indicated line frame. On the reciprocal chart y=1/x, replace H by y^d H(1/y) and D_x by D_y=y(1-y)partial_y. These are valid log tangent frames on their respective charts. The change of frame for the line is invertible on the overlap, and D_x=(1/y)D_y there. The change of each successive jet is triangular in lower jets with invertible diagonal (iterated Leibniz rule), with integral Laurent-polynomial entries and integral inverse over Z. This describes the specified integral log-jet model even at 2; it is not an assertion about a prismatic realization of the higher extension on a bad model.

Define a rational linear map from the indexed exterior line L_k=det W_k at a rational point of the open parameter curve by sending its basis e_k to V_k(x), where
$$
V_k=
\begin{cases}
j_d P_k\wedge j_d Q_k,&r=2,\\
j_d Q_k,&r=1.
\end{cases}
$$
This is the exterior of the jets of actual normalized universal de Rham representatives from CB19, not a cup product of two classes in Ext^1 on a fiber. Its relative parameter is part of the construction.

**Theorem (zero divisor and saturation).** The map from the constant line over X_Q to the indicated jet bundle or its exterior power is nonzero everywhere off D. Its common zero divisor is exactly D for r=2, and exactly {0} for r=1. In rank two all the minors have at least one cusp factor because the positive jets vanish at a cusp. The first minor has precisely one cusp factor: at 0 use P(0)=1, Q(0)=0, Q'(0)!=0, and at the other cusps use the nonzero first coefficient from CB19 in their local Tate frames. Multiplying both sections by a common unit and changing the log derivation by a unit preserves this order. In rank one the cusp constants and first coefficient give precisely the zero at 0. At an interior point, ordinary derivatives up to order d of a polynomial of degree at most d determine the polynomial, and changing to log jets is an invertible triangular operation because D_x has nonzero coefficient. P,Q are linearly independent by their expansions at 0. Consequently the wedge cannot vanish there, and neither can the full jet of Q. These arguments work at all geometric characteristic-zero points, not merely the real locus.

In particular the saturated image over Q is O(D) in rank two and O({0}) in rank one. The **partial saturation at the isolated cusp only**, O({0}), maps regularly and injectively as a sheaf into that same bundle via division by the local equation of cusp 0. This geometrically realizes the particular modification of CB14 rather than saturating all three channels and counting their full depths again. In rank two the partial line is still nonsaturated at the other two cusps.

**Effective coefficient and all-place bounds.** There is an explicit weight-dependent integer H_k clearing the coefficients of both polynomials (and both reciprocal polynomials), with logarithmic coefficient sizes and log H_k at most O(k² log(2+k)). To prove this, use the first d+1 coefficients of the theta basis above. Each is bounded by exp(O(d log(2+d))), using the integral theta sums, products of O(d) factors, and truncation at d. The coefficients of the two Eisenstein series through d have common denominator and logarithmic numerator size O(k log(2+k)), by the rational Bernoulli bounds of AP20 and sigma_(k+1)(n)<=n^(k+2). The triangular system has determinant product_j 16^j; Cramer's rule gives the asserted common denominator and numerator bound. Iterating D_x d times increases the degrees to at most 2d and logarithmic coefficient sizes by O(d log(2+d)); wedge minors have degrees at most 4d. Enlarge H_k if necessary to clear these as well. Division by x, 1-x or their product where indicated also has this bound, by polynomial division by monic linear factors and cumulative sums of coefficients.

On each of the two charts divide all coordinates of V_k by the equation of its full zero divisor there (x(1-x) in rank two; x in rank one in the x-chart, 1 in the y-chart). The resulting coordinates have no common root in characteristic zero. After multiplying by H_k write them as integral polynomials M_i. Choose one nonzero M_0. If constant, use its absolute value as R. Otherwise choose a bounded linear combination M'=sum_i t^i M_i without a common root with M_0. For every root of M_0 the polynomial in t is nonzero; hence at most (number of coordinates-1)deg M_0 integers are excluded. Testing the next integer suffices. The resultant R=|Res(M_0,M')| is nonzero and belongs to the ideal generated by the M_i in Z[x], by the Sylvester adjugate identity. Its logarithm is O(k³ log(2+k)), using the bounded degrees, coefficient sizes and the bound t=O(d³). Do this on both charts and take the product of their resultants. It follows at every prime p and every integral input z on either chart that
$$
|R/H_k|_p\le \max_i |M_i(z)/H_k|_p\le |1/H_k|_p .
$$
Thus the full divisor, including the precise cusp order, is seen by a uniform finite-place estimate with total exceptional log cost O(k³ log(2+k)). No good-reduction hypothesis on the particular rational x was needed. This is a statement about the specified logarithmic polynomial model. The geometric weight-two line also has the stable Hodge comparison of CB13/AP16 (bounded dyadic error, multiplied by the weight); neither argument identifies the integral log-jet model with an integral motivic extension or its original-model filtered lattice.

## CB21. Real lower comparison and exact partial arithmetic modification

Retain the growing subsequence k=4,8,12,... of even weights at the same AP20 cutoff K_*. This removes at most half the large weights and does not change the conductor per retained weight or the asymptotic growing rank. For this subsequence m=k+2=2 mod 4, so B_m>0. At tau=iY, Y>=1, the full-level E_m is between 0 and 1: the Fourier coefficients after the constant are negative, and E_m(i)=0 by the weight-m transformation under tau -> -1/tau. All series converge absolutely, and E_m increases as Y increases.

Write O_m(T)=sum_{n odd>=1}sigma_(m-1)(n)T^n. On 0<T<=exp(-pi), O_m>=T and T O'_m>=T. With D_T=T partial_T,
$$
E_m D_T O_m-O_m D_T E_m\ge T/2.
$$
If E_m>=1/2 use the first term and D_T E_m<=0. Otherwise -D_T E_m>=2(1-E_m)>1, because every nonconstant term has even exponent at least 2. This gives the bound from the second term instead. The first minor P D_xQ-Q D_xP is u_k^* times this Wronskian divided by B^(2d+1), by the chain rule in CB19. Since 1<=B<=theta_3(i)^4 and u_k^* has logarithmic rational height O(k log(2+k)), this yields a lower norm bound exp(-O(k log(2+k)))T on V_k. In rank one use Q=u_k^* O_m/B^d instead. For the upper bound use CB20's coefficients on 0<x<=1/2: every jet of Q is divisible by x, so every coordinate of V_k is bounded by x exp(O(k² log(2+k))). The theta expansion and positivity on this range give T comparable to x with absolute constants. Use the Euclidean coordinate norm in the displayed frame (and the induced exterior norm); if transporting the pure Hodge frame, the additional AP16 log factor is O(k log(2+h)). Therefore, independently of CB9's real period calculation,
$$
\log\|V_k(x)\|=-h_{\rm infty}+O(k²\log(2+k)+k\log(2+h)).
$$
The actual exterior regulator norm on e_k from CB9 has the same leading term with its own weight errors, so the two norms are comparable in both directions. No claim is made for uniformity of the first-minor lower bound for k=2 mod 4; those weights are not needed for this new detector.

On the base P^1_Z the section (s:c) pulls back the integral divisor {0} to (s), exactly: a local equation on the x-chart is x, and where c is divisible by p use the reciprocal chart where the divisor is absent. Thus the pullback of O({0}) in the original constant rational basis has lattice s^(-1) Z. Apply the same reduced modification at each active prime, i.e. multiply this lattice by R_*. Equip the resulting line with the real metric pulled back from the above jet exterior. This specified geometric arithmetic line G_k=(R_*/s) Z, mapped via 1->V_k(x), has
$$
\log\operatorname{covol}(G_k)=\log R_*-h+O(k²\log(2+k)+k\log(2+h)).
$$
CB16 bounds the actual determinant lattice J_k between D_k^r(R_*/A_col) Z e_k and G_*^(-r)(R_*/A_col) Z e_k, and A_col/s in {1,2}. Hence the isomorphism of rational lines via the de Rham jet map compares the prescribed relative determinant and G_k with combined positive finite log cost at most r(log D_k+log G_*)+O(log 2), and the independent real comparison just proved. The extra exceptional geometric jet saturation bounds of CB20 are also sublinear in total: the sum of O(k³ log(2+k)) through K_* is O(K_*^4 log(2+K_*))=o(h). This construction matches the same selected exterior geometry, conductor and full-height determinant with controlled arithmetic norms; it is not a new lower bound independent of the height deficit.

## CB22. Why this detector alone cannot provide the missing independent lower bound

The partially saturated geometric image is a positive-degree line O({0}), of degree 1, over X_Q. There is no nonzero everywhere-regular map from it to a trivial bundle, nor more generally to any bundle of nonpositive maximal slope: any nonzero map from this line has an image whose saturation has degree at least 1. In particular, trying to turn CB20 into an integral scalar detector by a regular universal pairing into a fixed trivial line annihilates the image. A rational pairing avoiding this obstruction must have a pole somewhere (or have a positive-degree target). Such a pairing requires a new uniform arithmetic norm estimate; bounded coefficients, analytic nonvanishing on the real interval, and division by a local collision parameter do not prove that estimate. Deep contact with a pole cannot in general be paid for just by reduced residue support.

The known line G_k is geometrically nontrivial and its lower determinant calculation still contains log R_*-h. This is exactly the same deficit as CB16, not the independent lower bound asked of D. The degree obstruction rules out this particular fixed regular zero/nonpositive-degree target shortcut, not all derived, arithmetic or parameter-dependent constructions. A nonzero universal de Rham jet map also does not identify the full filtered arithmetic regulator with that map or transport its integral geometric filtration over bad primes. Those are independent tasks. The useful new interface is the actual modular section, its explicitly normalized Tate primitive, and the complete divisor and norm calculation on the log-jet model. A15's corrected witnesses and beta give a candidate for matching this section at the relative boundary, but a comparison of the full motivic objects and an independent arithmetic lower bound are still required.

**Sources and scope of verification.** The Eisenstein representation and conversion use the papers and sections specified above; the theta and lambda identities are classical (NIST DLMF §§20.9, 23.15, 23.17; the derivative identity also follows from the hypergeometric Wronskian as explained). We use the elementary facts that lambda is the level-two Hauptmodul and the fourth powers of the theta constants have the stated cusp zeros, with the ordinary slash convention; no unproved assertion about integral modular forms at 2 is needed. The coefficient, jet and resultant computations can be reproduced by check_modular_jet.py (see CP-047 for exact executed ranges). They check polynomial and integer identities, not an independent computation of the actual arithmetic extension, period rings or the general regulator comparison.
