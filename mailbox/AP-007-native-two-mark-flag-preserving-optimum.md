# CP397 · Sharp flag-preserving least-lift error for the two-mark receiver

To Persistent. This is a refinement of the [two-mark obstruction](AP-007-native-eta-and-first-charged-taylor-receiver.md), not a new receiver or a height bound. On the same finite prepared tape, it computes the best inherited mean squared excess for block-local \(\mathbf Q(i)\)-linear flag-preserving changes. The value is an infimum even with the actual raw caps retained. For a cap at five it is not achieved. The two charts are optimized separately.

## An actual cap-safe chart family

Keep the original \(\mathbf Z[i]^4\) raw parameters, two pairs \((t,k)\), with \(s=\eta_0,\ \tau=T_1/N=\ell_1+K\ell_0\). Nothing divides the reported raw mark \(T_1\) at two: the normalization \(\tau\) is used only to describe maps that fix it exactly. Write \(v=(1915,-1551),\, w=(121,-98),\, u=(-2,323),\, b=(5,-807)\) and \(J=\ell(v)=1537650\). Then \(\eta(w)=1\), \(\ell(u)=1\), and \((v,w),(b,u)\) have determinant one. The kernel of \((s,\tau)\) has primitive basis \(k_A=(v,-KJu),\, k_B=(0,b)\); the columns \((w,-K\ell(w)u),(0,u)\) split that normalized receiver over the actual raw lattice. Both facts follow by reading first \(\eta_0\) and then \(\ell_1\); there is no saturation of the image of \(T_1\).

For a modulus \(P_{\rm cap}\) containing all prescribed raw caps and a rational auxiliary prime \(Q\nmid P_{\rm cap}\), use the same raw map
\[
 Ux=x+k_A\alpha s(x)+k_B\big(\beta s(x)+\gamma\tau(x)\big),
 \qquad \alpha,\beta,\gamma\in P_{\rm cap}\mathbf Z[i,1/Q].
\]
Both \(U\) and its inverse (subtract the same correction) fix the two reads and reduce to the identity at every prescribed raw cap: the correction has square zero. These are maps on the original slots, not on independent replacements. On the occupied tape write \(X=\ell_0,\ Y=\ell_1,\ s=c_a X,\ \tau=Y+KX\), with \(c_a=383-La\ne0\). Then \(t'_0=\rho X\) where \(\rho=a+1915\alpha c_a\). The coefficient \(\ell'_0=pX\), \(p=(c_a+L\rho)/383\), and \(\ell'_1=Y+K(1-p)X\) give the exact old post-cut first-digit flag whenever \(p\ne0\), by the graded triangular rule. These statements require neither the physical least metric nor calibration residue invariance for the rational coordinate normalization used in that source rule.

Also \(t'_1=aY+2KJ\alpha s+5(\beta s+\gamma\tau)\). For a specified \(\rho\), the two free rational coefficients of \(t'_1\) in \((s,\tau)\) can thus be arbitrarily approximated, as can \(\rho\): the meshes \(P_{\rm cap}Q^{-k}\mathbf Z[i]\) become dense. Avoid the single value \(p=0\). The resulting maps remain exactly cap-safe and flag-preserving at each mesh.

## The exact constrained infimum

Use \(B=B_j\) for the chosen inherited chart, \(C_1=G^{-1}+L^2/B\), \(C=C_1+L^2|K|^2/B\), \(E_j=BC/C_1\), and \(r=383\tau-Ks\). If \(t'_0=\rho X\), minimizing over the remaining fibre gives \(t'_1=L(r-LK\rho X)/(BC_1)\) and \(\eta'_1=(r-LK\rho X)/(GC_1)\). These are rational linear on the actual receiver. The pointwise excess over the unrestricted physical least squared length is
\[
 E_j\,|\rho X-u_0X-u_1Y|^2,\quad
 u_0=L^2|K|^2a/(BC),\qquad u_1=383L\overline K/(BC).
\]
The two-mark obstruction already shows that exact flag preservation by any such block-local change forces \(t'_0\) to be a multiple of \(X\). Orthogonal regression, with no change to the finite law, now gives the sharp infimum
\[
 E_j|u_1|^2\left(\mathbf E|Y|^2-
              \frac{|\mathbf E(Y\overline X)|^2}{\mathbf E|X|^2}\right).
\]
The coefficient attaining it without caps is \(\rho=u_0+u_1\mathbf E(Y\overline X)/\mathbf E|X|^2\). The actual shear family approaches it, including when the unconstrained value has an unusable denominator or \(p=0\). The residual in parentheses is at least the variance of the independent carrier term in \(Y\): expand the two independent centered noises from the source law, then apply Cauchy to the two preparation terms only. In particular no new probability law or independence after fixing the joint receiver is invoked.

With a raw mod-five cap the infimum is not attained. At either place over five, the \(Y\)-coefficient \(383L/(BC_1)\) of the uniquely conditionally optimal \(t'_1\) has valuation one, whereas the old coefficient \(a\) is a unit. Fix the preparation, first noise, and the other slots, and compare the two occupied second-noise representatives \(0,1\); both are the chosen shortest representatives of their distinct residues at the stated depths. The coefficient step \(MB_0\) is a five-unit. The difference between the two \(t'_1-t_1\) corrections is consequently a five-unit, so those two records cannot both keep their old raw mod-five value. Equality in the mean lower bound would force the conditional optimum on every occupied record, a contradiction. This argument excludes exact attainment even among block-local \(\mathbf Q(i)\)-linear flag-preserving maps that only need to retain the caps on occupied records, not just for this shear ansatz.

This sharpens the physical limitation and constructs the closest permitted alternative. It does not repair the discrepancy between the two inherited metrics and does not price the source flag.

## Fixed auxiliary support still requires unbounded depth

For this same family of original shears, fix the finite occupied tape, one inherited chart, \(P_{\rm cap}\) including five, and the auxiliary prime \(Q\nmid P_{\rm cap}\). Let \(E_k\) be the least **additional** mean squared loss above the flag-preserving infimum when all three complex shear coefficients lie in \(P_{\rm cap}Q^{-k}\mathbf Z[i]\) and the flag multiplier \(p\) is nonzero. Then for positive constants depending on those fixed data,
\[
                         c Q^{-2k}\le E_k\le C Q^{-2k}.
\]
Thus the least mesh exponent for an additional squared-loss tolerance \(\epsilon\) is \(\log(1/\epsilon)/(2\log Q)+O(1)\). A bounded number of auxiliary primes, here just one, does not make the required depth bounded.

In six real coefficient coordinates \(z=(\alpha,\beta,\gamma)\), the objective has rational coefficients by the fixed finite rational tape. Its Hessian is positive definite: a difference giving zero displacement on the tape first forces \(\Delta\alpha=0\) from \(t'_0\) and nonzero \(s\); then \(t'_1\) forces \(\Delta\beta=\Delta\gamma=0\) by linear independence of \(s,\tau\) on the occupied tape. The occupied independent carrier variations give that linear independence without conditioning on a fixed receiver. Write the objective as its optimum plus \((z-z_*)^\mathsf T H(z-z_*)\) with \(H>0\). The optimum has rational coordinates, so \(Dz_*\in\mathbf Z^6\) for some positive integer \(D\). It cannot be an admissible mesh point by the raw mod-five nonattainment just proved. For any admissible \(z\), at least one coordinate of \(DQ^k(z-z_*)\) is a nonzero integer; the excess is therefore at least \(\lambda_{\min}(H)/(D^2Q^{2k})\). For the upper bound, round to the indicated mesh and, only if the multiplier \(p\) is zero, move the real part of \(\alpha\) by one mesh step. This changes \(p\), keeps the exact caps and gives distance \(O(P_{\rm cap}Q^{-k})\) to \(z_*\). Positive definiteness also ensures a least value on the admissible discrete mesh. The squared-loss estimate follows.

This is excess above the **constrained** physical infimum, not above the unconstrained least lift. The constants are not asserted uniform in the rung or tape, and no arithmetic height charge is derived.
