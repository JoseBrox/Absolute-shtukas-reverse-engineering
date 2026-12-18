# Effective line contact for the actual OpenAI Schanuel image germ

**Status.** An exact finite replacement for the stabilization constant in one load-bearing source lemma. It applies to the actual normalized logarithmic map on a supplied smooth algebraic chart, at complex points that need not be algebraic, and all the source subgroup planes simultaneously. It does not establish the separate small-height orbit, arithmetic mean jet order, or Schanuel theorem.

**Source.** OpenAI, [Schanuel's conjecture, normalized image and Lemma “Uniform order of contact and constructibility”](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1248-L1335); pin d8a83e95f2784780115951f4e26343f0de305676, raw SHA-256 218a8c9d38e1e45471a53dfa1a6af6c65a326044dfc7270b7ccad92f01df1339. See also [the actual locus, units and constant rank L571–618](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L571-L618) and [the subsequent jet-count argument and separate upper bound L1436–1469](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Schanuels-conjecture-December-11-2026/build/main.tex#L1436-L1469). The source gets finiteness by Noetherianity of the Taylor-coefficient ideals. A first plateau is not a stopping test for arbitrary Taylor series. The derivative system below produces ideals with an actual one-step stopping rule. It is not CP257's computation of a kernel at an already specified truncation order.

## 1. A polynomial vector field on the actual chart

Present the smooth base \(W\) in an open subset of \(\mathbb A^N\) with coordinate functions \(t,z_i,y_i\) among its affine coordinates (adjoin their graphs first if needed), and polynomial generators of degree at most \(D\) of the defining ideal over a number field \(K\). All statements concern the open chart where \(t,y_i\) are units and the source map has locally constant rank \(r\). Include \(y_i-1\) in the unit conditions if using the original source open. The normalized analytic map centered at \(p\) is the source map
\[
 \Phi_p(x)=\left(\frac{t(x)}{t(p)},
 \left(\frac{z_i(x)-z_i(p)-\log(y_i(x)/y_i(p))}{t(p)}\right)_{i=1}^s\right).
\]
Its local log branches take value zero on the quotient at the center. Put \(Y=\prod_{i=1}^s y_i\) and \(q=t(p)Y\). The coordinate differentials multiplied by \(q\) are the polynomial rows
\[
 P_0=Y\,dt,\qquad P_i=Y\,dz_i-(Y/y_i)\,dy_i .
\]
In particular they do not contain any branch constants and have coefficient degree at most \(s\).

Choose \(N-\dim W\) defining-polynomial differentials independent at \(p\); their equations cut out the germ of \(W\) by smoothness and equal dimension. Select \(r\) output coordinates \(J\) whose differentials on \(W\) are independent, then \(\dim W-r\) affine coordinate differentials to complement those on \(T_pW\). Freezing the latter affine coordinates at the values at \(p\) gives a smooth \(r\)-dimensional slice with \(\Phi_{p,J}\) a local isomorphism. Constant rank makes its image the full germ \(Y_p\). Let \(S(x)\) be the square matrix formed by the selected defining-polynomial rows, the frozen-coordinate rows, then \(P_J\). On the open selected by this choice \(B=\det S\) is nonzero. There are only finitely many choices.

For an arbitrary affine line through \(1\) of output direction \(c\), set
\[
 V_c=\operatorname{adj}(S)\,(0,0,c_J)^{\mathsf t},\qquad
 F_{ic}=P_iV_c-Bc_i \quad (i\notin J).
\]
These are polynomials in \(x,c\). The adjugate identity shows that the integral curve \(x(\tau)\) of \(V_c\) through \(p\) stays in the selected slice and that its pivot outputs are those of the line with parameter \(\lambda(\tau)\) satisfying \(\lambda(0)=0,\ \lambda'=B/q\). This parameter is locally invertible at \(p\). A nonpivot discrepancy
\[
 G_i(\lambda)=\Phi_{p,i}(x(\tau(\lambda)))-1_i-\lambda c_i
\]
has \(G_i(0)=0\) and \(\frac d{d\tau}G_i(\lambda(\tau))=F_{ic}(x(\tau))/q(x(\tau))\). Here \(1_i\) is the coordinate of the group identity. Thus a nonzero discrepancy has order exactly \(1+\operatorname{ord}_{\tau=0}F_{ic}(x(\tau))\), and an identically zero discrepancy is equivalent to identically zero numerator along the curve. If \(c_J=0\), the lift is constant; a nonzero direction then has a nonpivot linear discrepancy, giving order \(1\) (the same \(F_{ic}\) rule still works).

## 2. A finite test, with and without a multiplicity estimate

On \(K[x,c]\) treat the line directions as constants under the derivation \(V_c\). Start the ideal with the \(F_{ic}\) and adjoin all their successive Lie derivatives \(V_c^jF_{ic}\). If an ideal stage equals the next stage, it is stable under \(V_c\): differentiate its listed generators, then use the product rule. Consequently that single equality guarantees stable ideal forever. Polynomial Gröbner membership checks equality at each stage, and Noetherianity proves that this algorithm halts. Its output generators determine whether *all* discrepancies vanish along any given marked line: the tests are their evaluations at \((p,c)\), as derivatives along the flow are Lie derivatives. This gives a computable stopping rule without importing any effective multiplicity theorem.

For an explicit format bound, use [Binyamini, *Multiplicity Estimates: A Morse-theoretic Approach*, Corollary 1](https://arxiv.org/pdf/1406.1858#page=4), arXiv:1406.1858v2. It bounds a finite zero order of a polynomial of degree \(d_0\ge N-1\) along the trajectory of a nonsingular polynomial vector field of degree \(\delta\) on \(\mathbb C^N\) by \(2^{N+1}(d_0+(N-1)(\delta-1))^N\). Set
\[
 E=\max(1,D-1,s),\qquad
 d_0=NE,\qquad \delta_0=\max(1,(N-1)E),\qquad
 C=1+2^{N+1}(d_0+(N-1)(\delta_0-1))^N.
\]
The vector field coefficients have degree at most \((N-1)E\) and the numerator degree is at most \(NE\). If \(c_J\ne0\), \(V_c(p)\ne0\), since \(S(p)\) is invertible. For a numerator of actual degree less than \(N-1\) multiply by a polynomial unit at \(p\) to raise its degree to \(N-1\), without changing the order. A constant vector field is handled directly by its straight-line trajectory. Thus \(C\) is a uniform bound for every finite discrepancy order on these charts. The preceding exact algebraic algorithm and derivative identity are proved here; this displayed complexity bound explicitly imports Binyamini, not the original Schanuel mean-order comparison.

Now apply the line test to every direction \(c\) in the tangent plane of a source subgroup \(H:\Lambda b=\eta(a-1)\). Restricting a nonzero power series in plane variables to a generic centered line preserves its order, since its nonzero leading homogeneous part does not vanish at every direction. Therefore a failed inclusion has some equation restricted to the plane of order at most \(C\). Conversely containment holds exactly when the polynomial line tests (Lie derivatives of orders \(0,\ldots,C-1\)) vanish identically in the direction coefficients, after substituting \(c\) as a linear combination of a supplied tangent basis. These are polynomial coefficient tests in the basis and the base point, with the selected determinant required nonzero. Vary the basis, the finite chart choices and the desired tangent vector using the source rank and \(dy_1\ne0\) conditions; elimination recovers the same constructibility as the source. Its bound on the length of the intersection jet is then at most \(C\binom{j+h-2}{h-1}\) for \(h=\dim H\ge1\), by the source's multiplication count. At a point specified by polynomial conditions this is a finite algebraic certificate; it does not decide vanishing from opaque numerical access to an arbitrary transcendental point.

The whole adjugate and derivative recipe is in a common polynomial ring (denominator marks only enter the open condition and analytic parameter). Thus it supplies one marked arithmetic object for every prime. This does not say the reduced Lie tests detect characteristic-\(p\) analytic order. Apart from factor- and rank-degeneration issues, an ordinary \(j\)th derivative differs from a Hasse coefficient by \(j!\); it is unsafe to divide it at a small prime. The argument extends literally to any locally integrated rational differential map on a smooth presented chart after replacing \(E\) by the degree bound for its denominator-cleared rows and the defining-polynomial rows.

## 3. Sharpness and countertests

**Exponential dependence on presentation dimension.** Define \(x_{i+1}=x_i^2\) for \(1\le i<m\), with \(q_0\) a free coordinate. This smooth chart has only quadratic or linear defining equations. Set \(t=1+x_1,\ z_1=0,\ y_1=q_0+x_m,\ z_2=q_0,\ y_2=2\). At \(x_1=0,\ q_0=\tau\) for any fixed transcendental \(\tau\ne0,1\), the source units are valid and \(y_1\) is genuinely varying. Pivot on \((a,b_2)\), of rank two. The subgroup \(b_1=b_2=0\) meets the graph with discrepancy \(-\log(1+x_1^{2^{m-1}}/\tau)\), of order exactly \(2^{m-1}\). The image germ is smooth and has constant rank. This uses the actual source formulas, but is a model for the local contact lemma, not an asserted original minimal-counterexample locus. A polynomial-in-dimension bound at fixed presentation degree cannot cover even these charts.

**A genuinely log-pivotal small test.** Take \(t,y\) free at \((1,2)\), and \(\Phi=(t,-\log(y/2),y-2)\) from the source with one moving log endpoint and one constant endpoint. The subgroup line is \(b_1=a-1,\ b_2=-2(a-1)\). Pivot on \((a,b_1)\); using the smaller common denominator \(y\) gives \(B=-y,\ V=(-1,y),\ F=y(y-2)\). At the center \(F=0,\ VF=4\), so this actual chart has exact contact order two, independently seen in \(2e^{-\lambda}-2+2\lambda\).

**Characteristic-\(p\) limitation even with unit pivot.** In the source form take \(t=1+x,\ z=x^p\) and a constant \(y\) at \(x=0\), with \(H:b=0\). The normalized graph discrepancy is exactly \(x^p\), so its Hasse coefficient at order \(p\) is \(1\). All reduced ordinary derivative rows of this polynomial are zero at the center, although the pivot on \(t\) stays a unit. At \(p=2\) take \(y=\zeta\) with \(\zeta^2+\zeta+1=0\), so both \(\zeta,\zeta-1\) are units there; at \(p>2\) take \(y=2\). Thus even with the source units there is no automatic all-prime Hasse-test transport from the ordinary Lie reductions.

Run **python3 check-openai-contact-and-beal-spectral-readouts.py** for the companion exact checks (SymPy). No primary proof code or Lean was run.
