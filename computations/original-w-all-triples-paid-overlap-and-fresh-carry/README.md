# Exact replay: all-triples paid overlap and ordinary-to-fresh carry

These checkers accompany both AP27DO articles. Use Bash and Python 3 (standard library only). From this directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-two-sided-overlap.py | diff -u expected-output-two-sided-overlap.txt -
```

The first script tests split kernels, a common-band adjustment and the exact ordinary-to-fresh carry sequence on finite algebraic controls. The second tests paid preimage carrying without modular division, the overlap quotient and exact rational endpoint margins in the four-selector and transparent configurations. The accepted transcripts are literal. The controls do not establish nonzero coincidence for the original W receiver or show that four readings are necessary.

- [A split-kernel test for four genuine compensated readings](../../research/foundations-rebuild/split-kernel-obstruction-at-four-original-selectors.md)
- [The exact two-sided overlap obstruction after all native triple tests](../../research/foundations-rebuild/the-two-sided-paid-overlap-quotient-after-all-triples.md)
