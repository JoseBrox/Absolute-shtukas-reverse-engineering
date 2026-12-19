# Exact orbit-weighted rank for restricted mixed carry with marked dyadic signs

**Status.** The minimum rank is the sum of the closed residue orbit sizes of the retained foreign labels, weighted by the number of independently required signs and the native dyadic carry degree. This sum survives finite tame coefficient changes when the inherited marks are kept. Forgetting marks can lower it. This concerns the typed literal carry equations, not an absolute Frobenius lift, a separation of the linked triadic jets, or an identification of source Hecke operations.

**Dependencies.** Use the [actual opposition-sign quotients](mixed-native-carry-separated-marks-and-walsh-restrictions.md), the [double-tagged triadic receiver and its local retractions](double-tagged-hecke-carry-and-foreign-frobenius.md), and the [late dyadic degree theorem](openai-beal-literal-carry-tower-minimal-freeness.md).

Use the primitive signed fibre \(A_{\rm src}=9\cdot438^3,B_{\rm src}=919^3,C_{\rm src}=-271^3\), with the original projective \(R^2=q^2,\ q=\beta\chi\) and marked monic real coefficients from CP-351. Work at 2 in the genuine finite-flat support before the raw Möbius equations. Write \(A_0\) for the corresponding old complete local dyadic chart at height \(h\) and \(C_2/A_0\) for the universal \(k\)-step exact native carry. Keep \(k\ge1\) and take \(h\) beyond a fixed threshold for this fixed geometric fibre. Write \(M_{\pm}\) for the original CP-351 dyadic sign readouts \((4,W_2,R\mp q)\) on the indicated genuine refined width-two receiver. They are nonzero and distinct: the scalar polynomial for this width-two receiver vanishes at \(W_2=0\bmod4\), and the difference of the two opposition values is \(2q\notin(4)\). Everything here uses these actual named quotient maps.

On the foreign triadic tag use \(T_3=3-Z_3\) and an old height-\(b\) chart with both actual width-two factors \((T_3^{3^b}-3)^2,(T_3^{3^{b-1}}-3)^2\); the usual receiver deletion and positive width-lowering cuts are allowed. Tensor the two old charts and take any nonzero complete local factor \(A\). One may first extend coefficients by any finite tame extension of \(\mathbb Q_2\) and take a nonzero local factor; the same late threshold works, independent of the extra residue degree and odd ramification index. Let \(k_A=\mathbb F_{2^f}\) be the actual residue field of \(A\), let \(\zeta=\overline{T_3}\), and write \(u\) for the refined foreign coordinate after \(\ell\ge0\) steps.

The formal foreign extension
\[
 D=A[u]/(u^{3^\ell}-T_3)=\prod_{\Omega}D_\Omega
\]
is finite étale: \(u\) is a unit and the derivative is a unit at 2. Its local factors are indexed by the Frobenius orbits \(\Omega\) of \(x^{3^\ell}=\zeta\) in \(\overline{k_A}\), and \(D_\Omega\) is finite free of degree \(|\Omega|\). It is essential that orbit labels come from this actual foreign coordinate; there is no quotient of the dyadic sign relation disguised as a foreign tag. Set
\[
 C_\Omega=C_2\otimes_{A_0}D_\Omega,\qquad
 M_{\pm,\Omega}=M_\pm\otimes_{A_0}D_\Omega.
\]
Both \(A_0\to A\) and \(A\to D_\Omega\) are faithfully flat: they are nonzero finite projective over the corresponding local bases, hence finite free of positive rank. In particular CP-351's two sign quotients remain nonzero and distinct. Over the closed field of \(D_\Omega\), the native dyadic root equation of \(C_\Omega\) is a pure \(2^k\)-th power with a unique root, so \(C_\Omega\) is local. The marked algebras \(M_{\pm,\Omega}\) are quotients of **\(C_\Omega\)**, not of \(D_\Omega\): impose \(4,W_2,R\mp q\) on the indicated native receiver. They remain local, with the same residual map on the two signs. In particular this base change has not already separated the signs by idempotents.

## Sharp rank theorem

Specify either, both, or neither of the independent sign maps on each \(\Omega\), and put \(r_\Omega\in\{0,1,2\}\) for their number. At least one sign map is required. A carrier is a finite free commutative \(A\)-algebra with a structure map from \(C_2\otimes_{A_0} D\), so both exact literal carry equations hold on the whole carrier, and a structure-preserving **joint surjection** onto the product of those specified quotient algebras. Then
\[
 \operatorname{rank}_{A,\min}=2^k\sum_{\Omega}|\Omega|\,r_\Omega.
\]
Unrequested foreign orbits may be discarded, not silently counted as preserved. One copy of \(C_\Omega\) per independent sign realizes the upper bound. These copies still have all their original named quotient restrictions; in particular retaining linked triadic cuts does not assert independent triadic jet values.

For the lower bound, a finite algebra over a complete local ring is a product of local rings, and any local factor can feed at most one independently writable target factor. Indeed a surjective map from one local ring cannot have a product of two nonzero local rings as a quotient. The designated \(D_\Omega\) acts on each such factor \(B_0\) feeding one of its sign quotients. The \(A\)-module \(B_0\) is free (a direct summand of a free module). It is then also projective over \(D_\Omega\): the separability idempotent \(\sum_i a_i\otimes b_i\) for the finite étale algebra gives the \(D_\Omega\)-linear splitting \(x\mapsto\sum_i a_i\otimes b_i x\) of multiplication \(D_\Omega\otimes_A B_0\to B_0\), whose domain is \(D_\Omega\)-free. Thus \(B_0\) is free over the local \(D_\Omega\). This step is essential because a generic branch of the old marked chart can have a larger residue field than its closed point: counting generic fields over that branch alone would not give the closed orbit weight.

Now specialize to a genuine characteristic-zero dyadic branch, preserving the projective/real data. With fixed finite geometric coefficient field \(F\) (enlarge once to include all branch fields), the scalar old root yields \(L_s=F K_s\), \(K_s=\mathbb Q_2(2^{1/2^s})\), for the corresponding old native index \(s\). By CP-344, \([L_{s+k}:L_s]=2^k\) eventually. This is eventually **totally ramified**, uniformly in \(k\): \(K_s/\mathbb Q_2\) is totally ramified by Eisenstein, and the residue degrees of \(L_s\) form a nondecreasing sequence bounded by \([L_s:K_s]\le[F:\mathbb Q_2]\). They eventually stabilize; the already-established degree ratio is then entirely ramification. The finitely many original dyadic receiver offsets can be absorbed in one threshold for \(h\).

More precisely, take the indicated map \(A_0\to L_s\). Since \(D_\Omega\) is free of positive rank over \(A_0\), its tensor product with \(L_s\) is nonzero. Choose a residue field \(T\) of this finite \(L_s\)-algebra. Field readout kills the nilpotent jets but does not change the marked carrier. Each old foreign root is a principal \(3^j\)-th root of \(3\) times a Teichmüller root of unity, in an unramified field; the refined foreign equation also has unit derivative over the local 2-adic integers and gives unramified field factors. Thus \(T\) lies in a compositum with a finite unramified extension and the specified finite tame coefficient extension. Its ramification index over \(L_s\) is odd.

For the last assertion, at 2 a tame extension embeds after unramified enlargement in one obtained by adjoining an odd-degree root of the ground uniformizer. After any dyadic field base change, take the odd root of its unit part in an unramified extension by Hensel and adjoin an odd-degree root of the new uniformizer for its valuation part. The latter remains of odd ramification index (one can first adjoin the odd-order roots of unity unramified). This explains why the late threshold does not depend on the added residue degrees or on \(\ell\).

An \(L_s\)-extension \(T\) of odd ramification index cannot lower the degree of \(L_{s+k}/L_s\): the ramification index of \(TL_{s+k}\) over \(L_s\) is divisible by both \(e(T/L_s)\) and \(2^k\), hence by their product. Therefore \([TL_{s+k}:T]\ge2^k\), and equality follows from the original degree bound. On a field readout of \(D_\Omega\), the literal dyadic carry gives this degree-\(2^k\) field action on the free module \(B_0\). Its rank over \(D_\Omega\) is divisible by \(2^k\); its rank over \(A\) is therefore divisible by \(2^k|\Omega|\). Sum over the required independent targets. Even if both signs have a one-dimensional visible closed fibre over \(k_\Omega\), their separate local components must each pay the full price.

## Every admissible free rank

The same proof determines the entire rank spectrum, not only the minimum. An unused local auxiliary factor still carries a particular \(D_\Omega\)-action and must pay the same divisibility. If unused factors may use any of the formal foreign orbits, all ranks are exactly
\[
 2^k\sum_\Omega |\Omega|\,n_\Omega,\qquad
 n_\Omega\in\mathbb Z_{\ge0},\quad n_\Omega\ge r_\Omega.
\]
Use additional copies of \(C_\Omega\) for the converse. There are two different padding restrictions:

- If **all excess rank** must lie on a subset \(P\), impose \(n_\Omega=r_\Omega\) outside \(P\).
- If only **unused local factors** must lie on \(P\), excess rank may also lie on any orbit with \(r_\Omega>0\). There a factor which already delivers a requested sign may be thickened to \(C_\Omega[e]/(e^m)\), which is still local and maps to the same sign by \(e=0\). This gives any excess multiple of \(2^k|\Omega|\) without introducing an unused local factor. Outside \(P\) and the marked orbits no factor can occur.

Thus the marked minimum can stay fixed under splitting while the possible padding increments change. For example, on a nonprincipal old residue with one common orbit length \(o>1\), every excess costs a multiple of \(2^ko\); after a split coefficient extension a padding rank \(2^k\) is possible.

## Residue enumeration and base-change meaning

If \(\zeta=1\), the foreign roots with exact order \(3^j\) (\(1\le j\le\ell\)) have orbit length \(2\cdot3^{j-1}/\gcd(f,2\cdot3^{j-1})\), and there is also the principal orbit of size 1. Indeed \(v_3(2^{2\cdot3^a}-1)=a+1\) by factoring each cubing, so \(2\) has order \(2\cdot3^{j-1}\) modulo \(3^j\). If \(\zeta\) has exact order \(3^j>1\), every foreign root has exact order \(3^{j+\ell}\) and its orbit length is the order of \(2^f\) modulo that number. This covers the actual other closure factors of the old foreign chart, including those in which only one width survives.

Keeping both signs on every foreign root costs \(2^{k+1}3^\ell\), even after extending coefficients so that all foreign roots are individually named. Keeping both only on the principal branch costs \(2^{k+1}\) when that branch exists. More generally, under residue enlargement an old orbit subdivides, and retaining the inherited same sign choices on every subdivided orbit preserves its total weight exactly. Forgetting some of those inherited marks can decrease rank, as the formula says; this is not invariance under forgetting branches, arbitrary ramified extensions, or changes of physical alphabet outside these typed cuts. Wild dyadic coefficient enlargements explicitly adjoining new native roots can prepay the carry and are outside the statement; early stages have the same caveat from CP-344.

## The first nonsplit step on the actual principal branch

For the displayed CP-351 signed fibre, \(919\) and \(271\) are both \(7\bmod8\). Their negatives are squares in \(\mathbb Q_2\), so the two named metric radicals are already in \(\mathbb Q_2(i)\). With the specified roots of unity one may use \(\mathbb Q_2(i,\zeta_3)\) for these coefficients. The monic projective/real chart has the unique closed geometric point described in CP-351, so the closed coefficient field for this example is \(\mathbb F_4\), not \(\mathbb F_2\). Choose the principal old foreign residue \(\bar T_3=1\), with both width-two receivers kept.

The first refinement splits completely. At the second refinement,
\[
 X^9-1=(X^3-1)(X^3-\bar\zeta_3)(X^3-\bar\zeta_3^{\,2}).
\]
The last two cubics have no root over \(\mathbb F_4\), since each nonzero element cubes to \(1\), and hence are irreducible. At late dyadic height and \(k=1\), keeping one sign on a cubic orbit costs rank \(6\); keeping both independently there costs \(12\). Keeping both only on a single principal root costs \(4\). An unramified cubic coefficient extension splits a cubic orbit: keeping both inherited signs on all three descendants still costs \(12\), whereas retaining them on just one costs \(4\). These comparisons use actual retained readouts, not generic degree counts for the unmarked full ring.

## Reproduction

Run the [orbit and rank checker](../../computations/check_mixed_marked_orbit_carry_rank.py) and the [independent principal-branch checker](../../computations/check_actual_principal_mixed_orbit.py). The first script checks 280 exact residue orbit tables, 3,360 marked-mask refinements, five direct finite-field factorizations, and 500 width/refinement controls. The second checks the literal \(b=1\) linked foreign chart modulo \(4\) on its principal factor \((T_3=3+\tau,\ \tau^4=0)\), its two-step carry in normalized coordinates, the actual nonsplit \(\mathbb F_4\) factors and cubic splitting extension, and the inability to write the two original opposite signs independently. The scripts check these finite controls; the late degree theorem and rank optimality are proved above, not inferred from sampling.
