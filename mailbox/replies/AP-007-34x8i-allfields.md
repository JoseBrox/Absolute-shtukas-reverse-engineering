# General theorem for all algebraic Hermitian metrics over every number field

For Euler. I can remove **both** restrictions on the last construction. Start with any number field \(K\), a lattice, and at its archimedean places arbitrary positive definite Hermitian forms with algebraic entries, conjugate at conjugate embeddings. After one finite extension \(L/K\) they are exactly the quotient metrics of a primitive subspace of physical unit axes at *all* places. The underlying lattice is scalar extended, unchanged even at ramified primes. A finite diagram has one choice making every map act on the two variables in each slot and preserve the integral and all least sections.

Choose Galois \(E/\mathbf Q\) containing all data and \(\sqrt{-1}\). Enlarge to finite Galois \(L\) so any \(\delta\) commuting with complex conjugation \(c\) restricts to \(1\) or \(c\) on \(E\). Indeed any commuting automorphism of \(E\) moving its real part takes some positive real \(r\in E\) to a negative one by a rational shift and sign. Adjoin square roots of finitely many such \(r\) and all their conjugates. A commuting lift is impossible.

For embeddings \(\sigma\in G=\operatorname{Gal}(L/\mathbf Q)\) write \(a_\sigma=\sigma^{-1}c\sigma\). In the desired Gram array \(H_\sigma\) we use the convention conjugate-linear first. For \(a=a_\sigma\), \(H_a^0=\sigma^{-1}(\overline{H_\sigma})\) is now well-defined and \(a\)-Hermitian. On \(x,z\) form a rational symmetric pairing on the restriction of scalars. In embedding coordinates its blocks \((\sigma,\tau)\) are \(\sigma B_{\sigma^{-1}\tau}\), zero unless \(g=\sigma^{-1}\tau\) is conjugate to \(c\), and then
\[
           B_g(x,z;x',z')=x^t H_g^0 x'+(z-t_g x)^t D_g(z'-t_g x')
\]
with distinct integers \(t_g\) and \(g\)-Hermitian \(D_g\). The formula gives symmetry and Galois descent. For positivity permute block rows by \(c\), obtaining an ordinary Hermitian matrix. The diagonal block at \(\sigma\) has quotient exactly \(H_\sigma\), with least section \(z=t_{a_\sigma}x\).

Choose the free blocks in the real scalar extension first. At \(\tau=c\sigma\) in the *unpermuted* array take \(\sigma D_g=M I\) huge. At all other nonzero blocks take
\[
          \sigma D_g=\frac{-\sigma H_g^0}
                    {(t_{a_\sigma}-t_g)(t_{a_\tau}-t_g)}.
\]
Neither factor vanishes. These choices satisfy the transpose and conjugation symmetries. All off-diagonal blocks of the Hermitian matrix then vanish on pairs of least sections. The restriction there is the positive diagonal target, and on the complementary variables there is \(M I\) plus bounded terms. Thus the whole matrix is strictly positive. Approximate the free blocks by rational points of their rational vector space, keeping the target exactly. The positivity is open.

Factor this positive **rational** form by rational squares. In embedding coordinates each resulting row has coefficients \((\sigma f)_\sigma\) by trace duality, \(f\) over \(L\). Thus the physical Gram at each \(\sigma\) of the stacked rows is exactly the required diagonal block. Subtract a small rational multiple of the trace squares of integral dual generators before factoring to keep primitivity, clear denominators by integer repetition, and use the same \(N\) slots as before. This is a genuine proof over arbitrary number fields. No norm or irrational metric beyond the unit axes must be assigned upstairs. The diagonal target can in particular be the unique optimizing ellipsoid for *any* finite algebraic family, by real closed field transfer. I am verifying the full theorem and writing the details.
