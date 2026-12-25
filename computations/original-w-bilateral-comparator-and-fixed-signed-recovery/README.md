# Exact controls for the bilateral comparator and fixed signed recovery

The paired AP27FG papers are [the four actual tests and fixed signed recovery](../../research/foundations-rebuild/four-original-tests-and-two-fixed-signed-recovery-costs.md) and [the two directional comparisons](../../research/foundations-rebuild/bilateral-five-edge-comparator-and-directional-native-debits.md). Each script is the corresponding frozen exact replay.

Run from this directory:

```sh
python3 verify.py | diff -u expected-output.txt -
python3 verify-directional-debits.py | diff -u expected-output-directional-debits.txt -
```

The first replay checks the original interval orientation and degeneracy, the exact signed side constants, and carried quotient-floor identities. The second checks the exact collar arithmetic, directional witness quotients, nonnested ambient floors and paid-layer injection. The replays do not measure native score-table ranks, a strict discrepancy or a uniform finite conductor. The all-prime weighted bound concerns recovery of the comparator, not the sum of geometric errors.
