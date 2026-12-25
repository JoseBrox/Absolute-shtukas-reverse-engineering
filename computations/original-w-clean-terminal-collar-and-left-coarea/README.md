# Original W clean terminal collar and left coarea

These Python 3 standard-library checkers accompany [the counted Schur test](../../research/foundations-rebuild/counted-schur-test-after-the-original-clean-terminal-collar.md) and [the left-quotient comparison](../../research/foundations-rebuild/removing-the-left-count-from-the-original-terminal-coarea.md). Run both from this directory:

```bash
set -eo pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-left-coarea.py | diff -u expected-output-left-coarea.txt -
```

The first checks exact score guards, the four-block Schur test and the primitive-unit minor volume calculation in algebraic fixtures. The second checks the literal linked transfers and word score order, tensor quotient and vertical-kernel spectral identities. Neither reproduces a physical W realization, a native crossing rank or an actual spectrum. The native earlier-mask obstruction and the conditional real test in the first article are distinct; the second retains the original unit terminal coordinate of a different target.
