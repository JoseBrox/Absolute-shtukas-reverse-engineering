# AP28H: fixed inherited late-angle transport and the native earlier observer

- [Fixed-active length transport](../../research/foundations-rebuild/fixed-active-transport-for-the-original-late-angle.md), [exact standard-library verifier](verify.py), [370-byte expected output](expected-output.txt).
- [Native full-late observer credit](../../research/foundations-rebuild/native-observer-credit-on-the-full-late-angle.md), [observer verifier](verify-observer.py), [229-byte expected output](expected-output-observer.txt).
- Exact primary operands: [Original W §1: unchanged marking and its compensating profiles](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), [accepted AP28B companion](inputs/accepted-ap28b-companion.md), [accepted AP28E primary](inputs/accepted-ap28e-primary.md). The last two are byte-frozen inputs only, not additional AP28H papers. Do not substitute their in-edition Markdown or a regenerated TeX edition.

From this directory in Bash, with the original W revision in the same clone:

```bash
ROOT="$(git rev-parse --show-toplevel)"
python3 -I verify.py \
  <(git -C "$ROOT" show a15c06d1d6b1f96e61b7942ed9d9d34381403875:research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) \
  inputs/accepted-ap28b-companion.md inputs/accepted-ap28e-primary.md
python3 -I verify-observer.py
```

The first verifier alternatively takes `--stdin` with one JSON object whose `w`, `b`, `e` fields contain the exact respective UTF-8 texts. The observer verifier takes no arguments and requires SymPy 1.14.0. Compare stdout to the exact 370 and 229 byte transcripts; both commands exit 0 with no stderr.

The exact controls check immutable inputs, genuine affine endpoint guards, signed rows and finite determinant identities. The actual nonzero paid earlier read is from AP28B, not the fixtures. Fixed-active angle repetition assumes transport of the same physical count on the actual common tagged sum and its inherited exterior product. The separate observer result retains the same full late target and improves its determinant allowance. Neither verifier constructs a canonical W metric, simulates native real-angle rank, or settles an arbitrary active refinement.
