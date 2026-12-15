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

## A22 — Integral Tate-twist transfer for marked finite moments

- K. Sato, *p-adic etale Tate twists and arithmetic duality*, Ann. Sci. ENS 40 (2007), 519–588, [arXiv:math/0610426v1](https://arxiv.org/pdf/math/0610426), Lemma 1.3.1 and (1.3.3), Definition 3.3.2, Theorem 3.4.2, Conditions 4.1.1–2, Definition 4.2.4, Theorem 1.1.2(T7) and Theorem 7.1.1. A115–116 apply the residue criterion and proper trace to the normalized division factors, smooth over their own complete DVRs. They do not assert this theorem on the nonnormal division algebra.
- B. Bhatt and A. Mathew, *Syntomic complexes and p-adic etale Tate twists*, Forum Math. Pi 11 (2023), e1, [doi:10.1017/fmp.2022.21](https://doi.org/10.1017/fmp.2022.21), Theorem 5.8, canonical multiplicative comparison on regular smooth/semistable schemes over Dedekind bases. Used on the normalized smooth products and target, with their actual generic restriction. The comparison does not certify AP47 or the missing integral higher coefficient sheaf on the original bad model.

## A23 — Elliptic logarithm coefficient and rational syntomic logarithm

- J. Anschütz and A.-C. Le Bras, *Prismatic Dieudonné theory*, [arXiv:1907.10525v4](https://arxiv.org/pdf/1907.10525v4), Theorem 4.6.10 and Proposition 5.4.2; Forum Math. Pi 11 (2023), e2, [doi:10.1017/fmp.2022.22](https://doi.org/10.1017/fmp.2022.22). The [2025 erratum](https://doi.org/10.1017/fmp.2024.30) concerns published Proposition 5.23, not the main anti-equivalence. A120 applies the functor to the actual logarithm p-divisible group and uses the dual to respect the covariant Tate realization.
- G. Kings, *Eisenstein classes, elliptic Soulé elements and the l-adic elliptic polylogarithm*, [arXiv:1304.7161v2](https://arxiv.org/pdf/1304.7161v2), Prop.3.3.5, §4.1, Lemma 4.6.2, Theorems 4.6.3 and 4.7.1. A120–121 compare the genuine logarithm coefficient and its marked torsion specialization with the complete A22 generic moment; integral ordinary and divided symmetric lattices are not identified without the factorial.
- M. Flach, A. Krause and B. Morin, *The de Rham and the syntomic logarithm*, [arXiv:2603.21471v1](https://arxiv.org/pdf/2603.21471v1), Theorem 1.2.1(a),(d), Theorem 6.0.1. Preprint input for A121's rational smooth-proper fixed-fiber comparison with the inverse Bloch–Kato exponential. Not a theorem about the nonproper annular horizontal comparison or the original-model higher integral lattice.

## A24 — Modern annular differential and family transfer

- H. Du, Y. S. Moon and K. Shimizu, *A log prismatic-crystalline comparison theorem*, [arXiv:2603.02718](https://arxiv.org/pdf/2603.02718), Theorem 7.8 (actual filtered de Rham connection), §7.2 (properness for the cohomology comparison). A126 uses the former, not the latter on a nonproper annulus.
- L. A. Betts, *Local constancy of pro-unipotent Kummer maps*, [arXiv:2203.03701](https://arxiv.org/pdf/2203.03701), Theorem 6.1 and Remarks 6.2–3. Used on small closed discs with a full horizontal basis and the specified B_st embedding; does not provide interpolation on the entire logarithmic circle.

## CP-A25 — modern relative semistable comparison

- H. Guo and Z. Yang, *Pointwise criteria of p-adic local systems*, [arXiv:2409.19742v1](https://arxiv.org/abs/2409.19742). A130 uses the pointwise criterion and full-rank relative semistable comparison, horizontal Frobenius, and Frobenius-compatible point specialization (Thms 1.1, 4.12, 4.17, 4.21, 5.5). Preprint dependency; no historical ring identification is inferred.
- R. Liu and X. Zhu, *Rigidity and a Riemann–Hilbert correspondence for p-adic local systems*, [arXiv:1602.06282](https://arxiv.org/abs/1602.06282), Thm 3.9(ii–v). A130 uses de Rham filtration, connection and point comparison.

## CP-A26 — Integral finite-flat Poincare evaluation and supported transfer

- S. Mondal, *Dieudonné theory via classifying stacks and prismatic F-gauges*, [author's preprint](https://www.math.purdue.edu/~mondalsh/papers/DieudonneII.pdf), Prop. 3.3.23, 3.5.12, 3.5.15–16, 3.5.18–20. A134 applies the functorial finite-flat group-cohomology comparison and Cartier duality to the explicit pushout of the semiabelian division torsor. This gives the specified integral filtered evaluation, not a general higher integral relative cohomology or log trace comparison. Page images 56 and 58 checked.
- C18/AP74–76 and E07/RA49 at the pins recorded in CP-A26, for the supported ordinary trace and the actual theta thickening. A135 uses their stated smooth horizontal module action and generic compatibility, a bounded isogeny on the marked good-field model, and the explicit nonunit log norm. No arbitrary nonnormal trace or pre-good-field descent theorem is assumed.

## CP-A27 — Integral prism projection and six-functor trace

- N. Kipp, *A six-functor formalism for syntomic cohomology*, [arXiv:2608.15744v1](https://arxiv.org/abs/2608.15744), Definition 1.1.6, Theorems 1.6.5, 4.1.3, 4.3.6. A139.1 uses smooth oriented duality and extraordinary base change; weak properness is not a canonical ordinary trace comparison. Preprint input.
- L. Tang, *The P^1-motivic Gysin map*, [arXiv:2604.24888v3](https://arxiv.org/abs/2604.24888), Theorems 3.9, 3.10, 3.17 and Remark 1.4. The composition result is for pairs, not all higher coherences. A139.2 uses Tang's published 2024 prismatic Poincare duality Theorem 6.4 and Remark 6.5 for the actual integral relative-prism middle projector.

## CP-A28 — Ordinary trace pairing and integral degree-one crystal

- N. Kipp, *A six-functor formalism for syntomic cohomology*, [arXiv:2608.15744v1](https://arxiv.org/abs/2608.15744), §§1.5.6–10, 1.6.5–6 and Thm4.1.3, 4.3.6. A144 constructs the strict pullback trace-pairing candidate; the normalization of the proper-duality/counit and non-strict log transfer are not inferred from weak properness.
- H. Guo and S. Li, *Frobenius height of prismatic cohomology with coefficients*, [arXiv:2309.06663v2](https://arxiv.org/abs/2309.06663), Cor.3.50, Prop.3.52, Cor.3.53, Thm5.8 and Cor.5.9. A145 uses the smooth proper crystal pushforward and saturation/full faithfulness for vector-bundle F-gauges, not an asserted geometric supported logarithmic pushforward theorem.
- B. Bhatt and P. Scholze, *Prismatic F-crystals and crystalline Galois representations*, [arXiv:2106.14735v2](https://arxiv.org/abs/2106.14735), Thm1.2 (=5.6). Applied to the integral degree-one middle crystal over the smooth good-field DVR.


## CP-A29 — Cartier comparison, filtered transgression and mixed order

- D. Park, *Logarithmic Gysin sequences for regular immersions*, [arXiv:2404.04082](https://arxiv.org/abs/2404.04082), Def. 1.1, Lemma 5.4, Cor. 5.6. A149 uses the actual logarithmic deformation diagrams for the Cartier power map; the Thom **fiber** is as in the displayed sequence. Source text and pp. 2, 14 images checked.
- B. Bhatt and J. Lurie, *Absolute prismatic cohomology*, [arXiv:2201.06120](https://arxiv.org/abs/2201.06120), Lemma 9.4.6 and §9.1. A149 uses formal Nygaard blowup excision and the ordinary projective bundle decomposition; this is not a log absolute-purity claim.
- L. Tang, ordinary supported Gysin (2024), Def. 5.32; *The P^1-motivic Gysin map*, [arXiv:2604.24888](https://arxiv.org/abs/2604.24888), Thm. 3.17 and 4.9. A149 uses the ordinary orientation/transverse base-change compatibility and retains AP89's formal comparison qualification for nested composition.
- S. Mondal, *Dieudonné theory via classifying stacks and prismatic F-gauges*, [arXiv:2405.12967v3](https://arxiv.org/abs/2405.12967), Prop. 3.4.2, Constr. 3.4.3, Rem. 3.4.5, Constr. 3.4.7 and Rem. 3.4.8, printed pp. 48–50. A150 constructs the filtered forget-group-law transgression from the actual Ext description; geometric projected-gauge realization and supported trace compatibility are not assumed as proved.
- Pinned companion inputs C21/AP88–92, E10/RA63–69, CB55–59, and the earlier named A114/AP66/CB53/RA51 inputs at the scopes recorded in CP-A29.


## A30 — normalized degree-one log norm and relative middle gauge

- Bhatt–Lurie, *Absolute prismatic cohomology*, [arXiv:2201.06120](https://arxiv.org/abs/2201.06120), Theorem 7.5.6 (ordinary weight-one syntomic/Kummer comparison, checked PDF p. 184).
- Binda–Lundemo–Merici–Park, [arXiv:2408.15627v2](https://arxiv.org/abs/2408.15627v2), Proposition 3.17 and §6.1 (saturated root descent; used here with a separate argument in low degree on the actual finite flat division algebras).
- Tang, *Syntomic cycle classes and prismatic Poincaré duality*, [arXiv:2210.14279](https://arxiv.org/abs/2210.14279), relative gauge formalism and filtered specializations (Propositions 2.22, 2.24, 2.36, Example 2.33, Corollary 2.37); Guo–Li saturated full faithfulness (Proposition 3.52, Corollary 3.53), as previously recorded. Relative-prism vector bundles and perfectoid comparison do not establish the general absolute supported logarithmic pushforward.
- Internal inputs: CB58, CB59, CB61c, CB62; A97, A114, A118, A132, A139.2, A145–146, A149–152, A154; C22/AP93–97 and E11/RA70–74. Precise scopes and remaining compatibility obligations in CP-A30.

## CP-A31 — Full relative log-prismatic coefficient and crystalline-unit transfer

- Koshikawa–Yao, *Logarithmic prismatic cohomology II*, [arXiv:2306.00364](https://arxiv.org/abs/2306.00364), Theorem 2, Proposition 7.38, Proposition 8.3, Lemma 9.8, Corollaries 5.27 and 5.33, Remark 5.34. A160 uses noncompleted relative étale comparison and degree-one relative Nygaard saturation; it does not identify an arbitrary absolute supported logarithmic pushforward with this relative realization. Relevant PDF text and pages inspected; versioned v1 endpoint unavailable.
- Diao–Lan–Liu–Zhu, *Logarithmic adic spaces: some foundational results*, [authors' PDF](https://www.kwlan.org/articles/log-adic.pdf), Lemmas 4.6.2 and 4.6.5 (p.69), for the horizontal normal-crossing Kummer-étale comparison; Bhatt–Scholze, arXiv:2106.14735v2, Example 2.6, Proposition 2.7 and Theorem 1.2 (=5.6), for the ordinary-base crystal and integral crystalline lattice comparison.
- Fontaine–Laffaille, *Construction de représentations p-adiques*, Ann. Sci. ENS 15 (1982), 547–608; the exact filtered module and tensor comparison in the stated weight interval checked via Booher, *Geometric deformations of orthogonal and symplectic Galois representations*, [thesis PDF](https://archive.math.arizona.edu/jeremybooher/geometric_deformations_thesis.pdf), Facts 3.1.1.14, 3.1.1.16, 3.1.2.1, pp.38–40. A161 uses this input for the crystalline unit model and the previously recorded A96 absolute Fontaine–Messing period estimates for the transfer. No integral semistable Fontaine–Laffaille assertion is used.
- A162 uses the bounded distribution identities of RA75 and the exact CB53/62 cohomological orders; CB67 supplies the class-number branch bounds. A163 generalizes the actual CB64/68 Pontryagin-dual image defect to simultaneous restrictions. See CP-A31 for the proof, executed finite tests and limitations.


## CP-A32 additions

The [A32 checkpoint](checkpoints/F0-5c-A32-local-lattices-and-Tate-specialization.md) locates the detailed source attributions. Its lattice calculations use Colmez–Nizioł on the absolute Fontaine–Messing sequence. The intrinsic-order comparison uses Kellner’s higher irregular pairs and Buhler’s published records. The specialization and equivariant-map obstructions use finite étale specialization, the rational torsion and cyclic isogeny classifications, and the elliptic open image and CM results identified in the [arithmetic note](research/kummer-frobenius/A32/global.md). The [filtered comparison](research/kummer-frobenius/A32/trace.md) specifies its inputs from Mondal and their scope.


## CP-A33 source interfaces

The [A-018 reply](mailbox/replies/A-018-CP-A33.md) indexes the proofs, numerical scopes and remaining comparisons. The following references supply the specific inputs used here.

- Finite arithmetic duality and functoriality of the strict obstruction groups use Milne, *Arithmetic Duality Theorems*, second edition, I.2 and I.4.10. The integral Tate matrices follow directly from the Tate uniformization in Mieda §2.1.1. The quadratic Kummer transfers use the marked elliptic 2-descent functions of Silverman VIII.2 and the Steinberg relation. [Milne](https://www.jmilne.org/math/Books/ADTnot.pdf) · [Mieda](https://www.ms.u-tokyo.ac.jp/~mieda/pdf/p-adic-uniformization.pdf) · [exact norm calculation](checkpoints/F0-5c-A33-exact-global-modulus-sixteen.md)
- The marked cusp parameter uses the classical product in DLMF 23.17.7. [Product](https://dlmf.nist.gov/23.17.E7) · [application to all three actual rows](checkpoints/F0-5c-A33-actual-marked-parities.md)
- The period-kernel correction uses Fontaine–Ouyang (6.2.3) and Propositions 6.23–24, together with Colmez–Nizioł §2.4.3. [Source details and corrected exponents](checkpoints/F0-5c-A33-absolute-period-kernel.md)
- The completed bar argument uses Binda–Lundemo–Merici–Park, *Logarithmic prismatic cohomology, motivic sheaves, and comparison theorems*, especially Lemma 4.4 and Theorem 4.12, together with Mondal's filtered Dieudonné construction §3.4. [Precise comparison and its boundary](checkpoints/F0-5c-A33-proper-bar.md)
- Hart–Harvey–Ong, *Irregular primes to two billion*, supply the published finite class-group data. The all-prime capacity and sieve reductions are proved in A171/A177. [Paper](https://doi.org/10.1090/mcom/3211) · [finite range and all-prime criterion](checkpoints/F0-5c-A33-cyclotomic-capacity.md)


## CP-A34. Global lifting, residue orientations and specialized prime ranges

- D. Park, [Logarithmic Gysin sequences for regular immersions](https://arxiv.org/abs/2404.04082), Theorem 5.5, and Park–Østvær, [Log syntomic cohomology of truncated polynomials and coordinate axes](https://arxiv.org/abs/2512.02886), Proposition 3.6. See A188 for the hypotheses used in the residue comparison.
- Bhatt–Lurie, [Absolute prismatic cohomology](https://arxiv.org/abs/2201.06120), §§5.5.15–18, and Binda–Lundemo–Merici–Park, [logarithmic prismatic cohomology](https://doi.org/10.1515/crelle-2026-0048), Corollary 3.19. A203 distinguishes its explicit finite-algebra adjunction from the remaining extraordinary normalization.
- J. S. Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), I.2 and Theorem I.4.10. NIST DLMF, [theta functions](https://dlmf.nist.gov/20.2) and [modular lambda](https://dlmf.nist.gov/23.15#E6). See the strict-lifting calculations and their exact local certificates.
- MIT 18.785, [Dirichlet's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf) and [the Chebotarev density theorem](https://math.mit.edu/classes/18.785/2015fa/LectureNotes25.pdf). See the Frobenius and prime-order arguments in A193 and A194.


### CP-A35 reference additions

- T. Xylouris, *On the least prime in an arithmetic progression and estimates for the zeros of Dirichlet L-functions*, Acta Arithmetica 150 (2011), 65–91, Theorem 1.1, [DOI](https://doi.org/10.4064/aa150-1-4). A208 uses its Linnik bound only for the fixed four CRT progressions.
- K. S. Kedlaya, *Notes on analytic number theory*, [Theorem 11.5 (Siegel–Walfisz)](https://kskedlaya.org/ant/chapter-11.html). A209 uses the uniform polylogarithmic-modulus asymptotic; no effective Siegel constant is assumed.
- J. S. Milne, *Arithmetic Duality Theorems*, I.2 and I.4.10 (existing reference). A205–206 use the finite compact-support connecting-map pairing and global reciprocity on the named fixed-fiber norm class; A208 uses finite Poitou–Tate with the auxiliary unramified subgroups.


## CP-A36

- K. S. Kedlaya, *Notes on analytic number theory*, [Theorem 13.1 (Selberg upper-bound sieve)](https://kskedlaya.org/ant/chap-selberg.html). A213 supplies the uniform denominator and error calculation on the prescribed short dyadic progression; uses A209's Siegel–Walfisz input. No prime-pair lower bound.
- A210 uses the actual CB77 elliptic image, the Tate/Kummer frames of A146/A197, the finite Poitou–Tate coefficient boundary pairing of A205/AP131/AP137, and CP-067/CB88's audited hyperplane. Its new quartic marked-root argument and exhaustive overgroup certificate are in CP-A36-strict-714-stable-rank.md. C28/AP140 independently supplies the quartic-correlated unrestricted lift mechanism; this is not an independent review of A210's new strict pairing.
- A212 uses FL12–14 and RA153–154/RA159–161 at their precise scopes; the common scalar support test does not identify the original thick theta support or descend the higher gauge.

## CP-A61. Marked field and released Frobenius comparison

- Alpöge–Anonymous–Claude, [official release index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html). [A306](research/kummer-frobenius/A61/endpoint-and-source-audit.md) cites individual definitions and assembly steps by file and identifier at the pinned [project-zeros mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). The latter was the inspected source. [CP096 provenance limits](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c3d9cb0018d18d7d152a397ba505eadb15a26a94/checkpoints/CP-096-released-lean-proof-foundations-audit.md) apply. The effective part uses the attributed Dedekind ERH conclusion with the classical functional equation. No new kernel replay.
- L. Grenié and G. Molteni, [An explicit Chebotarev density theorem under GRH](https://arxiv.org/pdf/1709.07609), (1.1), (2.3)–(2.4), Lemmas 3.1–3.5 and (4.3), for the cyclic reduction, inertia averages, integrated explicit formula and constants. The same authors' [Explicit smoothed prime ideals theorems under GRH](https://arxiv.org/pdf/1312.4465), (3.7), supplies the zero sum at 2. A307 derives the normalized two-scale bound and A308 applies it to the full sequence.
- J.-P. Serre, *Local Fields*, Chs. III–IV, for the different, tame inertia and ramification. J.S. Milne, [Class Field Theory](https://www.jmilne.org/math/CourseNotes/CFT.pdf), Ch. V §§1, 3, especially Example 3.9, for the Hilbert and narrow class field steps in [A309](research/kummer-frobenius/A61/split-class-quotients.md). The marked image and duplication inputs to [A302–305](research/kummer-frobenius/A61/marked-fields-and-frobenius-laws.md) are CB77, A210 and A300 as linked there. The exact local Smith and invariant character calculations are proved in this checkpoint.
