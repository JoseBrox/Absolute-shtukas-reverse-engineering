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
- **Proof-assistant scope:** the submitted Lean file remains in the reviewed
  PR. It proves properties of a rational grid and a conditional arithmetic
  corollary; the bound on the actual mass by the grid is a hypothesis.
  Neither the analytic comparison nor the Fourier argument is formalized.
  Our replay of the exact submitted revision is pending and does not
  enter any proof here.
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
