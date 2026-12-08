# AP64 — A canonical unit-symbol lift on the original nonnormal division scheme

**C-009 / CP-C15.** This extends AP60/RA34/A122 at the actual original finite-flat division algebra. It constructs a global canonical class in an explicitly specified integral nearby-cycle complex on the nonnormal scheme. It is not a theorem identifying that complex with its ordinary or logarithmic prismatic syntomic complex.

## AP64a. Remove the nonunit by an integral local symbol calculation

Use A104/A109 and E04/RA26's actual data over the good field \(L=\mathbb Q_2(E[3])\), \(B=\mathcal O_L\): nonzero marked 2-torsion section \(P\), \(M=2^h\), finite flat division algebra \(A_h\), tautological \(Q_h\), theta value \(\theta_h\), and
\[
             Y_h=(E^\vee)^k\times_B\operatorname{Spec}A_h .
\]
Write \(j:Y_h[1/2]\hookrightarrow Y_h\). The actual generic degree \(n=k+1\) class is
\[
 \gamma_\eta=\kappa_M(\theta_h)\cup\alpha_1\cup\cdots\cup\alpha_k,
\]
with the actual Poincare coefficient classes of A109; \(k\ge1\). On the origin clopen component A104 supplies \(\theta_h=z_h^{24}U_h\), \(U_h\) a unit, where \(z_h\) is the formal parameter of the division point at the origin. On the other clopen components the theta value is a unit. The divisor \(z_h=0\) is scheme-theoretically the zero section of the tautological point, not just its reduced special fiber (RA26). It is vertical, and \(z_h\) is invertible generically.

At a point on this divisor, trivialize the line bundle of the first Poincare coefficient \(\alpha_1\) on a neighborhood, with its generator lifting the prescribed generator modulo \(z_h\). This is possible locally because the specialized rigidified line and its \(M\)-power trivialization on \(z_h=0\) are the trivial data; lift the generator and shrink to where it is a generator. Its Kummer function is then a unit of the form \(f=1+z_h a\). Trivialize the other coefficient lines locally as well, so they also give ordinary units on this neighborhood. This uses the scheme-theoretic rigidification, not a division by the residue-field ramification index. It works on the nonreduced special fiber of the nonnormal algebra itself.

Here is an elementary identity valid in generic étale Kummer cohomology over this neighborhood. Write \(\{u,v\}\) for the cup product of two Kummer classes modulo \(M\). If \(a\) is a unit at the point, shrink so it is a unit and use
\[
                  \{z_h,1+z_h a\}=-\{-a,1+z_h a\}.             \tag{64.1}
\]
Indeed the Steinberg relation \(\{-z_h a,1+z_h a\}=0\) follows directly from the finite étale root cover \(X^M=-z_h a\) on the generic fiber: the first Kummer class restricts to zero and the norm of \(1-X\) is \(1+z_h a\). The projection formula proves the relation. Thus both entries on the right of (64.1) are units already on the original integral neighborhood.

If \(a\) is not a unit at the point, shrink so \(a-1\) and \(1+z_h\) are units and use
\[
 f=(1+z_h)\left(1+z_h\,\frac{a-1}{1+z_h}\right).
\]
The two new coefficients are \(1\) and \((a-1)/(1+z_h)\), both units, and both factors of \(f\) are units. Apply (64.1) to each factor and add. This works even over residue field \(\mathbb F_2\); no auxiliary étale extension or inverse-degree trace is required.

Since \(\kappa_M(\theta_h)=24\kappa_M(z_h)+\kappa_M(U_h)\) generically, bilinearity and (64.1) replace \(\gamma_\eta\) locally by a sum of products of \(n\) *ordinary integral units* on the original \(Y_h\). At points off the nonunit locus the same assertion follows directly from the ordinary local Kummer trivializations. We have established this at all points of \(Y_h\), for every coefficient level \(h\) and every \(k\ge1\), without passing to the normalization. The identities introduce no denominators. They preserve the entire degree-\(n\) class, before the higher tensor projection.

## AP64b. A global integral comparison object on the nonnormal scheme

For any such scheme \(Y\) with generic open \(j:Y_\eta\hookrightarrow Y\), define the actual sheaf on \(Y_{\mathrm{et}}\)
\[
 \mathcal U_{M,n}
  =\operatorname{im}\left((\mathcal O_Y^\times)^{\otimes n}
     \longrightarrow R^n j_*\mu_M^{\otimes n}\right)
\]
using the ordinary Kummer symbols on the generic open. Define the derived integral complex
\[
 \mathcal C_{M,n}(Y)
 =\operatorname{fib}\left(
   \tau_{\le n}Rj_*\mu_M^{\otimes n}
   \longrightarrow
       (R^n j_*\mu_M^{\otimes n}/\mathcal U_{M,n})[-n]\right).     \tag{64.2}
\]
The map is the canonical top-cohomology projection followed by the quotient. This is a fixed unit-symbol nearby-cycle complex defined by the scheme, modulus and twist, not by the desired class or its norm. It is functorial under pullback of the integral schemes and compatible with coefficient reduction: the maps of nearby cycles take unit symbols to unit symbols and induce the maps of the fiber squares. This does not claim that arbitrary proper pushforwards preserve this complex.

Its natural generic restriction is an isomorphism in global cohomology below degree \(n\), and in degree \(n\) identifies
\[
 H^n(Y,\mathcal C_{M,n})
 \ \hookrightarrow\ H^n(Y_\eta,\mu_M^{\otimes n})
\]
with the kernel of the top-edge map to
\(H^0(Y,R^nj_*\mu_M^{\otimes n}/\mathcal U_{M,n})\).
Indeed the displayed quotient complex has no cohomology below \(n\) after derived global sections; passage from \(\tau_{\le n}Rj_*\) to the entire \(Rj_*\) affects no cohomology through degree \(n\). The long exact sequence gives the stated kernel description and injection, even when \(Y\) is singular.

By AP64a the top edge of the actual \(\gamma_\eta\) lies in the ordinary unit-symbol image sheaf on the ORIGINAL nonnormal \(Y_h\). Thus it has a unique canonical integral lift
\[
                \gamma_h^{\rm us}\in H^{k+1}
                   (Y_h,\mathcal C_{2^h,k+1}(Y_h)).              \tag{64.3}
\]
This is global and needs no patching of chosen local trivializations: the uniqueness follows from the injection in the stable degree. In particular it depends only on the actual generic class of the log input, and is not constructed by assuming the finite normalized nerves descend.

On every smooth normalized factor of A115, (64.2) agrees with the ordinary syntomic sheaf in the given twist by Bhatt–Mathew, *Syntomic complexes and p-adic étale Tate twists*, Theorem 1.8 (the fiber-square description for \(p\)-torsion-free \(F\)-smooth schemes). Therefore the pullback of (64.3) to that factor is exactly A115's unique ordinary lift, by generic restriction. The same holds on the normalized finite root nerves of AP60. Reduction of the higher-level generic Kummer/Poincare input and its actual finite norm identities are unchanged. Hence the canonical lifts for each level and the existing normalized ordinary transfer of A116 give compatible complete moments after this pullback and transfer. More generally on the admissible subgroup of inputs whose generic class is in the image in (64.2), there is an unambiguous lift of the generic class to (64.2); when its normalized factors are ordinary, their trace is the one of A122. No inverse degree or growing conductor denominator is involved in (64.3) or its comparison with A115. We have not constructed an intrinsic degree-preserving trace for (64.2) on arbitrary nonnormal morphisms.

**Boundary of the result.** The nonnormal algebra is not assumed \(F\)-smooth. Bhatt–Mathew Theorem 1.8 does NOT identify (64.2) with the actual syntomic complex there; their Theorem 4.15 even detects regularity from \(F\)-smoothness in the complete noetherian setting. The equality of the generic cup products in AP64a is not an asserted integral Steinberg relation in every logarithmic syntomic model. The canonical lift (64.3) in the unit-symbol complex therefore does not prove that the original log class lifts from ordinary syntomic cohomology, or that its supported/higher filtered information is faithfully identified with (64.2). It is a descent of the complete **generic class with ordinary unit-symbol nearby-cycle control** to a canonical integral object on the original nonnormal scheme, not full effective descent of AP60 in log-prismatic cohomology. The comparison of this object to the genuine higher logarithm coefficient of A120 and the original-model higher filtered lattice remains required.

**Sources and checks.** A104/A109/RA26 supply the actual theta factorization and scheme-theoretic rigidification, A115–116 the complete normalized ordinary lifts and transfer; AP60 supplies the exact finite normalized nerve comparison. Bhatt–Mathew, Forum Math. Pi 11 (2023), e1, Theorem 1.8 and Theorem 4.15, read in the published text. The generic Steinberg identity is proved above using the finite root norm and projection formula, not a new integral log-syntomic purity theorem. Independent review pending. No claim about the full higher horizontal filtration, AP4, or RAG-P1.
