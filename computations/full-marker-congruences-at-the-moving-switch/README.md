# Exact replay: full-marker congruences at the moving switch

This standard-library Python 3 replay accompanies [Endpoint and common-source congruences for the full original marker](../../research/foundations-rebuild/full-marker-congruences-at-the-original-moving-switch.md). From this directory run:

```sh
python3 verify.py | diff -u output.txt -
```

No external input is required. The exact calculations check the cutoff gaps \(d/16\) and \(17d/16\), the marked \(P(v)/Q(v)\) tests, 730 coefficient checks on 73 primitive marker triples, and modular reachability on 272,290 target residues in 1,168 prime-depth cases. The final line is `exact endpoint and common full-marker congruences: PASS`.

The proof supplies the original mixed-frame score cuts, the contraction on arbitrary admitted source terms, and the fixed primitive physical carrier. The replay verifies finite coefficient and residue tests; it does not realize the continuous carrier or compute a real least-volume comparison. The common residue test is distinct from reducing the ordinary common-target intersection.
