# AP27FU: certified fixed-roster support interval [167,179]

This is one release unit with three independent exact checks. The lower is an ordinary finite-prime obstruction at 2, 7 and 2221. The middle check shows that the old 180 permissions cannot be pruned while staying inside those masks. The concrete jointly paid 179 witness instead changes the mask in the pair by removing 265 and 442 and adding 305. The two triple coefficient blocks and the exact original clip stay unchanged.

- [Three-prime lower proof](../../research/foundations-rebuild/three-prime-support-lower-167.md), [verifier](verify-lower.py), [split certificate](lower-rank-splits.json), [expected output](expected-output-lower.txt).
- [Inclusion-minimality proof](../../research/foundations-rebuild/fr-support-inclusion-minimality.md), [verifier](verify-hall.py), [obstruction certificate](hall-span-certificate.json), [expected output](expected-output-hall.txt).
- [Paid upper proof](../../research/foundations-rebuild/single-exchange-paid-ordinary-unit.md), [verifier](verify-upper.py), [actual signed coefficient literal](coefficients.txt), [expected output](expected-output-upper.txt).
- Exact earlier inputs: [FO rank verifier](../../computations/original-paid-roster-overlap/verify.py), [FO ordinary masks](../../computations/original-paid-roster-overlap/verify-ordinary-overlap.py), [FL verifier](../../computations/original-all-prime-name-reallocation/verify.py), [FM coefficient literal](../../computations/original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt), [FR coefficient literal](../../computations/original-paid-unit-on-the-180-permissions/coefficients.txt), [immutable original stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js).

From this directory in Bash, with the historical immutable stock object in the same clone:

```bash
ROOT="$(git rev-parse --show-toplevel)"
FO="$ROOT/computations/original-paid-roster-overlap/verify.py"
FO_ORDINARY="$ROOT/computations/original-paid-roster-overlap/verify-ordinary-overlap.py"
FL="$ROOT/computations/original-all-prime-name-reallocation/verify.py"
FM="$ROOT/computations/original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt"
FR="$ROOT/computations/original-paid-unit-on-the-180-permissions/coefficients.txt"
python3 -I verify-lower.py "$ROOT" "$FO" "$FL" "$FM" lower-rank-splits.json
python3 -I verify-hall.py <(git -C "$ROOT" show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js) "$FO_ORDINARY" "$FR" hall-span-certificate.json
python3 -I verify-upper.py <(git -C "$ROOT" show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js) "$FO_ORDINARY" "$FR" coefficients.txt
```

Compare stdout with the corresponding exact transcript. Byte counts: lower 1366, nested-mask Hall 526, paid upper 770. All exit codes are zero and stderr is empty. The lower checker also supports a single JSON object via `--stdin` with exact UTF-8 fields `stock`, `fo`, `fl`, `fm`, and `certificate`. These are exact checks without optimization; none explores new masks or changes a repository file.
