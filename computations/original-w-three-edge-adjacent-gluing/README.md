# AP27FZ: two adjacent original W gluings can fail to glue three edges

- [Primary proof: four genuine W readings with positive neighboring overlaps](../../research/foundations-rebuild/three-genuine-overlapping-w-edges-do-not-glue.md), [exact checker](verify.py), [expected output](expected-output.txt).
- [Companion proof: four unchanged EX readings and exact alternating-zigzag test](../../research/foundations-rebuild/adjacent-unions-can-fail-on-three-original-marked-edges.md), [exact checker](verify-fixed-roster.py), [expected output](expected-output-fixed-roster.txt).
- [Original W §1: marked score array and each reading's left compensation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles); [AV §2: separated native first-three crossing](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/raw-crossing-ranks-on-separated-original-score-bands.md#2-at-any-fixed-positive-gap-the-local-rank-is-at-least-quadratic-in-the-widths).

From this directory, both commands use only the Python standard library and take no arguments:

```bash
python3 -I verify.py
python3 -I verify-fixed-roster.py
```

Compare stdout with the corresponding expected output (345 and 231 bytes); both commands exit zero with no stderr. The exact replays verify endpoint inequalities, literal marked-row computations, and in the companion illustrative finite-field affine fibers and their neutral quotients. The native positive projection comes from the actual original AV/EN/EX probe and is not simulated in either checker. In the primary, positive overlap is not removed; in the fixed-stock companion, the first two-edge union has empty mixed head. The narrow regular EX/FV roster has an exact test, not a certified strict failure. No real metric or unrestricted result is claimed.
