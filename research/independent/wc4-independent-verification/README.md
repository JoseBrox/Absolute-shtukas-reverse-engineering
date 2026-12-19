# Independent checks of two spectral certificates

**Credit.** In [PR #60](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/60),
[xaviercallens / SocrateAI Lab](https://github.com/xaviercallens) independently
checked the numerical inputs of
[WC4 for the character of conductor four](../../../manuscript/28-window-spectral-certificates.md#wc4-an-exact-elementary-certificate-the-odd-character-modulo-four)
and the [conductor-43 shifted certificate](../../../manuscript/39-spectral-shift-energy.md).
The two Arb programs are adapted from the reviewed head
`95761e68a0be1c9ea3fc650c38a14b4808b578f2` under CC BY 4.0, with clarified
tail and mutation checks. The contributors' full original reports and
proof-assistant source remain in the PR.

## What is verified

- **Conductor four:** the Arb rerun at 200 bits gave
  $S(0)\approx-0.8442964$, the positive clipping root $r\approx4.2796682$,
  mass $A_1\approx1.1060287$, and the scalar gap
  $1-(4/5)A_1\approx0.1151770$. Tests compare enclosures, not the displayed
  decimals. The synthetic $3/4\to1/4$ shift changes three of the four
  threshold checks from pass to fail; support inside $[-5,5]$ still passes.
- **Conductor 43:** independent Arb enclosures rechecked the twelve named
  numerical inequalities, and exact rational arithmetic gives
  $57361/433000>1/8$. The planted extra coefficient makes the lower margin
  fail; it is not the literal Euler contribution of the character at five.
  Neither this nor the previous check formalizes the underlying analysis.
- **Proof-assistant scope:** [`Chi4WindowCore.lean`](Chi4WindowCore.lean)
  is the unmodified arithmetic core by SocrateAI Lab from the reviewed
  head, under CC BY 4.0. It proves properties of the rational grid, several
  elementary inequalities, and a *conditional* numerical corollary. In it
  the bound on the actual mass by the grid is a hypothesis; neither the
  analytic comparison nor the Fourier argument is formalized.
  The maintainer rerun kernel-checked all 19 statements. Their printed axiom
  dependencies are `propext`, `Classical.choice`, and `Quot.sound`.
- **Separate strengthening:** the [elementary plateau proof](elementary-extension.md)
  and its pure-rational checker certify length $0.93230$ and locate the
  best threshold of this particular mass-only proof. This does not beat
  the existing finite-matrix treatment at length one.

## Reproduce

Use Python 3.10+ without optimization; the first two programs require
`python-flint==0.9.0`, and the third only the standard library.

```sh
python verify_chi4_arb.py
python verify_chi43_arb.py
python check_chi4_elementary_length.py
```

For each Arb checker, append `--wrong` to run a planted control.
The expected exit is 1, with exit 2 reserved for unexpected mutation
behavior. The rational checker independently tests the shifted formula.

For the Lean core, use Lean `v4.34.0-rc2` and
[Mathlib at `85e3a25e`](https://github.com/leanprover-community/mathlib4/tree/85e3a25e006c35636f0e53b0e9296caca2685bc0)
with its pinned dependencies and build/cache artifacts. From that Mathlib
checkout, run `lake env lean /absolute/path/to/Chi4WindowCore.lean`.
The original source's Git blob SHA is
`f7479ea8bd79a171381ddfe4ba45a582280fda19`. This is a Lean source replay,
not a separate `leanchecker` replay.
