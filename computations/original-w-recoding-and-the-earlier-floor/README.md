# Original W recoding and the earlier floor: exact replay

- [Primary: recoding between actual earlier strips charges the lower floor](../../research/foundations-rebuild/recoding-between-actual-earlier-strips-charges-the-lower-floor.md).
- [Companion: native four-mark extension and saturated neutral capture](../../research/foundations-rebuild/native-four-mark-extension-and-saturated-neutral-capture.md).

Run the two standalone CPython checks and compare their exact stdout with the saved transcripts:

~~~sh
python3 -I verify.py | diff -u expected-output.txt -
python3 -I verify-four-mark.py | diff -u expected-output-four-mark.txt -
~~~

The primary checks the original bit action, same-product inset arithmetic, the parity pairing and quotient debit. The companion checks the physical level guards, finite triangular orbit and saturation controls, the literal DJ synthesis and form-extension equations. Neither replay supplies a common finite physical word count or a numerical native Gram.
