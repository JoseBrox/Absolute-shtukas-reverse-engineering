# CP-IR02 — Quadratic transfer and an explicit primitive

Independent experiment, BN-05 / F0.5c-A, [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), branch research/independent-all-bottlenecks. Continue [CP-IR01](CP-IR01-marked-normalization.md) at `da5287e2b221a0e580ce13def8cb94acf3caf6d4` from main `a26553bc902baaeecc984869e18ca43cecc0be38`. Work on the actual weight-four AT-1 fiber at coefficient prime two. Inputs are A210–211 at `2a815ce5fe19f444e02ca284b6c149ba084ec9bb`, A230 at `e93e89a650b0df483140b80337602a7ab36eef81`, A43 at `36349a876d18607f906ea2a5fc79bfbfb010cde9`, A44 at `bd7a3fe31397eece725adf5ec09abcc1f6fed639` and A45 at `ad742051d4e3005e7faf8f459f7cb9d446658b93`. Use CB93, CB106 and CB107 as recorded on the main pin.

- [IR2a–b](../research/independent/02-quadratic-transfer.md) rewrites the A244 reference cocycle as quadratic corestriction of $e_3\kappa_8(1+r)$ from $\mathbb Q(r)$, $r^2=96/215$, plus two specified rational binary terms. An equivalent adjusted argument is a $32$nd power at all places above $2,3,\infty$. The strict 714 contraction over the quadratic field is a sum of one eighth-order Kummer cup and two binary cups with their actual root phases.
- [IR2c](../research/independent/03-quadratic-primitive.md) constructs one continuous scalar primitive modulo $32$ by an exact tensor identity and explicit cup primitives. IR2b specifies the resulting Artin sum for the next marked digit at the original normalization. This checkpoint establishes the formula and primitive. The local Artin readout is a separate calculation.

Run from the repository root with Python 3.12.14 and the standard library.

```sh
python3 computations/CP-IR02/check_quadratic.py
python3 computations/CP-IR02/check_primitive.py
```

The runs checked the root phases on 2,048 matrices, 10,240 comparison edges for each reference cocycle, 15 witness generators, 16,384 lattice actions, 1,024 subgroup cup comparisons and all 81 ordered tensor entries with the primitive identities. These are exact checks of the stated finite identities on the pinned arithmetic inputs.

## Next steps

1. Evaluate the specified Artin sum with the actual tame and dyadic frames. Retain the split embeddings, root offsets, rational binary corrections and modulus $32$.
2. Use the resulting bit to study the remaining higher digits or exact vanishing of the original marked scalars. The general supported comparison and independent degree gates remain open.
