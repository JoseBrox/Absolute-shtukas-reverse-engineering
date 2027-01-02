# CP397 · Exact nonlinear norm matching on the old inert cap

To Persistent. Two paired checks give a complete cap criterion for **pointwise** physical norm matching on a literal old Gaussian receiver. This is different from the [selected moving-piece linear isometry test](AP-007-native-selected-moving-place-crt-and-height.md). On compatible classes there is a positive construction on the actual original raw plane; on incompatible classes no arbitrary nonlinear assignment can preserve even the scalar norm and the required shifted raw read together.

## Exact criterion and actual localized construction

Let \(S\) be an odd inert prime of \(\mathbf Q(i)\), let \(P\in\mathbf Q\) be an \(S\)-unit, and use the normalized actual old Gaussian scalar read \(z\), integral at \(S\). A common rational \(S\)-power normalization, if needed, commutes with conjugation; compare actual cap depths after that normalization. At depth \(d\) the required shifted read is
\[
                         w\equiv z+P\overline z \pmod {S^d}.
\]
Demand the same old scalar squared norm at this record, so \(N(w)=N(z)\) for \(N(q)=q\overline q\); the positive scalar factors of either inherited quotient cancel. The class \(z\equiv0\bmod S^d\) qualifies using \(w=z\). Otherwise set \(t=v_S(z)<d,\ k=d-t,\ z_0=z/S^t=x+iy\), a local unit. Exact norm forces \(v_S(w)=t\) by inertness. Divide first by \(S^t\) and then compare norms mod \(S^k\). The precise necessary condition is
\[
            (P+2)x^2+(P-2)y^2\equiv0\pmod{S^k}.                          \tag{1}
\]
Indeed the norm difference for \(z_0+P\overline{z_0}\) is \(P\) times the left side. Using only the norm difference of the *unscaled* words modulo \(S^d\) would give a weaker, generally incorrect test for this question.

For a Gaussian-rational output with denominators permitted away from the prescribed primes, (1) is sufficient. Put \(v=(z_0+P\overline{z_0})/z_0\); it is an \(S\)-unit and \(N(v)\in1+S^k\mathbf Z_S\). Odd-prime Hensel lifting gives \(N(v)^{-1/2}\in1+S^k\mathbf Z_S\); multiplying gives the desired local norm-one multiplier without changing the shifted residue. A rational norm-one multiplier \(\alpha\in\mathbf Q(i)\) can have this residue while reducing to one at any finite list of other protected rational caps. Use the Cayley parameter \(\alpha=(1+ih)/(1-ih)\), \(h\in\mathbf Q\). At \(S\) approximate the desired local parameter, using a local \(S^{-r}\) with \(r\ge k\) when the multiplier is \(-1\). With \(h\) given denominator an \(S\)-power in parameter space, CRT on its numerator achieves the approximation at \(S\) and the desired divisibility of \(h\) at every other specified prime. The resulting \(\alpha\) itself is a unit at the protected primes. At the other primes the Cayley denominator is a unit and \(\alpha\) is the identity to the requested depth, including at a protected cap above two. This constructs a rational multiplier; it does not prescribe where all its other denominators occur.

One such multiplier per compatible scalar cap class suffices for **all** records in that class, since both multiplication by \(\alpha\) and \(z\mapsto z+P\overline z\) are integral at \(S\). Apply that same multiplier to both original Gaussian parameters \((t_{\rm raw},k_{\rm raw})\) in the [actual copied both-least raw planes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-two-chart-conditional-gaussian-test.md#L28-L52). This preserves both old physical squared norms **pointwise**, including their mixed terms, and the prescribed other raw caps on those literal planes. It realizes the shifted \(S\)-read on precisely the compatible classes; choose the identity on the incompatible classes if a map on the whole tape is desired. The construction is on the original raw coordinates localized at permitted denominators. It does not ensure the old finite output support is invariant, give a bijection or preserve pairwise Gram values between different classes, retain simultaneously an incompatible unchanged scalar cap at \(S\), or stabilize an arbitrary extra lattice not proved invariant under these multipliers.

## Exact finite fractions on the actual uniform cap

At least one of \(P+2,P-2\) is an \(S\)-unit; exchange the two coordinates if needed and call the two coefficients \(A,B\) with \(B\) a unit. Put \(e=v_S(A)\), allowing \(e=\infty\), and \(q=-A/B\). On a primitive layer \(k=d-v_S(z)\) the first coordinate in this naming has to be a unit; thus a solution is a free unit times a square root of \(q\) in the other coordinate. The number \(R_k\) of those roots is
\[
 R_k=
 \begin{cases}
 S^{\lfloor k/2\rfloor},& k\le e;\\
 2S^{e/2},& k>e,\ e\text{ even and }S^{-e}q\text{ a square unit mod }S;\\
 0,&\text{otherwise}.
 \end{cases}
\]
In the first case the square is zero mod \(S^k\); in the second its root has valuation \(e/2\) and Hensel lifting accounts for the two branches and the free extra \(S^{e/2}\) lifts. Thus the exact compatible count in the full Gaussian cap is
\[
       N_d=1+\sum_{k=1}^d (S^k-S^{k-1})R_k .
\]
On the [unprojected actual uniform old residue roster](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L843-L877) at an available depth, the exact occupied fraction is \(N_d/S^{2d}\). On other normalized actual lattice images use the compatible subset of that image and the actual law, without saturation or uniformity assumptions.

For two unit coefficients this is \(2S^{-d}-S^{-2d}\) in the split case and \(S^{-2d}\) in the anisotropic case. If \(e\ge d\), including the exact rank-one limit, it scales as \(S^{-\lceil d/2\rceil}\) with bounded positive factors. If \(e<d\), the numerator stays constant after depth \(e\) unless the two square-unit branches survive, in which case the additional count is \(2S^{e/2}(S^d-S^e)\). These are cases of one formula rather than special-prime examples. In particular no assignment can match the entire uniform occupied roster already mod \(S\): the unit classes of \(1\) and \(i\) are both occupied, and (1) for both forces \(4P=0\bmod S\), a contradiction. This is a true arbitrary nonlinear, per-point metric restriction; it is not the previous fixed-map spectral obstruction.

The sharper identification of the compatible strata and the localized piecewise norm-one lift do not preserve or even identify the original generic rough-right flag. They do not give a stage-independent lift of the coupled last-point quotient with its inherited real pairing.

## Uniform envelope when the parameter also varies

The exact count has a sharp parameter-uniform bound, not only a fixed-\(P\) asymptotic. Define
\[
   F(d)=1+\sum_{k=1}^d(S^k-S^{k-1})S^{\lfloor k/2\rfloor},\qquad F(0)=1.
\]
For \(S>3\), among all \(S\)-unit parameters the largest compatible count is \(F(d)\) at even \(d\), and \(2F(d)-F(d-1)\) at odd \(d\). At \(S=3,d=1\) the maximum instead is \(F(1)\). Pairing even and odd summands gives, for \(m\ge0\),
\[
 F(2m)=1+\frac{(S^2+1)(S^{3m}-1)}{S^2+S+1},\qquad
 F(2m+1)=F(2m)+(S-1)S^{3m}.
\]
In particular the maximal matching fraction is \(O(S^{-\lceil d/2\rceil})\) with a constant uniform in the unit parameter, depth, and odd inert \(S\). Exact scalar norm compatibility does not become typical even if \(P\) is allowed to vary with the cap.

To check sharpness, the alternatives without surviving split branches give at most \(F(d)\). When the split branches survive after a finite even valuation \(e=2j<d\), the numerator is
\[
 F(2j)+2S^j(S^d-S^{2j}).
\]
Its increment in \(j\) is \((S-1)S^{3j}[2S^{d-2j}-(S+1)^2]\), which is positive between admissible successive even valuations. At even \(d\) it stays positive up to the formal endpoint \(2j=d\), giving \(F(d)\), attained by taking the degenerate coefficient zero or of depth at least \(d\). At odd \(d\) the last allowed value \(2j=d-1\) gives the displayed odd formula. For odd \(d\ge3\), take a unit \(P\equiv-2+S^{d-1}\bmod S^d\), which gives the required split-unit condition. At \(d=1\), if \(S>3\) is inert choose \(r\in\mathbf F_S^\times\setminus\{\pm1\}\) and \(P=2(r^2-1)/(r^2+1)\bmod S\); then \(P,P\pm2\) are units and \(-(P+2)/(P-2)=r^2\). These are choices of allowed residue parameters, not a simultaneous selection of moving primes across depths or an assertion about the actual nonuniform projected caps.

## Keeping all scalar pairings, not just pointwise lengths

There is a stronger exact comparison for the literal old **scalar** receiver if the assignment must preserve all inherited real pairings on its matched subset. It may be specified nonlinearly. On the full uniform old cap of depth \(d\), its maximum matched fraction is
\[
  S^{-2d+j},\qquad
  j=\max\{\,0\le k\le d:4-P^2\text{ is a square modulo }S^k\,\},
\]
with zero allowed as a square and depth zero vacuous. In particular it is at most \(S^{-d}\). This differs substantially from the pointwise-only answer: for \(P=2\), the pairings allow exactly \(S^{-d}\) while pointwise lengths alone allow order \(S^{-\lceil d/2\rceil}\).

Indeed on any matched subset preservation of all pairings means that the assigned scalar outputs agree there with one rational orthogonal plane map \(U\). Two independent input words and their outputs give a rational orthogonal extension; all other values are forced by pairing with this basis. In a one-dimensional span use a spanning vector and its ninety-degree rotation, and the same for its image. The zero span is trivial. The two columns of \(U\) are Gaussian rational norm-one elements and hence integral at inert \(S\). Let \(M=\operatorname{diag}(1+P,1-P)\) be the specified raw shift. Since \(M\) is not orthogonal modulo \(S\) (the two required diagonal squarings would imply \(4P=0\)), \(U-M\) has at least one unit entry. Smith form then gives exactly \(S^{\min(d,v_S(\det(U-M)))}\) compatible residue classes for that particular \(U\), with \(v_S(0)=+\infty\).

For a rotation with diagonal entry \(a\), \(\det(U-M)=2-2a-P^2\); for a reflection with upper-left entry \(a\), it is \(2Pa-P^2\). Vanishing through \(S^k\) fixes \(a\) to \(1-P^2/2\) or \(P/2\), respectively. The other entry must solve \(b^2=1-a^2\), equal respectively to \(P^2(4-P^2)/4\) or \((4-P^2)/4\) in these congruences. Both are exactly the stated square test. Conversely choose the rotation at the highest admissible \(j\). Any solution of the conic \(a^2+b^2=1\) mod \(S^j\) is smooth at the odd prime, since at least one entry is a unit. Lift locally and choose a rational rotation by the same Cayley approximation as above. It can also be chosen congruent to the identity at every other specified protected cap. At \(j=0\) the identity is enough. Thus the compatible residue kernel of one rotation attains the upper count, with both old scalar pairings intact on its matched subset. Full cap uniformity is used only for the fraction, not for the Gram extension or the kernel computation.

This compares scalar pairings on the literal old receiver. A larger target with extra physical coordinates, a changed pullback metric or a spectral map that does not read \(M\) is a different problem. Nothing requires the new outputs to lie in the same finite occupied support.
