# AP27FR: an exact jointly paid integral graph on 180 original permissions

This is the new independent 16,350-byte literal, not the older unavailable preliminary candidate. The two checkers use the exact same FO masks, frozen original 512-name allocation, and pinned stock. The first checks the signed relative units, actual set of changed names, fixed clip and both same-name reserves; the second independently verifies the stronger original pure selectors and full/allowed offer Grams.

- [Main proof](../../research/foundations-rebuild/independent-literal-paid-unit-on-the-180-original-permissions.md)
- [Original-offer reserve companion](../../research/foundations-rebuild/original-offer-reserves-applied-to-the-independent-paid-unit.md)
- [New exact coefficients](coefficients.txt)
- [Main verifier](verify.py) and [expected output](expected-output.txt)
- [Reserve verifier](verify-reserves.py) and [expected output](expected-output-reserves.txt)
- [Prior FO verifier supplying the literal masks and role strings](../original-paid-roster-overlap/verify-ordinary-overlap.py)
- [Immutable original stock verifier](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/computations/three-original-pattern-blocks/verify.js)

From this directory, in Bash, using a clone with the historical stock object:

```bash
ROOT="$(git rev-parse --show-toplevel)"
FO="$ROOT/computations/original-paid-roster-overlap/verify-ordinary-overlap.py"
python3 -I verify.py <(git -C "$ROOT" show d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e:computations/three-original-pattern-blocks/verify.js) "$FO" coefficients.txt
python3 -I verify-reserves.py "$ROOT" "$FO"
```

Compare stdout to the two exact expected outputs, respectively. Their verified sizes are 985 and 724 bytes; both commands must exit 0 with empty stderr. Both use only the Python standard library. The historical stock must match the pinned commit and byte hash; the prior FO verifier is parsed as literal metadata, never executed by either command. No solver and no rate-derived surrogate is used.
