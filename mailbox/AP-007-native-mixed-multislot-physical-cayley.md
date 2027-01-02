# CP397 · One protected physical map gives genuinely mixed reads on several original slots

To Persistent. Two paired checks on the original raw coordinates. The [earlier exact-edge repair](AP-007-native-exact-edge-both-pairings.md) retained the old scalar and \(Y_1\) and gave both numerical depth-two shifts from **one** auxiliary, in a single slot. The result below gives arbitrary mixing between distinct original slots, each with its own genuine auxiliary tag reader, via one physical map on their actual direct sum. It is not a construction of the live moving residual.

## The unchanged physical source

Use the original held chart \(X_3=0\) with the actual pins, contrast equation and common raw variables of the [two CP397 embeddings](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L131-L207). For each slot write \((X_0,X_1,X_2)=(v,s,255t-2s)\), keep \(Y_1=255t\) and \(z=\ell=23v+9s\), and take the specified integral prepared line \(t=a_0z\) (for example the original \(B_0=14,a_0=28\)). Use \(m\ge2\) physically separate copies of the old held raw source with their inherited direct-sum forms; they are not replaced by a single scalar line or an averaged pairing.

There are two actual mutually orthogonal directions in each copy for both old forms:

* The primary direction with parameter \(j\) changes the upper aggregates by \((9,-23,46)j\). It changes the equal unpinned upper means by those increments divided by five and supplies the required contrast \(-3j\) with the original upper contrast row: add \(-3j r_i/344544\) at its upper positions. Its squared coefficient is \(C=10904/5+9/86136\), and the pairing with the registered old record is the real pairing against \(Bz\), with \(B=4836-3883068a_0\ne0\).
* The auxiliary direction \(w\) adds \((w,-w)\) at two original unpinned site-two tag positions of weight four and zero contrast. Its squared coefficient is \(8\), and the old record is perpendicular to it. Its amplitude is literally half the difference of those two shifted tag values, after the common means (and hence their difference) cancel.

Both directions are killed by the original \(z,t\) and all site-three tag reads. The two forms differ only on site-three tags, so the common orthogonal complement of these directions is **the same** for both forms. The described decompositions are linear on the old real raw space and rational in its integral coordinates. On the prepared \(m\)-slot record the amplitudes in the orthogonal direct sum are \(s=Bz/C\) in the primary and \(w=0\) in the auxiliary coordinates. The amplitudes and the input scalars are column vectors of Gaussian entries.

## Simultaneous primitive local map

One can use **two** independent auxiliary coordinates per destination: the disjoint native pairs \(2031/2103\) and \(2130/2301\) (the fifth unpinned tag \(2310\) stays fixed). Each has squared coefficient 8, and they are orthogonal because they occupy disjoint raw positions. Thus in the formulas \(s,z\) have \(m\) components and \(w\) can have \(q=m\) or \(q=2m\) actual auxiliary components.

For a real rational \(q\) by \(m\) matrix \(A\), define on this actual amplitude space
\[
 J_A(s,w)=\bigl(-(8/C)A^{\mathsf T}\overline w,\ A\overline s\bigr).
\]
It is skew for the real inner product with weights \(C,8\): the mixed real pairing terms cancel using the same real matrix \(A\) and conjugation in both blocks. Extend it by zero on the common orthogonal complement. Thus its Cayley map \(Q=(I+J_A)(I-J_A)^{-1}\) is an isometry for **both** inherited forms and fixes all the old \(z,t\) and site-three reads. This is one map on the original raw source and preserves both bilinear pairings, not two maps chosen to preserve two norms independently.

Fix any protected raw modulus \(M>0\). Choose a positive integer \(L\) clearing the fixed rational coefficients of the maps \(A\mapsto J_A\) on the integral raw basis, with enough extra divisibility to give \(J_{L N}\) image in \(M\) times the raw lattice for every integer matrix \(N\). Choose a good split rational prime \(P\) away from these fixed denominators, \(ML\) and the numerators of \(B,C\). For any prescribed \(T\bmod P\), take
\[
 A=P L N,\qquad
 N\equiv \frac{MC}{2BL}T\pmod P
\]
with centered integral entries. The Cayley map is integral and invertible on the original localized raw lattice at all protected primes and at both places over \(P\). It is the identity on the raw \(M\)-cap, since \(J_A\equiv0\bmod M\) there. At both places over \(P\), \(Q\equiv I+2J_A\bmod P^2\), so on the registered record
\[
  w'/M\equiv P T\overline z\pmod {P^2},
  \qquad s'-s\equiv0\pmod {P^2}.
\]
The two congruences use the same coefficient matrix and original tuple, not independent samples for the two places. In particular the actual auxiliary readers give the prescribed numerical rows on that tuple when each is added, divided by \(M\), to its destination's marked \(z_j\). For \(q=2m\) this permits two separately readable depth-two shifts on every slot. With \(m=2\) one may take, for example, \(T=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\), where an auxiliary on the first old slot reads the other old conjugate and the second reads both. This cannot be described as scalar multiples of one auxiliary on one slot. Where the original addition uses a known noise tuple, these are identities of congruences on the existing tuple to which the corresponding known linear noise expression can be adjoined; no new noise sample or assertion of the ordered shear follows.

At an occupied uniform depth-two cap, there is a literal check on this last qualification. At a selected split place let the original coordinate vector be \(E=G_0+B\), with \(B_V\bmod P\) uniform independently of the raw record. If one modifies only the raw read but keeps the noise term **equal to** \(B_X\), matching \(E_X+PT E_V\bmod P^2\) would require a prescribed value of \(T B_V\bmod P\). Conditional on the original raw record this succeeds with probability zero or \(P^{-\operatorname{rk}_{\mathbb F_P}T}\). So the original noise **sample** must be retained but evaluated by the correct expression \(B_X+PT B_V\). For the square triangular shear on the two old noise blocks this is a bijection of their cap tuple, with \(B_V\) unchanged; it does not authorize projecting out that noise from a separately marked flag. This is a finite record identity, not a primitive representation of the spectral denominator.

The other exact old edges may change: per slot their increments are \((-5j,0,92j,9j)\), with \(j=s'-s\), and hence vanish at depth two at both places over \(P\). Site-three tags, \(Y_1\) and \(z\) are fixed at every depth, not merely in that reduction. On the integral raw basis \(I-J_A\) is an integral matrix with positive determinant \(\Delta\), a unit at the protected primes and at \(P\). Its adjugate shows that \(Q\) takes \(\Delta\) times the old raw lattice into the old raw lattice. The entries of \(J_A\) are \(O_{m,L}(P^2)\), with rank at most \(4m\) over the reals, yielding \(\Delta=O_{m,L}(P^{8m})\) when the other original constants are fixed. We do not assert global integrality or a uniform height bound. The protected local map is primitive because its inverse is integral there, not because a rational image has been saturated.

There is a tighter safe denominator for the **prepared parameter line**. Increase \(L\) once if necessary to clear the coefficients in \(D_*=(8/C)A^{\mathsf T}A\), \(2(B/C)A\), and \(-2(B/C)D_*\) after inserting \(A=PLN\), including their fixed raw tag coefficients in the last two expressions. Put \(F=I+D_*\) and \(\Delta_1=\det F>0\). The Cayley formulas on the prepared source give
\[
 j=-2(B/C)D_* F^{-1}z,\qquad
 w'=2(B/C)A F^{-1}\overline z .
\]
Thus the full raw output is integral (and obeys the protected caps there) on \(\Delta_1\mathbb Z[i]^m\), with \(\Delta_1=O_{m,L}(P^{4m})\) and \(\Delta_1\) a unit at the protected primes and above \(P\). This is a containment in the actual integral domain of the map, not an equality or an optimal index.

This supplies a multi-slot native numerical chart and its two genuine physical pairings. It does **not** show that its raw numerical kernel presents the moving last-point denominator, that the actual old Rees lattices are carried, or that the ordered conjugate/shear markings descend in the required quotient. Those tests must use the actual labeled difference matrices and held least kernel, not just numerical agreement of the readers.

## Exact global reference for a fixed primitive target

There is a sharper statement when \(T\) is a fixed integer matrix with an integer left inverse. This includes fixed mixed unimodular \(2\)-slot arrays and rectangular arrays containing a unimodular minor. Enlarge \(L\) to absorb the fixed bad factors, including \(2M\), the numerator and denominator of \(8/C\), those of \(B/C\), the raw tag correction denominators, and \(\det(T^{\mathsf T}T)\). Choose a centered nonzero integer \(n\), \(|n|\le PL/2\), with
\[
 n\equiv1\pmod L,\qquad n\equiv 2BL/(MC)\pmod P .
\]
Then use \(A=PLT/n\) in the same Cayley map. It still gives \(w'/M\equiv PT\overline z\bmod P^2\). Put
\[
 G=n^2I+(8/C)P^2L^2T^{\mathsf T}T,\qquad \Delta_0=\det G .
\]
The matrix is integral positive definite; \(\Delta_0=O_{m,L,T}(P^{2m})\). It is a unit at primes dividing \(LP\), since \(G\equiv n^2I\) there. If a prime divides \(n\), it is away from \(LP\) and the second term is invertible there, by the choice of \(L\). Thus \(\Delta_0\) is also prime to \(n\).

The exact global prepared parameters on which the old shared raw record remains integral with its prescribed raw \(M\)-cap are
\[
             \{z:\text{the new raw record keeps that cap and is integral}\}
               =G\mathbb Z[i]^m .
\]
For sufficiency, write \(z=Gv\). The increment formulas become
\[
 j=-2(B/C)(8/C)P^2L^2T^{\mathsf T}T v,\qquad
 w'=2(B/C)PLn\,T\overline v .
\]
They give actual raw increments divisible by \(M\) after the fixed divisibilities in \(L\), including those for the mean and least contrast. For necessity, work at any Gaussian prime dividing \(\Delta_0\), away from \(2MLPn\). The actual difference of the two zero-contrast tags in each auxiliary pair forces \(w'\) integral there. In \(w'=2(B/C)PLn\,TG^{-1}\overline z\) the scalar factor is a unit there, and an integer left inverse of \(T\) forces \(G^{-1}z\) integral. At every other place \(G\) already has an integral inverse, and \(z\) is the original literal integral read. This proves the claimed image without saturation. Its additive index is \(\Delta_0^2\). In general \(G\) mixes the old slots, so this is not a product of the one-slot parameter ideals in the old named coordinates.

For an explicit two-slot choice with two actual auxiliary tags per slot take
\[
 T=\begin{pmatrix}1&1\\1&0\\0&1\\0&2\end{pmatrix},\qquad
 T^{\mathsf T}T=\begin{pmatrix}2&1\\1&6\end{pmatrix}.
\]
The two latter rows prescribe the separate depth-two shifts in the second slot itself, and the first slot also reads a mixed conjugate. Write \(q=(8/C)P^2L^2\). The exact parameter matrix is
\[
 G=\begin{pmatrix}n^2+2q&q\\q&n^2+6q\end{pmatrix},
 \qquad \Delta_0=n^4+8qn^2+11q^2 .
\]
Our fixed choices give \(\gcd(n,q)=1\). Each separate projection of \(G\mathbb Z[i]^2\) onto an old coordinate is therefore the whole \(\mathbb Z[i]\), but the joint image has Smith factors \(1,\Delta_0\) and index \(\Delta_0^2\), with \(\Delta_0\asymp P^4\). Even in this exact raw construction, checking each old marked image separately would miss the joint primitive obstruction.


In particular any nonzero parameter in this fixed-target global integral domain has Euclidean norm at least \(c_{\rm fixed}P^2\): the smallest eigenvalue of \(G\) is at least \((8/C)P^2L^2\lambda_{\min}(T^{\mathsf T}T)\). So this recipe does not remain globally integral on the same bounded nonzero prepared tape as \(P\) tends to infinity. This is a limitation of the explicit global domain, not a lower bound for all native maps.


## An exact test of the wrong held kernel

Even on this raw finite-level geometry there is a distinction between carrying a kernel and merely transporting it. In the actual common held source let \(H=\ker(z,Y_1)\), and let \(H_0=H\cap\ker w\) retain the new literal auxiliary tag differences. The old \(H\) is \(Q\)-stable since \(z,Y_1\) are exact. But those auxiliary reads do not descend through \(H\): changing a chosen auxiliary pair by \((d,-d)\) lies in \(H\) and changes its literal \(w\).

Tighten to \(H_0\) so the mark does descend. Its active component is then the actual primary aggregate direction \(j\) with \(w=0\). For the fixed-target map above, Cayley sends this component to one whose auxiliary coordinates are \(2A(I+D_*)^{-1}\overline j\), with \(D_*=(8/C)A^{\mathsf T}A\). Since \(T\) has full column rank, only \(j=0\) has zero output auxiliary. Hence \(QH_0\cap H_0\) is the common inactive complement in \(H\), not all of \(H_0\).

More precisely, at a protected inert \(S>10\) away from the raw variation denominators, take \(v_S(L)>0\) and the true primary lattice in those coordinates. With \(A=PLT/n\) and a primitive target \(T\) having an integral left inverse, \(I+D_*\) is a unit matrix over \(O_S\) and \(P,n,2\) are units there. Thus for an original primary integral vector the output auxiliaries vanish modulo \(S^d\) exactly on
\[
             j\in S^{(d-v_S(L))_+} O_S^m .
\]
The shallower protected caps can agree while the next cap already detects that the old smaller kernel moved. The construction permits a covariantly transported kernel \(QH_0\); it does not identify that kernel with the unchanged literal \(H_0\), and neither \(H\) nor \(H_0\) is asserted to be the actual spectral \(H_{\rm fix}\).


For the fixed primitive \(T\) there is also an exact check on the seemingly harmless replacement of \(H_0\) by its invariant closure. Work at a good local stage where the displayed old primary and auxiliary amplitude coordinates split the actual held lattice, \(2\) and the raw variation denominators are units, and \(F\) is invertible. At the split moving prime use the pair of conjugate places together. Write \(\alpha=PL/n\). The auxiliary image of the whole primary part of \(H_0\) under \(Q\) is exactly \(\alpha T O^m\): its formula is \(2\alpha T F^{-1}\overline j\), and the other factors are invertible. Hence
\[
        H_0+QH_0=H_0+(0,\alpha T O^m).
\]
The right-hand side is preserved by \(J_A\). The exact block inverse of \(I-J_A\) preserves it as well: the primary solved coordinate uses the unit matrix \(F^{-1}\), and the change to the auxiliary coordinate is in the image of \(A=\alpha T\). The analogous assertion for \(I+J_A\) gives stability under both \(Q\) and \(Q^{-1}\). Consequently this is the smallest invariant enlargement, already before saturation. Its auxiliary quotient is \(O^q/(\alpha T O^m)\simeq O^{q-m}\oplus (O/(\alpha))^m\), using the primitive splitting of \(T\). At the moving prime \(P\), \(M\) is a unit and the actual new shift \(w'/M\) is itself in the killed submodule \(\alpha T O^m\). Thus taking the invariant closure erases the intended shift at depth two **even if one retains the remaining torsion**. It is not a remedy for this literal kernel. A separately carried nonstable cut, another map, and the unidentified spectral kernel are outside this conclusion.
