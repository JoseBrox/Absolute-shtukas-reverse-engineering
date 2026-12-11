# CP-C35 computational record — bounded ray-class calibration

These were actual executions on the specialist branch using GitHub Actions (Ubuntu runner, PARI/GP 2.17.3). No actual local Artin pairing or F7/F9 lift was computed. The environment initially available locally had no PARI/GP or Sage; network installation failed there. The branch-only workflow had a bounded runtime, read-only repository permissions, and was used for these three calculations. Its last version is archived alongside these scripts rather than left active.

## Degree 16 (A231)

Run [48780321161](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/actions/runs/48780321161), commit 2af09f82614d39a2c0018a20fc90e3b832137346, job 149966733178. PARI polredabs/nfdisc output:
    x^16 - 1002*x^14 + 266553*x^12 - 239815674*x^10 + 5489195040*x^8 - 609821400384*x^6 - 18116618671872*x^4 - 389711427697152*x^2 + 2821109907456
    DISCR=362798769993864471121812372644099202852257781615003664180838400000000000
bnfinit timed out after 360 seconds (exit 124). No class or ray group output.

## Degree 8 (AP178)

Run [48782324307](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/actions/runs/48782324307), commit 33db6d949a915a6c2fa612b8c048c66cad7c949b, job 149973673175. Actual reduction of the irreducible resultant polynomial and nfdisc:
    P8=x^8 - 714*x^6 + 76041*x^4 - 146056554*x^2 + 660695616
    DISCR8=372235240044586481370441984000000
    DISC_FACT=[2, 14; 3, 4; 5, 6; 7, 6; 17, 6; 43, 6]
    CLASS8=[8, 4, 4, 4, 4, 2]
    SIGNATURE=[4, 2]
The class-group output is provisional; bnfinit completed, but bnfcertify did not return before the 360-second timeout. The degree, polynomial irreducibility check and nfdisc computation do not depend on the class-group GRH hypothesis.

## Successful provisional ray calculation

Run [48783510134](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/actions/runs/48783510134), commit 6f01ca4a043abb56d1b5c0fc028f8a82a1356ee8, job 149977774129. Computation from the same reduced polynomial, doing bnrinit before certification:
    VERSION=[2, 17, 3]
    PROVISIONAL_CLASS8=[8, 4, 4, 4, 4, 2] SIGNATURE=[4, 2]
    PROVISIONAL_RAY8=[8, 8, 8, 8, 8, 8, 8, 8, 8, 4, 4, 4, 4, 2, 2, 2, 2, 2, 2] ORDER=2199023255552
    PRIME 2 EF [[2, 1], [2, 1], [4, 1]]
    PRIME 3 EF [[2, 1], [2, 1], [2, 2]]
    PRIME 5 EF [[4, 1], [4, 1]]
    PRIME 7 EF [[4, 1], [4, 1]]
    PRIME 17 EF [[4, 1], [4, 1]]
    PRIME 43 EF [[4, 2]]
Thus the provisional narrow exponent-eight ray quotient is C8^9 + C4^4 + C2^6 of order 2^41. It is not a class field of degree at most 4096; those smaller bounds concern a single primitive embedding, not the full collection of ray characters.

Reusable output: artifact 16521788644 (c35-degree8-provisional-ray), containing c35_bnf8, c35_bnr8 (PARI binary files) and c35_result.txt; archive size 1001576 bytes, GitHub-reported SHA256 b65d92d571835122586b2e25c8a18a76f2da7efa1dd55f894280ec577dba697b. Artifact expires 2026-12-18T12:34:01Z; no claim to have downloaded or independently verified the archive digest. The scripts remain permanently in this branch. See the [PARI manual](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html), class group/units/GRH warning and bnfcertify: results requiring an uncertified bnf can be wrong without GRH. A certification flag that proves only a quotient of the computed group is insufficient to identify the actual group and its ray maps. The numerical data above are expressly GRH-dependent until properly certified. No unproved result here is promoted.

At Main CP080, CB106 supplies explicit norm-pair primitives for the A234 candidates, so the ray computation is now a fallback rather than the primary next task.
