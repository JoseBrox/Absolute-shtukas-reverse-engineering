# AP28E: protected original counted least lifts and marked obstructions

Three exact replays on the same protected source family. The counted upper uses a supplied fixed earlier-frame realization; the full coefficient tensor results additionally require the original complete tags to be isometric copies of one common held product. These check arithmetic coefficients, finite certificates and actual input hashes, not the existence of those real metrics or a strict gap between the actual pair and simultaneous minima.

- [Primary proof](../../research/foundations-rebuild/counted-same-output-bound-on-the-protected-original-sector.md), [verifier](verify.py), [expected output](expected-output.txt).
- [Hostile companion](../../research/foundations-rebuild/protected-last-minus-observation-and-formal-least-lift-obstruction.md), [verifier](verify-protected-obstruction.py), [expected output](expected-output-protected-obstruction.txt).
- [Full-copy count addendum](../../research/foundations-rebuild/full-held-coefficient-tensor-comparison-addendum.md), [verifier](verify-full-copy-tensor.py), [expected output](expected-output-full-copy-tensor.txt).
- Exact inputs: [immutable W](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), [AP28B companion edition](../../research/foundations-rebuild/section-with-two-silent-earlier-corridors.md), and [previously accepted DJ primary exact bytes, replay input only](inputs/accepted-dj-primary.md). The last file is an exact replay fixture, not a new paper or the public editorial DJ edition.

From this directory in Bash in a dependency-complete checkout, with the old W commit available:

```bash
ROOT="$(git rev-parse --show-toplevel)"
B="$ROOT/research/foundations-rebuild/section-with-two-silent-earlier-corridors.md"
python3 -I verify.py
python3 -I verify-protected-obstruction.py <(git -C "$ROOT" show a15c06d1d6b1f96e61b7942ed9d9d34381403875:research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md) <(head -c 13691 "$B") inputs/accepted-dj-primary.md
python3 -I verify-full-copy-tensor.py
```

The first 13,691 bytes of the AP28B companion edition are the full accepted scientific prefix; use those exact bytes, not its later editorial suffix. The companion verifier checks the immutable W, AP28B prefix and exact 20,616-byte DJ input by SHA-256. It also supports `--stdin` with UTF-8 fields `w`, `b`, `dj`. Compare each stdout with its expected transcript (330, 442 and 150 bytes respectively); each exits 0 with empty stderr. All three are Python standard-library exact replays and make no repository changes.
