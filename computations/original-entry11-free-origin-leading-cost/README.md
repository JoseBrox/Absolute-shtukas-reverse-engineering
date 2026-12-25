# Original entry-11 free-origin leading cost

The paired standard-library Python 3 checks accompany [the word-only leading coefficient](../../research/foundations-rebuild/exact-free-origin-coefficient-on-the-original-entry11-word-count.md) and [the boundary and optional-slack comparison](../../research/foundations-rebuild/boundary-coefficient-and-summable-optional-slacks-on-original-entry11.md). Run both from this directory:

```bash
set -eo pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-optional-slacks.py | diff -u expected-output-optional-slacks.txt -
```

The first checks finite original-row Schur reductions, the rank-one term on the periodic cell and certified rational intervals at the stated primes and couplings. The second uses exact stock-derived stiffnesses and the actual Riesz reader to check boundary and finite Gram identities, literal 64-coordinate switches, the optional-row sum, and the original measured prime-depth clock. These controls do not substitute for the analytic limit proof or construct a general physical W realization. The word-only observed plane is rank one; a positive observer-slack weight is a separate fixed convention.
