# CP-T03 checker audit: assertion sensitivity and integer exactness

This is supporting verification for the original CP-T03 diagnostic checker, not a proof of the mathematical results it samples. The mutation and helper-probe design was contributed by [Xavier Callens (@xaviercallens)](https://github.com/xaviercallens) in [PR #76](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/76), under CC BY 4.0. The independent replays and additional controls below are from the Euler maintenance team. We did not import or execute the contributor's runner scripts.

## Pinned baseline

We independently replayed the reviewed [original checker](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36f08e18d58abf6c757b48dc1f4ed4e911f7948b/computations/CP-T03/check.js) (blob `0935298812f95424d2de3211532bff439eba15a7`). All 16 counters matched the committed [baseline](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36f08e18d58abf6c757b48dc1f4ed4e911f7948b/computations/CP-T03/output.json) by exact key and numeric type. The original source is unchanged in this integration. To reproduce the baseline in this repository, run `node computations/CP-T03/check.js` and compare the emitted object with `computations/CP-T03/output.json`.

## What the chosen edits establish

Replaying Callens's 16 selected single edits with an independent harness gave 15 failures at the specific expected assertions. The sampling edit, which reduces each of the two larger-modulus branches from 3,200 to 3,100 triples, instead changes the transcript: monicity and grading counts each fall by 200, precision by 900, and trace by 3,600. This measures sensitivity to those edits only; some edits change an expected value rather than the implementation being checked.

There is a useful negative control. Substituting 3,200 copies of the zero triple for the sample in each larger-modulus branch leaves all counters and assertions unchanged. The transcript detects that fewer samples were processed, but does not certify their diversity or coverage.

The contributed runner is not used as a CI gate. Such a gate should distinguish the expected assertion text from process or parsing errors, fail on skipped and surviving edits, count only applied edits, and not require a fixed CPU affinity.

## Number arithmetic: fixed input only

The maximum magnitude at the instrumented modular and vector-helper arguments/results was 173,980,815. It is not a bound for every Number intermediate. For example, the inline root-depth product `G*v` reaches 30,517,500,000, still below `2^35` and safely below the maximum exact binary64 integer `2^53 - 1`. On the pinned run, independent guards checked 54,715,526 integer values, compared 2,723,839 intended integer divisions with exact BigInt arithmetic, and matched 315 ceiling and 11,160 floor decisions. The arithmetic result at those integer decisions was unchanged, as were all counters. This does not claim that intermediate rational quotients such as one third are themselves exactly represented, or apply the tested bounds to other input ranges.

These are checks of assertion discrimination and numerical implementation on one pinned run. They do not prove sample coverage, rule out a common error in the formula and checker, or extend to other CP checkers.
