# Exact replays: actual score tolerance on the original opposite scalar row

This accompanies the [article](../../research/foundations-rebuild/actual-score-tolerance-on-the-original-opposite-scalar-row.md). Run from the repository root with Bash and Python 3 (standard library only):

```sh
set -o pipefail
(
  python3 computations/opposite-scalar-tolerance/verify.py &&
  python3 computations/opposite-scalar-tolerance/verify-scalar-trimming.py
) | diff -u computations/opposite-scalar-tolerance/output.txt -
```

- `verify.py` enumerates original signed words on a finite rational grid and tests their scalar gcd against the least-cost rule at each prime. It checks ordinary crossed lcm and depth, the finite strict-to-actual ordering reversal, the Taylor coefficient identities and the integer Gram gap.
- `verify-scalar-trimming.py` independently checks the full gcd, direct clipping by \(\gcd(D,p^h)\), and crossed original admitted word lists. In particular it counts nonzero ordinary meets despite there being no common admitted word. The two replays use different finite grids and test different additional controls.

The physical rank integrals, Gaussian asymptotics, exact missing-rank correction and critical joint admission are analytical statements in the article. The finite replays do not simulate them or construct a physical lift norm.
