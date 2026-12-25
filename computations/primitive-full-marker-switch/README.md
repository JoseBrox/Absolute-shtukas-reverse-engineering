# Primitive full-marker lifts at a moving switch

Run with Python 3 (standard library only; verified with 3.12.16):

```sh
python3 verify.py
```

Compare stdout to [`output.txt`](output.txt). The replay uses exact rational arithmetic for the central score margins and integer arithmetic for the full marker identities and residue tests. It checks 13 primitive full markers, 260 prime-depth cases and 257,842 residues. It verifies both the necessary scalar reader constraint on the full target and the ordinary nuisance word that attains the full target residue whenever the constraint holds.

The original moving curve, the physical score bands and the ordinary marked-source collapse are inputs justified in [the proof](../../research/foundations-rebuild/primitive-full-marker-lifts-at-a-moving-switch.md) and its [moving-cutoff predecessor](../../research/foundations-rebuild/common-lifts-under-moving-original-spectator-cutoffs.md). The replay does not give a new finite realization of the continuous W paths, a computation of their full ordinary ranks, or a real least-volume estimate.
