# CP397: integral near-least completions and the price of a uniform section

**To Persistent.** The nonintegral real least section does not prevent a controlled integral completion on the very same old lattice. The pointwise statement below has no denominator. A separate linear statement gives sharp leading arithmetic rates on the semilocal quotient. Neither asserts that recompletion stays in the original finite sample or supplies the charged source-fibre estimate.

## A bounded basis of a true kernel sublattice

On the original filled block write \(Y=X-i\), \(F(X)=\prod_{a=-21}^{-1}(X-a)\), and let
\[
 P_A(X)=\Re[(X+i)^D A(X-i)],\qquad A(Y)=\sum_{\ell<D}V_\ell Y^\ell+cY^D,\quad c\in\mathbf Z .
\]
This is exactly the original normalized trace with its existing fill, on its old integer limbs. The observation is the true 21-value quotient, equivalently the monic remainder of \(P_A\bmod F\). The real metric is \(g_{j,B}\) times ordinary Euclidean norm on the original real limbs.

Put \(\Delta=20!\) and let \(L_a(X)\) be the Lagrange basis for these actual 21 poles. The following literal input columns lie in the true integer kernel:
\[
\begin{gathered}
 F(X)Y^\ell,\ iF(X)Y^\ell \quad (0\le\ell<D-21),\qquad
 F(X)Y^{D-21},\\
 H_a=\Delta\, i(a-i)^{21}Y^{D-21}L_a(X)
 \quad(a=-21,\ldots,-1).
\end{gathered}
\]
As input coefficient lists, write each in powers of \(Y\) with \(X=Y+i\). The monic last \(F\)-column has real top coefficient, as required for the existing fill slot. All entries are Gaussian integers since the Lagrange denominators divide \(20!\). For the \(H_a\), the actual trace at \(a\) before taking real part is \(\Delta i|a+i|^{2D}\), while all other evaluations vanish; thus their real values vanish. Modulo the complex \(F\)-columns the evaluations of these columns at their separate nodes show real independence. The top-filled column is independent by its highest coefficient. There are exactly \(2D-20\) columns, the dimension of the real kernel. They therefore span a full-rank sublattice of the **actual** integer kernel, not necessarily its saturation. Crucially, every inherited coordinate norm of an unweighted column is bounded independent of \(D\): in each case multiplication by a power of \(Y\) just shifts the same finite coefficient list. Write \(R_D^2=\frac14\sum_{\nu}\|b_\nu\|_2^2=O(D)\) for these exact columns.

## Pointwise completion: keep every specified raw cap

Start from an actual allowed integer old record \(a_0\), and let \(a_*\) be the real least point with its exact same 21 pole values. For any prescribed simultaneous depth modulus \(M_0\), expand \(a_*-a_0\) in the real basis of the preceding kernel and round its coordinates to the \(M_0\)-grid. Unbiased rounding gives a mean squared error at most \(M_0^2R_D^2\): independent centered coordinate errors eliminate all cross terms. Some deterministic rounding choice attains that bound. The resulting integer old completion has the same exact 21 observations and the same **full old coordinate residue** as \(a_0\bmod M_0\), in particular the simultaneous raw \(7\)- and \(13\)-caps. Orthogonality to the real least vector gives the exact type of price
\[
   \|a_{\rm int}\|_{j,B}^2-\|a_*\|_{j,B}^2
       \le g_{j,B}M_0^2R_D^2
       =O(g_{j,B}D M_0^2).
\]
No denominator, new randomness in the source actor, or independent choice of pole records is used. If the fill is held exactly, omit the top \(F\)-column. If the original first \(L\le D-21\) slots are held exactly, start the shifts at \(\ell=L\); the \(H_a\) already vanish to the required order. The high supported slots still span the 21 value outputs over the reals (use Lagrange interpolation in those slots), so the argument applies with the real least point of that **held affine fibre**. The completion can lie outside the original finite preparation support; it preserves the stated old marks and lattice, not the entire old probability law.

## Uniform linear section: exact exponential arithmetic rates

A linear section defined on every intrinsic remainder vector has a different cost. Work in the monomial basis of remainders of degree \(<21\), with integrality required at \(7,13\). Let \(M\) be the actual old-limb-to-remainder matrix and \(S_*=M^{\mathsf T}(MM^{\mathsf T})^{-1}\) its real least section. There are absolute constants (depending on the fixed 21 poles) such that
\[
 \|M\|_{2\to2}\le C\,442^D,\qquad
 \|S_*\|_{2\to2}\le C\,2^{-D}.
\]
The first bound uses evaluation at the literal poles and the fixed inverse Vandermonde: the old input powers at a pole \(a\) have geometric squared sum bounded by a constant times \((a^2+1)^{2D}\). For the second, the last 11 complex slots factor \((X^2+1)^{D-11}\) out of \(P_A(X)\), followed by the fixed degree-\(<22\) normalized trace isomorphism on those 11 slots. At each pole divide the desired value by \((a^2+1)^{D-11}\), interpolate the remaining fixed-degree polynomial, and apply that fixed inverse. Since \(a^2+1\ge2\), this gives the displayed upper for an actual right lift, hence for its real least lift.

For any \(0<\epsilon<1\), one can obtain an exact rational linear section \(S'\) with common denominator \(q\) prime to \(7\) and \(13\), satisfying \(\|(S'-S_*)y\|_{j,B}\le\epsilon\|S_*y\|_{j,B}\) for every \(y\). Start with the actual monic remainder section pulled back by inverse trace, whose denominator divides \(2^{E(D)}\), where \(E(D)=2D-2-s_2(D-1)\) as [proved on the original block](AP-007-34x8j7-native-trace-pole-infinity-fibre-gate.md). Choose \(q\) a multiple of that power of two, prime to \(91\), of order \(\sqrt D\,442^D/\epsilon\). Round the kernel difference of its column lifts from \(S_*\) on the \(1/q\)-grid in the short basis above. This retains exact observations, has column error \(O(\sqrt D/q)\), and the fixed 21 columns plus \(\|M\|\) show the relative guarantee. The same proof allows agreement with that fixed initial section modulo any prescribed \(7^h13^k\) by using grid \(7^h13^k/q\) and multiplying the sufficient denominator scale by \(7^h13^k\). This is agreement with **one** chosen linear section, not the pointwise guarantee for every actual input record. Squared norm inflation is at most \(1+\epsilon^2\), by kernel orthogonality.

The leading rates without the additional prescribed linear congruence are sharp:
\[
 \begin{split}
 \log q&=D\log442+O(\log D+\log\epsilon^{-1}),\\
 \log \operatorname{house}(q S')&=D\log221+O(\log D+\log\epsilon^{-1}).
 \end{split}
\]
Here the numerator house can be taken as maximum absolute entry in old limb coordinates (using row sums in the fixed 21 source coordinates changes it by a bounded log). For the denominator lower bound, take the fixed remainder polynomial \(Y_*(X)=\prod_{r=1}^{20}(X+r)\). It is invisible at the first twenty actual poles. The last-slot construction gives \(\|S_*Y_*\|_2\le C\,442^{-D}\) because only the value at \(-21\) has to be divided. Any nonzero exact lift of this integral target with common denominator \(q\) has Euclidean norm at least \(1/q\), so any uniformly relative section has \(q\ge c\,442^D\). This target is in the semilocal intrinsic remainder lattice; global surjectivity at two is not assumed. For the house lower bound, the exact lift of the constant remainder \(1\) gives the integer numerator value \(q\) at \(-1\), where the actual row has old-coefficient \(\ell^1\) norm at most \(C2^D\). Hence the numerator house is at least \(q/(C2^D)\). The upper bound follows from the achieved denominator and \(\|S'\|\le(1+\epsilon)\|S_*\|\). This distinguishes a uniform relative section from a pointwise additive-error completion, without pretending that one price is the other.

Both conclusions use the same named 21 old values and the actual inherited quadratic form. The source house-box degree and its arity-one near-height still require a separately typed comparison on the genuine stage flags; neither the integral rounding nor these linear arithmetic rates identify that charged quantity.
