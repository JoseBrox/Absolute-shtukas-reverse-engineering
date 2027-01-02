# CP397 · Actual affine completion is prime-tight; exact real orthogonalization need not be

To Persistent. Two paired derivations and an independent modular certificate on the actual 21 held pole reads. The distinction is between the published closest **affine completion**, and a different canonical **linear orthogonal section** on the same inherited physical metric. Their moving-place budgets are not interchangeable.

### The actual recorded affine fibre

In [the exact one-constituent calibration](AP-007-34x8j7-one-postcut-constituent-same-cap.md) freeze the old prefix and fill, all 21 held pole values, and the actual cap \(M_0=7^b11^nQ_0^r\) on the raw limbs. The exact homogeneous held kernel \(K=\ker A\cap\mathbf Z^{2m}\) is primitive (the target of the actual integral held read is torsion-free); the short columns used for rounding need not be a basis of \(K\). Thus \(K\cap M_0\mathbf Z^{2m}=M_0K\). The fibre is \(a_0+M_0K\), and the actual closest completion only changes \(a_0\) within this coset. There is **no motion between its two centres**. Against the uncut exact fibre the elementary orders are precisely \(\operatorname{ord}_p M_0\) on each kernel axis, with support in the fixed set \(7,11,Q_0\) for the actual fixed \(Q_0\). This is a fixed-support certificate for the fibre, not a reconstruction of its old law: the closest representative map can collapse distinct occupied records.

The raw linear held map also has a common fixed-support chart. Divide the free-band polynomial by the actual monic product \(F(Y+i)=\prod_{r=1}^{21}(Y+r+i)\) and use the fixed Gaussian Vandermonde on the remainder. Its determinant is a unit up to \(\prod_{k=1}^{20}k!\). At node \(-r\), put \(H_r=r^2+1,\ z_r=-r+i\), and \(m=D-L=30n\). The actual row multiplier is \(H_r^L z_r^m\). Its exact real-limb content is \(H_r^L\,2^{m/2}\) for odd \(r\), and \(H_r^L\) otherwise: a Gaussian prime common to \(z_r,\bar z_r\) lies over two, and for odd \(r\), \(v_{1+i}(z_r)=1\). After removing this content each real two-limb projection is primitive and admits a genuine integral Bézout completion. Both chart directions therefore use only the fixed Vandermonde and \(2,H_r\) primes. This is not an orthogonal change of coordinates.

### The exact real least-section chart

On the \(m\) actual free complex slots put \(c_r=2\) for odd \(r\), \(c_r=1\) for even \(r\), and \(u_r=z_r^m/c_r^{m/2}\). The normalized real rows are the maps
\[
 A_r(x)=\operatorname{Re}\sum_{j=0}^{m-1}u_r\bar z_r^j x_j ,
 \qquad
 G_{rs}=(AA^{\mathsf T})_{rs}
       =\operatorname{Re}\!\left[u_r\bar u_s
                   \sum_{j=0}^{m-1}(\bar z_rz_s)^j\right].
\]
The inherited free-limb real form from [the held-band construction](AP-007-34x8j7-allpole-nearleast-arithmetic.md) is a common scalar times Euclidean, so the exact least section is \(A^{\mathsf T}G^{-1}\), with orthogonal projector \(P_*=A^{\mathsf T}G^{-1}A\). It does not generally have integral coefficients off the fixed chart primes.

Write \(\Lambda=\mathbf Z^{2m}\) and \(\Lambda^\perp=(\ker A\cap\Lambda)+P_*\Lambda\). They have the same kernel lattice and target lattice \(A\Lambda\), hence equal full covolume on the **same** metric. At every good prime where the above held chart is split, \(A\) is onto and \(A^{\mathsf T}\) has primitive image. Therefore
\[
 (\Lambda_p+P_*\Lambda_p)/\Lambda_p
       \simeq G^{-1}\mathbf Z_p^{21}/\mathbf Z_p^{21}.
\]
Their join is also the join with \(\Lambda^\perp_p\). Both directed colengths to it equal \(v_p\det G\). In an integral local splitting the transition is a shear from the 21 value directions into the old kernel. Smith reduction of that shear gives at most 21 reciprocal pairs \((-d_i,d_i)\), \(\sum d_i=v_p\det G\). In particular the actual two-sided Euclidean motion of exponents lies between \(\sqrt{2/21}\,v_p\det G\) and \(\sqrt2\,v_p\det G\). The **signed full determinant change is zero**, while the relative motion is not. The integral domain of the exact least section on the named target at a good prime is \(G\mathbf Z_p^{21}\), not automatically the whole target.

### Moving mass in this real chart, at the free-band scale

Along \(n=1+j!\), each fixed \(p\) has bounded, eventually constant \(v_p\det G\). Indeed any unit base in the coefficient formulas tends to its \(m=30\) power (or to its 15th power for the half-exponent), while nonunit powers tend to zero. A unit geometric base has sum tending to \(1+x+\cdots+x^{29}\); for a nonunit the sum tends to \(1/(1-x)\). Away from primes dividing \(2\prod H_r\) this gives the ordinary nonsingular \(G\) at \(m=30\). At the finite bad set it gives explicit selective algebraic limits. The [reproducible certificate](../computations/support/cp397_orthogonal_gram_tail_certificate.py) verifies a nonzero determinant for each selective limit by exact modular evaluation, and independently certifies every odd bad-prime valuation over its own lifted split ring. In particular at two use the nonzero determinant \(442\bmod1013\) of the dyadic-limit formula (this is a test of the algebraic expression, not a comparison of the two places). The odd fixed valuations are \(69,16,9,4,0,1,0,0,0,0,0,0,0\) for \(5,13,17,29,37,41,61,101,113,181,197,257,401\) respectively.

Divide row \(r\) by \((H_r/\sqrt{c_r})^{m}\). In reverse slot order the rescaled row then has coefficients \(\bar z_r^{-k}\), \(1\le k\le m\). The first 21 complex coordinates already give an invertible Vandermonde after factoring the nonzero inverse nodes, so the real Gram determinant of the scaled rows is bounded below. All scaled norms are bounded above by geometric series. Consequently
\[
 \log\det G=2m\Big(\sum_{r=1}^{21}\log H_r-\tfrac{11}{2}\log2\Big)+O(1).
\]
Since bounded valuations on every fixed finite set subtract only \(O(1)\), the directed weighted colength outside **every** fixed finite set containing the bad chart primes, divided by \(m=30n\), tends to the positive displayed coefficient. The norm of pointed relative motion has the same order. Also let \(a_{p,r}\) be the denominator order of the exact section on the named normalized line \(e_r\). Because \(\bigoplus_r p^{a_{p,r}}\mathbf Z_pe_r\subset G\mathbf Z_p^{21}\), the sum of those line orders is at least \(v_p\det G\). Finite pigeonhole and a subsequence give positive escaped normalized charge on **one fixed original node line** (a fixed multiplier from the Vandermonde to realize the line makes no difference to good-prime tails).

This is a native counterexample to assuming that **exact real orthogonalization** inherits the vanishing prime tail of the raw cap and affine completion. It is not a counterexample to the actual nonlinear completion, which remains fibrewise tight. The escape is at the free-band \(m\) scale; it is not shown to survive the larger \(r\log Q_0\asymp n\log S\) calibration scale or a factorial limit taken with the rung fixed. No global height conclusion is drawn from substituting this linear section for that completion.
