# Public references and source policy

The repository is an independent reconstruction. References motivate or support specified statements; they do not authenticate unpublished proofs or imply endorsement.

## Motivation and statement release

- L. Alpöge, public announcement, 7 December 2026: https://x.com/__alpoge__/status/2130080183470411888 . The text was consulted through the [alphaXiv reproduction](https://www.alphaxiv.org/abs/2612.abc-vojta-announced-results), which explicitly identifies itself as a summary rather than a proof.
- [Statement-only Lean archive](https://alpo.ge/statements_only.tar.gz), as linked by that announcement. The inspected 41-file collection uses unproved placeholders. We cite file/definition names to identify intended targets, not verified Lean theorems. No full proof, license clearance for redistribution, or kernel verification is asserted. The archive is not copied into this repository.

## Background

- K. Habiro, *Cyclotomic completions of polynomial rings*, Publ. RIMS 40 (2004), 1127–1146, [arXiv:math/0209324](https://arxiv.org/abs/math/0209324). Definition and properties of the cyclotomic completion.
- S. Garoufalidis, P. Scholze, C. Wheeler, D. Zagier, *The Habiro ring of a number field*, [arXiv:2412.04241](https://arxiv.org/abs/2412.04241). Frobenius-twisted arithmetic gluing; not the source of our conjectural comparison theorem.
- F. Wagner, *q-Hodge complexes over the Habiro ring*, [arXiv:2510.04782](https://arxiv.org/abs/2510.04782). Descent of q-Hodge complexes under specified hypotheses.
- P. Scholze, *p-adic geometry*, ICM 2018, [lecture text](https://www.math.uni-bonn.de/people/scholze/Rio.pdf), §9, especially the discussion of Kottwitz's generic-shtuka category. This is a pointer for further comparison, not an asserted identification with C1.
- Standard background for Ch. 2: the different and discriminant tower formulas, and the equality of the different exponent with e−1 in tame extensions of local fields. See J.-P. Serre, *Local Fields*, Chapter III, §6, and the standard tower formula. Normalizations are made explicit in the notes.
- Standard background for Ch. 3: product formula and the determinant/covolume identity; the rational minimization proof is included in full.

## Applications

- M. Bhargava and A. Burungale, *A Diophantine definition of the integers in the rationals*, [arXiv:2611.16130v2](https://arxiv.org/abs/2611.16130v2), 19 November 2026; [HTML](https://arxiv.org/html/2611.16130v2), especially Proposition 3.1 and Theorem A. This is the authors' reported proof; our conditional height argument is separate.

References to background results are not exhaustive at this initial stage. Before a foundational proof relies on a non-elementary result, add a precise theorem/section and check all hypotheses.

## Disc and comparison geometry

- J.-B. Bost and A. Chambert-Loir, *Analytic curves in algebraic varieties over number fields*, [arXiv:math/0702593](https://arxiv.org/abs/math/0702593), especially §§4–6 on evaluation maps, canonical seminorms, capacities and algebraicity. This is a relevant comparison framework, not a theorem bounding the product of the radii of the marked discs used here by a reduced conductor.
- Standard input to Chapter 7: one-variable Tate algebras over a complete non-Archimedean field are principal ideal domains, by Weierstrass division; the Gauss norm is multiplicative and the unit criterion is strict dominance of the constant coefficient. See S. Bosch, *Lectures on Formal and Rigid Geometry*, and G. Chenevier, [Affinoid algebras and Tate's p-adic analytic spaces](https://gaetan.chenevier.perso.math.cnrs.fr/coursIHP/chenevier_lecture5.pdf), §1.2, Proposition 1.3. We use these facts only on closed discs of radius in the value group, after a finite extension if necessary.
- Standard input to Chapter 8: the Koebe one-quarter theorem for injective holomorphic maps of the complex unit disc, in its derivative-normalized form. See any standard text on univalent functions (e.g. P. L. Duren, *Univalent Functions*, Ch. 2).

- Standard algebraic-geometric inputs to Chapter 10: cohomology and base change for proper flat families with constant fiber cohomology dimensions; blowups of ideals and their standard affine charts; finiteness of normalization for schemes of finite type over a characteristic-zero field; a noetherian normal domain is the intersection of its height-one localizations in its fraction field. The latter is the normal-domain/Krull-domain criterion used to extend Cramer's quotients. See the [Stacks Project](https://stacks.math.columbia.edu/), chapters on cohomology and base change, blowups and normal schemes. The proof in the chapter spells out the specific application rather than assuming a global arithmetic height estimate.

## Effective and spectral benchmarks

- R. von Känel, *Integral points on moduli schemes of elliptic curves*, Transactions of the London Mathematical Society 1 (2014), 85–115, [doi:10.1112/tlms/tlu003](https://doi.org/10.1112/tlms/tlu003), Corollary 7.2: explicit height bound for rational S-unit equations. Chapter 11 uses this established theorem only; the same paper discusses the stronger asymptotic Stewart–Yu bound in §7.2.3. We are not claiming an improvement on either estimate.
- Standard inputs to Chapter 12: finite étale Galois descent for vector bundles, Artin local factors (inertia invariants and arithmetic Frobenius), and the elementary trace expansion of determinants. The exact finite Galois and regularized product calculations are included in the chapter. They are not an independent proof of analytic continuation.

## Intrinsic stable disc metrics

- M. Baker, S. Payne and J. Rabinoff, *On the structure of nonarchimedean analytic curves*, Contemp. Math. 605 (2013), 93–121, [arXiv:1404.0279](https://arxiv.org/abs/1404.0279), Proposition 4.21, Theorem 4.22, Corollary 4.23 and Remark 4.24. These give the minimal skeleton of a punctured curve of nonpositive Euler characteristic and the effect of suppressing unstable vertices. The exact stable disc-radius conclusion in S3 is our application of these statements.
- S. A. Wolpert, *Cusps and the family hyperbolic metric*, [arXiv:math/0508470](https://arxiv.org/abs/math/0508470), §1, Definition 1 and Lemma 2; see also the unit-area embedded horocycle neighborhood there. The cotangent norm is dual to his tangent norm.
- S. Finski, *Analytic torsion for surfaces with cusps II. Regularity, asymptotics and curvature theorem*, Adv. Math. 375 (2020), 107409, [arXiv:1812.11739](https://arxiv.org/abs/1812.11739), Theorem F (hyperbolic metric continuity away from nodes and punctures; cites Wolpert and Freixas). Chapter 13 proves the needed renormalized cusp-norm continuity from this input and one-variable univalent-function theory.
- Standard inputs: smooth proper completion of a regular algebraic function field of one variable, section rings of ample divisors, properness, stable reduction and uniqueness of stable marked models (Deligne–Mumford and Knudsen), and Schwarz, Koebe and Montel theorems. Chapter 13 states precisely how they are used. No cited analytic result bounds an arithmetic height by its reduced conductor.

## Controlled reduction and effective charts

- P. Deligne and D. Mumford, *The irreducibility of the space of curves of given genus*, Publ. Math. IHÉS 36 (1969), 75–109, Theorem 2.4 (stable reduction and Jacobian semistability for genus at least two), [Numdam](https://www.numdam.org/item/PMIHES_1969__36__75_0/).
- A. Grothendieck, SGA 7 I, Exposé IX, Proposition 3.5 and Théorème 3.6 (inertial criterion and potential semistability of abelian varieties). See also B. Conrad, *Semistable reduction for abelian varieties*, [notes](https://virtualmath1.stanford.edu/~conrad/mordellsem/Notes/L13.pdf), Theorem 5.8.
- J.-P. Serre, *Local Fields*, Ch. III, §6, Proposition 13 and the following upper-bound remark on the different exponent. Chapter 14 includes the calculation needed for the normalized conductor budget.
- Standard moduli input: Deligne–Mumford–Knudsen stable moduli and their Hilbert-scheme construction using third powers of the logarithmic dualizing line. See D. Abramovich, [Logarithmic geometry and moduli](https://www.math.brown.edu/~abrmovic/LOGGEOM/lectures.pdf), §6.3, for an overview.
- EFF1–2 use standard finite algebraic algorithms (Gröbner elimination, normalization of finitely generated algebras over number fields, finite module presentations) and the Tarski–Seidenberg decision procedure for real closed fields. They explicitly take certified family/cohomology presentations as input; they do not assert that a universal atlas has already been computed.

## Global comparison target

- Stable universal curve: F. Knudsen, *The projectivity of the moduli space of stable curves, II: The stacks M(g,n)*, Math. Scand. 52 (1983), 161–199. See also J. Kock, [Notes on Psi Classes](https://mat.uab.cat/~kock/GW/notes/psi-notes.pdf), §1.2. The moving-mark logarithmic cotangent twist is computed explicitly by a blowup in GP1. Other inputs in Chapter 16 are the height machine for proper models, logarithmic Riemann–Hurwitz, weak approximation and the splitting-prime case of Chebotarev. The fixed-map obstruction and polynomial identities have direct proofs there.

## Ramified descent and global spectral benchmark

- J. Neukirch, *Algebraic Number Theory*, Springer (1999), chapters on local ramification and Artin L-functions. See also P. Lei, [Artin L-functions](https://www.math.columbia.edu/~plei/docs/short/artin.pdf), §4, Theorem 4.5, for the completed functional equation and induction. R. Brauer, *On Artin's L-Series with General Group Characters*, Ann. Math. 48 (1947), 502–514, [doi:10.2307/1969183](https://doi.org/10.2307/1969183). Meromorphy, the completed functional equation and finite-order properties of Hecke completions are the classical analytic inputs in RS3, not new results of this project.
- A. Weil, *Sur les formules explicites de la théorie des nombres*, Izv. Akad. Nauk SSSR Ser. Mat. 36 (1972), 3–18. See also A. Connes and C. Consani, [Weil positivity and trace formula, the archimedean place](https://alainconnes.org/wp-content/uploads/Selecta.pdf), Appendix C for the classical positivity criterion with finite vanishing conditions. Chapter 17 includes a direct proof of the signed criterion and its own explicit finite-support estimate. It is not claiming an original discovery of the classical explicit formula or the Weil criterion.

## Arithmetic logarithmic derivatives

- H. Pasten, *Arithmetic derivatives through geometry of numbers*, Canad. Math. Bull. 65 (2022), 906–923, [DOI](https://doi.org/10.4153/S0008439521000990), Theorem 3.3, Conjecture 3.9, Corollary 4.6 and §5. The arithmetic Wronskian and relation-specific Leibniz maps are established background.
- R. Laniewski and K. Müller, *Pasten's arithmetic derivatives and the decomposition into gains*, [arXiv:2610.26490](https://arxiv.org/abs/2610.26490), October 2026. Its abstract reports exact Wronskian values and sharp weighted estimates. Chapter 18 contains self-contained proofs of the lattice identities it uses; no priority or full audit of this recent preprint is claimed.
- A. Buium, *Arithmetic Differential Equations*, Math. Surveys Monogr. 118, AMS (2005), [DOI](https://doi.org/10.1090/surv/118); a different arithmetic differential calculus using Fermat quotients.

## Explicit elliptic uniformization

- NIST Digital Library of Mathematical Functions, [§23.8(ii), equations 23.8.3 and 23.8.5](https://dlmf.nist.gov/23.8#ii), for the cosecant representation of Weierstrass functions. Chapter 19 gives the equivalent grouping directly from their defining series, with elementary quantitative estimates. Other standard inputs are complex elliptic uniformization, reduced lattice bases, Cauchy's estimate and Koebe's one-quarter theorem.

## Bounded-support spectral forms

- NIST DLMF, [§5.7(ii)](https://dlmf.nist.gov/5.7#ii), for the classical digamma series; the quantitative estimates in SP1 follow directly from the series. Standard analytic inputs in Chapter 22 are Plancherel, Bessel's inequality, Hilbert–Schmidt compactness and the representation theorem for densely defined closed lower-bounded Hermitian forms (e.g. T. Kato, *Perturbation Theory for Linear Operators*, Ch. VI, §2). No theorem of positivity of the Artin Weil form is used.

## Hyperelliptic radius and finite étale classification

- S. A. Wolpert, *Cusps and the family hyperbolic metric*, §1, [arXiv:math/0508470](https://arxiv.org/abs/math/0508470): the canonical cusp coordinate and embedded unit-area neighborhood. Chapter 25 uses the unmarked cusp covering, the hyperelliptic involution and Koebe's theorem; the explicit constant is derived in the chapter.
- Standard finite étale background for Chapter 26: the Riemann existence theorem for finite covers of a complex algebraic curve, $pi_1(\mathbb C^\times)=\mathbb Z$, finite étale descent and normalizations in finite separable generic extensions. See SGA 1, Exposés V, IX and XII, and the [Stacks Project, Fundamental Groups of Schemes](https://stacks.math.columbia.edu/tag/0BMQ). The power-invariance argument is proved directly and is specific to the indicated coefficient test category.

## Formal coefficient covers and window certificates

- Stacks Project, [Tag 04DY](https://stacks.math.columbia.edu/tag/04DY), invariance of the étale site under universal homeomorphisms, in particular nilpotent thickenings; the finite étale lifting theorem used in Chapter 27. The remaining argument is the power cocycle and finite projectivity over an inverse limit.
- S. Garoufalidis, P. Scholze, C. Wheeler and D. Zagier, *The Habiro ring of a number field*, [arXiv:2412.04241](https://arxiv.org/abs/2412.04241), and F. Wagner, *q-Hodge complexes over the Habiro ring*, §2.2, Theorem 2.9 and Corollary 2.13. Their Frobenius-twisted and relative étale constructions should not be confused with the full-power normalized subcategory of Chapter 27.
- A. Connes and C. Consani, *Spectral triples and zeta-cycles*, Enseign. Math. 69 (2023), 93–148, [doi:10.4171/LEM/1049](https://doi.org/10.4171/LEM/1049), and M. Chuk, *Weil positivity in compact windows: certified two-sided bounds and a Landau–Widom decay law*, preprint [arXiv:2608.24827](https://arxiv.org/abs/2608.24827). The latter reports finite window reductions for the zeta form. Chapter 28 gives its own proof for the signed Artin symbol, including complex traces and the pole term; no assertion of priority over finite-window methods is made.

- M. Van Frankenhuysen, *The ABC Conjecture Implies Vojta's Height Inequality for Curves*, J. Number Theory 95 (2002), 289–302, [doi:10.1006/jnth.2001.2769](https://doi.org/10.1006/jnth.2001.2769). This is the established fixed-curve Belyi reduction mentioned in Chapter 24; no new uniform moving-moduli deduction is asserted. For the arithmetic étale background in Chapter 26 see also Stacks Project [Tag 0BQJ](https://stacks.math.columbia.edu/tag/0BQJ), normal schemes and their fundamental groups. Wagner's relative Habiro paper is [arXiv:2510.04782](https://arxiv.org/abs/2510.04782).

## Pluriform mass and localized descent

- Stacks Project [Tag 0CBY](https://stacks.math.columbia.edu/tag/0CBY), Lemma 53.21.1, the relative étale node chart; Section 31.10, Fitting ideals and formation of the relative singular subscheme. The mass calculation in Chapter 31 is direct and uses the relative dualizing residue generator on the nodal hypersurface and ordinary cohomology/base change.
- Stacks Project [Tag 0AH2](https://stacks.math.columbia.edu/tag/0AH2) (completion of a G-ring along any ideal is regular) and [Tag 0H7S](https://stacks.math.columbia.edu/tag/0H7S) (regular morphism from a regular noetherian ring to a noetherian ring has regular target). The arithmetic Laurent rings are excellent and regular, so these results apply to the completed stages in LH1.
- F. Wagner, [q-Hodge complexes over the Habiro ring](https://guests.mpim-bonn.mpg.de/ferdinand/q-Habiro.pdf), Remark 2.8, Theorem 2.9, Corollary 2.13, checked on pp.16 and 19; [q-Witt vectors and q-Hodge complexes](https://guests.mpim-bonn.mpg.de/ferdinand/q-Witt.pdf), October 8, 2025 version, Corollary 2.52, checked on pp.34–35. The finite-stage distinction used in LH4 is an application of his obstruction theorem, not an asserted new obstruction in that literature.

- F. Wagner, *q-Hodge complexes over the Habiro ring*, [arXiv:2510.04782](https://arxiv.org/abs/2510.04782), October 9, 2025 PDF, §2.4–2.9, pp. 14–17, and Lemma 2.12, p. 18 (component gluing, relative Frobenius and finite étale lift). Chapter 35 specializes these results to finite étale algebras over localized integers and gives explicit finite lattice and full-faithfulness calculations. The relevant pages, including the orientation of the overlap maps, were checked directly. Standard finite étale background: equivalence over henselian pairs and nilpotent ideals, and faithfully flat descent, Stacks Project, More on Algebra / Étale Morphisms.
