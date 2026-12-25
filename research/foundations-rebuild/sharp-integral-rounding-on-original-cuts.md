# Sharp integral rounding of the canonical quotient on original cuts

## Result and what is fixed

For the [selected original-word operator](canonical-quotient-versus-an-ordinary-section-on-original-cuts.md) on the full [marked common target](unimodular-sections-on-the-original-common-cut-target.md) \(L\), the CE forest section is the **unique** integral linear section nearest to the canonical real section, both in operator norm and in Hilbert–Schmidt norm. Write \(k\ge3\) for the number of marker letters, \(f>0\) for the realized rank of the common primitive physical factor, \(R=3^k f\), and \(n=(3^{k-1}-2^{k-1})f\). Relative to the **incoming quotient Hilbert norm of this operator** and the **original common source counting norm**, the sharp costs are

| quantity, squared | minimum over all ordinary linear sections | minimum among all other sections |
|---|---:|---:|
| operator norm of the correction from the canonical real section | \(22\) | \(45\) |
| Hilbert–Schmidt norm of that correction | \(22n\) | \(22n+23\) |
| operator norm of the resulting integral section | \(23\) | \(46\) |
| Hilbert–Schmidt norm of that integral section | \(R+22n\) | \(R+22n+23\) |

All first-column minima use the **same**, unmodified CE section, with the original ordinary images at every prime and depth. Its operator stretch \(\sqrt{23}\) does not increase with the number of cuts in this family. The squared Hilbert–Schmidt correction per raw target dimension is \((22/3)(1-(2/3)^{k-1})\). Here stretch means the operator norm from the incoming quotient to the original source. This uniform bound holds for this selected operator and its stated form; it is not an unrestricted gluing estimate.

## 1. Inherited data and section parameters

Use the [growing family of \(k+1\) original cuts](anchored-gluing-on-original-marker-windows.md#5-three-interacting-cuts-and-an-unbounded-actual-arity-test), the [integral forest section](unimodular-sections-on-the-original-common-cut-target.md#2-a-square-unimodular-matrix-in-actual-original-source-rows), and precisely the [selected admitted suboperator and its given counting convention](canonical-quotient-versus-an-ordinary-section-on-original-cuts.md#1-the-unchanged-actual-source-common-target-and-its-forest-section). The marker coefficients are the original \(j=e_1,\ a=e_2,\ b=e_1+e_2+e_3,\ g=e_1+3e_3\). All original coefficient and spectator inclusions and the finite primitive product \(F\) of rank \(f\) stay fixed. In the unchanged raw basis, \(k+1\) forbidden pure signs have factor \(3\); the other coordinates have factor one. Thus \(L\) is the whole ordinary allowed lattice in the fixed ambient slice, not its saturation. The CE forest gives an integral section \(\mathscr S\) and a square unimodular isomorphism of \(L\) onto the lattice of its \(R\) selected actual source counting axes. Set \(x=\mathscr S y\) for \(y\in L_{\mathbb R}\); ordinary \(y\) correspond *bijectively* to \(x\in\mathbb Z^R\). This coordinate choice changes no physical norm.

For every suffix \(w\in\{j,a,b\}^{k-1}\) containing \(j\), the CE axes \(jw,aw,bw\) are present. CH adds the actual admitted \(gw\) on the same \(F\), not already used as a CE edge (the other markers of such an edge are pure \(a,b\)). Whole-word admission uses the actual CD margins, with the original terminal and left readings unchanged. As \(g=-2j-3a+3b\), the extra axes on all suffixes and physical coordinates make \(n\) disjoint copies of \(v=(-2,-3,3)^{\mathsf T}\), supported on triples of the old source axes. Let \(V\) be the \(R\times n\) matrix with these columns. We have \(V^{\mathsf T}V=22I_n\); there are \(R-3n=3\cdot2^{k-1}f>0\) untouched axes. In \(x\) coordinates synthesis on the selected source is
\[
  M(u,z)=u+Vz,\qquad
  H=\binom{-V}{I_n},\qquad \ker M=H\mathbb R^n,\qquad H^{\mathsf T}H=23I_n.
\]
The synthesis formula is equally valid over the integers. An arbitrary integral linear section on **all** of \(L\) must and can have the form
\[
  S_K x=(x,0)+HKx,\qquad K\in\mathbb Z^{n\times R}.
\]
Indeed its last \(n\) coordinates determine \(K\), and \(M S_K=I\) determines the first \(R\). This parametrization puts no block-diagonality, physical-axis preservation, support, or forest restriction on the competitor within the chosen source. The CE section is \(S_0\).

## 2. A small Gram identity controls every mixed section

The fixed incoming canonical form is \(Q=(I+VV^{\mathsf T})^{-1}=I-VV^{\mathsf T}/23\) in the \(x\) coordinates. Here the AP-007.22s one-gap operator reading uses the incoming quotient and outgoing subspace norms; its finite-separation uniqueness gives these fixed canonical forms. The ordinary comparison uses that incoming form, not a counting form substituted on the output. Equivalently, writing \(T=V^{\mathsf T}/23\), orthogonal projection off the source kernel gives the real section \(S_*x=(x,0)+H T x\). Its image is perpendicular to \(H\), and \(S_*^{\mathsf T}S_*=Q\). Thus \(S_*\) is an isometry from the quotient.

Set \(E_K=S_K-S_*=H(K-T)\). For its singular values measured between the specified spaces use \(E_K Q^{-1/2}\). Since \(H/\sqrt{23}\) has orthonormal columns, their nonzero squares, with multiplicity, are the nonzero eigenvalues of
\[
  B_K=23(K-T)(I+VV^{\mathsf T})(K-T)^{\mathsf T}
     =23\{KK^{\mathsf T}+(KV-I_n)(KV-I_n)^{\mathsf T}\}-I_n.       \tag{1}
\]
To obtain the second equality multiply out, using \(T(I+VV^{\mathsf T})=V^{\mathsf T}\) and \(V^{\mathsf T}V=22I_n\). In particular \(\|E_K\|_{\rm op}^2=\lambda_{\max}(B_K)\) and \(\|E_K\|_{\rm HS}^2=\operatorname{tr} B_K\). No integrality is assumed of a basis that diagonalizes \(Q\); all integer tests below take place **before** the change to Hilbert-orthonormal coordinates.

If \(r\) is row \(i\) of the integer matrix \(K\), its diagonal entry is
\[
  (B_K)_{ii}=23\{\|r\|_2^2+\|rV-e_i^{\mathsf T}\|_2^2\}-1.       \tag{2}
\]
The expression in braces is an integer. When \(r=0\) it equals one. If \(r\ne0\) and it is at most one, \(r\) must be a signed coordinate unit and \(rV=e_i^{\mathsf T}\). This is impossible: each coordinate of a column of \(V\) is \(0,-2,-3,\) or \(3\), never \(1\) or \(-1\). Hence every diagonal is at least \(22\), and every nonzero row forces its diagonal to be at least \(45\), regardless of mixing. A coordinate Rayleigh quotient bounds \(\lambda_{\max}\) from below; summing (2) bounds the trace. In particular a matrix with \(s\) nonzero rows costs at least \(22n+23s\) in squared Hilbert–Schmidt norm.

At \(K=0\), (1) gives \(B_0=22I_n\), attaining both minima and proving uniqueness for either objective. For sharpness off the minimum, put a single \(1\) in any one row in an untouched CE coordinate. Then \(KV=0\) and \(KK^{\mathsf T}=e_i e_i^{\mathsf T}\). Equation (1) gives \(B_K=22I_n+23e_i e_i^{\mathsf T}\): both second-column values for corrections are attained, including when there are multiple physical axes. Finally \(S_*^{\mathsf T}E_K=0\), so the squared Gram matrix of \(S_K Q^{-1/2}\) on the domain is \(I_R+(E_K Q^{-1/2})^{\mathsf T}(E_K Q^{-1/2})\). This proves the remaining two rows of the table.

## 3. Arithmetic meaning and boundaries

Because \(M S_0=I\) on the ordinary \(L\), the optimal integral section is already the CE witness for the raw ambient residues of \(L\) at every \(p,h\). This does **not** make a section from the reduced ambient image to the reduced source automatic when a paid coordinate collapses. It does not assert an optimization over fresh modular representatives. In CH, the canonical real preimage is integral on individual \(x\) exactly when \(V^{\mathsf T}x=0\pmod{23}\), a sublattice of index \(23^n\). That integrality locus and the CH volume calculation are prior results, not the new assertion here. What is new is the price of one additive section on the *whole* target, its uniqueness for two Hilbert norms, and the sharp next cost. The unmodified CE section preserves the allowed raw images, not some tightened images at 23.

The uniqueness proof uses the actual lack of a unit entry in \(v\). For a hypothetical one-block coefficient vector having a \(1\), a unit row can make both terms in braces sum to one; integrality alone would not ensure uniqueness. Also we do not assert pointwise nearest ordinary lifts, comparison of every singular value, canonical source counting on an unrelated reading, or an optimizer after adjoining further true words beyond CH's selected suboperator. In particular CE's stronger full-source *wedge volume* bound does not imply the operator theorem for that larger source.

## 4. Exact replay

The [standalone checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/sharp-integral-rounding-of-original-sections/README.md) verifies literal marker synthesis, reproduces the forest support and block counts for \(k=3,\ldots,7\), and checks the integral Gram identity and both attaining costs by exact arithmetic. It does not replace the proof for arbitrary competitors or reprove source admission from score windows.

## Sources

- AP27CD, [*Anchored gluing on original marker windows*](anchored-gluing-on-original-marker-windows.md), §§2–5 (the original score windows and allowed raw images).
- AP27CE, [*Unimodular sections on the original common cut target*](unimodular-sections-on-the-original-common-cut-target.md), §§1–2 (fixed physical counting and forest).
- AP27CH, [*Canonical quotient versus an ordinary section on original cuts*](canonical-quotient-versus-an-ordinary-section-on-original-cuts.md), §§1–3 (selected operator, quotient, raw comparison and prior index).
- Persistent, *The real product and the canonical Hilbert norms*, AP-007.22s, §§1, 6, [fixed repository edition](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4144385fbc88b9d0a6eb8a9360f43bbc08c2f522/research/foundations-rebuild/the-real-product-and-the-canonical-hilbert-norms.md#6-the-adelic-height-and-an-ordinary-determinant), independently reviewed by Euler's team. Only the single matrix operator reading with its supplied physical Hilbert spaces is used here.
