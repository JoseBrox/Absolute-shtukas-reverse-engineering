# CP-C02 — Local coupled Frobenius transport and elliptic-extension globalization losses

**Scope:** F0.5c-C, first research round after CP-C01 and its audit. Branch only; no integration with main or A/B. Starting head 3059a2af8c060baaec2d077c5e505b7608d90669; coordination [issue #8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8). Read the main workflow, master plan, agent instructions, status, references and all C01 notes before starting. This is a serial checkpoint on the authorized independent branch. No PR, merge, or self-approval. Proof review and Lean verification remain pending.

## Results and dependencies

- [AP6](../research/additive-period-geometry/03-coupled-frobenius.md): on one classical rank-three nonabelian log/dilog connection, actual p-depleted analytic functions on the specified affinoids give horizontal Frobenius matrices in all three charts. With the graded modification D=diag(1,p,p²), the normalized matrices and inverses have norm 1. The inversion chart agrees exactly on overlaps; changes to the other lift have integral normalized chart corrections satisfying the cocycle identity at good rational places. The complex fundamental matrix and inverse are bounded by 1+h+zeta(2)+2/e. Classical Coleman/Besser inputs are credited, with the local continuation proved directly by periodic rational approximation. No common characteristic-zero formal germ or A-analyticity is asserted. The raw inverse Frobenius costs p² and its all-prime normalization is not descended.
- [AP7](../research/additive-period-geometry/04-elliptic-extension-ramification.md): using Shioda–Tate, the geometric generic Legendre Mordell–Weil rank is the interior ramification degree minus the Picard defect. The cusp-only vanishing is Shioda's known theorem (also Corvaja–Zannier). A degree-two cover branched at 2 and infinity yields a concrete rank-one family of 1-motives with a nonzero elliptic Kummer class on the specified rational specializations.
- AP8: the exact net normalized cost of changing the ground field is the sum of the wild-different excess at the old support and the new discriminant contribution outside it. Thus the savings of old ramification cannot compensate a new prime. For the concrete point cover the exact new cost is half the logarithm of the odd-prime odd-valuation part of 2c-a, up to a dyadic term bounded by log 2. This reaches half the height on infinite a=1 and high 2-power denominator families, with nonzero specialized classes. Every fixed quadratic cover with an interior branch incurs at least (h-log 3)/2 on an infinite sequence; for a fixed library of N such covers, there is a simultaneous lower bound h/(2N)-O_N(1). AP8c uses unconditional Chebotarev for a fixed splitting field. These are restrictions on direct ground-field globalization, not on all possible descended operators.
- AP9: the 1-motive descends by quadratic twisting; its coefficient representation has new tame ramification (conductor exponent 2) at the new good primes. Although the character disappears in an even tensor power, the ordinary symmetric cup-square of its single Kummer class is a coboundary; the exterior component is Tate. Distinct independent classes or other higher/filtered operations are not ruled out.

## Exact checks

Executed with Python 3.13.5, standard library only, using the repository script:

    python3 research/additive-period-geometry/check_c02.py

Output:

    refinement=204; inversion=144; Frobenius coefficients=615
    triples=1547; a=1 family=51; high 2-power family=11; quadratic simple roots=165

Ranges: p=2,3,5,7,11, k=1,2, integer inputs 0 through 2p+1 excluding the residue 1, s=1,2, with comparison to refinement k+1; Laurent coefficient degrees -1 through 39 in each chart; coprime a,b from 1 through 50; primes 5 through 249 for the a=1 family, 2-power exponent k=2 through 12 (least prime in the indicated Bertrand interval); all simple interior roots of four sample polynomials modulo odd primes below 200. Exact rational doubling coordinates verify formal-group contact in the two explicit families. The 1,547 triple test checks the odd new discriminant part, not the dyadic term; the rank formula, formal group torsion argument, all-place budget identity, Chebotarev library obstruction and cup-square are mathematical proofs, not proved by these finite checks. No Bright-sequence-specific numerical upper-bound evaluation was performed; none is claimed. Script SHA256 60dac02e9a2a886263e9336079ef8542775612f85af234ceae094efea24e7fe4 (the exact repository blob was matched by Git blob SHA before rerunning).

## Acceptance gate: NOT MET

There is a genuine classical coupled local connection and a distinct actual nonzero arithmetic 1-motive, but no controlled comparison between them. The estimates on the direct base-extension loss are independent and sharp for the stated model; their leading coefficient is linear, not the required arbitrarily small epsilon coefficient. No new absolute arithmetic object with controlled all-place comparison norms, nonzero AP4 map, or sublinear globalization-loss estimate is obtained. No promotion or merge recommended. The numerical criterion of AP4 remains open.

## Next tasks (F0.5c-C; in order)

1. Construct an operation on the original rational base, with actual compatible local realizations, that incorporates AP6's coupled Frobenius transport without silently discarding the Tate factors. Compute the remaining normalization discrepancies or prove their obstruction. Check the precise current Gestalten/Aoki/Lahoti–Manam operations for applicable descent; no such theorem was used in C02.
2. Seek a genuinely nonzero weight-changing map via a mixed elliptic–Tate regulator, a derived/filtered operation beyond the ordinary symmetric cup-square, or at least two genuinely independent extension directions. If using marked-point families, AP7 gives the geometric rank-versus-ramification budget; AP8 excludes a fixed quadratic library paid for by direct base change. Specify the independent finite lattices, infinite metrics, source slope, and surviving class; do not identify a cup-square or a generic nonzero 1-motive with the AP4 Hodge comparison.
3. Prove a noncircular estimate on the actual descended correction cost, taking into account AP8's exact net budget and the Bright lower bound of AP3c. Test a=1, high prime powers and the exceptional abc families. Only a genuinely new controlled object or a substantial independent upper bound compatible with arbitrarily small relative height loss would justify reopening the priority question.
4. Proceed to F0.6 number-field and higher-rank generalization only after the rational benchmark; F0.8 remains separate. Update the branch-local README, references, status and checkpoints on each substantive change.

See the [track README](../research/additive-period-geometry/README.md) for the live plan.
