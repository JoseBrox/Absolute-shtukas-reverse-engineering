# Original W moving terminal overlap and two-collar recovery: exact replay

- [Primary: one crossed pair compresses the actual moving-terminal family](../../research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md).
- [Companion: exact joint overlap carry and signed two-collar index](../../research/foundations-rebuild/exact-joint-overlap-carry-and-signed-two-collar-index.md).

Run the standalone checks from this directory and compare their exact stdout:

~~~sh
python3 -I verify.py | diff -u expected-output.txt -
python3 -I verify-joint-overlap.py | diff -u expected-output-joint-overlap.txt -
~~~

The primary checks the original interval and root guards, the DJ rows, the guarded signed determinant and finite depth-carry identities. The companion checks the exact heterogeneous overlap floors, coefficient matrix and shared collar bound. Neither script supplies an inherited real form or a new finite physical carrier.
