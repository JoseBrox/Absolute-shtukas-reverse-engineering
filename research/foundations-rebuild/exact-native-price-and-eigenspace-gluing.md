# Exact price constants and one raw surcharge on the original coupled window

**AP-007.26m.2a.** This is the finite rare block of the original AP26L two-constraint window. Its three original price variables are unrestricted. The exact support polytope and its six extremal real price constants use the same actual source maps as the raw index \(d\). There is no \(d^5\) kernel-repair surcharge in these constants. See the [companion on genuinely individual repeated original names](exact-index-for-a-two-level-original-price.md) for a separate, exact two-level price obstruction on the growing shared part of this same window. We do not extend the finite three-price theorem to arbitrary prices on that growing list.

## 1. The actual three offers

Use the original signed chart from [Uniform relation loss for many original cuts](uniform-multi-cut-relation-loss.md), §3, and the original opposed score chamber from [Large relation loss on two actual balanced windows](opposed-balanced-window-relation-loss.md), §1. In \(V=C\oplus A\), \(C=\mathbb Z\langle w_2,w_3\rangle\), \(A=\mathbb Z\langle u,x,y\rangle\), the actual three local output lattices are
\[
 U_-=C+\langle u,x\rangle,\quad U_0=C+\langle u,y\rangle,\quad
 U_+=C+\langle u+dy,x+y\rangle.
\]
Use either original \(d=2\) unit map or the documented fixed \(d=14\) variant of this actual configuration.

On the fixed AP26L native chamber, with one site of each weight \((1,0),(0,1),(1,1)\), the two true opposed inequalities at each weight component impose \(a_i+a_k=a_j+a_k=0\). Here \(a=(-1,0,1)\). On one fixed shared-site original \(C\) axis the admitted words are therefore exactly \((-, -, +),(0,0,0),(+,+,-)\). Both original score systems remain in force. At each of their four actual endpoints, the remaining all-high reading is independent of the admitted word, since the total corresponding name shift vanishes. Thus every full-basis label profile below supports the same true levels on this constrained chamber. This is not a claim about unconstrained scalar means or the average outside this chamber.

Fix the held actual shared axis as \(w_2\), and keep its actual source preimage in the third site. Suppress this axis in the target notation \(M=V^{\otimes2}\), but not from the source metric. Identify the three source lattices \(F_i\) with the appropriate tensor products of the actual cut-lattice preimages, including the fixed axis, and write \(D_i:F_i\to M\) for the actual maps, with images \(W_i=U_i^{\otimes2}\). The other strong endpoint high lines are actual common rank-one factors.

Every \(W_i\) is primitive in \(M\), of rank 16. Every pair of local arms has primitive full sum \(V\): in the last two mixed pairs one subtracts \(x\) or \(y\) from \(x+y\). Thus each pair has an actual common integral adapted basis, and tensoring that pair basis gives \(W_i+W_j\) primitive in \(M\), of rank \(16+16-3^2=23\). In the \(A\otimes A\) block the first two diagonal arms already supply seven standard axes. The remaining \(xy,yx\) entries contributed by the third are \((d,0),(0,d),(1,1)\). All other blocks are full. Consequently
\[
 L=\sum_i W_i=\{m\in M:m_{xy}-m_{yx}\in d\mathbb Z\},\qquad
 M/L=\mathbb Z/d.
\]
The exact ordinary capped loss at \(p,h\) is \(\min(h,v_p(d))\). It is independent of any splitting of source relations.

## 2. Arbitrary original prices and exact vertices

Fix any one SPD target metric \(H\) and fixed SPD source metrics \(H_i\) on the three original \(F_i\). Put price \(z_i>0\) on the original word, so the metric on that word's source is \(z_i^{-1}H_i\). Keep the source direct-sum metric, as usual when different offers have separate energies. The real covariance is
\[
 G(z)=\sum_i z_iD_iD_i^*,
\]
where the displayed adjoints use the unpriced \(H_i,H\). Physical target sectors need not be orthogonal.

By Cauchy–Binet the determinant polynomial has nonnegative coefficients. For this positivity calculation one can take real orthonormal source bases; they do not replace the integral original witnesses. Each nonzero monomial counts independent real columns and hence has total degree 25, each single count at most 16 and each pair count at most 23. Conversely all six permutations of \((16,7,2)\) occur: choose independent lists in the successive image quotients for that order. In fact these counts lift to actual integral bases of \(L\). The consecutive prefix lattices in an order \(i,j,k\) are
\[
 0<W_i<W_i+W_j<L,
\]
all primitive inclusions, and the corresponding actual new term \(F_i,F_j,F_k\) surjects onto its successive quotient. Choose integral quotient bases and lift through those terms, not through an independently chosen optimum label. This proves that the Newton polytope is exactly the convex hull of those six vectors and that **no extra integral index** is needed to attain its ordered vertices in the raw image. It does not assert a single fixed lifting works in all six price orders.

Let \(J_{j|i}=\{x\in F_j:D_jx\in W_i\}\), \(J_{k|ij}=\{x\in F_k:D_kx\in W_i+W_j\}\). They are the actual primitive integral kernels of the two indicated quotient maps. Write \(c_{ijk}\) for the coefficient of \(z_i^{16}z_j^7z_k^2\). Then
\[
 \boxed{
 c_{ijk}
   =d^2\operatorname{covol}_H(M)^2
    \frac{\operatorname{covol}_{H_j}(J_{j|i})^2
          \operatorname{covol}_{H_k}(J_{k|ij})^2}
         {\operatorname{covol}_{H_i}(F_i)^2
          \operatorname{covol}_{H_j}(F_j)^2
          \operatorname{covol}_{H_k}(F_k)^2}.}                    \tag{1}
\]
To see this, exponentiate strictly ordered log prices in a ray. Normalize the target by the three corresponding half-price scalings on its orthogonal consecutive quotient blocks. The matrix tends to the block diagonal of the three quotient covariances. Its determinant is the vertex coefficient, alternatively by Cauchy–Binet. In each block, ordinary real coarea gives the Jacobian
\[
\frac{\operatorname{covol}(\text{raw quotient image})\,\operatorname{covol}(\text{primitive source kernel})}{\operatorname{covol}(\text{source})}.
\] The three actual quotient-image covolumes multiply to \(\operatorname{covol}_H(L)=d\operatorname{covol}_H(M)\), using the induced target quotient metrics and the one primitive integral prefix flag. Squaring proves (1).

In particular for \(v\) the corresponding vertex,
\[
 \inf_{z>0}\det G(z)/z^v=c_{ijk}.
\]
The lower bound is the one positive monomial; the same strict ray makes every other monomial vanish after division, proving sharpness. For any supported \(\rho\), a completely uniform all-price lower bound is
\[
 \inf_{\log z}[\log\det G(z)-\rho\cdot\log z]
 \ \ge\ 
 \max_{\sum_\pi t_\pi v_\pi=\rho}
 \left(\sum_\pi t_\pi\log c_\pi-\sum_\pi t_\pi\log t_\pi\right),
\]
where \(t\) ranges over probability vectors on the six orders. This is the log-sum inequality applied to the six actual vertex terms. Outside the polytope the infimum is \(-\infty\) by a separating price ray. The interior lower bound is not asserted to be equality: other genuine monomials can matter.

Formula (1) shows exactly how much the raw surcharge is in the real determinant with this source convention: \(2\log d\); in log covolume it is \(\log d\). All finite caps are measured on the same \(M/L\). The actual literal pair-relation correction \((\mathbb Z/d)^5\) of this block from AP26L compares a different pair of sublattices in the source kernel. If one computes the REAL quotient with the true kernel as above, it must not be added; if one starts with canonical pair kernels, subtract only the difference to the corresponding actual true kernel, once.

## 3. Equivalent dual computation and literal source metric

Let \(n_i\) be the actual primitive local hyperplane forms \(y^*,x^*,y^*-x^*-du^*\) in name order. The quotient \(M/(W_i+W_j)\) has actual dual basis \(n_i\otimes n_j,n_j\otimes n_i\) (use the integral pair chart). Their pulls back to \(F_k\) span an index-\(d\) lattice in the primitive annihilator of \(J_{k|ij}\): the last actual quotient image has index \(d\). Thus for these **raw dual rows** \(\alpha,\beta\),
\[
 \det\operatorname{Gram}_{H_k^{-1}}(\alpha,\beta)
   =d^2\,\operatorname{covol}_{H_k}(J_{k|ij})^2/
              \operatorname{covol}_{H_k}(F_k)^2.
\]
This follows either by dualizing the actual finite-index quotient map or by completing a primitive kernel basis and taking complementary inverse Gram minors. When using the raw dual rows instead of their primitive hull, their Gram determinant already includes \(d^2\). Adding it again would charge the same actual raw index twice.

For the numeric unit chart use the matrices \(B_i=P,Q,P+Q\) of the cited original section in the order \((u,w_2,w_3,x,y)\). On the two moving sites the original source counting metric is \(s_iI_4\), \(s=(1,1,2)\): the marked first-plane vectors are \(e_1,e_2,e_1+e_2\). On the fixed third-site shared axis \(w_2\) the original preimages under \(P,Q,P+Q\) are respectively \((1,1,-1,1),(1,0,0,0),(0,1,0,0)\), with squared lengths \(4,1,2\). The true shared name is the opposite rare name, so \(H_i=\lambda_i s_i^2I_{16}\) with \(\lambda=(2,1,4)\), taking the extra common high lines as unit \(e_1\). This is a fixed single physical counting metric on the original source; it is not an output-coordinate reset. A different fixed common line normalization would enter all original source ratios honestly.

In the table, the normalized coefficient is \(c_{ijk}/\operatorname{covol}_H(M)^2\); the target metric drops out of this ratio. The middle column is the two-moving-site value before including the held shared-line norm. Each row of the literal column is exactly its middle entry divided by \(\prod_i\lambda_i^{v_i}\), because multiplication of a whole word metric by \(\lambda_i\) replaces \(z_i\) by \(z_i/\lambda_i\).
 
| order | moving-site value | literal held-\(w_2\) value |
|---|---:|---:|
| \(-,0,+\) | \(64\) | \(1/16384\) |
| \(0,-,+\) | \(64\) | \(1/32\) |
| \(-,+,0\) | \(1/2\) | \(1/2147483648\) |
| \(0,+,-\) | \(9/16\) | \(9/1048576\) |
| \(+,-,0\) | \(729/524288\) | \(729/288230376151711744\) |
| \(+,0,-\) | \(6561/4194304\) | \(6561/72057594037927936\) |

For a short independent calculation, put \(q_i=s_iI_4\), \(r=n_iB_j\), \(a=n_iB_k,b=n_jB_k\). Before the held-line scaling, the normalized coefficient is
\[
 (\det q_i)^{-8}(\det q_j)^{-2}
 \|r\|_{q_j^{-1}}^{12}
 \left[(\|a\|_{q_k^{-1}}^2\|b\|_{q_k^{-1}}^2)^2
       -\langle a,b\rangle_{q_k^{-1}}^4\right].
\]
Indeed the middle kernel is the squared tensor of the local primitive hyperplane defined by \(r\); the last raw dual rows are \(a\otimes b,b\otimes a\). These identities recover the table directly. The literal constants are all strictly below \(d^2=4\), despite the compulsory dyadic digit. Thus a price inequality using only \(d^2\) and the ambient covolume, without normalized actual source terms, fails even for these same native windows.

## 4. Real swap factors versus actual integral restrictions

In the copied swap-invariant metrics, the two moving sites' swap is an isometry and all three actual diagonal maps intertwine it. Therefore the real covariance really does split into symmetric and alternating blocks at every original price, and its real determinant factors. This statement does not assert orthogonality for a general nonsymmetric choice of metrics.

Write \(M^\pm=M\cap(M_{\mathbb R})^\pm\) and \(L^\pm=L\cap M^\pm\). These are the primitive eigenspace restrictions in their respective lattices, not images of a restricted source unless separately checked. Every off-diagonal standard coordinate pair contributes a factor two to \([M:M^++M^-]=2^{10}\). The primitive symmetric restriction is ambient-full. In the alternating restriction the \(xy-yx\) vector has original \(\ell=m_{xy}-m_{yx}\) equal to 2, so the target-side alternating restriction has index \(d/g\), \(g=\gcd(d,2)\). Hence
\[
 [L:L^++L^-]=2^{10}/g,\qquad
 d=(d/g)\,[M:M^++M^-]/[L:L^++L^-].
\]
At \(d=2\), BOTH target-side restricted images are ambient primitive while the actual original raw loss is one digit at every dyadic depth. At \(d=14\) the alternating restriction sees 7 but not 2. The real factorization has not licensed throwing away the integral gluing.

In contrast, restricting the **original source first** gives \(L^\pm_{\mathrm{src}}=\sum_iD_i(F_i^\pm)\) before any saturation. Here \(L^+_{\mathrm{src}}=M^+\) (the actual \((x+y)^{\otimes2}\) supplies the sole missing symmetric cross-coordinate after the first two arms). The alternating image has index \(d\): in the \(A\) block \((u+dy)\otimes(x+y)-(x+y)\otimes(u+dy)\) contributes precisely \(-d\) in the \(xy-yx\) coordinate, and the first two arms and the \(C\)-containing slots supply the remaining alternating axes integrally. Thus \([L^-:L^-_{\mathrm{src}}]=g\). This is the exact discrepancy between the two legitimate operations. It explains where the same dyadic digit sits without counting both descriptions. There is no fresh modular kernel in this calculation.

## 5. Reproducible exact determinant check

The short calculation in §3 supplies an analytic verification. The following independent integer replay forms the literal three term covariances, recovers every coefficient by positional interpolation, and tests all 165 admissible monomials and all six vertex values. The \(5\times4\) matrices are the cited original ones, \(16\) clears the literal source weights, and \(B=2^{240}\) is more than the sum of coefficients: by Hadamard this sum is bounded by the \(25\)-th power of the trace at all prices 1, itself at most \(25\cdot(8+16+1)\cdot 16\) here; the sharper bound \((\operatorname{tr}/25)^{25}\le 400^{25}<2^{240}\) suffices. Exponent packing \(26a+b\) is injective for the admissible counts.
 
The exact executable coefficient check is in `computations/original-charge-polygon-and-prices`.

Positive price determinants and integer indices are separate measurements throughout. The finite theorem controls the full original chamber block; no average over the other chambers, arbitrary repeated-name transfer, universal spectral diagonalization, or sharp interior optimum is inferred.

