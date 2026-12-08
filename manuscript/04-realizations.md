# 04 — Descent and analytic realizations

**Status:** structural obstruction and research specification. No trace formula or analytic continuation is obtained here.

## Why coefficient Frobenius is not geometric Frobenius

For C1, specialization at $q=1$ gives rational linear operators $`\Phi_n(1)`$ on a fixed rational vector space. This is well-defined since $`[n]_1=n`$ is invertible over $\mathbb Q$. The cocycle, because every $`\psi_n`$ becomes the identity, forces all these operators to commute.

A faithful representation of a finite Galois group such as $`S_3`$ cannot in general be realized by identifying these operators directly with its Frobenius elements. Chebotarev gives primes with transposition and three-cycle Frobenius classes; no transposition commutes with a three-cycle. This only rules out that direct identification. It does not exclude richer realizations or descent of cyclotomic objects.

A successful category must distinguish base Frobenius from nonabelian geometric/Galois realization. Kottwitz's *B(G) for all local and global fields* and Scholze's ICM 2018 Construction 9.3 give the gerbe-based generic-shtuka analogue; Fargues–Fontaine and Fargues–Scholze provide the mixed-characteristic geometric precedent, and prismatic/Habiro descent is due to the cited authors ([references](../references.md#shtukas-and-arithmetic-frobenius)). A comparison with them is a separate open task, not a claim that either already supplies the announced theory.

## Spectral target

The function-field trace model is due to Weil, Grothendieck and Deligne. Arithmetic cohomological and spectral trace programmes are substantially developed in the work of Deninger, Connes and Consani. Our suggested realization is a research direction in that tradition, not a claim of originating it. See [cohomological and spectral programmes](../references.md#cohomological-and-spectral-programmes) and the [classical Weil explicit-formula references](../references.md#ramified-descent-and-global-spectral-benchmark).

For ERH, a possible route is to construct a geometric correspondence associated to each suitable test function and identify its pairing with the actual Weil explicit formula for a Dedekind zeta function. Positivity of an abstract pairing alone is insufficient. The identity with the explicit formula must include finite primes, infinite terms, poles and multiplicities of zeros; the analytic domain of the test functions must be specified. Artin holomorphy additionally requires an appropriate realization and control of the global L-function.

The [announcement](../references.md#motivation-and-statement-release) mentions [Stepanov's method](../references.md#cohomological-and-spectral-programmes) for the new analytic proof, and not a completed Weil-style approach. Thus spectral positivity is one possible research route, not a recovered feature of the unpublished proof. Pursue the divided-jet route in parallel and require an independently verified bridge from interpolation to analytic L-functions.

See [analytic consequences](../consequences/analytic.md) for the conditional Artin factorization implications. The main P0 priority is still the intrinsic arithmetic comparison in Chapter 3.

**Further development:** [Chapter 12](12-finite-realization.md) gives a finite Galois descent construction over an unramified open of Spec Z. It handles the noncommuting test without confusing scalar Frobenius with monodromy and obtains the precise local Artin factors. It also shows why the obvious prime-diagonal determinant does not provide continuation or positivity in the critical strip.
