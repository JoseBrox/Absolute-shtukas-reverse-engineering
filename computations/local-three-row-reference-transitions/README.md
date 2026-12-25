# Local reference transitions on three original W rows

These Python 3 standard-library checkers accompany *Local reference transitions on the full original W three rows* and *A regional pair chain with a disconnected live gap*. Run both from this directory:

```bash
set -eo pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-disconnected-gap.py | diff -u expected-output-disconnected-gap.txt -
```

The first checks exact finite marked coefficient laws, interval masks, ordinary and fresh tests, and paid representative transitions. The second checks the regional cell/edge graph, exact three-row coefficients and prescribed named repair at prime powers. Neither computes the native AV crossing rank or builds a finite physical realization of the W table. The first-3 failure of the given pair representative is distinct from true output loss at depth 9 on the same detected direction.
