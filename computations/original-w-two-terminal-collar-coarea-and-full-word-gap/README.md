# Exact controls for the two terminal collars and the whole-word least gap

The paired AP27FA proofs are [the two terminal-collar coarea](../../research/foundations-rebuild/two-terminal-collar-coarea-on-the-same-original-output.md) and [the strict whole-word least gap](../../research/foundations-rebuild/a-full-word-least-gap-beyond-the-actual-thin-terminal-spill.md). These files contain their frozen, separate replays.

Run from this directory:

```sh
python3 verify.py | diff -u expected-output.txt -
python3 verify-full-word-gap.py | diff -u expected-output-full-word-gap.txt -
```

The first checker verifies original interval guards, conditional coarea and cross-Gram identities, the affine term and captured full-read uniqueness in exact algebra controls. The second verifies score margins, the unchanged literal output, and exact transfer and min–max arithmetic. Neither checker constructs a faithful original W form or evaluates its unknown Gram blocks. Prime-depth witness calculations in the proofs are separate from the conditional real least norms.
