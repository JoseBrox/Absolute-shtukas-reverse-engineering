# Exact controls for the bilateral EX prefix, signed excess, and cofinal read

The three papers are [the two original prefix flags](../../research/foundations-rebuild/two-original-prefix-flags-for-the-bilateral-ex-comparison.md), [the one-sided signed ordinary excess](../../research/foundations-rebuild/uniform-signed-ordinary-excess-on-the-full-original-ex-comparator.md), and [fixed-prime cofinal recovery](../../research/foundations-rebuild/cofinal-reference-with-actual-delayed-ex-strip-debits.md). Each script replays a separately frozen proof control of the same accepted family.

Run from this directory:

```sh
python3 -I verify-prefix-flags.py | diff -u expected-output-prefix-flags.txt -
python3 -I verify-signed-excess.py | diff -u expected-output-signed-excess.txt -
python3 -I verify-cofinal-reference.py | diff -u expected-output-cofinal-reference.txt -
```

The first replay checks exact half-cut order, prefix and anchor floors, and coupled credit in finite controls. The second verifies integer equation constants, projected deficits, and the signed directional floor. The third checks the actual delayed strip geometry and finite low-to-high quotient arithmetic. No replay evaluates the remaining native generic directional sign, the noneffective reference profile, or an unrestricted all-prime fresh recovery cost.
