# Exact replay: original W mixed locations and the single all-depth correction

These three checkers accompany the two AP27DP articles and their same-family signed-correction addendum. Use Bash and Python 3 (standard library only). From this directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-sparse-transport.py | diff -u expected-output-sparse-transport.txt -
python3 verify-all-depth-correction.py | diff -u expected-output-all-depth-correction.txt -
```

The first script tests original full tensor identities, guarded rational bounds, the paid aggregate and simultaneous physical parity controls. The second tests sparse literal transport and its restricted coefficient-only flow conditions. The addendum script verifies the two signed anchor differences, primitive ambient error and reduction of the identical ordinary map. All expected outputs are the literal accepted transcripts. These controls do not construct the native score geometry or a physical norm, assert admission of the primitive error itself, or show a general least-lift change.

- [Actual mixed-location compensation on the fixed late W fiber](../../research/foundations-rebuild/actual-mixed-location-compensation-and-the-late-fiber.md)
- [Uniform integral transport of actual mixed-location contrasts](../../research/foundations-rebuild/uniform-integral-transport-of-actual-mixed-location-contrasts.md)
- [One unchanged ordinary correction for all prime depths](../../research/foundations-rebuild/one-ordinary-correction-for-all-prime-depths.md)
