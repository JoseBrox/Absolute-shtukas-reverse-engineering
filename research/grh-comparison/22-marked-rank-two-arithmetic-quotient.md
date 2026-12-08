# CP-053 / CB38–39 — A common marked rank-two arithmetic quotient at the active places

**Track:** D/main, F0.5c. **Status:** exact rational quotient, actual local cohomological comparisons, and good-normalization odd-prime divisibility statements, using AP19/AP42a and CB27–29/CB36–37. No higher AP47-dependent period formula is used. This is a new rank-two arithmetic diagram with a fixed rational kernel; the rank-one quotient alone does not retain every class. No independent global lower bound, AP4 or RAG-P1.

## CB38. A single rational kernel removes the repeated-depth forward cost

Assume a primitive positive triple \(a+b=c>32\), with all three channels active. Work in a single retained even weight \(k\ge4\). Use AP19's rational indexed class space \(U=U_k\) of dimension three, with the normalized classes \(g_a,g_b,g_c\). Use the actual AP20 lattice \(\Lambda_\ell^U\) in each coefficient realization. Put
\[
 \eta=g_a+g_b+g_c,\quad
 B=\eta\wedge U\subset\bigwedge^2 U,\quad
 e_a=\eta\wedge(g_b-g_c),\quad e_b=\eta\wedge(g_c-g_a),\quad
 e_c=\eta\wedge(g_a-g_b).
\]
Here \(B\) has dimension two and \(e_a+e_b+e_c=0\); every two of these vectors form a basis, with determinant \(\pm1\) relative to \(e_a,e_b\). These are the three exterior directions of CB36–37 in the common exterior space. Define the rational map \(f:B\to\mathbb Q\) by
\[
 f(e_a)=a,\quad f(e_b)=b,\quad f(e_c)=-c .
\]
Its kernel \(K=\mathbb Q(b e_a-a e_b)\) is a single rational marked line, specified by the actual homogeneous relation. Write \(Q=B/K\) and \(\bar e_i\) for the classes of the exterior directions. The geometric tensor map of CB37 is \(-f\omega^2/c\) in these orientations, so it has the same kernel. The point here is to use this kernel on the *actual* arithmetic classes, not simply identify their Hodge tensors.

At an active Tate completion \(p\), use the actual normalized residue \(\rho_{p,k}\) of AP19 with \(\rho_{p,k}(\eta)=1\) and the original even-weight Tate coefficient of GT7. Put
\[
 H_p=H^1(\mathbb Q_p,\operatorname{Sym}^k H_q(1))[1/p]_{\mathrm{val}=0},
 \qquad L_p=\Lambda_{q,0}.
\]
As usual this notation for \(H_p\) means the rational local coefficient cohomology in its zero projected valuation subspace. The local integral-image lattice is \(L_p\). Define the actual rational map
\[
 W_p:B_{\mathbb Q_p}\to H_p,\qquad
 W_p(\eta\wedge x)=\operatorname{res}_p(x-\rho_{p,k}(x)\eta).
 \tag{38.1}
\]
It is well-defined because \(B\simeq U/\mathbb Q\eta\) and the contraction kills \(\eta\). It is precisely the unscaled actual alternating class of AP35/CB37 on each \(e_i\). It is linear, so the three arithmetic images satisfy the same linear relation. It does NOT identify the three images by the scalar geometric switch.

Use the actual quotient and image lattice
\[
 H_p^{\rm quot}=H_p/W_p(K_{\mathbb Q_p}),\qquad
 L_p^{\rm quot}=\operatorname{im}(L_p\to H_p^{\rm quot}).
\]
The kernel is a rational subspace, and hence the intersection with \(L_p\) is saturated. The image is a full lattice in the quotient. In particular these are specified norms from local cohomology, not norms transported from the desired exterior line. Keep the whole diagram (38.1), its marked kernel \(W_p(K)\), and its lattice intersection, in addition to the quotient. There is a canonical induced map
\[
 \bar W_p:Q_{\mathbb Q_p}\to H_p^{\rm quot}.
 \tag{38.2}
\]
It may be zero if the two actual arithmetic directions fail to be independent. No inverse norm is assigned in that case.

The geometric switch becomes an exact equality **in this quotient**: \(W_p(e_i)-(f(e_i)/f(e_j))W_p(e_j)\) lies in \(W_p(K)\). The original difference is not asserted small in the full local lattice; it is retained as marked kernel data. This specifically addresses AP62 and RA36: the residual class is not equated with zero in the full arithmetic coefficient realization. In particular (38.2) is not an additive Čech descent law for RAG's fifth-difference classes or a resolution of RA23 curvature.

### Uniform active-place forward budget

Give the target quotient the lattice \(pL_p^{\rm quot}\), the one-layer reduced-radical modification, as in the actual carrying construction. For each of the three selected \(J_{k,i}\) of CB37, the map \(e_i\mapsto\bar e_i\) followed by (38.2) has
\[
 \sum_{p\ \mathrm{active}}\log^+\|\bar W_p|_{J_{k,i}}\|
 \ \le\ 2\log G_*+\log D_k .
 \tag{38.3}
\]
This includes all active odd and dyadic Tate places; it is one-sided and does not assert local nonvanishing at every place. There is no extra \(1/p\) in (38.2); the target carries its one layer of \(p\), so the equivalent map into the unmodified quotient lattice would divide by \(p\).

Proof: at each active \(p\) choose a channel \(j\) with \(f(e_j)\) a \(p\)-unit. Such a channel exists because the integers of a primitive triple are pairwise coprime. In the fixed rational quotient,
\(\bar e_i=(f(e_i)/f(e_j))\bar e_j\). This is only a way of calculating the norm of the SAME quotient map, not a prime-dependent choice of an unrelated detector. By AP20 and the integral indexed residue coefficients of \(\eta,\xi_j\), \(D_k W_p(e_j)\in L_p\). At an active prime, CB37 has \(m_{p,i}=v_p(n_i)=v_p(f(e_i))\), where \(n_i=a,b,c\). Its upper inclusion says \(J_{k,i}\otimes\mathbb Z_p\subset G_*^{-2}p^{1-m_{p,i}}\mathbb Z_p e_i\). The image under (38.2) is consequently in \(D_k^{-1}G_*^{-2}pL_p^{\rm quot}\). Sum the positive logarithms over active primes. This proves (38.3) without any repeated-prime-height term, including for large-deficit triples. It is not a two-sided all-place norm theorem.

The comparison differs fundamentally from declaring the carried full selected class integral in the unmodified cohomology: it uses the *quotient by its marked relation*. Its kernel has actual arithmetic and real size, not zero cost. CB39 computes the surviving local class, and CB40–41 below supply a real quotient metric and a genuine global indexed rational lattice. The latter still needs an independent lower bound.

## CB39. Exact joint mod-p detector and the local quotient inverse problem

Use an odd active prime \(p>k+2\) with the good weight-normalization conditions of CB27–28, and also exclude the numerator/denominator primes of the nonzero factors \(\alpha,\beta,\psi_0\) below; their weight heights are bounded as in AP20. For exact unit norm relative to the global carrying lattice also exclude \(p\mid D_kG_*\). The local pure coefficient is that of \(q=t^2\), with \(d=v_p(t)>0\). Denote the local isolated and moving torsion labels by \(0,+,-\). Write \(E_0,E_+,E_-\) for the corresponding individual level-four classes of AP42a, put
\[
 \alpha=[b_k(1-r_k)]^{-1},\quad
 \beta=[b_k(1+2r_k)]^{-1},\quad
 \psi_0=\alpha-\beta .
\]
After choosing signs in the two exterior basis directions, the selected and one nonselected actual alternating classes are
\[
 X=\alpha(E_+-E_-),\quad
 Y_1=\alpha(E_0-E_+)-\beta(E_0+E_++E_-).
\]
These are actual images of signed \(e_i,e_j\) under \(W_p\), where \(i\) is the local isolated channel, and \(j\ne i\). The signs of \(f(e_i)\), \(f(e_j)\) in this basis must be changed correspondingly. Set
\[
 Z=Y_1+X/2=\psi_0 E_0-(\alpha/2+\beta)(E_++E_-).
 \tag{39.1}
\]
The augmentation term cancels, since \(\alpha(1-r_k)=\beta(1+2r_k)\). The bottom cyclotomic contribution is \(C_0=\psi_0 C_{p,k}\), with its actual normalization and injection, not a chosen unit.

### An even-row identity in actual cohomology

Write \(Q_\ell^\epsilon=(\Psi_\ell^\epsilon)_*P_k(\epsilon t^\ell)\) for the full multiplicative moments in AP34b/AP42a. For odd \(p\) there is the exact relation
\[
 Q_\ell^+ + Q_\ell^-=2^{-k}Q_{2\ell}^+ .
 \tag{39.2}
\]
Indeed at finite level \(M=p^N\), the map \(x\mapsto -x\) identifies the roots of \(t^\ell\) and \(-t^\ell\), with identical coefficients \([4]x\) in the Tate torsion. Adding the two Kummer classes replaces the unit by \(1-x^2\). The map \(x\mapsto x^2\) is an isomorphism of the finite root schemes to those of \(t^{2\ell}\) (because \(M\) is odd); the coefficient is multiplied by two, hence its ordinary symmetric \(k\)-power by \(2^k\). This proves the identity by trace at every level and hence for the integral compatible classes. No period-ring equality or substitution at a horizontal divisor is used.

Consequently (39.1) is the actual full class
\[
 Z=C_0-\frac{1}{2k!}\left\{
       \psi_0\sum_{\ell\ge2,\ \ell\ {\rm even}}Q_\ell^-
       -2^{-k}(\alpha/2+\beta)\sum_{\ell\ {\rm odd},\ \ell\ge1}Q_{2\ell}^+
       \right\}.
 \tag{39.3}
\]
The first positive-order rows are at index two. In the coefficient of their signed leading terms the relevant scalar is
\[
 \psi_0+2^{-k}(\alpha/2+\beta)=3\alpha,
\]
as follows by substituting \(r_k=2^{-k-1}-1\). This is a unit at the indicated primes. In particular the *actual first projected unit logarithms* satisfy
\[
 v_p(\log_{\rm Kum}X)=d,\qquad
 v_p(\log_{\rm Kum}Z)=2d .
 \tag{39.4}
\]
For \(Z\), the first term is a nonzero unit multiple of \(t^2\) by (39.3) and \(\log(1\pm t^2)\); all later terms have strictly higher valuation (use \(nd-v_p(n)>d\) for odd \(p\), \(n\ge2\)). Its cyclotomic bottom has zero top projection. The \(X\) assertion is AP29/AP35. Both are statements about the projected Kummer logarithm, not the disputed higher filtered parameters.

### First surviving grades of the two independent directions

At the large primes in question the integral cohomology of the truncated modules is torsion-free; the exact coefficient sequences and restriction-kernel lemma of CB27–29 apply. Denote by \(A_Z=Z-C_0\) the positive-order part. For truncations through grade \(r\), CB27 applied to (39.3) gives
\[
 A_Z\ \text{has first nonzero mod-}p\text{ truncated grade }2d-1
 \quad\text{if }2d\le k+1;
 \qquad
 A_Z\in pL_p\ \text{if }2d\ge k+2.
 \tag{39.5}
\]
To see the first assertion, all grades below \(2d-1\) have vanishing finite root Kummer tests by the deep part of CB27; the top class vanishes by the unit depth at least two. In grade \(2d-1\), the index-two signed radicands have the same exact leading Kummer-unit filtration exponent, and their combined coefficient is a unit by the displayed identity \(3\alpha\); all larger even indices have zero tests at this truncation. Here \(p\nmid d\) in the shallow range. This is precisely the noncancellation proof of CB28 with the first index two instead of one, including descent of the vanishing lower truncated tests by the restriction-kernel lemma. At depths outside that range the deep unit bound needs no maximal radical degree. This proves (39.5) from the actual finite root schemes. The cyclotomic term is confined to the last grade and is not included in (39.5).

By CB28 the first surviving grade of \(X\) is \(d-1\) for \(d\le k+1\). Therefore:

* If \(1\le 2d\le k\), \(X,Z\) are linearly independent modulo \(pL_p\), irrespective of the cyclotomic constant. Their first surviving grades \(d-1,2d-1\) are distinct and below the last grade. In particular the rank-two actual arithmetic image is saturated and the quotient (38.2) is nonzero and primitive on a unit lift.
* If \(k+2\le2d\) and \(d\le k\), the mod-\(p\) test for the second direction is precisely the actual cyclotomic class \(C_0\). If it is primitive (e.g. the sufficient AP48/CB26 Bernoulli test), the first grade \(d-1<k\) of \(X\) and its bottom direction are distinct, so the same saturated rank-two conclusion holds. If the cyclotomic test fails, no primitive second-direction claim follows.
* At \(d=k+1\), the reduction of \(X\) is a nonzero bottom class; the reduction of \(Z\) is bottom or zero. The rank-two image cannot be saturated modulo \(p\) by these generators. This is a new joint-direction critical-depth obstruction even when the single nonselected vector might be primitive.

For \(k=4\), the unconditional joint primitive range is \(d=1,2\), and the bottom-primitive hypothesis extends it to \(d=3,4\). This includes the actual balanced square-numerator test of CB30. Its primitive grade-one selected residual is *not erased* in the whole diagram: the selected direction occurs in the marked kernel below, while the independent grade-three even direction gives a nonzero quotient class. No higher periods are needed for this test.

### Exact kernel order and the residual inverse cost

Write \(f_i,f_j\) for the signed values of \(f\) on the exterior basis giving \(X,Y_1\) above. Then \(v_p(f_i)=d\), \(f_j\) is a unit. The actual image of the marked relation \(f_j e_i-f_i e_j\) is
\[
 (f_j+f_i/2)X-f_i Z.
\]
Thus \(W_p(K)\) is generated by \(H=X-uZ\), with \(u=f_i/(f_j+f_i/2)\), \(v_p(u)=d\). This vector is nonzero by (39.4). Write \(s=\operatorname{ord}_{L_p}X\), so \(0\le s\le d-1\) by the unit-log lattice \(p\mathbb Z_p\). Since \(Z\in L_p\), the exact order of \(H\) is \(s\), and the primitive saturated kernel is \(p^{-s}H\). The unit factor \(f_j+f_i/2\) in the original relation is recorded; no unknown division is used. Its original marked lattice generator has quotient of length \(s\) in the saturated kernel. In the rational quotient \(X=uZ\), so \(Y_1=(1-u/2)Z\) there, and \(1-u/2\) is a unit. Hence the local detector on a \(p\)-unit lift of \(Q\) is, up to a unit, the class of \(Z\) modulo the actual saturated kernel. At a good-normalization prime with \(p\nmid D_kG_*\), the CB37 source maps to that unit lift times \(p\); the use of target \(pL_p^{\rm quot}\) gives **unit norm in both directions** in the two saturated ranges above. On the square-numerator family the original ordinary full-class detector cost one factor of \(p\); the marked rank-two quotient has a unit comparison at this prime because its discarded direction is exactly specified. This is not a bound for extracting the unscaled full selected class back from the quotient.

When \(X,Z\) are rationally independent, put
\[
 b_p^{\rm quot}=\operatorname{ord}_{L_p^{\rm quot}}(\bar Z).
\]
An exact determinant identity is
\[
 \operatorname{ord}_{\wedge^2 L_p}(X\wedge Z)=s+b_p^{\rm quot}.
 \tag{39.6}
\]
Indeed replace \(X\) by \(H\), divide by \(p^s\) to obtain the primitive kernel generator, and extend that generator to an integral basis of \(L_p\). The exterior divisibility is then exactly the quotient divisibility plus \(s\). This gives an explicit remaining directional inverse problem, rather than a cost computed only from \(d\). When \(d=k+1\) and the quotient is nonzero its order is at least one, since the primitive kernel and both mod-\(p\) images lie in the same bottom line.

There is also a useful depth-dependent sufficient nonvanishing and inverse estimate. Let \(z=\operatorname{ord}_{L_p}Z\) (finite by (39.4)). If \(z<d+s\), then the quotient is nonzero and
\[
 z\ \le b_p^{\rm quot}\ \le z+d-s-1 .
 \tag{39.7}
\]
For the proof normalize \(Z'=p^{-z}Z\), \(H'=p^{-s}H\); both are primitive. Their first logarithms have respective valuations \(2d-z\) and \(d-s\), which are distinct by the hypothesis. Thus they cannot be proportional by a unit, and proportional primitive vectors would require a unit. If \(b_p^{\rm quot}>z\), there is a unit \(v\in\mathbb Z_p^\times\) with \(Z'-v H'\in p^{b_p^{\rm quot}-z}L_p\), by the primitive kernel and quotient lattice. The first log of this difference has valuation \(d-s\); integral zero-valuation cohomology maps to the unit-log lattice \(p\mathbb Z_p\). This proves the upper bound. If \(b_p^{\rm quot}=z\) it follows from \(s\le d-1\) directly.

For example, when \(C_0\) is primitive and \(2d\ge k+2\), (39.5) gives \(z=0\). Thus the quotient is rationally nonzero even at the critical and deeper contacts, with \(0\le b_p^{\rm quot}\le d-s-1\). More generally if the actual finite bottom order is \(\nu\), the all-level sufficient divisibility of CB29 (or A107, applied to each even index \(\ell\ge2\)) makes the positive-order part of (39.3) divisible by \(p^{\nu+1}\) whenever
\[
 2d>\frac{p^{\nu+1}+kp}{p-1}.
\]
Then \(z=\nu\), and (39.7) applies if \(\nu<d+s\). These are genuine estimates in actual cohomology, but need not be sublinear globally at deeper contacts. No all-prime cyclotomic nonvanishing or effective uniform size theorem is asserted. At exceptional small primes the uniform forward argument of CB38 holds, but the joint rank and saturated quotient inverse require separate arithmetic tests.

The forward improvement on all active places and this marked inverse problem are valid also on the original large-deficit regime, with no hypothesis about how its primes are distributed. They do not prove an independent lower bound. The rank-one quotient must not be used without its discarded arithmetic kernel if preservation of the full extension data is required. The exact finite cost of a pure enlargement CB32/CB35, the pure Frobenius source factor AP36/A90, and the higher original-model filtered comparison remain separate obligations.
