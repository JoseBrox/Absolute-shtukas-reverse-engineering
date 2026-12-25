# Original W recoding: native top-r budget and harmonic occurrence obstruction

The two articles are the [native top-r and unit-basis argument](../../research/foundations-rebuild/native-top-r-recoding-bill-and-unit-basis-obstruction.md) and the [fixed harmonic product comparison](../../research/foundations-rebuild/harmonic-occurrence-products-and-the-held-recoding-tail.md). The [accepted AP28I literal-recoding addendum](inputs/accepted-ap28i-recoding-addendum.md), [accepted AP28H main proof](../original-w-active-refinement-terminal-observer/inputs/accepted-ap28h-primary.md) and [accepted AP28B companion](../original-w-late-angle-transport-and-observer-credit/inputs/accepted-ap28b-companion.md) are exact replay inputs, not new papers. The latter two remain in the preceding staged computation bundles. Do not feed article variants with appended editorial text into either exact checker.

Run from the root of the checked-out project. Python 3 and SymPy are needed for the primary checker; the harmonic checker uses only the standard library. The other replay operands are retrieved from their original immutable Git revisions.

```bash
set -eu
stage=computations/original-w-native-recoding-tail
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git show a15c06d1d6b1f96e61b7942ed9d9d34381403875:research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md > "$tmp/w.md"
git show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:research/foundations-rebuild/graded-calibration-and-transport-of-original-word-metrics.md > "$tmp/g.md"
git show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:research/intrinsic-comparison/one-filtration-and-three-bit-changes.md > "$tmp/a.md"
git show d5c3f025fb923c6b76d383b6bc1ee92f759e09e9:research/foundations-rebuild/the-original-physical-recoding-versus-a-unit-word-realization.md > "$tmp/r.md"
git show e6446a668833882097dcb84ba7ac63ac50c7392a:research/foundations-rebuild/one-crossed-pair-compresses-the-actual-moving-terminal-family.md > "$tmp/x.md"
python3 - "$stage" "$tmp" <<'PY'
import json
from pathlib import Path
import subprocess
import sys

stage, tmp = map(Path, sys.argv[1:])
paths = {k: tmp / f"{k}.md" for k in "wgarx"}
paths.update(
    b=stage.parent / "original-w-late-angle-transport-and-observer-credit"
      / "inputs/accepted-ap28b-companion.md",
    h=stage.parent / "original-w-active-refinement-terminal-observer"
      / "inputs/accepted-ap28h-primary.md",
    i=stage / "inputs/accepted-ap28i-recoding-addendum.md",
)
for script, keys, expected in [
    ("verify.py", "wgrbhix", "expected-output.txt"),
    ("verify-harmonic.py", "wahri", "expected-output-harmonic.txt"),
]:
    payload = json.dumps({k: paths[k].read_bytes().decode("utf-8") for k in keys}).encode()
    got = subprocess.run([sys.executable, "-I", "-B", str(stage / script)],
                         input=payload, capture_output=True, check=True)
    if got.stderr or got.stdout != (stage / expected).read_bytes():
        raise SystemExit(f"Unexpected replay output: {script}\n{got.stderr.decode()}")
    print(got.stdout.decode(), end="")
PY
```

The checkers verify exact signed, rank, harmonic matching and numerical identities. Their controls do not model a faithful coherent Gaussian refinement, evaluate a native cross cosine, or reinterpret unprescribed new unit bases as permission to alter an existing measured form.
