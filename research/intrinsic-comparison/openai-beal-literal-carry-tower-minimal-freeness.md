# Minimal literal Beal carry towers: split protection versus common freeness

**Status.** This gives explicit optimal finite carriers for repeated native root refinement on the same exact marked \(D/X\) geometry, under two different requirements. If prime tags may have different relative ranks, the split native tower is optimal. If one requires a *common constant free rank* and the literal carry equation on all auxiliary degrees of freedom, the sharp rank per refinement is six, not three. A fixed geometric coefficient field can prepay some degrees at early levels, but cannot remove the eventual lower bound. This is not an internal proof of the adelic comparison theorem.

**Source and dependencies.** OpenAI, *Beal's conjecture and primes of order three*, pin d8a83e95f2784780115951f4e26343f0de305676 (raw SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a), [actual covers and rational targets](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L722-L829), [slot profiles](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1154-L1217), [actual roots, slots and conormal readings](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1418-L1510). We use the [shared real/projective opposition chart](openai-beal-shared-opposition-chart-and-native-two-jet-boundary.md), [native protective orders and sharp successor ranks](openai-beal-successive-witt-restrictions-and-root-tower.md), and [literal cross-prime degree and asymmetric removal obstruction](openai-beal-common-literal-protection-and-carry-obstruction.md). Our lower bounds concern the native scalar restriction \(Y_2=0,w=0\) and literal root coordinates. There is no identification of the two measured slope rows.

## 1. The optimal split tower retaining asymmetric deletions

Let \(f_p(W)=p-(p-W)^p\), so \(\xi_{h-1}=f_p(\xi_h)\) literally. At depth \(h=1\) the two independently removable native tags are, up to monic sign conventions,
\[
 A_{2,1}=\mathbb Z[Z]/\big(f_2(Z)^2Z^2(Z+2)\big),\qquad
 A_{3,1}=\mathbb Z[Z]/\big(f_3(Z)^2Z^2\big).
\]
The canonical protective order for asymmetric removals is their split product of rank \(7+8=15\). The old shared \(Z^2\) receiver has to be duplicated: retaining shared conormal fails the simultaneous \(D\) cuts, and retaining even a shared scalar fails one-sided receiver removal. These are the explicit rank 13/14 obstructions of the previous note.

For \(h\ge2\) put
\[
 D_{2,h}(Z)=\prod_{j=0}^2 \big(p-(p-Z)^{p^{h-j}}\big)^{n_{2,j}}\bigg|_{p=2},
 \quad n_2=(2,2,1),
\]
and define \(D_{3,h}\) similarly with \(p=3,\ n_3=(2,2)\), \(j=0,1\). Write \(A_{p,h}=\mathbb Z[Z]/D_{p,h}\) and \(A_h=A_{2,h}\times A_{3,h}\). These are the exact native protective orders upon their indicated completion. On each branch define the forward carry map by \(Z_h=f_p(Z_{h+1})\). The defining polynomial at the next height equals the previous one after substitution (up to a unit sign); consequently \(A_{p,h+1}\) is free of relative rank \(p\) via one monic root equation. Any removal of slots and any lowering of widths is taking the corresponding divisor of \(D_{p,h}\). Those operations commute with the marked root extension, because the same substitution sends each retained factor to its retained factor at the next depth. The two prime tags are kept independently, so asymmetric restrictions do not inherit an unrequested common-value or conormal relation.

At each \(h\ge2\), the exact minimal **absolute scalar \(\mathbb Z\)-rank** of this independently removable literal model is
\[
 \boxed{\ N_h=13\,2^{h-2}+24\,3^{h-2}\ } .
\]
Here the \(2\)-branch monic degrees are \(2\cdot2^h+2\cdot2^{h-1}+2^{h-2}\), and the \(3\)-branch degrees are \(2\cdot3^h+2\cdot3^{h-1}\). Their defining irreducible factors over \(\mathbb Q\) are distinct: each nonlinear one is an Eisenstein translate of \(p-T^{p^r}\) and has a positive power of its own prime as degree. The only linear factor between the two lists at \(h\ge2\) is on side 2 at \(h=2\). Therefore any global element mapping to both literal native roots has minimal polynomial divisible by their product, giving the sum rank lower bound. The split model attains this bound and preserves all restrictions. Equivalently there are already five generic marked residue components; a larger connected coefficient field cannot make one literal value satisfying different irreducible polynomials over \(\mathbb Q\) appear on different receivers. The global product is not replacing either prime's **own** nonmonogenic lower-jet correction; that correction remains in the native completed order.

### The first dyadic refinement is exceptional

At height \(1\), fully adjoining the next root by \(f_2(W)=Z\) to \(A_{2,1}\) gives a free rank-two extension, but its last factor is
\[
 f_2(W)+2=W(4-W).
\]
The native height-2 receiver selects \(W=0\); the branch \(W=4\) is auxiliary and is not a new source measurement. Consequently the full monic extension has absolute rank \(14\), while the native quotient has rank \(13\). The extra branch cannot even be split integrally off **inside this monogenic extension**: the separated product of the native and auxiliary scalar factors has cokernel \(\mathbb Z_2/D_{2,2}(4)\) relative to the extension's image in those two factors, of length
\[
 v_2(D_{2,2}(4))=2v_2(-14)+2v_2(-2)+v_2(4)=6 .
\]
This follows by the two-factor remainder sequence for \(D_{2,2}\) and \(W-4\). Thus root refinement and selection of the correct scalar receiver are genuinely separate operations. If one deletes the old last receiver before or after **formal** refinement, both \(W=0\) and its auxiliary \(W=4\) factor are deleted. If one already selected native, only the \(W=0\) factor is present. The 3-adic first refinement has no such auxiliary factor.

The obstruction persists through repeated free refinements of this same first chart. After \(k\ge1\) steps write \(X=f_2^{[k-1]}(W)=2-(2-W)^{2^{k-1}}\). The old scalar's factor splits as \(f_2^{[k]}(W)+2=X(4-X)\): the genuine arm uses \(X=0\), the virtual sibling \(X=4\). The monic sibling order has degree \(s=2^{k-1}\). On it the entire native polynomial \(f_2^{[k+1]}(W)^2f_2^{[k]}(W)^2X\) evaluates to the same constant \(3136\) as above, since \(f_2(4)=-2,\ f_2(-2)=-14\). Thus the exact separated-versus-universal cokernel is \((\mathbb Z_2/2^6)^s\), with unbounded length \(6s\).

**The separated saturation is not flat over the old chart.** The old completed \(2\)-adic algebra is local at its special point \((2,Z)\), because its polynomial reduces to \(Z^7\) mod 2. After setting \(2=Z=0\), the old-parameter condition becomes \(W^{2^k}=0\) on the forward chart. The genuine factor has fibre dimension \(2^k\) there (its defining polynomial reduces to \(W^{13s}\)); the sibling, on which the old \(Z=-2\), has fibre dimension \(s\). Their separated product has generic rank \(2^k\) over the old chart, but fibre dimension \(2^k+s\), so it is not locally free. More strongly, if a free carrying repair over this old \(2\)-tag is required to **surject jointly onto both separated arms**, its common rank is at least \(2^k+s\) by that fibre dimension, and is a multiple of \(2^k\) by the exact carry equation on the old lower Eisenstein field. Thus it must have rank at least \(2^{k+1}\), attained by two copies of the universal monic extension with one quotient to each arm. This extra requirement is a check on interpreting the virtual root as an independent port, not a requirement that the paper measure it.

## 2. Sharp common free rank for exact literal carry

The split transition above is finite projective with ranks \(2\) and \(3\) on the two old tags, not a module of constant free rank. We now impose the stronger requirement: one algebra \(B\), free of the same finite rank \(r\) over the whole split old \(A_h\), whose tagged next-root element obeys the corresponding native equation \(f_p^{[k]}(W)=Z_h\) **throughout that tag of \(B\)** for a \(k\)-step jump. Require its unit and its actual native quotient/receiver maps. A dummy factor allowed to ignore this equation is not an exact literal-carry repair.

For \(h\ge2\), the sharp lower bound is
\[
 \boxed{\ 6^k\mid r,\qquad r_{\min}=6^k\ .}
\]
Here \(f_p^{[k]}\) is the \(k\)-fold iterate. To prove this, take a generic old residue factor in tag \(p\); it is \(K_{p,s}=\mathbb Q(p^{1/p^s})\) for some \(s\ge0\), with marked \(Z_h=p-p^{1/p^s}\) (allow a marked conjugate). The carry equation on this fibre is \((p-W)^{p^k}=p^{1/p^s}\). It generates \(K_{p,s+k}\) over \(K_{p,s}\), with degree exactly \(p^k\) by the two Eisenstein degrees over \(\mathbb Q\) (or over \(\mathbb Q_p\)). Thus the nonzero fibre of \(B\) is a vector space over that field, and its dimension over \(K_{p,s}\) is the common \(r\). This forces \(p^k\mid r\) at both prime tags. Nilpotents and extra virtual receivers do not change this dimension argument.

The bound is attained by
\[
 B^{\mathrm{free}}_{h,k}
 = A_{2,h+k}[\varepsilon]/(\varepsilon^{3^k})
   \ \times\
   A_{3,h+k}[\varepsilon]/(\varepsilon^{2^k})
\]
over the split old \(A_h\) with its native carry maps. It is free of rank \(6^k\), all literal carries hold before reducing the dummy \(\varepsilon\), and projection at \(\varepsilon=0\) retains the exact native order and its cuts rather than treating the padding as source receivers. Alternatively one can iterate the one-step construction with a fresh auxiliary port each time. At \(h=1\) use the full monic \(k\)-step root extensions of the old tags and then the marked native quotient at 2. The same lower bound follows from the old nonrational \(2\)-adic lower factor and a \(3\)-adic residue factor: the dyadic exceptional last scalar does not weaken those other fibres.

**The extra generator genuinely matters under common freeness.** If \(B\) were generated over \(A_h\) by the next literal root alone, the carry polynomial would bound its dimension over each old generic residue by \(p^k\), incompatible with common rank \(6^k\). Thus one more generator is needed, and the padding variable above suffices. A single-next-variable monic polynomial of degree \(6\) can give a rank-six one-step module by taking \((Z_h-f_2(W))^3\) on tag 2 and \((f_3(W)-Z_h)^2\) on tag 3. But it makes the exact carry only **nilpotent**, not zero. It is not a substitute for the stated exact preservation. If one drops the exact equation on auxiliaries, a rank-three one-step module can instead pad the rank-two sector by one unrelated copy; the divisibility obstruction is specifically to literal carry on the whole carrier.

## 3. The marked geometric coefficients and their precise effect

Use the actual finite flat marked geometry of the common chart: the genuine projective supports over the opposition order \(R^2=-BC\), fibre diagrams with their common finite flat closure, and the monic real readout sector \(Y^3=W,\ Z_{\rm arch}^3-3YZ_{\rm arch}-Q'=0\). Tensor the scalar support and carry diagrams with this coefficient chart, retaining the two positive real marks and the literal projective transitions. All monic scalar root relations, quotient maps, and their finite freeness persist under this base change. In particular the construction above supplies a common protective algebra **on that same marked geometry**; it does not conflate \(Z_{\rm arch}\) with a Witt root, split the two opposition labels without their conductor, or reinterpret every new ramified coefficient as a canonically integral Witt lift. At bad primes actual native quotient maps are those of the scalar protected model over the already marked fibres.

There is an important limit on minimality after adding geometric coefficients. A fixed finite coefficient field can already contain some next radical roots, so it is not generally true that the scalar lower bound applies unchanged to **each** old geometric residue at an early depth. For a genuine example, use the source primitive triple with \(B=-9\cdot438^3,\ A=271^3,\ C=919^3\). Its marked metric square root \(\beta=2\cdot 3^2\cdot73\,\sqrt{2\cdot3\cdot73}\) together with \(i,\zeta\) gives \(\sqrt2\) in the completed geometric field at \(2\): \(\sqrt3\in\mathbb Q_2(i,\zeta)\) and \(73\equiv1\bmod8\) gives \(\sqrt{73}\in\mathbb Q_2\). On the scalar old branch \(Z_h=0\), the next roots \(2\pm\sqrt2\) have already split there. This disproves applying the degree-two lower bound to that **individual completed geometric fibre** before checking what it already contains. It does not give a rank-three tower for the whole common comparison.

There is a precise robust replacement for any fixed finite geometric coefficient field \(F/\mathbb Q_p\) on a marked local branch. Let \(K_{p,s}=\mathbb Q_p(p^{1/p^s})\) and \(d_s=[F K_{p,s}:K_{p,s}]\). Here \(\mu_p\subset F\) for \(p=2,3\) using the source marks (or adjoin it once). Successive degrees \([F K_{p,s+1}:F K_{p,s}]\) are either \(1\) or \(p\): the base contains \(\mu_p\), so adjoining the next \(p\)th root is either trivial or a cyclic extension of prime degree. Hence \(d_{s+1}=d_s\) or \(d_s/p\), and
\[
 [F K_{p,s+k}:F K_{p,s}]=p^k d_{s+k}/d_s.
\]
If the exact native root branch over this marked coefficient field must survive as a quotient, any free model on that local fibre has dimension at least this degree. Once \(d_s\) has stabilized the whole literal carry polynomial is irreducible over \(F K_{p,s}\), and the stronger **divisibility**, not merely the inequality, applies. The stabilization exists for each fixed finite field since the \(d_s\)'s are positive integers decreasing only by factors \(p\). No effective initial stabilization level is claimed. For the fixed arithmetic fibre take \(F\) to be one finite local Galois enlargement containing the coefficient fields of every geometric branch. Conjugate pure-root choices give the same degrees over such an \(F\); irreducibility there also implies it over the original smaller branches. Then take a common late depth for the finitely many slot offsets \(j\). At those depths the free common literal lower bound \(6^k\) holds on the actual real/projective chart as well. Enlarging the coefficient field anew at each depth could prepay radical degrees but is not one fixed finite protective presentation.

Thus there is a sharp distinction among an optimal split-rank native model, an exact uniformly free cover, and a merely monic model whose “carry” is allowed to vanish only on chosen quotients. All three can be tensored over the same marked chart, but only the first two have the promised literal carry where they are asserted to.

Run **python3 check-openai-beal-literal-carry-tower-minimal-freeness.py** for exact degree, exceptional scalar conductor, first-refinement, and algebra-presentation controls. No source global height inequality has been rederived here.
