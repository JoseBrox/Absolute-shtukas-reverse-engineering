# Original paid roster: common name charges and the one-exchange lower

The [AP28F proof](../../research/foundations-rebuild/name-charges-and-one-exchange-lower-177.md) forces at least 44, 76 and 57 moved names in the three exact original blocks, hence 177, retaining the literal three clipped rows. The [existing AP28A paid unit](../../research/foundations-rebuild/different-pure-reserve-and-paid-178-name-unit.md) keeps the upper at 178. The pair contradiction uses the same actual roster at 2221, 3 and 11 after the original 2 and 7 compulsory tests; it does not claim that 44 is unattainable or that an optimum is known.

From a checkout containing the immutable stock commit and exact earlier replay paths, run at repository root:

```sh
python3 computations/original-paid-roster-one-exchange-lower/verify.py \
  . \
  computations/original-paid-roster-overlap/verify.py \
  computations/original-all-prime-name-reallocation/verify.py \
  computations/original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt \
  computations/original-paid-roster-one-exchange-lower/certificate.json \
  | cmp - computations/original-paid-roster-one-exchange-lower/expected-output.txt
```

The standard-library replay verifies immutable stock and exact [FO](../original-paid-roster-overlap/verify.py), [FL](../original-all-prime-name-reallocation/verify.py) and [FM coefficient](../original-paid-all-prime-name-reallocation/ap27fm-explicit-paid-integral-basis-on-the-frozen-original-roster-coefficients.txt) input bytes, as well as FO's exact output internally. The [certificate](certificate.json) stores integer rank charges, three isolated 2221 selectors and the actual Hall-set witnesses. The [expected output](expected-output.txt) is the authoritative transcript. The verifier applies no optimizer, reconstructs the one-positive condensation menus, and uses both actual raw-relative and independently normalized ambient coordinates. The local selectors only attain the isolated 2221 relaxation; they do not prove simultaneous ordinary or priced equality. No exploratory 44-name search is part of this package.
