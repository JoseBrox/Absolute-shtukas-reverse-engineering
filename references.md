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
- J. Brox and G. Paseman, *Algorithms for Grimm's conjecture*, Fourth EACA International School, 2018, [contributed talks](https://www.usc.es/regaca/eacaschool18/files/Contributed_talks_EACA2018.pdf). Greedy algorithm terminology.

References to background results are not exhaustive at this initial stage. Before a foundational proof relies on a non-elementary result, add a precise theorem/section and check all hypotheses.
