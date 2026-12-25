# Exact replay: the original W joint terminal decoder and two paid tests

These checkers accompany both AP27DN articles. Use Bash and Python 3 (standard library only). From this directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-paid-image-tests.py | diff -u expected-output-paid-image-tests.txt -
```

The first script tests original row and passive coefficients, the sharp left cap and the rational joined old/strict score corners for the low-active two-terminal reader. The second tests two distinct high-active patches, the literal tensor corrections, rational margins and the exact finite conductor controls. The accepted transcripts are literal. The controls do not simulate the native joint-strip ranks, construct a physical W realization or infer a change in real least lift under the whole guard.

- [An exact native two-terminal-port decoder on the original first W row](../../research/foundations-rebuild/joint-two-terminal-port-decoder-on-original-first-w-row.md)
- [Exact paid full-image tests on two original terminal-filler patches](../../research/foundations-rebuild/paid-full-image-tests-for-two-compensated-terminal-word-patches.md)
