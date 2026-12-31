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

## Size on the original packet, and an additive input-dependent lift

The pointwise bound is small even relative to the **real least RMS of the actual packet**, not just the original total RMS. Write the scalar carrier as \(V=U+M_{\rm cal}B W\), with the original carrier depth parameter \(n\), and hold the specified low slots and fill if they are part of the affine problem. The shortest Gaussian carrier law is invariant under multiplication by \(i\): both the uniform quotient and its centered shortest square have this symmetry. Its coefficient covariance is
\[
  \frac{5^{3n}(1-5^{-4n})}{12}\,I_2 .
\]
This follows from the centered grid variance and the symmetry, not independence of the rotated limbs. The original copies of \(W\) remain independent during preparation-only conditioning. Thus the covariance on the free coefficient limbs is at least \(\sigma^2 I\), with \(\sigma^2=(M_{\rm cal}B)^2\,5^{3n}(1-5^{-4n})/12\). The real least free component is a rank-21 orthogonal projection (with the appropriate affine offset for the fixed readings). Its expected old squared norm is at least \(21g_{j,B}\sigma^2\). The deterministic pointwise integer construction therefore has relative RMS error at most
\[
 \frac{C\sqrt{D-L}\,M_0}{M_{\rm cal}B\,5^{3n/2}}
\]
against that actual least RMS, where \(L\) is the held low prefix and all constants are fixed by the pole list. The argument adds squared costs over copied blocks, without assuming independent reconstruction errors. If both protected factors in \(M_0\) are within the old square-root preparation range, their product is at most \(M_{\rm cal}\), so the ratio is exponentially small in \(n\). This is an RMS assertion for the original sampling of **the input** and its deterministic lattice recompletions, not uniform relative accuracy for tiny individual observed values or a preservation of the output law.

There is also a rational **linear map on the original input**, rather than a section factoring only through the observations. Let \(P_*\) be the actual orthogonal projection to the least point fixing the 21 values and all declared exact held coordinates simultaneously (include the held-coordinate maps in the joint quotient). For each original unit vector \(e_j\), round \((q/M_0)(P_*-1)e_j\) in the corresponding short held-kernel basis. Let \(K\) have those integer columns. Then
\[
 T_q=1+(M_0/q)K
\]
is an exact mark-preserving linear map, congruent to the original input modulo \(M_0\) whenever \(q\) is prime to its primes. Its operator error relative to the whole old input satisfies \(\|T_q-P_*\|\le C M_0D/q\) by the column bounds. Therefore a common denominator of order \(M_0D/\epsilon\) suffices for error \(\epsilon\) in that norm. This polynomial-denominator result is not at odds with the exponential lower bound above: it keeps input-cap dependence and permits error against the **whole original input**, rather than needing uniformly relative error on each quotient's least representative. The rational output need not be an integer, unlike the pointwise construction.

Finally the denominator in a quotient-only linear problem depends on the specified target lattice. If it is measured on the **actual global old value image** rather than on the primitive monomial remainder basis, the sharp leading base is \(401\), not \(442\). At node \(-r\), the actual rational content of its complex old row is
\[
 d_r=\gcd(\Re(-r+i)^D,\Im(-r+i)^D)=
 \begin{cases}1&r\text{ even},\\2^{D/2}&r\text{ odd}.\end{cases}
\]
Indeed \(-r+i\) and its conjugate have no common odd Gaussian prime and the ramified factor at two has exponent one exactly for odd \(r\). The old value image, divided coordinatewise by \(d_r\), is contained in \(\mathbf Z^{21}\) and contains \(20!\,\mathbf Z^{21}\): take a fixed Lagrange polynomial and a Gaussian Bézout coefficient for that node. Thus the normalized target lattices have an integral coordinate basis and inverse bounded independently of \(D\). The largest norm of a normalized old row is \(O(401^D)\), since \(20^2+1=401\) and \(442/\sqrt2<401\) for the largest odd node. Starting with an integral section on this **actual** image and doing the same fixed-rank short-kernel rounding gives common denominator \(O(M_0\sqrt D\,401^D/\epsilon)\) relative to this target lattice. For the matching lower, the fixed integral Lagrange multiple \(\prod_{s\ne20}(X+s)\), supported in values only at \(-20\), is in the actual image (even node content one and a Gaussian Bézout lift); no independent unit value at that pole is assumed. Its value scaling is independent of \(D\), and while its real least norm is \(O(401^{-D})\) by the last-slot construction, forcing denominator at least \(c\,401^D\). These conventions describe different linear lattice problems. The primitive monomial lattice is the dyadic saturation of the historical old image. Choosing it for one denominator measurement does not replace the historical lattice in its old-cap or actual-index comparisons.

## The total index price need not be the common denominator to the 21st power

For a uniform near-least section \(S'\) on primitive monomial remainder coordinates, let
\[
  \Gamma=M(\mathbf Z^{2D+1}),\qquad L_{S'}=\{y\in\mathbf Z^{21}:S'y\in\mathbf Z^{2D+1}\}.
\]
Always \(L_{S'}\subset\Gamma\). It is important to price this **actual integral domain of the section**, not a displayed common-denominator sublattice. With \(H_r=r^2+1\), the sharp leading optimum is
\[
 \log[\Gamma:L_{S'}]
   =D\left[\sum_{r=1}^{21}\log H_r-\frac{11}{2}\log2\right]
        +O(\log D+\log(B_0/\epsilon)).
\]
Here the statement is about the minimal attainable index with relative error at most \(\epsilon\), allowing a fixed feasible odd residue comparison modulo \(B_0\) at \(7,13\). The lower bound has a bounded error for \(0<\epsilon<1\). There is no extra local index at \(7,13\) in the construction; the actual domain defect is dyadic.

For the lower bound, normalize the actual value rows by \(H_r^{-D}\). They have uniformly bounded norm, and their last eleven input slots, with the fixed small trace map and a fixed evaluation interpolation inverse, give a uniformly bounded right inverse. Thus the original real least image covolume per monomial remainder cell is comparable to \(\prod_r H_r^{-D}\). The error lies in the actual kernel and is orthogonal to the least image, so \(S'\) inflates this covolume by at most \((1+\epsilon^2)^{21/2}\). On the other hand \(S' L_{S'}\) is a rank-21 integral lattice, whose covolume in its native Euclidean span is at least one by the integral wedge formula. This forces \([\mathbf Z^{21}:L_{S'}]\ge c\prod_r H_r^D\). The preceding actual node contents give \([\mathbf Z^{21}:\Gamma]\) comparable, with fixed factors, to \(2^{11D/2}\): the value lattice lies between the content diagonal lattice and \(20!\) times it, and the evaluation Vandermonde has fixed determinant. Dividing those actual indices proves the lower rate.

For the upper, use the fixed integral Lagrange targets \(Y_r=20!L_{-r}(X)\). Each has an exact particular old lift with denominator dividing \(d_r\) from the actual Gaussian Bézout coefficient at that node. Start with one dyadic section \(S_0\) (if needed, adjust by the true kernel so that it satisfies the prescribed feasible odd caps). For each \(Y_r\) separately, adjust its particular lift by an **integral** kernel vector so it agrees with \(S_0Y_r\) modulo the odd part of \(20!\) times \(B_0\). This is possible because their difference, after clearing a power of two, is an actual integral kernel element, and that power of two is invertible at the specified odd modulus. Now round its remaining true kernel correction on a mesh \((20!)_{\mathrm{odd}}B_0/q_r\), where \(q_r\) is a power of two of size \(O(B_0\sqrt D\,H_r^D/\epsilon)\) and is taken large enough to clear the particular lift's dyadic factor. Call the resulting lift \(Z_r\).

Extending \(Y_r\mapsto Z_r\) back to monomial coordinates divides the value combination by \(20!\). The odd congruence just imposed guarantees only dyadic denominators remain and the prescribed cap is retained. The relative error follows on arbitrary targets by the uniform upper bound for the normalized actual rows: the individual error on the \(r\)-th Lagrange target is \(O(\epsilon H_r^{-D})\), and \((H_r^{-D}y(-r))_r\) is bounded by the actual least norm up to a fixed factor. The integral domain contains the full rank lattice generated by \(q_rY_r\), rather than needing the common worst denominator in every direction. Its index is at most a fixed factor times \(\prod_r q_r\). This gives the matching leading rate after subtracting the historical image index. The same section still has the sharp leading common denominator and numerator rates above. None of these three arithmetic prices is the charged source HN degree.

## Uniform old-limb error and conditional second moments

The kernel matrix \(K\) of the actual short columns above has absolute row sums and absolute column sums bounded by constants independent of \(D\). The ordinary columns are shifts of the same degree-21 Gaussian coefficient list, and each old row sees at most a fixed number of those shifts; the remaining high columns are supported in the same fixed-width terminal band. This gives
\[
  \|K\|_2^2\le
  \left(\max_i\sum_j|K_{ij}|\right)
  \left(\max_j\sum_i|K_{ij}|\right)=O(1).
\]
Dropping held prefix and fill columns does not worsen the bound. Deterministic nearest rounding in these basis coordinates therefore changes each original limb from the real least point by at most \(M_0/2\) times the corresponding absolute row sum. This is \(O(M_0)\), not just an aggregate \(O(M_0\sqrt D)\) estimate. In particular rounding stays within an occupied rectangular old prep support when the least point has those literal coordinate margins on every side. No such margin is guaranteed for every record or fixed carrier.

If a conditional moment is useful, choose the two adjacent \(M_0\)-grid coordinates with independent unbiased rounding probabilities. For an original record this gives conditional mean **exactly** its true held least point, with error covariance
\[
   M_0^2 K\operatorname{diag}(t_\nu(1-t_\nu))K^{\mathsf T}
     \ \preceq\ \tfrac14M_0^2 KK^{\mathsf T}=O(M_0^2)I,
 \qquad 0\le t_\nu\le1 .
\]
This holds after averaging over inputs with the same exact holds, values and raw cap, since their real least point is the same. Conditioning only on the cap need not freeze that mean. All off-diagonal covariance blocks for slots more than 21 apart vanish, because no literal kernel column supports both. Squared covariance bounds acquire the original factor \(g_{j,B}\) in chart \(j\). The per-limb bound for every unbiased outcome uses the full row sum, not its half. The probabilities are rational on a finite rational sample, so this is a finite conditional rounding law, not a claim that the source's original sampled words or their covariance are unchanged.

The input-dependent additive map can likewise use a smaller denominator than the elementary column estimate. Write \(P_*-1=KU\) on the free old slots (held columns are already zero). Independently unbiased-round each entry of \(U\) to mesh \(\delta=M_0/q\). For any two fixed real unit vectors the bilinear pairing with the error has Hoeffding tail at most \(2\exp(-2t^2/\delta^2)\); its weights have squared sum one. A union bound over two \(1/4\)-nets gives one deterministic realization with operator norm \(O(\delta\sqrt{D-L})\), where \(L\) is the held low prefix. Multiplication by the same uniformly bounded \(K\) gives
\[
 \|T_q-P_*\|=O(M_0\sqrt{D-L}/q).
\]
Thus a \(q\) prime to the stated odd caps of order \(M_0\sqrt{D-L}/\epsilon\) suffices for additive error \(\epsilon\) against the whole old input. It still preserves each declared cap and exact read via the true kernel. It is not a section factoring just through the values and does not change the earlier exponential lower bound for such sections. None of these rounding estimates supplies the original principal-part series' missing \(p\)-adic divisibility or the charged source witness.

