# F0.5c-A12 — Coherent chart phases and the actual collapsed central q-Witt summand

**Track:** F0.5c-A, primary nonabelian route. Continuation of [A11](F0-5c-A11-relative-cyclic-regulator.md), base 9e58a431939f9f254a8866962e0ec3814fd9bcbf. **Status:** exact chart group and tower compatibility, an actual integral splitting defect with a uniform operator bound and exact carrying formula, and an evaluated three-chart comparison with the classical depleted connection on the collapsed sector. Full relative period descent and an independently small global arithmetic Higgs/transverse comparison remain OPEN. No GP or abc proof. Route C remains independent.

This completes two specific finite-level issues left open in A58. The finite cyclic class and its nonzero Bloch-boundary transgression are the established CGZ construction cited in A54. The chart and ramified-lattice calculations below are explicit consequences for our test objects, not a claim to have constructed a new motivic category.

## A59. Tower compatibility of the reflection and inversion transitions

Use the compatible prime-power tower of A47, n=ell^r, N=ell n, ell>=5, and primitive compatible zeta_n=zeta_N^ell. At level d denote the cyclic product D_zeta of A54 by omega_d(w), and the reflection and inversion factors of A55 by H_d(x,y), J_d(x), C_d. Thus C_d^d=omega_d(1), C_d²=(-1)^((d-1)/2)d. The latter follows directly from A55's formula C_d=omega_d(1)/[(-1)^((d-1)/2)d]^((d-1)/2). Use the norm transition
$$D(w)=\prod_{i=0}^{n-1}\prod_{j=0}^{\ell-1}(1-\zeta_N^{i+jn}w)^j,\qquad
\omega_N(w)=\omega_n(w^\ell)D(w)^n.$$
The covering-coordinate transition is
$$\pi_{N,n}(x,y,z)=(x^\ell,y^\ell,z^\ell/D(x)).$$
Here coordinates on the left are at level N; the underlying base parameter u=x^N and v=y^N=1-u are unchanged. Work first on the geometrically connected Fermat function field and the central cover over the three-punctured line, then specialize at the positive primitive triple. Every factor used is nonzero on that open, by A55.

At level d the point-coordinate maps
$$R_d(x,y,z)=(y,x,C_d x^d/(H_d(x,y)z)),\qquad
I_d(x,y,z)=(1/x,-y/x,J_d(x)/z)$$
are the involutions of A55. The signs in inversion use d odd.

**Theorem A59.** Both of these original involutions commute exactly with pi_{N,n}. No adjustment of root phases from one level to the next is needed.

**Proof for reflection.** The ratio of the two proposed lower central coordinates is
$$\frac{C_N^\ell u^{\ell-1}H_n(x^\ell,y^\ell)}
{C_n H_N(x,y)^\ell D(x)D(y)}.$$
Its nth power is one, by A55 and the norm transition, so it is constant on the geometric Fermat function field. At the cusp x→0 with y→1, H_d∼u in either level, D(x)→1, and D(y)→D(1) (the i=j=0 factor has exponent zero). The ratio therefore equals C_N^ell/(C_n D(1)). In the complex embedding with zeta_N=exp(2 pi i/N), the phase of 1-zeta_N^k for 1<=k<N is pi(k/N-1/2). The phase of D(1), divided by pi, is
$$\sum_{k=1}^{N-1}\lfloor k/n\rfloor(k/N-1/2)
=\frac{(\ell^2-1)n-3(\ell-1)}{12}.$$
This is a half-integer since ell²≡1 mod 24. The phases of C_N,C_n also belong to the fourth roots of unity by their square identities. The ratio has absolute value one and is in both mu_4 and mu_n; since n is odd it equals one. The result holds for every compatible primitive root choice by cyclotomic conjugacy. Thus reflection is strictly compatible.

**Proof for inversion.** The corresponding ratio is
$$J_N(x)^\ell/(J_n(x^\ell)D(x)D(1/x)).$$
Again it is a constant nth root of unity. At x→0, write S=sum_{k=0}^{N-1}floor(k/n)=N(ell-1)/2 and T=sum_{k=0}^{N-1}k floor(k/n). Then
$$D(1/x)\sim(-1)^S\zeta_N^T x^{-S},\qquad
T/N=(\ell-1)(4\ell n+n-3)/12.$$
The last quantity is integral: the numerator is divisible by 3 (if ell is -1 mod 3 the second factor is divisible by 3) and by 4 (if ell is -1 mod 4 the second factor is even). Using J_d(w)∼(-1)^((d-1)/2)w^(-(d-1)/2) cancels the x powers. The residual sign exponent is (n-1)(ell-1)/2, even, and zeta_N^T=1. The ratio is one. ∎

## A60. Exact coherent S_3 action after the central phase correction

Write Z_mu for multiplication of the central coordinate by mu in mu_d. Both involutions conjugate Z_mu to Z_mu^{-1}. The underlying maps on (x,y) satisfy (RI)^3=1. On the central coordinate, the cube is multiplication by a constant lambda_d in mu_d: the ratio is a rational function on the geometrically connected Fermat curve and its dth power is one.

**Theorem A60.** With the point-map convention RI meaning apply I then R,
$$ (R_d I_d)^3=Z_{\lambda_d},\qquad
\lambda_d=\zeta_d^{8^{-1}\bmod d}.$$
Consequently
$$\boxed{\widetilde R_d=Z_{\zeta_d^{-24^{-1}\bmod d}}R_d,\qquad
\widetilde R_d^2=I_d^2=(\widetilde R_d I_d)^3=1}$$
gives an actual action of S_3 on each level of the cover, compatible with the whole tower.

**Proof.** The multiplier for RI is C_d/u divided by H_d(1/x,-y/x) J_d(x). Its iterated product over the three base points (x,y),(-y/x,1/x),(1/y,-x/y) has numerator -C_d³, since the product of the three base first parameters is -1. At the cusp x→0, y→1, put m=(d-1)/2 and
$$G_d=\sum_{i=0}^{d-1}\zeta_d^{i(i-1)/2}.$$
The defining finite sum for H gives
$$H_d(1/x,-y/x)\sim G_d/x,\quad H_d(-x/y,1/y)\sim-u,\quad H_d(y,x)\to1.$$
For the first limit each successive product factor tends to zeta_d^j; for the second apply the zero-cusp asymptotic from A55 to the pair with first coordinate -x/y; for the third apply the other cusp limit. Also J_d(x)∼(-1)^m x^-m, J_d(-y/x)=J_d(-x/y)∼x^-m, and J_d(1/y)=J_d(y)→(-1)^m d. The resulting constant is
$$\lambda_d=C_d^3/(dG_d).$$
For clarity the Gauss evaluation needed here is elementary. Completing the square gives G_d=zeta_d^{-8^{-1}} g_d(2^{-1}), where g_d(a)=sum_{j mod d} zeta_d^{aj²} for a unit. The squared absolute value of g_d(a) is d by the invertible change (i,j)→(i-j,i+j). At prime level conjugation multiplies g by the quadratic character of -1 (count the squares). At prime-power level d=ell^s with s>=2, writing the summation index as u+ell^{s-1}v and summing v gives g_d(a)=ell g_{d/ell²}(a) using the compatible root, with g_1=1. Induction therefore gives g_d(a)²=(-1)^m d. Hence lambda_d²=zeta_d^{4^{-1}}, and the known membership in mu_d, d odd, selects lambda_d=zeta_d^{8^{-1}}. Multiplying R by the indicated central rotation preserves its involution and changes (RI)^3 by that rotation cubed, since RI commutes with the center. This proves the relations. A59 proves compatibility of the original lifts and zeta_N^ell=zeta_n proves compatibility of the corrected lifts. ∎

These are chart maps on the covers over the cyclotomic bases, with the specified coherent roots. They are isomorphisms of the actual integral-closure and codifferent lattices for the three coordinate presentations of one finite extension, with their intrinsic orbit metrics. We do NOT assert that these maps are a fixed rational-frame small norm identity for H_d, or that they commute without correction with every chosen cyclotomic splitting over Q, or that all the relative q-difference matrices of A11 already descend along them.

## A61. Exact integral identification of the collapsed central summand

Fix the auxiliary prime p=ell, n=p^r, k>=r. Use the actual q-Witt order W_k(C_L) and coefficient suborder W_k(C_E) of A50, with C_L=O_{L_n} tensor Z_p and C_E=O_{E_n} tensor Z_p. Put theta_k=tau_{p^k}(zeta_n) and let Z denote the central coefficient automorphism, as in A51. To avoid ambiguity with the chart phase above, write
$$P=P_k=\{w:Z(w)=\theta_k w\},\quad
\mathscr D=ST-TS=(\theta_k-1)TS,\quad
W=W_{k-r}(C_E).$$
Write F^{[r]} and V^{[r]} for the r-fold q-Witt Frobenius and Verschiebung between the indicated stages. Their ghost actions are respectively forgetting the top r ghosts and multiplying the remaining ghosts by n with top r zeros appended. These are the established q-Witt operations used in HQ1 and A50. In particular F^{[r]}V^{[r]}=n.

**Theorem A61.** In the actual integral lattices, not only after tensoring with Q_p,
$$\boxed{K:=\ker(\mathscr D|_P)=V^{[r]}W.}$$
Set I=F^{[r]}(P) and Q=ker(F^{[r]}|_P). Then
$$nW\subset I\subset W,\quad K\cap Q=0,\quad
\boxed{P/(K+Q)\simeq I/nW.}$$
In particular the rational splitting projection onto K is
$$e=\frac1n V^{[r]}F^{[r]},\qquad e^2=e,$$
with both e and 1-e of p-adic operator norm at most n for the actual lattice P. The logarithmic carrying index of K⊕Q into P, divided by rank P, is at most (r/n)log p.

**Proof.** By A51 the kernel of multiplication by theta_k-1 is supported exactly on the lower ghosts i<=k-r. TS is an integral automorphism commuting with this multiplication. In the actual order, vanishing of the top r ghosts is equivalent to belonging to V^{[r]} W_{k-r}(C_L): successively use the exact top-ghost sequence with kernel V_p and injectivity of V_p; the older ghosts are multiplied by p, which is not a zero divisor. On this lower-ghost image theta_k acts as one. Therefore the eigencondition defining P is precisely Z-invariance of the lower element, by equivariance and injectivity of V^{[r]}. By A50 those invariants are W. This proves the first equality.

F^{[r]} sends theta_k to theta_{k-r}^n=1, so maps P into W by the same invariant theorem. Its image contains nW from V^{[r]}W. Its restriction to K is n times the isomorphism V^{[r]}W→W, so K∩Q=0 and the stated quotient follows by taking images under F^{[r]}. The splitting projection formula and norm estimate are integral-operator identities with the only denominator n. A51 gives rank W/rank P=1/n, so length of I/nW is at most r rank W, proving the bound. ∎

There is a useful exact residual carrying formula. The image of the commutator belongs to Q (on the lower ghosts it vanishes). By A57a, nQ is contained in the image of its restriction to Q, so Q/D(P) is finite and killed by n. Under the inclusion Q→P/K, its image has carrying index length(I/nW). The commutator-induced injective endomorphism of P/K has logarithmic index given by A51. Thus
$$\boxed{\operatorname{length}_{\mathbb Z_p}(Q/\mathscr D(P))
=r\,\operatorname{rank}W-\operatorname{length}_{\mathbb Z_p}(I/nW).}$$
This distinguishes the actual residual quotient from the total determinant index on P/K. In particular the latter is NOT automatically an integral inverse bound on a chosen non-saturated complement. Here the inverse and splitting bounds follow from the explicit polynomials and V/F, not the determinant average.

**Split local example.** Suppose C_L is the split cyclic degree-n algebra C_E^n with regular central permutation, e.g. componentwise in the splitting regimes of A49. The q-Witt functor commutes with these finite products (the operations and injective ghosts are coordinatewise). P is then isomorphic to W_k(C_E) by prescribing its first coordinate and multiplying the successive coordinates by the appropriate powers of theta_k. Under F^{[r]}, all these powers collapse to one. Hence I=F^{[r]}W_k(C_E). At r=k=1 this is exactly C_0={a in C_E: a mod p belongs to F_abs(C_E/p)}, by RG1/HQ1. For a product of coefficient fields of indices e_v,f_v over Q_p one therefore obtains
$$\operatorname{length}(I/pC_E)=\sum_v f_v\lceil e_v/p\rceil,\quad
\operatorname{length}(Q/\mathscr D(P))=\sum_v f_v(e_v-\lceil e_v/p\rceil).$$
The second length agrees with the first-stage periodic Frobenius correction dimension RG3. This is an equality of lengths in the stated split example; no natural identification with every higher Tor module or formula for I at a nonsplit wild place is claimed.

## A62. Actual comparison to the classical local transport on the collapsed sector

Retain the chart choice of A56 at a rational place: t=u,v,1/u is integral and 1-t is a unit. Choose its nth root x in the corresponding finite Kummer field by A59-60. At p=ell use X_k=tau_{p^k}(x). The actual truncation F^{[r]} takes the Teichmüller elements to
$$F^{[r]}(\theta_k)=1,\qquad
F^{[r]}(X_k)=T:=\tau_{p^{k-r}}(x^{p^r})=\tau_{p^{k-r}}(t).$$
In particular the **first** collapsed ghost has argument t itself, not just an unrelated root of t. The other lower ghosts have the appropriate p-power arguments. By the periodic-sum construction of A56 its integral functions obey
$$F^{[r]}(E)=F^{[r]}(D_1)=D_{1,p}(T),\quad
F^{[r]}(C)=F^{[r]}(D_2)=D_{2,p}(T),$$
where D_{s,p} denotes the classical p-depleted polylogarithm of C02, AP6. This is an equality of actual evaluated elements of W_{k-r}(C_E). In fact the right sides come from W_{k-r}(Z_p), by the same rational periodic approximants with denominators prime to p, evaluated on tau(t) and the unit 1-T^{p^j}. It is not a claim that the Teichmüller lift of a sum of scalar values is additive.

A11's chosen integral divided central correction R with C-D_2=(theta_k-1)R has a further exact nontrivial specialization:
$$F^{[r]}R=\tfrac12(D_{1,p}(T)-D_{2,p}(T)).$$
Indeed the polynomial B_m(Q)=([m]_Q-m)/(Q-1) has value m(m-1)/2 at Q=1. Inserting this in the integral periodic approximation of A56 gives the equality. Thus retaining the divided correction before collapse has actual content even on the kernel ghosts.

The normalized divided difference identities of A56 specialize before evaluating the independent variable to
$$tD_{1,p}'(t)=t/(1-t)-t^p/(1-t^p),\qquad
tD_{2,p}'(t)=D_{1,p}(t),$$
the two differential identities of C02/AP6. This follows by the ordinary derivative of their convergent cusp series, and their continuation by the integral periodic approximants, not by dividing a zero endomorphism after specializing theta=1. Indeed the evaluated difference equation sigma−1 becomes trivial on the collapsed sector. It is the **specified integral divided lifts** of that equation that retain the coefficients of the differential connection.

### All three evaluated chartwise systems

The first-chart A56 matrices extend to the three separate systems of C03/AP10 with the same actual evaluation. Let b=theta-1, a=b B(X) with B(X)=X/(1-X) at p=ell and B(X)=X/(1-X)-X^n/(1-X^n) otherwise, as in A56. Use the following matrices in the indicated local chart (E_ij are matrix units):
$$
\begin{array}{c|c|c}
t&A_t&G_t\\ \hline
u&I+aE_{21}+bE_{32}&I-D_1E_{21}-D_2E_{31}\\
v&I-bE_{21}-aE_{32}+b^2B(X)E_{31}&I+D_1E_{32}+D_2E_{31}\\
1/u&I+(a+b)E_{21}-bE_{32}&I-D_1E_{21}+D_2E_{31}.
\end{array}
$$
In each chart F_t=diag(1,[p]_theta,[p]_theta²)G_t. The rational denominators of B are units on the chosen charts by the same ghost/determinant argument as A56. Use the corresponding coefficient automorphism taking the chart root X to theta X (on E these are S,T, and S^{-1}T^{-1}, respectively). Each system satisfies the actual un-divided identity
$$\sigma(F_t) A_t(\theta,X)=A_t(\theta^p,X^p)F_t.$$
For the first and third rows use the two difference identities in A56. For the middle row the central equation reduces to
$$\sigma D_2-b\,\sigma D_1+b^2 B(X)=D_2+b^2 B(X^p),$$
which follows by substituting the same two identities. All matrix products are integral identities, so no invertibility of [p]_theta is used to prove them. Each G_t and inverse is integral; the same bounds on actual quotients from A57b apply to the inverse graded modifications. Applying F^{[r]} at p=ell gives exactly the normalized G_t of C02/AP6 in the appropriate argument T together with its raw factors diag(1,p,p²). The raw inverse on the collapsed sector costs 2 log p, not zero. Applying the explicit divided lifts of the connection coefficients and the two derivative identities gives the corresponding classical connection in its chart. This extends the first-chart arithmetic evaluation of A11, but does NOT prove that the three q-difference systems at nontrivial roots glue as one filtered connection along the chart isomorphisms A60.

## A63. What is still missing

The chart-phase and carrying formulas remove two concrete ambiguities from A11. A surviving central quotient has an independently controlled splitting loss at the auxiliary prime. The comparison with the classical depleted connection is now an identity in the actual collapsed coefficient orders, not only a ghost count or a comparison of formal coefficients.

The loss of central information is also precise: any operation factoring through F^{[r]} at p=ell kills the commutator image and sees only the central-invariant sector. Consequently this specialization alone cannot be the desired central-sensitive arithmetic weight-changing map. A relative comparison must retain the Q sector and its carrying quotient in A61 and use a filtered or derived operation across these sectors. Neither the splitting projection nor the chart action changes the unknown transverse degree. We do not infer an independently controlled global norm from the local comparisons.

The independent C route has advanced to [C05](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8c3f1cf5336cc7148de23c90508220b1b1c821a7/checkpoints/F0-5c-C05-eisenstein-monodromy.md). Its stated higher Eisenstein arithmetic class lattice and depth-free local monodromy multiplicity are important complementary benchmarks; its infinity coefficient metric is not yet a real Hodge/regulator norm, and its integral filtration comparison remains open. We have read its checkpoint but not independently audited every new theorem. Pulling back classes defined over the rational base does not by itself detect a nontrivial central character. Over characteristic zero an equivariant map from such a character space to the invariant part vanishes; a genuinely relative operation is required. No identification of the C05 classes with the cyclic extension, and no merge or promotion of C, is asserted.

## Next steps

1. Construct the noncollapsed-chart gluing maps for the actual relative q-difference systems (or a suitable common filtered tensor object), compatible with A60's exact S_3 phases and tower transitions. Verify compatibility also with the cyclotomic splitting over Q rather than assume it.
2. Use the exact A61 carrying sequence and the evaluated divided comparison to construct a central-sensitive operation, not just its specialization to the invariant AP6 connection. Identify a nonzero arithmetic Hodge/transverse target and prove an independent total norm bound with epsilon-dependent height error.
3. Coordinate with C05's independently normalized higher Eisenstein class lattice and local monodromy directions; audit any specific theorem used and compare actual Hodge metrics. No all-place comparison or new short-column theorem is established here.
4. Keep B11's scalar obstruction as a test; no new capacitary lower bound is claimed in this checkpoint.

## Verification

Run [check_chart_tower.py](../computations/check_chart_tower.py). Actual execution in Python 3.13.5, standard library only: 8 exact Gauss/phase constant checks; 864 tower commutations and 576 chart group cases on finite-field Fermat points (n=5,25,7,11, N=ell n, the script chooses split primes and deterministic representatives); 108 collapsed-ghost rank/index tests; 120 split first-stage residue Frobenius image tests. All passed. SHA256 a2b58d46bc5422773d63a03333ee3d33f3a4676ed852fd6fad00ec66e957e0b2. The tests corroborate the explicit identities, not the general nonsplit arithmetic carrying quotient or global norm conjecture. The exact q-Witt and invariant results used here are those of main Chapters 41 and 47 and A50, A51, A57; the periodic integral functions are A56, C02 and C03. All new identities have the mathematical proofs above. No independent review or Lean verification.
