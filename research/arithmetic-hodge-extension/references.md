# H route — CP-H04 external mathematical ingredients

The following new sources are recorded here for H's independent branch scope; main's shared references and status ledger are not edited without coordinator integration.

- NIST DLMF, [19.5.1–2](https://dlmf.nist.gov/19.5) and [19.12.1,3](https://dlmf.nist.gov/19.12): ordinary elliptic integral and complementary cusp expansions, with AHE19's parameter equal to the squared modulus. AHE15 already uses AGM.
- A. Baker and C. L. Stewart, *Further aspects of transcendence theory*, Astérisque 41–42 (1977), pp.153–163, §2, pp.153–154, [original PDF](https://www.numdam.org/article/AST_1977__41-42__153_0.pdf). Inhomogeneous logarithm bound used in AHE19; verified statement and page image. Distinct from the homogeneous Matveev form.
- Y. Bugeaud, M. Mignotte, S. Siksek, *Classical and modular approaches to exponential Diophantine equations I. Fibonacci and Lucas perfect powers*, Theorem 9.4, p.16, [arXiv:math/0403046 PDF](https://arxiv.org/pdf/math/0403046). Real-field multiplicative version of Matveev, verified theorem and page image, used for spacing, not an inverse-target irrationality bound.
- N. Katz, *p-adic interpolation of real analytic Eisenstein series*, Ann. of Math. 104 (1976), §4.0.8, p.501, [DOI](https://doi.org/10.2307/1970966). Algebraic Hodge-splitting question only; no claimed general solution or quantitative theorem.
- AHE20 uses the standard arithmetic Cartier divisor pairing and blowup projection formula; explicit exceptional self-intersections, constant-metric terms and true metric comparison are proved in the note. AHE22 gives the rational isogeny formulas by direct group-law/cohomology calculations and exact symbolic verification, rather than assuming transport of the minimizing coefficient.

Earlier dependencies and references remain in AHE0–18. Main CP-081 restricted review and AKS38 are acknowledged in CP-H04 and the new notes.

## CP-H05

- Baker–Stewart, §2 printed p.154 in the original PDF above, rechecked page image for AHE24's inhomogeneous bound with growing coefficient heights. AHE25 and AHE27 derive the actual Landen/degree-two maps directly. AHE28's second-column Gauss–Manin formula, secondary conductor and Chern comparison are directly derived; AHE29 ordinary relative derivative uses AKS28/31/38–40 at their actual pinned scopes. No new conjectural transcendence or general prismatic result imported.

## CP-H06

- Standard relative discriminant formula, local different lower bound (e-1), monic polynomial discriminant, Eisenstein, Rouché, and Dirichlet's theorem (class 1 modulo 4). AHE30–31 gives the explicit derivation and construction, using the actual AHE1–3 and AHE6–7 lattices; it needs no capacity/transcendence theorem or numerical field computation.
- Stacks Project, [Tag 0FM6](https://stacks.math.columbia.edu/tag/0FM6), low-degree conjugate filtration for smooth schemes in positive characteristic. Degree-zero Cartier (kernel of (d) identified with the relative Frobenius image), and rank-one Frobenius pullback in the elliptic case are used in AHE32. Standard good-model endomorphism extension, degree preservation and prime-to-residue-characteristic torsion finite étale; Silverman, Arithmetic of Elliptic Curves, III and VII, and Advanced Topics, IV (Néron models). The actual exceptional CM isogeny and valuation calculations are proved directly.
- Y. Bilu, F. Luca, A. Pizarro-Madariaga, *Rational products of singular moduli*, [arXiv:1410.1806v2](https://arxiv.org/abs/1410.1806v2), Table 1, p.3, rational CM list; original table text and page image checked. AHE32 uses only the list of the 13 rational singular moduli and order discriminants. AHE33's affine values are derived independently from explicit isogeny maps, not imported from a period table.

## CP-H07

- AHE34–35 uses the explicit 3-division flex identity, local changes of Weierstrass coordinates and the polynomial discriminant/product and relative field-discriminant formulas. All ten quartic irreducibility and root-discriminant upper-bound certificates are exact in computations/CP-H07/check.py. The new construction needs no full division-field computation.
- AHE36 uses the fixed-algebraic-coefficient inhomogeneous bound in Baker–Stewart, *Further aspects of transcendence theory*, Astérisque 41–42 (1977), §2 p.154, https://www.numdam.org/article/AST_1977__41-42__153_0.pdf (checked). Complementary-integral expansions and physical norm as in AHE19; all Pell arithmetic derived directly.
- F. Beukers and H.P. Schlickewei, *The equation x+y=1 in finitely generated groups*, Acta Arithmetica 78 (1996), 189–199, Theorem 1.1, https://doi.org/10.4064/aa-78-2-189-199 (authors' posted version, p.1 checked). D. Ridout, *The p-adic generalization of the Thue-Siegel-Roth theorem*, Mathematika 5 (1958), 40–48; product form reproduced by Y. Bugeaud, *Quantitative versions of the Subspace Theorem and applications*, JTNB 23 (2011), 35–57, p.37, https://www.numdam.org/item/10.5802/jtnb.749.pdf (page checked). AHE37 uses only the classical versions, not a recent claimed effective extension. The S-integrality and pulled-back residue-degree proof is derived here.

## CP-H08

- Y. Bilu, G. Hanrot and P. Voutier, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. Reine Angew. Math. 539 (2001), 75–122. Preprint definitions and theorem checked. AHE39 applies only the classical Lucas primitive divisor existence for m>30, on the explicit real conjugate-unit pair.
- M. Waldschmidt, *Elliptic functions and transcendence*, [survey](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf), §5.2 Corollary 31, p.166 (page checked). Use the Chudnovsky transcendence consequence for the quasi-period-to-period ratio of a nonzero period with algebraic elliptic invariants, not a quantitative inverse-target bound.
- U. Zannier, classical Siegel theorem statement, §1.2, [DOI](https://doi.org/10.1007/s00209-022-03030-7). AHE40 applies fixed-curve S-integral finiteness, and the Ridout/logarithm estimates already cited in AHE37. The incompatible-boundary and degree/contact arguments are derived directly. AHE38 uses classical Minkowski successive minima and trace nondegeneracy, refining CP084-T by complementary spaces.
