# AP28A: exact original fixed-roster interval [173,178]

Three exact checks for one release unit. The ordinary lower 173 uses 2, 7 and 2221 on an unsaturated quotient. The nested Hall check shows the prior 179 permissions cannot simply be pruned. The paid 178 witness exchanges pair permissions 73 and 111 for 75, keeps both triple rows and the exact marked clip, and checks a different original unscaled pair reserve in the same whole price comparison.

- [Arithmetic lower proof](../../research/foundations-rebuild/support-lower-173-via-unsaturated-quotient.md), [verifier](verify-lower.py), [31 split certificates](lower-rank-splits.json), [expected output](expected-output-lower.txt).
- [Nested-mask proof](../../research/foundations-rebuild/fu-pair-permissions-are-inclusion-minimal.md), [verifier](verify-hall.py), [46 pair obstructions](hall-span-certificate.json), [expected output](expected-output-hall.txt).
- [Paid upper proof](../../research/foundations-rebuild/different-pure-reserve-and-paid-178-name-unit.md), [verifier](verify-upper.py), [actual signed coefficient literal](coefficients.txt), [expected output](expected-output-upper.txt).
- Exact earlier inputs: [FO rank verifier](../../computations/original-paid-roster-overlap/verify.py), [FO ordinary masks](../../computations/original-paid-roster-overlap/verify-ordinary-overlap.py), [FL verifier](../../computations/original-all-prime-name-reallocation/verify.py), [FM coefficient literal](../../computations/original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt), [FU lower verifier](../../computations/original-paid-roster-support-gap/verify-lower.py), [FU lower split certificate](../../computations/original-paid-roster-support-gap/lower-rank-splits.json), [FU 179 literal](../../computations/original-paid-roster-support-gap/coefficients.txt), [immutable original stock](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js).

From this directory in Bash, with the historical immutable stock object in the same clone:

```bash
ROOT="$(git rev-parse --show-toplevel)"
FO="$ROOT/computations/original-paid-roster-overlap/verify.py"
FO_ORDINARY="$ROOT/computations/original-paid-roster-overlap/verify-ordinary-overlap.py"
FL="$ROOT/computations/original-all-prime-name-reallocation/verify.py"
FM="$ROOT/computations/original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt"
FU_CHECK="$ROOT/computations/original-paid-roster-support-gap/verify-lower.py"
FU_CERT="$ROOT/computations/original-paid-roster-support-gap/lower-rank-splits.json"
FU_LITERAL="$ROOT/computations/original-paid-roster-support-gap/coefficients.txt"
python3 -I verify-lower.py <(git -C "$ROOT" show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js) "$FO" "$FL" "$FM" "$FU_CHECK" "$FU_CERT" lower-rank-splits.json
python3 -I verify-hall.py <(git -C "$ROOT" show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js) "$FO_ORDINARY" "$FU_LITERAL" hall-span-certificate.json
python3 -I verify-upper.py <(git -C "$ROOT" show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js) "$FO_ORDINARY" "$FU_LITERAL" coefficients.txt
```

Compare stdout to the exact expected outputs, respectively: 825 bytes (lower), 359 bytes (Hall), 795 bytes (upper), each with zero exit and no stderr. The lower also accepts `--stdin` using one JSON object with UTF-8 fields `stock`, `fo`, `fl`, `fm`, `fu_checker`, `fu_certificate`, and `certificate`. These standard-library replays verify exact supplied data, not a search, and change no repository files.
