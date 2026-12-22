# Exact replay of the small weighted-window repairs

Run `node computations/weighted-parity-repair/verify.js` from the repository root. No packages are needed. The checked output is in [output.json](output.json).

The checker enumerates original balanced names with weights one and two, uses the actual local output maps and preimages for each arm, verifies each displayed source relation integrally, and checks its named support. It computes the ordinary raw and relative relation losses at depths one through three, separately. A value in a fixture's output is a triple `[raw, before repair, after repair]`. The intentionally unbuffered example is not claimed repaired.

Generic ranks are computed by exact integer elimination over the rationals. The finite-ring eliminations use reduced integer residues and the fixed small prime powers in these fixtures. This replay is a check, not a substitute for the [integral proof](../../research/foundations-rebuild/uniform-repair-at-weights-one-and-two.md).
