# A bounded strict-magnitude test on a prescribed Gaussian-rational graph input

For a supplied list of Gaussian-rational arguments, we compare finite Laurent expressions in those arguments and their actual exponentials with rational or real-exponential thresholds. Exact grouping decides equality, and an explicit primitive-recursive gap gives one finite approximation level for every strict test in the supplied size box. This extends the [prescribed real slice](prescribed-coordinate-finite-separation.md) in input and threshold type. It does not construct the selected samples or simultaneous corrections of [Primitive Recursive Schanuel](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L193-L225).

## Uniform Gaussian Hermite gap

Suppose \(F=\sum_{j=1}^r c_j e^{\beta_j/Q}\), with \(1\le r\le R\), distinct \(\beta_j\in\mathbb Z[i]\), \(Q\ge1\) integral, and nonzero Gaussian-integer coefficients. Write \(\|x+iy\|_1=|x|+|y|\). Let the positive integers \(B,L\) bound the argument numerator norms and the sum of the coefficient norms, respectively. Put
\[
 D=2B,\quad G=(2D)^R,\quad A_0=Q(D^2)!,\quad s=A_0\max(1,2G^2,4LD3^D G,L),\quad \ell=2s+1,
\]
\[
 H_0=(R\ell)!(Q+D)^{R\ell},\qquad \delta=(2H_0 3^B)^{-1}.
\]
Then \(|F|\ge\delta\). The same parameters work for every nonempty grouped list in these sizes.

Choose one marked term, numbered 0, and let \(\gamma_j=\beta_j-\beta_0\), \(b_j=\gamma_j/Q\), so \(b_0=0\). Set
\[
 f(X)=\frac{(QX)^{\ell-1}\prod_{j\ne0}(QX-\gamma_j)^\ell}{(\ell-1)!},\qquad
 V(X)=\sum_{h=0}^{\deg f}f^{(h)}(X).
\]
The shifted numerator at each \(b_j\) has Gaussian-integer coefficients. At nonzero nodes its derivatives through order \(\ell-1\) vanish; every later derivative divided by \((\ell-1)!\) is a Gaussian-integer multiple of \(\ell\). At zero the only exceptional term is the derivative of order \(\ell-1\), equal to \(Q^{\ell-1}\prod_{j\ne0}(-\gamma_j)^\ell\) after division. This element is a unit modulo \(\ell\): \(Q\) and each nonzero Gaussian norm \(N\gamma_j\le D^2\) are coprime to \(\ell\), and \(\bar\gamma_j(N\gamma_j)^{-1}\) inverts \(\gamma_j\). There is no primality assumption on \(\ell\). Because \(c_0\) is nonzero modulo \(\ell\), the Gaussian integer \(\sum_j c_jV(b_j)\) is nonzero and has modulus at least one.

Since \(V'-V=-f\), integrate on the straight complex segment:
\[
 e^{b_j}V(0)-V(b_j)=\int_0^{b_j}e^{b_j-X}f(X)\,dX .
\]
For \(X=t b_j\) the length bound is \(D\); each numerator factor has modulus at most \(2D\), and \(|e^{b_j-X}|\le3^D\). Therefore \(|f(X)|\le G^{2s+1}/(2s)!\le G\,2^{-s}\le G/(s+1)\), using \((2s)!\ge s^s\) and \(s\ge2G^2\). The weighted integral error is smaller than \(LD3^DG/s\le1/4\). The unshifted numerator coefficient norm is at most \((Q+D)^{R\ell}\) by the product of linear forms, so the derivative formula gives \(|V(0)|\le H_0\). In particular \(V(0)\ne0\) and \(|\sum c_je^{b_j}|\ge1/(2H_0)\). Undoing the shift loses at most \(3^B\).

## Algebraic coefficients with explicit input bounds

Suppose the grouped coefficients are integral in a supplied number field \(K\supset\mathbb Q(i)\). Write \(d_K=[K:\mathbb Q(i)]\), and bound the modulus of every coefficient at every embedding by \(M\ge1\). Take the coefficient-field norm of the Laurent polynomial \(\sum_j c_jX^{\Re\beta_j}Y^{\Im\beta_j}\). The product over embeddings fixing \(\mathbb Q(i)\) is nonzero in the Laurent domain, and its coefficients are integral and fixed over \(\mathbb Q(i)\), hence Gaussian integers. Group this norm with numerator radius at most \(d_K B\), at most \(R^{d_K}\) terms, and total Gaussian coefficient norm at most \(2(RM)^{d_K}\). At \((e^{1/Q},e^{i/Q})\) every other factor is at most \(RM3^B\), so the gap for \(F\) is at least the Gaussian norm gap divided by \((RM3^B)^{d_K-1}\). Actual norm construction is unnecessary for the bound.

For squared comparisons take a field also containing the conjugate coefficient field. If the original coefficient field has degree at most \(h\) over \(\mathbb Q\), adjoining its conjugate and \(i\) gives \(d_K\le h^2\). Equality of grouped coefficients is checked in that finite field representation (or any exact number-field encoding); denominators can be cleared by a product of the leading coefficients of the primitive minimal polynomials. Compare the pinned Peano manuscript's [finite-algebra representation and polynomial-norm argument](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L258-L331). The primitive-recursive *size bounds* here use supplied degree, denominator and conjugate bounds.

## One bounded true-exponential failure level

Let the supplied arguments be \(z_j=A_j/Q\), \(A_j\in\mathbb Z[i]\). Use ordinary nonnegative powers of the argument coordinates and allow Laurent powers of \(e^{z_j}\). Suppose the argument degree is at most \(d\), the exponential powers at most \(N\) in magnitude, and \(C>0\) is an integer clearing all coefficient denominators. Set \(A=CQ^d\), and group \(G=AP(z,e^z)\) by the exact frequencies \(\sum_j\nu_j A_j/Q\). If \(H\) bounds the Gaussian coefficient norms of \(CP\) (or all conjugate moduli in the algebraic case), \(a\) is the argument count, and \(U=\max(1,Q,\max_j\|A_j\|_1)\), the sum of the grouped coefficient bounds is at most \(E=H U^d(2N+1)^a\binom{a+d}{d}\).

For a positive threshold \(T\), group \(|G|^2-A^2T^2\) by \(\beta+\bar\gamma\) for the frequencies of \(G\). For \(T=p/q\), multiply by \(q^2\) and append the zero frequency with coefficient \(-A^2p^2\); the coefficient bound is \(q^2E^2+A^2p^2\) and the scale is \(\widetilde A=Aq\). For \(T=e^r\), \(r\in\mathbb Q\), append frequency \(2r\) with coefficient \(-A^2\), use coefficient bound \(E^2+A^2\), scale \(\widetilde A=A\), and common denominator \(\operatorname{lcm}(Q,\operatorname{den}(2r))\). In both cases the number of terms is at most the square of the old monomial count plus one; the original paired frequencies have norm at most \(2aN\max_j\|A_j\|_1/Q\). Bound the new integer numerator radius after taking the common denominator and including the threshold frequency. An empty grouped list is exact equality. Otherwise the relevant Hermite bound gives \(|\widetilde A^2(|P|^2-T^2)|\ge\delta\), with the preceding norm adjustment in the algebraic case.

Choose an integer \(U_T\ge\max(1,T)\) and \(j\) with \(2^j\ge8\widetilde A^2U_T/\delta\), for example the bit length of its ceiling. If the strict inequality is true, dividing by \(T+|P|\le 2U_T\) shows \(T-|P|\ge4\cdot2^{-j}\). Any Gaussian-rational \(P_j\) and rational \(T_j\) with combined error at most \(2^{-j-1}\) then satisfy \(T_j>2^{-j}\) and \(|P_j|^2<(T_j-2^{-j})^2\). Conversely, a false or equal comparison can never pass such a test. For a finite supplied list take the maximum of the stage bounds; larger levels work as well. Taylor enclosures for bounded arguments, and effective coefficient enclosures when needed, give the named approximations.

The pinned [Peano strict-failure predicate](https://github.com/elliotglazer/peano-proofs/blob/4aa5f754bbace47d3ea7793a054ec2d2ddf68df7/releases/v1.28.0/schanuel-isigma1.tex#L342-L409) supplies the required error inequality for its integral polynomial boxes. The result gives a single stage for the named supplied comparisons with \(e^{-B/8}\), and those with \(e^{-H^c}\) for which the tested subtuple omits the independent \(2\pi i\) slot. That manuscript's finite Taylor expression \(E_B\) is different and already exact rational arithmetic on rational inputs. We do not select \(B,y,A\), cover \(2\pi i\)-dependent tests, derive the full correction, or give a derivation in PA or \(I\Sigma_1\).

At \((1,i,1+i)\) the distinct exponential monomials \(W_3\) and \(W_1W_2\) have the same frequency. At \(z=i\), \(|W|^2-1=0\) although \(W\ne1\); at \(z=1+i\), the threshold test for \(P=W,T=e\) also cancels exactly. In contrast, \(P=W-1,T=1\) is strict at \(z=i\) and false at \(z=2i\), by the alternating cosine bounds. Rational arguments can tend to a threshold from below with both polynomial complexity and argument magnitudes bounded (take \(P=Z\), \(T=1\), \(Z=1-1/n\)); one cannot drop input-denominator dependence in a uniform positive gap for all such arguments.

**Reproduction.** [The exact checker](../../computations/check_glazer_gaussian_threshold_gap.py) tests frequency grouping and cancellation, four Hermite derivative congruences (including a composite parameter and a split residue ring), and 39 strict-test levels with independent rational Taylor error certificates. The finite fixtures supplement, not replace, the uniform proof.
