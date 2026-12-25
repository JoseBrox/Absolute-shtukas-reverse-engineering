# Exact controls for the marked root index and native return

From the repository root with Python 3 (standard library only):

```sh
python3 -I -B computations/original-w-marked-diagonal-and-physical-return/verify.py | diff -u computations/original-w-marked-diagonal-and-physical-return/expected-output.txt -
python3 -I -B computations/original-w-marked-diagonal-and-physical-return/verify-return.py | diff -u computations/original-w-marked-diagonal-and-physical-return/expected-output-return.txt -
```

The main replay checks exact finite relative root floors, carried telescopes and determinantal divisors. The companion replay checks the involution equations, joint read and a finite conditioned image. Neither computes a native W valuation or a moving-source bound.

- [Main article: the actual marked overlap floor](../../research/foundations-rebuild/marked-diagonal-root-index-and-one-source-telescope.md#2-capped-relative-root-index-and-the-finite-smith-form)
- [Companion: the retained native successor reads](../../research/foundations-rebuild/one-physical-involution-return-for-the-native-successor-strips.md#2-exact-reduction-of-one-conditioned-successor-strip-with-both-old-sides)
