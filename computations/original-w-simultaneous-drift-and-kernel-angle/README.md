# AP27FV: original simultaneous drift chamber and conditional angle floor

- [Primary proof: exact simultaneous cutoff chamber](../../research/foundations-rebuild/exact-zero-loss-drift-chamber-for-simultaneous-original-w-cuts.md), [exact checker](verify.py), [expected output](expected-output.txt).
- [Companion proof: literal outer retraction and conditional floor](../../research/foundations-rebuild/fixed-outer-retraction-and-conditional-kernel-angle-floor.md), [replay](verify-retraction.py), [expected output](expected-output-retraction.txt).
- [Immutable original W source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles).

From this directory in Bash with the original W revision in the same clone:

```bash
ROOT="$(git rev-parse --show-toplevel)"
python3 -I verify.py
python3 -I verify-retraction.py <(git -C "$ROOT" show a15c06d1d6b1f96e61b7942ed9d9d34381403875:research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md)
```

Compare stdout with the corresponding expected output (525 bytes for the primary, 464 for the retraction); both exit 0 with empty stderr. The companion command uses the optional immutable W argument and verifies its exact byte hash. Both are standard-library exact replays. The primary certifies finite-length full-width scalar cutoff controls. The companion certifies literal contraction coefficients and an unscored finite calibration, not a scored covariance, actual physical realization or measured kernel angle. Its numerical angle is conditional on one supplied faithful product-count realization. No word-length-uniform result or independent pair lifts are claimed.
