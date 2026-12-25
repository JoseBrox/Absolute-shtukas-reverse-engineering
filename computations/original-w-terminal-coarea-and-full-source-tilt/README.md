# Exact checks for the original W terminal coarea and full-source tilt

These two standard-library replays are algebraic checks, not a reconstruction of a common finite physical W model or an evaluation of a native angle. The primary tests the effective terminal packet, the physical endpoint identity and the literal coefficient transfer. The companion tests the complete-word conditional normal, the separate target-graph tilt and the finite same-residue proportionality criterion.

From this directory run:

```sh
python3 verify.py | diff -u expected-output.txt -
python3 verify-full-source-tilt.py | diff -u expected-output-full-source-tilt.txt -
```

Proofs: [terminal coarea along the original many-head prefix](../../research/foundations-rebuild/terminal-coarea-along-the-original-many-head-prefix.md) and [exact full-source normal and target tilt](../../research/foundations-rebuild/exact-full-source-normal-and-target-tilt-on-the-marked-prefix.md).
