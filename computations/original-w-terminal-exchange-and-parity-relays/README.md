# Exact controls for the terminal exchange and native parity relays

The paired AP27EU proofs are [the exact marked chart displacement](../../research/foundations-rebuild/the-exact-marked-cost-of-diagonalizing-the-original-terminal-exchange.md) and [the parity-and-relay test](../../research/foundations-rebuild/the-native-parity-and-relay-test-on-the-whole-original-terminal-source.md). These files contain the frozen, separate replays.

Run from this directory:

```sh
python3 verify.py | diff -u expected-output.txt -
python3 verify-parity-relays.py | diff -u expected-output-parity-relays.txt -
```

The first checker tests the two-fibre graph identities, the fixed stacked read, the true corridor term and the paid ambient multiplication. The second tests the original strict score guards and physical bit swap, then the ordinary versus directly fresh parity and relay comparisons on exact finite algebra controls. These controls do not evaluate native W transition entries, the unrestricted kernel sum, or a physical norm.
