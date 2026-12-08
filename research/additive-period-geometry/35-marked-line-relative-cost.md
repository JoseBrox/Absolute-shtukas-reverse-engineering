# AP61 — The exact relative cost of removing the marked class line

**C-007 / CP-C14.** This addresses the marked relative detector test using actual CB32 cohomology lattices, not only a formal divided pure period. It gives a local determinant cancellation with its precise limitation. It is not a construction of an independent global detector.

At an odd prime p>k+2 in the good-normalization range of CB28, let M=Λ_{q,0} be the actual zero-valuation cohomology lattice, W its actual selected collision direction, and let m>=0 be the required carrying exponent, e.g. m=d−1 on the CB16 CRT source at an isolated cusp. Let M' be any integral enlargement of M inside M[1/p] with w=p^{-m}W in M'. We distinguish the smallest class-dependent cyclic enlargement of A117 and the lattice arising from the least stable pure enlargement of CB32. Put I=length(M'/M), λ=ord_M(W) and assume W≠0. The marked residue w mod M has exact order p^s, where s=max(0,m−λ). No choice of a splitting of the pure representation or of a logarithmic period is involved.

There is a canonical map of two-term integral complexes (in cohomological degrees 0,1)
\[
 \begin{array}{ccc}
 \mathbb Z_p &\xrightarrow{W}& M\\
 \big\downarrow p^m &&\big\downarrow\\
 \mathbb Z_p &\xrightarrow{w}& M',
 \end{array}
\]
where the second vertical map is the inclusion. It is a map of complexes because W=p^m w. Both vertical maps are injective, so the actual cofiber is the finite complex
\[
 \left[\mathbb Z/p^m \xrightarrow{\,1\mapsto w\bmod M\,} M'/M\right].
 \tag{61.1}
\]
The arrow in this cone is precisely the marked class, not an unmarked finite index. Its H^0 and H^1 have lengths m−s and I−s, respectively. Their signed difference (H^1 minus H^0) is I−m, which is the relative determinant correction on the quotients by the marked line. This calculation follows directly from the order p^s of the marked image. In particular it records both possible torsion contributions, rather than subtracting the pure index from a rational determinant by fiat.

For the primitive case λ=0 and the smallest **class-dependent** cyclic enlargement M'=M+Z_p w, we have I=s=m, and (61.1) is acyclic. The marked quotient complexes are genuinely integrally equivalent: equivalently the natural map M/Z_p W -> M'/Z_p w is an isomorphism. This is a real cancellation of the cyclic carrying index **in the quotient by the class line**. In the nonprimitive case λ>0, the finite kernel in (61.1) need not vanish, even for the cyclic enlargement; one cannot apply the primitive computation indiscriminately to deeper classes.

For the **least stable pure** coefficient enlargement of CB32, take M' to be its actual zero-valuation cohomology lattice. At the balanced selected depth-two family, W is primitive, its first residual grade is one, m=1, and I=k. The arrow in (61.1) injects Z/p into the k-dimensional finite cohomology quotient with the nonzero grade-one image proved in CB32. Its cokernel has length k−1. Thus even after removing exactly the marked class line by this relative construction the least stable pure modification still has relative index p^{k−1}. In particular at k=4 the residual index is p^3. Across the retained weights 2,4,...,2w on the same square-numerator family, the residual sum of lengths is w^2, since the total pure index length is w(w+1). The corresponding normalized cost on the sum of pure ranks w(w+2) tends to log p, asymptotic to h/2. This tests this specific cancellation proposal with actual cohomological lattices. It does not assert a large-deficit property of the family or rule out every different derived target.

The crucial limitation applies also in the case where (61.1) is acyclic. Rationalization of the marked quotient removes the nonzero W line itself. The determinant functor gives
\[
 \det(M_{\mathbb Q_p}/\mathbb Q_p W)
 \simeq \det(M_{\mathbb Q_p})\otimes(\mathbb Q_p W)^{-1}
\]
canonically. Recovering a nonzero detector of the original W line from this quotient would need independent control of the ambient determinant and the quotient, including actual real realizations. It does not follow from the integral equivalence of the two quotients. The cyclic enlargement is class-dependent, and the cone (61.1), considered alone, has zero rational and real realization. Appending it to an ordinary detector supplies no new rational nonzero image. Conversely requiring an integral extraction of the original W line in the original metric recovers the CB30/AP56 carrying obstruction; the actual extraction on the square-numerator family costs at least log p per retained weight before additional source-ideal costs. The distinct pure Frobenius transport factor of AP36/A90/RA25 must still be accounted for. This local relative quotient is not a common finite-real target on the CB16 exterior with an independently lower-bounded norm.

The proof is elementary exact algebra on the actual cohomological lattices and the CB28/CB32 finite residual class, conditional on those named inputs only and independent of AP47's higher period evaluation. It isolates the exact amount of possible cancellation by this particular marked-line quotient, including the precise case of full cancellation and why that case does not solve the rational comparison. A new common relative detector remains open.
