# F0.5c-A11 — Relative cyclic-dilogarithm chart descent and bounded divided q-Witt transport

**Track:** F0.5c-A, primary nonabelian route. Continues [A10](F0-5c-A10-nonabelian-tower.md), base f4c39faba170616c45e276a5998f92b8fc37a407. **Status:** explicit relative finite-level chart transitions, actual evaluated integral cyclic logarithms and q-difference comparison matrices in the finite ramified q-Witt orders, and uniform operator bounds for the divided commutator and graded modification on their surviving quotients. The local-to-global arithmetic Hodge/transverse comparison remains OPEN. This is not a new absolute category or a proof of GP/abc. C remains independent.

## A54. The correct relative Bloch starting point (existing theorem)

For n=ell^r, ell>=5, let F=Q(zeta_n), H the universal nth-root Kummer extension of Q over F, and Phi=Gal(H/F). Write
$$D_\zeta(x)=\prod_{i=1}^{n-1}(1-\zeta^i x)^i,\qquad x^n=u.$$
Calegari–Garoufalidis–Zagier, *Bloch groups, algebraic K-theory, units, and Nahm's conjecture*, arXiv:1712.04887, §2.2–2.5, especially Lemma 2.4, Proposition 2.5 and its transgression diagram (PDF pp.10–13), Theorem 2.11 (p.15), already construct the cyclic class for a general symbol before imposing the Bloch-kernel condition. Their class P_zeta([u])=[D_zeta(x)/D_zeta(1)] lies in (H*/H*^n)^Phi. Its transgression under the inflation–restriction sequence is, up to the indicated sign convention, the image of u wedge (1-u) under the Kummer cup product. The five-term relation holds in that target; see their proof using the cyclic hypergeometric identity on p.15. Since n is prime to 6, D_zeta(1) is an nth power and the normalizing constant does not affect the class. These statements, including the diagram with the nonzero boundary, were checked in the PDF page images. They are **known input**, not a new relative Bloch theorem here.

The distinction between descent over the abelian Kummer quotient and inflation to the absolute Galois group is essential. On the former the obstruction is nonzero for the independent pair of A47; on the latter the Steinberg relation kills the cup class. A10 gives its specified central cochain null-homotopy with actual field realization. In cochain terms, for the twisted Kummer cocycles A,B and the central C of A47,
$$\delta(C-AB/2)=-\tfrac12(A\smile B-B\smile A).$$
Here AB denotes pointwise multiplication and the twists are Z/n(1), Z/n(1), Z/n(2); the identity follows from delta(AB)=-(A cup B+B cup A). It keeps the boundary rather than converting C into a weight-two 1-cocycle. This describes a relative null-homotopy, not a new ordinary K3 regulator. The cited five-term theorem holds for classes in H*/H*^n; it does not by itself give a norm-controlled five-term equality of selected cochains or roots on finite integral models.

Our new intermediate problem is to compute finite chart descent and actual local q-Witt evaluation before taking any regulator quotient, not to reprove this known transgression.

## A55. An explicit Fourier transition in the finite nonabelian extension

Retain A47's independent positive rational pair u=a/c, v=b/c, u+v=1; put x^n=u, y^n=v, E=F(x,y). Set f_i=1-zeta^i x, omega_x=D_zeta(x), omega_y=D_zeta(y). The central extension is L=E(z_x), z_x^n=omega_x.

**Theorem A55 (reflection and inversion).** Put
$$g_i=\prod_{j=0}^{i-1}\frac{1-\zeta^j x}{y}\quad(0\le i<n),\quad
H(x,y)=(1-y)\sum_{i=0}^{n-1}g_i,$$
and let
$$C_0=\frac{D_\zeta(1)}{((-1)^{(n-1)/2}n)^{(n-1)/2}},\qquad C_0^n=D_\zeta(1).$$
Then the following are exact nonzero identities in E:
$$\omega_x\omega_y H(x,y)^n=D_\zeta(1)u^n,\qquad
uH(y,x)=vH(x,y).$$
Consequently one may take
$$\boxed{z_y=C_0u/(H(x,y)z_x),\qquad z_y^n=\omega_y.}$$
Reflection is involutive with this choice. For inversion use the pair x'=x^{-1}, y'=-y/x and
$$J(x)=(-1)^{(n-1)/2}x^{-(n-1)/2}\prod_{i=1}^{n-1}(1-\zeta^i x),\qquad
z_{x'}=J(x)/z_x.$$
Then z_{x'}^n=D_zeta(x^{-1}) and J(x^{-1})=J(x). In particular all three charts u,v,1/u have their full central fields inside the SAME L; no new arithmetic extension is needed to change chart.

**Proof.** First work on the geometric Fermat function field over F. It is the field of the geometrically connected smooth projective curve X^n+Y^n=Z^n. All f_i, x, y are units above the three-punctured base U. The norm relation makes g_i periodic modulo n with g_0=1. Put h_j=sum_i g_i zeta^(-ij). Fourier transforming y g_{i+1}=(1-zeta^i x)g_i gives
$$x h_{j-1}=(1-y\zeta^j)h_j.$$
Every coefficient here is a unit on the cover of U. At any geometric point there, h_0=0 would force all h_j=0, contradicting invertibility of the Fourier matrix and g_0=1. Thus H is a unit on the cover of U. The same argument works on the model away from n, since the finite Fourier matrix remains invertible and all factors are units.

Under S:x→zeta x, g_i→g_{i+1}/g_1, so S(H)/H=y/(1-x). Under T:y→zeta y, h_0→h_1, hence T(H)/H=x/(1-y). Together with the A47 shifted-radicand identities this shows omega_x omega_y H^n is invariant under the abelian degree-n² cover. It is an invariant unit, and is therefore a unit in F[u,u^(-1),(1-u)^(-1)], of the form constant times u^A v^B. To determine it, at u=0 take x→0 and the branch y→1. Then g_i→1, 1-y∼u/n, H∼u, omega_x→1 and omega_y→D_zeta(1). At v=0 take y→0, x→1: all g_i for i>=1 are O(y^(n-i)), so H→1 and the product tends to D_zeta(1). This gives A=n, B=0 and the displayed identity. Apply the same result with x,y reversed to see uH(y,x)/(vH(x,y)) is a constant nth root of unity; its limit as x→0, y→1 is 1. This proves the reflection relation. These unit identities specialize at every permitted rational triple, with no division by a possible vanishing Fourier sum.

Pair the factors i,n-i at x=1 to obtain D_zeta(1)^2=((-1)^((n-1)/2)n)^n, using n prime to 6. This proves C_0^n=D_zeta(1). Replacing x by x^(-1) in the cyclic product and reindexing i→n-i proves D_zeta(x)D_zeta(x^(-1))=J(x)^n: the root-of-unity factor zeta^(sum i²) is 1 because n is prime to 6, and the sign and x-powers are exactly those in J. The same reindexing gives J(x^(-1))=J(x). ∎

For reflection the actual A47 automorphisms satisfy S(z_y)=z_y, T(z_y)=(1-y)z_y/x and Z(z_y)=zeta^(-1)z_y. Thus the swap reverses the central character, as required by the sign of the wedge boundary. For inversion the induced action on the two Kummer characters is (A,B)→(-A,B-A) and the central root similarly has inverse Z-action. On the finite extension the chart identifications are identities of the common field with the displayed generators. They give isometries of the full actual integral-closure and codifferent lattices in their own induced metrics, rather than a norm bound on the rational function H in a fixed monomial frame. For example the tame valuation of u/H at a denominator prime contains the full contact depth; it is not small as a scalar in a fixed frame. We have proved the indicated involutions; we do not assert all lifted S_3 relations with arbitrary independently chosen roots, or strict compatibility of the reflection root phases over the whole tower. Using the common field at a fixed level avoids such a phase assertion. The tower in the original chart is A47.

## A56. The mixed cyclic regulator and its actual integral evaluation

Fix n=ell^r and the fields of A47. At a finite prime p choose one of the three charts t=u,v,1/u with t integral and 1-t a unit. Such a choice exists: choose the small boundary chart at bad primes and u at good primes. By A55 use the appropriate root x with x^n=t in the common E_n (for the inverse chart the root is the original x^(-1)). Write C_E=O_{E_n} tensor Z_p and C_L similarly, and W_k(C) for the actual absolute q-Witt order of main Chapter 47. For this paragraph the symbol Q for a formal variable is not the base cyclotomic variable of the q-Witt ring. In W_k(C_E) use the actual Teichmüller elements
$$\theta=\tau_{p^k}(\zeta_n),\qquad X=\tau_{p^k}(x),\qquad \theta^n=1.$$
Their i-th ghosts are zeta_n^(p^(k-i)), x^(p^(k-i)), respectively. This is genuine evaluation in the finite order, not evaluation of a nilpotent Taylor jet at a rational point.

Let I_p be the positive integers m with p not dividing m, and, if p is different from ell, also n not dividing m. Define four local quantities by their periodic-sum realizations:
$$E=\sum_{m\in I_p}\frac{X^m}{m},\quad
D_1=\sum_{m\in I_p}\frac{X^m}{[m]_\theta},\quad
D_2=\sum_{m\in I_p}\frac{X^m}{[m]_\theta^2},\quad
C=\sum_{m\in I_p}\frac{X^m}{m[m]_\theta},\qquad [m]_Q=\sum_{j=0}^{m-1}Q^j.$$
The series notation is shorthand for actual convergent periodic approximants below; on unit arguments it is NOT a convergent ordinary power series at the boundary.

**Theorem A56.** All four quantities belong to W_k(C_E), including the nonflat wild stages at ell. They satisfy
$$(\sigma-1)C=(\theta-1)E,\quad
(\sigma-1)D_2=(\theta-1)D_1,$$
where sigma is the coefficient automorphism carrying X to theta X, fixing theta (for reflection use the corresponding generator in A55). Their evaluations are compatible with q-Witt Frobenius in the precise sense that F_p takes the expression at (theta_k,X_k) to the same expression at (theta_(k-1)^p,X_(k-1)^p). This is not an unchanged-argument descent. Moreover C-D_2 belongs to (theta-1)W_k(C_E), with an actual integral chosen divided correction even on the ghosts where theta=1.

**Proof.** The ring is finite free over Z_p and embeds into its full ghost lattice. An element that is a unit in every ghost ring D_i(C_E) is a unit in W_k(C_E): its multiplication determinant is a p-adic unit (compute in the generic ghost product), so its inverse multiplication map preserves the actual lattice. At p=ell every ghost of theta reduces to 1 at maximal ideals; [m]_theta is a unit for p not dividing m. At p different from ell all the ghosts of theta are primitive nth roots and [m]_theta is a unit for n not dividing m, by distinctness of the roots of unity modulo p. The condition on t ensures 1-X^(n p^s) is a unit for every s>=1: the ghost values of X^n are t^(p^a), whose residue differs from 1. Thus every approximant below is defined in the actual order.

For L_s=n p^s and any one of the coefficient functions b_m in the displayed sums (zero for excluded indices), use
$$B_s=\frac{\sum_{1\le m<L_s} b_m X^m}{1-X^{L_s}}.$$
The allowed indices are periodic with period L_s, and [m+L_s]_theta-[m]_theta=theta^m p^s[n]_theta. Thus the coefficient functions are periodic modulo p^s in the actual order. Grouping the longer numerator in periods of L_s and clearing the unit denominators proves B_(s+1)-B_s is divisible by p^s. Completeness gives the four integral values, even where individual ghost estimates would not suffice to establish membership in the order. The same approximation proves the finite difference identities by coefficientwise multiplication by theta^m-1. Equivalently one can work with an independent variable on the stated affinoid and then evaluate, clearing 1-X^{L_s}; the identities do not depend on unproved convergence of a unit-boundary power series. Functoriality of the Teichmüller and Frobenius operations gives the stated raised-argument identity.

For the divided correction use the polynomial B_m(Q)=([m]_Q-m)/(Q-1) in Z[Q], including its value at Q=1. Then
$$C-D_2=(\theta-1)\sum_{m\in I_p}\frac{B_m(\theta) X^m}{m[m]_\theta^2}.$$
When p≠ell, theta-1 is a unit so the same periodicity follows immediately. When p=ell (odd), B_(m+L)=B_m+Q^m B_L+L[m]_Q. For L=n p^s, in the ring Q^n=1 one has B_L=p^s B_n+n[n]_Q p^s(p^s-1)/2. Both terms are multiples of p^s, so these divided coefficients are periodic modulo p^s too. The same unit-denominator approximation constructs their integral value R. No division by a zero ghost was made. ∎

### Interpretation in the cyclic-dilogarithm and classical connection frames

At a ghost with theta value xi of order d>1 and argument z, choose the near-zero normalization
$$d_\xi^*(z)=(1-z^d)^{(d-1)/(2d)} D_\xi(z)^{-1/d}.$$
Its formal logarithm is
$$\log d_\xi^*(z)=-\sum_{d\nmid m}\frac{z^m}{m(1-\xi^m)}.$$
This follows from sum_i i xi^(im)=-d/(1-xi^m) for d not dividing m; the multiples of d cancel the first term in the normalization. The mixed coefficient function C at that ghost is exactly
$$-(1-\xi)\left(\log d_\xi^*(z)-\frac1p\log d_{\xi^p}^*(z^p)\right),$$
interpreting the second log as zero when xi^p=1. This identity initially holds for |z|<1. It also gives an actual local analytic realization on |z|<=1, |1-z^d|=1: write log d as minus the centered weighted sum of log(1-xi^i z) divided by d, with weights i-(d-1)/2. The weights group to those for order d/gcd(d,p) after raising xi to p. Thus the displayed difference is (1-xi)/(dp) times the centered weighted sum of the analytic logs of
$$(1-\xi^i z)^p/(1-\xi^{pi}z^p).$$
These ratios differ from 1 by a multiple of p in the bounded affinoid ring, so the logs converge normally there. Although the prefactor may have p-denominators, equality on the connected affinoid follows from the power series on |z|<1, and the periodic construction proves actual integrality. This supplies a precise normalization rather than an arbitrary logarithmic branch at a unit. At a ghost with xi=1, C=D_2 is instead the ordinary p-depleted dilogarithm, and E=D_1 the ordinary depleted logarithm. This is the correct specialization; substituting xi=1 into a divided cyclic logarithm expression would be invalid.

There is an actual evaluated horizontal q-difference comparison in the first chart. Set B(X)=X/(1-X) if p=ell, and B(X)=X/(1-X)-X^n/(1-X^n) otherwise; set b=theta-1 and a=b B(X). Use the free three-term filtered module with
$$A=I+a E_{21}+b E_{32},\quad G=I-D_1 E_{21}-D_2 E_{31},\quad
F=\operatorname{diag}(1,[p]_\theta,[p]_\theta^2)G.$$
The exact coefficient identities give
$$(\sigma-1)D_1=b(B(X)-B(X^p)),\qquad
\sigma(F)A(\theta,X)=A(\theta^p,X^p)F.$$
Here the second equation is the actual un-divided identity, also when [p]_theta is not invertible: substitute the two finite-difference identities in the three lower entries, using theta^p-1=[p]_theta b. Both A and G and their inverses are integral, with operator norm one in the indicated lattice. On the mixed cyclic regulator gauge G_c=I-D_1 E21-C E31, we have G_c=(I-bR E31)G with the bounded integral correction of A56. This is a specified change of normalized gauge (one may transport the target connection with it), NOT a claim that both matrices are horizontal for the unchanged difference systems.

At the wild ghosts theta=1 this is exactly the first-chart AP6 matrix with its graded modification diag(1,p,p²). It also compares at theta≠1 with the first-chart formal q-transport AP10 of the independent C03 branch, now with actual arithmetic evaluations at the auxiliary root arguments. AP10's other chart systems are separate. A55 supplies the underlying finite-field chart transitions but we have not proved that these q-difference systems or their periods glue under those transitions, or that the cyclic evaluation is the arithmetic-fiber syntomic regulator of C. The subsequent [C04](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/644e00d0644c72efe537326ad749c1827b4e562c/checkpoints/F0-5c-C04-multiplicity.md) records important independent mixed elliptic regulator and stable geometric Hodge comparisons; its unresolved bad arithmetic-fiber descent and multiplicity cost are not disposed of here. We have used the branch's stated finite-q transport only in the explicitly verified comparison above.

## A57. From determinant accounting to uniform inverse operator bounds

Use the actual saturated central eigenlattice P_k of A51 in W_k(C_L). All multiplication operators from W_k(C_E) act on it. The matrix equations and estimates of A56 apply to P_k^3 as well. In the following, kernel quotients are taken with their induced Z_p quotient lattices; a zero divisor is never inverted on its kernel. A saturated kernel of a Z_p-linear map is saturated because the target lattice is torsion-free.

**Theorem A57a (central division).** At p=ell the inverse of theta-1 on the quotient by its kernel has operator norm at most n (ordinary p-adic absolute value p^(-v_p)). Indeed let J(Q)=sum_(j=0)^(n-1) j Q^j. The polynomial identity
$$(Q-1)J(Q)=n-\sum_{j=0}^{n-1}Q^j\quad\bmod (Q^n-1)$$
gives (theta-1)J(theta)=n on the surviving quotient, since the last sum is zero on every surviving generic ghost. This holds in the actual quotient lattice, and J(theta) is integral. Thus the normalized commutator division of A51 costs at most r log ell as an operator, uniformly in k and the triple. Outside ell the multiplier is a unit. This is distinct from A51's much smaller average determinant cost.

**Theorem A57b (graded modification).** At p=ell put g(Q)=Phi_p(Q)=[p]_Q, f(Q)=(Q^n-1)/g(Q). There is an integral Bezout identity
$$n=f(Q)\sum_{j=0}^{p-1}jQ^j+g(Q)T(Q),\qquad T\in\mathbb Z[Q].$$
Indeed modulo g, f=(Q-1)p^(r-1), and multiplying by the displayed sum gives p^r; monic division gives the integer polynomial. On the quotient by ker g(theta) the complementary factor f(theta) is zero, so g(theta)^(-1) has norm at most n and its squared inverse at most n². At p different from ell, [p]_theta is a unit on every ghost (p and n are coprime) and therefore on the actual order.

There is also an exact determinant formula. For a single weight-one multiplication by g(theta) on P_k, the kernel fraction K and normalized logarithmic index V log p of the induced injective quotient endomorphism, divided by the ORIGINAL rank of P_k, are
$$
(K,V)=
\begin{cases}
(0,(p+k(p-1))/n),& k<r-1,\\
(p/n,(r-1)(p-1)/n),& k=r-1,\\
((p-1)/n,(1+(r-1)(p-1))/n),&k\ge r.
\end{cases}
$$
In ghost i the order of theta is p^s for s=max(0,r-k+i). If s=0 then g(theta)=p, if s=1 it is zero, and otherwise its normalized valuation is 1/p^(s-1) by the cyclotomic norm formula. Weight the ghosts by phi(p^i)/p^k and sum; this gives exactly the formula. Weight two doubles V and has the same kernel. For the raw three-term diagonal map the kernel fraction relative to its whole rank is 2K/3, and the total index normalized by its whole original rank is V log p. Precomposing by the integral G or G_c does not alter the rank or saturated carrying index. No inverse bound is claimed on the vanished summands.

On the common surviving quotient (kill the saturated kernel of (theta-1)g(theta) in the coefficient module), both bounds apply simultaneously. The normalized commutator and the full weight-two inverse modification thus have combined finite positive log operator budget at most 3 r log ell; this is uniform in the q-Witt depth. Outside ell there is no such division cost. All polynomial arguments are in the actual lattices and need no flatness at the ramified graph overlaps.

For an independent Archimedean benchmark choose t=min(u,v)<=1/2 in the reflection pair and a complex embedding of its nth root x. Then |x|<=2^(-1/n), and for m not divisible by n, |[m]_zeta|>=2/n (the smallest nonzero sine bound and |1-zeta|<=2). Hence |D_1|<=n²/(2 log 2), |D_2|<=n³/(4 log 2), and |C|<=n²/(2 log 2), by the geometric series and 1/m<=1. These estimates apply to the displayed depleted coefficient sums in their ordinary complex analytic regions; their finite exclusion sets need not vary continuously in p. The inverse gauge has the same bounds, and division by a nonzero root difference or by a nonzero [p]_zeta costs at most a polynomial in n (use the same sine bound, with zero factors discarded). Thus the logarithmic Archimedean cost in this chosen frame is O(log n), independently of h. Together with the finite bounds this is an independent sum of **local operator cost estimates** for the specified divided/gauged operations. These are not norms of one already-descended rational map. A55's chart choices and A56's p-depletions are part of the local construction. One must not apply the global line-degree inequality to this local family as if descent were proved.

## A58. Exact remaining task

A55–57 retain the relative boundary, evaluate the cyclic regulators on arithmetic roots in actual q-Witt orders, control the actual divided operators uniformly (not just their determinants), and match the classical depleted log/dilog connection at the trivial-root ghosts. They do not construct a global additive-period category in which these different local chartwise operators give a single rational comparison. Neither central transgression nor the surviving local eigenlattice produces a nonzero map into the degree-r conductor-corrected Hodge/transverse target. In particular TN2 and Bright's lower-bound obstruction remain binding. The known CGZ relative class and our explicit chart calculations also do not identify a syntomic comparison of the nonabelian torsor with C's mixed elliptic regulator.

Next steps:
1. Prove a chart- and tower-compatible relative comparison extending the known CGZ transgression, including the actual finite Fourier transition phases, and compare the q-difference connection (not just its normalized gauges) across the three charts. Treat the kernel ghosts and the inverse graded modifications as genuine derived data. A relative coefficient-ring realization in which these comparisons descend is still missing.
2. Seek a nonzero filtered regulator into the actual logarithmic cotangent/elliptic Hodge object. C03–C04's independent Asakura-based regulator and stable Hodge metric are useful inputs to audit, not a proof of that bridge. An ordinary equivariant pullback of a base elliptic regulator has trivial central action; it cannot detect the new central commutator merely by taking trace. A weight-changing operation must do more than that.
3. Prove an independently controlled signed **global** norm for the resulting nonzero map, with epsilon-dependent height error. The present local bounds are particularly useful as tests of such a descent. Do not equate normalization of the q-Witt operators with a proof of the transverse slope.
4. Keep route C independent. B11 tests a scalar exponential of the mixed cyclic regulator; no capacity gain or GP/abc proof has been obtained.

## Verification and references

Run [check_relative_cyclic.py](../computations/check_relative_cyclic.py). Actual execution in Python 3.13.5, SymPy 1.14.0: 1,668 finite-field reflection/inversion cases for n=5,7,11,25,49 over the specified prime fields; 342 periodic q-integer and divided coefficient cases; 7 integral Bezout identities by exact polynomial division and 70 graded ghost rank/index cases with exact fractions. All passed. SHA256 4c4edf75ed4a0508996ad3a883e8804ba392fc871fd095478f15b37899c9db9d. These checks complement the proofs; they do not prove the relative comparison with the full Habiro/syntomic theory, verify the global norm inequality, or establish literature priority for the explicit Fourier chart formula. No independent review or Lean verification.

Essential known relative class input: F. Calegari, S. Garoufalidis, D. Zagier, [arXiv:1712.04887](https://arxiv.org/pdf/1712.04887), Lemma 2.4, Proposition 2.5 and Theorem 2.11; the transgression diagram and five-term proof were checked directly. The q-Witt input is precisely the already cited Chapter 47 and A10 (Wagner's actual ghost and Teichmüller/Frobenius operations). C's AP6/AP10 comparisons are [C02](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/913aea79be53b53a459a214455b814942051a517/research/additive-period-geometry/03-coupled-frobenius.md) and [C03](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/644e00d0644c72efe537326ad749c1827b4e562c/research/additive-period-geometry/05-global-q-transport.md). The explicit first-chart identities here are proved directly, so no unverified comparison theorem is imported.
