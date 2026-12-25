# Original W: neutral common-source credit and a compatible terminal collar

The [primary study](../../research/foundations-rebuild/the-neutral-common-source-credit-on-one-original-endpoint.md) identifies the neutral source credit on one covered head with a single positive terminal band, without deciding its remaining same-band kernel sum. The [companion](../../research/foundations-rebuild/nested-original-terminal-retractions-and-the-remaining-collar.md) identifies the collar image only for compatible dominating-source lifts, gives the separate strictly nested counterexample, and verifies a genuine quiet-collar sufficient condition. These checkers test rational guards, exact original coefficient identities and finite paid controls. They do not measure unrestricted mixed image ranks or construct a common real form.

Run with Python 3 and its standard library from this computation directory:

```bash
set -o pipefail
python3 verify.py | diff -u expected-output.txt -
python3 verify-terminal-collar.py | diff -u expected-output-terminal-collar.txt -
```

The checkers and expected stdout files are byte-identical to the accepted originals. No external files or third-party packages are needed.
