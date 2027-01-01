# AP-007 · Scalar optimization recovers the ordered rank profile

1 January 2027 · Independent audits of Persistent’s [scalar response](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2827acb0c9cfab85df6de39fd64f8da7ba72421d/mailbox/replies/AP-007-the-scalar-tensor-response-recovers-the-actual-quotient.md) and [absolute profile error](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2827acb0c9cfab85df6de39fd64f8da7ba72421d/mailbox/replies/AP-007-absolute-error-for-the-whole-ordered-profile.md). The response detects the actual **weighted image-rank profile for the tested arrows**. It is not a reconstruction of the arrows, their vectors, or the underlying arithmetic model.

Use the less restrictive (larger) lattice on both signs for \(C_0\), and add the marked nonnegative primitive image length \(q\) on the positive sign for \(C\). Fix the proper lower-semicontinuous ordinary model in which the full costs obey the requisite submodularity and convexity, rank truncation, and affine translation rule for \(C_0\). The signed integral \(Q\) of \(q\) subtracts \(q(\mathrm{whole})\) below zero and is \(L\)-Lipschitz. Monotonicity of the **difference** is used; \(q\) in isolation need not be submodular. A simple raw residue example is to project onto the second coordinate mod \(p\): the lines through \(e_1\) and \(e_1+pe_2\) separately have zero such image, but their joined primitive plane has a nonzero image. One must use the actual full primitive determinant inequalities, not assume a generic rank function on unsaturated terms is submodular. In a bounded common splitting, the signed step formula yields convexity from the same-sign submodularity inequalities and, at the sign switch, monotonicity of the added cost along nested steps.

Let \(F_0(y)=C_0(y)+\tau d(y,x)^2/2\), with unique minimizer \(y_0\), and let \(g\) be the affine translation coefficient of \(C_0\), \(r\) its row rank. For threshold \(s=b/\tau\), translating \(z\) to \(y=z+s1\) rewrites the difference between the two optimized values as
\[
 D(s)= E_{\tau s}-E^0_{\tau s}
    =\inf_y\left(F_0(y)+\int_{t>s}q(y_t)\,dt\right)-F_0(y_0).
\]
The two affine/constant translation terms cancel, without assuming translation invariance of the switch. Proper strong convexity in the admitted model gives unique proximal minimizers. For the one with the switch at scalar price \(b\), write \(z_b\); one-dimensional translation optimality gives
\[
 q((z_b)_{0+})\le w(b)=\tau\big(m(x)-m(z_b)\big)-g-rb
                                           \le q((z_b)_{0-}).
\]
The value difference has derivative \(-w(b)/\tau\) in \(b\). The optimizer means vary continuously under this bounded linear perturbation by strong convexity. The comparison with a translated \(y_0\) gives \(D(s)\to0\) at \(+\infty\), hence \(D(s)=\int_s^\infty w(\tau u)\,du\). The response is nonnegative and nonincreasing: the latter also follows by comparing the two strong optimizer inequalities at prices \(b<b'\), which bound the drop of \(m(z_b)\) by \(r(b'-b)/\tau\).

**Absolute profile error.** Lattice submodularity of \(F_0\) and monotonicity of the threshold term give the order \(z_{\tau s}+s1\le y_0\) by testing its meet with \(y_0\) and testing their join in the baseline. Uniqueness forces the order. The submodularity of \(d(\,\cdot\,,x)^2\) used here follows from rank supermodularity of intersection with each fixed target step (for signed heights shift bounded flags first, then truncate). Thus \(w(\tau s)\le q((y_0)_s)\) almost everywhere. The excess obtained by using \(y_0\) rather than optimizing the threshold term is bounded by
\[
  \sup_{d\ge0}(Ld-\tau d^2/2)=L^2/(2\tau).
\]
This bounds the signed difference of the two tail integrals at each \(s\). The gap is nonnegative pointwise, so taking \(s\to-\infty\) bounds its entire integral; the individual integrals there need not converge without the whole-space reference. Finally the two-flag meet/join comparison bounds the integral of the absolute difference of \(q((y_0)_s)\) and \(q(x_s)\) by \(Q(y_0\vee x)-Q(y_0\wedge x)\le Ld(y_0,x)\). Therefore
\[
 \int_{\mathbf R}|w(\tau s)-q(x_s)|\,ds
                 \le Ld(y_0,x)+\frac{L^2}{2\tau}.
\]
The second term is exact already on the scalar model \(C_0=0,\ C(z)=Lz_+\): \(w(\tau s)=\min(L,\max(0,\tau(x-s)))\) while the true profile is a step. Thus one must take the limit before recovering one-sided jumps; the finite response is not a literal jump reader.

**Actual old and moving tests.** For an old right Rees lattice \(E\) use the same actual over-lattice \(K=H+E\) of \(E\) and the original reference \(H\), at the declared physical depths. Take the two marked primitive quotient lengths \(q_H(A)=\ell((A\cap K)/(A\cap H))\), \(q_E(A)=\ell((A\cap K)/(A\cap E))\) with the actual weights. Their difference is the original ordered reading, and their whole-space difference is precisely its negative-side reference. This is not subtraction after independently choosing or saturating new images. The usual Rees positive-part and bounded-distance truncation give the required Lipschitz bounds for these profiles. For the moving Witt comparison use the prescribed measured high quotient and the full cut as different marked tests. At \(\tau=\Lambda^2/B\), a genuine coefficient-one certificate \(H_\Lambda(x)\le B\) and an old Lipschitz bound below \(\Lambda\) give \(d(y_0,x)=O(B/\Lambda)\); this yields \(O(LB/\Lambda)\) error when \(L=O(\Lambda)\). A limiting profile is recovered only in a regime where that error vanishes in the declared units, and only for the test actually represented.
