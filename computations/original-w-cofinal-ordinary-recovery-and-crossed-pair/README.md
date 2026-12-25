# Exact controls for the cofinal ordinary meet and one crossed pair

The paired AP27EW proofs are [the unmodified cofinal ordinary meet and normalized depth criterion](../../research/foundations-rebuild/normalized-depth-recovery-and-the-measured-cofinal-ordinary-meet.md) and [uniform joint-depth recovery with one crossed pair](../../research/foundations-rebuild/one-crossed-original-pair-and-uniform-paid-depth-recovery.md). These files contain their frozen, separate replays.

Run from this directory:

```sh
python3 verify.py | diff -u expected-output.txt -
python3 verify-crossed-pair.py | diff -u expected-output-crossed-pair.txt -
```

The corrected primary checker tests the actual endpoint identities on exact finite algebra controls, cofinal grid widths, and the guarded enlarged signed determinant including outside reversed-head cases. The companion checker tests the literal crossed-pair schedule, cofinal containment, normalized depth bound, and finite compatibility/base-change identities. Neither checker evaluates the unaugmented native slope, the unrestricted gluing sign, or a real form.
