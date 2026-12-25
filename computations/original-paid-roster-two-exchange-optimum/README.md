# Original paid roster: exact optimum by two-exchange capacity

The [same-cohort lower-177 proof](../../research/foundations-rebuild/name-charges-and-one-exchange-lower-177.md) is preserved byte for byte as the historically verified first pass. The [canonical exact-178 supplement](../../research/foundations-rebuild/two-exchange-capacity-exact-fixed-roster-178.md) closes its gap without changing the original roster, raw target or literal clipped rows. The [unchanged AP28A paid witness](../../research/foundations-rebuild/different-pure-reserve-and-paid-178-name-unit.md) attains 45/76/57. The ordinary and paid minima are therefore both **178 on this fixed roster**, without a claim about unrestricted moving overlaps.

## Replay

From repository root, with the original stock Git object and the exact earlier FO/FL/FM computation inputs in the checkout:

```sh
python3 computations/original-paid-roster-two-exchange-optimum/replay.py
python3 computations/original-paid-roster-two-exchange-optimum/replay.py --mode audit
```

The first command requires Python 3.10+ and only the standard library. It checks the preserved 902-byte lower transcript, then the 535-byte transcript of the 1,214-profile cover. The second runs the independently developed broader 1,370-profile exact audit and checks its 351-byte transcript; **only this audit needs NumPy**, for bounded signed-integer modular rank operations. Use `--mode all` for all three checks, or `--root /path/to/checkout` to choose another checkout. The runner reads the exact bytes, loads the fixed stock with `git show`, sends the checked UTF-8 data to each verifier over stdin, and compares return code, empty stderr, and exact stdout with the saved transcript. It does not update the checkout, refs, files, or dependencies.

The [canonical checker](verify.py), [two-positive path certificate](certificate.json), and [canonical transcript](expected-output.txt) use one shared [conditional-closure module](profile-closures.py) and [literal data](profile-closures.json). The paired [independent proof](independent-proof.md), [its checker](verify-overcover.py), and [its transcript](expected-output-overcover.txt) give a more conservative covering route and use the same two closure inputs without another copy. This is reciprocal evidence for the same statement, not a third manuscript article or a separate result family. The optimizer was used only to discover candidate score vectors and Hall witnesses; neither replay executes it.

The original fixed stock is `d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js`. The [preserved lower replay](../original-paid-roster-one-exchange-lower/README.md) records the exact earlier dependencies; the derived inputs come from [FO](../original-paid-roster-overlap/verify.py), [FL](../original-all-prime-name-reallocation/verify.py), and the [actual FM coefficient file](../original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt).
