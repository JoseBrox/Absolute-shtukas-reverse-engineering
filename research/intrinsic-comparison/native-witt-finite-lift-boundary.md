# Actual finite Witt and augmentation operators: the new constraints are ties

This computes the native integrality of the actual CP-S17/Chapter 65 scalar and label maps, not of an abstract tensor surrogate. The full coefficient polynomials can forbid some marked root filtrations which the primitive label or augmentation face accepts. Nevertheless, when these named generator maps already have actual lifts, they add no obstruction from **positive** old exponent to an inherited refinement. There is a compatible prime-escape example with these finite actual operators and their complete degree-zero arrays. Full inherited native grades of their pure powers are genuinely stronger.

## 1. Realized graded weight and digit arrays

Use the actual Chapter 65 big Witt polynomials \(H_b(t)=1+\sum_{d\ge1}h_d(b)t^d\) and covariant label law \(H_b\mapsto\prod_c H_c^{B_{cb}}\), for a fixed ordinary integral label matrix \(B\). At \(R_N=\mathbf Z_p[z]/(z^N-p)\) with word residue \(R_b\in[0,N-1]\), use the **realized polynomial root model** whose homogeneous generator corresponding to \(h_d(b)\) is \(z^{-R_b}h_d(b)\) in the ordinary generic polynomial algebra after adjoining \(z\) and inverting it. Products are actual integral polynomials in these generators. This is a specified realization for these ordinary generic operations, not an assertion that substitution for every \(R_N\)-linear label coefficient is automatically an integral Witt functor.

The same realization in CP-S17’s genuine \(p\)-typical sector uses \(z^{-R_b}x_j(b)\) on its named digits of weight \(p^j\). The actual Euler coordinates are integrally triangular changes on one label; their nontrivial lower monomials have positive length on that label. The scaled change is still unit triangular with integral coefficients (a monomial of length \(\ell\) contributes \(z^{(\ell-1)R_b}\)). Thus these are the named sector generators, not ad hoc powers inserted in place of the Witt digits. One may also use the locally unit-scaled typical sectors of Chapter 65 on the same basis argument.

A nonzero polynomial coefficient \(C\) from one source generator at label \(b\) to a monomial with target multiplicities \(\ell_c\) has exact native exponent
\[
                            N v_p(C)+\sum_c \ell_c R_c-R_b .            \tag{1}
\]
This follows by substituting the displayed actual homogeneous generators. In particular, coefficients of positive \(p\)-valuation cannot obstruct integrality: \(0\le R_b<N\) and all \(R_c\ge0\). It remains precisely to test the monomials with unit ordinary coefficient.

**Finite criterion.** Write \(a_{cb}=v_p(B_{cb})\) when \(B_{cb}\ne0\). The actual full big Witt lift through positive weight \(D\) exists in this model if and only if
\[
                     p^{a_{cb}} R_c\ \ge\ R_b
                 \quad\text{for all } B_{cb}\ne0,\quad p^{a_{cb}}\le D.            \tag{2}
\]
For the actual depth-\(n\) typical model, apply the same condition only to those entries with \(a_{cb}<n\) and \(p^{a_{cb}}\le D\).

For the big Witt proof, modulo \(p\),
\[
             H_c^{B_{cb}}=(H_c^{B_{cb}/p^{a_{cb}}})^{p^{a_{cb}}}.
\]
Every nonconstant monomial from label \(c\) has at least \(p^{a_{cb}}\) factors on that label and first possible weight \(p^{a_{cb}}\). At that first weight the pure \(h_1(c)^{p^{a_{cb}}}\) coefficient is a unit, as seen by turning off the other labels. This gives necessity from (1). Any unit term in the product over \(c\) has at least one contributing label and satisfies the same lower bound on its residual sum, giving sufficiency. The argument holds for negative integral exponents as well by the actual formal series inverse (and for ordinary \(p\)-adic exponents by continuity).

For the typical proof, CP-S17’s actual mod-\(p\) scalar \(p^a\) shifts the digits by \(a\) with \(p^a\)-th powers, zero below index \(a\). Follow with the unit scalar \(B_{cb}/p^a\). Its first surviving digit has a unit multiple of \(x_0(c)^{p^a}\); all surviving nonconstant monomials involve at least \(p^a\) factors of that label. The genuine Witt sum polynomials combine these digit polynomials integrally and cannot shorten their monomials; setting other labels to zero recovers each scalar and its unit witness. Thus (1) gives the displayed criterion at every finite depth. This is a polynomial assertion after actual coefficients are combined, not an assertion from equality of point values or ghosts modulo \(p\).

## 2. The named augmentation face really removes a native constraint

Use **exactly** CP109-W §3’s map \(M=(2,1)\) and weight two. In source basis \(h_2(e_1),h_2(e_2),h_1(e_1)^2,h_1(e_1)h_1(e_2),h_1(e_2)^2\) and target \(h_2(e),h_1(e)^2\), the actual matrix is
\[
                    \begin{pmatrix}2&1&0&0&0\\1&0&4&2&1\end{pmatrix}.
\]
Let the three label residuals be \(r_1,r_2,r\). Its exact simultaneous native LP region is \(r_1\le2r,\ r_2\le r\) at two, and \(r_1,r_2\le r\) at odd primes, in addition to the usual residual bounds. This follows entrywise or from (2). In particular at two, the primitive map or the equal-length augmentation face accepts \(r=0,r_2=0,r_1=1\); the genuine unit coefficient \(h_2(2e)\to h_1(e)^2\) in the **actual full** map has root exponent \(-1\) and forbids that lift. This is the exact project example, not a made-up quadratic relation. The mod-\(p\) digit counterpart of CP-S17 is likewise genuine:
\[
                     [p]x_1=p x_1+(1-p^{p-1})x_0^p .
\]
A primitive factor \([p]\) from source residual one to target residual zero is actual in the first digit, yet this weight-\(p\) unit carry prevents its full lift.

On the other hand any such **already actual** generator-to-polynomial map has no *positive old exponent* obstruction under literal inherited residual refinements. If a coefficient has exponent \(k\ge1\), its fine exponent is \(mk+\sum\epsilon_{\rm out}-\epsilon_b\ge mk-(m-1)\ge1\). Only a previously unit coefficient can newly fail, by imposing its actual tie inequality. Multiplication of already actual generator images then gives actual images of all monomials. In particular these finite operations are unlike a declared arbitrary tensor coefficient with two source residuals: that situation can have a genuine positive-\(k\) obstruction. The calculation does not equate the *actual* full operator with its equal-length face, and does not assume inheritance of the full monomial object.

## 3. Countermodel with genuine finite operators, and what really blocks it

Use the one-site-last directed projection escape, including its actual no-carry rank-sixteen word tensor, parity-cut arrows, saturations and fixed sum and primitive maps. The two possible residuals are those of the last bit; every nonzero generic coordinate transition in the six directed projections and the displayed vacancy test is nondecreasing in residue. For the included primitive parity marks and row objects choose genuine homogeneous bases as in the parity-cut construction; every actual ordinary **unit** coefficient of the fixed invariant array has target residue at least its source residue. The kernel-output extraction uses true primitive intersections, not a forced lift of a nonintegral reverse complement.

Consequently the genuine ordinary integer-coefficient \(\Gamma\)-label maps of these controls, including their finite typical sectors, are actual on the realized polynomial root lattices by (1)–(2). The standard Hopf coproduct, multiplication, antipode, \(A_m,V_m^*\) and Chapter 65 forward polynomial \(B_m(q),D_m(q)\) maps likewise extend: each term from a positive generator uses a positive number of generators of the same label (possibly distributed among tensor slots), or is zero. Its added root exponent is nonnegative; a degree-zero \(q\) is harmless for the forward polynomials. The structural identities remain true because these are actual sublattices of the same generic polynomial identities. This does not claim integral inverses on the cyclotomic bad divisors, nor actual lift for arbitrary native label scalars. Likewise the Witt product of selected typed coefficient labels is allowed if it meets its actual termwise exponent conditions; no arbitrary placement theorem is assumed.

At fresh primes choose \(N_0\) also larger than the chosen finite weight cutoff times \(1+\max_b R_b^{\mathrm{initial}}\). This changes none of the asymptotic fresh price. In the inherited tower each residual ratio satisfies \(R^{\rm late}/N^{\rm late}\le(R^{\rm initial}+1)/N_0\); in this one-site model the bound is uniform and one may increase \(N_0\) finitely further for any fixed list of coordinate tests. Thus at every retained weight all monomial residual sums are \(<N\). The invariant generator bases of these monomial lattices are literally the ordinary monomials. Hence the **full ordinary degree-zero matrices**, finite Witt carries, and normalized primitive label maps inherit exactly at every prime, for this chosen finite cutoff. The rooted all-edge primitive price still has bounded escaped mass. This is not a defect of calculations that use the actual augmentation term: those actual finite matrices are genuinely present, and the cost still escapes.

If instead the **full inherited native chart** is demanded already for the maximal-length part \((I^2)_2\) of CP109-W, its repeated pure word line \(h_1(b)^2\) is enough. It has relative offset \(2\epsilon_b\), so the actual comparison incurs \(z_N^{\lfloor2\epsilon_b/m\rfloor}\). The singleton escape has a moving word offset \(m-1\), and this is nonunit. Exact inheritance of those pure square lines forces the proven \(1/2\) persistence and excludes the bounded prime escape. One can also detect it using invariant lattices only, but with growing weights. In the actual pure monomial line \(h_1(b)^d\) the invariant lattice in the ordinary product coordinate has factor \(p^{-\lfloor dR_b/N\rfloor}\). If all pure weights have identical inherited invariant lattices, equality of all these floors forces \(R'_b/(mN)=R_b/N\); the exact first detector is \(d_*=\min\{d\ge1:\ d\epsilon_b+m(dR_b\bmod N)\ge mN\}\), by taking the remainder after the old floor. In particular the finite \(d=N\lceil m/\epsilon_b\rceil\le mN\) detects every nonzero \(\epsilon_b\). In the one-site escape with moving source residual \(0\to M-1\), the least detecting degree is \(\lceil MN_0/(M-1)\rceil\), approximately \(N_0+1\) for large \(M\); \(N_0\) can grow as \(\log p\) at fresh primes. Thus one tower can preserve the complete invariant arrays at **each fixed weight** away from finitely many old primes, while failing a moving-weight or a full-native-square test. Thus yes, a certain actual structural finite lift blocks the example, but it is the **unscaled inherited root lattice comparison for pure powers**, not the separate existence of genuine weight-two or weight-\(p\) polynomial operations, nor their invariant or augmentation-filtered numerical readout. The original project’s full absolute-native comparison remains separate.

**Checks.** Companion `native_witt_finite_lift_boundary.py` computes actual integral big Witt coefficients, typical ghost recurrences, the exact CP109-W weight-two matrix region, and monomial/self-square inherited comparisons on the one-site tower. The proofs do not infer the least exponents from numerical ghost reduction alone.

[Exact checker](../../computations/native_witt_finite_lift_boundary.py).
