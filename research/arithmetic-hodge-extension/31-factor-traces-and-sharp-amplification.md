# AHE48 — Factor traces and a weight-independent sharp amplification domain

CP-H11 / H-009 / F0.7b / G-Amp. Main CP-088 at 892a78a4d96190986512de07efebb37f242a85eb; H input CP-H10 at 6873cd3c3e6d40fdf73f2e603abfa503a5868fa7. Uses AHE1–2 (accepted rational semistable domain), the actual stable lattices of AHE6/30/34–35, AHE41–42/45–47 and CP086-G at their stated scopes. New proofs independent of conditional Vojta or an external comparison axiom.

## 1. The actual first coefficient and fractional splitting coset

Retain the actual Hodge sequence \(0\to IW\to U\to B\to0\), \(P=\operatorname{Hom}(B,W)\), true positive Hodge metric, and the affine lattice of primitive sections \(s_0+IP\) (here and below an integral line denotes its global integral sections when used in an affine coset). Let \(s_\perp\) denote the archimedean orthogonal section at the embeddings, \(S=\min_{s}\|s-s_\perp\|_{\rm RMS}\), and \(s_0\) an actual minimizing section. Fix arbitrary rational jumps \(0<\theta_v<1\) at bad places and none at good places. Write \(I_i=\prod_{v\ {\rm bad}}\mathfrak p_v^{\lceil i\theta_v\rceil}\). The primitive sections of the actual native degree-k symmetric quotient have coefficients \(a_i\in I_i P^i\) in the actual section frame \(s_0\), and leading coefficient one. Denote their minimum defect by \(S_k\) as in AHE47. No choice of jump is used for the first coefficient, since \(I_1=I\).

By the integral native contraction D_k of AHE42, every primitive symmetric section T gives \(k s_0+a_1\) after its line twist is removed. Its orthogonal reference is \(k s_\perp\). The error operator norm is exactly \(\sqrt{k}\), in the true symmetric quotient metric (orthogonal monomial of Hodge degree one has squared norm \(1/k\)). Consequently, putting
\[
 S^{[k]}=\min_{b\in IP}\|s_0+b/k-s_\perp\|_{\rm RMS},
\]
we have the weight-independent estimate
\[
 \boxed{S_k\ge \sqrt{k}\,S^{[k]}.}\tag{48.1}
\]
The averaged section need not be integral. This is a lower bound using the actual first coefficient, not replacing the actual conductor congruence by its divided version.

Let \(\lambda=\min_{0\ne b\in IP}\|b\|_{\rm RMS}>0\), the actual shortest nonzero difference vector. Both minima exist in the finite-dimensional Minkowski lattice. If \(2kS\le\lambda\), then for every nonzero b the triangle inequality gives \(\|s_0+b/k-s_\perp\|\ge\lambda/k-S\ge S\); hence \(S^{[k]}=S\). Combining (48.1) with the actual pure-power upper bound of AHE42, where \(d=[K:\mathbf Q]\), proves
\[
 \boxed{\sqrt{k}S\le S_k\le
 \sqrt{k}(1+d S^2)^{(k-1)/2}S\quad (2kS\le\lambda).}\tag{48.2}
\]
Thus on any sequence with \(S>0,\ 2kS\le\lambda,\ kdS^2=o(1)\), even with growing k, \(S_k/(\sqrt{k}S)\to1\). This is a sharp same-object nondegeneracy and amplification theorem for the actual primitive symmetric minimum. It uses no freely adjustable weight, field enlargement, signed determinant gain or external tensor theorem. The symmetric quotient norm and its degree/finite torsion charges remain exactly AHE41/45. This does not turn the amplification into an independent bound on S. In particular for a rational semistable curve with minimal area A, \(\lambda=NA/\pi\); (48.2) is a real condition on the actual near-splitting relative to its whole residue step. It is not asserted on every conductor-deficient point. The CP-H09 sample meets it for k=3, as certified below in AHE50.

## 2. A restriction using factor traces rather than adjoining roots

Factor the actual monic polynomial of AHE47 in the generic P line over K. For a monic irreducible factor of degree \(d_j\), its sum \(b_j\) of root shifts from s_0 belongs to \(IP\). At good places all shifts in any algebraic closure are integral by monicity. At bad places all have valuation at least theta_v>0, by the local Newton argument of AHE47. Their sum lies in K in the relevant line frame and therefore has integer local valuation at least one. This proves the assertion even for ramified root fields; no trace denominators or different assumption is needed. Thus \(d_j s_0+b_j\) is an actual section with quotient \(d_j\), before division by \(d_j\).

In particular, if the gcd of the distinct factor degrees is one, choose integers \(u_j\) with \(\sum u_j d_j=1\) and take \(\sum u_j(d_j s_0+b_j)\). This is an actual primitive section of U over K. The Bezout coefficients can be bounded in terms of k alone (finitely many lists of positive integers at most k). At each embedding the factor-trace defect is a sum of at most k actual physical root defects, each bounded by the monic-root bound AHE47.1. The same Jensen/RMS argument proves, when the symmetric defect is E≤1,
\[
 S\le C_k E^{1/k}\qquad(\gcd_j d_j=1).
 \tag{48.3}
\]
This includes factorizations with no linear factor, such as degrees two and three. If the gcd is not one the construction only gives that integer times a primitive quotient, not an integral primitive section after division. The arithmetic result is a field-free improvement of the sufficient factor condition of AHE47. It does not assert that a minimizing polynomial must have that gcd. Repetition of a tensor power by itself does not change the trace obstruction of its normalized mean.

## 3. Odd symmetric degrees on the actual low-dyadic Frey family

Take the signed primitive rational Frey family with \(1\le\kappa=v_2(b)\le3\), over a stable field K as in AHE34–35 (or any actual stable field on those hypotheses). Write \(R=\operatorname{rad}_{\rm odd}(abc)\), \(\tau=A_{\rm raw}/\pi\), and use the exact raw generic splitting coefficient convention AHE6. In that convention the actual affine coset of primitive coefficients is \(m_0+J\), with dyadic part \(m\equiv-r\bmod u^2\) and odd reduced node residues \(r_p\) rational. All coefficients are algebraic integers; the good-model hom-line scaling at two is \(u^2\), with \(v_2(u^2)=(\kappa+2)/3\). The physical coefficient norm is \(\tau\) at every embedding, including complex embeddings; the real scalar Hodge center is \(-\alpha_{\rm raw}\).

If k is odd, the raw coefficient \(a=k m_0+a_1\) of the actual contraction D_k is an algebraic integer satisfying
\[
 a\equiv k r_p\bmod\mathfrak p_v\ (v\mid p,\ p\mid R),\qquad
 a+k r\in u^2\mathcal O_{K,v}\ (v\mid2).
\]
It cannot be rational, since division by the odd integer k is a dyadic unit and would give a rational coefficient in the impossible dyadic coset of AHE34. Apply AHE30.2 to a with the rational odd residues \(k r_p\), and with the real scalar \(k\alpha_{\rm raw}\) (this dispersion inequality applies to every real center). It gives RMS at least \(R/(2\operatorname{rd}(K)^2)\). The full physical contraction error is therefore at least \(\tau R/(2\operatorname{rd}(K)^2)\). Using the exact contraction norm \(\sqrt k\) gives
\[
 \boxed{ S_k\ge
 \frac{\tau R}{2\sqrt{k}\operatorname{rd}(K)^2}\qquad(k\ {\rm odd}).}
 \tag{48.4}
\]
Compare with the actual upper size bound of AHE35, \(S\le \tau R\,2^{(\kappa+2)/3}\operatorname{rd}(K)/2\). Thus
\[
 S_k\ge \frac{S}{\sqrt{k}\,2^{(\kappa+2)/3}\operatorname{rd}(K)^3}.
\]
On each fixed stable field and fixed odd degree, with bounded S (in particular the actual conductor-deficit domain with charged field), the pure-power upper bound proves **\(S_k\asymp_{K,k} S\)**, uniformly over all choices of jumps. This is a new single-degree, linear comparison on the low-dyadic family, without requiring any linear or unramified factor. The earlier Galois comparison or AHE38 can improve the field constant where their hypotheses hold; no free field charge is assumed here. For even k the rational trace obstruction need not hold; AHE49 specifies the stronger local polynomial degree restriction. This remains a comparison of actual minima, not a new strict-exponent estimate for S: AHE35's radical-growth barrier remains.

## Scope of the amplification

(48.2) and (48.4) concern the actual full symmetric section norm. In AHE46 the actual smaller divided-output pair is a different observable. AHE51 proves an output-specific nondegeneracy bound and explains exactly why the inexpensive divided quotient cannot be assumed to preserve a linear size lower bound. Neither contraction nor factor trace constructs the two original marked supported cup homotopies or an arithmetic comparison with the full ACH coefficient. No unconditional height gate passed.
