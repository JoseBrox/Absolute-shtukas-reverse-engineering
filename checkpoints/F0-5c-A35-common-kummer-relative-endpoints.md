# A207. A genuine common-bottom local coefficient for the nonmatching relative Frobenius endpoints

F0.5c-A / A-022. This is a local construction over the actual coefficient field \(\mathbf Q_p\), using the two FL4 Tate fibers at a selected small cusp; it does not assert an arithmetic specialization of the full Tate series ring, an absolute supported counit, or a global finite-real target. See [CP-065/FL3–6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8e22d607f60d6191ca8baee9c9725e9c9425dec7/research/grh-comparison/69-relative-elliptic-and-entropy-tests.md). In particular FL4's no-map obstruction for ordinary equal-weight generic coefficients is retained, not contradicted.

## Actual local Kummer module and its two channels

Write \(q_i=t_i^2\) for the actual half-nomes of FL4's two lifted Legendre fibers. Work with even \(k>0\), so any quadratic splitting twist disappears on the symmetric coefficient. Write \(H(q)\) for the usual integral Tate Kummer extension of \(\mathbf Z_p\) by \(\mathbf Z_p(1)\). Let \(g_p=1+p\) at odd \(p\) and \(g_2=5\). Set
\[
 d_i=v_p(t_i),\qquad \ell_i=\log_p(t_i)/\log_p(g_p),\qquad
 v_i=(2d_i,2\ell_i)\in\mathbf Z_p^2 .
\]
At odd \(p\) discard the Teichmuller root of order prime to \(p\), which is uniquely divisible at all these coefficient precisions. At two the sign of \(t_i\) disappears from \(q_i\). Thus the actual integral \(p\)-adic Kummer class of \(q_i\) is \(2d_i\kappa(p)+2\ell_i\kappa(g_p)\), including the dyadic factor two. Compatible roots realize these identities as cocycles after choices of lifts; equivalently use the actual pushout of the two Kummer extensions. This is not a split representation assertion.

Form the rank-three integral local module \(H_*\) with shared bottom \(b\in\mathbf Z_p(1)\) and two top lifts \(e,f\), acted on by
\[
 g b=\chi(g)b,\qquad
 g e=e+\kappa(p)(g)b,\qquad
 g f=f+\kappa(g_p)(g)b .
\]
This is the actual Kummer realization of the two-generator local toric 1-motive with marks \(p,g_p\). Its quotient by the bottom has trivial action. Let \(u_i=2d_i e+2\ell_i f\). The maps \(H(q_i)\to H_*\) given by top \(\mapsto u_i\), bottom \(\mapsto b\) are genuine integral equivariant injections. The independence of the two Kummer classes is exactly \(\det(v_0,v_1)\ne0\); it retains the pair of translations on the cyclotomic kernel (rational independence follows from the same Sah argument as FL4). Over a common splitting extension, or directly for the untwisted Kummer representations, the maps preserve the actual rational semistable realizations by exactness and functoriality of \(D_{\rm st}\) on semistable representations. Indeed \(H_*\) is the pushout of the direct sum of the two usual semistable Kummer extensions identifying their bottoms. This preserves the connection/monodromy, linearized Frobenius and Hodge filtration as a diagram of realizations; there is no assertion of an integral semistable comparison on the original log model here. The divided scalar defect \(C_p\) is not substituted for either Kummer class.

For \(T_i=\operatorname{Sym}^k H(q_i)(1)\), let \(B_k=\mathbf Z_p(k+1)\) be the actual common bottom. Define
\[
 U_k=T_0\amalg_{B_k} T_1
     =(T_0\oplus T_1)/\{(b,-b):b\in B_k\}.
\]
It is a free integral module of rank \(2k+1\), and the two maps from the channels are primitive inclusions as modules. It embeds equivariantly into \(\operatorname{Sym}^kH_*(1)\): over \(\mathbf Q_p\), use \(u_0,u_1,b\) as independent coordinates, so the two pure monomial families intersect precisely in \(b^k\). The integral map is injective with image the stated actual common-bottom sum. In particular it keeps the bottom with its original scale, not a rescaled common scalar. There is no equivariant retraction of \(U_k[1/p]\) onto either original channel preserving the bottom. Such a retraction restricted to the other channel would give a nonzero equal-weight equivariant map, contrary to FL4. Thus the enlarged target is genuinely necessary within this local linear construction. It has not been made into a single global arithmetic coefficient.

## Exact integral saturation, including the dyadic factors

Put \(a_i=\min(v_p(v_{i,0}),v_p(v_{i,1}))\), \(e_*=v_p(\det(v_0,v_1))\), and \(\delta=e_*-a_0-a_1\ge0\). The index of the actual image in its saturation in the ambient ordinary symmetric power is
\[
 \boxed{
 \operatorname{length}_{\mathbf Z_p}(U_k^{\rm sat}/U_k)
 = (a_0+a_1)\frac{k(k+1)}2
   +\begin{cases}
     0,&\delta=0,\\
     k\delta+v_p(k!),&\delta>0 .
    \end{cases}}
 \tag{207.1}
\]
This is an exact ordinary symmetric-lattice formula, valid at every prime and for arbitrary \(k\ge1\) at the abstract Kummer pair (even \(k\) is needed when passing from the possibly twisted elliptic fibers). The factor \(v_p(k!)\) is not suppressed.

**Proof.** Grade the underlying ambient free module by the number \(j\) of top variables (not a Galois splitting). In grade zero the common bottom is primitive. In grade \(j>0\), the two columns are \(v_0^j,v_1^j\) in the ordinary monomial basis of \(\operatorname{Sym}^j\mathbf Z_p^2\). Their two-fold exterior order is exactly the index in their saturation. Remove the powers \(p^{j a_i}\). If \(\delta=0\) the resulting primitive vectors are an integral basis, so their two powers are primitive independent columns. Otherwise an integral basis change makes the first vector \(e\) and the second \(u e+p^\delta v f\) with both \(u,v\) units. The two-fold exterior order of these powers is
\[
 \min_{1\le i\le j}\big(v_p{\textstyle\binom ji}+i\delta\big)
           = v_p(j)+\delta .
\]
Indeed \(i\binom ji=j\binom{j-1}{i-1}\), giving the lower bound \(v_p(j)-v_p(i)+i\delta\ge v_p(j)+\delta\) since \(v_p(i)\le i-1\le(i-1)\delta\). Equality holds at \(i=1\). Add the factored contents and sum over all grades. This proves (207.1) even if some binomial coefficients are highly divisible, or the primitive lines are congruent to very high order. Galois invariance of the resulting saturation follows since both the image and the ambient lattice are invariant; the grading used to compute the index need not itself be invariant.

For comparison, taking the full symmetric power of the rank-three map from the pushout of the two *degree-one* Tate extensions to \(H_*\) has determinant cost \(e_*\binom{k+2}3\), by the standard monomial determinant formula. Restricting to the two actual pure channels as above avoids charging all the cross monomials, but it does not identify this rank-\((2k+1)\) object with a rank-\((k+1)\) one.

**Actual FL4 fiber.** For the six active primes of \(E_{96/215}\) the two lifted half-nomes have the following certified quantities (for the selected small-coordinate lifts of FL4):
\[
\begin{array}{c|c|c|c|c}
 p &(d_0,d_1)&(a_0,a_1)&e_*& \operatorname{length}(U_4^{\rm sat}/U_4)\\
 2&(6,2)&(2,1)&3&30\\
 3,5,7,17,43&(p,2)&(0,0)&0&0 .
\end{array}
\]
At the odd primes this also follows from FL4's \(v_p(D_{\rm Kum})=1\), since \(e_*=v_p(D_{\rm Kum})-1\). At two use \(v_2(D_{\rm Kum})=3\) and \(v_2(\log5)=2\), giving \(e_*=3\) after accounting for the two factors 2 in the actual \(q\) coordinates. The actual logarithm coordinates of the half-nomes have \((\ell_0,\ell_1)\equiv(2,1)\bmod8\) at two, so the two contents are \(2,1\), and \(\delta=0\). At the other primes the half-nome normalized logarithm coordinates modulo \(p\), in the order \(3,5,7,17,43\), are \((1,2),(2,2),(1,6),(1,7),(14,24)\). These are independently checked by fixed-point inversion of the theta product in the actual small cusp, at precision \(p^{p+4}\) for odd \(p\) and \(2^{14}\) for the dyadic nome (after dividing by 16). Thus the common local pure coefficient has no added saturation on these odd-prime anchors, but its dyadic cost is \(3k(k+1)/2\) for every \(k\), not zero.

## Both marked rows and the exact bottom correction

Take the actual local mixed extensions over the two lifted fibers (the two AP70 connecting classes \(\eta_i,H_i\) in \(H^1(T_i)\), with any original normalization), and their classes \(Z_i\). Push out by \(T_i\to U_k\), and combine the two extensions by the direct sum of their marked top spaces and the shared \(U_k\). This is an actual extension of four trivial tops by \(U_k\), with the original four connecting classes, not four artificially chosen primitive lifts. The two maps from the mixed vertex extensions are induced by this universal pushout. Both \(Z_i\) are retained as classes in \(H^1(U_k)\). No comparison of these two classes, moving relation, or real metric is being assumed.

There is an exact cohomological description of the possible additional relation. Since all the rational graded Tate weights in \(T_i,B_k\) are positive, \(H^0(T_i/B_k)=0\), and the individual maps \(H^1(T_i)\to H^1(U_k)\) are injective, integrally (use the opposite channel quotient). From the shared-bottom exact sequence,
\[
 0\longrightarrow
 \operatorname{coker}\big(H^1(B_k)\to H^1(T_0)\oplus H^1(T_1)\big)
 \longrightarrow H^1(U_k)\longrightarrow
 \ker\big(H^2(B_k)\to H^2(T_0)\oplus H^2(T_1)\big)
 \longrightarrow0 .
 \tag{207.2}
\]
The two bottom maps use opposite signs, and the \(H^1(B_k)\) map is injective by the same \(H^0(T_i/B_k)=0\). This is an exact integral statement for the raw sum \(U_k\). The final group is finite and killed by the actual order of \(H^2(B_k)\), since \(k>0\). Local Tate duality identifies \(H^2(B_k)\) with the dual of the invariants of \(\mathbf Q_p/\mathbf Z_p(-k)\). For odd \(p\) its order is one if \(p-1\nmid k\), otherwise \(p^{1+v_p(k)}\). At two with even \(k\) the order is \(2^{2+v_2(k)}\); the \(-1\) torsion in the cyclotomic character is killed by even \(k\) and \(5\) gives the displayed valuation by LTE. In particular at the usual good-normalization odd primes \(p>k+2\), (207.2) is an exact cokernel identification, not merely a rational one.

Dually \(U_k^D\) is the fiber product of the two integral dual coefficients over \(B_k^D\). The restriction from \(H^1(U_k^D)\) identifies it with
\[
 \ker\big[H^1(T_0^D)\oplus H^1(T_1^D)
                    \xrightarrow{\mathrm{res}_0-\mathrm{res}_1}
                     H^1(B_k^D)\big].
 \tag{207.3}
\]
Indeed \(H^0(B_k^D)=0\) for \(k>0\), and this is the long exact sequence of the actual dual fiber product, which is short exact on coefficient modules. Integral local Tate pairings with the two sets of original rows are exactly the pairings with these two restrictions. Thus the **full bottom restriction**, including any integral torsion condition, is the precise matching condition for the two duals in this common local object. Retain the two cup defects; do not identify their values by setting an independent bottom arbitrarily. If one passes from \(U_k\) to \(U_k^{\rm sat}\), the finite quotient of exact length (207.1) has its own cohomological long exact sequence; (207.2–3) are not asserted unchanged for that saturated object.

At the good odd primes and weights where the actual AP65 nonbottom two-row determinant for \(H_i,Z_i\) is nonzero, the two triples of marked rows together have rational rank six in \(H^1(U_k)\). To check this, valuation separates \(\eta_i\) from \(H_i,Z_i\), and the two nonbottom rows separate \(H_i,Z_i\) modulo the pure bottom. Hence the span in each channel intersects the bottom image trivially. By (207.2) the only rational cross-channel identification is the shared bottom; therefore the two spans remain independent. This uses the named actual period comparisons, and not a universal assertion for the exceptional primes. It gives the local mixed common object retaining both marked planes and bottom on the two FL4 lifted fibers. The obstruction to collapsing it and the exact added saturation are meaningful tests for the higher relative construction. Absolute filtered pushforward, theta-moment norm, supported source ideal and both integral Frobenius endpoints still require the genuine relative/base-linear comparison. The determinant metric and global marked degree remain separate.

## A many-channel extension at good primes

There is a useful exact generalization. Let \(v_i=p^{a_i}\tilde v_i\) be any finite list of local Kummer top vectors in the same \(\mathbf Z_p^2\), with primitive, pairwise rationally distinct lines. Suppose \(p>k\) and the primitive lines admit a common affine unit chart: after an integral basis change their first coordinates are all units. (For example this is automatic for at most \(p\) distinct residual lines in \(\mathbf P^1(\mathbf F_p)\), by choosing a missing residual line as the denominator-zero line.) For grade \(j\le k\) and \(r\le j+1\) channels the \(r\)-fold exterior order of their powers is exactly
\[
 j\sum_{i=1}^{r}a_i+
 \sum_{i<i'} v_p\!\det(\tilde v_i,\tilde v_{i'}).
 \tag{207.4}
\]
Divide each column by its first-coordinate unit and by \(p^{j a_i}\), and each row by the unit \(\binom ji\). The columns become \((1,x_i,\ldots,x_i^j)\) with integral slopes \(x_i\). The first \(r\) rows give the Vandermonde determinant; every other \(r\)-row determinant is alternating as a polynomial with integral coefficients, hence divisible over \(\mathbf Z[x_1,\ldots,x_r]\) by the full Vandermonde product (successive monic divisibility by each distinct irreducible difference). This proves exactness. With more than \(j+1\) channels the saturation of the image in grade \(j\) has order equal to the minimum of (207.4) over the subsets of size \(j+1\), by the maximal-minor criterion. These grades add. In particular a multi-lift comparison need not introduce a new full independent top plane for every lift, but all determinants of its moving marked Kummer slopes must be paid. This result is local and does not overcome the arithmetic specialization obstruction.

**Verification.** Run `node computations/A35/check_common_kummer.js`. Executed 18,432 normalized two-column checks over five primes, 1,200 further general-frame checks using actual minors, and the six theta-nome anchors at the stated precision in the exact BigInt ECMAScript isolate. The many-channel formula is the algebraic proof above. The computation does not certify a whole log-prismatic coefficient or construct a global target.
