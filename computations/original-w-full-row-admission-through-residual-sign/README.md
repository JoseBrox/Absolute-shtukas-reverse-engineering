# Exact replay: original W full-row admission and ambiguity through residual sign

These checkers accompany both AP27DJ articles. Use Bash and Python 3 (standard library only). From this directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-unscaled-ambiguity.py | diff -u expected-output-unscaled-ambiguity.txt -
```

The first script tests the six literal coefficient columns, mixed-frame membership, direct modular image versus the exact signed gate, full reconstructions and the three residual-phase fixtures. The second enumerates original-column homogeneous lifts in a noncommuting split-frame control and checks their joint unscaled change and rational guard margins. Its base output is already admitted at both signs. The accepted transcripts are literal. The controls do not establish the physical AV crossing, construct a W realization or measure a real norm.

- [Full original three-row admission through zero residual](../../research/foundations-rebuild/full-native-three-row-admission-through-zero-residual.md)
- [Negative residual changes the forced unscaled slots of one fixed full W output](../../research/foundations-rebuild/negative-residual-full-row-unscaled-ambiguity.md)
