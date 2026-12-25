# Original W active refinement and the terminal observer

One AP28I family on the same held original marked target, in an already supplied coherent physical count. The three papers are the [innovation ledger](../../research/foundations-rebuild/exact-innovation-cost-of-the-original-terminal-read.md), [capped continuity theorem](../../research/foundations-rebuild/capped-original-late-angle-under-coherent-active-refinement.md), and [literal recoding transfer](../../research/foundations-rebuild/literal-recoding-logarithmic-tail-transfer.md). The [accepted AP28H primary](inputs/accepted-ap28h-primary.md) and [accepted observer companion](inputs/accepted-ap28h-observer-companion.md) are exact replay inputs only, not additional papers. The [accepted AP28B companion](../original-w-late-angle-transport-and-observer-credit/inputs/accepted-ap28b-companion.md) is reused from the immediately preceding AP28H bundle. Do not substitute any editorially extended manuscript for one of these byte-pinned replay inputs.

Run from the root of the checked-out project. Python 3 and SymPy are needed for the innovation and recoding checkers; the capped checker uses only the standard library. The original source bytes are retrieved from the three immutable Git revisions named below, rather than from whichever versions are on the current branch.

```bash
set -eu
stage=computations/original-w-active-refinement-terminal-observer
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git show a15c06d1d6b1f96e61b7942ed9d9d34381403875:research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md > "$tmp/w.md"
git show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:research/foundations-rebuild/graded-calibration-and-transport-of-original-word-metrics.md > "$tmp/g.md"
git show d5c3f025fb923c6b76d383b6bc1ee92f759e09e9:research/foundations-rebuild/the-original-physical-recoding-versus-a-unit-word-realization.md > "$tmp/r.md"
python3 - "$stage" "$tmp" <<'PY'
import json
from pathlib import Path
import subprocess
import sys

stage, tmp = map(Path, sys.argv[1:])
paths = {k: tmp / f"{k}.md" for k in "wgr"}
paths.update(
    b=stage.parent / "original-w-late-angle-transport-and-observer-credit"
      / "inputs/accepted-ap28b-companion.md",
    h=stage / "inputs/accepted-ap28h-primary.md",
    o=stage / "inputs/accepted-ap28h-observer-companion.md",
)
for script, keys, args, expected in [
    ("verify.py", "wbhog", ["--stdin"], "expected-output.txt"),
    ("verify-capped.py", "wbhg", ["--stdin"], "expected-output-capped.txt"),
    ("verify-recoding.py", "wghr", [], "expected-output-recoding.txt"),
]:
    payload = json.dumps({k: paths[k].read_bytes().decode("utf-8") for k in keys}).encode()
    got = subprocess.run([sys.executable, "-I", "-B", str(stage / script), *args],
                         input=payload, capture_output=True, check=True)
    if got.stderr or got.stdout != (stage / expected).read_bytes():
        raise SystemExit(f"Unexpected replay output: {script}\n{got.stderr.decode()}")
    print(got.stdout.decode(), end="")
PY
```

The checkers verify exact signed, rank-strip and numerical identities. Their finite examples do not construct a faithful Gaussian refinement, evaluate a native cross cosine, supply an uncapped bound in an arbitrary earlier count, or treat a formal covariance as actual.
