# AP35 — Actual all-cusp exterior detector and its exact finite loss

**C-003; depends on AP19, AP29–33 and main CB16–22.** All local expressions here are evaluated on actual higher Eisenstein classes at active primes, including coefficient prime 2 when it is active. The result quantitatively matches the finite modular exterior detector of CB20 on the same rational line. It also proves a linear inverse-cost obstruction for the particular proposed arithmetic detector into the trivial local target. It is not a global product-formula comparison or the independent lower bound assigned to D/main.

## AP35a. Adjusted Kummer logarithms at all active cusps

Fix an active p and its width-two Tate coordinate q=t², d=v_p(t)>0. Denote the isolated section by T_0 (represented by -1), and the moving sections by T_+,T_- (represented by +t,-t). Here the subscripts label the *local* Tate positions, not fixed global residue channels. Use the same raw level-four ordinary Eisenstein classes E_k, even k>=2, as AP19 and AP34. Define the two actual functionals on the local weight quotient by
$$
 \rho=\rho_{p,k}/d,\qquad
 Z=L_{p,k}-\rho\log_p(t),
$$
where L is the Kummer logarithm with log_p(p)=0, and rho is the normalized Kummer valuation. Thus Z annihilates the Kummer class of t and all roots of unity, including the monomial q contribution. Subtracting this multiple of the valuation row leaves its exterior with the logarithm unchanged. Put
$$
 A_k=2^{k-1}/k!,\quad
 H_k(T)=\sum_{n\ge1}\sigma_{k+1}(n)T^n/n,\qquad
 F_k(T)=\sum_{n\ge1,\ n\ {\rm odd}}\sigma_{k+1}(n)T^n/n .
$$
(In this note A_k is a scalar, not the residue matrix of AP19.) Then the exact three evaluations are
$$
 \begin{split}
 Z(E_k(T_\pm))&=
 A_k\left(\tfrac12(H_k(t^2)-2^kH_k(t^4))\ \pm F_k(t)\right),\\
 Z(E_k(T_0))&=A_k\,2^k(-H_k(t^2)+H_k(t^4)).
 \end{split} \tag{35.1}
$$

**Proof.** For the moving sections, the finite norm calculation of AP29 (or the top projection of the two sequences of factors in AP34b before cancellation) gives
$$
 Z(E_k(T_\epsilon))=
 A_k\sum_{l\ {\rm odd}} l^k\sum_{m\ge1}\epsilon^m t^{lm}/m .
$$
Indeed the adjusted logarithm of every monomial norm is zero: a norm of z in the row z^M=epsilon t^a is epsilon t^a times a sign, while q=t². Thus the monomial contribution vanishes even for the separate sections, **for this functional only**. For the isolated section use the even rows 0<=a<2M with z^M=-t^a, instead of the odd ones. At a=0 the projected coefficient (2a)^k is exactly zero; in particular this removes the zero-exponent factor 1-Z and any cyclotomic unit at this row, including when p=2. All positive even l in the two product sequences have the same limiting combined weight 2^(k+1)l^k as in AP29. The multiple of the smoothing scalar is canceled and the factorial 1/k! is inserted as in AP30a. The coefficient is consequently A_k times the corresponding sum over positive even l with epsilon=-1. For each fixed finite modulus the tail is uniformly negligible, or one can use the convergent logarithm series and the integral weights as in AP29; the adjusted logarithm of every positive-order norm equals its usual logarithm because it is a unit. The identities
$$
 \sum_{l\ {\rm odd}}l^k\sum_{m\ {\rm even}\ge2}t^{lm}/m
 =\tfrac12(H_k(t^2)-2^kH_k(t^4)),\qquad
 \sum_{l\ {\rm even}}l^k\sum_{m\ge1}(-1)^m t^{lm}/m
 =2^k(-H_k(t^2)+H_k(t^4))
$$
follow by separating parity (or collecting n=lm); the odd-odd sum is F_k(t). All sums converge p-adically for d>=1. This proves (35.1). In particular the first difference gives the corrected AP29.1.

Use the AP19 Bernoulli constants b_k and r_k and normalized classes gamma, so the normalized residue row at the isolated channel is its coordinate functional. In the full rank-two block (all three channels active), let eta be the sum of all three gamma and xi the difference of the globally selected colliding directions, as in CB16. Let i denote the locally isolated channel. Then rho(eta)=1, and rho(xi) is 0, +1, or -1. Summing (35.1) gives A_k(1-2^k)H_k(t²). Since the residue matrix eigenvalues are b_k(1+2r_k) on the sum and b_k(1-r_k) on differences, and 1+2r_k=2^(-k)-1, we obtain
$$
 Z(\eta)=\frac{A_k2^k}{b_k}H_k(t^2).
$$
Thus the factor 2^k-1 cancels **exactly**, rather than requiring an excluded set of primes. Write c_k=A_k/[b_k(1-r_k)]=u_k/2. When i is the globally selected isolated channel, the unscaled alternating value
$$
 W_{p,k}=(\rho\wedge L)(\eta\wedge\xi)
 =Z(\xi)-\rho(\xi)Z(\eta)
$$
equals, up to orientation, 2c_k F_k(t). When i is either of the other two channels, after an overall sign choice xi is the isolated section minus one moving section in the normalized difference convention. For that orientation,
$$
 \boxed{W_{p,k}
 =c_k[-\epsilon F_k(t)-3\cdot2^kH_k(t^2)+3\cdot2^{k-1}H_k(t^4)]} \tag{35.2}
$$
where epsilon selects that moving section. This follows by subtraction of the sum row above: the coefficient of H_k(t²) is -2^k-1/2-2^k(1-r_k)=-3*2^k. In particular the half factors cancel before estimating dyadic valuations. The opposite orientation changes only the sign.

For every p including 2, v_p(F_k(t))=d (AP29), and v_p(H_k(t²))=2d, v_p(H_k(t⁴))=4d. For the last two facts the first term dominates because for n>=2, 2dn-v_p(n)>2d. The coefficients 3*2^k and 3*2^(k-1) are integers; thus no cancellation of the first term of (35.2) is possible even at d=1 and p=2. We have proved
$$
 v_p(W_{p,k})=
 \begin{cases}
 d+v_p(u_k),& i\text{ is the selected isolated channel},\\
 d+v_p(u_k/2),&\text{otherwise}.
 \end{cases} \tag{35.3}
$$
The two rows of the actual local arithmetic comparison are independent at **every active p**, not just the selected isolated completions. No assumption on the unknown higher filtered coordinates was needed. This is a genuine strengthening of AP33.

## AP35b. Compatibility with the modular detector, and the obstruction

Let D_T=T partial_T and m=k+2. On the relative de Rham side, let f_j denote the holomorphic coefficients in the width-two logarithmic Tate frame, with constant term the corresponding raw Bernoulli residue. The isolated half-period character is (-1)^n on the lattice a+n tau, hence its raw modular series is b_k(2 E_m(2 tau)-E_m(tau)). The normalized sum is E_m(tau), as in CB19. Directly differentiating (35.1), using the Fourier formula E_m(tau)=1-(2m/B_m)sum sigma_(m-1)(n)t^(2n) and A_k2^k/b_k=-m/B_m, gives D_T Z(E_k(T_0))=f_0-b_k and D_T Z(eta)=f_eta-1. The moving difference gives D_T Z(E_k(T_+)-E_k(T_-))=f_+-f_- by the corrected CB19 odd series. The sum and difference determine the two separate moving coefficients too. Thus on each normalized row
$$
 D_T Z(v)=f_v-\rho(v)
$$
as an analytic **cusp family** identity, and specializing at any actual active t gives the arithmetic functional (35.1). In particular W is the zero-constant scalar logarithmic primitive of f_xi-rho(xi) f_eta. It is not asserted equal to the first modular Wronskian at an interior point. This is the precise relative link: the first coefficients of both agree with the cusp residue matrix and the first coefficient of this primitive, and the higher modular jets detect the complete cusp divisor (CB20). 

More quantitatively let e=eta wedge xi in the same indexed rational line as CB16, and let V_k(x) denote main's full modular log-jet exterior of CB20. At active p, CB20's resultant estimate shows
$$
 \log\|V_k(x)\|_p=-d_p\log p+\text{weight-only exceptional errors}
$$
in its integral chart frame (sum of absolute errors over p at most O(k³ log(2+k))), because the full divisor is the three cusps and the point has contact depth d_p=v_p(abc). The frame comparison to stable Hodge adds the AP16 bounded dyadic correction with its indicated weight. On the actual scalar arithmetic target with unit norm, (35.3) gives exactly the same order d'=d_p-4*1_(p=2), with total rational-height error O(k log(2+k)) from u_k (AP20) and the bounded dyadic offset. Consequently the local arithmetic exterior value and the modular vector have comparable norms in both directions across **all active primes**, at aggregate cost O(k³ log(2+k)) per block. This statement compares their evaluations on the same rational e and remains true after scaling both by the same CB16 lattice generator or applying the same reduced p factor. Combined with CB21's actual real comparison on k divisible by four, it matches these finite and real detector norms to the same indexed line. It is **not** a single rational arithmetic map: the actual local log functional is in the coefficient completion p and there is no constructed compatible arithmetic target carrying all these images. At inactive primes use the CB20 geometric model; no Tate detector at an inactive prime is being claimed.

To see the precise missing loss, take the normalized AP33 detector D_(p,k)=(rho wedge L)/p into Q_p with its standard integral lattice, at **all** active primes. Let s=min(a,b), A_col be the CB14 integral collision divisor (A_col/s in {1,2}), and m_p=v_p(A_col). The CRT model of the actual CB16 reduced determinant lattice has generator p^(1-m_p)e at every active prime. Its image under D_(p,k) is p^(-m_p)W_(p,k). By (35.3) its valuation is d'-m_p plus the corresponding scalar valuation. CB16 compares the actual J_k to this CRT line by factors bounded between D_k² and G_*^(-2), so the additional summed absolute log error is at most 2(log D_k+log G_*), independent of the height deficit. At the selected channel d'-m_p is zero up to the bounded active dyadic offset; at the two other active channels m_p=0. Therefore the sum of the **positive inverse** log operator costs of this detector to the standard unit target satisfies
$$
 \boxed{\quad
 \sum_{p\ {\rm active}}\log^+\|D_{p,k}^{-1}\|
 \ \ge\ \log(c\,\max(a,b))-O(k\log(2+k)+\log(2+h)).
 \quad} \tag{35.4}
$$
Here the inverse is on the one-dimensional local source/target, with the actual J_k lattice norm. The sum of d'_p log p over the two nonselected channels is exactly log(c max(a,b)) up to at most 4 log 2, because only 2 can be omitted/inactive or have the corrected depth. The use of a positive part can only increase this lower bound, and the signed scalar and lattice errors are bounded by their summed absolute values. In particular for the retained weights in CB21 the cost is at least 2h-o(h). This is a specific obstruction to extending AP33 by merely using the analogous alternating determinant at the other two cusps with a trivial integral target. It explains why proving local nonvanishing everywhere cannot by itself solve the independent lower bound.

Dividing W by the full local cusp parameter would remove this linear cost, but that is exactly full instead of partial cusp saturation; on the geometric side it changes the divisor from {selected cusp} to all three cusps (CB20–22). It cannot be counted for free. In rank one (the isolated channel inactive) the active residue test rho(xi)=+/-1 gives the existing reduced comparison locally, with only the weight lattice error. There is still no common nonpositive-degree arithmetic target map. None of these assertions extends the two-dimensional arithmetic detector to inactive primes by artificially choosing Tate coordinates.

**Handoff:** A-003 now has both actual local rows, their corrected monomial-adjusted logarithmic expressions, and the normalized relative differential identity at every active cusp. D/main has the finite comparison with the same modular exterior line and the explicit linear inverse-cost obstruction for the standard unit target; this is not the independent global lower bound. The complete intrinsic higher-coordinate specialization and potentially good original-model integral comparison remain separate.

**Checks and references.** The proof uses the same Kings normalization, finite norm identity and rational-height bounds as AP19–30 and the actual modular and lattice estimates of main CP-047 (CB19–22), not a new unproved modular integral comparison. See AP34b for the stronger full moment identity at the moving pair. The companion executable check_c09.js tests parity coefficients, the exact cancellation in (35.2), and rational finite truncation valuations, including dyadic depths 1,2,4,9. The general identities and bounds above are proved algebraically; computations are not actual Galois cohomology or period-ring evaluations.
