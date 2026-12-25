# Original W joint diagonal trace and opposite floor: exact replay

The primary verifier checks the finite incidence diagnostic for the separate-flag shortcut and its first/higher-depth behavior. The companion verifier checks the exact two-row shears, zero-arm and box-deficit identities, and ambient window polar floor on separate finite fixtures. Those fixtures do not realize W, prove a perfect pairing on physical words, or evaluate a weighted sum of native carry.

From this directory, in Bash:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-opposite-floor.py | diff -u expected-output-opposite-floor.txt -
```

Both scripts use only Python's standard library.

- [Joint primitive diagonal trace](../../research/foundations-rebuild/primitive-joint-diagonal-trace-and-separate-flag-amplification.md)
- [Native single-box deficit and opposite floor](../../research/foundations-rebuild/native-single-box-deficit-and-the-exact-opposite-floor.md)
