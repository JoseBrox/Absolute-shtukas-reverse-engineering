# Preregistered test for the orientation defect of sign resets

Files for [the note](../../research/intrinsic-comparison/orientation-defect-of-sign-resets.md) and
[its replay](../check_orientation_defect_of_sign_resets.py). The preregistration, the addenda and the
original result are kept **unchanged, in French**, as they were frozen; English summaries follow.

| File | Content |
| --- | --- |
| `PREREG_SIGNRESET.md` (+ `.sha256`, `9bd953bf…`) | Frozen predictions S1–S5 (Theorems 1–3, Corollary 4, the lengths of Remark 5), test design, seed 20261229, negative control. The round is declared **not blind**: proofs were written before the freeze. |
| `PREREG_SIGNRESET_ADDENDUM_1.md` (+ `.sha256`) | Written before any output: two runs stopped for slowness; the projection part of S3 is sampled (six unimodular subsets per sign choice). |
| `PREREG_SIGNRESET_ADDENDUM_2.md` (+ `.sha256`) | Written before any output: the true cause was a pure-Python Smith routine that looped forever; Smith forms by FLINT, validated against sympy on 200 matrices. |
| `signreset_test.py` | The frozen test script, unchanged. |
| `RESULT_SIGNRESET.md`, `RESULT_SIGNRESET.json` | Original result: all predictions held (0 contradictions in 18,952 sign choices), incidents recorded as they happened. The two explicit non-primitive controls in the JSON were added after the run, as stated there. |
| `replay_output.json`, `replay_stdout.txt` | Output of `python3 computations/check_orientation_defect_of_sign_resets.py replay_output.json`. All keys shared with `RESULT_SIGNRESET.json` are identical except `neg_control`, which now records both explicit non-primitive controls computed by the script (`ctrl1`, `ctrl2`) instead of the single control of the frozen run. |

Check the frozen files with `sha256sum -c *.sha256` in this directory. The original record gives a
final run time of 9 s; rerunning the frozen script on another machine took about 38 s, and the
replay script, whose brute-force count uses compiled numpy instead of a Python set, about 10 s.
