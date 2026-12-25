# Original entry-11 joint length and coupling: exact replay

These two standard-library Python checkers use the exact signed coefficients from the original entry-11 EL quotient. The first checks native row elimination, the formal zero-coupling coefficient, and rational sign brackets for the physical word-only form. The second separately checks optional/observer slack conventions, exact jets, and the original 64-coordinate switch. This does not rebuild the stock or infer a new arithmetic gate.

From this directory, in Bash:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-charged-slacks.py | diff -u expected-output-charged-slacks.txt -
```

Allow at least two minutes for the weighted-slack exact checker. Both checkers use no external packages or file inputs.

- [Word-only proof](../../research/foundations-rebuild/joint-length-and-coupling-crossover-on-the-original-entry11-word-count.md)
- [Charged-slack companion](../../research/foundations-rebuild/uniform-charged-slack-crossover-on-the-original-entry11-switch.md)
