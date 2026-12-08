# CP-011 — Explicit uniform elliptic metric constant

**Track:** F0.5d. **Status:** explicit uniform comparison for genus one, with arbitrary omitted marks.

[Chapter 19](../manuscript/19-effective-elliptic-metrics.md) uses the uniformizing lattice of an elliptic curve. Packing bounds control the Laurent expansions of $\wp,-\wp'/2,\wp^2$ near the origin. Summing the classical cosecant expansion by lattice rows bounds their values at all marks, uniformly even when the period lattice degenerates. A scale at least $1/128$ times the minimum of the shortest period and the distances to the omitted marks works.

Koebe and the Wolpert cusp neighborhood then give

```math
e^{-2\pi}\|dt\|_{\mathrm{W}}/512\le R_{\mathrm{band}}(t)\le8\|dt\|_{\mathrm{W}}.
```

The constant $2\pi+\log512$ in the global upper comparison is explicit and independent of the number of marks. Genus zero was handled by DSR3. Genus at least two still needs explicit universal charts or a different quantitative analytic construction.

The arithmetic quotient of CP-010 and the global sharp degree bound GP are unaffected: no conductor estimate follows from these local bounds.
